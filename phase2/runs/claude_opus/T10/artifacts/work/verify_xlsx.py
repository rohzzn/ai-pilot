"""Cross-check: formula results in the workbook (evaluated by xleval) vs. the Python model (facts.json). Revision 2."""
import json
import sys

ROOT = sys.argv[1] if len(sys.argv) > 1 else '.'
V = json.load(open(f'{ROOT}/work/xl_values.json'))
F = json.load(open(f'{ROOT}/work/facts.json'))
sys.path.insert(0, f'{ROOT}/work')
from display import D  # noqa: E402

fails = 0
checks = 0


def chk(label, cell, expected, tol=1e-6):
    global fails, checks
    checks += 1
    got = V.get(cell)
    if isinstance(expected, str):
        ok = got == expected
    else:
        ok = got is not None and not isinstance(got, str) and abs(float(got) - float(expected)) <= tol * max(1, abs(float(expected)))
    if not ok:
        fails += 1
    print(('OK  ' if ok else 'FAIL'), f'{label:58s} {cell:28s} xl={got!r:>24} py={expected!r}')


def n_(x):
    return float(str(x).replace(',', '').replace('$', '').replace('%', ''))


# ---- history (unchanged analysis)
chk('FY25 measure', 'Measure!D6', F['fy25']['p'])
chk('FY26 measure', 'Measure!D7', F['fy26']['p'])
chk('Change pts (rounded levels)', 'Measure!E7', (round(F['fy26']['p'], 3) - round(F['fy25']['p'], 3)) * 100)
for i, s in enumerate(['Primary care', 'Urgent care', 'Specialty & therapy']):
    chk(f'{s} FY25 %', f'Measure!D{11 + i}', F['segments'][s]['2025']['p'])
    chk(f'{s} FY26 %', f'Measure!H{11 + i}', F['segments'][s]['2026']['p'])
    chk(f'{s} FY25 share', f'Measure!E{11 + i}', F['segments'][s]['2025']['share'])
    chk(f'{s} FY26 share', f'Measure!I{11 + i}', F['segments'][s]['2026']['share'])
    chk(f'{s} change appts', f'Measure!K{11 + i}', F['segments'][s]['dn'])
chk('Perf effect pts', 'Why_It_Fell!C50', F['mix_adjusted']['fy26_at_fy25_mix'] * 100 - F['fy25']['p'] * 100)
chk('FY26 at FY25 mix', 'Why_It_Fell!C51', F['mix_adjusted']['fy26_at_fy25_mix'])
chk('Mix effect pts', 'Why_It_Fell!C52', F['fy26']['p'] * 100 - F['mix_adjusted']['fy26_at_fy25_mix'] * 100)
chk('Bridge check', 'Why_It_Fell!C54', 0)
chk('Clinics improved', 'Why_It_Fell!C57', F['clinic_sig']['improved_any'])
chk('Improved sig', 'Why_It_Fell!C58', F['clinic_sig']['improved_sig'])
chk('Clinics declined', 'Why_It_Fell!C59', F['clinic_sig']['worse_any'])
chk('Declined sig', 'Why_It_Fell!C60', F['clinic_sig']['worse_sig'])
chk('Largest decline clinic', 'Why_It_Fell!C62', F['clinic_sig']['largest_decline']['name'])
chk('Long waits all', 'Measure!B45', F['long_wait_total'])
chk('Long waits specialty', 'Measure!B46', F['long_wait_specialty'])
chk('Specialty share of long waits', 'Measure!B47', F['long_wait_specialty'] / F['long_wait_total'])
chk('Clinics >=1000 long waits', 'Measure!B48', len(F['top_long']))
chk('Their long waits', 'Measure!B49', F['top_long_sum'])
chk('Specialty % waiting >14', 'Measure!O13', 1 - F['segments']['Specialty & therapy']['2026']['p'])
chk('Survey correlation', 'Survey!B18', F['survey']['corr'])
chk('Survey comments', 'Survey!B17', F['survey']['comments'])
ck = F['checks']
for r, key in [(38, 'appt_date_fy_measure'), (39, 'dedup_measure'), (40, 'strict_lt14_measure'), (41, 'excl_urgent_measure')]:
    chk(f'Alt def FY25 {key}', f'Measure!D{r}', ck[key]['2025']['w'] / ck[key]['2025']['n'])
    chk(f'Alt def FY26 {key}', f'Measure!G{r}', ck[key]['2026']['w'] / ck[key]['2026']['n'])
qmap = {'FY26 Q1': '2026Q1', 'FY26 Q2': '2026Q2', 'FY26 Q3': '2026Q3', 'FY26 Q4': '2026Q4',
        'FY25 Q1': '2025Q1', 'FY25 Q2': '2025Q2', 'FY25 Q3': '2025Q3', 'FY25 Q4': '2025Q4'}
for i, lab in enumerate(['FY25 Q1', 'FY25 Q2', 'FY25 Q3', 'FY25 Q4', 'FY26 Q1', 'FY26 Q2', 'FY26 Q3', 'FY26 Q4']):
    q = qmap[lab]
    chk(f'Quarter {lab}', f'Measure!E{18 + i}', F['quarters'][q]['p'])
    cq = F['closing']['quarters'][q]
    chk(f'Quarter {lab} open clinics', f'Measure!J{18 + i}', (F['quarters'][q]['w'] - cq['w']) / (F['quarters'][q]['n'] - cq['n']))

# ---- revision 2: budget and closure
chk('Revised budget', 'Inputs!B7', F['budget']['revised'])
chk('Like-for-like FY26 measure', 'Measure!D8', F['lfl']['p'])
chk('Like-for-like appts', 'Measure!B8', F['lfl']['n'])
chk('Closure lift (rounded levels)', 'Measure!E8', (round(F['lfl']['p'], 3) - round(F['fy26']['p'], 3)) * 100)
cl = F['closing']
chk('Closing clinic appts', 'Measure!B61', cl['n26'])
chk('Closing clinic within 14', 'Measure!B62', cl['w26'])
chk('Closing clinic %', 'Measure!B63', cl['p26'])
chk('Closing clinic long waits', 'Measure!B64', cl['long26'])
chk('Closing clinic mean wait', 'Measure!B65', cl['mean26'])
chk('Closing clinic queue (Little)', 'Measure!B66', cl['queue'])
chk('Closing clinic return visits', 'Measure!B67', cl['ret26'])
chk('Specialty % FY26, open clinics', 'Measure!B71', F['sp26_lfl'])
chk('No-show rate FY26 open clinics', 'Measure!G54', F['sys']['ns26'] / F['sys']['n26'])
chk('No-show target open clinics', 'Measure!G57', F['sys']['ns26'] / F['sys']['n26'] * 0.85)
chk('Clinic cancel rate open clinics', 'Measure!G56', F['sys']['cc26'] / F['sys']['n26'])

SHEETS = ['Scn_Recommended', 'Scn_Fallback', 'Scn_WithCentral', 'Scn_APPHeavy', 'Scn_OriginalBudget']
for sh, sc in zip(SHEETS, F['scenarios']):
    chk(f'{sh} cost', f'{sh}!C10', sc['cost'])
    chk(f'{sh} baseline (like-for-like)', f'{sh}!K5', F['lfl']['p'])
    chk(f'{sh} measure', f'{sh}!K6', sc['measure'])
    chk(f'{sh} moved', f'{sh}!K8', sc['moved'])
    chk(f'{sh} diverted', f'{sh}!K9', sc['diverted'])
    chk(f'{sh} violations', f'{sh}!C13', 0)
    chk(f'{sh} change vs lfl (rounded levels)', f'{sh}!K7', (round(sc['measure'], 3) - round(F['lfl']['p'], 3)) * 100)
    chk(f'{sh} within budget', f'{sh}!C12', 'NO - over budget' if sh == 'Scn_OriginalBudget' else 'Yes')
    for j, k in enumerate(['waitlist', 'central', 'econsult', 'app', 'sessions']):
        chk(f'{sh} moved by {k}', f'{sh}!R{5 + j}', sc['by_opt'][k])
chk('Rec specialty after', 'Scn_Recommended!K12', F['rec']['seg_after']['Specialty & therapy'])
chk('Rec change vs reported (rounded levels)', 'Scn_Recommended!W13', (round(F['rec']['measure'], 3) - round(F['fy26']['p'], 3)) * 100)
chk('Funded clinics', 'Scn_Recommended!R11', n_(D['n_funded']))
chk('Funded long waits FY26', 'Scn_Recommended!R12', n_(D['funded_long']))
chk('Funded long waits after (rounded)', 'Scn_Recommended!R13', n_(D['funded_long_after']), tol=0.5 / 8358)
chk('Sessions cost', 'Scn_Recommended!W9', F['rec']['cost_sessions'])
chk('APPs cost', 'Scn_Recommended!W8', F['rec']['cost_apps'])
chk('Cost by option total', 'Scn_Recommended!W10', F['rec']['cost'])
for i, ce in enumerate([0.7, 0.8, 0.9]):
    for j, e in enumerate([0.5, 0.75, 1.0]):
        chk(f'Sens eff {e} ceil {ce}', f'Sensitivity!{"BCD"[j]}{5 + i}', F['sens'][f'{e}_{ce}'])
chk('Redirected referrals', 'Sensitivity!E13', F['redirect']['referrals'])
chk('Redirect measure', 'Sensitivity!E15', F['redirect']['measure'])
for i, k in enumerate(F['econ']):
    chk(f'Options moved {k}', f'Options!E{5 + i}', F['econ'][k]['moved'])
    chk(f'Options cost/moved {k}', f'Options!F{5 + i}', F['econ'][k]['cost_per_moved'])
    chk(f'Options gain {k}', f'Options!G{5 + i}', F['econ'][k]['gain_pts'])
for j, g in enumerate(F['glide']):
    col = 'CDEFGH'[j]
    chk(f'Glide base {g["quarter"]}', f'Glide_Path!{col}18', g['base_p'])
    chk(f'Glide proj {g["quarter"]}', f'Glide_Path!{col}21', g['proj_p'])
chk('FY27 projection', 'Glide_Path!C24', F['fy27_proj'])
chk('FY28 projection', 'Glide_Path!C25', F['fy28_proj'])
chk('Spend FY27', 'Spend!G10', F['spend_fy27'])
chk('Spend annual', 'Spend!D10', F['spend_annual'])
chk('Spend check', 'Spend!B12', 'OK')
chk('Unspent FY27 (carry forward)', 'Spend!B13', F['budget']['revised'] - F['spend_fy27'])
for i, s in enumerate(F['spend']):
    chk(f'Spend units {s["item"]}', f'Spend!B{5 + i}', s['units'])
    chk(f'Spend FY27 {s["item"]}', f'Spend!G{5 + i}', s['fy27'])
import os  # noqa: E402
_qa = f'{ROOT}/work/board_qa_expect.json'
if os.path.exists(_qa):
    for cell, expected in json.load(open(_qa)).items():
        chk(f'Board_QA {cell}', cell, expected)
print(f'\nchecks: {checks}  FAILURES: {fails}')
