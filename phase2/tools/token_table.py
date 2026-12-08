"""Token counts for every Phase 2 test, from the saved run logs (Dec 7). No new runs.

  python3 tools/token_table.py   -> results/tokens_per_test.json and printed tables

What each tool's log holds
  Claude Code   modelUsage in its result record: input, cache-write, cache-read and output tokens for every model the
                session used (the main model, its sub-agents and the small helper model).
  Codex         usage in turn.completed: input (of which cached), output (of which reasoning).
  Antigravity   usage in its JSON reply: input, cache-read, output (of which thinking).
  Kiro          no token counts. Only credits per message and how full the context window was at the end.
  Copilot       nothing (a web app); only its credit meter, read off the page.
All three token logs are running totals for a session, so a test's count is the last record of each session.

Columns, made comparable across tools
  new      input tokens the model had not seen before in that session (for Claude Code this includes cache writes)
  reread   input tokens served from the cache (the conversation so far, sent again on every step)
  output   tokens the model wrote, including its thinking
"""
import collections, json, os, re

P2 = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RUNS, RES = os.path.join(P2, 'runs'), os.path.join(P2, 'results')
TESTS = [f'T{i:02d}' for i in range(1, 11)]


def turn_files(cli, t):
    for n in (1, 2, 3):
        p = os.path.join(RUNS, cli, t, f'turn{n}.out')
        if os.path.exists(p):
            yield p


def claude(cli, t):
    last = {}
    for p in turn_files(cli, t):
        for line in open(p, encoding='utf-8', errors='replace'):
            if '"type":"result"' in line:
                r = json.loads(line)
                last[r.get('session_id')] = r
    c = collections.Counter()
    for r in last.values():
        for model, u in (r.get('modelUsage') or {}).items():
            c['new'] += (u.get('inputTokens') or 0) + (u.get('cacheCreationInputTokens') or 0)
            c['reread'] += u.get('cacheReadInputTokens') or 0
            c['output'] += u.get('outputTokens') or 0
    return dict(c) if last else None


def last_usage(cli, t):
    last = {}
    for x in json.load(open(os.path.join(RUNS, cli, t, 'meta.json')))['turns']:
        u = x.get('usage') or {}
        if u:
            last[x.get('session')] = u
    return list(last.values())


def codex(cli, t):
    c = collections.Counter()
    for u in last_usage(cli, t):
        c['new'] += (u.get('input_tokens') or 0) - (u.get('cached_input_tokens') or 0)
        c['reread'] += u.get('cached_input_tokens') or 0
        c['output'] += u.get('output_tokens') or 0
        c['thinking'] += u.get('reasoning_output_tokens') or 0
    return dict(c) if c else None


def agy(cli, t):
    c = collections.Counter()
    for u in last_usage(cli, t):
        u = u.get('usage') or {}
        c['new'] += u.get('input_tokens') or 0
        c['reread'] += u.get('cache_read_tokens') or 0
        c['output'] += u.get('output_tokens') or 0
        c['thinking'] += u.get('thinking_tokens') or 0
    return dict(c) if c else None


def kiro(cli, t):
    credits, ctx = 0.0, None
    for p in turn_files(cli, t):
        for line in open(p, encoding='utf-8', errors='replace'):
            if '"type":"metadata"' in line.replace(' ', '') or '"meteringUsage"' in line:
                try:
                    d = json.loads(line).get('data') or {}
                except Exception:
                    continue
                if 'meteringUsage' in d:
                    credits += sum(float(x.get('value', 0)) for x in d['meteringUsage'])
                    ctx = d.get('contextUsagePercentage', ctx)
    return {'credits': round(credits, 2), 'context_pct_at_end': round(ctx, 1) if ctx is not None else None}


READ = {'claude': claude, 'claude_opus': claude, 'claude_opus_default': claude, 'codex': codex, 'codex_rep1': codex, 'codex_rep2': codex,
        'agy': agy, 'agy_rep1': agy, 'agy_rep2': agy, 'kiro': kiro, 'kiro_rep1': kiro, 'kiro_rep2': kiro}
NAMES = {'claude': 'Claude Code + Fable 5.2 (max)', 'claude_opus': 'Claude Code + Opus 5.5 (max)', 'codex': 'Codex + GPT-6.2 Sol (max)',
         'agy': 'Antigravity + Gemini 4 Neon (XHigh)', 'kiro': 'Kiro + Opus 5.5', 'claude_opus_default': 'Claude Code + Opus 5.5 (default effort)',
         'codex_rep1': 'Codex, repeat 1', 'codex_rep2': 'Codex, repeat 2', 'agy_rep1': 'Antigravity, repeat 1', 'agy_rep2': 'Antigravity, repeat 2',
         'kiro_rep1': 'Kiro, repeat 1', 'kiro_rep2': 'Kiro, repeat 2'}


def fmt(n):
    return f'{n / 1e6:.2f}M' if n >= 1e6 else f'{n / 1e3:.0f}k'


def main():
    out = {}
    for cli, fn in READ.items():
        for t in TESTS:
            if os.path.exists(os.path.join(RUNS, cli, t, 'meta.json')):
                r = fn(cli, t)
                if r:
                    if 'new' in r:
                        r['total'] = r['new'] + r['reread'] + r['output']
                    r['seconds'] = json.load(open(os.path.join(RUNS, cli, t, 'meta.json')))['seconds']
                    out.setdefault(cli, {})[t] = r
    json.dump({'names': NAMES, 'runs': out}, open(os.path.join(RES, 'tokens_per_test.json'), 'w'), indent=1)
    official = ('claude', 'claude_opus', 'agy', 'codex')
    print('TOTALS, ten tests')
    for cli in official:
        tot = collections.Counter()
        for r in out[cli].values():
            tot.update({k: v for k, v in r.items() if k != 'seconds'})
        print(f"  {NAMES[cli]:38} new {fmt(tot['new']):>8}  reread {fmt(tot['reread']):>9}  output {fmt(tot['output']):>8}  total {fmt(tot['total']):>9}"
              + (f"  (thinking {fmt(tot['thinking'])})" if tot.get('thinking') else ''))
    k = out['kiro']
    print(f"  {NAMES['kiro']:38} no token counts; {sum(r['credits'] for r in k.values()):.1f} credits")
    print('\nPER TEST: total tokens (output tokens)')
    print('  test  ' + ''.join(f'{c:>22}' for c in official) + '        kiro credits (context at end)')
    for t in TESTS:
        row = ''.join(f"{fmt(out[c][t]['total']) + ' (' + fmt(out[c][t]['output']) + ')':>22}" for c in official)
        print(f"  {t}   {row}        {k[t]['credits']:6.1f} ({k[t]['context_pct_at_end']}%)")
    print('\nEXTRA RUNS')
    for cli in READ:
        if cli in official or cli == 'kiro' or cli not in out:
            continue
        for t, r in out[cli].items():
            print(f"  {NAMES[cli]:40} {t}  " + (f"total {fmt(r['total'])}, output {fmt(r['output'])}" if 'total' in r else f"{r['credits']} credits, context {r['context_pct_at_end']}% at end"))


if __name__ == '__main__':
    main()
