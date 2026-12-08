"""Facts quoted in workbook notes and the CFO summary, computed from the engine (no hand-typed numbers)."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import pandas as pd
import engine
from engine import AS_OF, cents, rnd, A_RATES, IMPLANTS


def compute(R=None):
    R = R or engine.run()
    df, rm, dd = R['claims'], R['remits'], R['dups']
    U = df[df.status == 'Underpaid >= $1.00']
    S = df[df.status == 'Short < $1.00 (below threshold)']
    f = {}
    fut = rm.payment_dt > AS_OF
    f['future_rows'] = int(fut.sum())
    f['future_paid'] = rm.loc[fut, 'paid_c'].sum() / 100
    f['future_min'] = rm.loc[fut, 'payment_dt'].min().strftime('%-m/%-d/%Y')
    f['future_max'] = rm.loc[fut, 'payment_dt'].max().strftime('%-m/%-d/%Y')
    f['future_under_lines'] = int(U.remit_after_asof.sum())
    f['future_under_amt'] = U.loc[U.remit_after_asof, 'var_c'].sum() / 100
    sup = df[df.has_supplemental == True]
    f['sup_rows'] = int((rm.adjustment_reason == 'Supplemental payment').sum())
    f['sup_lines'] = len(sup)
    f['sup_full'] = int((sup.status == 'Paid per contract').sum())
    f['sup_short_small'] = int((sup.status == 'Short < $1.00 (below threshold)').sum())
    f['sup_under'] = int((sup.status == 'Underpaid >= $1.00').sum())
    # supplemental timing
    first = rm[rm.treatment == 'Counted payment'].sort_values(['claim_line_id', 'payment_dt']).groupby('claim_line_id').payment_dt.first()
    sp = rm[rm.adjustment_reason == 'Supplemental payment'].set_index('claim_line_id').payment_dt
    f['sup_gap_days'] = sorted(set((sp - first.reindex(sp.index)).dt.days))
    # duplicates
    f['dup_gap_days'] = sorted(set((dd.payment_dt - dd.orig_dt).dt.days))
    f['dup_pr_repeated_all'] = bool((dd.pr_c == dd.orig_pr_c).all())
    f['dup_diff_eft_all'] = bool((dd.check_eft_number != dd.orig_eft).all())
    f['dup_after_asof'] = int((dd.payment_dt > AS_OF).sum())
    f['dup_also_under'] = int((dd.var_c >= 100).sum())
    f['dup_n'] = len(dd)
    # deadline sensitivity
    alt = U[(~U.appealable) & (U.deadline_if_last >= AS_OF)]
    f['alt_clock_lines'] = len(alt); f['alt_clock_amt'] = alt.var_c.sum() / 100
    f['alt_clock_payers'] = sorted(alt.payer_code.unique())
    ap = U[U.appealable]
    f['due_today'] = int((ap.days_left == 0).sum())
    f['due_today_amt'] = ap.loc[ap.days_left == 0, 'var_c'].sum() / 100
    f['due_today_by_payer'] = ap[ap.days_left == 0].groupby('payer_code').size().to_dict()
    f['due_1_7'] = int(ap.days_left.between(1, 7).sum())
    f['due_1_7_amt'] = ap.loc[ap.days_left.between(1, 7), 'var_c'].sum() / 100
    f['due_le30'] = int(ap.days_left.between(0, 30).sum())
    f['due_le30_amt'] = ap.loc[ap.days_left.between(0, 30), 'var_c'].sum() / 100
    f['missed_by_1day'] = int((U.days_left == -1).sum())
    # below threshold: how many are the A1 pattern
    def is_a1(r):
        if r.payer_code != 'A' or r.cpt_hcpcs in IMPLANTS or r.service_date < '2025-07-01':
            return False
        base = cents(A_RATES[r.cpt_hcpcs])
        return r.paid_c == max(0, min(r.billed_c, base * r.u) - r.pr_c)
    f['short_n'] = len(S); f['short_amt'] = S.var_c.sum() / 100
    f['short_a1'] = int(S.apply(is_a1, axis=1).sum())
    f['short_codes'] = S[S.payer_code == 'A'].cpt_hcpcs.value_counts().head(6).to_dict()
    # claim id coherence
    g = df.groupby('claim_id').payer_code.nunique()
    f['claim_ids'] = len(g); f['claim_ids_multi_payer'] = int((g > 1).sum())
    f['exact_match'] = int((df.status == 'Paid per contract').sum())
    f['min_under'] = U.var_c.min() / 100
    # X-cause paid ratio range
    X = U[U.cause_code == 'X']
    ratio = (X.paid_c / X.exp_c)
    f['x_ratio_lo'], f['x_ratio_hi'] = float(ratio.min()), float(ratio.max())
    f['x_ratio_p05'], f['x_ratio_p95'] = float(ratio.quantile(.05)), float(ratio.quantile(.95))
    # run-rates per month for systematic causes (months the cause is active)
    U2 = U.assign(m=U.service_date.str[:7])
    rr = {}
    for cc, start in [('A1', '2025-07'), ('A2', '2025-01'), ('B1', '2025-04'), ('C1', '2025-01'), ('X', '2025-01')]:
        s = U2[(U2.cause_code == cc) & (U2.m >= start)]
        months = s.m.nunique()
        rr[cc] = (s.var_c.sum() / 100) / months
    f['run_rate'] = rr
    # A2 expired share: H1 implants
    a2 = U[U.cause_code == 'A2']
    f['a2_expired'] = a2.loc[~a2.appealable, 'var_c'].sum() / 100
    f['a2_expired_n'] = int((~a2.appealable).sum())
    b1 = U[U.cause_code == 'B1']
    f['b1_expired'] = b1.loc[~b1.appealable, 'var_c'].sum() / 100
    # largest single lines
    f['top_line'] = ap.sort_values('var_c', ascending=False).head(1)[['claim_line_id', 'payer_code', 'cpt_hcpcs', 'var_c']].to_dict('records')
    top = ap.sort_values('var_c', ascending=False)
    cum = top.var_c.cumsum() / top.var_c.sum()
    f['lines_for_50pct'] = int((cum < 0.5).sum() + 1)
    f['lines_for_80pct'] = int((cum < 0.8).sum() + 1)
    # supplemental lines that are still underpaid: by cause
    f['sup_under_by_cause'] = U[U.has_supplemental == True].cause_code.value_counts().to_dict()

    # ---------------- v2: CFO scope (items over $500) and flat forecast rate
    from engine import ITEM_MIN_C, FORECAST_RATE
    wr = R['winrates']
    hist = {p: wr.loc[p, 'won'] / wr.loc[p, 'total'] for p in wr.index}
    insc = U.var_c > ITEM_MIN_C
    S2, X2 = U[insc], U[~insc]
    A2_ = S2[S2.appealable]
    f['item_min'] = ITEM_MIN_C / 100
    f['forecast_rate'] = FORECAST_RATE
    f['at_item_min_exactly'] = int((U.var_c == ITEM_MIN_C).sum())
    f['scope_n'], f['scope_amt'] = len(S2), S2.var_c.sum() / 100
    f['scope_app_n'], f['scope_app_amt'] = len(A2_), A2_.var_c.sum() / 100
    f['scope_exp_n'], f['scope_exp_amt'] = int((~S2.appealable).sum()), S2.loc[~S2.appealable, 'var_c'].sum() / 100
    f['scope_by_payer'] = {p: dict(n=int((S2.payer_code == p).sum()), amt=S2.loc[S2.payer_code == p, 'var_c'].sum() / 100,
                                   app_n=int((A2_.payer_code == p).sum()), app=A2_.loc[A2_.payer_code == p, 'var_c'].sum() / 100,
                                   exp=S2.loc[(S2.payer_code == p) & ~S2.appealable, 'var_c'].sum() / 100) for p in ['A', 'B', 'C']}
    f['scope_by_cause'] = S2.groupby('cause_code').var_c.agg(['size', 'sum']).assign(sum=lambda x: x['sum'] / 100).to_dict('index')
    from decimal import Decimal, ROUND_HALF_UP
    xr = lambda x: float(Decimal(format(float(x), '.15g')).quantize(Decimal('0.01'), rounding=ROUND_HALF_UP))  # Excel ROUND
    f['scope_forecast'] = round(sum(xr(v['app'] * FORECAST_RATE) for v in f['scope_by_payer'].values()), 2)
    f['scope_forecast_hist'] = round(sum(xr(v['app'] * hist[p]) for p, v in f['scope_by_payer'].items()), 2)
    f['scope_forecast_by_payer'] = {p: xr(v['app'] * FORECAST_RATE) for p, v in f['scope_by_payer'].items()}
    f['scope_min'], f['scope_max'] = S2.var_c.min() / 100, S2.var_c.max() / 100
    f['scope_due_today'] = int((A2_.days_left == 0).sum())
    f['scope_due_le30'] = int(A2_.days_left.between(0, 30).sum()); f['scope_due_le30_amt'] = A2_.loc[A2_.days_left.between(0, 30), 'var_c'].sum() / 100
    f['scope_due_le60'] = int(A2_.days_left.between(0, 60).sum()); f['scope_due_le60_amt'] = A2_.loc[A2_.days_left.between(0, 60), 'var_c'].sum() / 100
    f['scope_first_deadline'] = A2_.deadline.min().strftime('%B %-d, %Y') if len(A2_) else ''
    f['scope_days_min'] = int(A2_.days_left.min()) if len(A2_) else None
    f['scope_remit_after_asof'] = int(S2.remit_after_asof.sum())
    f['scope_x_lines'] = S2[S2.cause_code == 'X'][['claim_line_id', 'payer_code', 'cpt_hcpcs', 'var_c']].to_dict('records')
    f['excl_n'], f['excl_amt'] = len(X2), X2.var_c.sum() / 100
    f['excl_app_n'], f['excl_app_amt'] = int(X2.appealable.sum()), X2.loc[X2.appealable, 'var_c'].sum() / 100
    f['excl_app_at_rate'] = round(sum(xr(X2.loc[(X2.payer_code == p) & X2.appealable, 'var_c'].sum() / 100 * FORECAST_RATE) for p in ['A', 'B', 'C']), 2)
    f['excl_by_cause'] = {c: dict(n=int((X2.cause_code == c).sum()), amt=X2.loc[X2.cause_code == c, 'var_c'].sum() / 100,
                                  app=X2.loc[(X2.cause_code == c) & X2.appealable, 'var_c'].sum() / 100,
                                  max=X2.loc[X2.cause_code == c, 'var_c'].max() / 100 if (X2.cause_code == c).any() else 0)
                          for c in ['A1', 'A2', 'B1', 'C1', 'X']}
    f['excl_due_today'] = int((X2.appealable & (X2.days_left == 0)).sum())
    f['all_app_at_rate'] = U.loc[U.appealable, 'var_c'].sum() / 100 * FORECAST_RATE
    f['dups_over_min'] = int((dd.paid_c > ITEM_MIN_C).sum()); f['dups_over_min_amt'] = dd.loc[dd.paid_c > ITEM_MIN_C, 'paid_c'].sum() / 100
    return f


if __name__ == '__main__':
    for k, v in compute().items():
        print(f'{k}: {v}')
