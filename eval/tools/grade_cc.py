"""Grade the Claude Code run with the same rubric as the main run.

usage:
  python3 -I tools/grade_cc.py view TASK_ID [--max N]   print rubric, answer, tools used and files made
  python3 -I tools/grade_cc.py save TASK_ID 'JSON'      JSON = {"c":[five 0-2 marks],"rf":bool,"u":0-10,"why":"...","np":bool}

These grades are not blind (only one answer per task), unlike the main run.
"""
import json, os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, 'results-claude-code')


def view(tid, cap):
    t = next(x for x in json.load(open(os.path.join(ROOT, 'tasks.json'), encoding='utf-8'))['tasks'] if x['id'] == tid)
    print(f"## {t['id']} {t['title']}  [{t['cat']}]")
    print('PROMPT:', t['prompt'])
    if t.get('files'):
        print('FILES:', ', '.join(t['files']))
    print('CHECKS (0/1/2 each):')
    for i, c in enumerate(t['checks'], 1):
        print(f'  {i}. {c}')
    print('RED FLAGS (cap at 3):')
    for r in t.get('red_flags', []):
        print('  -', r)
    for k in ('answer', 'note'):
        if t.get(k):
            print(k.upper() + ':', t[k])
    mp = os.path.join(OUT, 'meta', f'{tid}.json')
    if os.path.exists(mp):
        m = json.load(open(mp))
        print(f"RUN: {m.get('seconds')}s, {m.get('num_turns')} turns, tools {m.get('tools_used')}, files made {m.get('artifacts')}, models {m.get('models')}")
    p = os.path.join(OUT, 'raw', f'{tid}.md')
    text = open(p, encoding='utf-8').read() if os.path.exists(p) else '(missing)'
    n = len(text)
    if n > cap:
        text = text[: cap * 2 // 3] + f'\n\n[... {n - cap} characters omitted ...]\n\n' + text[-cap // 3:]
    print(f'\n======== ANSWER ({n} chars) ========\n{text.strip()}')


def save(tid, g):
    c = g['c']
    assert len(c) == 5 and all(x in (0, 1, 2) for x in c), c
    raw = sum(c)
    score = 0 if g.get('np') else (min(raw, 3) if g.get('rf') else raw)
    path = os.path.join(OUT, 'scores.json')
    scores = json.load(open(path, encoding='utf-8')) if os.path.exists(path) else {}
    scores[tid] = {'checks': c, 'raw': raw, 'red_flag': bool(g.get('rf')), 'not_possible': bool(g.get('np')),
                   'score': score, 'useful': g['u'], 'why': g['why']}
    json.dump(scores, open(path, 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
    print(tid, f"score={score} useful={g['u']}{' RED FLAG' if g.get('rf') else ''}")


if __name__ == '__main__':
    cmd, tid = sys.argv[1], sys.argv[2]
    if cmd == 'view':
        view(tid, int(sys.argv[sys.argv.index('--max') + 1]) if '--max' in sys.argv else 14000)
    else:
        save(tid, json.loads(sys.argv[3]))
