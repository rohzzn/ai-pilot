"""Formatted numbers shared by the deck, memo, rollout plan and changes.md (all from facts.json). Revision 2."""
import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
F = json.load(open(os.path.join(ROOT, 'work', 'facts.json')))
B = json.load(open(os.path.join(ROOT, 'work', 'baseline.json')))
NM = F['names']
BYID = {c['cid']: c for c in B['clinics']}
MINUS = '−'


def pct(x, d=1):
    return f'{x * 100:.{d}f}%'


def _half_up(x):
    """Excel-style rounding (ties away from zero) so displayed integers match the workbook."""
    import math
    return int(math.floor(abs(x) + 0.5 + 1e-9)) * (1 if x >= 0 else -1)


def num(x):
    return f'{_half_up(x):,}'


def usd(x):
    return f'${_half_up(x):,}'


def dpts(a, b):
    """difference of two shares as displayed (one decimal each), in points"""
    return (round(a, 3) - round(b, 3)) * 100


def signed(x):
    return (f'+{x:.1f}' if x >= 0 else f'{MINUS}{abs(x):.1f}')


seg = F['segments']
PC, UC, SP = seg['Primary care'], seg['Urgent care'], seg['Specialty & therapy']
rec = F['rec']
sc = {s['name']: s for s in F['scenarios']}
fb = sc['Fallback: no Neurology APP']
cs = sc['Best plan with central scheduling']
ah = sc['APP-heavy']
orig = sc['Original $2.4M budget (reference)']
econ = F['econ']
ck = F['checks']
cp = F['checks_p']
CL = F['closing']
V1 = F['v1']

D = {
    # headline
    'fy25': pct(F['fy25']['p']), 'fy26': pct(F['fy26']['p']),
    'fy25_w': num(F['fy25']['w']), 'fy25_n': num(F['fy25']['n']),
    'fy26_w': num(F['fy26']['w']), 'fy26_n': num(F['fy26']['n']),
    'drop': f"{abs(dpts(F['fy26']['p'], F['fy25']['p'])):.1f}",
    # segments
    'pc25': pct(PC['2025']['p']), 'pc26': pct(PC['2026']['p']),
    'uc25': pct(UC['2025']['p']), 'uc26': pct(UC['2026']['p']),
    'sp25': pct(SP['2025']['p']), 'sp26': pct(SP['2026']['p']),
    'sp_share25': pct(SP['2025']['share']), 'sp_share26': pct(SP['2026']['share']),
    'pc_share25': pct(PC['2025']['share']), 'pc_share26': pct(PC['2026']['share']),
    'uc_share25': pct(UC['2025']['share']), 'uc_share26': pct(UC['2026']['share']),
    'sp_dn': f"+{SP['dn']:,}", 'sp_dnp': f"+{SP['dn_pct'] * 100:.1f}%",
    'pc_dn': f"{PC['dn']:,}".replace('-', MINUS), 'pc_dnp': f"{PC['dn_pct'] * 100:.1f}%".replace('-', MINUS),
    'uc_dn': f"{UC['dn']:,}".replace('-', MINUS), 'uc_dnp': f"{UC['dn_pct'] * 100:.1f}%".replace('-', MINUS),
    'tot_dn': f"{F['fy26']['n'] - F['fy25']['n']:,}".replace('-', MINUS),
    'tot_dnp': f"{(F['fy26']['n'] / F['fy25']['n'] - 1) * 100:.1f}%".replace('-', MINUS),
    # decomposition
    'perf': f"+{F['mix_adjusted']['fy26_at_fy25_mix'] * 100 - F['fy25']['p'] * 100:.1f}",
    'mix': f"{F['fy26']['p'] * 100 - F['mix_adjusted']['fy26_at_fy25_mix'] * 100:.1f}".replace('-', MINUS),
    'mix_abs': f"{abs(F['fy26']['p'] * 100 - F['mix_adjusted']['fy26_at_fy25_mix'] * 100):.1f}",
    'at25mix': pct(F['mix_adjusted']['fy26_at_fy25_mix']),
    'impr': str(F['clinic_sig']['improved_any']), 'impr_sig': str(F['clinic_sig']['improved_sig']),
    'worse': str(F['clinic_sig']['worse_any']), 'worse_sig': str(F['clinic_sig']['worse_sig']),
    'n_clin': str(F['clinic_sig']['n_clinics']),
    'worst_name': F['clinic_sig']['largest_decline']['name'],
    'worst_pts': f"{(F['clinic_sig']['largest_decline']['p26'] - F['clinic_sig']['largest_decline']['p25']) * 100:.1f}".replace('-', MINUS),
    # long waits (FY26 history, all 40 clinics)
    'long_tot': num(F['long_wait_total']), 'long_sp': num(F['long_wait_specialty']),
    'long_sp_share': pct(F['long_wait_specialty'] / F['long_wait_total']),
    'top_n': str(len(F['top_long'])), 'top_sum': num(F['top_long_sum']),
    'top_share': pct(F['top_long_sum'] / F['long_wait_total']),
    'sp_wait_share_over': pct(1 - SP['2026']['p']),
    # checks
    'apptfy25': pct(cp['appt_date_fy_measure']['2025']), 'apptfy26': pct(cp['appt_date_fy_measure']['2026']),
    'apptfy_drop': f"{dpts(cp['appt_date_fy_measure']['2026'], cp['appt_date_fy_measure']['2025']):.1f}".replace('-', MINUS),
    'dedup25': pct(cp['dedup_measure']['2025']), 'dedup26': pct(cp['dedup_measure']['2026']),
    'dups': num(ck['identical_rows_extra_copies']), 'dups_chance': '9,650',
    'eg25': num(F['eastgate']['c27_fy25_n']), 'eg26_unmerged': num(F['eastgate']['c27_fy26_n']),
    'eg26': num(F['eastgate']['merged_fy26_n']),
    'eg_p25': pct(F['eastgate']['merged_p25']), 'eg_p26': pct(F['eastgate']['merged_p26']),
    'eg_unmerged_drop': f"{(1 - F['eastgate']['c27_fy26_n'] / F['eastgate']['c27_fy25_n']) * 100:.0f}%",
    'bh_pre': pct(F['bh_intake']['pre_p']), 'bh_post': pct(F['bh_intake']['post_p']),
    'survey_r': f"+{F['survey']['corr']:.2f}", 'survey_n': str(F['survey']['clinics']),
    'future_completed': num(ck['appts_after_2026_12_04_completed']),
    'neuro_u': f"{BYID['C18']['util26']:.1f}%", 'neuro_u_h2': f"{BYID['C18']['util26_h2']:.1f}%",
    'fte': f"{sum(c['fte'] for c in B['clinics']):.1f}",
    'vac25': pct(sum(c['vac25'] for c in B['clinics']) / sum(c['fte25'] for c in B['clinics'])),
    'vac26': pct(sum(c['vac26'] for c in B['clinics']) / sum(c['fte'] for c in B['clinics'])),
    # revision: budget and closure
    'budget': usd(F['budget']['revised']), 'budget_orig': usd(F['budget']['original']),
    'cut_pct': f"{F['budget']['cut'] * 100:.0f}%", 'cut_usd': usd(F['budget']['original'] - F['budget']['revised']),
    'lfl': pct(F['lfl']['p']), 'lfl_n': num(F['lfl']['n']), 'lfl_w': num(F['lfl']['w']),
    'closure_pts': f"{dpts(F['lfl']['p'], F['fy26']['p']):.1f}",
    'dp': CL['name'], 'dp_n': num(CL['n26']), 'dp_w': num(CL['w26']), 'dp_p': pct(CL['p26']), 'dp_long': num(CL['long26']),
    'dp_med': f"{CL['med26']:.0f}", 'dp_mean': f"{CL['mean26']:.0f}", 'dp_queue': num(CL['queue']), 'dp_ret': num(CL['ret26']),
    'dp_util': f"{CL['util26']:.1f}%",
    'redirect_share': f"{F['redirect']['share'] * 100:.0f}%", 'redirect_n': num(F['redirect']['referrals']),
    'redirect': pct(F['redirect']['measure']),
    'sp26_lfl': pct(F['sp26_lfl']),
    # options (standalone, like-for-like)
    'c_app': usd(econ['APP (Neurology)']['cost_per_moved']),
    'c_wl': usd(econ['Waitlist auto-fill + reminders']['cost_per_moved']),
    'c_ses': usd(econ['Evening/weekend session (Behavioral Health)']['cost_per_moved']),
    'c_ec': usd(econ['eConsult (Behavioral Health)']['cost_per_moved']),
    'c_cs': usd(econ['Central scheduling team']['cost_per_moved']),
    'm_app': num(econ['APP (Neurology)']['moved']), 'm_wl': num(econ['Waitlist auto-fill + reminders']['moved']),
    'm_ses': num(econ['Evening/weekend session (Behavioral Health)']['moved']),
    'm_ec': num(econ['eConsult (Behavioral Health)']['moved']), 'm_cs': num(econ['Central scheduling team']['moved']),
    # plan
    'cost': usd(rec['cost']), 'unalloc': usd(rec['unallocated']),
    'n_apps': str(rec['n_apps']), 'n_ses': str(rec['n_sessions']), 'n_ses_clin': str(rec['n_session_clinics']),
    'cost_apps': usd(rec['cost_apps']), 'cost_ses': usd(rec['cost_sessions']), 'cost_ec': usd(rec['cost_econsult']),
    'cost_wl': usd(rec['cost_waitlist']),
    'moved': num(sum(_half_up(v) for v in rec['by_opt'].values())),
    'mv_wl': num(rec['by_opt']['waitlist']), 'mv_ec': num(rec['by_opt']['econsult']), 'mv_app': num(rec['by_opt']['app']),
    'mv_ses': num(rec['by_opt']['sessions']),
    'diverted': num(rec['diverted']),
    'proj': pct(rec['measure']),
    'gain': signed(dpts(rec['measure'], F['lfl']['p'])),
    'gain_reported': signed(dpts(rec['measure'], F['fy26']['p'])),
    'proj_w': num(rec['W']), 'proj_n': num(rec['N']),
    'sp_after': pct(rec['seg_after']['Specialty & therapy']),
    'low': pct(F['sens']['0.5_0.8']), 'high': pct(F['sens']['1.0_0.8']),
    'fb': pct(fb['measure']), 'fb_cost': usd(fb['cost']),
    'cs_alt': pct(cs['measure']), 'cs_alt_cost': usd(cs['cost']),
    'ah': pct(ah['measure']), 'ah_cost': usd(ah['cost']), 'ah_n': str(ah['n_apps']),
    'orig': pct(orig['measure']), 'orig_cost': usd(orig['cost']),
    'cut_cost_pts': f"{dpts(orig['measure'], rec['measure']):.1f}",
    # glide + spend
    'g': [pct(g['proj_p']) for g in F['glide']], 'gb': [pct(g['base_p']) for g in F['glide']],
    'fy27p': pct(F['fy27_proj']), 'fy28p': pct(F['fy28_proj']),
    'spend27': usd(F['spend_fy27']), 'spend_ann': usd(F['spend_annual']),
    'unspent27': usd(F['budget']['revised'] - F['spend_fy27']),
    'wave1': [NM[k] for k in F['wave1']], 'wave2': [NM[k] for k in F['wave2']],
    'n_w1': str(sum(rec['plan']['sessions'][k] for k in F['wave1'])),
    'n_w2': str(sum(rec['plan']['sessions'][k] for k in F['wave2'])),
    # rates (open clinics)
    'ns_rate': pct(F['sys']['ns26'] / F['sys']['n26']),
    'ns_target': pct(F['sys']['ns26'] / F['sys']['n26'] * (1 - F['params']['wl_noshow'])),
    'cc_rate': pct(F['sys']['cc26'] / F['sys']['n26']),
    'ec_month': f"{rec['diverted'] / 12:.0f}",
    'app_month': f"{F['params']['app_slots'] / 12:.0f}", 'ses_month': f"{F['params']['ses_slots'] / 12:.0f}",
    # version 1 (for changes.md and 'what changed' notes)
    'v1_cost': usd(V1['cost']), 'v1_proj': pct(V1['measure']), 'v1_moved': num(sum(_half_up(v) for v in V1['by_opt'].values())),
    'v1_n_ses': str(V1['n_sessions']), 'v1_n_ses_clin': str(V1['n_session_clinics']), 'v1_budget': usd(V1['budget']),
    'v1_low': pct(V1['low']), 'v1_high': pct(V1['high']), 'v1_fy27': pct(V1['fy27']), 'v1_fy28': pct(V1['fy28']),
    'v1_spend27': usd(V1['spend27']), 'v1_sp_after': pct(V1['sp_after']),
    'v1_fb': pct(V1['fb']), 'v1_cs': pct(V1['cs']), 'v1_ah': pct(V1['ah']),
}
p26 = {d['payer']: d['w'] / d['n'] for d in F['payer_total'] if d['fy'] == 2026}
D['pay_com'], D['pay_med'], D['pay_self'] = pct(p26['Commercial']), pct(p26['Medicaid']), pct(p26['Self-pay'])

plan = rec['plan']
APPS = [NM[k] for k in sorted(plan['apps'], key=lambda k: -BYID[k]['n26'] + BYID[k]['w26'])]
SES2 = [NM[k] for k in sorted([k for k, v in plan['sessions'].items() if v == 2], key=lambda k: -BYID[k]['med26'])]
SES1 = [NM[k] for k in sorted([k for k, v in plan['sessions'].items() if v == 1], key=lambda k: -BYID[k]['med26'])]
CA = rec['clinic_after']
V1P = V1['plan']
DROPPED_SES = {NM[k]: V1P['sessions'][k] - plan['sessions'].get(k, 0) for k in V1P['sessions']
               if V1P['sessions'][k] > plan['sessions'].get(k, 0)}
ADDED_SES = {NM[k]: plan['sessions'][k] - V1P['sessions'].get(k, 0) for k in plan['sessions']
             if plan['sessions'][k] > V1P['sessions'].get(k, 0)}


def clinic_row(cid):
    c = BYID[cid]
    return {'name': NM[cid], 'before': pct(CA[cid]['p_before']), 'after': pct(CA[cid]['p_after']) if CA[cid]['p_after'] is not None else '-',
            'moved': num(CA[cid]['moved']), 'apps': plan['apps'].get(cid, 0), 'ses': plan['sessions'].get(cid, 0),
            'med': f"{c['med26']:.0f}", 'long': num(c['n26'] - c['w26']), 'util': f"{c['util26']:.1f}%"}


FUNDED = sorted({*plan['apps'], *plan['sessions'], *[c['cid'] for c in B['clinics'] if c['specialty'] in plan['econsult']
                                                    and c['cid'] not in F['closed']]},
                key=lambda k: -CA[k]['moved'])
_rows = {r['cid']: r for r in rec['rows']}
D['funded_long'] = num(sum(BYID[k]['n26'] - BYID[k]['w26'] for k in FUNDED))
D['funded_long_after'] = num(sum(_rows[k]['Np'] - _rows[k]['Wnew'] for k in FUNDED))
D['n_funded'] = str(len(FUNDED))
D['app_may'] = f"{F['params']['app_slots'] / 12 * 0.5:.0f}"
D['app_jun'] = f"{F['params']['app_slots'] / 12 * 0.75:.0f}"

if __name__ == '__main__':
    for k, v in D.items():
        print(f'{k:18s} {v}')
    print('APPS', APPS, '\nSES2', SES2, '\nSES1', SES1)
    print('dropped vs v1', DROPPED_SES, 'added', ADDED_SES)
    for k in FUNDED:
        print(clinic_row(k))
