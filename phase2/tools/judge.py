"""Record judgment (manual) scores in results/manual.json, which grade.py reads.
usage: python judge.py T01 '{"claude": {"item name": [points, "why"], ...}, ...}'"""
import json, os, sys
P = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'results', 'manual.json')
test, data = sys.argv[1], json.loads(sys.argv[2])
m = json.load(open(P)) if os.path.exists(P) else {}
for cli, items in data.items():
    m.setdefault(cli, {}).setdefault(test, {}).update(items)
json.dump(m, open(P, 'w'), indent=1, ensure_ascii=False)
print('recorded', test, 'for', ', '.join(data))
