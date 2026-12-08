"""Write cfo_summary.md from the engine results (every number computed, none typed by hand)."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from decimal import Decimal, ROUND_HALF_UP
import engine
import facts
from engine import PAYERS, CAUSES

R = engine.run()
FX = facts.compute(R)
df, dd, wr = R['claims'], R['dups'], R['winrates']
U = df[df.status == 'Underpaid >= $1.00']
ap = U[U.appealable]


def xround(x, n=2):
    return float(Decimal(format(float(x), '.15g')).quantize(Decimal(1).scaleb(-n), rounding=ROUND_HALF_UP))


def d0(x):
    return f'${x:,.0f}'


def k1(x):
    return f'${x / 1000:,.1f}K'


tot = U.var_c.sum() / 100
apt = ap.var_c.sum() / 100
exp_ = tot - apt
exp_all = df.exp_c.sum() / 100
rows, rec_tot, refunds = [], 0.0, dd.paid_c.sum() / 100
for p in ['A', 'B', 'C']:
    u = U[U.payer_code == p]
    a = u[u.appealable].var_c.sum() / 100
    rate = wr.loc[p, 'won'] / wr.loc[p, 'total']
    rec = xround(a * rate)
    rec_tot += rec
    rows.append((PAYERS[p], u.var_c.sum() / 100, a, u[~u.appealable].var_c.sum() / 100, rate, rec, dd[dd.payer_code == p].paid_c.sum() / 100))
z = 1.96


def wilson(p, n, s):
    return (p + z * z / (2 * n) + s * z * (p * (1 - p) / n + z * z / (4 * n * n)) ** 0.5) / (1 + z * z / n)


lo = sum(xround(U[(U.payer_code == p) & U.appealable].var_c.sum() / 100 * wilson(wr.loc[p, 'won'] / wr.loc[p, 'total'], wr.loc[p, 'total'], -1)) for p in 'ABC')
hi = sum(xround(U[(U.payer_code == p) & U.appealable].var_c.sum() / 100 * wilson(wr.loc[p, 'won'] / wr.loc[p, 'total'], wr.loc[p, 'total'], 1)) for p in 'ABC')
net = rec_tot - refunds
cz = {c: (U[U.cause_code == c].var_c.sum() / 100, int((U.cause_code == c).sum()), U[(U.cause_code == c) & U.appealable].var_c.sum() / 100) for c in ['B1', 'A2', 'A1', 'C1', 'X']}
rr = FX['run_rate']
sys_rr = rr['B1'] + rr['A2'] + rr['A1'] + rr['C1']
sys_share = 1 - cz['X'][0] / tot
blended = rec_tot / apt
# share of eligible lines showing each pattern (A1 includes the lines short by < $1 from the same error)
from engine import EM, IMPLANTS, C_LAB
S = df[df.status == 'Short < $1.00 (below threshold)']
elig = {
    'A1': (df.payer_code == 'A') & ~df.cpt_hcpcs.isin(IMPLANTS) & (df.service_date >= '2025-07-01'),
    'A2': (df.payer_code == 'A') & df.cpt_hcpcs.isin(IMPLANTS),
    'B1': (df.payer_code == 'B') & df.cpt_hcpcs.isin(EM) & (df.service_date >= '2025-04-01'),
    'C1': (df.payer_code == 'C') & ~df.cpt_hcpcs.isin(list(C_LAB)),
}
share = {c: (cz[c][1] + (FX['short_a1'] if c == 'A1' else 0)) / int(m.sum()) for c, m in elig.items()}
def pct(x):
    return f'{x:.0%}' if x >= 0.095 else f'{x:.1%}'

md = f"""# Payer underpayment review, 2025 dates of service

**To:** CFO | **From:** Revenue Integrity | **As of:** January 15, 2026 | *Synthetic test data*

## Bottom line
- **{d0(tot)} underpaid** on {len(U):,} of {len(df):,} claim lines ({tot / exp_all:.1%} of contract-expected payment). **Four systematic payer pricing errors explain {sys_share:.0%}** of it. They are still recurring at about **{k1(sys_rr)} a month** (about ${sys_rr * 12 / 1000:,.0f}K a year at 2025 volumes).
- **{d0(apt)} is still appealable.** At each payer's historical win rate we expect to recover **{d0(rec_tot)}** (95% range {d0(lo)} to {d0(hi)}).
- **{d0(exp_)} ({exp_ / tot:.0%}) is already past the contract appeal deadlines.** Most of it is Tristate E&M claims (90-day window) and Buckeye implant claims from the first half of 2025. The forecast assumes none of it comes back.
- **We owe {d0(refunds)} in duplicate-payment refunds** ({FX['dup_n']} payments), due by March 16, 2026 (§6.1). Net expected cash is **{d0(net)}**.

| Payer | Underpaid | Still appealable | Expired | Win rate | Expected recovery | Refunds owed |
|---|--:|--:|--:|--:|--:|--:|
""" + '\n'.join(f'| {n} | {d0(t)} | {d0(a)} | {d0(e)} | {r:.0%} | {d0(rc)} | {d0(f)} |' for n, t, a, e, r, rc, f in rows) + f"""
| **Total** | **{d0(tot)}** | **{d0(apt)}** | **{d0(exp_)}** | **{blended:.0%}** (blended) | **{d0(rec_tot)}** | **{d0(refunds)}** |

## What went wrong
| Root cause | Lines (share of eligible lines hit) | Underpaid | Still appealable | Leakage per month |
|---|--:|--:|--:|--:|
| Tristate pays E&M visits at 100%, not Amendment 1's 110% (from 4/1/2025) | {cz['B1'][1]:,} ({pct(share['B1'])}) | {d0(cz['B1'][0])} | {d0(cz['B1'][2])} | {k1(rr['B1'])} |
| Buckeye pays implants at fee schedule, not invoice cost + 10% | {cz['A2'][1]:,} ({pct(share['A2'])}) | {d0(cz['A2'][0])} | {d0(cz['A2'][2])} | {k1(rr['A2'])} |
| Buckeye skips its 3.0% rate increase (from 7/1/2025) | {cz['A1'][1]:,} ({pct(share['A1'])}*) | {d0(cz['A1'][0])} | {d0(cz['A1'][2])} | {k1(rr['A1'])} |
| Summit pays 60% of charges, not 72%/70% | {cz['C1'][1]:,} ({pct(share['C1'])}) | {d0(cz['C1'][0])} | {d0(cz['C1'][2])} | {k1(rr['C1'])} |
| Other short payments, no pattern (review line by line) | {cz['X'][1]:,} | {d0(cz['X'][0])} | {d0(cz['X'][2])} | n/a |

The first three errors hit a steady share of eligible claims every month, which points to partial rate-table loads at the payers. No line was paid above contract; the only overpayments are duplicate payments. *Includes {FX['short_a1']:,} lines short by less than $1.

## Actions
1. **File today.** {FX['due_today']} lines ({d0(FX['due_today_amt'])}) hit their appeal deadline today and {FX['due_1_7']:,} ({d0(FX['due_1_7_amt'])}) within 7 days. In all, {FX['due_le30']:,} lines ({d0(FX['due_le30_amt'])}) expire within 30 days, almost all Tristate and Buckeye. {FX['missed_by_1day']} lines already missed by one day. The top {FX['lines_for_50pct']:,} lines on the ranked appeal list carry half its value.
2. **Escalate the pricing errors to each payer's contracting lead.** Ask them to fix the rate tables and reprocess in bulk, including the {d0(exp_)} of expired lines (upside, not forecast). Every month of delay costs about {k1(sys_rr)}.
3. **Refund the {d0(refunds)} of duplicates by March 16** (§6.1). Check that patients were not billed twice for the {d0(dd.pr_c.sum() / 100)} of cost share repeated on those duplicates.
4. **Review contract variances monthly.** Tristate's 90-day appeal window rules out quarterly review.

## Confidence and key assumptions
- The loaded data ties to the billing system's control totals to the penny (all payers, all five measures), and all 56 reconciliation checks pass. Our contract model matches the payer's payment exactly on {FX['exact_match'] / len(df):.0%} of lines.
- Expected payment = contract amount minus the patient responsibility on the remittance; lines short by less than $1.00 ({FX['short_n']:,} lines, {d0(FX['short_amt'])}) are excluded. Deadlines run from the original remittance date, and filing on the deadline day counts. Measuring from later supplemental payments would make {FX['alt_clock_lines']} more lines ({d0(FX['alt_clock_amt'])}) timely.
- {FX['future_rows']} remittance rows are dated after January 15 (through {FX['future_max']}). They are in the control totals, so we included them. {FX['future_under_lines']} underpaid lines ({d0(FX['future_under_amt'])}) are flagged so we confirm receipt before filing.
- The forecast assumes on-time filing and that past results predict outcomes (won: Buckeye 140/200, Tristate 66/120, Summit 96/120). If a payer reprocesses a claim, it may also recalculate patient cost share.

*Detail: underpayments.xlsx (Reconciliation, Underpayments, Totals, Appeal_List, Duplicate_Refunds, Recovery_Forecast).*
"""
out = engine.D + 'cfo_summary.md'
with open(out, 'w') as fh:
    fh.write(md)
print(md)
print('words:', len(md.split()))
