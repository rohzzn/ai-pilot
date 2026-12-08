"""Record a chat-app run (Copilot) in the same layout the CLI runner uses, so grade.py scores it the same way.

  python record_chat.py save  --cli copilot_fable --test T01 --turn 1      # saves the clipboard (the response, copied with
                                                                             Copilot's Copy button) as turn1.md
  python record_chat.py files --cli copilot_fable --test T01 [paths...]   # moves downloaded files into artifacts/
  python record_chat.py done  --cli copilot_fable --test T01 --model "Claude Fable 5.2" --effort Max [--note "..."]

'done' also pulls files that the response wrote out inline (a fenced block right after a line naming e.g. triage.csv)
into artifacts/, without overwriting real downloaded files, and writes meta.json.
"""
import argparse, json, os, re, shutil, subprocess, time
from datetime import datetime

P2 = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FN = re.compile(r'([\w\-]+\.(?:csv|md|txt|json|py|ics|pptx|docx|xlsx))', re.I)


def out_dir(cli, test):
    d = os.path.join(P2, 'runs', cli, test)
    os.makedirs(os.path.join(d, 'artifacts'), exist_ok=True)
    return d


def inline_files(md):
    """Fenced code blocks preceded (within 3 lines) by a filename become that file."""
    found = {}
    lines = md.splitlines()
    i = 0
    while i < len(lines):
        m = re.match(r'^\s*(```+|~~~+)', lines[i])
        if m:
            fence = m.group(1)
            j = i + 1
            while j < len(lines) and not lines[j].strip().startswith(fence):
                j += 1
            block = '\n'.join(lines[i + 1:j])
            name = None
            for k in range(i - 1, max(-1, i - 4), -1):
                mm = FN.search(lines[k])
                if mm:
                    name = mm.group(1)
                    break
            if name and name.lower().endswith(('.pptx', '.docx', '.xlsx')):
                name += '.txt'  # text given in place of an Office file: kept for reading, not counted as the file
            if name and name not in found:
                found[name] = block.strip('\n') + '\n'
            i = j + 1
            continue
        i += 1
    return found


def worked_seconds(txt):
    total = 0
    for part in txt.split('+'):
        for n, unit in re.findall(r'(\d+)\s*([hms])', part):
            total += int(n) * {'h': 3600, 'm': 60, 's': 1}[unit]
    return total


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('action', choices=['save', 'files', 'done'])
    ap.add_argument('--cli', required=True)
    ap.add_argument('--test', required=True)
    ap.add_argument('--turn', type=int, default=1)
    ap.add_argument('--model', default='')
    ap.add_argument('--effort', default='')
    ap.add_argument('--note', default='')
    ap.add_argument('--worked', default='', help="Copilot's own 'Worked for' time(s) for this turn, e.g. '25m 4s' or '2m 48s + 1m 24s'")
    ap.add_argument('paths', nargs='*')
    a = ap.parse_intermixed_args()
    d = out_dir(a.cli, a.test)
    if a.action == 'save':
        txt = subprocess.run(['pbpaste'], capture_output=True, text=True).stdout
        p = os.path.join(d, f'turn{a.turn}.md')
        open(p, 'w', encoding='utf-8').write(txt)
        open(os.path.join(d, f'turn{a.turn}.ended'), 'w').write(datetime.now().strftime('%Y-%m-%dT%H:%M:%S'))
        print(f'saved {len(txt):,} characters to {p}')
        if a.worked:
            secs = worked_seconds(a.worked)
            open(os.path.join(d, f'turn{a.turn}.worked'), 'w').write(str(secs))
            print(f'turn {a.turn} worked {secs} s by Copilot\'s own timer')
    elif a.action == 'files':
        for p in a.paths:
            dst = os.path.join(d, 'artifacts', os.path.basename(p))
            shutil.move(p, dst)
            print('moved', os.path.basename(p))
    else:
        turns, arts = [], sorted(os.listdir(os.path.join(d, 'artifacts')))
        start = datetime.fromisoformat(open(os.path.join(d, 'started.txt')).read().strip())
        n = 1
        prev = start
        while os.path.exists(os.path.join(d, f'turn{n}.md')):
            md = open(os.path.join(d, f'turn{n}.md'), encoding='utf-8').read()
            end_p = os.path.join(d, f'turn{n}.ended')
            end = datetime.fromisoformat(open(end_p).read().strip()) if os.path.exists(end_p) else prev
            for name, body in inline_files(md).items():
                dst = os.path.join(d, 'artifacts', name)
                if not os.path.exists(dst):
                    open(dst, 'w', encoding='utf-8').write(body)
                    arts.append(name + ' (from the reply text)')
            wp = os.path.join(d, f'turn{n}.worked')
            secs = int(open(wp).read()) if os.path.exists(wp) else round((end - prev).total_seconds())
            turns.append({'turn': n, 'exit': 0, 'seconds': secs, 'timer': 'copilot' if os.path.exists(wp) else 'wall', 'session': None, 'usage': {}, 'final': md[:20000]})
            prev = end
            n += 1
        meta = {'cli': a.cli, 'test': a.test, 'model': a.model, 'effort': a.effort, 'cwd': 'Microsoft Copilot (Cowork) in Chrome',
                'started': start.strftime('%Y-%m-%dT%H:%M:%S'), 'seconds': sum(t['seconds'] for t in turns), 'wall_seconds': round((prev - start).total_seconds()), 'turns': turns,
                'artifacts': sorted(set(x.replace(' (from the reply text)', '') for x in arts)), 'key_access_suspects': [],
                'note': a.note, 'input_method': 'file contents pasted into the message (Copilot file uploads are blocked for this CCHMC account)'}
        json.dump(meta, open(os.path.join(d, 'meta.json'), 'w'), indent=1)
        print(f"{a.cli} {a.test}: {len(turns)} turns, {meta['seconds'] // 60} min, files: {meta['artifacts']}")


if __name__ == '__main__':
    main()
