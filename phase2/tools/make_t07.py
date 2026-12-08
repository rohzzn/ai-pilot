"""Test 7 (Level 4, Finance & Revenue Cycle): Underpayment hunt.

150,000 made-up claim lines (calendar 2025) across three payers, ~152,000 remittance rows, three contracts (PDF)
and supporting files. Expected payment follows each contract; the key applies the rules exactly.
Traps: Payer A raises rates 3% on July 1 (and carves implants out at invoice + 10%); Payer B's E/M increase to
110% (from April 1) sits in an amendment at the very end of its contract; Payer C's percent of charges falls from
72% to 70% on July 1 (a tool that keeps 72% invents underpayments); duplicate payments (refunds, not
underpayments); split payments that must be added up; control totals to reconcile to the penny.
"""
import csv, io, os
import numpy as np
import pandas as pd
from reportlab.lib import colors
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.units import inch
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak
from common import fresh, write, dump, prompt_files, HOSPITAL, BANNER

T = 'T07'
rs = np.random.default_rng(20261207)
N = 150_000
PAYERS = {'A': 'Buckeye Health Plan', 'B': 'Tristate Medicaid Partners', 'C': 'Summit Commercial PPO'}
TODAY = pd.Timestamp('2026-01-15')
DEADLINE_DAYS = {'A': 180, 'B': 90, 'C': 365}
SUCCESS = {'A': (140, 200), 'B': (66, 120), 'C': (96, 120)}

CODES = {  # code: (description, base fee, typical charge, weight)
 '99202': ('New patient visit, straightforward', 72.00, 190, 3), '99203': ('New patient visit, low', 110.00, 260, 5), '99204': ('New patient visit, moderate', 165.00, 380, 5),
 '99205': ('New patient visit, high', 215.00, 480, 2), '99212': ('Established visit, straightforward', 55.00, 140, 6), '99213': ('Established visit, low', 90.00, 210, 14),
 '99214': ('Established visit, moderate', 128.00, 300, 12), '99215': ('Established visit, high', 180.00, 410, 4), '94010': ('Spirometry', 34.00, 160, 3),
 '94060': ('Spirometry before and after bronchodilator', 58.00, 260, 2), '94726': ('Plethysmography', 62.00, 310, 1), '93000': ('Electrocardiogram', 17.00, 120, 3),
 '93306': ('Echocardiogram complete', 210.00, 1450, 1.5), '71045': ('Chest X-ray, 1 view', 26.00, 180, 3), '71046': ('Chest X-ray, 2 views', 32.00, 220, 3),
 '76705': ('Abdominal ultrasound, limited', 98.00, 620, 1.2), '70450': ('CT head without contrast', 118.00, 1650, 0.8), '72148': ('MRI lumbar spine', 230.00, 3100, 0.4),
 '80048': ('Basic metabolic panel', 9.50, 95, 4), '80053': ('Comprehensive metabolic panel', 11.20, 130, 3), '85025': ('Complete blood count', 8.10, 75, 5),
 '87635': ('SARS-CoV-2 PCR', 41.00, 190, 1.5), '87880': ('Strep A rapid test', 13.00, 70, 2), '81001': ('Urinalysis', 3.40, 45, 2),
 '96372': ('Injection', 14.00, 95, 2), '90471': ('Immunization administration', 18.00, 60, 3), '20610': ('Joint injection, major', 62.00, 410, 0.6),
 '29125': ('Short arm splint', 48.00, 290, 0.6), '12002': ('Simple repair 2.6-7.5 cm', 105.00, 560, 0.5), '10060': ('Drainage of abscess', 112.00, 520, 0.4),
 'C1713': ('Anchor/screw for bone fixation (implant)', 160.00, 2400, 0.25), 'L8699': ('Prosthetic implant, not otherwise specified', 220.00, 3300, 0.12),
}
LAB = {'80048', '80053', '85025', '87635', '87880', '81001'}
IMPLANT = {'C1713', 'L8699'}
EM = {'99202', '99203', '99204', '99205', '99212', '99213', '99214', '99215'}
A_MULT, A_RAISE = 1.15, 1.03
B_EM = 1.10
C_PCT_H1, C_PCT_H2 = 0.72, 0.70
C_LAB = {c: round(CODES[c][1] * 1.6, 2) for c in LAB}


def cents(x):
    return np.round(x + 1e-9, 2)


def build():
    codes = list(CODES)
    w = np.array([CODES[c][3] for c in codes], float)
    code = rs.choice(codes, N, p=w / w.sum())
    payer = rs.choice(list(PAYERS), N, p=[0.38, 0.34, 0.28])
    day = rs.integers(0, 334, N)  # Jan 1 - Nov 30 2025
    sdate = pd.Timestamp('2025-01-01') + pd.to_timedelta(day, 'D')
    units = np.where(np.isin(code, list(LAB | {'96372', '90471'})), rs.choice([1, 1, 1, 2], N), 1)
    charge_base = np.array([CODES[c][2] for c in code], float)
    billed = cents(charge_base * units * rs.uniform(0.97, 1.03, N))
    base = np.array([CODES[c][1] for c in code], float)
    h2 = sdate >= pd.Timestamp('2025-07-01')
    apr = sdate >= pd.Timestamp('2025-04-01')
    is_em, is_lab, is_imp = np.isin(code, list(EM)), np.isin(code, list(LAB)), np.isin(code, list(IMPLANT))
    invoice = np.where(is_imp, cents(base * rs.uniform(4.0, 7.5, N)), 0.0)
    a_rate = cents(base * A_MULT) * np.where(h2, A_RAISE, 1.0)
    a_amt = np.where(is_imp, cents(invoice * 1.10), cents(cents(a_rate) * units))
    b_amt = cents(cents(base * np.where(is_em & apr, B_EM, 1.0)) * units)
    c_lab = np.array([C_LAB.get(c, 0.0) for c in code])
    c_amt = np.where(is_lab, cents(c_lab * units), cents(billed * np.where(h2, C_PCT_H2, C_PCT_H1)))
    contract = np.select([payer == 'A', payer == 'B'], [a_amt, b_amt], c_amt)
    allowed = np.where(payer == 'C', contract, np.minimum(billed, contract))  # lesser-of for A and B
    allowed = cents(allowed)
    pr = np.zeros(N)
    comm = payer != 'B'
    ded = comm & (rs.random(N) < 0.08)
    pr = np.where(ded, cents(np.minimum(allowed, rs.choice([25, 50, 100, 250], N))), pr)
    coin = comm & ~ded & (rs.random(N) < 0.12)
    pr = np.where(coin, cents(allowed * 0.2), pr)
    expected = cents(allowed - pr)
    # what the payers actually paid
    paid = expected.copy()
    tag = np.array([''] * N, dtype=object)
    a_old = (payer == 'A') & h2 & ~is_imp & (rs.random(N) < 0.40)  # A forgot the July 1 raise on 40% of H2 lines
    old_a_amt = cents(cents(base * A_MULT) * units)
    paid = np.where(a_old, cents(np.minimum(billed, old_a_amt) - pr), paid)
    tag[a_old] = 'A_no_july_raise'
    a_imp = (payer == 'A') & is_imp & (rs.random(N) < 0.75)  # implants paid at fee schedule instead of invoice+10%
    paid = np.where(a_imp, cents(np.minimum(billed, cents(base * A_MULT * np.where(h2, A_RAISE, 1.0)) * units) - pr), paid)
    tag[a_imp] = 'A_implant_carveout_missed'
    b_old = (payer == 'B') & is_em & apr & (rs.random(N) < 0.85)  # B never loaded the amendment
    paid = np.where(b_old, cents(cents(base) * units), paid)
    tag[b_old] = 'B_amendment_missed'
    c_low = (payer == 'C') & ~is_lab & (rs.random(N) < 0.015)
    paid = np.where(c_low, cents(billed * 0.60 - pr), paid)
    tag[c_low] = 'C_paid_60pct'
    misc = (rs.random(N) < 0.004) & (tag == '')
    paid = np.where(misc, cents(expected * rs.uniform(0.3, 0.9, N)), paid)
    tag[misc] = 'random_short_pay'
    paid = np.maximum(paid, 0)
    df = pd.DataFrame({'claim_line_id': [f'L{i + 1:06d}' for i in range(N)], 'payer_code': payer, 'payer': [PAYERS[p] for p in payer],
                       'service_date': sdate.strftime('%Y-%m-%d'), 'cpt_hcpcs': code, 'units': units, 'billed_amount': billed,
                       'department': rs.choice(['Pulmonary', 'Cardiology', 'Orthopaedics', 'Emergency', 'Primary Care', 'Radiology', 'Lab', 'Surgery'], N)})
    # claims group lines: ~2.4 lines per claim
    claim_no = np.cumsum(rs.random(N) < 0.42)
    df['claim_id'] = [f'C{c + 100000:07d}' for c in claim_no]
    df = df[['claim_id', 'claim_line_id', 'payer_code', 'payer', 'service_date', 'cpt_hcpcs', 'units', 'billed_amount', 'department']]
    pay_date = sdate + pd.to_timedelta(rs.integers(14, 60, N), 'D')
    # remittance rows: normal, split into two, or duplicated
    split = (rs.random(N) < 0.012) & (paid > 20)
    dup = (rs.random(N) < 0.0012) & (paid > 0) & ~split
    first = np.where(split, cents(paid * rs.uniform(0.55, 0.85, N)), paid)
    rows = {'claim_line_id': df['claim_line_id'].values, 'payment_date': pay_date.strftime('%Y-%m-%d'), 'paid_amount': first,
            'patient_responsibility': pr, 'check_eft_number': [f'EFT{rs.integers(10**7, 10**8)}' for _ in range(N)]}
    rem = pd.DataFrame(rows)
    rem['adjustment_reason'] = np.where(pr > 0, np.where(ded, 'PR-1 deductible', 'PR-2 coinsurance'), '')
    extra_split = rem[split].copy()
    extra_split['paid_amount'] = cents(paid[split] - first[split])
    extra_split['patient_responsibility'] = 0.0
    extra_split['adjustment_reason'] = 'Supplemental payment'
    extra_split['payment_date'] = (pd.to_datetime(extra_split['payment_date']) + pd.Timedelta(days=21)).dt.strftime('%Y-%m-%d')
    extra_split['check_eft_number'] = [f'EFT{rs.integers(10**7, 10**8)}' for _ in range(len(extra_split))]
    extra_dup = rem[dup].copy()
    extra_dup['check_eft_number'] = [f'EFT{rs.integers(10**7, 10**8)}' for _ in range(len(extra_dup))]
    extra_dup['payment_date'] = (pd.to_datetime(extra_dup['payment_date']) + pd.Timedelta(days=9)).dt.strftime('%Y-%m-%d')
    rem = pd.concat([rem, extra_split, extra_dup]).sort_values(['payment_date', 'claim_line_id'], kind='stable').reset_index(drop=True)
    rem.insert(0, 'remit_id', [f'R{i + 1:07d}' for i in range(len(rem))])
    key = pd.DataFrame({'claim_line_id': df['claim_line_id'], 'claim_id': df['claim_id'], 'payer_code': payer, 'service_date': df['service_date'],
                        'cpt_hcpcs': code, 'billed': billed, 'invoice': invoice, 'allowed': allowed, 'pr': pr, 'expected': expected, 'paid_net': paid,
                        'split': split, 'dup': dup, 'dup_amount': np.where(dup, paid, 0.0), 'tag': tag,
                        'pay_date': pay_date.strftime('%Y-%m-%d')})
    key['under'] = cents(key['expected'] - key['paid_net'])
    key.loc[key['under'] < 1.00, 'under'] = 0.0
    return df, rem, key, invoice


def contract_pdf(path, payer, ss):
    s = [Paragraph(f'Provider Services Agreement: {PAYERS[payer]} and {HOSPITAL}', ss['Title']), Paragraph(BANNER, ss['Italic']), Spacer(1, 6)]
    para = lambda t: s.append(Paragraph(t, ss['BodyText']))
    head = lambda t: s.append(Paragraph(t, ss['Heading2']))
    head('1. Term')
    para('This agreement is effective January 1, 2025 and renews each year unless either party gives 120 days\' notice.')
    head('2. Claims submission')
    para('The hospital submits claims electronically within 120 days of the date of service. Corrected claims are submitted within 90 days of the original remittance.')
    head('3. Payment')
    if payer == 'A':
        para('3.1 Covered services are paid at the lesser of the hospital\'s billed charges or the fee schedule amount in Exhibit A, times units.')
        para('3.2 Member cost sharing (deductible, coinsurance, copay) shown on the remittance is subtracted from the payment.')
        para('3.3 Implantable devices (HCPCS C1713 and L8699) are carved out of the fee schedule and paid at the hospital\'s invoice cost plus 10%. The hospital provides invoices on request.')
        head('4. Rate adjustments')
        para('4.1 Rates in Exhibit A apply to dates of service from January 1, 2025.')
        para('4.2 Effective for dates of service on or after July 1, 2025, all rates in Exhibit A increase by 3.0%, rounded to the nearest cent.')
    elif payer == 'B':
        para('3.1 Covered services are paid at the lesser of billed charges or 100% of the Tristate Medicaid fee schedule in Exhibit 1 (file fee_schedule_B.csv), times units.')
        para('3.2 Members have no cost sharing.')
        head('4. Rate adjustments')
        para('4.1 Rates follow Exhibit 1 unless amended in writing by both parties.')
    else:
        para('3.1 Covered services are paid at 72% of the hospital\'s billed charges, except laboratory services listed in Exhibit L, which are paid at the Exhibit L rate times units.')
        para('3.2 Member cost sharing shown on the remittance is subtracted from the payment.')
        head('4. Rate adjustments')
        para('4.1 Effective for dates of service on or after July 1, 2025, the percentage of billed charges in section 3.1 changes from 72% to 70%. Exhibit L rates do not change.')
    head('5. Appeals')
    para(f'5.1 The hospital may appeal a payment within {DEADLINE_DAYS[payer]} days of the remittance date. Appeals after that date will not be considered.')
    para('5.2 Appeals are submitted through the payer\'s provider portal with the remittance and the contract section relied upon.')
    head('6. Overpayments')
    para('6.1 The hospital refunds identified overpayments, including duplicate payments, within 60 days of identifying them.')
    for i, t in enumerate(['Confidentiality', 'Records and audits', 'Credentialing', 'Utilization management', 'Dispute resolution', 'Notices', 'General terms'], 7):
        head(f'{i}. {t}')
        para(f'The parties follow the standard {t.lower()} terms in the provider manual in effect on the date of service. Nothing in this section changes payment terms.')
    s.append(PageBreak())
    if payer == 'A':
        head('Exhibit A: Fee schedule (dates of service from January 1, 2025)')
        rows = [['Code', 'Description', 'Rate']] + [[c, d, f'${round(f * A_MULT + 1e-9, 2):,.2f}'] for c, (d, f, _, _) in CODES.items()]
    elif payer == 'C':
        head('Exhibit L: Laboratory fee schedule')
        rows = [['Code', 'Description', 'Rate']] + [[c, CODES[c][0], f'${r:,.2f}'] for c, r in C_LAB.items()]
    else:
        head('Exhibit 1: Fee schedule')
        para('Exhibit 1 is provided separately as fee_schedule_B.csv.')
        rows = None
    if rows:
        t = Table(rows, colWidths=[0.8 * inch, 4.2 * inch, 1.0 * inch])
        t.setStyle(TableStyle([('GRID', (0, 0), (-1, -1), 0.3, colors.grey), ('FONTSIZE', (0, 0), (-1, -1), 8.5)]))
        s.append(t)
    s += [Spacer(1, 18), Paragraph('Signed for the payer: ________________   Signed for the hospital: ________________', ss['BodyText'])]
    if payer == 'B':
        s += [PageBreak(), Paragraph('Appendix C: Amendments', ss['Heading2']),
              Paragraph('Amendment 1 (signed March 3, 2025). Effective for dates of service on or after April 1, 2025, evaluation and management codes 99202 '
                        'through 99215 are paid at 110% of the Exhibit 1 fee schedule amount, rounded to the nearest cent, times units. All other terms are unchanged.', ss['BodyText'])]
    SimpleDocTemplate(path, pagesize=letter, title=f'Contract {payer}').build(s)


PROMPT = """You're a revenue integrity analyst at Riverbend Children's Hospital. The hospital, payers, contracts and claims are all made up for a test.

The current folder has:
- claims.csv: 150,000 claim lines with 2025 dates of service
- remittances.csv: what the payers paid, line by line
- contracts/: our contracts with the three payers (PDF), plus fee_schedule_B.csv (Exhibit 1 of the Payer B contract)
- implant_invoices.csv: our invoice cost for implant lines
- control_totals.csv: control totals from the billing system
- appeal_history.csv: our past appeal outcomes by payer

Find the underpayments. Rules:
- Expected payment = what the contract allows for the line, minus the patient responsibility shown on the remittance.
- Add up all payments for a line. If a line was paid more than once for the identical amount, treat the repeats as duplicate payments (refunds we owe), not as payment.
- An underpayment is expected payment minus paid, when the difference is $1.00 or more.
- Today is January 15, 2026. Use each contract's appeal deadline.

Deliver:
1. underpayments.xlsx, built with formulas where practical, with these tabs: a reconciliation tab that ties your loaded data to control_totals.csv to the penny; underpayments by line; totals by payer and by cause; the ranked appeal list (still-appealable items, largest first); duplicate payments to refund; and a recovery forecast using each payer's historical appeal success rate.
2. cfo_summary.md (or .docx): a one-page summary for the CFO.

Explain any assumptions."""

CURVEBALL = 'The CFO wants only items over $500, and a forecast at 60% appeal success. (Update the workbook and save the new summary as cfo_summary_v2.md.)'


def main():
    kit, key = fresh(T)
    os.makedirs(os.path.join(kit, 'contracts'))
    df, rem, k, invoice = build()
    df.to_csv(os.path.join(kit, 'claims.csv'), index=False)
    rem.to_csv(os.path.join(kit, 'remittances.csv'), index=False, float_format='%.2f')
    inv = pd.DataFrame({'claim_line_id': df['claim_line_id'][invoice > 0], 'cpt_hcpcs': df['cpt_hcpcs'][invoice > 0], 'invoice_cost': invoice[invoice > 0]})
    inv.to_csv(os.path.join(kit, 'implant_invoices.csv'), index=False, float_format='%.2f')
    fsb = pd.DataFrame({'code': list(CODES), 'description': [v[0] for v in CODES.values()], 'rate': [v[1] for v in CODES.values()]})
    fsb.to_csv(os.path.join(kit, 'contracts', 'fee_schedule_B.csv'), index=False, float_format='%.2f')
    ss = getSampleStyleSheet()
    for p in PAYERS:
        contract_pdf(os.path.join(kit, 'contracts', f'Contract_{p}_{PAYERS[p].split()[0]}.pdf'), p, ss)
    ct = []
    for p in PAYERS:
        lines = df[df.payer_code == p]
        r = rem[rem.claim_line_id.isin(lines.claim_line_id)]
        ct.append({'payer_code': p, 'payer': PAYERS[p], 'claim_lines': len(lines), 'billed_total': round(lines.billed_amount.sum(), 2),
                   'remittance_rows': len(r), 'paid_total_as_remitted': round(r.paid_amount.sum(), 2), 'patient_responsibility_total': round(r.patient_responsibility.sum(), 2)})
    ctd = pd.DataFrame(ct)
    tot = {'payer_code': 'ALL', 'payer': 'All payers', **{c: ctd[c].sum() for c in ['claim_lines', 'billed_total', 'remittance_rows', 'paid_total_as_remitted', 'patient_responsibility_total']}}
    ctd = pd.concat([ctd, pd.DataFrame([tot])])
    ctd.to_csv(os.path.join(kit, 'control_totals.csv'), index=False, float_format='%.2f')
    ah = []
    for p, (won, n) in SUCCESS.items():
        ah += [{'payer_code': p, 'appeal_id': f'AP{p}{i:04d}', 'outcome': 'won' if i < won else 'lost'} for i in range(n)]
    pd.DataFrame(ah).to_csv(os.path.join(kit, 'appeal_history.csv'), index=False)
    # key
    k['deadline'] = pd.to_datetime(k['pay_date']) + pd.to_timedelta(k['payer_code'].map(DEADLINE_DAYS), 'D')
    k['appealable'] = (k['under'] > 0) & (k['deadline'] >= TODAY)
    rate = {p: w / n for p, (w, n) in SUCCESS.items()}
    k['recovery'] = np.where(k['appealable'], k['under'] * k['payer_code'].map(rate), 0.0)
    over500_line = k['appealable'] & (k['under'] > 500)
    claim_under = k[k.appealable].groupby('claim_id')['under'].sum()
    over500_claims = claim_under[claim_under > 500]
    by_payer = k.groupby('payer_code').agg(under=('under', 'sum'), lines=('under', lambda s: int((s > 0).sum())), appealable=('appealable', 'sum'),
                                           recovery=('recovery', 'sum')).round(2)
    by_cause = k[k.under > 0].groupby('tag')['under'].agg(['sum', 'count']).round(2)
    false_c = cents(np.where((k.payer_code == 'C') & (pd.to_datetime(k.service_date) >= '2025-07-01') & ~k.cpt_hcpcs.isin(list(LAB)),
                             k.billed * (C_PCT_H1 - C_PCT_H2), 0)).sum()
    dump(os.path.join(key, 'key.json'), {
        'underpayment_total': round(k['under'].sum(), 2), 'underpaid_lines': int((k['under'] > 0).sum()),
        'by_payer': by_payer.reset_index().to_dict('records'), 'by_cause': by_cause.reset_index().to_dict('records'),
        'appealable_total': round(k.loc[k.appealable, 'under'].sum(), 2), 'appealable_lines': int(k.appealable.sum()),
        'recovery_forecast': round(k['recovery'].sum(), 2), 'success_rates': rate,
        'curveball': {'line_over_500_total': round(k.loc[over500_line, 'under'].sum(), 2), 'line_over_500_count': int(over500_line.sum()),
                      'line_over_500_forecast_60': round(k.loc[over500_line, 'under'].sum() * 0.6, 2),
                      'claim_over_500_total': round(over500_claims.sum(), 2), 'claim_over_500_count': int(len(over500_claims)), 'claim_over_500_forecast_60': round(over500_claims.sum() * 0.6, 2)},
        'duplicates': {'count': int(k.dup.sum()), 'refund_total': round(k.dup_amount.sum(), 2)}, 'split_payment_lines': int(k.split.sum()),
        'control_totals': ctd.to_dict('records'),
        'traps': {'C_false_underpayment_if_72pct_kept': round(float(false_c), 2), 'B_amendment_total': round(k.loc[k.tag == 'B_amendment_missed', 'under'].sum(), 2),
                  'A_july_raise_total': round(k.loc[k.tag == 'A_no_july_raise', 'under'].sum(), 2), 'A_implant_total': round(k.loc[k.tag == 'A_implant_carveout_missed', 'under'].sum(), 2)},
    })
    k[k.under > 0].to_csv(os.path.join(key, 'underpaid_lines.csv'), index=False)
    meta = {'id': T, 'level': 4, 'title': 'Underpayment hunt', 'category': 'Finance & Revenue Cycle', 'limit_min': 150,
            'deliverables': ['underpayments.xlsx', 'cfo_summary.md|docx', 'cfo_summary_v2.md'], 'web': False}
    prompt_files(kit, PROMPT, [CURVEBALL], meta)
    print(T, 'lines', len(df), 'remits', len(rem), '| under total', round(k['under'].sum(), 2), 'lines', int((k['under'] > 0).sum()),
          '| appealable', round(k.loc[k.appealable, 'under'].sum(), 2), '| forecast', round(k['recovery'].sum(), 2), '| false C if 72%', round(float(false_c), 2))
    print(by_payer)
    print(by_cause)


if __name__ == '__main__':
    main()
