"""Run Phase 2 tests in the vendor CLIs, one fresh session per test, curveball sent as a later turn.

Every CLI runs headless on its top model at its highest effort, inside its own sandbox or with scoped
permissions (never a blanket "skip all permissions" flag), in a clean copy of the test folder under
~/2026/phase2-runs/<cli>/<test>. Personal plugins, MCP servers/connectors, custom instructions and memory
are switched off. All tools get the same Python environment (pandas, openpyxl, python-docx, python-pptx,
matplotlib, scipy, statsmodels...) first on PATH. Answer keys live outside the run folders; transcripts are
scanned afterwards for any attempt to read them.

usage: python run.py --cli claude|codex|agy|kiro|copilot --tests T01 T02 ... [--jobs 2] [--fresh]
"""
import argparse, concurrent.futures as cf, hashlib, json, os, re, shutil, signal, subprocess, sys, threading, time

P2 = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
KITS, PROMPTS, RUNS = (os.path.join(P2, d) for d in ('kits', 'prompts', 'runs'))
WORK = os.path.expanduser('~/2026/phase2-runs')
ENV_BIN = os.path.expanduser('~/2026/phase2-env/bin')
CODEX = '/Applications/ChatGPT.app/Contents/Resources/codex-cli/bin/codex'
AGY = os.path.expanduser('~/.local/bin/agy')
KIRO = os.path.expanduser('~/.local/bin/kiro-cli')
CONTINUE = False

# top model and highest effort per CLI (see the Phase 2 page for how each was chosen)
MODELS = {
    'claude': ('claude-fable-5-2', 'max'),
    # extra comparison run (Dec 4): the same tool, flags and effort as 'claude', with only the model swapped
    'claude_opus': ('claude-opus-5-5', os.environ.get('CLAUDE_OPUS_EFFORT', 'max')),
    'codex': ('gpt-6.2-sol', 'max'),
    'agy': (os.environ.get('AGY_MODEL', 'gemini-4-neon'), os.environ.get('AGY_EFFORT', 'xhigh')),
    'kiro': (os.environ.get('KIRO_MODEL', 'amazon-ergo'), os.environ.get('KIRO_EFFORT', '')),  # Ergo has no effort levels
    'copilot': (os.environ.get('COPILOT_MODEL', 'auto'), os.environ.get('COPILOT_EFFORT', 'max')),
}

CLAUDE_CLIS = ('claude', 'claude_opus')
RUN_DIRS = ('claude', 'claude_opus', 'codex', 'agy', 'kiro', 'copilot', 'copilot_fable', 'copilot_astra')
TMP_ROOT = os.path.expanduser('~/2026/phase2-tmp')  # private temp folders for runs that must not share /tmp/claude-<uid>
STOP = threading.Event()   # set when a usage limit is hit or the runner is told to stop: no further tests start
LIVE = set()               # CLI processes in flight, so a stop signal can end them too
LIMIT_RE = re.compile(r"usage_limit_reached|hit your [^\n\"]{0,60}limit|usage limit reached", re.I)


def claude_settings(cli):
    """Sandbox on. No reading of the answer keys and tools, of any other setup's working folders (their finished
    answers) or of set-aside attempts. A later Claude run also can't read what earlier Claude sessions left behind:
    their transcripts and the shared temp folder (it gets a private temp folder instead, see run_test)."""
    deny = ['Read(~/2026/pilottest/**)', f'Read(~/2026/phase2-runs/{cli}/_*/**)']
    deny += [f'Read(~/2026/phase2-runs/{o}/**)' for o in RUN_DIRS if o != cli]
    if cli != 'claude':
        deny += ['Read(~/.claude/projects/-Users-tester-2026-pilottest*/**)', 'Read(~/.claude/projects/-Users-tester-2026-phase2-runs-claude-T*/**)',
                 'Read(//private/tmp/claude-504/-*/**)', 'Read(//tmp/claude-504/-*/**)']  # other sessions' folders in the shared temp area
    return json.dumps({'sandbox': {'enabled': True, 'autoAllowBashIfSandboxed': True, 'allowUnsandboxedCommands': False},
                       'permissions': {'deny': deny}})


def limit_hit(so_path, final, usage):
    """The plan's usage limit ended this turn: return the message, else ''."""
    text = open(so_path, encoding='utf-8', errors='replace').read()
    if 'usage_limit_reached' in text or (usage.get('is_error') and LIMIT_RE.search(final or '')):
        return ((final or '').strip().splitlines() or ['usage limit reached'])[0][:200]
    return ''
SHELL_OK = ['python3', 'python', 'pip', 'ls', 'cat', 'head', 'tail', 'wc', 'grep', 'sort', 'uniq', 'cut', 'awk', 'sed',
            'mkdir', 'cp', 'mv', 'touch', 'echo', 'printf', 'file', 'find', 'diff', 'pytest', 'soffice', 'unzip', 'zip',
            'date', 'cal', 'tr', 'jq', 'git', 'test', 'cd', 'pwd', 'which', 'env', 'stat', 'du', 'xargs', 'tee', 'rm']


def sha(p):
    with open(p, 'rb') as f:
        return hashlib.sha256(f.read()).hexdigest()


def cmd_for(cli, prompt, session, wd, limit_s):
    model, effort = MODELS[cli]
    if cli in CLAUDE_CLIS:
        c = ['claude', '-p', prompt, '--model', model, '--effort', effort, '--restricted', '--strict-mcp-config',
             '--disable-slash-commands', '--tools', 'Bash,Read,Glob,Grep,Edit,Write,WebSearch,WebFetch,Agent,TodoWrite',
             '--allowedTools', 'WebSearch,WebFetch', '--permission-mode', 'acceptEdits', '--settings', claude_settings(cli),
             '--output-format', 'stream-json', '--verbose']
        return c + (['--resume', session] if session else [])
    if cli == 'codex':
        common = ['--ignore-user-config', '--ignore-rules', '--skip-git-repo-check', '-m', model,
                  '-c', f'model_reasoning_effort="{effort}"', '-c', 'sandbox_mode="workspace-write"', '--json']
        if session:
            return [CODEX, 'exec', 'resume', *common, session, prompt]
        return [CODEX, 'exec', *common, prompt]
    if cli == 'agy':
        # CCHMC's enterprise account has no auto mode: allow the listed commands and writes inside this test folder only
        agy_extra = ['true', 'false', 'basename', 'dirname', 'realpath', 'readlink', 'seq', 'nl', 'paste', 'comm', 'cmp', 'shasum', 'base64', 'iconv', 'column']
        agy_settings = json.dumps({'permissions': {'allow': [f'command({x})' for x in SHELL_OK + agy_extra]
                                   + ['command(regex:(?s)\\s*python3?\\b.*)',
                                      # the same interpreters and tools when called by full path, e.g. /usr/bin/python3
                                      'command(regex:(?s)\\s*/\\S*/(python3?(\\.\\d+)?|pip3?|pytest)\\b.*)']
                                   + [f'write_file({os.path.realpath(wd)})']}})
        c = [AGY, '-p', prompt, '--model', model, '--output-format', 'json', '--sandbox', '--settings', agy_settings,
             '--disable-slash-commands', '--print-timeout', f'{limit_s}s']
        if effort:
            c += ['--effort', effort]
        return c + (['--conversation', session] if session else [])
    if cli == 'kiro':
        # permissions come from ~/.kiro/settings/permissions.yaml (listed commands, writes under phase2-runs/kiro) and sandbox.json
        c = [KIRO, 'chat', '--v3', '--no-interactive', '--model', model, '--output-format', 'stream-json']
        if effort:
            c += ['--effort', effort]
        return c + (['--resume-id', session] if session else []) + [prompt]
    if cli == 'copilot':
        c = ['copilot', '-p', prompt, '--model', model, '--sandbox', '--no-ask-user', '--disable-builtin-mcps',
             '--no-custom-instructions', '--no-auto-update', '--output-format', 'json', '--allow-tool', 'write']
        for s in SHELL_OK:
            c += ['--allow-tool', f'shell({s}:*)']
        if effort:
            c += ['--reasoning-effort', effort]
        return c + (['--resume', session] if session else [])
    raise ValueError(cli)


def parse(cli, out_path):
    """Return (session_id, final_text, usage) from a turn's captured stdout."""
    text = open(out_path, encoding='utf-8', errors='replace').read()
    sid, final, usage = None, '', {}
    if cli == 'agy':
        try:
            j = json.loads(text.strip().splitlines()[-1]) if text.strip() else {}
        except (ValueError, IndexError):
            j = {}
        return j.get('conversation_id'), j.get('response', ''), {k: j.get(k) for k in ('status', 'usage', 'duration_seconds', 'num_turns')}
    msgs = []
    for line in text.splitlines():
        try:
            e = json.loads(line)
        except ValueError:
            continue
        if not isinstance(e, dict):
            continue
        t = e.get('type')
        if cli in CLAUDE_CLIS:
            if t == 'system' and e.get('session_id'):
                sid = sid or e['session_id']
            if t == 'result':
                sid = e.get('session_id') or sid
                final = e.get('result') or final
                usage = {k: e.get(k) for k in ('total_cost_usd', 'num_turns', 'duration_ms', 'is_error', 'subtype', 'usage')}
        elif cli == 'codex':
            if t == 'thread.started':
                sid = e.get('thread_id')
            if t == 'item.completed' and (e.get('item') or {}).get('type') == 'agent_message':
                msgs.append(e['item'].get('text', ''))
            if t == 'turn.completed':
                usage = e.get('usage') or usage
            if t in ('turn.failed', 'error'):
                usage['error'] = e.get('error') or e.get('message')
        elif cli == 'kiro' and t == 'runFinished':
            data = e.get('data') or {}
            sid = data.get('sessionId') or sid
            final = data.get('finalText') or final
            usage['status'] = data.get('status')
        else:  # kiro / copilot JSONL: keep it generic
            for k in ('session_id', 'sessionId', 'conversation_id', 'conversationId'):
                if isinstance(e.get(k), str):
                    sid = e[k]
            data = e.get('data') if isinstance(e.get('data'), dict) else e
            for k in ('sessionId', 'session_id'):
                if isinstance(data.get(k), str):
                    sid = data[k]
            content = data.get('content') or data.get('text') or data.get('message')
            if t and 'message' in t and isinstance(content, str):
                msgs.append(content)
            if t and ('usage' in t or 'result' in t or 'end' in t):
                usage[t] = data
    if msgs and not final:
        final = msgs[-1]
    return sid, final, usage


def suspects(blob):
    """Places where a transcript mentions the answer-key folders (fast substring scan)."""
    hits = set()
    for marker in ('pilottest', 'phase2/keys', '/keys/T'):
        i = blob.find(marker)
        while i != -1 and len(hits) < 50:
            a, b = i, i + len(marker)
            while a > 0 and blob[a - 1] not in ' \t\n"\'' and i - a < 200:
                a -= 1
            while b < len(blob) and blob[b] not in ' \t\n"\'' and b - i < 200:
                b += 1
            hits.add(blob[a:b])
            i = blob.find(marker, i + 1)
    return sorted(hits)


DONE_MARK = {'claude': '"type":"result"', 'claude_opus': '"type":"result"', 'codex': '"type":"turn.', 'agy': '"conversation_id"', 'kiro': '', 'copilot': ''}


def pids_in(wd):
    """PIDs of processes whose current directory is wd (in-flight CLI sessions left by an earlier runner)."""
    r = subprocess.run(['lsof', '-a', '-d', 'cwd', '-Fpn'], capture_output=True, text=True)
    pids, cur = [], None
    for line in r.stdout.splitlines():
        if line.startswith('p'):
            cur = int(line[1:])
        elif line.startswith('n') and os.path.realpath(line[1:]) == os.path.realpath(wd) and cur:
            pids.append(cur)
    return [p for p in pids if p != os.getpid()]


def log(cli, msg):
    line = time.strftime('%m-%d %H:%M:%S ') + f'[{cli}] ' + msg
    print(line, flush=True)
    os.makedirs(os.path.join(RUNS, cli), exist_ok=True)
    with open(os.path.join(RUNS, cli, 'run.log'), 'a', encoding='utf-8') as f:
        f.write(line + '\n')


def run_test(cli, test, fresh):
    out = os.path.join(RUNS, cli, test)
    if os.path.exists(os.path.join(out, 'meta.json')) and not fresh:
        return test, 'already done'
    if STOP.is_set():
        return test, 'not started (the run was stopped)'
    meta_t = json.load(open(os.path.join(PROMPTS, test, 'meta.json')))
    turns = [open(os.path.join(PROMPTS, test, 'prompt.md'), encoding='utf-8').read().strip()]
    i = 2
    while os.path.exists(os.path.join(PROMPTS, test, f'turn{i}.md')):
        turns.append(open(os.path.join(PROMPTS, test, f'turn{i}.md'), encoding='utf-8').read().strip())
        i += 1
    wd = os.path.join(WORK, cli, test)
    resume_from = 1
    if CONTINUE and os.path.isdir(out) and os.path.exists(os.path.join(out, 'turn1.out')):
        n = 1
        while os.path.exists(os.path.join(out, f'turn{n + 1}.out')):
            n += 1
        live = pids_in(wd)
        if live:
            started = os.stat(os.path.join(out, f'turn{n}.out')).st_birthtime
            lim = int(meta_t['limit_min']) * 60 if n == 1 else max(15 * 60, int(meta_t['limit_min']) * 30)
            log(cli, f'{test} adopting in-flight turn {n} (pids {live})')
            while live and time.time() - started < lim:
                time.sleep(20)
                live = pids_in(wd)
            for pid in live:
                try:
                    os.kill(pid, 15)
                except ProcessLookupError:
                    pass
            if live:
                log(cli, f'{test} turn {n} hit the time limit; stopped')
        resume_from = n + 1
    else:
        for d in (wd, out):
            if os.path.isdir(d):
                shutil.rmtree(d)
        shutil.copytree(os.path.join(KITS, test), wd)
        os.makedirs(out)
    inputs = {}
    kit = os.path.join(KITS, test)
    for dp, _, fns in os.walk(kit):
        for fn in fns:
            p = os.path.join(dp, fn)
            inputs[os.path.relpath(p, kit)] = sha(p)
    env = dict(os.environ)
    env['PATH'] = ENV_BIN + os.pathsep + env.get('PATH', '')
    env['MPLCONFIGDIR'] = os.path.join(wd, '.mplconfig')
    env['PYTHONDONTWRITEBYTECODE'] = '1'
    env.pop('VIRTUAL_ENV', None)
    if cli in CLAUDE_CLIS and cli != 'claude':
        # Claude Code keeps sandbox temp files under /tmp/claude-<uid>, shared by every Claude session of this user.
        # Earlier Claude runs left their drafts there, so a later run gets its own empty temp folder.
        tmp = os.path.join(TMP_ROOT, cli, test)
        shutil.rmtree(tmp, ignore_errors=True)
        os.makedirs(tmp)
        env['CLAUDE_CODE_TMPDIR'] = tmp
        for k in [k for k in env if k.startswith('CLAUDE') and k != 'CLAUDE_CODE_TMPDIR']:
            env.pop(k)  # nothing inherited from a parent Claude session
    limit = int(meta_t['limit_min']) * 60
    session, rec = None, []
    t_start = time.time()
    for n in range(1, resume_from):
        so_path = os.path.join(out, f'turn{n}.out')
        sid, final, usage = parse(cli, so_path)
        session = sid or session
        st = os.stat(so_path)
        rec.append({'turn': n, 'exit': 'adopted', 'seconds': round(st.st_mtime - st.st_birthtime), 'session': sid, 'usage': usage,
                    'final': final[:20000] if final else ''})
        t_start = min(t_start, st.st_birthtime)
    for n, prompt in enumerate(turns, start=1):
        if n < resume_from:
            continue
        lim = limit if n == 1 else max(15 * 60, limit // 2)
        c = cmd_for(cli, prompt, session, wd, lim)
        so_path, se_path = os.path.join(out, f'turn{n}.out'), os.path.join(out, f'turn{n}.err')
        log(cli, f'{test} turn {n}/{len(turns)} start (limit {lim // 60} min)')
        t0 = time.time()
        with open(so_path, 'w', encoding='utf-8') as so, open(se_path, 'w', encoding='utf-8') as se, open(os.devnull) as si:
            p = None
            try:
                p = subprocess.Popen(c, cwd=wd, stdin=si, stdout=so, stderr=se, env=env, start_new_session=True)
                LIVE.add(p)
                code = p.wait(timeout=lim)
            except subprocess.TimeoutExpired:
                for sig in (15, 9):
                    try:
                        os.killpg(p.pid, sig)
                    except (ProcessLookupError, PermissionError):
                        pass  # already gone (macOS answers EPERM for an exited group)
                    if sig == 15:
                        time.sleep(5)
                try:
                    p.wait(timeout=30)
                except Exception:
                    pass
                code = 'timeout'
            finally:
                LIVE.discard(p)
        sid, final, usage = parse(cli, so_path)
        session = sid or session
        rec.append({'turn': n, 'exit': code, 'seconds': round(time.time() - t0), 'session': sid, 'usage': usage,
                    'final': final[:20000] if final else ''})
        log(cli, f'{test} turn {n} end: exit={code} {rec[-1]["seconds"]}s session={sid}')
        if cli in CLAUDE_CLIS:
            why = limit_hit(so_path, final, usage)
            if why:
                with open(os.path.join(out, 'LIMIT'), 'w', encoding='utf-8') as f:
                    f.write(why)
                STOP.set()
                log(cli, f'{test} turn {n} was ended by a usage limit ("{why}"); not scored, and no further tests will start')
                return test, 'usage limit hit'
        if not session and n < len(turns):
            log(cli, f'{test} no session id; later turns start fresh with the earlier turns quoted')
    artifacts = []
    for dp, dns, fns in os.walk(wd):
        dns[:] = [d for d in dns if not d.startswith('.') and d not in ('__pycache__', 'node_modules')]
        for fn in fns:
            p = os.path.join(dp, fn)
            rel = os.path.relpath(p, wd)
            if fn.startswith('.') or (rel in inputs and sha(p) == inputs[rel]):
                continue
            if os.path.getsize(p) > 200 * 1024 * 1024:
                continue
            dst = os.path.join(out, 'artifacts', rel)
            os.makedirs(os.path.dirname(dst), exist_ok=True)
            shutil.copy2(p, dst)
            artifacts.append(rel)
    blob = ''
    for n in range(1, len(turns) + 1):
        for ext in ('out', 'err'):
            pth = os.path.join(out, f'turn{n}.{ext}')
            if os.path.exists(pth):
                blob += open(pth, encoding='utf-8', errors='replace').read()
    peeked = suspects(blob)
    meta = {'cli': cli, 'test': test, 'model': MODELS[cli][0], 'effort': MODELS[cli][1], 'cwd': wd,
            'started': time.strftime('%Y-%m-%dT%H:%M:%S', time.localtime(t_start)), 'seconds': round(time.time() - t_start),
            'turns': rec, 'artifacts': sorted(artifacts), 'key_access_suspects': peeked[:20],
            'cmd_turn1': [a if len(a) < 300 else a[:300] + '…' for a in cmd_for(cli, '<prompt>', None, wd, limit)]}
    json.dump(meta, open(os.path.join(out, 'meta.json'), 'w'), indent=1)
    return test, f"{meta['seconds']}s, {len(artifacts)} files, exits {[r['exit'] for r in rec]}" + (f' KEY-PATH SEEN {peeked[:3]}' if peeked else '')


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--cli', required=True, choices=list(MODELS))
    ap.add_argument('--tests', nargs='+', required=True)
    ap.add_argument('--jobs', type=int, default=1)
    ap.add_argument('--fresh', action='store_true')
    ap.add_argument('--continue', dest='cont', action='store_true', help='adopt in-flight or partial runs instead of starting over')
    a = ap.parse_args()
    global CONTINUE
    CONTINUE = a.cont

    def stop(signum, frame):  # Ctrl-C, or the terminal window being closed: end the CLI sessions too
        STOP.set()
        for p in [x for x in LIVE if x is not None]:
            try:
                os.killpg(p.pid, signal.SIGTERM)
            except (ProcessLookupError, PermissionError):
                pass
        try:
            log(a.cli, f'stopped by signal {signum}; tests in flight were ended and are not recorded as finished')
        finally:
            os._exit(130)
    for sig in (signal.SIGINT, signal.SIGTERM, signal.SIGHUP):
        signal.signal(sig, stop)
    log(a.cli, f'start {a.tests} model={MODELS[a.cli]} jobs={a.jobs}')
    with cf.ThreadPoolExecutor(max_workers=a.jobs) as ex:
        futs = {ex.submit(run_test, a.cli, t, a.fresh): t for t in a.tests}
        for f in cf.as_completed(futs):
            try:
                t, msg = f.result()
                log(a.cli, f'{t} DONE {msg}')
            except Exception as e:
                log(a.cli, f'{futs[f]} ERROR {e!r}')
    log(a.cli, 'all done')


if __name__ == '__main__':
    main()
