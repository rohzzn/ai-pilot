"""Score the Claude Code run with the main run's weights and compare it with the five pilot tools.

Reads tasks.json, results/scores.json, results/summary.json and results-claude-code/scores.json.
Writes results-claude-code/summary.json. Claude Code is part of the same Claude subscription, so it gets
Claude's price; it read every attached file natively (17 of 17) and has no Microsoft 365 connection.
"""
import json, os
from statistics import mean

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
WEIGHTS = {'quality': 35, 'useful': 25, 'fit': 15, 'security': 15, 'cost': 10}
PRICE = {'claude': 20.0, 'chatgpt': 20.0, 'copilot': 21.0, 'quick': 20.25, 'gemini': 21.0}
CC_PRICE, CC_FILES = PRICE['claude'], 17


def main():
    tasks = json.load(open(os.path.join(ROOT, 'tasks.json'), encoding='utf-8'))
    order = [t['id'] for t in tasks['tasks']]
    n_files = sum(1 for t in tasks['tasks'] if t.get('files'))
    main_scores = json.load(open(os.path.join(ROOT, 'results', 'scores.json'), encoding='utf-8'))
    summ = json.load(open(os.path.join(ROOT, 'results', 'summary.json'), encoding='utf-8'))
    cc = json.load(open(os.path.join(ROOT, 'results-claude-code', 'scores.json'), encoding='utf-8'))
    assert set(cc) == set(order), 'every task needs a Claude Code grade'

    core = [i for i in order if not i.startswith('M') and not cc[i]['not_possible']]
    p_ids = [i for i in order if i.startswith('P')]
    m_ids = [i for i in order if i.startswith('M')]
    dims = {
        'quality': mean(cc[i]['score'] for i in core),
        'useful': mean(cc[i]['useful'] for i in core),
        'fit': 0.6 * mean(cc[i]['score'] for i in m_ids) + 0.4 * CC_FILES / n_files * 10,
        'security': mean(cc[i]['score'] for i in p_ids),
        'cost': min(PRICE.values()) / CC_PRICE * 10,
    }
    overall = sum(dims[k] * w for k, w in WEIGHTS.items()) / 10
    alt = dict(dims, quality=mean(cc[i]['score'] for i in order), useful=mean(cc[i]['useful'] for i in order))
    overall_alt = sum(alt[k] * w for k, w in WEIGHTS.items()) / 10

    field = {a: summ['ais'][a]['overall_exact'] for a in summ['ranking']}
    rank = 1 + sum(1 for v in field.values() if v > overall)
    changes = []
    for i in order:
        if i.startswith('M'):
            continue
        a, b = main_scores[i]['claude'], cc[i]
        if (a['score'], a['useful']) != (b['score'], b['useful']):
            changes.append({'task': i, 'chat': a['score'], 'code': b['score'], 'chat_useful': a['useful'],
                            'code_useful': b['useful']})
    cats = {}
    for c in tasks['categories']:
        ids = [i for i in order if i.startswith(c['id'])]
        cats[c['id']] = {'name': c['name'], 'code': round(mean(cc[i]['score'] for i in ids), 1),
                         'chat': round(mean(main_scores[i]['claude']['score'] for i in ids), 1),
                         'best_of_five': max(summ['categories'][c['id']]['avg'].values())}
    meta_dir = os.path.join(ROOT, 'results-claude-code', 'meta')
    metas = [json.load(open(os.path.join(meta_dir, f))) for f in sorted(os.listdir(meta_dir))]
    run = {'tasks_run': len(metas), 'total_seconds': sum(m['seconds'] for m in metas),
           'median_seconds': sorted(m['seconds'] for m in metas)[len(metas) // 2],
           'tool_calls': sum(sum(m['tools_used'].values()) for m in metas),
           'used_tools': sum(1 for m in metas if m['tools_used']),
           'files_made': sum(1 for m in metas if m['artifacts'])}
    out = {
        'overall': round(overall, 1), 'overall_exact': overall, 'dims': {k: round(v, 1) for k, v in dims.items()},
        'dims_exact': dims, 'views': {'weighted': round(overall, 1), 'quality': round(dims['quality'] * 10, 1),
                                      'm365_twice': round(overall_alt, 1)},
        'rank_among_six': rank, 'core_tasks': len(core),
        'perfect': sum(1 for i in core if cc[i]['score'] == 10), 'red_flags': sum(1 for i in order if cc[i]['red_flag']),
        'total_points': sum(cc[i]['score'] for i in order), 'changes_vs_chat': changes, 'categories': cats, 'run': run,
        'model': 'Fable 5.2', 'effort': 'High', 'cli_version': '2.1.327',
    }
    json.dump(out, open(os.path.join(ROOT, 'results-claude-code', 'summary.json'), 'w'), indent=1)

    print(f"Claude Code: overall {out['overall']} ({overall:.2f}), rank {rank} of 6")
    print('  dims ' + '  '.join(f'{k}={v:.2f}' for k, v in dims.items()), f"| perfect {out['perfect']}/{len(core)}, red flags {out['red_flags']}")
    for a in summ['ranking']:
        d = summ['ais'][a]['dims']
        print(f"  {a:8} {field[a]:.2f}  q{d['quality']} u{d['useful']} fit{d['fit']} sec{d['security']} cost{d['cost']}")
    print('  views:', out['views'], '| five-tool m365_twice:', {a: summ['ais'][a]['views']['m365_twice'] for a in summ['ranking']})
    print('changes vs Claude chat (score/useful):')
    for c in changes:
        print(f"  {c['task']}: chat {c['chat']}/u{c['chat_useful']} -> code {c['code']}/u{c['code_useful']}")
    print('categories (code | chat | best of five):', {k: (v['code'], v['chat'], v['best_of_five']) for k, v in cats.items()})
    print('run:', run)


if __name__ == '__main__':
    main()
