"""Single source of truth: computes every number used in the four deliverables -> work/facts.json"""
import json
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import pandas as pd  # noqa: E402

from model import (B, CLIN, P, evaluate, optimise, describe, NO_APP, NO_EC_SPECS, CLOSED, CLOSURE_DATE,  # noqa: E402
                   baseline, BUDGET_ORIGINAL)

ROOT = sys.argv[1] if len(sys.argv) > 1 else '.'
F = {'params': P}
NM = {c['cid']: c['name'] for c in CLIN}
BYID = {c['cid']: c for c in CLIN}

# ---------------- headline
h = B['headline']
F['fy25'] = {'n': h['2025']['n'], 'w': h['2025']['w'], 'p': h['2025']['w'] / h['2025']['n']}
F['fy26'] = {'n': h['2026']['n'], 'w': h['2026']['w'], 'p': h['2026']['w'] / h['2026']['n']}
F['change_pts'] = (F['fy26']['p'] - F['fy25']['p']) * 100

# ---------------- segments
seg = {}
for s, d in B['segment'].items():
    seg[s] = {}
    for fy in ['2025', '2026']:
        seg[s][fy] = {'n': d[fy]['n'], 'w': d[fy]['w'], 'p': d[fy]['w'] / d[fy]['n'],
                      'share': d[fy]['n'] / h[fy]['n']}
    seg[s]['dn'] = d['2026']['n'] - d['2025']['n']
    seg[s]['dn_pct'] = d['2026']['n'] / d['2025']['n'] - 1
F['segments'] = seg

# ---------------- clinic-level symmetric decomposition
N25 = sum(c['n25'] for c in CLIN)
N26 = sum(c['n26'] for c in CLIN)
rate = mix = 0.0
rate_w25 = rate_w26 = 0.0
rows = []
for c in CLIN:
    s25, s26 = c['n25'] / N25, c['n26'] / N26
    p25, p26 = c['w25'] / c['n25'], c['w26'] / c['n26']
    r = (s25 + s26) / 2 * (p26 - p25)
    m = (s26 - s25) * (p25 + p26) / 2
    rate += r
    mix += m
    rate_w25 += s25 * (p26 - p25)
    rate_w26 += s26 * (p26 - p25)
    se = math.sqrt(p25 * (1 - p25) / c['n25'] + p26 * (1 - p26) / c['n26'])
    z = (p26 - p25) / se
    rows.append(dict(cid=c['cid'], name=c['name'], seg=c['segment'], n25=c['n25'], n26=c['n26'], p25=p25, p26=p26,
                     rate=r, mix=m, z=z, long26=c['n26'] - c['w26'], med26=c['med26'], util26=c['util26'],
                     util26_h2=c['util26_h2'], rooms=c['rooms']))
F['decomp'] = {'rate_pts': rate * 100, 'mix_pts': mix * 100, 'total_pts': (rate + mix) * 100}
F['mix_adjusted'] = {'fy26_at_fy25_mix': F['fy25']['p'] + rate_w25, 'fy25_at_fy26_mix': F['fy26']['p'] - rate_w26}
F['clinic_sig'] = {'improved_sig': sum(1 for r in rows if r['z'] > 1.96),
                   'worse_sig': sum(1 for r in rows if r['z'] < -1.96),
                   'improved_any': sum(1 for r in rows if r['p26'] > r['p25']),
                   'worse_any': sum(1 for r in rows if r['p26'] < r['p25']),
                   'n_clinics': len(rows),
                   'largest_decline': min(rows, key=lambda r: r['p26'] - r['p25'])}
F['clinic_rows'] = rows
spec_rows = [r for r in rows if r['seg'] == 'Specialty & therapy']
F['long_wait_total'] = F['fy26']['n'] - F['fy26']['w']
F['long_wait_specialty'] = sum(r['long26'] for r in spec_rows)
top = sorted(spec_rows, key=lambda r: -r['long26'])
F['top_long'] = [r for r in top if r['long26'] >= 1000]
F['top_long_sum'] = sum(r['long26'] for r in F['top_long'])

# monthly / quarterly baselines (by request month)
mdf = pd.DataFrame(B['monthly'])
mdf['q'] = pd.PeriodIndex(mdf.month, freq='M').asfreq('Q-JUN').astype(str)
q = mdf.groupby('q')[['n', 'w']].sum()
F['quarters'] = {k: {'n': int(v.n), 'w': int(v.w), 'p': v.w / v.n} for k, v in q.iterrows()}
F['monthly'] = B['monthly']

# ---------------- checks
ck = B['checks']
F['checks'] = ck
F['checks_p'] = {k: {fy: v[fy]['w'] / v[fy]['n'] for fy in v} for k, v in ck.items()
                 if isinstance(v, dict) and k.endswith('measure')}
eg = ck['eastgate_split']
F['eastgate'] = {'c27_fy25_n': eg['C27_2025']['n'], 'c27_fy26_n': eg['C27_2026']['n'], 'c41_fy26_n': eg['C41_2026']['n'],
                 'merged_fy26_n': eg['C27_2026']['n'] + eg['C41_2026']['n'],
                 'merged_p25': eg['C27_2025']['w'] / eg['C27_2025']['n'],
                 'merged_p26': (eg['C27_2026']['w'] + eg['C41_2026']['w']) / (eg['C27_2026']['n'] + eg['C41_2026']['n'])}
F['payer_total'] = B['payer_total']
F['payer'] = B['payer']
va = pd.DataFrame(B['volume_all'])
F['volume_all'] = va.groupby(['seg', 'fy']).n.sum().unstack().to_dict()
F['bh_monthly'] = B['bh_monthly']
bh = pd.DataFrame(B['bh_monthly'])
pre = bh[(bh.month >= '2025-07') & (bh.month <= '2025-12')]
post = bh[bh.month >= '2026-01']
F['bh_intake'] = {'pre_p': pre.w.sum() / pre.n.sum(), 'post_p': post.w.sum() / post.n.sum(),
                  'pre_n_month': pre.n.mean(), 'post_n_month': post.n.mean()}

# survey
sv = pd.read_csv(f'{ROOT}/family_survey_by_clinic.csv')
acc = {c['name']: c for c in CLIN}
srows = []
for _, r in sv.iterrows():
    c = acc[r.clinic_name]
    srows.append({'clinic': r.clinic_name, 'comments': int(r.comments), 'pct_negative': float(r.pct_negative),
                  'p26': c['w26'] / c['n26'], 'med26': c['med26']})
sdf = pd.DataFrame(srows)
F['survey'] = {'rows': srows, 'corr': float(sdf[['pct_negative', 'p26']].corr().iloc[0, 1]),
               'comments': int(sdf.comments.sum()), 'clinics': len(sdf)}
F['survey_themes'] = {'wait_time': 787, 'scheduling_access': 528, 'communication': 514, 'staff_courtesy': 466,
                      'parking_wayfinding': 302, 'language_access': 253, 'billing_cost': 220,
                      'facility_comfort': 180, 'child_comfort': 157, 'portal_tech': 76}

# ---------------- plans (revision 2: budget cut 20%, Developmental Pediatrics closes July 1, 2027)
F['budget'] = {'original': BUDGET_ORIGINAL, 'cut': P['budget_cut'], 'revised': P['budget']}
W_l, N_l, p_l = baseline()
F['lfl'] = {'n': N_l, 'w': W_l, 'p': p_l}                       # FY26, clinics open in FY28 (like-for-like)
F['closure_pts'] = (p_l - F['fy26']['p']) * 100                 # mechanical lift from closing C12
cl = BYID['C12']
mcl = pd.DataFrame(B['monthly_clinic']['C12'])
mcl['q'] = pd.PeriodIndex(mcl.month, freq='M').asfreq('Q-JUN').astype(str)
qcl = mcl.groupby('q')[['n', 'w']].sum()
F['closing'] = {'cid': 'C12', 'name': NM['C12'], 'date': CLOSURE_DATE, 'n26': cl['n26'], 'w26': cl['w26'],
                'p26': cl['w26'] / cl['n26'], 'long26': cl['n26'] - cl['w26'], 'med26': cl['med26'], 'mean26': cl['mean26'],
                'ret26': cl['ret26'], 'queue': cl['n26'] / 365 * cl['mean26'], 'util26': cl['util26'],
                'quarters': {k: {'n': int(v.n), 'w': int(v.w)} for k, v in qcl.iterrows()}}
v1 = json.load(open(f'{ROOT}/work/archive_v1/facts_v1.json'))
F['v1'] = {'cost': v1['rec']['cost'], 'measure': v1['rec']['measure'], 'moved': v1['rec']['moved'], 'plan': v1['rec']['plan'],
           'n_sessions': v1['rec']['n_sessions'], 'n_session_clinics': v1['rec']['n_session_clinics'], 'n_apps': v1['rec']['n_apps'],
           'low': v1['sens']['0.5_0.8'], 'high': v1['sens']['1.0_0.8'], 'fy27': v1['fy27_proj'], 'fy28': v1['fy28_proj'],
           'spend27': v1['spend_fy27'], 'sp_after': v1['rec']['seg_after']['Specialty & therapy'],
           'glide': [g['proj_p'] for g in v1['glide']], 'budget': v1['params']['budget'],
           'by_opt': v1['rec']['by_opt'], 'fb': v1['scenarios'][1]['measure'], 'cs': v1['scenarios'][2]['measure'],
           'ah': v1['scenarios'][3]['measure']}

plan_rec, ev_rec = optimise(P)
plan_rec_named = describe(plan_rec)
# fallback: Neurology room not confirmed -> second Neurology session + Neurology eConsult
plan_fb = json.loads(json.dumps(plan_rec))
plan_fb['apps'].pop('C18')
plan_fb['sessions']['C18'] = plan_fb['sessions'].get('C18', 0) + 1
plan_fb['econsult'] = plan_fb['econsult'] + ['Neurology']
ev_fb = evaluate(plan_fb)
# best plan that includes the central scheduling team
plan_cs, ev_cs = optimise(P, force={'CS': 1})
# APP-heavy: one APP in each eligible open specialty clinic, largest backlog first, + waitlist
elig = sorted([c for c in CLIN if c['segment'] == 'Specialty & therapy' and c['util26'] < P['util_limit'] and c['cid'] not in NO_APP
               and c['cid'] not in CLOSED], key=lambda c: -(c['n26'] - c['w26']))
nap = (P['budget'] - P['wl_cost']) // P['app_cost']
plan_ah = {'apps': {c['cid']: 1 for c in elig[:nap]}, 'sessions': {}, 'econsult': [], 'waitlist': 1, 'central': 0}
ev_ah = evaluate(plan_ah)
# reference: what the original $2.4M would buy with the closure applied
plan_or, ev_or = optimise({**P, 'budget': BUDGET_ORIGINAL})


def pack(name, plan, ev, note):
    return {'name': name, 'plan': plan, 'named': describe(plan), 'measure': ev['measure'], 'cost': ev['cost'],
            'moved': sum(r['conv_total'] for r in ev['rows']), 'diverted': ev['diverted'],
            'by_opt': ev['by_opt'], 'note': note, 'N': ev['N'], 'W': ev['W'],
            'n_apps': sum(plan['apps'].values()), 'n_sessions': sum(plan['sessions'].values())}


F['scenarios'] = [
    pack('Recommended plan', plan_rec, ev_rec, 'Optimised within the reduced $1,920,000 budget, the room rule and the NP/PA rule; '
                                               'no options in Developmental Pediatrics (closing)'),
    pack('Fallback: no Neurology APP', plan_fb, ev_fb,
         'If a Neurology exam room cannot be confirmed: 2nd Neurology session + Neurology eConsult instead of the APP'),
    pack('Best plan with central scheduling', plan_cs, ev_cs, 'Optimised with the central scheduling team forced in'),
    pack('APP-heavy', plan_ah, ev_ah, f'{nap} APPs in the eligible clinics with the most long waits + waitlist tool; no sessions'),
    pack('Original $2.4M budget (reference)', plan_or, ev_or, 'What the uncut $2,400,000 would buy, with the closure applied'),
]
F['rec'] = {'plan': plan_rec, 'named': plan_rec_named, 'measure': ev_rec['measure'], 'cost': ev_rec['cost'],
            'moved': sum(r['conv_total'] for r in ev_rec['rows']), 'diverted': ev_rec['diverted'],
            'by_opt': ev_rec['by_opt'], 'N': ev_rec['N'], 'W': ev_rec['W'],
            'rows': [{k: v for k, v in r.items()} for r in ev_rec['rows']]}
F['rec']['gain_pts_lfl'] = (ev_rec['measure'] - p_l) * 100
F['rec']['gain_pts_reported'] = (ev_rec['measure'] - F['fy26']['p']) * 100
F['rec']['n_apps'] = sum(plan_rec['apps'].values())
F['rec']['n_sessions'] = sum(plan_rec['sessions'].values())
F['rec']['n_session_clinics'] = len(plan_rec['sessions'])
F['rec']['cost_apps'] = F['rec']['n_apps'] * P['app_cost']
F['rec']['cost_sessions'] = F['rec']['n_sessions'] * P['ses_cost']
F['rec']['cost_econsult'] = len(plan_rec['econsult']) * P['ec_cost']
F['rec']['cost_waitlist'] = plan_rec['waitlist'] * P['wl_cost']
F['rec']['unallocated'] = P['budget'] - ev_rec['cost']
F['rec']['clinic_after'] = {r['cid']: {'p_before': BYID[r['cid']]['w26'] / BYID[r['cid']]['n26'],
                                       'p_after': (r['Wnew'] / r['Np']) if r['Np'] else None, 'moved': r['conv_total']}
                            for r in ev_rec['rows']}
seg_after = {}
for s_ in ['Primary care', 'Urgent care', 'Specialty & therapy']:
    rr = [r for r in ev_rec['rows'] if BYID[r['cid']]['segment'] == s_ and r['open']]
    seg_after[s_] = sum(r['Wnew'] for r in rr) / sum(r['Np'] for r in rr)
F['rec']['seg_after'] = seg_after
sp_open = [c for c in CLIN if c['segment'] == 'Specialty & therapy' and c['cid'] not in CLOSED]
F['sp26_lfl'] = sum(c['w26'] for c in sp_open) / sum(c['n26'] for c in sp_open)

# sensitivity grid (fixed recommended plan)
grid = {}
for eff in [0.5, 0.75, 1.0]:
    for ce in [0.7, 0.8, 0.9]:
        grid[f'{eff}_{ce}'] = evaluate(plan_rec, {**P, 'eff': eff, 'ceiling': ce})['measure']
F['sens'] = grid
# closure sensitivity: share of Developmental Pediatrics referrals redirected to our other clinics with no added capacity
RED = 0.5
F['redirect'] = {'share': RED, 'referrals': RED * cl['n26'],
                 'measure': ev_rec['W'] / (ev_rec['N'] + RED * cl['n26'])}


# ---------------- standalone option economics (each option alone vs the like-for-like FY26 baseline)
def standalone(plan):
    ev = evaluate(plan)
    moved = sum(r['conv_total'] for r in ev['rows'])
    return {'moved': moved, 'measure': ev['measure'], 'cost': ev['cost'],
            'gain_pts': (ev['measure'] - p_l) * 100, 'diverted': ev['diverted']}


empty = {'apps': {}, 'sessions': {}, 'econsult': [], 'waitlist': 0, 'central': 0}
econ = {
    'APP (Neurology)': standalone({**empty, 'apps': {'C18': 1}}),
    'Evening/weekend session (Behavioral Health)': standalone({**empty, 'sessions': {'C28': 1}}),
    'Waitlist auto-fill + reminders': standalone({**empty, 'waitlist': 1}),
    'eConsult (Behavioral Health)': standalone({**empty, 'econsult': ['Behavioral health']}),
    'Central scheduling team': standalone({**empty, 'central': 1}),
}
for k, v in econ.items():
    v['cost_per_moved'] = v['cost'] / v['moved']
    v['pts_per_100k'] = v['gain_pts'] / (v['cost'] / 100000)
F['econ'] = econ
op = [c for c in CLIN if c['cid'] not in CLOSED]
tot_pc = sum(c['pc26'] for c in op)
tot_ns = sum(c['ns26'] for c in op)
tot_cc = sum(c['cc26'] for c in op)
F['sys'] = {'pc26': tot_pc, 'ns26': tot_ns, 'cc26': tot_cc, 'n26': N_l,
            'wl_slots': P['wl_refill'] * tot_pc + P['wl_noshow'] * tot_ns, 'cs_slots': P['cs_cut'] * tot_cc}

# ---------------- glide path (quarterly), same arithmetic as the Excel Glide_Path sheet
ACT = {  # share of each option's full annual effect active in requests made that quarter
    'waitlist': [1 / 3, 1, 1, 1, 1, 1],
    'econsult': [0, 2 / 3, 1, 1, 1, 1],
    'sessions': [0.25, 1, 1, 1, 1, 1],
    'app': [0, 5 / 12, 1, 1, 1, 1],
    'central': [0, 0, 0, 0, 0, 0],
}
QLAB = ['FY27 Q3 (Jan-Mar 2027)', 'FY27 Q4 (Apr-Jun 2027)', 'FY28 Q1 (Jul-Sep 2027)', 'FY28 Q2 (Oct-Dec 2027)',
        'FY28 Q3 (Jan-Mar 2028)', 'FY28 Q4 (Apr-Jun 2028)']
QBASE = ['2026Q3', '2026Q4', '2026Q1', '2026Q2', '2026Q3', '2026Q4']  # FY26 same quarter (Q-JUN labels)
OPEN_Q = [False, False, True, True, True, True]                       # FY28 quarters exclude the closed clinic
dW_e = sum(r['W'] - r['Wp'] for r in ev_rec['rows'])
D_e = ev_rec['diverted']
glide = []
for i, (lab, qb) in enumerate(zip(QLAB, QBASE)):
    bq = F['quarters'][qb]
    bn, bw = bq['n'], bq['w']
    if OPEN_Q[i]:
        bn -= F['closing']['quarters'][qb]['n']
        bw -= F['closing']['quarters'][qb]['w']
    num = bw + (sum(ev_rec['by_opt'][o] * ACT[o][i] for o in ACT) - dW_e * ACT['econsult'][i]) / 4
    den = bn - D_e * ACT['econsult'][i] / 4
    glide.append({'quarter': lab, 'base_q': qb, 'base_p': bw / bn, 'proj_p': num / den, 'num': num, 'den': den,
                  'excl_closed': OPEN_Q[i]})
F['glide'] = glide
F['glide_act'] = ACT
F['dW_e'] = dW_e
F['D_e'] = D_e
q1, q2 = F['quarters']['2026Q1'], F['quarters']['2026Q2']
F['fy27_proj'] = (q1['w'] + q2['w'] + glide[0]['num'] + glide[1]['num']) / (q1['n'] + q2['n'] + glide[0]['den'] + glide[1]['den'])
F['fy28_proj'] = sum(g['num'] for g in glide[2:]) / sum(g['den'] for g in glide[2:])

# ---------------- spend schedule (12-month run-rate, months active in FY27)
n_w1 = sum(v for k, v in plan_rec['sessions'].items() if BYID[k]['med26'] >= 39)
SP = [
    {'item': 'Waitlist auto-fill + text reminders', 'units': 1, 'unit_cost': P['wl_cost'], 'golive': '2027-03-01', 'm27': 4},
    {'item': 'eConsult - Behavioral Health', 'units': len(plan_rec['econsult']), 'unit_cost': P['ec_cost'], 'golive': '2027-04-01', 'm27': 3},
    {'item': 'Evening/weekend sessions - wave 1', 'units': n_w1, 'unit_cost': P['ses_cost'], 'golive': '2027-02-01', 'm27': 5},
    {'item': 'Evening/weekend sessions - wave 2', 'units': F['rec']['n_sessions'] - n_w1, 'unit_cost': P['ses_cost'], 'golive': '2027-03-01', 'm27': 4},
    {'item': 'Advanced practice providers (1.0 FTE each)', 'units': F['rec']['n_apps'], 'unit_cost': P['app_cost'], 'golive': '2027-05-01', 'm27': 2},
]
for s_ in SP:
    s_['annual'] = s_['units'] * s_['unit_cost']
    s_['fy27'] = s_['annual'] * s_['m27'] / 12
F['spend'] = SP
F['spend_fy27'] = sum(s_['fy27'] for s_ in SP)
F['spend_annual'] = sum(s_['annual'] for s_ in SP)
F['wave1'] = sorted([k for k in plan_rec['sessions'] if BYID[k]['med26'] >= 39], key=lambda k: -BYID[k]['med26'])
F['wave2'] = sorted([k for k in plan_rec['sessions'] if k not in F['wave1']], key=lambda k: -BYID[k]['med26'])
F['names'] = NM
F['no_app'] = sorted(NO_APP)
F['no_ec_specs'] = sorted(NO_EC_SPECS)
F['closed'] = sorted(CLOSED)

# ---------------- board chair Q&A (every figure also computed by formula on the Board_QA sheet)
rows_ = {r['cid']: r for r in ev_rec['rows']}
qa = {}
qa['long25'] = F['fy25']['n'] - F['fy25']['w']
qa['long26'] = F['fy26']['n'] - F['fy26']['w']
qa['long_chg'] = qa['long26'] - qa['long25']
top3 = ['C28', 'C18', 'C14']                      # Behavioral Health, Neurology, Gastroenterology
qa['top3'] = []
for cid in top3:
    c = BYID[cid]
    r = rows_[cid]
    spend = plan_rec['apps'].get(cid, 0) * P['app_cost'] + plan_rec['sessions'].get(cid, 0) * P['ses_cost'] \
        + (P['ec_cost'] if c['specialty'] in plan_rec['econsult'] else 0)
    qa['top3'].append({'cid': cid, 'name': NM[cid], 'long26': c['n26'] - c['w26'], 'med26': c['med26'], 'p26': c['w26'] / c['n26'],
                       'util26': c['util26'], 'util26_h2': c['util26_h2'], 'n25': c['n25'], 'n26': c['n26'],
                       'growth': c['n26'] - c['n25'], 'growth_pct': c['n26'] / c['n25'] - 1, 'p_after': r['Wnew'] / r['Np'],
                       'spend': spend, 'apps': plan_rec['apps'].get(cid, 0), 'sessions': plan_rec['sessions'].get(cid, 0),
                       'econsult': c['specialty'] in plan_rec['econsult']})
qa['top3_long'] = sum(t['long26'] for t in qa['top3'])
qa['top3_long_share'] = qa['top3_long'] / F['long_wait_total']
qa['top3_growth'] = sum(t['growth'] for t in qa['top3'])
qa['top3_growth_share'] = qa['top3_growth'] / F['segments']['Specialty & therapy']['dn']
qa['top3_spend'] = sum(t['spend'] for t in qa['top3'])
qa['top3_spend_share'] = qa['top3_spend'] / ev_rec['cost']
se_tot = {k: sum(r['se'][k] for r in ev_rec['rows']) for k in ['waitlist', 'central', 'econsult', 'app', 'sessions']}
qa['slots_app'] = se_tot['app']
qa['slots_ses'] = se_tot['sessions']
qa['slots_wl'] = se_tot['waitlist']
qa['slots_ec'] = se_tot['econsult']
qa['slots_new'] = se_tot['app'] + se_tot['sessions']
qa['slots_total'] = sum(se_tot.values())
qa['cost_per_app_slot'] = F['rec']['cost_apps'] / se_tot['app']
qa['cost_per_ses_slot'] = F['rec']['cost_sessions'] / se_tot['sessions']
qa['cost_per_new_slot'] = (F['rec']['cost_apps'] + F['rec']['cost_sessions']) / qa['slots_new']
qa['cost_per_wl_slot'] = F['rec']['cost_waitlist'] / se_tot['waitlist']
qa['cost_per_ec'] = F['rec']['cost_econsult'] / se_tot['econsult']
qa['cost_per_slot_all'] = ev_rec['cost'] / qa['slots_total']
qa['cost_per_moved'] = ev_rec['cost'] / F['rec']['moved']
dp = BYID['C12']
qa['dp_medicaid'] = dp['payer26'].get('Medicaid', 0)
qa['dp_medicaid_share'] = qa['dp_medicaid'] / dp['n26']
qa['dp_rooms'] = dp['rooms']
qa['dp_util'] = dp['util26']
qa['redirect_sessions'] = math.ceil(F['redirect']['referrals'] / P['ses_slots'])
qa['redirect_sessions_cost'] = qa['redirect_sessions'] * P['ses_cost']
qa['redirect_app_cost'] = P['app_cost']
qa['long_lfl'] = N_l - W_l                                  # do nothing, clinics open in FY28
qa['long_plan'] = ev_rec['N'] - ev_rec['W']                 # with the plan
qa['long_saved'] = qa['long_lfl'] - qa['long_plan']
qa['ec_long_diverted'] = sum((r['N'] - r['Np']) - (r['W'] - r['Wp']) for r in ev_rec['rows'])
segs_ = F['segments']
pu_rate = (segs_['Primary care']['2026']['w'] + segs_['Urgent care']['2026']['w']) / \
    (segs_['Primary care']['2026']['n'] + segs_['Urgent care']['2026']['n'])
qa['pu_rate26'] = pu_rate
# points of board measure lost per percentage point of requests moving from primary/urgent care to specialty care
qa['pts_per_mix_point'] = pu_rate - segs_['Specialty & therapy']['2026']['p']
qa['sp_share_shift'] = (segs_['Specialty & therapy']['2026']['share'] - segs_['Specialty & therapy']['2025']['share']) * 100
qa['sp_wait_lfl'] = 1 - F['sp26_lfl']
F['qa'] = qa

json.dump(F, open(f'{ROOT}/work/facts.json', 'w'), indent=1, default=float)

# ---------------- print summary
pp = lambda x: f'{100 * x:.1f}%'
print('budget', F['budget'], 'FY26', pp(F['fy26']['p']), 'like-for-like', pp(p_l), 'closure pts', round(F['closure_pts'], 3))
print('closing', {k: v for k, v in F['closing'].items() if k != 'quarters'})
for s_ in F['scenarios']:
    print(s_['name'], pp(s_['measure']), s_['cost'], round(s_['moved']), round(s_['diverted'], 1), s_['named'])
print('rec by_opt', {k: round(v) for k, v in F['rec']['by_opt'].items()}, 'moved', round(F['rec']['moved']),
      'gain lfl', round(F['rec']['gain_pts_lfl'], 3), 'gain reported', round(F['rec']['gain_pts_reported'], 3), 'unalloc', F['rec']['unallocated'])
print('seg_after', {k: pp(v) for k, v in seg_after.items()}, 'sp26 lfl', pp(F['sp26_lfl']))
print('sens', {k: pp(v) for k, v in grid.items()}, 'redirect', F['redirect'])
for k, v in econ.items():
    print('econ', k, round(v['moved']), round(v['cost_per_moved']), round(v['gain_pts'], 2))
for g in glide:
    print('glide', g['quarter'], pp(g['base_p']), pp(g['proj_p']), g['excl_closed'])
print('fy27 proj', pp(F['fy27_proj']), 'fy28 proj', pp(F['fy28_proj']))
print('spend', [(s_['item'], s_['units'], s_['annual'], round(s_['fy27'])) for s_ in SP], round(F['spend_fy27']), F['spend_annual'])
print('wave1', [NM[k] for k in F['wave1']], 'wave2', [NM[k] for k in F['wave2']])
