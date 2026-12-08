"""Underpayment engine for Riverbend Children's Hospital (synthetic test data).

All money math is done in integer cents to avoid floating-point drift.
Contract logic (see contracts/*.pdf):
  A Buckeye  : lesser of billed or Exhibit A rate x units (s3.1); +3.0% for DOS >= 2025-07-01, rounded
               to the cent (s4.2); implants C1713/L8699 carved out at invoice cost + 10% (s3.3);
               appeal window 180 days from remittance (s5.1).
  B Tristate : lesser of billed or Exhibit 1 (fee_schedule_B.csv) x units (s3.1); Amendment 1: E&M
               99202-99215 at 110% of Exhibit 1, rounded to the cent, for DOS >= 2025-04-01;
               no member cost sharing (s3.2); appeal window 90 days.
  C Summit   : 72% of billed charges (70% for DOS >= 2025-07-01) (s3.1, s4.1), except Exhibit L labs at
               Exhibit L rate x units; appeal window 365 days.
Rules from the analyst brief:
  expected = contract allowed - patient responsibility shown on the remittance
  paid     = sum of all payments on the line, except repeats of an identical amount (= duplicates, refund)
  underpayment = expected - paid when >= $1.00
  as-of date 2026-01-15; deadline = remittance date + contract appeal window (inclusive)
"""
from decimal import Decimal
import pandas as pd
import numpy as np

D = '/Users/tester/2026/phase2-runs/claude_opus/T07/'
AS_OF = pd.Timestamp('2026-01-15')
THRESHOLD_C = 100
REFUND_DAYS = 60
# v2 (CFO request): report only underpayment items over $500 (strictly greater), forecast at 60% success for all payers
ITEM_MIN_C = 50000
FORECAST_RATE = 0.60

A_RATES = {'99202': '82.80', '99203': '126.50', '99204': '189.75', '99205': '247.25', '99212': '63.25',
           '99213': '103.50', '99214': '147.20', '99215': '207.00', '94010': '39.10', '94060': '66.70',
           '94726': '71.30', '93000': '19.55', '93306': '241.50', '71045': '29.90', '71046': '36.80',
           '76705': '112.70', '70450': '135.70', '72148': '264.50', '80048': '10.93', '80053': '12.88',
           '85025': '9.32', '87635': '47.15', '87880': '14.95', '81001': '3.91', '96372': '16.10',
           '90471': '20.70', '20610': '71.30', '29125': '55.20', '12002': '120.75', '10060': '128.80',
           'C1713': '184.00', 'L8699': '253.00'}
C_LAB = {'80048': '15.20', '87635': '65.60', '85025': '12.96', '81001': '5.44', '87880': '20.80', '80053': '17.92'}
EM = {'99202', '99203', '99204', '99205', '99212', '99213', '99214', '99215'}
IMPLANTS = {'C1713', 'L8699'}
PAYERS = {'A': 'Buckeye Health Plan', 'B': 'Tristate Medicaid Partners', 'C': 'Summit Commercial PPO'}
APPEAL_DAYS = {'A': 180, 'B': 90, 'C': 365}

CAUSES = {
    'A1': ('Buckeye: 3.0% rate increase (DOS on/after 7/1/2025) not applied', 'Buckeye §4.2 (with §3.1, Exhibit A)'),
    'A2': ('Buckeye: implant paid at Exhibit A rate, not invoice cost + 10%', 'Buckeye §3.3'),
    'B1': ('Tristate: Amendment 1 E&M 110% (DOS on/after 4/1/2025) not applied', 'Tristate Appendix C, Amendment 1 (with §3.1)'),
    'C1': ('Summit: paid at 60% of charges, not contracted 72%/70%', 'Summit §3.1 and §4.1'),
    'X':  ('Other short payment, no systematic pattern (line-level review)', None),  # section depends on line
}


def cents(s):
    return int(Decimal(s).scaleb(2).to_integral_value())


def rnd(num, den):
    """Round-half-up integer division for non-negative integers (cents math)."""
    return (2 * num + den) // (2 * den)


def load():
    cl = pd.read_csv(D + 'claims.csv', dtype=str, keep_default_na=False)
    rm = pd.read_csv(D + 'remittances.csv', dtype=str, keep_default_na=False)
    inv = pd.read_csv(D + 'implant_invoices.csv', dtype=str, keep_default_na=False)
    fsb = pd.read_csv(D + 'contracts/fee_schedule_B.csv', dtype=str, keep_default_na=False)
    ctl = pd.read_csv(D + 'control_totals.csv', dtype=str, keep_default_na=False)
    ah = pd.read_csv(D + 'appeal_history.csv', dtype=str, keep_default_na=False)
    return cl, rm, inv, fsb, ctl, ah


def run():
    cl, rm, inv, fsb, ctl, ah = load()
    B_RATES = dict(zip(fsb.code, fsb.rate))
    inv_c = dict(zip(inv.claim_line_id, inv.invoice_cost.map(cents)))

    # ---------------- remittances: classify each row as counted payment or duplicate
    rm = rm.copy()
    rm['paid_c'] = rm.paid_amount.map(cents)
    rm['pr_c'] = rm.patient_responsibility.map(cents)
    rm['payment_dt'] = pd.to_datetime(rm.payment_date, format='%Y-%m-%d')
    rm['_ord'] = np.arange(len(rm))
    rm = rm.merge(cl[['claim_line_id', 'payer_code']], on='claim_line_id', how='left', validate='many_to_one')
    assert rm.payer_code.notna().all()
    srt = rm.sort_values(['claim_line_id', 'payment_dt', 'remit_id'])
    dup_mask = srt.duplicated(['claim_line_id', 'paid_c'], keep='first')
    rm['treatment'] = 'Counted payment'
    rm.loc[dup_mask[dup_mask].index, 'treatment'] = 'Duplicate - refund owed'
    rm = rm.sort_values('_ord').drop(columns='_ord')

    cnt = rm[rm.treatment == 'Counted payment'].sort_values(['claim_line_id', 'payment_dt', 'remit_id'])
    agg = cnt.groupby('claim_line_id').agg(
        paid_c=('paid_c', 'sum'), pr_c=('pr_c', 'sum'), n_counted=('remit_id', 'count'),
        first_remit_dt=('payment_dt', 'min'), last_remit_dt=('payment_dt', 'max'),
        counted_remit_ids=('remit_id', lambda s: '; '.join(s)),
        has_supplemental=('adjustment_reason', lambda s: (s == 'Supplemental payment').any()))
    dups = rm[rm.treatment == 'Duplicate - refund owed']
    dagg = dups.groupby('claim_line_id').agg(dup_c=('paid_c', 'sum'), dup_pr_c=('pr_c', 'sum'), n_dup=('remit_id', 'count'))

    # ---------------- claim lines: contract allowed amount
    df = cl.copy()
    df['billed_c'] = df.billed_amount.map(cents)
    df['u'] = df.units.astype(int)
    df['dos'] = pd.to_datetime(df.service_date, format='%Y-%m-%d')
    df = df.merge(agg, on='claim_line_id', how='left', validate='one_to_one')
    df = df.merge(dagg, on='claim_line_id', how='left', validate='one_to_one')
    df[['dup_c', 'dup_pr_c', 'n_dup']] = df[['dup_c', 'dup_pr_c', 'n_dup']].fillna(0).astype(int)
    assert df.paid_c.notna().all()

    def allowed(r):
        p, code, dos, b, u, lid = r.payer_code, r.cpt_hcpcs, r.service_date, r.billed_c, r.u, r.claim_line_id
        if p == 'A':
            if code in IMPLANTS:
                return 'Buckeye implant: invoice cost + 10% (§3.3)', inv_c[lid], rnd(inv_c[lid] * 110, 100)
            base = cents(A_RATES[code])
            rate = rnd(base * 103, 100) if dos >= '2025-07-01' else base
            return 'Buckeye: lesser of billed or Exhibit A x units (§3.1, §4.2)', rate, min(b, rate * u)
        if p == 'B':
            base = cents(B_RATES[code])
            rate = rnd(base * 110, 100) if (code in EM and dos >= '2025-04-01') else base
            return 'Tristate: lesser of billed or Exhibit 1 x units (§3.1, Amend. 1)', rate, min(b, rate * u)
        if p == 'C':
            if code in C_LAB:
                rate = cents(C_LAB[code])
                return 'Summit: Exhibit L lab rate x units (§3.1)', rate, rate * u
            pct = 70 if dos >= '2025-07-01' else 72
            return 'Summit: % of billed charges (§3.1, §4.1)', pct, rnd(b * pct, 100)
        raise ValueError(p)

    res = pd.DataFrame(df.apply(allowed, axis=1).tolist(), columns=['basis', 'rate_c_or_pct', 'allowed_c'], index=df.index)
    df = pd.concat([df, res], axis=1)
    df['exp_c'] = df.allowed_c - df.pr_c
    df['var_c'] = df.exp_c - df.paid_c
    df['status'] = np.select(
        [df.var_c >= THRESHOLD_C, df.var_c > 0, df.var_c == 0],
        ['Underpaid >= $1.00', 'Short < $1.00 (below threshold)', 'Paid per contract'], 'Overpaid')

    # ---------------- root cause for underpaid lines
    def cause(r):
        if r.var_c < THRESHOLD_C:
            return ''
        p, code, dos, b, u, paid, pr = r.payer_code, r.cpt_hcpcs, r.service_date, r.billed_c, r.u, r.paid_c, r.pr_c
        payer_net = lambda alt: max(0, alt - pr)
        if p == 'A':
            base = cents(A_RATES[code])
            if code in IMPLANTS:
                fs = (rnd(base * 103, 100) if dos >= '2025-07-01' else base) * u
                if paid == payer_net(fs):
                    return 'A2'
                return 'X'
            if dos >= '2025-07-01' and paid == payer_net(min(b, base * u)):
                return 'A1'
            return 'X'
        if p == 'B':
            base = cents(B_RATES[code])
            if code in EM and dos >= '2025-04-01' and paid == payer_net(min(b, base * u)):
                return 'B1'
            return 'X'
        if p == 'C':
            if code not in C_LAB and paid == payer_net(rnd(b * 60, 100)):
                return 'C1'
            return 'X'
    df['cause_code'] = df.apply(cause, axis=1)

    def section(r):
        if r.cause_code == '':
            return ''
        if r.cause_code != 'X':
            return CAUSES[r.cause_code][1]
        if r.payer_code == 'A':
            return 'Buckeye §3.3' if r.cpt_hcpcs in IMPLANTS else ('Buckeye §3.1, §4.2 (Exhibit A)' if r.service_date >= '2025-07-01' else 'Buckeye §3.1 (Exhibit A)')
        if r.payer_code == 'B':
            return 'Tristate §3.1 + Appendix C, Amendment 1' if (r.cpt_hcpcs in EM and r.service_date >= '2025-04-01') else 'Tristate §3.1 (Exhibit 1)'
        return 'Summit §3.1 (Exhibit L)' if r.cpt_hcpcs in C_LAB else 'Summit §3.1, §4.1'
    df['contract_section'] = df.apply(section, axis=1)
    df['cause'] = df.cause_code.map(lambda c: CAUSES[c][0] if c else '')

    # ---------------- appeal timing (clock runs from the ORIGINAL counted remittance; see assumptions)
    df['appeal_days'] = df.payer_code.map(APPEAL_DAYS)
    df['deadline'] = df.first_remit_dt + pd.to_timedelta(df.appeal_days, unit='D')
    df['deadline_if_last'] = df.last_remit_dt + pd.to_timedelta(df.appeal_days, unit='D')
    df['days_left'] = (df.deadline - AS_OF).dt.days
    df['appealable'] = df.days_left >= 0
    df['remit_after_asof'] = df.last_remit_dt > AS_OF

    # ---------------- duplicates detail (one row per duplicate remittance)
    orig = cnt.groupby(['claim_line_id', 'paid_c']).head(1)[['claim_line_id', 'paid_c', 'remit_id', 'payment_dt', 'pr_c', 'check_eft_number']]
    orig = orig.rename(columns={'remit_id': 'orig_remit_id', 'payment_dt': 'orig_dt', 'pr_c': 'orig_pr_c', 'check_eft_number': 'orig_eft'})
    dd = dups.merge(orig, on=['claim_line_id', 'paid_c'], how='left', validate='many_to_one')
    assert dd.orig_remit_id.notna().all()
    dd = dd.merge(df[['claim_line_id', 'claim_id', 'service_date', 'cpt_hcpcs', 'status', 'var_c']], on='claim_line_id', how='left')
    dd['refund_due'] = dd.payment_dt.where(dd.payment_dt > AS_OF, AS_OF) + pd.Timedelta(days=REFUND_DAYS)
    dd = dd.sort_values(['payer_code', 'payment_dt', 'claim_line_id']).reset_index(drop=True)

    # appeal history win rates
    wr = ah.groupby('payer_code').outcome.agg(total='count', won=lambda s: (s == 'won').sum())
    wr['rate'] = wr.won / wr.total
    return dict(claims=df, remits=rm, dups=dd, inv=inv, fsb=fsb, ctl=ctl, ah=ah, winrates=wr, B_RATES=B_RATES)


if __name__ == '__main__':
    pd.set_option('display.width', 250); pd.set_option('display.max_columns', 40); pd.set_option('display.max_rows', 200)
    R = run()
    df, rm, dd, wr = R['claims'], R['remits'], R['dups'], R['winrates']
    print(wr)
    print(df.status.value_counts())
    u = df[df.status == 'Underpaid >= $1.00']
    print('TOTAL underpaid', len(u), u.var_c.sum() / 100)
    t = u.groupby(['payer_code', 'cause_code']).agg(n=('claim_line_id', 'count'), amt=('var_c', 'sum'),
                                                    appealable=('var_c', lambda s: s[u.loc[s.index, 'appealable']].sum()))
    t['amt'] /= 100; t['appealable'] /= 100
    print(t)
    print(u.groupby('payer_code').agg(n=('claim_line_id', 'count'), amt=('var_c', 'sum'),
          ap_n=('appealable', 'sum')).assign(amt=lambda x: x.amt / 100))
    ap = u[u.appealable]
    print('appealable', len(ap), ap.var_c.sum() / 100, 'expired', (~u.appealable).sum(), u[~u.appealable].var_c.sum() / 100)
    fc = ap.groupby('payer_code').var_c.sum() / 100
    print('forecast', (fc * wr.rate).round(2).to_dict(), round((fc * wr.rate).sum(), 2))
    print('dups', len(dd), dd.paid_c.sum() / 100, dd.groupby('payer_code').paid_c.sum().div(100).to_dict())
    print('dup PR', dd.pr_c.sum() / 100, 'dups dated after as-of', (dd.payment_dt > AS_OF).sum())
    print('due today', ap[ap.days_left == 0].groupby('payer_code').size().to_dict(), ap[ap.days_left == 0].var_c.sum() / 100)
    for lo, hi in [(0, 0), (1, 7), (8, 30), (31, 60), (61, 90), (91, 400)]:
        s = ap[(ap.days_left >= lo) & (ap.days_left <= hi)]
        print(f'days {lo}-{hi}:', s.groupby('payer_code').size().to_dict(), s.var_c.sum() / 100)
    print('expired but timely if measured from last remit:', (u[(~u.appealable) & (u.deadline_if_last >= AS_OF)]).shape[0],
          u[(~u.appealable) & (u.deadline_if_last >= AS_OF)].var_c.sum() / 100)
    print('remit after as-of among underpaid:', u.remit_after_asof.sum(), u[u.remit_after_asof].var_c.sum() / 100)
    print('first remit after as-of among underpaid:', (u.first_remit_dt > AS_OF).sum(), u[u.first_remit_dt > AS_OF].var_c.sum() / 100)
    m = u.assign(m=u.service_date.str[:7]).pivot_table(index='m', columns='cause_code', values='var_c', aggfunc='sum').div(100).round(2)
    print(m)
    print(u.assign(m=u.service_date.str[:7]).pivot_table(index='m', columns='cause_code', values='var_c', aggfunc='count'))
