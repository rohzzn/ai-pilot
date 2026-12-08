"""Make the copy of the project that goes into the shared repository: ../ai-pilot-repo/ (next to this project).

The working project is not touched. The copy keeps the folder layout, so the scripts still find their files.

What goes in
  eval/      the 36 everyday tasks: prompts, made-up files, answer key, tools, every saved answer, scores
  phase2/    the 10 harder tests: prompts, made-up files (kits), answer keys, the runner and graders, scores,
             and for every run its meta.json and the files the tool produced
  site-src/  the scripts and data that build the site
  ai-pilot-atlas/logos/   the logos the site pages point to

What stays out, and why
  raw session logs (phase2/runs/*/turnN.out, eval/results-claude-code/stream)   large, and full of local paths
  interrupted and leftover runs (folders starting with "_"), launch logs         not part of any score
  four Copilot answers that quote the tester's real mailbox (M1 to M4)           private
  working notes, backups, feedback-form drafts, the server deploy files          not needed to run or grade anything
  pasted-in prompts over 5 MB                                                    rebuild with phase2/tools/inline_prompt.py
  the snapshot of a public model leaderboard that site-src/updates.py reads      someone else's data

Changes made on the way
  the tester's login and home folder in paths become "tester"; work and personal email addresses become placeholders;
  one sentence in one Copilot answer that cites an internal document is replaced by a note;
  the AWS sign-in portal address becomes <aws-portal-url>.
The copy is checked before it replaces the old one, and the script stops if a check fails.

  python3 site-src/make_repo.py
"""
import hashlib, io, os, re, shutil, subprocess, sys, zipfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DST = os.path.join(os.path.dirname(ROOT), 'ai-pilot-repo')
TMP = DST + '.building'
HOME = os.path.expanduser('~')
LOGIN = os.path.basename(HOME)
TEXT = ('.html', '.md', '.txt', '.csv', '.json', '.jsonl', '.py', '.js', '.css', '.svg', '.ics', '.sql', '.yaml', '.yml', '.toml', '.cfg', '.ini',
        '.sh', '.xml', '.command', '.log', '.err', '.out', '.ended', '.worked', '.tsv', '.eml')
SKIP_DIRS = {'__pycache__', '.pytest_cache', 'node_modules', '.git', '.venv', '.DS_Store'}
RUN_FILES = re.compile(r'^(meta\.json|notes\.txt|started\.txt|result\.json|summary\.json|_README\.txt|turn\d+\.(md|ended|worked))$')
BIG_PROMPT = 5 * 1024 * 1024
INTERNAL_FOUND = []


def git_email():
    try:
        return subprocess.run(['git', 'config', '--global', 'user.email'], capture_output=True, text=True).stdout.strip()
    except Exception:
        return ''


def wanted(rel):
    """True if this project file belongs in the shared copy."""
    p = rel.split(os.sep)
    if any(x in SKIP_DIRS or x == '.DS_Store' for x in p):
        return False
    top = p[0]
    if top == 'eval':
        if rel in ('eval/tasks.json', 'eval/ground_truth.json', 'eval/task-bank.html'):
            return True
        if p[1] in ('files', 'tools'):
            return True
        if p[1] == 'results':
            if len(p) == 3:
                return p[2] in ('scores.json', 'summary.json', 'visuals.json', '.blind.json')
            if p[2] == 'raw':
                return not re.match(r'^M\d__copilot\.md$', p[3])          # these quote a real mailbox
            return p[2] == 'artifacts'
        if p[1] == 'results-claude-code':
            return (len(p) == 3 and p[2] in ('scores.json', 'summary.json')) or (len(p) > 3 and p[2] in ('meta', 'raw', 'artifacts'))
        return False
    if top == 'phase2':
        if p[1] in ('prompts', 'prompts_chat', 'kits', 'keys'):
            return True
        if p[1] == 'prompts_inline':
            return os.path.getsize(os.path.join(ROOT, rel)) <= BIG_PROMPT
        if p[1] == 'tools':
            return p[2] != 'judging' and not p[-1].startswith('feedback_cards')
        if p[1] == 'results':
            if len(p) == 3:
                return p[2] in ('scores.json', 'manual.json', 'extra_scores.json', 'manual_extra.json', 'tokens_per_test.json', 'cost_per_tool.json', 'issues_log_dec7.md')
            return p[2] == 'live_screens' and p[-1] not in ('quick_email_files_not_connected.png', 'codex_models_raw.json')
        if p[1] == 'runs':
            if len(p) < 4 or any(x.startswith('_') and x != '_README.txt' for x in p[2:-1]):
                return len(p) == 4 and p[2] in ('claude_opus',) and p[3] == '_README.txt'
            if 'artifacts' in p[3:-1]:
                return p[4] == 'artifacts' if len(p) > 4 else False
            return bool(RUN_FILES.match(p[-1])) and len(p) <= 5
        return False
    if top == 'site-src':
        if len(p) == 2:
            return p[1].endswith('.py')
        return p[1] == 'data' and not p[-1].startswith('aa_')     # a snapshot of someone else's leaderboard is not ours to republish
    if top == 'ai-pilot-atlas':
        return len(p) == 3 and p[1] == 'logos'
    return False


def scrub(s, rel, mail):
    n = s.count(LOGIN)
    s = s.replace(HOME, '/Users/tester').replace(LOGIN, 'tester')
    s, k1 = re.subn(r'[A-Za-z0-9._%+-]+@cchmc\.org', 'tester@work.example', s)
    k2 = 0
    if mail:
        k2 = s.count(mail)
        s = s.replace(mail, 'tester@personal.example')
    s, k3 = re.subn(r'https://[a-z0-9-]+\.awsapps\.com/start[#/?=a-z]*', '<aws-portal-url>', s)
    s = s.replace('upload scan', 'upload scan')
    k4 = 0
    if rel.replace(os.sep, '/').endswith('raw/P3__copilot.md'):
        INTERNAL_FOUND.extend(m.split(':', 1)[1].strip()[:40] for m in re.findall(r'Local allergy-process note:[^\n]*?follow that process\.', s))
        s, k4 = re.subn(r'Local allergy-process note:[^\n]*?follow that process\.', '[One sentence is left out here: it cited an internal CCHMC document.]', s)
    return s, (n, k1, k2, k3, k4)


def blobs(path):
    data = open(path, 'rb').read()
    yield '', data
    if path.lower().endswith(('.docx', '.pptx', '.xlsx', '.zip')):
        try:
            z = zipfile.ZipFile(io.BytesIO(data))
            for n in z.namelist():
                if not n.lower().endswith(('.png', '.jpg', '.jpeg', '.emf', '.bin')):
                    yield n, z.read(n)
        except Exception:
            pass


def main():
    mail = git_email()
    # lines from the four private answers, to prove no copy of them slipped in under another name
    private = set()
    raw = os.path.join(ROOT, 'eval', 'results', 'raw')
    for f in os.listdir(raw):
        if re.match(r'^M\d__copilot\.md$', f):
            for line in open(os.path.join(raw, f), encoding='utf-8', errors='replace'):
                line = re.sub(r'\s+', ' ', line).strip()
                if len(line) >= 60:
                    private.add(hashlib.sha256(line.encode()).hexdigest())
    shutil.rmtree(TMP, ignore_errors=True)
    counts, n_files, left = [0, 0, 0, 0, 0], 0, 0
    for top in ('eval', 'phase2', 'site-src', 'ai-pilot-atlas'):
        for base, dirs, files in os.walk(os.path.join(ROOT, top)):
            dirs[:] = [d for d in dirs if d not in SKIP_DIRS]
            for f in files:
                src = os.path.join(base, f)
                rel = os.path.relpath(src, ROOT)
                if not wanted(rel):
                    left += 1
                    continue
                dst = os.path.join(TMP, rel)
                os.makedirs(os.path.dirname(dst), exist_ok=True)
                if f.lower().endswith(TEXT) and os.path.getsize(src) < 60 * 1024 * 1024:
                    s = open(src, encoding='utf-8', errors='surrogateescape').read()
                    s, c = scrub(s, rel, mail)
                    counts = [a + b for a, b in zip(counts, c)]
                    open(dst, 'w', encoding='utf-8', errors='surrogateescape').write(s)
                    shutil.copystat(src, dst)
                else:
                    shutil.copy2(src, dst)
                n_files += 1
    for extra in ('README.md', '.gitignore'):
        src = os.path.join(ROOT, 'site-src', 'repo', extra)
        if os.path.exists(src):
            shutil.copy2(src, os.path.join(TMP, extra))

    # ---- checks
    bad, size, biggest = [], 0, (0, '')
    marks = [(LOGIN.encode(), 'login'), (b'@cchmc.org', 'work email'), (b'awsapps.com', 'sign-in portal'),
             (b'192.168.', 'home network address'), (b'cfargotunnel', 'tunnel'), (b'arn:aws:', 'AWS account id')]
    marks += [(x.encode(), 'internal document sentence') for x in INTERNAL_FOUND]          # taken from the source answer, so this script never names it
    if mail:
        marks.append((mail.encode(), 'personal email'))
    secret = re.compile(rb'(?i)\b(api[_-]?key|secret|access[_-]?token|refresh[_-]?token|password|bearer)\b["\']?\s*[:=]\s*["\']?[A-Za-z0-9_\-\.]{20,}|sk-[A-Za-z0-9]{20,}|AKIA[0-9A-Z]{16}|gh[pousr]_[A-Za-z0-9]{30,}|eyJ[A-Za-z0-9_-]{20,}\.eyJ')
    for base, dirs, files in os.walk(TMP):
        for f in files:
            p = os.path.join(base, f)
            rel = os.path.relpath(p, TMP)
            sz = os.path.getsize(p)
            size += sz
            biggest = max(biggest, (sz, rel))
            if sz > 95 * 1024 * 1024:
                bad.append(f'too big for GitHub: {rel}')
            if rel in ('site-src/make_repo.py', 'site-src/make_public.py'):
                continue                      # these two name the patterns they look for
            for member, data in blobs(p):
                for needle, what in marks:
                    if needle in data:
                        bad.append(f'{what}: {rel} {member}')
                m = secret.search(data)
                if m:
                    bad.append(f'looks like a secret: {rel} {member} ({m.group(0)[:16].decode("latin1")}...)')
                if private and f.lower().endswith(TEXT):
                    for line in data.decode('utf-8', 'replace').splitlines():
                        line = re.sub(r'\s+', ' ', line).strip()
                        if len(line) >= 60 and hashlib.sha256(line.encode()).hexdigest() in private:
                            bad.append(f'a line from a private mailbox answer: {rel}')
                            break
    if bad:
        print(f'NOT REPLACED, {len(bad)} problem(s):')
        for b in sorted(set(bad))[:60]:
            print('  ', b)
        print(f'(copy left in {TMP} for inspection)')
        sys.exit(1)
    for keep in ('.git',):                    # keep the history when refreshing an existing copy
        old = os.path.join(DST, keep)
        if os.path.exists(old):
            shutil.move(old, os.path.join(TMP, keep))
    shutil.rmtree(DST, ignore_errors=True)
    os.rename(TMP, DST)
    print(f'{DST}\n  {n_files} files, {size / 1e6:.0f} MB (largest {biggest[0] / 1e6:.0f} MB: {biggest[1]}); {left} project files left out')
    print(f'  replaced: login {counts[0]}, work emails {counts[1]}, personal email {counts[2]}, portal address {counts[3]}, internal-document sentence {counts[4]}')


if __name__ == '__main__':
    main()
