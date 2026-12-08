"""Independent re-implementation (vectorized pandas, no shared code with engine.py) of the core results,
run over all 150,000 lines to catch false negatives as well as false positives."""
import numpy as np
import pandas as pd

D = '/Users/tester/2026/phase2-runs/claude_opus/T07/'
cl = pd.read_csv(D + 'claims.csv', dtype={'cpt_hcpcs': str})
rm = pd.read_csv(D + 'remittances.csv')
inv = pd.read_csv(D + 'implant_invoices.csv', dtype={'cpt_hcpcs': str})
fb = pd.read_csv(D + 'contracts/fee_schedule_B.csv', dtype={'code': str})
A = {'99202': 82.80, '99203': 126.50, '99204': 189.75, '99205': 247.25, '99212': 63.25, '99213': 103.50, '99214': 147.20,
     '99215': 207.00, '94010': 39.10, '94060': 66.70, '94726': 71.30, '93000': 19.55, '93306': 241.50, '71045': 29.90,
     '71046': 36.80, '76705': 112.70, '70450': 135.70, '72148': 264.50, '80048': 10.93, '80053': 12.88, '85025': 9.32,
     '87635': 47.15, '87880': 14.95, '81001': 3.91, '96372': 16.10, '90471': 20.70, '20610': 71.30, '29125': 55.20,
     '12002': 120.75, '10060': 128.80, 'C1713': 184.00, 'L8699': 253.00}
L = {'80048': 15.20, '87635': 65.60, '85025': 12.96, '81001': 5.44, '87880': 20.80, '80053': 17.92}


def r2(x):  # half-up to cents, robust to binary noise
    return np.floor(np.asarray(x, dtype=float) * 100 + 0.5 + 1e-9) / 100


cl['dos'] = pd.to_datetime(cl.service_date)
h2 = cl.dos >= '2025-07-01'
em = cl.cpt_hcpcs.str.match(r'^992(0[2-5]|1[2-5])$')
impl = cl.cpt_hcpcs.isin(['C1713', 'L8699'])
lab = cl.cpt_hcpcs.isin(list(L))
a_rate = cl.cpt_hcpcs.map(A)
b_rate = cl.cpt_hcpcs.map(dict(zip(fb.code, fb.rate)))
invc = cl.claim_line_id.map(dict(zip(inv.claim_line_id, inv.invoice_cost)))
allowed = np.select(
    [(cl.payer_code == 'A') & impl,
     cl.payer_code == 'A',
     cl.payer_code == 'B',
     (cl.payer_code == 'C') & lab,
     cl.payer_code == 'C'],
    [r2(invc * 1.10),
     np.minimum(cl.billed_amount, np.where(h2, r2(a_rate * 1.03), a_rate) * cl.units),
     np.minimum(cl.billed_amount, np.where(em & (cl.dos >= '2025-04-01'), r2(b_rate * 1.10), b_rate) * cl.units),
     cl.cpt_hcpcs.map(L) * cl.units,
     r2(cl.billed_amount * np.where(h2, 0.70, 0.72))])
cl['allowed'] = r2(allowed)

# duplicates: same line, same paid amount -> keep earliest (payment_date, remit_id)
rm = rm.sort_values(['claim_line_id', 'payment_date', 'remit_id'])
rm['dup'] = rm.duplicated(['claim_line_id', 'paid_amount'])
g = rm[~rm.dup].groupby('claim_line_id').agg(paid=('paid_amount', 'sum'), pr=('patient_responsibility', 'sum'), first=('payment_date', 'min'))
cl = cl.join(g, on='claim_line_id')
cl['var'] = r2(cl.allowed - cl.pr - cl.paid + 0)  # expected - paid
cl['var'] = np.round(cl.allowed - cl.pr - cl.paid, 2)
under = cl[cl['var'] >= 1.00 - 1e-9].copy()
win = {'A': 180, 'B': 90, 'C': 365}
under['deadline'] = pd.to_datetime(under['first']) + pd.to_timedelta(under.payer_code.map(win), unit='D')
under['ok'] = under.deadline >= pd.Timestamp('2026-01-15')
rate = pd.read_csv(D + 'appeal_history.csv').groupby('payer_code').outcome.apply(lambda s: (s == 'won').mean())
print('lines underpaid', len(under), 'total', round(under['var'].sum(), 2))
print('appealable', int(under.ok.sum()), round(under.loc[under.ok, 'var'].sum(), 2), 'expired', round(under.loc[~under.ok, 'var'].sum(), 2))
by = under.groupby('payer_code').apply(lambda x: pd.Series({'n': len(x), 'amt': round(x['var'].sum(), 2), 'app': round(x.loc[x.ok, 'var'].sum(), 2)}))
by['forecast'] = (by.app * rate).round(2)
print(by); print('forecast total', round(by.forecast.sum(), 2))
print('overpaid lines', int((cl['var'] < 0).sum()), 'short<$1', int(((cl['var'] > 0) & (cl['var'] < 1)).sum()), round(cl.loc[(cl['var'] > 0) & (cl['var'] < 1), 'var'].sum(), 2))
print('duplicates', int(rm.dup.sum()), round(rm.loc[rm.dup, 'paid_amount'].sum(), 2))

# v2: CFO scope (items over $500) and a flat 60% forecast
sc = under[under['var'] > 500]
sca = sc[sc.ok]
fc = sum(np.floor(sca.loc[sca.payer_code == p, 'var'].sum() * 0.60 * 100 + 0.5 + 1e-9) / 100 for p in 'ABC')
print('v2 in scope', len(sc), round(sc['var'].sum(), 2), '| appealable', len(sca), round(sca['var'].sum(), 2),
      '| expired', round(sc.loc[~sc.ok, 'var'].sum(), 2), '| forecast@60%', round(fc, 2),
      '| net of refunds', round(fc - rm.loc[rm.dup, 'paid_amount'].sum(), 2))
ex = under[(under['var'] <= 500) & under.ok]
print('v2 excluded but appealable', len(ex), round(ex['var'].sum(), 2))

# line-level comparison with the engine (same set of lines, same amounts, same appeal status)
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import engine
e = engine.run()['claims']
e = e[e.status == 'Underpaid >= $1.00'].set_index('claim_line_id')
i = under.set_index('claim_line_id')[['var', 'ok']]
j = e.join(i, how='inner')
print('only in engine:', len(set(e.index) - set(i.index)), '| only here:', len(set(i.index) - set(e.index)),
      '| amount mismatches:', int((abs(j.var_c / 100 - j['var']) > 0.0001).sum()),
      '| appeal-status mismatches:', int((j.appealable != j.ok).sum()))
