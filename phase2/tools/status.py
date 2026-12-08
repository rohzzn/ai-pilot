"""Write site-src/data/phase2_status.json: which test is done, running, queued or blocked for each CLI, with timings
and the automatically graded share of each score (the judgment items are added after reading the outputs)."""
import json, os, re, time

P2 = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = os.path.join(os.path.dirname(P2), 'site-src', 'data', 'phase2_status.json')
TESTS = [f'T{i:02d}' for i in range(1, 11)]
CLIS = [
 {'key': 'claude', 'name': 'Claude Code', 'vendor': 'Anthropic', 'logo': 'claude.png', 'model': 'Claude Fable 5.2 · command line', 'setting': 'effort max'},
 {'key': 'claude_opus', 'name': 'Claude Code + Opus 5.5', 'vendor': 'Anthropic', 'logo': 'claude.png', 'model': 'Claude Opus 5.5 · command line', 'setting': 'effort max',
  'extra': True, 'note': 'Extra comparison run, Dec 4: the same tool and settings as the row above, with only the model changed.'},
 {'key': 'codex', 'name': 'Codex', 'vendor': 'OpenAI', 'logo': 'openai.png', 'model': 'GPT-6.2 Sol · command line', 'setting': 'reasoning max'},
 {'key': 'agy', 'name': 'Antigravity', 'vendor': 'Google', 'logo': 'gemini.png', 'model': 'Gemini 4 Neon · command line', 'setting': 'XHigh'},
 {'key': 'kiro', 'name': 'Kiro', 'vendor': 'AWS', 'logo': 'aws.png', 'model': 'Claude Opus 5.5 · command line', 'setting': 'single setting'},
 {'key': 'copilot_fable', 'name': 'Copilot + Claude Fable 5.2', 'vendor': 'Microsoft', 'logo': 'copilot.png', 'model': 'Claude Fable 5.2 · Cowork in the browser', 'setting': 'Max'},
 {'key': 'copilot_astra', 'name': 'Copilot + GPT 6.2 Astra', 'vendor': 'Microsoft', 'logo': 'copilot.png', 'model': 'GPT 6.2 Astra · Cowork in the browser', 'setting': 'Max'},
]
# Copilot can't take these: CCHMC blocks file uploads in Copilot, and the files are too big to paste into a message.
COPILOT_BLOCKED = {'T04': 'files too big to paste (306 KB)', 'T07': 'files too big to paste (20 MB)', 'T08': 'files too big to paste (804 KB)',
                   'T09': 'files too big to paste (646 KB)', 'T10': 'files too big to paste (47 MB)'}


def main():
    scores = {}
    sp = os.path.join(P2, 'results', 'scores.json')
    if os.path.exists(sp):
        scores = json.load(open(sp))
    out = {'updated': time.strftime('%b %-d, %-I:%M %p'), 'tests': TESTS, 'clis': []}
    for c in CLIS:
        cells = {}
        for t in TESTS:
            d = os.path.join(P2, 'runs', c['key'], t)
            if os.path.exists(os.path.join(d, 'LIMIT')):
                cells[t] = {'state': 'blocked', 'why': open(os.path.join(d, 'LIMIT')).read().strip(), 'label': 'Limit hit'}
            elif os.path.exists(os.path.join(d, 'meta.json')):
                m = json.load(open(os.path.join(d, 'meta.json')))
                s = scores.get(c['key'], {}).get(t)
                auto = round(sum(i['points'] for i in s['items'] if 'PENDING' not in i['note']), 1) if s else None
                auto_max = sum(i['max'] for i in s['items'] if 'PENDING' not in i['note']) if s else None
                final = bool(s) and not any('PENDING' in i['note'] for i in s['items'])
                cells[t] = {'state': 'done', 'minutes': round(m['seconds'] / 60), 'auto': auto, 'auto_max': auto_max, 'flags': (s or {}).get('flags', []),
                            'score': s['score'] if final else None, 'weight': s['weight'] if s else None}
                if s:  # points from script checks alone (judgment items left out), for the script-only view of the ranking
                    sk = [i for i in s['items'] if i.get('kind') != 'judgment']
                    cells[t]['script'] = [round(sum(i['points'] for i in sk), 2), sum(i['max'] for i in sk)]
                    cells[t]['max'] = sum(i['max'] for i in s['items'])
            elif c['key'].startswith('copilot') and t in COPILOT_BLOCKED:
                cells[t] = {'state': 'blocked', 'why': 'uploads blocked; ' + COPILOT_BLOCKED[t]}
            elif os.path.exists(os.path.join(d, 'turn1.out')):
                n = max(int(f[4:-4]) for f in os.listdir(d) if f.startswith('turn') and f.endswith('.out'))
                cells[t] = {'state': 'running', 'turn': n}
                first = os.stat(os.path.join(d, 'turn1.out'))
                if time.time() - os.path.getmtime(os.path.join(d, f'turn{n}.out')) < 1800:  # still being written: say how long the test has been going
                    cells[t]['so_far'] = round((time.time() - getattr(first, 'st_birthtime', first.st_mtime)) / 60)
            elif os.path.exists(os.path.join(d, 'started.txt')):
                n = 1 + sum(1 for f in os.listdir(d) if re.fullmatch(r'turn\d+\.md', f))
                cells[t] = {'state': 'running', 'turn': n}
            else:
                cells[t] = {'state': 'ready'}
        extra = {}
        if c['key'].startswith('copilot'):
            extra['blocked'] = (f"Tests {', '.join(str(int(t[1:])) for t in sorted(COPILOT_BLOCKED))} can't run: CCHMC blocks file uploads "
                                "in Copilot, and those files are too big to paste into a message.")
        lim = [t for t, v in cells.items() if v.get('label') == 'Limit hit']
        if lim:
            extra['blocked'] = (f"Test{'s' if len(lim) > 1 else ''} {' and '.join(str(int(t[1:])) for t in lim)} stopped when the Claude plan hit a usage limit "
                                f"({cells[lim[0]]['why'][:120]}).")
        if not any(os.path.isdir(os.path.join(P2, 'runs', c['key'], t)) for t in TESTS) and c.get('extra'):
            continue  # an extra row only appears once its run has started
        ran = [v for v in cells.values() if v.get('script')]
        if ran:
            extra['script'] = {'tests': len(ran), 'points': round(sum(v['script'][0] for v in ran), 1), 'max': sum(v['script'][1] for v in ran),
                               'all_max': sum(v['max'] for v in ran),
                               'minutes': sum(v['minutes'] for v in ran)}
        fin = [v for v in cells.values() if v.get('score') is not None]
        if fin:
            extra['summary'] = {'tests': len(fin), 'mean': round(sum(v['score'] for v in fin) / len(fin), 1),
                                'weighted': round(sum(v['score'] * v['weight'] for v in fin) / sum(v['weight'] for v in fin), 1),
                                'minutes': sum(v['minutes'] for v in fin),
                                'script_pct': round(100 * sum(v['script'][0] for v in fin) / sum(v['script'][1] for v in fin), 1),
                                'low': min(v['score'] for v in fin), 'flags': sum(1 for v in fin if v.get('flags'))}
        out['clis'].append({**c, **extra, 'cells': cells})
    json.dump(out, open(SITE, 'w'), indent=1)
    print('wrote', SITE)


if __name__ == '__main__':
    main()
