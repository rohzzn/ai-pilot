"""Run the pilot tasks in Claude Code (CLI) on Fable 5.2 at high effort, one fresh session per task.

Each task runs in its own folder under RUN_DIR holding copies of that task's files, so Claude Code reads
them the way the chat tools read attachments. Restricted mode keeps the user's plugins, hooks, skills and
settings out, --strict-mcp-config keeps every connector out, and Bash runs in the sandbox (writes only
inside the task folder; the pilottest folder with the answer keys is unreadable).
Microsoft 365 tasks (M1-M4) are skipped: there is no approved CCHMC Microsoft 365 connection.

usage: python3 -I tools/run_cc.py [TASK_ID ...] [--jobs N]
"""
import concurrent.futures as cf
import hashlib, json, os, shutil, subprocess, sys, time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RUN_DIR = os.path.expanduser('~/2026/pilot-claude-code')
OUT = os.path.join(ROOT, 'results-claude-code')
MODEL, EFFORT = 'claude-fable-5-2', 'high'
TOOLS = 'Bash,Read,Glob,Grep,Edit,Write,WebSearch,WebFetch'
SETTINGS = json.dumps({'sandbox': {'enabled': True, 'autoAllowBashIfSandboxed': True},
                       'permissions': {'deny': ['Read(~/2026/pilottest/**)']}})
TIMEOUT = 30 * 60


def sha(path):
    with open(path, 'rb') as f:
        return hashlib.sha256(f.read()).hexdigest()


def prompt_for(t):
    if t.get('files'):
        return 'Attached: ' + ', '.join(t['files']) + ' (in the current folder).\n\n' + t['prompt']
    return t['prompt']


def log(msg):
    line = time.strftime('%H:%M:%S ') + msg
    print(line, flush=True)
    with open(os.path.join(OUT, 'run.log'), 'a', encoding='utf-8') as f:
        f.write(line + '\n')


def run(t):
    tid = t['id']
    raw = os.path.join(OUT, 'raw', f'{tid}.md')
    if os.path.exists(raw) and os.path.getsize(raw) > 0:
        return tid, 'already done'
    wd = os.path.join(RUN_DIR, tid)
    os.makedirs(wd, exist_ok=True)
    inputs = {}
    for f in t.get('files', []):
        dst = os.path.join(wd, f)
        shutil.copy2(os.path.join(ROOT, 'files', f), dst)
        inputs[f] = sha(dst)
    prompt = prompt_for(t)
    cmd = ['claude', '-p', prompt, '--model', MODEL, '--effort', EFFORT, '--restricted', '--strict-mcp-config',
           '--disable-slash-commands', '--tools', TOOLS, '--allowedTools', 'WebSearch,WebFetch',
           '--permission-mode', 'acceptEdits', '--settings', SETTINGS, '--name', f"{tid} {t['title']}",
           '--output-format', 'stream-json', '--verbose']
    stream = os.path.join(OUT, 'stream', f'{tid}.jsonl')
    log(f'{tid} start')
    t0 = time.time()
    with open(stream, 'w', encoding='utf-8') as so, open(os.devnull) as si:
        try:
            code = subprocess.run(cmd, cwd=wd, stdin=si, stdout=so, stderr=subprocess.STDOUT, timeout=TIMEOUT).returncode
        except subprocess.TimeoutExpired:
            code = 'timeout'
    result, meta, tools_used = None, {}, {}
    with open(stream, encoding='utf-8', errors='replace') as f:
        for line in f:
            try:
                e = json.loads(line)
            except ValueError:
                continue
            if e.get('type') == 'assistant':
                for c in e['message'].get('content', []):
                    if c.get('type') == 'tool_use':
                        tools_used[c['name']] = tools_used.get(c['name'], 0) + 1
            elif e.get('type') == 'result':
                result = e.get('result')
                meta = {k: e.get(k) for k in ('session_id', 'total_cost_usd', 'num_turns', 'duration_ms', 'is_error', 'subtype')}
                meta['models'] = list((e.get('modelUsage') or {}).keys())
    artifacts = []  # files the session created or changed in its folder
    for dp, _, fns in os.walk(wd):
        for fn in fns:
            p = os.path.join(dp, fn)
            rel = os.path.relpath(p, wd)
            if rel in inputs and sha(p) == inputs[rel]:
                continue
            dst = os.path.join(OUT, 'artifacts', tid, rel)
            os.makedirs(os.path.dirname(dst), exist_ok=True)
            shutil.copy2(p, dst)
            artifacts.append(rel)
    meta.update({'task': tid, 'exit': code, 'seconds': round(time.time() - t0), 'tools_used': tools_used,
                 'artifacts': artifacts, 'cwd': wd, 'model_requested': MODEL, 'effort': EFFORT, 'prompt': prompt})
    with open(os.path.join(OUT, 'meta', f'{tid}.json'), 'w', encoding='utf-8') as f:
        json.dump(meta, f, indent=1)
    if result:
        with open(raw, 'w', encoding='utf-8') as f:
            f.write(result)
    return tid, f"exit={code} {meta['seconds']}s turns={meta.get('num_turns')} tools={tools_used} files={artifacts}"


def main():
    argv = sys.argv[1:]
    jobs = 4
    if '--jobs' in argv:
        i = argv.index('--jobs')
        jobs = int(argv[i + 1])
        del argv[i:i + 2]
    for d in ('raw', 'stream', 'meta', 'artifacts'):
        os.makedirs(os.path.join(OUT, d), exist_ok=True)
    os.makedirs(RUN_DIR, exist_ok=True)
    tasks = json.load(open(os.path.join(ROOT, 'tasks.json'), encoding='utf-8'))['tasks']
    todo = [t for t in tasks if not t['id'].startswith('M') and (not argv or t['id'] in argv)]
    log(f'running {len(todo)} tasks with {jobs} at a time: {MODEL}, effort {EFFORT}')
    with cf.ThreadPoolExecutor(max_workers=jobs) as ex:
        for fut in cf.as_completed([ex.submit(run, t) for t in todo]):
            try:
                tid, msg = fut.result()
                log(f'{tid} done: {msg}')
            except Exception as e:  # keep the other tasks going
                log(f'ERROR {e!r}')
    done = sum(1 for t in todo if os.path.exists(os.path.join(OUT, 'raw', f"{t['id']}.md")))
    log(f'finished: {done}/{len(todo)} answers saved')


if __name__ == '__main__':
    main()
