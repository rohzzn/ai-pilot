"""Look for version-1 figures that should no longer appear in the revised deck, memo and rollout plan."""
import json
import re
import sys

from docx import Document
from pptx import Presentation

ROOT, DECK, MEMO, ROLL = sys.argv[1:5]
v1 = json.load(open(f'{ROOT}/work/archive_v1/facts_v1.json'))
F = json.load(open(f'{ROOT}/work/facts.json'))


def pct(x):
    return f'{x * 100:.1f}%'


stale = {
    pct(v1['rec']['measure']): 'v1 projection', f"{round(sum(v1['rec']['by_opt'].values())):,}": 'v1 families moved',
    pct(v1['fy27_proj']): 'v1 FY27', pct(v1['sens']['0.5_0.8']): 'v1 low case', pct(v1['sens']['1.0_0.8']): 'v1 high case',
    f"${v1['spend_fy27']:,.0f}": 'v1 FY27 spend', f"${2400000 - v1['spend_fy27']:,.0f}": 'v1 carry-forward',
    pct(v1['rec']['seg_after']['Specialty & therapy']): 'v1 specialty after', pct(v1['scenarios'][1]['measure']): 'v1 fallback',
    pct(v1['scenarios'][2]['measure']): 'v1 central-scheduling swap', pct(v1['scenarios'][3]['measure']): 'v1 APP-heavy',
    f"${v1['rec']['cost_sessions']:,.0f}": 'v1 sessions cost', f"{round(v1['rec']['by_opt']['sessions']):,}": 'v1 sessions moved',
    f"{round(v1['rec']['by_opt']['waitlist']):,}": 'v1 waitlist moved', pct(v1['glide'][0]['proj_p']): 'v1 Q3 target',
    pct(v1['glide'][1]['proj_p']): 'v1 Q4 target', '$2,397,000': 'v1 plan cost', '$3,000': 'v1 unallocated',
}
# values that legitimately exist in revision 2 too (coincidences) are reported separately
v2_vals = set()
for s in F['scenarios']:
    v2_vals.add(pct(s['measure']))
    v2_vals.add(f"${s['cost']:,.0f}")
for k, v in F['sens'].items():
    v2_vals.add(pct(v))
for g in F['glide']:
    v2_vals.add(pct(g['proj_p']))
    v2_vals.add(pct(g['base_p']))


def texts():
    out = []
    prs = Presentation(DECK)
    for i, s in enumerate(prs.slides, 1):
        for sh in s.shapes:
            if sh.has_text_frame:
                out.append((f'deck s{i}', sh.text_frame.text))
            if sh.has_table:
                out += [(f'deck s{i} table', c.text) for r in sh.table.rows for c in r.cells]
            if sh.has_chart:
                for ser in sh.chart.plots[0].series:
                    for pt in ser.points:
                        try:
                            if pt.data_label.has_text_frame:
                                out.append((f'deck s{i} chart', pt.data_label.text_frame.text))
                        except Exception:
                            pass
    for tag, path in (('memo', MEMO), ('rollout', ROLL)):
        d = Document(path)
        out += [(tag, p.text) for p in d.paragraphs]
        out += [(tag + ' table', c.text) for t in d.tables for r in t.rows for c in r.cells]
    return out


hits = []
for where, t in texts():
    for val, what in stale.items():
        if re.search(re.escape(val) + r'(?![\d])', t):
            hits.append((val, what, where, 'ALSO A REVISION-2 VALUE' if val in v2_vals else 'STALE?', t[:110]))
for h in hits:
    print(h)
print('hits:', len(hits))
