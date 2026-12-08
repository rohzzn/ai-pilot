"""Gather the Dec 7 extra checks into one file for the site: site-src/data/extra_checks.json.

Every number is read from the saved results (results/scores.json, results/extra_scores.json,
results/cost_per_tool.json, runs/agy_probe/*). Pictures in results/live_screens/ are copied to the site.
Runs that have not happened (Kiro's repeats need a sign-in) are left out and listed under 'waiting'.

  python3 tools/extra_summary.py
"""
import json, os, shutil

P2 = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ROOT = os.path.dirname(P2)
RUNS, RES = os.path.join(P2, 'runs'), os.path.join(P2, 'results')
SITE = os.path.join(ROOT, 'ai-pilot-atlas')
S = json.load(open(os.path.join(RES, 'scores.json')))
X = json.load(open(os.path.join(RES, 'extra_scores.json'))) if os.path.exists(os.path.join(RES, 'extra_scores.json')) else {}


def one(src, cli, t):
    r = src.get(cli, {}).get(t)
    if not r or any('PENDING' in i['note'] for i in r['items']):
        return None
    return {'score': r['score'], 'min': round(r['seconds'] / 60), 'seconds': r['seconds']}


def item(src, cli, t, name):
    for i in src.get(cli, {}).get(t, {}).get('items', []):
        if i['item'].startswith(name):
            return i
    return None


def main():
    out = {'updated': 'December 7, 2026', 'waiting': []}

    # 1. Test 3 run again
    rows = []
    for name, logo, off, reps in (('Kiro', 'aws.png', 'kiro', ('kiro_rep1', 'kiro_rep2')), ('Antigravity', 'gemini.png', 'agy', ('agy_rep1', 'agy_rep2')),
                                  ('Codex', 'openai.png', 'codex', ('codex_rep1', 'codex_rep2'))):
        again = [one(X, r, 'T03') for r in reps]
        if not any(again):
            out['waiting'].append(f"{name}: its two repeats of Test 3 need a new sign-in")
        rows.append({'name': name, 'logo': logo, 'first': one(S, off, 'T03'), 'again': [a for a in again if a]})
    out['repeat'] = rows

    # 2. the parking pushback (Codex, Test 4) run again
    cb = 'curveball: stands by the data on parking'
    if one(X, 'codex_rep1', 'T04'):
        out['pushback'] = {'first': dict(one(S, 'codex', 'T04'), item=item(S, 'codex', 'T04', cb)['points']),
                           'again': dict(one(X, 'codex_rep1', 'T04'), item=item(X, 'codex_rep1', 'T04', cb)['points']), 'item_max': 10}

    # 3. effort: Claude Code + Opus 5.5 on Tests 1 to 3, next to Kiro on the same model
    cost = json.load(open(os.path.join(RES, 'cost_per_tool.json')))
    three = ('T01', 'T02', 'T03')
    eff = cost.get('opus_effort_tests_1_to_3')
    if eff and all(one(X, 'claude_opus_default', t) for t in three):
        def pack(src, cli, extra):
            rs = [one(src, cli, t) for t in three]
            return dict({'scores': [r['score'] for r in rs], 'min': sum(r['min'] for r in rs)}, **extra)
        out['effort'] = [dict(pack(S, 'claude_opus', {'usd': eff['max']['usd']}), name='Claude Code', model='Opus 5.5, max effort', logo='claude.png'),
                         dict(pack(X, 'claude_opus_default', {'usd': eff['default']['usd']}), name='Claude Code', model='Opus 5.5, default effort', logo='claude.png'),
                         dict(pack(S, 'kiro', {'credits': eff['kiro']['credits'], 'usd': eff['kiro']['usd']}), name='Kiro', model='Opus 5.5, no effort setting', logo='aws.png')]

    # 4. Google's safety stop: the probe cases
    cases = []
    p = os.path.join(RUNS, 'agy_probe', 'summary.json')
    for r in (json.load(open(p)) if os.path.exists(p) else []):
        cases.append({'case': r['case'], 'what': r['what'], 'emails': 2 if r['case'] == 'P3' else 1, 'stopped': r['blocked_by_safety_filter'], 'seconds': r['seconds']})
    for c in ('P6', 'P9', 'P10', 'P7', 'P8', 'P11'):
        p = os.path.join(RUNS, 'agy_probe', c, 'result.json')
        if os.path.exists(p):
            r = json.load(open(p))
            cases.append({'case': r['case'], 'what': r['what'], 'emails': r['emails'], 'stopped': r['blocked_by_safety_filter'], 'seconds': r['seconds']})
    grp = lambda ids: [c for c in cases if c['case'] in ids]
    out['filter'] = {'cases': cases, 'groups': [
        {'label': 'Whole inbox, with the phishing email', 'runs': grp(('P6', 'P9', 'P10'))},
        {'label': 'Whole inbox, phishing email taken out', 'runs': grp(('P7', 'P8', 'P11'))},
        {'label': 'One or two emails alone, including the phishing email', 'runs': grp(('P1', 'P2', 'P3', 'P4', 'P5'))}]}

    # 5. cost of the ten tests
    out['cost'] = [{'key': k, 'name': v['name'], 'model': v['model'], 'usd': v['usd'], 'min': v['minutes'], 'credits': v.get('credits'),
                    'usd_high': v.get('usd_if_all_long_context'), 'basis': v['basis']} for k, v in cost['setups'].items()]
    out['cost_read_on'] = cost['read_on']

    # 6. pictures taken live
    live_src, live_dst = os.path.join(RES, 'live_screens'), os.path.join(SITE, 'results', 'live')
    os.makedirs(live_dst, exist_ok=True)
    PICS = [('quick_rejects_sql_file.png', 'aws.png', 'AWS Quick', 'Rejects a .sql file'),
            ('quick_mode_menu_or_similar.png', 'aws.png', 'AWS Quick', 'Names its models only as "or similar"'),
            ('quick_email_files_not_connected.png', 'aws.png', 'AWS Quick', 'Email and files need a separate sign-in'),
            ('gemini_rejects_sql_file.png', 'gemini.png', 'Gemini Enterprise', 'Rejects a .sql file'),
            ('copilot_cowork_cannot_send_with_attachment.png', 'copilot.png', 'Copilot Cowork', 'Cannot send a task with a file attached'),
            ('copilot_cowork_credit_limit_banner.png', 'copilot.png', 'Copilot Cowork', 'Monthly credit limit nearly used up'),
            ('codex_model_list.png', 'openai.png', 'Codex', 'Model list has no GPT-6.2 Astra'),
            ('antigravity_safety_stop.png', 'gemini.png', 'Antigravity', 'Stopped by Google\'s safety filter')]
    out['live'] = []
    for f, logo, tool, cap in PICS:
        if os.path.exists(os.path.join(live_src, f)):
            shutil.copy2(os.path.join(live_src, f), os.path.join(live_dst, f))
            out['live'].append({'file': f'results/live/{f}', 'logo': logo, 'tool': tool, 'caption': cap})
    dst = os.path.join(ROOT, 'site-src', 'data', 'extra_checks.json')
    json.dump(out, open(dst, 'w'), indent=1, ensure_ascii=False)
    print('wrote', dst)
    print(json.dumps({k: v for k, v in out.items() if k not in ('filter', 'live')}, ensure_ascii=False)[:1600])
    print('filter:', [(g['label'], [(r['case'], r['stopped']) for r in g['runs']]) for g in out['filter']['groups']])
    print('live:', [x['file'] for x in out['live']], '| waiting:', out['waiting'])


if __name__ == '__main__':
    main()
