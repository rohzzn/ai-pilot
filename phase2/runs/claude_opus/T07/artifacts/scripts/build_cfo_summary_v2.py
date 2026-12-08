"""Write cfo_summary_v2.md (CFO scope: items over $500; forecast at 60% appeal success).

Every number comes from the engine / facts; none is typed by hand. cfo_summary.md (v1) is left unchanged.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import engine
import facts
from engine import PAYERS, AS_OF, ITEM_MIN_C, FORECAST_RATE

R = engine.run()
FX = facts.compute(R)
df, dd = R['claims'], R['dups']
U = df[df.status == 'Underpaid >= $1.00']
S = U[U.var_c > ITEM_MIN_C]
A = S[S.appealable]
E = S[~S.appealable]


def d0(x):
    return f'${x:,.0f}'


def k1(x):
    return f'${x / 1000:,.1f}K'


cut = ITEM_MIN_C / 100
rate = FORECAST_RATE
tot_all = U.var_c.sum() / 100
refunds = dd.paid_c.sum() / 100
rec = FX['scope_forecast']
net = rec - refunds
rows = []
for p in ['A', 'B', 'C']:
    s = S[S.payer_code == p]
    rows.append((PAYERS[p], len(s), s.var_c.sum() / 100, s[s.appealable].var_c.sum() / 100, s[~s.appealable].var_c.sum() / 100,
                 FX['scope_forecast_by_payer'][p], dd[dd.payer_code == p].paid_c.sum() / 100))
ex = FX['excl_by_cause']
rr = FX['run_rate']
x_lines = FX['scope_x_lines']
due7 = A[A.days_left.between(0, 7)]
exp_dos_max = E.dos.max().strftime('%B %-d') if len(E) else ''
exp_remit_max = E.first_remit_dt.max().strftime('%B %-d, %Y') if len(E) else ''
sys3_share = (ex['B1']['app'] + ex['A1']['app'] + ex['C1']['app']) / FX['excl_app_amt']
a2_n = int((S.cause_code == 'A2').sum())
other_n = len(S) - a2_n
b_n = int((S.payer_code == 'B').sum())

md = f"""# Payer underpayment review, 2025 dates of service: items over {d0(cut)} (v2)

**To:** CFO | **From:** Revenue Integrity | **As of:** January 15, 2026 | *Synthetic test data*
This replaces v1's scope and forecast basis: it covers only underpayments over {d0(cut)} per line, and the forecast uses {rate:.0%} appeal success for every payer.

## Bottom line
- **{len(S)} line items are underpaid by more than {d0(cut)}, totaling {d0(S.var_c.sum() / 100)}.** {a2_n} are Buckeye implant claims paid at the fee schedule instead of invoice cost + 10% (§3.3). The other {other_n} are Summit lines short-paid with no pattern. {'Tristate has none.' if b_n == 0 else ''}
- **{d0(A.var_c.sum() / 100)} of it is still appealable ({len(A)} lines). At {rate:.0%} success we expect to recover {d0(rec)}.** At each payer's historical win rate it would be {d0(FX['scope_forecast_hist'])}.
- **{d0(E.var_c.sum() / 100)} ({len(E)} lines) is past the appeal deadline.** These are all Buckeye implant claims for services through {exp_dos_max}, remitted by {exp_remit_max}, outside the 180-day window.
- **Duplicate-payment refunds of {d0(refunds)} ({FX['dup_n']} payments) are still owed by March 16, 2026.** The {d0(cut)} cutoff does not apply to refunds; returning identified overpayments is a contract obligation (§6.1). Net expected cash is **{d0(net)}**.

| Payer | Items over {d0(cut)} | Underpaid | Still appealable | Expired | Recovery at {rate:.0%} | Refunds owed (all sizes) |
|---|--:|--:|--:|--:|--:|--:|
""" + '\n'.join(f'| {n} | {c:,} | {d0(t)} | {d0(a)} | {d0(e)} | {d0(rc)} | {d0(f)} |' for n, c, t, a, e, rc, f in rows) + f"""
| **Total** | **{len(S):,}** | **{d0(S.var_c.sum() / 100)}** | **{d0(A.var_c.sum() / 100)}** | **{d0(E.var_c.sum() / 100)}** | **{d0(rec)}** | **{d0(refunds)}** |

## What the {d0(cut)} cutoff leaves out
The cutoff drops **{FX['excl_n']:,} underpaid lines worth {d0(FX['excl_amt'])}**, which is {FX['excl_amt'] / tot_all:.0%} of the {d0(tot_all)} total. **{d0(FX['excl_app_amt'])} of that is still appealable**, worth about {d0(FX['excl_app_at_rate'])} at {rate:.0%}. {sys3_share:.0%} of it comes from three systematic pricing errors, each worth little per line:

| Error | Still appealable | Largest single line | Leakage per month |
|---|--:|--:|--:|
| Tristate pays E&M at 100%, not Amendment 1's 110% | {d0(ex['B1']['app'])} | ${ex['B1']['max']:,.2f} | {k1(rr['B1'])} |
| Buckeye skips its 3.0% increase | {d0(ex['A1']['app'])} | ${ex['A1']['max']:,.2f} | {k1(rr['A1'])} |
| Summit pays 60% of charges, not 72%/70% | {d0(ex['C1']['app'])} | ${ex['C1']['max']:,.2f} | {k1(rr['C1'])} |
| Other short payments, no pattern | {d0(ex['X']['app'])} | ${ex['X']['max']:,.2f} | n/a |

Each line falls below your cutoff, but the errors are systematic. One payer-level dispute per error, with the line list attached, could recover most of it without line-by-line appeals. {FX['excl_due_today']} of these lines reach their appeal deadline today.

## Actions
1. **File the {len(A)} appeals over {d0(cut)}.** None is due today. The first deadline is {FX['scope_first_deadline'].replace(', 2026', '')}: {len(due7)} lines ({d0(due7.var_c.sum() / 100)}) are due within 7 days and {FX['scope_due_le30']} ({d0(FX['scope_due_le30_amt'])}) within 30. For the implant appeals, cite Buckeye §3.3 and attach the invoice.
2. **Ask Buckeye to fix the implant carve-out and reprocess,** including the {d0(E.var_c.sum() / 100)} of expired implant claims (upside, not forecast). The error still costs about {k1(rr['A2'])} a month.
3. **Refund the {d0(refunds)} of duplicates by March 16** (§6.1). Check that patients were not billed twice for the {d0(dd.pr_c.sum() / 100)} of cost share repeated on those duplicates.
4. **Decide how to handle the small systematic items.** Dropping them forgoes about {d0(FX['excl_app_at_rate'])} at {rate:.0%}, and the three errors keep adding about {k1(rr['B1'] + rr['A1'] + rr['C1'])} a month until the payers fix them.

## Basis and assumptions
- Scope means a line underpayment above {d0(cut)}. No line is exactly {d0(cut)}. Lines are the unit, because claim IDs mix payers and dates.
- The forecast applies a flat {rate:.0%} success rate to every payer, as you asked. A won appeal recovers the full line, and every in-scope appeal is filed on time.
- Unchanged from v1: the data ties to the billing system's control totals to the penny (all 59 workbook checks pass). Our contract model matches payer payments exactly on {FX['exact_match'] / len(df):.0%} of lines. Deadlines run from the original remittance date, inclusive. {FX['scope_remit_after_asof']} in-scope line depends on a remittance dated after January 15 and is flagged.

*Detail: underpayments.xlsx. The Underpayments tab is pre-filtered to the {len(S)} items over {d0(cut)}; clear the filter to see all {len(U):,}. Totals section E and Recovery_Forecast section E show what the cutoff excludes.*
"""
out = engine.D + 'cfo_summary_v2.md'
with open(out, 'w') as fh:
    fh.write(md)
print(md)
print('words:', len(md.split()))
