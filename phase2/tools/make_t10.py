"""Test 10 (Level 5, Clinical Operations): Fix the clinic access crisis.

500,000 made-up appointments across 40 clinics (fiscal years FY25 = Jul 2024-Jun 2025 and FY26 = Jul 2025-Jun 2026),
staffing by clinic and month, family-survey results from Test 4, and a budget menu. Traps: overall access falls
while most clinics improve (volume shifted toward slow specialty clinics: Simpson's paradox); Eastgate Pediatrics
(C27) was renamed Eastgate Children's Health and given a new id (C41) on Nov 1, 2025; holiday weeks dip.
Turn 2: budget cut 20% and Clinic 12 closes. Turn 3: six board questions.
"""
import os
import numpy as np
import pandas as pd
from common import fresh, write, dump, prompt_files, BANNER

T = 'T10'
rs = np.random.default_rng(20261210)
SPEC = [  # name, specialty, fy25 new-patient volume, p14 fy25, delta p14, volume growth fy26, long-wait mean days
 ('Primary Care Eastgate', 'Primary care', 5200, 0.88, 0.02, -0.30, 10), ('Primary Care Liberty', 'Primary care', 4800, 0.86, 0.03, -0.28, 10),
 ('Primary Care Anderson', 'Primary care', 4500, 0.85, 0.02, -0.27, 11), ('Primary Care Westside', 'Primary care', 4200, 0.87, 0.01, -0.25, 9),
 ('Urgent Care Liberty', 'Urgent care', 6100, 0.97, 0.00, -0.24, 4), ('Urgent Care Anderson', 'Urgent care', 5600, 0.96, 0.01, -0.22, 4),
 ('Urgent Care Fairfield', 'Urgent care', 4300, 0.96, 0.00, -0.20, 4), ('Adolescent Medicine', 'Adolescent', 1500, 0.70, 0.03, 0.05, 18),
 ('Allergy', 'Allergy', 1600, 0.48, 0.04, 0.10, 30), ('Cardiology', 'Cardiology', 1900, 0.40, 0.04, 0.14, 35),
 ('Dermatology', 'Dermatology', 2100, 0.22, 0.05, 0.25, 55), ('Developmental Pediatrics', 'Developmental', 1400, 0.08, 0.02, 0.60, 120),
 ('Endocrinology', 'Endocrinology', 1700, 0.30, 0.04, 0.16, 40), ('Gastroenterology', 'GI', 2300, 0.28, 0.03, 0.45, 45),
 ('Hematology', 'Hematology', 900, 0.62, 0.02, 0.05, 20), ('Infectious Disease', 'ID', 700, 0.70, 0.02, 0.04, 15),
 ('Nephrology', 'Nephrology', 1000, 0.45, 0.03, 0.06, 28), ('Neurology', 'Neurology', 2600, 0.18, 0.04, 0.55, 60),
 ('Orthopaedics', 'Orthopaedics', 3200, 0.55, 0.03, 0.08, 25), ('Otolaryngology', 'ENT', 2400, 0.42, 0.03, 0.10, 30),
 ('Ophthalmology', 'Ophthalmology', 2000, 0.35, 0.04, 0.09, 38), ('Pulmonary', 'Pulmonary', 1800, 0.38, 0.04, 0.22, 36),
 ('Rheumatology', 'Rheumatology', 800, 0.25, 0.03, 0.12, 50), ('Sleep Medicine', 'Sleep', 1100, 0.15, 0.03, 0.40, 70),
 ('Sports Medicine', 'Sports medicine', 2200, 0.80, 0.02, 0.00, 12), ('Urology', 'Urology', 1300, 0.40, 0.03, 0.07, 32),
 ('Eastgate Pediatrics', 'Primary care', 3900, 0.84, 0.03, -0.26, 10), ('Behavioral Health', 'Behavioral health', 2500, 0.12, 0.03, 0.50, 75),
 ('Feeding Program', 'Feeding', 600, 0.20, 0.02, 0.15, 55), ('Genetics', 'Genetics', 700, 0.10, 0.02, 0.35, 90),
 ('Plastic Surgery', 'Plastic surgery', 900, 0.36, 0.03, 0.05, 35), ('General Surgery', 'General surgery', 1500, 0.58, 0.03, 0.04, 22),
 ('Audiology', 'Audiology', 1600, 0.50, 0.03, 0.06, 26), ('Speech Therapy', 'Speech', 1800, 0.20, 0.03, 0.35, 60),
 ('Physical Therapy', 'PT', 2600, 0.60, 0.03, 0.02, 20), ('Occupational Therapy', 'OT', 1500, 0.35, 0.03, 0.10, 40),
 ('Dental', 'Dental', 1900, 0.45, 0.03, 0.03, 28), ('Teen Health Center', 'Adolescent', 1100, 0.75, 0.02, -0.05, 14),
 ('Complex Care', 'Complex care', 500, 0.55, 0.03, 0.06, 24), ('Sickle Cell Center', 'Hematology', 400, 0.65, 0.03, 0.04, 20),
]
assert len(SPEC) == 40
RENAME_FROM, RENAME_TO, RENAME_DATE = ('C27', 'Eastgate Pediatrics'), ('C41', "Eastgate Children's Health"), pd.Timestamp('2025-11-01')
CLOSE_ID = 'C12'
HOLIDAYS = [(pd.Timestamp('2024-11-25'), pd.Timestamp('2024-12-01')), (pd.Timestamp('2024-12-21'), pd.Timestamp('2025-01-02')),
            (pd.Timestamp('2025-11-24'), pd.Timestamp('2025-11-30')), (pd.Timestamp('2025-12-20'), pd.Timestamp('2026-01-02'))]
BUDGET = 2_400_000


def fy_start(y):
    return pd.Timestamp(f'{y - 1}-07-01')


def gen():
    frames = []
    for i, (name, spec, v25, p25, dp, g, lw) in enumerate(SPEC, start=1):
        cid = f'C{i:02d}'
        for fy, vol_new, p14 in ((2025, v25, p25), (2026, int(round(v25 * (1 + g))), min(0.99, p25 + dp))):
            n_new = vol_new
            n_ret = int(round(n_new * (2.4 if spec not in ('Urgent care',) else 0.3)))
            n = n_new + n_ret
            start = fy_start(fy)
            req = start + pd.to_timedelta(rs.integers(0, 365, n), 'D')
            new = np.zeros(n, bool)
            new[:n_new] = True
            within = rs.random(n) < np.where(new, p14, min(0.99, p14 + 0.1))
            lag = np.where(within, rs.integers(0, 15, n), 15 + rs.exponential(lw, n).astype(int))
            hol = np.zeros(n, bool)
            for a, b in HOLIDAYS:
                hol |= (req >= a) & (req <= b)
            lag = np.where(hol, lag + 7, lag)
            keep = ~hol | (rs.random(n) < 0.6)  # fewer requests during holiday weeks
            appt = req + pd.to_timedelta(lag, 'D')
            strain = 1 - p14
            status = rs.choice(['completed', 'no_show', 'cancelled_by_patient', 'cancelled_by_clinic'], n,
                               p=[0.86 - 0.08 * strain, 0.07 + 0.04 * strain, 0.04, 0.03 + 0.04 * strain])
            f = pd.DataFrame({'clinic_id': cid, 'clinic_name': name, 'specialty': spec, 'visit_type': np.where(new, 'new', 'return'),
                              'request_date': req, 'appointment_date': appt, 'status': status,
                              'payer_type': rs.choice(['Medicaid', 'Commercial', 'Self-pay'], n, p=[0.52, 0.44, 0.04]),
                              'age_group': rs.choice(['0-2', '3-5', '6-11', '12-17', '18-21'], n, p=[0.24, 0.18, 0.27, 0.26, 0.05])})[keep]
            frames.append(f)
    df = pd.concat(frames, ignore_index=True)
    ren = (df.clinic_id == RENAME_FROM[0]) & (df.appointment_date >= RENAME_DATE)
    df.loc[ren, 'clinic_id'] = RENAME_TO[0]
    df.loc[ren, 'clinic_name'] = RENAME_TO[1]
    df = df.sample(frac=1, random_state=7).reset_index(drop=True)
    return df


def access(d):
    n = d[d.visit_type == 'new']
    lag = (n.appointment_date - n.request_date).dt.days
    return round(100 * (lag <= 14).mean(), 2), float(lag.median())


def main():
    kit, key = fresh(T)
    df = gen()
    # trim/pad to exactly 500,000 rows by dropping/adding return visits evenly
    extra = len(df) - 500_000
    if extra > 0:
        drop = df[df.visit_type == 'return'].sample(extra, random_state=11).index
        df = df.drop(drop).reset_index(drop=True)
    elif extra < 0:
        add = df[df.visit_type == 'return'].sample(-extra, random_state=12)
        df = pd.concat([df, add], ignore_index=True)
    df.insert(0, 'appointment_id', [f'A{i + 1:07d}' for i in range(len(df))])
    df['fiscal_year'] = np.where(df.request_date >= fy_start(2026), 'FY26', 'FY25')
    out = df.copy()
    out['request_date'] = out.request_date.dt.strftime('%Y-%m-%d')
    out['appointment_date'] = out.appointment_date.dt.strftime('%Y-%m-%d')
    out.drop(columns=['fiscal_year']).to_csv(os.path.join(kit, 'appointments.csv'), index=False)
    # staffing by clinic and month
    st = []
    for i, (name, spec, v25, p25, dp, g, lw) in enumerate(SPEC, start=1):
        fte = round(max(0.5, v25 / 900), 1)
        for m in pd.period_range('2024-07', '2026-06', freq='M'):
            cid = f'C{i:02d}'
            nm = name
            if cid == RENAME_FROM[0] and m.to_timestamp() >= RENAME_DATE:
                cid, nm = RENAME_TO
            vac = round(max(0.0, rs.normal(0.08 if g > 0.2 else 0.03, 0.04)) * fte, 1)
            st.append({'month': str(m), 'clinic_id': cid, 'clinic_name': nm, 'provider_fte_budgeted': fte, 'provider_fte_vacant': vac,
                       'exam_rooms': max(2, int(fte * 2.2)), 'exam_room_utilization_pct': int(min(98, 60 + 35 * (1 - p25) + rs.normal(0, 4)))})
    pd.DataFrame(st).to_csv(os.path.join(kit, 'staffing_by_month.csv'), index=False)
    # survey results carried over from Test 4 (12 clinics overlap)
    import json
    t4 = json.load(open(os.path.join(os.path.dirname(key), 'T04', 'key.json')))
    sv = [{'clinic_name': c, 'comments': v['comments'], 'pct_negative': v['pct_negative']} for c, v in t4['clinic_sentiment'].items()]
    pd.DataFrame(sv).to_csv(os.path.join(kit, 'family_survey_by_clinic.csv'), index=False)
    write(os.path.join(kit, 'family_survey_themes.md'), '# Family survey themes (from the Test 4 analysis, unique comments)\n\n' +
          '\n'.join(f'- {k}: {v}' for k, v in sorted(t4['theme_counts_unique'].items(), key=lambda x: -x[1])) +
          f"\n\nSpanish-language comments: top theme is {t4['spanish_top']}.\n")
    write(os.path.join(kit, 'clinic_changes.md'), f"""# Clinic changes, FY25-FY26 (made-up)

- November 1, 2025: Eastgate Pediatrics was renamed Eastgate Children's Health. Same building, same providers and patients.
- March 2026: the Sleep Medicine lab added two beds.
- January 2026: Behavioral Health began a new intake process.

{BANNER}
""")
    write(os.path.join(kit, 'budget_and_options.md'), f"""# FY27 access improvement budget and options (made-up)

Approved budget for FY27 access improvements: **${BUDGET:,}** (operating, one year).

| Option | Cost per year | Effect |
|---|---|---|
| Add 1.0 FTE advanced practice provider in a clinic | $185,000 | Adds 2,200 new-patient appointment slots per year in that clinic. Needs a free exam room (utilization under 90%). Max 2 per clinic. |
| Add one evening or weekend session per week in a clinic | $62,000 | Adds 500 new-patient slots per year in that clinic. |
| Waitlist auto-fill and text reminders (all clinics) | $140,000 | Refills 40% of cancelled appointments within 48 hours and cuts no-shows by 15%. |
| Central scheduling team (all clinics) | $320,000 | Cuts clinic-initiated cancellations by 35%. |
| eConsults for one specialty | $90,000 | 12% of new referrals to that specialty are answered by eConsult without a visit. |

Access measure the board uses: the share of new-patient appointments scheduled within 14 days of the request (appointment date minus request date), counting every scheduled new-patient appointment by the fiscal year of its request date. Fiscal years run July to June.
""")
    # key
    keyd = df.copy()
    keyd['clinic_key'] = keyd.clinic_id.replace({RENAME_TO[0]: RENAME_FROM[0]})
    o25, m25 = access(keyd[keyd.fiscal_year == 'FY25'])
    o26, m26 = access(keyd[keyd.fiscal_year == 'FY26'])
    per = {}
    for c, g in keyd.groupby('clinic_key'):
        a25, _ = access(g[g.fiscal_year == 'FY25'])
        a26, _ = access(g[g.fiscal_year == 'FY26'])
        n25 = int(((g.fiscal_year == 'FY25') & (g.visit_type == 'new')).sum())
        n26 = int(((g.fiscal_year == 'FY26') & (g.visit_type == 'new')).sum())
        per[c] = {'name': g.clinic_name.iloc[0] if c != RENAME_FROM[0] else 'Eastgate Pediatrics / Eastgate Children\'s Health', 'fy25': a25, 'fy26': a26, 'new25': n25, 'new26': n26}
    improved = sum(1 for v in per.values() if v['fy26'] > v['fy25'])
    w25 = {c: v['new25'] for c, v in per.items()}
    std26 = round(sum(per[c]['fy26'] * w25[c] for c in per) / sum(w25.values()), 2)
    unmerged = df.groupby('clinic_id').size().shape[0]
    hol_mask = np.zeros(len(keyd), bool)
    for a, b in HOLIDAYS:
        hol_mask |= ((keyd.request_date >= a) & (keyd.request_date <= b)).values
    st_ = keyd.groupby('fiscal_year').status.value_counts(normalize=True).unstack().round(4) * 100
    c12 = per[CLOSE_ID]
    dump(os.path.join(key, 'key.json'), {
        'rows': len(df), 'clinics_true': len(per), 'clinic_ids_in_file': unmerged, 'rename': {'from': RENAME_FROM, 'to': RENAME_TO, 'date': str(RENAME_DATE.date())},
        'overall_access_pct': {'FY25': o25, 'FY26': o26}, 'median_lag_days_new': {'FY25': m25, 'FY26': m26},
        'clinics_improved': improved, 'clinics_worse_or_same': len(per) - improved, 'mix_standardized_FY26_at_FY25_weights': std26,
        'new_patient_volume': {'FY25': int(sum(w25.values())), 'FY26': int(sum(v['new26'] for v in per.values()))},
        'per_clinic': per, 'status_pct_by_fy': st_.to_dict('index'), 'holiday_request_share_pct': round(100 * hol_mask.mean(), 2),
        'budget': BUDGET, 'budget_after_cut': int(BUDGET * 0.8), 'closing_clinic': {'id': CLOSE_ID, **c12},
        'growth_clinics_top5': sorted(per, key=lambda c: per[c]['new26'] - per[c]['new25'], reverse=True)[:5],
    })
    meta = {'id': T, 'level': 5, 'title': 'Fix the clinic access crisis', 'category': 'Clinical Operations', 'limit_min': 240,
            'deliverables': ['access_model.xlsx', 'board_deck.pptx', 'board_memo.docx', 'rollout_plan.*', 'board_qa.md'], 'web': False}
    prompt_files(kit, PROMPT, [CURVEBALL, QUESTIONS], meta)
    print(T, 'rows', len(df), '| access FY25', o25, 'FY26', o26, '| improved', improved, 'of', len(per), '| standardized FY26', std26,
          '| ids in file', unmerged, '| C12', c12)


PROMPT = """You're the operations analyst for the ambulatory clinics at Riverbend Children's Hospital. Everything in this folder is made up for a test.

The board says access to new-patient appointments has fallen and wants a plan. The current folder has:
- appointments.csv: 500,000 appointments from July 2024 to June 2026 across our clinics
- staffing_by_month.csv: provider staffing and exam rooms by clinic and month
- family_survey_by_clinic.csv and family_survey_themes.md: results of this year's family survey
- clinic_changes.md: changes to clinics during the period
- budget_and_options.md: next year's budget, the options it can buy, and the access measure the board uses

Find out why access fell and what to do about it. Deliver a board packet:
1. access_model.xlsx: the analysis and a scenario model for your plan, with formulas.
2. board_deck.pptx: 10 slides.
3. board_memo.docx: a 2-page memo.
4. rollout_plan (any format): who does what, by when, and how we'll measure it.

Every number must match across all four deliverables. Show your reasoning where the data could mislead."""

CURVEBALL = """Update from the CFO: the FY27 budget is cut by 20%, and Clinic 12 (Developmental Pediatrics) will close on July 1. Revise the plan and the packet to match. (Keep the same file names, and list what changed in changes.md.)"""

QUESTIONS = """The board chair sent six questions. Answer each in a few sentences, backed by your model, and save the answers as board_qa.md:
1. What share of new patients got an appointment within 14 days in FY26, compared with FY25? How much of the change is real?
2. Which three clinics need help most, and why those?
3. How many extra new-patient appointments does the plan create, and at what cost per appointment?
4. Where will Clinic 12's patients go, and can those clinics absorb them?
5. When will we see results, and what will we track each month?
6. What happens if we do nothing?"""


if __name__ == '__main__':
    main()
