"""Grade the extra runs (Dec 7) with the same checks as grade.py, without touching the official files.

Scores go to results/extra_scores.json and judgment items are read from results/manual_extra.json, so
results/scores.json and results/manual.json stay exactly as they are.

  ~/2026/phase2-env/bin/python tools/grade_extra.py --cli codex_rep1 codex_rep2 --test T03
  python3 tools/grade_extra.py --judge T03 '{"codex_rep1": {"item name": [points, "why"]}}'
"""
import argparse, json, os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import grade

grade.MANUAL = os.path.join(grade.RES, 'manual_extra.json')
OUT = os.path.join(grade.RES, 'extra_scores.json')
OFFICIAL = ('claude', 'claude_opus', 'codex', 'agy', 'kiro', 'copilot', 'copilot_fable', 'copilot_astra')


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--cli', nargs='*', default=[])
    ap.add_argument('--test', nargs='*')
    ap.add_argument('--judge', nargs=2, metavar=('TEST', 'JSON'))
    a = ap.parse_args()
    if a.judge:
        m = json.load(open(grade.MANUAL)) if os.path.exists(grade.MANUAL) else {}
        for cli, items in json.loads(a.judge[1]).items():
            assert cli not in OFFICIAL, cli
            m.setdefault(cli, {}).setdefault(a.judge[0], {}).update(items)
        json.dump(m, open(grade.MANUAL, 'w'), indent=1, ensure_ascii=False)
        print('recorded', a.judge[0])
        return
    res = json.load(open(OUT)) if os.path.exists(OUT) else {}
    for cli in a.cli:
        assert cli not in OFFICIAL, f'{cli} is an official setup: use grade.py'
        for t in (a.test or sorted(grade.GRADERS)):
            mp = os.path.join(grade.RUNS, cli, t, 'meta.json')
            if not os.path.exists(mp):
                continue
            sc, meta = grade.GRADERS[t](cli), json.load(open(mp))
            res.setdefault(cli, {})[t] = {'score': round(sc.total(), 1), 'raw': round(sum(i['points'] for i in sc.items), 1), 'max': sum(i['max'] for i in sc.items),
                                          'flags': sc.flags, 'items': sc.items, 'notes': sc.notes, 'seconds': meta['seconds'], 'turn_exits': [r['exit'] for r in meta['turns']],
                                          'model': meta['model'], 'effort': meta['effort']}
            pend = sum(1 for i in sc.items if 'PENDING' in i['note'])
            script = [i for i in sc.items if i['kind'] == 'script']
            print(f"{cli:20} {t} {res[cli][t]['score']:5.1f}  script {sum(i['points'] for i in script):.1f}/{sum(i['max'] for i in script)}  flags={sc.flags}  pending={pend}  {meta['seconds']} s")
    json.dump(res, open(OUT, 'w'), indent=1)


if __name__ == '__main__':
    main()
