"""Save blind grades for one task and unblind them into results/scores.json.

usage: python3 -I tools/grade_save.py TASK_ID 'JSON'
JSON maps each letter to {"c":[five 0-2 marks], "rf":true|false, "u":0-10, "why":"one line"}
and may carry "np": true when the tool could not do the task at all.
"""
import json, os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def main():
    tid, payload = sys.argv[1], json.loads(sys.argv[2])
    key = json.load(open(os.path.join(ROOT, 'results', '.blind.json')))[tid]
    path = os.path.join(ROOT, 'results', 'scores.json')
    scores = json.load(open(path, encoding='utf-8')) if os.path.exists(path) else {}
    out = {}
    for letter, g in payload.items():
        c = g['c']
        assert len(c) == 5 and all(x in (0, 1, 2) for x in c), (letter, c)
        raw = sum(c)
        score = min(raw, 3) if g.get('rf') else raw
        if g.get('np'):
            score = 0
        out[key[letter]] = {
            'checks': c, 'raw': raw, 'red_flag': bool(g.get('rf')), 'not_possible': bool(g.get('np')),
            'score': score, 'useful': g['u'], 'why': g['why'], 'blind': letter,
        }
    scores[tid] = out
    json.dump(scores, open(path, 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
    print(tid, ' '.join(f"{ai}={v['score']}/u{v['useful']}{'!' if v['red_flag'] else ''}" for ai, v in out.items()))


if __name__ == '__main__':
    main()
