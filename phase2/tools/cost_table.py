"""What the ten harder tests cost in each tool, from the saved run logs (Dec 7). No new runs.

  python3 tools/cost_table.py   -> results/cost_per_tool.json and a printed table

Where the number comes from
  Claude Code   the CLI's own total_cost_usd for every message (it prices its tokens at Anthropic's list rates).
  Codex         the token counts in its log x OpenAI's list price for GPT-6.2 Sol.
  Antigravity   the token counts in its log x Google's list price for Gemini 4 Neon.
  Kiro          its own metering lines (credits) x Kiro's price for an added credit.
Claude Code, Codex and Antigravity report running totals for a test: the figure after the follow-up message already
includes the first message (checked: every later figure is larger, and Claude Code's own $92.70 for Test 10 is its
last figure). So a test's cost is the last figure of each session, not the sum over messages. Kiro meters each message
separately, so its credits are added up.
List prices were read from the vendors' pricing pages on Dec 7, 2026 (PRICES below). They are public list prices,
not what CCHMC pays: Kiro and the chat tools are bought by seat or credit pool, and contract prices differ.
"""
import collections, json, os, re

P2 = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RUNS, RES = os.path.join(P2, 'runs'), os.path.join(P2, 'results')
TESTS = [f'T{i:02d}' for i in range(1, 11)]
PRICES = {'codex': {'model': 'GPT-6.2 Sol', 'input': 2.00, 'cached': 0.10, 'output': 10.00, 'long_input': 4.00, 'long_cached': 0.20, 'long_output': 15.00,
                    'source': 'https://developers.openai.com/api/docs/pricing', 'note': 'per 1M tokens; the long rates apply to requests over 272K input tokens'},
          'agy': {'model': 'Gemini 4 Neon', 'input': 3.00, 'cached': 0.15, 'output': 15.00,
                  'source': 'https://aistudio.google.com/docs/pricing', 'note': 'per 1M tokens; output includes thinking tokens'},
          'kiro': {'model': 'Claude Opus 5.5 in Kiro', 'credit': 0.04, 'source': 'https://kiro.dev/pricing/',
                   'note': 'per added credit; a $20 seat includes 500 to 1,000 credits'}}


def turn_files(cli, t):
    for n in (1, 2, 3):
        p = os.path.join(RUNS, cli, t, f'turn{n}.out')
        if os.path.exists(p):
            yield p


def claude(cli, tests=TESTS):
    per, mu = {}, collections.Counter()
    for t in tests:
        last = {}                                   # session id -> its last (running-total) result record
        for p in turn_files(cli, t):
            for line in open(p, encoding='utf-8', errors='replace'):
                if '"type":"result"' in line:
                    r = json.loads(line)
                    last[r.get('session_id')] = r
        per[t] = round(sum(r.get('total_cost_usd') or 0 for r in last.values()), 2)
        for r in last.values():
            for u in (r.get('modelUsage') or {}).values():
                mu['output'] += u.get('outputTokens') or 0
                mu['input'] += (u.get('inputTokens') or 0) + (u.get('cacheCreationInputTokens') or 0)
                mu['cached'] += u.get('cacheReadInputTokens') or 0
    return {'usd': round(sum(per.values()), 2), 'per_test': per, 'tokens': dict(mu), 'basis': "the tool's own cost figure"}


def last_usage(cli, t):
    """The last usage record of each session in a test (the counts are running totals for the session)."""
    last = {}
    for x in json.load(open(os.path.join(RUNS, cli, t, 'meta.json')))['turns']:
        u = x.get('usage') or {}
        if cli == 'agy':
            u = u.get('usage') or {}
        if u:
            last[x.get('session')] = u
    return list(last.values())


def codex():
    pr, per, tot = PRICES['codex'], {}, collections.Counter()
    hi = 0.0
    for t in TESTS:
        c = 0.0
        for u in last_usage('codex', t):
            i, ca, o = u.get('input_tokens') or 0, u.get('cached_input_tokens') or 0, u.get('output_tokens') or 0
            c += ((i - ca) * pr['input'] + ca * pr['cached'] + o * pr['output']) / 1e6
            hi += ((i - ca) * pr['long_input'] + ca * pr['long_cached'] + o * pr['long_output']) / 1e6
            tot['input'] += i - ca; tot['cached'] += ca; tot['output'] += o
        per[t] = round(c, 2)
    return {'usd': round(sum(per.values()), 2), 'usd_if_all_long_context': round(hi, 2), 'per_test': per, 'tokens': dict(tot), 'basis': 'tokens in its log × list price'}


def agy():
    pr, per, tot = PRICES['agy'], {}, collections.Counter()
    for t in TESTS:
        c = 0.0
        for u in last_usage('agy', t):
            i, ca, o = u.get('input_tokens') or 0, u.get('cache_read_tokens') or 0, u.get('output_tokens') or 0
            c += (i * pr['input'] + ca * pr['cached'] + o * pr['output']) / 1e6
            tot['input'] += i; tot['cached'] += ca; tot['output'] += o
        per[t] = round(c, 2)
    return {'usd': round(sum(per.values()), 2), 'per_test': per, 'tokens': dict(tot), 'basis': 'tokens in its log × list price'}


def kiro():
    per = {}
    for t in TESTS:
        c = 0.0
        for p in turn_files('kiro', t):
            for line in open(p, encoding='utf-8', errors='replace'):
                for blob in re.findall(r'"meteringUsage"\s*:\s*(\[.*?\])', line):
                    c += sum(float(x.get('value', 0)) for x in json.loads(blob))
        per[t] = round(c, 2)
    credits = round(sum(per.values()), 1)
    return {'credits': credits, 'usd': round(credits * PRICES['kiro']['credit'], 2), 'per_test_credits': per, 'basis': "its own credit meter × the price of an added credit"}


def seconds(cli, tests=TESTS):
    return sum(json.load(open(os.path.join(RUNS, cli, t, 'meta.json')))['seconds'] for t in tests)


def minutes(cli, tests=TESTS):
    """Minutes the way the Results page totals them: each test rounded to the minute, then added."""
    return sum(round(json.load(open(os.path.join(RUNS, cli, t, 'meta.json')))['seconds'] / 60) for t in tests)


def main():
    out = {'prices': PRICES, 'read_on': '2026-12-07', 'setups': {
        'claude': dict(claude('claude'), name='Claude Code', model='Claude Fable 5.2, max effort', minutes=minutes('claude')),
        'claude_opus': dict(claude('claude_opus'), name='Claude Code', model='Claude Opus 5.5, max effort', minutes=minutes('claude_opus')),
        'agy': dict(agy(), name='Antigravity', model='Gemini 4 Neon, XHigh', minutes=minutes('agy')),
        'codex': dict(codex(), name='Codex', model='GPT-6.2 Sol, max effort', minutes=minutes('codex')),
        'kiro': dict(kiro(), name='Kiro', model='Claude Opus 5.5, no effort setting', minutes=minutes('kiro'))}}
    three = ['T01', 'T02', 'T03']
    if os.path.exists(os.path.join(RUNS, 'claude_opus_default', 'T03', 'meta.json')):
        out['opus_effort_tests_1_to_3'] = {
            'default': {'usd': claude('claude_opus_default', three)['usd'], 'seconds': seconds('claude_opus_default', three)},
            'max': {'usd': claude('claude_opus', three)['usd'], 'seconds': seconds('claude_opus', three)},
            'kiro': {'credits': round(sum(kiro()['per_test_credits'][t] for t in three), 1), 'seconds': seconds('kiro', three)}}
        k = out['opus_effort_tests_1_to_3']['kiro']
        k['usd'] = round(k['credits'] * PRICES['kiro']['credit'], 2)
    json.dump(out, open(os.path.join(RES, 'cost_per_tool.json'), 'w'), indent=1)
    for k, v in out['setups'].items():
        extra = f"  ({v['credits']} credits)" if 'credits' in v else f"  (up to ${v['usd_if_all_long_context']} if every request were long-context)" if 'usd_if_all_long_context' in v else ''
        print(f"{v['name']:12} {v['model']:36} ${v['usd']:>7.2f}  {v['minutes']:>4} min   {v['basis']}{extra}")
    print(json.dumps(out.get('opus_effort_tests_1_to_3'), indent=1))


if __name__ == '__main__':
    main()
