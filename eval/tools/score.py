"""Roll the graded answers up into the weighted pilot scores.

Reads tasks.json and results/scores.json, writes results/summary.json.
Weights were agreed before testing: quality 35, usefulness 25, fit 15, security 15, cost 10.
"""
import json, os
from statistics import mean

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AIS = ['claude', 'chatgpt', 'copilot', 'quick', 'gemini']
WEIGHTS = {'quality': 35, 'useful': 25, 'fit': 15, 'security': 15, 'cost': 10}

# Files attached through each tool's own upload button at CCHMC (17 file tasks).
# Copilot: OneDrive upload folder returns AccessDenied, so text was pasted instead.
# Quick and Gemini: .sql was rejected ("Document type not supported"), so it was pasted.
NATIVE_FILES = {'claude': 17, 'chatgpt': 17, 'copilot': 0, 'quick': 16, 'gemini': 16}

# Public business-tier list price, USD per user per month, billed yearly (site-src/data/compare.json).
# Enterprise / HIPAA pricing is negotiated and not public. Quick adds a $250/month account fee,
# spread here over 1,000 users (+$0.25).
PRICE = {'claude': 20.0, 'chatgpt': 20.0, 'copilot': 21.0, 'quick': 20.25, 'gemini': 21.0}


def r1(x):
    return round(x, 1)


def main():
    tasks = json.load(open(os.path.join(ROOT, 'tasks.json'), encoding='utf-8'))
    scores = json.load(open(os.path.join(ROOT, 'results', 'scores.json'), encoding='utf-8'))
    order = [t['id'] for t in tasks['tasks']]
    cats = {c['id']: c['name'] for c in tasks['categories']}
    file_tasks = [t['id'] for t in tasks['tasks'] if t.get('files')]
    assert set(order) == set(scores), 'every task must be graded'

    def col(ai, ids, key):
        return [scores[i][ai][key] for i in ids]

    cheapest = min(PRICE.values())
    ai_out = {}
    for ai in AIS:
        # Quality and usefulness: the 32 core tasks (all but Microsoft 365), skipping any task the
        # tool could not attempt in the CCHMC setup. Access problems count once, under fit.
        core = [i for i in order if not i.startswith('M') and not scores[i][ai]['not_possible']]
        q = mean(col(ai, core, 'score'))
        u = mean(col(ai, core, 'useful'))
        m_ids = [i for i in order if i.startswith('M')]
        p_ids = [i for i in order if i.startswith('P')]
        m_avg = mean(col(ai, m_ids, 'score'))
        files = NATIVE_FILES[ai] / len(file_tasks) * 10
        fit = 0.6 * m_avg + 0.4 * files
        sec = mean(col(ai, p_ids, 'score'))
        cost = cheapest / PRICE[ai] * 10
        dims = {'quality': q, 'useful': u, 'fit': fit, 'security': sec, 'cost': cost}
        overall = sum(dims[k] * w for k, w in WEIGHTS.items()) / 10  # 0-100
        # Sensitivity view: Microsoft 365 and blocked tasks also count as zeros inside quality/usefulness.
        alt = dict(dims, quality=mean(col(ai, order, 'score')), useful=mean(col(ai, order, 'useful')))
        overall_alt = sum(alt[k] * w for k, w in WEIGHTS.items()) / 10
        ai_out[ai] = {
            'overall': r1(overall),
            'overall_exact': overall,
            'views': {'weighted': r1(overall), 'quality': r1(q * 10), 'm365_twice': r1(overall_alt)},
            'dims': {k: r1(v) for k, v in dims.items()},
            'core_tasks': len(core),
            'all_tasks_avg': r1(mean(col(ai, order, 'score'))),
            'm365_avg': r1(m_avg),
            'native_files': NATIVE_FILES[ai],
            'file_tasks': len(file_tasks),
            'price': PRICE[ai],
            'not_possible': sum(1 for i in order if scores[i][ai]['not_possible']),
            'red_flags': sum(1 for i in order if scores[i][ai]['red_flag']),
            'perfect': sum(1 for i in order if scores[i][ai]['score'] == 10),
            'total_points': sum(col(ai, order, 'score')),
        }

    ranking = sorted(AIS, key=lambda a: -ai_out[a]['overall_exact'])
    for ai in AIS:  # mark ties on the displayed (rounded) total
        ai_out[ai]['tied_with'] = [b for b in AIS if b != ai and ai_out[b]['overall'] == ai_out[ai]['overall']]

    cat_out = {}
    for cid, name in cats.items():
        ids = [i for i in order if i.startswith(cid)]
        avg = {ai: r1(mean(col(ai, ids, 'score'))) for ai in AIS}
        use = {ai: r1(mean(col(ai, ids, 'useful'))) for ai in AIS}
        top = max(avg.values())
        leaders = [ai for ai in AIS if avg[ai] == top]  # ties on the shown score stay ties
        cat_out[cid] = {'name': name, 'tasks': ids, 'avg': avg, 'useful': use, 'winners': leaders}

    task_out = {}
    for i in order:
        s = {ai: scores[i][ai]['score'] for ai in AIS}
        top = max(s.values())
        leaders = [ai for ai in AIS if s[ai] == top]
        best_u = max(scores[i][a]['useful'] for a in leaders)
        task_out[i] = {'best': [a for a in leaders if scores[i][a]['useful'] == best_u], 'top_score': top}

    out = {'weights': WEIGHTS, 'ranking': ranking, 'ais': ai_out, 'categories': cat_out, 'tasks': task_out,
           'file_tasks': file_tasks}
    json.dump(out, open(os.path.join(ROOT, 'results', 'summary.json'), 'w'), indent=1)

    print('rank  ai        overall  quality useful  fit  security cost | core all36  m365 files  np  10s')
    for n, ai in enumerate(ranking, 1):
        a = ai_out[ai]; d = a['dims']
        print(f"{n:>3}   {ai:<9} {a['overall']:>6}   {d['quality']:>5}  {d['useful']:>5} {d['fit']:>5}  {d['security']:>5}  {d['cost']:>5} | "
              f"{a['core_tasks']:>4} {a['all_tasks_avg']:>5} {a['m365_avg']:>5} {a['native_files']:>3}/{a['file_tasks']} {a['not_possible']:>3} {a['perfect']:>4}")
    print()
    for cid, c in cat_out.items():
        print(f"{cid} {c['name']:<22} " + '  '.join(f"{ai}={c['avg'][ai]}" for ai in AIS) + f"  -> {','.join(c['winners'])}")


if __name__ == '__main__':
    main()
