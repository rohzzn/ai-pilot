"""Build access_model.xlsx with live formulas. All inputs come from work/facts.json + baseline.json."""
import json
import os
import sys
from datetime import date

from openpyxl import Workbook
from openpyxl.chart import LineChart, Reference, BarChart
from openpyxl.formatting.rule import CellIsRule
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter
from openpyxl.workbook.defined_name import DefinedName
from openpyxl.worksheet.datavalidation import DataValidation

ROOT = sys.argv[1] if len(sys.argv) > 1 else '.'
OUT = sys.argv[2] if len(sys.argv) > 2 else f'{ROOT}/work/access_model_raw.xlsx'
F = json.load(open(f'{ROOT}/work/facts.json'))
B = json.load(open(f'{ROOT}/work/baseline.json'))
CL = B['clinics']
P = F['params']
NCL = len(CL)

NAVY = '1F3A5F'
TEAL = '2A7F8E'
GREY = 'F2F2F2'
LIGHT = 'E8F1F5'
INPUT_FILL = PatternFill('solid', fgColor='FFF7D6')
HDR_FILL = PatternFill('solid', fgColor=NAVY)
SUB_FILL = PatternFill('solid', fgColor=LIGHT)
TOT_FILL = PatternFill('solid', fgColor=GREY)
WHITE_B = Font(name='Calibri', bold=True, color='FFFFFF', size=10)
BOLD = Font(name='Calibri', bold=True, size=10)
NORM = Font(name='Calibri', size=10)
BLUE = Font(name='Calibri', size=10, color='0000CC')
BLUE_B = Font(name='Calibri', size=10, color='0000CC', bold=True)
TITLE = Font(name='Calibri', bold=True, size=14, color=NAVY)
SUBT = Font(name='Calibri', italic=True, size=10, color='555555')
thin = Side(style='thin', color='BFBFBF')
BOX = Border(left=thin, right=thin, top=thin, bottom=thin)
WRAP = Alignment(wrap_text=True, vertical='top')
CENTER = Alignment(horizontal='center', vertical='center', wrap_text=True)

PCT = '0.0%'
PCT0 = '0%'
INT = '#,##0'
USD = '$#,##0'
DEC1 = '0.0'

wb = Workbook()
wb.remove(wb.active)


def title(ws, text, sub=None):
    ws['A1'] = text
    ws['A1'].font = TITLE
    if sub:
        ws['A2'] = sub
        ws['A2'].font = SUBT
    ws.sheet_view.showGridLines = False


def header(ws, row, labels, col=1, height=30):
    for i, lab in enumerate(labels):
        c = ws.cell(row=row, column=col + i, value=lab)
        c.font = WHITE_B
        c.fill = HDR_FILL
        c.alignment = CENTER
        c.border = BOX
    ws.row_dimensions[row].height = height


def put(ws, ref, value, fmt=None, font=NORM, fill=None, align=None, border=True):
    c = ws[ref]
    c.value = None if value == '' else value
    c.font = font
    if fmt:
        c.number_format = fmt
    if fill:
        c.fill = fill
    if align:
        c.alignment = align
    if border:
        c.border = BOX
    return c


def widths(ws, ws_widths):
    for k, v in ws_widths.items():
        ws.column_dimensions[k].width = v


def name(nm, ref):
    wb.defined_names[nm] = DefinedName(nm, attr_text=ref)


# =====================================================================================
# README
# =====================================================================================
ws = wb.create_sheet('README')
title(ws, "Riverbend Children's Hospital - New-patient access model (FY25-FY26 analysis, FY27 plan) - Revision 2",
      'MADE-UP DATA FOR A TEST. Prepared by Ambulatory Operations Analytics, December 4, 2026. Revised for the CFO update: '
      'FY27 budget cut 20%; Developmental Pediatrics closes July 1, 2027 (see changes.md).')
rows = [
    ('Purpose', 'Explain why the board access measure fell from FY25 to FY26 and size a plan for the FY27 access budget, now '
                '$1,920,000 after the CFO\'s 20% cut.'),
    ('Revision 2 (CFO update)', 'Budget: $2,400,000 cut 20% to $1,920,000 (Inputs rows 5-7). Developmental Pediatrics (C12) closes July 1, '
                                '2027 (Clinic_Data column AB = "No"): in the run-rate year it has no demand and no options, and the plan is '
                                'judged against the like-for-like FY26 baseline of the clinics that stay open (Measure row 8). Assumption: '
                                'its referrals go to providers outside our system; Sensitivity tests a share coming to our own clinics. '
                                'The FY25-FY26 analysis of why the measure fell is unchanged.'),
    ('Board measure', 'Share of new-patient appointments scheduled within 14 days of the request (appointment date minus request date '
                      '<= 14 days), counting every scheduled new-patient appointment (any status) by the fiscal year of its request date. FY = July-June.'),
    ('Sources', 'appointments.csv (500,000 rows, requests 2024-07-01 to 2026-06-30); staffing_by_month.csv; family_survey_by_clinic.csv; '
                'family_survey_themes.md; clinic_changes.md; budget_and_options.md.'),
    ('Key data rules', '1) Eastgate Pediatrics (C27) and Eastgate Children\'s Health (C41) are one clinic (renamed 2025-11-01) and are merged as C27. '
                       '2) Rows that look identical apart from appointment_id are kept: with no patient ID, chance alone produces about as many (see Data_Checks). '
                       '3) The measure is computed by request-date fiscal year, using <= 14 days.'),
    ('Colour code', 'Blue text on yellow = input you can change. Black = formula. Grey rows = totals. Clinic counts on Clinic_Data, Monthly and '
                    'Data_Checks are values aggregated from appointments.csv by work/analysis.py.'),
    ('How to use', 'Change option quantities in the yellow cells of any Scn_ sheet (APPs, sessions, waitlist, central scheduling, eConsult specialties) '
                   'or the assumptions on Inputs. Results, Compare, Sensitivity, Glide_Path and Spend update automatically.'),
    ('Model logic', 'Each option is converted to new-patient "slot-equivalents" in each clinic. A share (Eff, 75%) of slot-equivalents moves a family '
                    'from a >14-day wait to <=14 days, but no clinic is projected above the Ceiling (80%, our best specialty clinic today). '
                    'eConsult referrals answered without a visit leave the denominator and free their slots. Results are 12-month run-rates on FY26 demand.'),
    ('Option rules', 'APPs: FY26 average exam-room use under 90%, at most 2 per clinic, and only where nurse practitioners or physician assistants '
                     'deliver the care (not Audiology, Speech, Physical or Occupational Therapy, Dental; see Clinic_Data columns Z-AA). '
                     'Sessions: at most 2 per clinic (planning assumption). Waitlist refill: patient-initiated cancellations only. '
                     'eConsult: physician specialties only. The recommended mix was chosen by exact optimisation (work/model.py) and tie-broken '
                     'toward clinics with the longest waits.'),
    ('Verification', 'Every formula was evaluated and cross-checked against an independent Python implementation of the same model '
                     '(work/verify_xlsx.py, 0 differences), and every number quoted in the deck, memo and rollout plan was traced to this '
                     'workbook (work/verify_consistency.py). Excel recalculates all formulas on open.'),
]
r = 4
for k, v in rows:
    put(ws, f'A{r}', k, font=BOLD, align=WRAP)
    put(ws, f'B{r}', v, align=WRAP)
    ws.row_dimensions[r].height = 15 * max(1, len(v) // 95 + 1)
    r += 1
r += 1
put(ws, f'A{r}', 'Key results (live links)', font=BOLD, fill=SUB_FILL)
put(ws, f'B{r}', '', fill=SUB_FILL)
r += 1
KEYRES_ROW = r
key = [
    ('FY25 board measure', "=Measure!D6", PCT),
    ('FY26 board measure', "=Measure!D7", PCT),
    ('Change FY25 to FY26 (points)', "=Measure!E7", '+0.0;-0.0'),
    ('FY26 measure at FY25 clinic mix', "=Why_It_Fell!C51", PCT),
    ('Effect of clinic performance (points)', "=Why_It_Fell!C50", '+0.0;-0.0'),
    ('Effect of mix shift to specialty care (points)', "=Why_It_Fell!C52", '+0.0;-0.0'),
    ('Revised FY27 access budget (after the 20% cut)', "=Budget", USD),
    ('FY26 measure, clinics open in FY28 (like-for-like baseline)', "=Measure!D8", PCT),
    ('Lift from closing Developmental Pediatrics alone (points; not an access gain)', "=Measure!E8", '+0.0;-0.0'),
    ('Recommended plan cost (12-month run-rate)', "=Scn_Recommended!C10", USD),
    ('Projected measure, recommended plan (full run-rate)', "=Scn_Recommended!K6", PCT),
    ('Change vs. like-for-like baseline (points)', "=Scn_Recommended!K7", '+0.0;-0.0'),
    ('Families moved inside 14 days per year', "=Scn_Recommended!K8", INT),
    ('Low case (Eff 50%) / high case (Eff 100%)', '=TEXT(Sensitivity!B7,"0.0%")&" / "&TEXT(Sensitivity!D7,"0.0%")', None),
    ('What the original $2,400,000 would have reached', "=Scn_OriginalBudget!K6", PCT),
    ('If half of Developmental Pediatrics referrals come to our clinics instead', "=Sensitivity!E15", PCT),
    ('FY27 projected (partial year)', "=Glide_Path!C24", PCT),
    ('FY28 projected (first full year)', "=Glide_Path!C25", PCT),
    ('Specialty & therapy % within 14 days: FY26 like-for-like -> plan', '=TEXT(Measure!B71,"0.0%")&" -> "&TEXT(Scn_Recommended!K12,"0.0%")', None),
    ('FY27 in-year spend / unspent FY27 balance to carry forward', '=TEXT(Spend!G10,"$#,##0")&" / "&TEXT(Spend!B13,"$#,##0")', None),
]
for k, f, fmt in key:
    put(ws, f'A{r}', k, align=WRAP)
    put(ws, f'B{r}', f, fmt=fmt, font=BOLD, align=Alignment(horizontal='left'))
    r += 1
r += 1
put(ws, f'A{r}', 'Sheet guide', font=BOLD, fill=SUB_FILL)
put(ws, f'B{r}', '', fill=SUB_FILL)
r += 1
guide = [
    ('Board_QA', "Every figure quoted in board_qa.md (the board chair's six questions), by formula."),
    ('Inputs', 'Option costs/effects from budget_and_options.md and the planning assumptions.'),
    ('Clinic_Data', 'FY25/FY26 new-patient counts, cancellations, no-shows, rooms, utilization, FTE for the 40 clinics.'),
    ('Measure', 'Board measure by fiscal year, segment, quarter and payer.'),
    ('Why_It_Fell', 'Clinic-level decomposition of the change into clinic performance vs. mix shift, with significance tests.'),
    ('Monthly', 'Monthly new-patient requests and within-14-day share by segment (the July 2025 step change).'),
    ('Data_Checks', 'Ways the data could mislead and how each was handled, with the numbers.'),
    ('Survey', 'Family survey negativity vs. appointment access by clinic; theme counts.'),
    ('Options', 'Unit economics of each option on its own: cost per family moved inside 14 days.'),
    ('Scn_Recommended', 'The recommended plan, clinic by clinic (live scenario model).'),
    ('Scn_Fallback', 'Same plan if a Neurology exam room cannot be confirmed for the APP.'),
    ('Scn_WithCentral', 'Best plan that includes the central scheduling team (optimised with it forced in).'),
    ('Scn_APPHeavy', 'Alternative that spends the budget on APPs only (plus the waitlist tool).'),
    ('Scn_OriginalBudget', 'Reference: what the uncut $2,400,000 would buy, with the closure applied (shows the cost of the cut).'),
    ('Compare', 'Side-by-side results of the scenarios.'),
    ('Sensitivity', 'Recommended plan under different Eff and Ceiling assumptions.'),
    ('Glide_Path', 'Quarterly targets from go-live dates and ramp assumptions; FY27 and FY28 projections.'),
    ('Spend', 'FY27 in-year spend given go-live dates vs. the 12-month run-rate.'),
]
for k, v in guide:
    put(ws, f'A{r}', k, font=BOLD)
    put(ws, f'B{r}', v, align=WRAP)
    r += 1
widths(ws, {'A': 46, 'B': 120})

# =====================================================================================
# Inputs
# =====================================================================================
ws = wb.create_sheet('Inputs')
title(ws, 'Inputs and planning assumptions', 'Blue/yellow cells are inputs. Source is budget_and_options.md unless marked "Planning assumption".')
header(ws, 4, ['Parameter', 'Value', 'Unit', 'Source / note'])
INP = [
    ('Budget_Original', 'FY27 access improvement budget as first approved (operating, one year)', P['budget_original'], USD, '$',
     'budget_and_options.md'),
    ('Budget_Cut', 'CFO budget cut (December 2026 update)', P['budget_cut'], PCT0, '%', 'CFO update: FY27 budget cut by 20%'),
    ('Budget', 'FY27 access improvement budget after the cut (ceiling on the plan\'s 12-month run-rate)',
     '=Budget_Original*(1-Budget_Cut)', USD, '$', 'Formula: original budget x (1 - cut)'),
    ('APP_Cost', 'APP (1.0 FTE advanced practice provider): cost per year', P['app_cost'], USD, '$ / year', 'budget_and_options.md'),
    ('APP_Slots', 'APP: new-patient slots added per year', P['app_slots'], INT, 'slots / year', 'budget_and_options.md'),
    ('APP_Max', 'APP: maximum per clinic', P['app_max'], '0', 'FTE', 'budget_and_options.md'),
    ('Util_Limit', 'APP room rule: exam-room utilization must be under', P['util_limit'], DEC1, '%',
     'budget_and_options.md ("needs a free exam room"). Tested on the FY26 12-month average; clinics where Jan-Jun 2026 ran >= 90% are flagged.'),
    ('Ses_Cost', 'Evening/weekend session (one per week): cost per year', P['ses_cost'], USD, '$ / year', 'budget_and_options.md'),
    ('Ses_Slots', 'Evening/weekend session: new-patient slots added per year', P['ses_slots'], INT, 'slots / year', 'budget_and_options.md'),
    ('Ses_Max', 'Evening/weekend sessions: maximum per clinic', P['ses_max'], '0', 'sessions / week',
     'Planning assumption: one weekday evening + one weekend session is the most a clinic team can staff.'),
    ('WL_Cost', 'Waitlist auto-fill + text reminders (all clinics): cost per year', P['wl_cost'], USD, '$ / year', 'budget_and_options.md'),
    ('WL_Refill', 'Waitlist: share of cancelled appointments refilled within 48 hours', P['wl_refill'], PCT0, '%',
     'budget_and_options.md. Applied to patient-initiated cancellations only (a clinic cancellation usually means the session itself is gone).'),
    ('WL_NoShow', 'Waitlist: reduction in no-shows', P['wl_noshow'], PCT0, '%', 'budget_and_options.md. Each avoided no-show frees one rebooking slot.'),
    ('CS_Cost', 'Central scheduling team (all clinics): cost per year', P['cs_cost'], USD, '$ / year', 'budget_and_options.md'),
    ('CS_Cut', 'Central scheduling: reduction in clinic-initiated cancellations', P['cs_cut'], PCT0, '%',
     'budget_and_options.md. Each avoided clinic cancellation frees one rebooking slot.'),
    ('EC_Cost', 'eConsult for one specialty: cost per year', P['ec_cost'], USD, '$ / year', 'budget_and_options.md'),
    ('EC_Share', 'eConsult: share of new referrals answered without a visit', P['ec_share'], PCT0, '%',
     'budget_and_options.md. Answered referrals leave the denominator (assumed to mirror the clinic wait mix) and free their slots.'),
    ('Eff', 'Share of added slot-equivalents that reach a family who would otherwise wait > 14 days', P['eff'], PCT0, '%',
     'Planning assumption. The rest go unfilled, are declined, or go to families who would have been seen within 14 days anyway. See Sensitivity (50%-100%).'),
    ('Ceiling', 'Highest within-14-day share projected for any clinic', P['ceiling'], PCT0, '%',
     'Planning assumption = our best specialty clinic in FY26 (Sports Medicine 80.7%). Some families choose later dates.'),
    ('Threshold_Days', 'Access threshold (days from request to appointment)', 14, '0', 'days', 'Board definition: within 14 days, i.e. <= 14.'),
]
INPUT_ROW = {}
for i, (nm, lab, val, fmt, unit, src) in enumerate(INP):
    r = 5 + i
    put(ws, f'A{r}', lab, align=WRAP)
    if isinstance(val, str) and val.startswith('='):
        put(ws, f'B{r}', val, fmt=fmt, font=BOLD)
    else:
        put(ws, f'B{r}', val, fmt=fmt, font=BLUE_B, fill=INPUT_FILL)
    put(ws, f'C{r}', unit)
    put(ws, f'D{r}', src, align=WRAP)
    ws.row_dimensions[r].height = 28 if len(src) > 90 else 16
    name(nm, f"Inputs!$B${r}")
    INPUT_ROW[nm] = r
widths(ws, {'A': 62, 'B': 14, 'C': 15, 'D': 110})
ws.freeze_panes = 'A5'

# =====================================================================================
# Clinic_Data   header row 5, data rows 6..45, total row 46
# =====================================================================================
ws = wb.create_sheet('Clinic_Data')
title(ws, 'Clinic data: new-patient appointments by request-date fiscal year (FY25 = Jul 2024-Jun 2025, FY26 = Jul 2025-Jun 2026)',
      'Counts aggregated from appointments.csv (all statuses). Staffing from staffing_by_month.csv (FY26 = 12-month average). '
      'C27 combines Eastgate Pediatrics (C27) and Eastgate Children\'s Health (C41).')
cols = ['Clinic ID', 'Clinic', 'Specialty', 'Segment', 'FY25 new appts', 'FY25 within 14 d', 'FY25 % within 14 d',
        'FY26 new appts', 'FY26 within 14 d', 'FY26 % within 14 d', 'Change (pts)', 'FY26 waiting > 14 d',
        'FY26 median wait (days)', 'FY26 patient cancels', 'FY26 clinic cancels', 'FY26 no-shows', 'Exam rooms',
        'FY26 avg room util %', 'Jan-Jun 2026 room util %', 'APP allowed? (room < limit and NP/PA role)', 'Room flag', 'Budgeted provider FTE',
        'FY26 avg vacant FTE', 'FY25 avg room util %', 'FY25 avg vacant FTE', 'NP/PA role in this clinic? (input)',
        'Physician eConsult applicable? (input)', 'Open in FY28? (input; closures)', 'FY26 mean wait (days)', 'FY26 return visits',
        'FY26 new patients on Medicaid']
header(ws, 5, cols, height=45)
CD0, CD1 = 6, 5 + NCL
for i, c in enumerate(CL):
    r = 6 + i
    vals = [c['cid'], c['name'], c['specialty'], c['segment'], c['n25'], c['w25'], f'=F{r}/E{r}', c['n26'], c['w26'], f'=I{r}/H{r}',
            f'=(J{r}-G{r})*100', f'=H{r}-I{r}', c['med26'], c['pc26'], c['cc26'], c['ns26'], c['rooms'], c['util26'], c['util26_h2'],
            f'=IF(AND(R{r}<Util_Limit,Z{r}="Yes"),"Yes","No")',
            f'=IF(R{r}>=Util_Limit,"Rooms full",IF(S{r}>=Util_Limit,"Borderline: Jan-Jun 2026 >= limit",""))',
            c['fte'], c['vac26'], c['util25'], c['vac25']]
    fmts = [None, None, None, None, INT, INT, PCT, INT, INT, PCT, DEC1, INT, '0', INT, INT, INT, '0', DEC1, DEC1, None, None, '0.0', '0.00', DEC1, '0.00']
    for j, (v, f) in enumerate(zip(vals, fmts)):
        put(ws, f'{get_column_letter(j + 1)}{r}', v, fmt=f)
    put(ws, f'Z{r}', 'No' if c['cid'] in F['no_app'] else 'Yes', font=BLUE_B, fill=INPUT_FILL, align=CENTER)
    put(ws, f'AA{r}', 'No' if (c['specialty'] in F['no_ec_specs'] or c['segment'] != 'Specialty & therapy') else 'Yes',
        font=BLUE_B, fill=INPUT_FILL, align=CENTER)
    put(ws, f'AB{r}', 'No' if c['cid'] in F['closed'] else 'Yes', font=BLUE_B, fill=INPUT_FILL, align=CENTER)
    put(ws, f'AC{r}', c['mean26'], '0.0')
    put(ws, f'AD{r}', c['ret26'], INT)
    put(ws, f'AE{r}', c['payer26'].get('Medicaid', 0), INT)
T = CD1 + 1
put(ws, f'A{T}', 'Total', font=BOLD, fill=TOT_FILL)
for col in 'BCD':
    put(ws, f'{col}{T}', '', fill=TOT_FILL)
for col, f in [('E', INT), ('F', INT), ('H', INT), ('I', INT), ('L', INT), ('N', INT), ('O', INT), ('P', INT), ('Q', '0'), ('V', '0.0')]:
    put(ws, f'{col}{T}', f'=SUM({col}{CD0}:{col}{CD1})', fmt=f, font=BOLD, fill=TOT_FILL)
put(ws, f'G{T}', f'=F{T}/E{T}', fmt=PCT, font=BOLD, fill=TOT_FILL)
put(ws, f'J{T}', f'=I{T}/H{T}', fmt=PCT, font=BOLD, fill=TOT_FILL)
put(ws, f'K{T}', f'=(J{T}-G{T})*100', fmt=DEC1, font=BOLD, fill=TOT_FILL)
widths(ws, {'A': 8, 'B': 42, 'C': 17, 'D': 18, **{get_column_letter(k): 11 for k in range(5, 31)}, 'T': 14, 'U': 30, 'Z': 14, 'AA': 14,
            'AB': 14})
put(ws, f'A{T + 2}', 'NP/PA role = No for Audiology, Speech, Physical and Occupational Therapy and Dental: nurse practitioners and physician assistants do not deliver '
               'those services, so APPs and physician eConsults are not options there (evening/weekend sessions are).', font=SUBT, border=False)
put(ws, f'A{T + 3}', 'Open in FY28 = No for Developmental Pediatrics (C12), which closes July 1, 2027 (CFO update). The Scn_ sheets give it no '
               'demand and no options in the run-rate year; its FY25-FY26 history stays in all analysis sheets.', font=SUBT, border=False)
put(ws, f'AD{T}', f'=SUM(AD{CD0}:AD{CD1})', INT, font=BOLD, fill=TOT_FILL)
ws.freeze_panes = 'C6'
ws.conditional_formatting.add(f'K{CD0}:K{CD1}', CellIsRule(operator='lessThan', formula=['0'], font=Font(color='C00000')))

# =====================================================================================
# Monthly  header row 5, rows 6..29
# =====================================================================================
ws = wb.create_sheet('Monthly')
title(ws, 'Monthly new-patient requests and share scheduled within 14 days, by request month',
      'Values aggregated from appointments.csv; percentages are formulas. Note the step change in July 2025 and the December dip each year.')
SEGS = ['Primary care', 'Urgent care', 'Specialty & therapy']
header(ws, 5, ['Request month', 'FY quarter', 'All: new appts', 'All: within 14 d', 'All: %',
               'Primary care: appts', 'Primary care: within 14 d', 'Primary care: %',
               'Urgent care: appts', 'Urgent care: within 14 d', 'Urgent care: %',
               'Specialty & therapy: appts', 'Specialty & therapy: within 14 d', 'Specialty & therapy: %'], height=45)


def fyq(month):
    y, m = int(month[:4]), int(month[5:7])
    fy = y + 1 if m >= 7 else y
    q = (m - 7) // 3 + 1 if m >= 7 else (m + 5) // 3 + 1
    return f'FY{fy % 100} Q{q}'


for i, mrow in enumerate(F['monthly']):
    r = 6 + i
    put(ws, f'A{r}', mrow['month'])
    put(ws, f'B{r}', fyq(mrow['month']))
    put(ws, f'C{r}', mrow['n'], INT)
    put(ws, f'D{r}', mrow['w'], INT)
    put(ws, f'E{r}', f'=D{r}/C{r}', PCT)
    for k, s in enumerate(SEGS):
        c0 = 6 + 3 * k
        a, b, cc = get_column_letter(c0), get_column_letter(c0 + 1), get_column_letter(c0 + 2)
        put(ws, f'{a}{r}', mrow['n_' + s], INT)
        put(ws, f'{b}{r}', mrow['w_' + s], INT)
        put(ws, f'{cc}{r}', f'={b}{r}/{a}{r}', PCT)
dpm = {d['month']: d for d in B['monthly_clinic']['C12']}
for lab_, col_ in [('Dev. Pediatrics (closing): appts', 'O'), ('Dev. Pediatrics (closing): within 14 d', 'P')]:
    c_ = ws[f'{col_}5']
    c_.value = lab_
    c_.font = WHITE_B
    c_.fill = HDR_FILL
    c_.alignment = CENTER
    c_.border = BOX
for i, mrow in enumerate(F['monthly']):
    r = 6 + i
    put(ws, f'O{r}', dpm[mrow['month']]['n'], INT)
    put(ws, f'P{r}', dpm[mrow['month']]['w'], INT)
M0, M1 = 6, 5 + len(F['monthly'])
widths(ws, {'A': 12, 'B': 10, **{get_column_letter(k): 12 for k in range(3, 17)}})
ws.freeze_panes = 'B6'
ch = LineChart()
ch.title = 'New-patient requests per month by segment'
ch.y_axis.title = 'Requests'
ch.height, ch.width = 8, 18
for col in ['F', 'I', 'L']:
    ref = Reference(ws, range_string=f'Monthly!{col}5:{col}{M1}')
    ch.add_data(ref, titles_from_data=True)
ch.set_categories(Reference(ws, range_string=f'Monthly!A6:A{M1}'))
ws.add_chart(ch, 'R5')
ch2 = LineChart()
ch2.title = 'Share within 14 days: all vs. segments'
ch2.height, ch2.width = 8, 18
for col in ['E', 'H', 'K', 'N']:
    ch2.add_data(Reference(ws, range_string=f'Monthly!{col}5:{col}{M1}'), titles_from_data=True)
ch2.set_categories(Reference(ws, range_string=f'Monthly!A6:A{M1}'))
ch2.y_axis.number_format = '0%'
ws.add_chart(ch2, 'R23')

# =====================================================================================
# Measure
# =====================================================================================
ws = wb.create_sheet('Measure')
title(ws, 'Board access measure: share of new-patient appointments scheduled within 14 days, by request-date fiscal year',
      'All formulas from Clinic_Data and Monthly.')
header(ws, 5, ['Fiscal year', 'New-patient appts', 'Within 14 days', '% within 14 days', 'Change (pts)'])
put(ws, 'A6', 'FY25 (Jul 2024-Jun 2025)')
put(ws, 'B6', f'=Clinic_Data!E{T}', INT)
put(ws, 'C6', f'=Clinic_Data!F{T}', INT)
put(ws, 'D6', '=C6/B6', PCT, font=BOLD)
put(ws, 'E6', '')
put(ws, 'A7', 'FY26 (Jul 2025-Jun 2026)')
put(ws, 'B7', f'=Clinic_Data!H{T}', INT)
put(ws, 'C7', f'=Clinic_Data!I{T}', INT)
put(ws, 'D7', '=C7/B7', PCT, font=BOLD)
put(ws, 'E7', '=(ROUND(D7,3)-ROUND(D6,3))*100', DEC1, font=BOLD)
OPENCOL = f'Clinic_Data!$AB${CD0}:$AB${CD1}'
put(ws, 'A8', 'FY26, clinics open in FY28 (like-for-like; excludes Developmental Pediatrics)', font=BOLD, fill=SUB_FILL, align=WRAP)
put(ws, 'B8', f'=SUMIFS(Clinic_Data!$H${CD0}:$H${CD1},{OPENCOL},"Yes")', INT, fill=SUB_FILL)
put(ws, 'C8', f'=SUMIFS(Clinic_Data!$I${CD0}:$I${CD1},{OPENCOL},"Yes")', INT, fill=SUB_FILL)
put(ws, 'D8', '=C8/B8', PCT, font=BOLD, fill=SUB_FILL)
put(ws, 'E8', '=(ROUND(D8,3)-ROUND(D7,3))*100', '+0.0;-0.0', font=BOLD, fill=SUB_FILL)
put(ws, 'F8', 'E8 = lift from the closure alone (no family seen sooner)', font=SUBT, border=False)
ws.row_dimensions[8].height = 30

put(ws, 'A9', 'By segment', font=BOLD, border=False)
header(ws, 10, ['Segment', 'FY25 appts', 'FY25 within 14 d', 'FY25 %', 'FY25 share of appts',
                'FY26 appts', 'FY26 within 14 d', 'FY26 %', 'FY26 share of appts', 'Change in % (pts)',
                'Change in appts', 'Change in appts (%)'], height=40)
rng = lambda col: f'Clinic_Data!${col}${CD0}:${col}${CD1}'
for i, s in enumerate(SEGS):
    r = 11 + i
    put(ws, f'A{r}', s)
    put(ws, f'B{r}', f'=SUMIFS({rng("E")},{rng("D")},A{r})', INT)
    put(ws, f'C{r}', f'=SUMIFS({rng("F")},{rng("D")},A{r})', INT)
    put(ws, f'D{r}', f'=C{r}/B{r}', PCT)
    put(ws, f'E{r}', f'=B{r}/$B$6', PCT)
    put(ws, f'F{r}', f'=SUMIFS({rng("H")},{rng("D")},A{r})', INT)
    put(ws, f'G{r}', f'=SUMIFS({rng("I")},{rng("D")},A{r})', INT)
    put(ws, f'H{r}', f'=G{r}/F{r}', PCT)
    put(ws, f'I{r}', f'=F{r}/$B$7', PCT)
    put(ws, f'J{r}', f'=(H{r}-D{r})*100', DEC1)
    put(ws, f'K{r}', f'=F{r}-B{r}', '+#,##0;-#,##0')
    put(ws, f'L{r}', f'=F{r}/B{r}-1', '+0.0%;-0.0%')
    put(ws, f'M{r}', f'=F{r}-G{r}', INT)
    put(ws, f'N{r}', f'=M{r}/$M$14', PCT)
    put(ws, f'O{r}', f'=1-H{r}', PCT)
for col, lab in [('M', 'FY26 waiting > 14 d'), ('N', 'Share of all FY26 long waits'), ('O', 'FY26 % waiting > 14 d')]:
    c = ws[f'{col}10']
    c.value = lab
    c.font = WHITE_B
    c.fill = HDR_FILL
    c.alignment = CENTER
    c.border = BOX
put(ws, 'M14', '=SUM(M11:M13)', INT, font=BOLD, fill=TOT_FILL)
put(ws, 'N14', '=SUM(N11:N13)', PCT, font=BOLD, fill=TOT_FILL)
put(ws, 'O14', '=1-H14', PCT, font=BOLD, fill=TOT_FILL)
r = 14
put(ws, f'A{r}', 'Total', font=BOLD, fill=TOT_FILL)
for col in 'BCFGK':
    put(ws, f'{col}{r}', f'=SUM({col}11:{col}13)', INT if col != 'K' else '+#,##0;-#,##0', font=BOLD, fill=TOT_FILL)
put(ws, f'D{r}', '=C14/B14', PCT, font=BOLD, fill=TOT_FILL)
put(ws, f'H{r}', '=G14/F14', PCT, font=BOLD, fill=TOT_FILL)
put(ws, f'E{r}', '=SUM(E11:E13)', PCT, font=BOLD, fill=TOT_FILL)
put(ws, f'I{r}', '=SUM(I11:I13)', PCT, font=BOLD, fill=TOT_FILL)
put(ws, f'J{r}', '=(H14-D14)*100', DEC1, font=BOLD, fill=TOT_FILL)
put(ws, f'L{r}', '=F14/B14-1', '+0.0%;-0.0%', font=BOLD, fill=TOT_FILL)

put(ws, 'A16', 'By fiscal quarter of request (used for Glide_Path seasonality)', font=BOLD, border=False)
header(ws, 17, ['FY quarter', 'Months', 'New-patient appts', 'Within 14 days', '% within 14 days', 'Dev. Pediatrics appts',
                'Dev. Pediatrics within 14 d', 'Open clinics: appts', 'Open clinics: within 14 d', 'Open clinics: %'], height=40)
QROWS = {}
qlabels = [('FY25 Q1', 'Jul-Sep 2024'), ('FY25 Q2', 'Oct-Dec 2024'), ('FY25 Q3', 'Jan-Mar 2025'), ('FY25 Q4', 'Apr-Jun 2025'),
           ('FY26 Q1', 'Jul-Sep 2025'), ('FY26 Q2', 'Oct-Dec 2025'), ('FY26 Q3', 'Jan-Mar 2026'), ('FY26 Q4', 'Apr-Jun 2026')]
for i, (q, mo) in enumerate(qlabels):
    r = 18 + i
    QROWS[q] = r
    put(ws, f'A{r}', q)
    put(ws, f'B{r}', mo)
    put(ws, f'C{r}', f'=SUMIFS(Monthly!$C${M0}:$C${M1},Monthly!$B${M0}:$B${M1},A{r})', INT)
    put(ws, f'D{r}', f'=SUMIFS(Monthly!$D${M0}:$D${M1},Monthly!$B${M0}:$B${M1},A{r})', INT)
    put(ws, f'E{r}', f'=D{r}/C{r}', PCT)
    put(ws, f'F{r}', f'=SUMIFS(Monthly!$O${M0}:$O${M1},Monthly!$B${M0}:$B${M1},A{r})', INT)
    put(ws, f'G{r}', f'=SUMIFS(Monthly!$P${M0}:$P${M1},Monthly!$B${M0}:$B${M1},A{r})', INT)
    put(ws, f'H{r}', f'=C{r}-F{r}', INT)
    put(ws, f'I{r}', f'=D{r}-G{r}', INT)
    put(ws, f'J{r}', f'=I{r}/H{r}', PCT)

put(ws, 'A27', 'By payer (equity check)', font=BOLD, border=False)
header(ws, 28, ['Payer', 'FY25 appts', 'FY25 within 14 d', 'FY25 %', 'FY26 appts', 'FY26 within 14 d', 'FY26 %'])
pt = {(d['fy'], d['payer']): d for d in F['payer_total']}
ck = F['checks']
for i, pay in enumerate(['Commercial', 'Medicaid', 'Self-pay']):
    r = 29 + i
    put(ws, f'A{r}', pay)
    put(ws, f'B{r}', pt[(2025, pay)]['n'], INT)
    put(ws, f'C{r}', pt[(2025, pay)]['w'], INT)
    put(ws, f'D{r}', f'=C{r}/B{r}', PCT)
    put(ws, f'E{r}', pt[(2026, pay)]['n'], INT)
    put(ws, f'F{r}', pt[(2026, pay)]['w'], INT)
    put(ws, f'G{r}', f'=F{r}/E{r}', PCT)
put(ws, 'A33', 'Within each segment the three payers are within 1.5 points of each other in both years (see work/baseline.json). '
               'Preferred language is not in the extract, so language equity cannot be measured yet.', font=SUBT, border=False)
put(ws, 'A35', 'Alternative definitions of the measure (why we use the board definition exactly)', font=BOLD, border=False)
header(ws, 36, ['Measure definition tested', 'FY25 appts', 'FY25 within 14 d', 'FY25 %', 'FY26 appts', 'FY26 within 14 d', 'FY26 %',
               'Change (pts)', 'Verdict'], height=40)
ck = F['checks']
alt = [
    ('Board definition: request-date FY, <= 14 days, all rows (used throughout)', F['fy25']['n'], F['fy25']['w'], F['fy26']['n'], F['fy26']['w'],
     'Correct'),
    ('By appointment-date FY instead of request-date FY', ck['appt_date_fy_measure']['2025']['n'], ck['appt_date_fy_measure']['2025']['w'],
     ck['appt_date_fy_measure']['2026']['n'], ck['appt_date_fy_measure']['2026']['w'],
     'Wrong: FY25 misses long waits requested before Jul 2024, so the drop looks bigger'),
    ('Dropping rows that look identical apart from appointment_id', ck['dedup_measure']['2025']['n'], ck['dedup_measure']['2025']['w'],
     ck['dedup_measure']['2026']['n'], ck['dedup_measure']['2026']['w'],
     'Wrong: deletes real fast primary-care visits (chance explains the matches)'),
    ('Strictly less than 14 days', ck['strict_lt14_measure']['2025']['n'], ck['strict_lt14_measure']['2025']['w'],
     ck['strict_lt14_measure']['2026']['n'], ck['strict_lt14_measure']['2026']['w'], 'Not the board definition ("within 14 days")'),
    ('Excluding urgent care (walk-in, 95% same week)', ck['excl_urgent_measure']['2025']['n'], ck['excl_urgent_measure']['2025']['w'],
     ck['excl_urgent_measure']['2026']['n'], ck['excl_urgent_measure']['2026']['w'],
     'Companion view only; still falls because primary care also shrank'),
]
for i, (lab, a, b, c, d, v) in enumerate(alt):
    r = 37 + i
    put(ws, f'A{r}', lab, align=WRAP)
    put(ws, f'B{r}', a, INT)
    put(ws, f'C{r}', b, INT)
    put(ws, f'D{r}', f'=C{r}/B{r}', PCT)
    put(ws, f'E{r}', c, INT)
    put(ws, f'F{r}', d, INT)
    put(ws, f'G{r}', f'=F{r}/E{r}', PCT)
    put(ws, f'H{r}', f'=(G{r}-D{r})*100', DEC1)
    put(ws, f'I{r}', v, align=WRAP)
    ws.row_dimensions[r].height = 30
put(ws, 'A44', 'Long waits in FY26 (new patients scheduled more than 14 days after the request)', font=BOLD, border=False)
LDcol = f'Clinic_Data!$L${CD0}:$L${CD1}'
SGcol = f'Clinic_Data!$D${CD0}:$D${CD1}'
lw = [
    (45, 'New patients waiting more than 14 days, all clinics', '=B7-C7', INT),
    (46, '...of which in specialty & therapy clinics', '=M13', INT),
    (47, 'Specialty & therapy share of all long waits', '=B46/B45', PCT),
    (48, 'Specialty & therapy clinics with 1,000 or more families waiting > 14 days',
     f'=COUNTIFS({LDcol},">=1000",{SGcol},"Specialty & therapy")', '0'),
    (49, '...families waiting > 14 days in those clinics', f'=SUMIFS({LDcol},{LDcol},">=1000",{SGcol},"Specialty & therapy")', INT),
    (50, '...their share of all long waits', '=B49/B45', PCT),
]
for r_, lab_, f_, fmt_ in lw:
    put(ws, f'A{r_}', lab_, align=WRAP)
    put(ws, f'B{r_}', f_, fmt_, font=BOLD)
put(ws, 'A52', 'New-patient cancellation and no-show rates', font=BOLD, border=False)
header(ws, 53, ['Rate (share of scheduled new-patient appointments)', 'FY25 count', 'FY25 rate', 'FY26 count', 'FY26 rate', 'Change (pts)',
                'FY26 rate, clinics open in FY28'], height=40)
sys_ = F['sys']
b25 = {k: sum(c[k] for c in CL) for k in ('ns25', 'pc25', 'cc25')}
srows = [('No-show', 'ns25', 'P'), ('Patient-initiated cancellation', 'pc25', 'N'), ('Clinic-initiated cancellation', 'cc25', 'O')]
for i_, (lab_, k25, col26) in enumerate(srows):
    r_ = 54 + i_
    put(ws, f'A{r_}', lab_)
    put(ws, f'B{r_}', b25[k25], INT)
    put(ws, f'C{r_}', f'=B{r_}/$B$6', PCT)
    put(ws, f'D{r_}', f'=Clinic_Data!{col26}{T}', INT)
    put(ws, f'E{r_}', f'=D{r_}/$B$7', PCT)
    put(ws, f'F{r_}', f'=(E{r_}-C{r_})*100', '+0.00;-0.00')
    put(ws, f'G{r_}', f'=SUMIFS(Clinic_Data!${col26}${CD0}:${col26}${CD1},{OPENCOL},"Yes")/$B$8', PCT)
put(ws, 'A57', 'No-show target with waitlist reminders (15% fewer no-shows; clinics open in FY28)')
put(ws, 'G57', '=G54*(1-WL_NoShow)', PCT, font=BOLD)
put(ws, 'A58', 'FY25 counts are values from appointments.csv (FY26 counts link to Clinic_Data). All three rates moved by less than a quarter of a point.',
    font=SUBT, border=False)
# ---- closing clinic block (CFO update)
put(ws, 'A60', 'Developmental Pediatrics closes July 1, 2027 (CFO update): what leaves the measure, and what families need', font=BOLD,
    border=False)
DPN = f'SUMIFS(Clinic_Data!$H${CD0}:$H${CD1},{OPENCOL},"No")'
blk = [
    (61, 'FY26 new-patient appointments in the closing clinic', f'={DPN}', INT),
    (62, '...scheduled within 14 days', f'=SUMIFS(Clinic_Data!$I${CD0}:$I${CD1},{OPENCOL},"No")', INT),
    (63, '...% within 14 days', '=B62/B61', PCT),
    (64, '...waiting more than 14 days', '=B61-B62', INT),
    (65, 'FY26 mean wait for a new-patient appointment (days)', f'=SUMIFS(Clinic_Data!$AC${CD0}:$AC${CD1},{OPENCOL},"No")', '0.0'),
    (66, 'Families waiting for a first visit at any time (appointments per day x mean wait)', '=B61/365*B65', INT),
    (67, 'FY26 return visits (established patients who also need a new home)', f'=SUMIFS(Clinic_Data!$AD${CD0}:$AD${CD1},{OPENCOL},"No")', INT),
    (68, 'FY26 board measure as reported (all 40 clinics)', '=D7', PCT),
    (69, 'FY26 board measure, clinics open in FY28 (like-for-like)', '=D8', PCT),
    (70, 'Lift from the closure alone (pts) - not an access gain', '=E8', '+0.0;-0.0'),
    (71, 'Specialty & therapy % within 14 days, clinics open in FY28 (FY26)',
     f'=SUMIFS(Clinic_Data!$I${CD0}:$I${CD1},Clinic_Data!$D${CD0}:$D${CD1},"Specialty & therapy",{OPENCOL},"Yes")'
     f'/SUMIFS(Clinic_Data!$H${CD0}:$H${CD1},Clinic_Data!$D${CD0}:$D${CD1},"Specialty & therapy",{OPENCOL},"Yes")', PCT),
]
for r_, lab_, f_, fmt_ in blk:
    put(ws, f'A{r_}', lab_, align=WRAP)
    put(ws, f'B{r_}', f_, fmt_, font=BOLD)
put(ws, 'A72', 'Base assumption: the closing clinic\'s referrals go to providers outside our system. If they come to our own clinics instead, '
               'see Sensitivity rows 12-15.', font=SUBT, border=False)
widths(ws, {'A': 44, 'B': 14, 'C': 14, 'D': 14, 'E': 14, 'F': 14, 'G': 14, 'H': 12, 'I': 56, 'J': 12, 'K': 12, 'L': 12, 'M': 12, 'N': 13,
            'O': 12})

# =====================================================================================
# Why_It_Fell   rows 6..45 clinics, 46 total, summary 49..
# =====================================================================================
ws = wb.create_sheet('Why_It_Fell')
title(ws, 'Why the measure fell: clinic performance vs. mix shift (FY25 -> FY26, 40 clinics)',
      'Performance effect = FY25 share x change in clinic %. Mix effect = change in share x FY26 clinic %. They sum exactly to the change. '
      'z = two-proportion test; |z| > 1.96 is significant at 95%.')
header(ws, 5, ['Clinic ID', 'Clinic', 'Segment', 'FY25 share of new appts', 'FY26 share of new appts', 'FY25 % within 14 d',
               'FY26 % within 14 d', 'Change (pts)', 'FY26 % at FY25 share (contribution)', 'Performance effect (pts)',
               'Mix effect (pts)', 'z-score', 'Significant change?'], height=45)
for i, c in enumerate(CL):
    r = 6 + i
    s = CD0 + i
    put(ws, f'A{r}', f'=Clinic_Data!A{s}')
    put(ws, f'B{r}', f'=Clinic_Data!B{s}')
    put(ws, f'C{r}', f'=Clinic_Data!D{s}')
    put(ws, f'D{r}', f'=Clinic_Data!E{s}/Clinic_Data!E${T}', PCT)
    put(ws, f'E{r}', f'=Clinic_Data!H{s}/Clinic_Data!H${T}', PCT)
    put(ws, f'F{r}', f'=Clinic_Data!G{s}', PCT)
    put(ws, f'G{r}', f'=Clinic_Data!J{s}', PCT)
    put(ws, f'H{r}', f'=(G{r}-F{r})*100', DEC1)
    put(ws, f'I{r}', f'=D{r}*G{r}', '0.000%')
    put(ws, f'J{r}', f'=D{r}*(G{r}-F{r})*100', '0.00')
    put(ws, f'K{r}', f'=(E{r}-D{r})*G{r}*100', '0.00')
    put(ws, f'L{r}', f'=(G{r}-F{r})/SQRT(F{r}*(1-F{r})/Clinic_Data!E{s}+G{r}*(1-G{r})/Clinic_Data!H{s})', '0.00')
    put(ws, f'M{r}', f'=IF(L{r}>1.96,"Better",IF(L{r}<-1.96,"Worse","No sig. change"))')
WT = 6 + NCL
put(ws, f'A{WT}', 'Total', font=BOLD, fill=TOT_FILL)
for col in 'BCFGH':
    put(ws, f'{col}{WT}', '', fill=TOT_FILL)
for col, fmt in [('D', PCT), ('E', PCT), ('I', PCT), ('J', '0.00'), ('K', '0.00')]:
    put(ws, f'{col}{WT}', f'=SUM({col}6:{col}{WT - 1})', fmt, font=BOLD, fill=TOT_FILL)
put(ws, f'L{WT}', '', fill=TOT_FILL)
put(ws, f'M{WT}', '', fill=TOT_FILL)
ws.conditional_formatting.add(f'H6:H{WT - 1}', CellIsRule(operator='lessThan', formula=['0'], font=Font(color='C00000')))
# summary (rows 48..)
put(ws, 'A48', 'Bridge from FY25 to FY26', font=BOLD, border=False)
bridge = [
    (49, 'FY25 board measure', '=Measure!D6', PCT),
    (50, 'Plus: clinic performance, pts (each clinic\'s own change, at FY25 mix)', f'=J{WT}', '+0.0" pts";-0.0" pts"'),
    (51, 'Equals: FY26 measure if the clinic mix had stayed at FY25 levels', f'=I{WT}', PCT),
    (52, 'Plus: mix shift, pts (more new patients in slower specialty clinics)', f'=K{WT}', '+0.0" pts";-0.0" pts"'),
    (53, 'Equals: FY26 board measure', '=Measure!D7', PCT),
    (54, 'Check: bridge sums to FY26 (should be 0)', '=ROUND(C49+C50/100+C52/100-C53,10)', '0.0000'),
]
for r, lab, f, fmt in bridge:
    put(ws, f'A{r}', '')
    ws.merge_cells(f'A{r}:B{r}')
    ws[f'A{r}'] = lab
    ws[f'A{r}'].font = BOLD if r in (49, 51, 53) else NORM
    put(ws, f'C{r}', f, fmt, font=BOLD)
put(ws, 'A56', 'Clinic counts', font=BOLD, border=False)
cnt = [
    (57, 'Clinics whose % within 14 days improved', f'=COUNTIF(H6:H{WT - 1},">0")'),
    (58, '...of which significantly (z > 1.96)', f'=COUNTIF(M6:M{WT - 1},"Better")'),
    (59, 'Clinics whose % within 14 days declined', f'=COUNTIF(H6:H{WT - 1},"<0")'),
    (60, '...of which significantly (z < -1.96)', f'=COUNTIF(M6:M{WT - 1},"Worse")'),
    (61, 'Largest decline (pts)', f'=MIN(H6:H{WT - 1})'),
    (62, 'Clinic with the largest decline', f'=INDEX(B6:B{WT - 1},MATCH(MIN(H6:H{WT - 1}),H6:H{WT - 1},0))'),
]
for r, lab, f in cnt:
    ws.merge_cells(f'A{r}:B{r}')
    ws[f'A{r}'] = lab
    ws[f'A{r}'].font = NORM
    put(ws, f'C{r}', f, DEC1 if r == 61 else None, font=BOLD)
put(ws, 'A64', 'Segment view: volume moved from fast segments to the slow one', font=BOLD, border=False)
header(ws, 65, ['Segment', '', 'FY25 % within 14 d', 'FY26 % within 14 d', 'FY25 share', 'FY26 share', 'Change in appts'])
for i, s in enumerate(SEGS):
    r = 66 + i
    put(ws, f'A{r}', s)
    put(ws, f'B{r}', '')
    put(ws, f'C{r}', f'=Measure!D{11 + i}', PCT)
    put(ws, f'D{r}', f'=Measure!H{11 + i}', PCT)
    put(ws, f'E{r}', f'=Measure!E{11 + i}', PCT)
    put(ws, f'F{r}', f'=Measure!I{11 + i}', PCT)
    put(ws, f'G{r}', f'=Measure!K{11 + i}', '+#,##0;-#,##0')
widths(ws, {'A': 9, 'B': 44, 'C': 17, 'D': 13, 'E': 13, 'F': 13, 'G': 13, 'H': 11, 'I': 15, 'J': 13, 'K': 12, 'L': 9, 'M': 16})
ws.freeze_panes = 'C6'
bc = BarChart()
bc.type = 'bar'
bc.title = 'Change in % within 14 days, FY25 to FY26 (pts)'
bc.height, bc.width = 16, 14
bc.add_data(Reference(ws, range_string=f'Why_It_Fell!H5:H{WT - 1}'), titles_from_data=True)
bc.set_categories(Reference(ws, range_string=f'Why_It_Fell!B6:B{WT - 1}'))
bc.legend = None
ws.add_chart(bc, 'O5')

# =====================================================================================
# Data_Checks
# =====================================================================================
ws = wb.create_sheet('Data_Checks')
title(ws, 'Where the data could mislead, and what we did about it', 'Numbers are from appointments.csv and the other source files.')
eg = F['eastgate']
header(ws, 4, ['#', 'Issue', 'What we found', 'How we handled it', 'What goes wrong if it is missed'], height=24)
fy26_neuro = next(c for c in CL if c['cid'] == 'C18')
fy26_sleep = next(c for c in CL if c['cid'] == 'C24')
issues = [
    ('Mix shift (Simpson\'s paradox)',
     f"Headline fell {F['fy25']['p']*100:.1f}% -> {F['fy26']['p']*100:.1f}% while primary care ({F['segments']['Primary care']['2025']['p']*100:.1f}% -> "
     f"{F['segments']['Primary care']['2026']['p']*100:.1f}%), urgent care ({F['segments']['Urgent care']['2025']['p']*100:.1f}% -> "
     f"{F['segments']['Urgent care']['2026']['p']*100:.1f}%) and specialty ({F['segments']['Specialty & therapy']['2025']['p']*100:.1f}% -> "
     f"{F['segments']['Specialty & therapy']['2026']['p']*100:.1f}%) all held or improved.",
     'Decomposed the change by clinic (Why_It_Fell). Report a fixed-mix companion measure.',
     'We would hunt for clinics that "got worse" (none did significantly) and miss the real specialty capacity gap.'),
    ('Closing the slowest clinic lifts the headline (CFO update)',
     f"Developmental Pediatrics ({F['closing']['p26']*100:.1f}% within 14 days; {F['closing']['n26']:,} FY26 new patients) closes July 1, "
     f"2027. Dropping it raises FY26 from {F['fy26']['p']*100:.1f}% to {F['lfl']['p']*100:.1f}% although no family is seen any sooner.",
     'Plan judged against the like-for-like baseline (Measure row 8); fixed-mix measure re-based to the clinics that stay open; '
     'where its families go is tracked in the rollout plan.',
     f"We would credit the plan with {F['lfl']['p']*100 - F['fy26']['p']*100:.1f} points it did not earn and lose sight of about "
     f"{F['closing']['queue']:,.0f} waiting families."),
    ('Clinic rename split one clinic into two IDs',
     f"Eastgate Pediatrics (C27) became Eastgate Children's Health (C41) on 2025-11-01. Unmerged, C27 new patients fall "
     f"{eg['c27_fy25_n']:,} -> {eg['c27_fy26_n']:,} and C41 looks new ({eg['c41_fy26_n']:,}).",
     f"Merged as one clinic: {eg['c27_fy25_n']:,} -> {eg['merged_fy26_n']:,} appts; within 14 d {eg['merged_p25']*100:.1f}% -> {eg['merged_p26']*100:.1f}%.",
     'A false 77% collapse at Eastgate and a phantom new clinic; wrong trend for that clinic.'),
    ('Rows identical except appointment_id',
     f"{ck['identical_rows_extra_copies']:,} extra copies. They cluster in busy, short-wait primary care; a simulation of chance matches "
     f"(no patient ID) gives ~9,650.",
     'Kept: they are distinct appointments, not duplicates.',
     'Dropping them removes real fast visits and biases the measure down (Measure sheet, alternative definitions).'),
    ('Request date vs. appointment date',
     'The extract is selected on request date (Jul 2024-Jun 2026). Grouping by appointment date leaves out FY25 visits requested before July 2024.',
     'Used request-date FY, as the board defines it.',
     'Overstates the decline (-7.2 pts instead of -4.5).'),
    ('Status of future-dated appointments',
     f"{ck['appts_after_2026_12_04']:,} appointments are dated after today (Dec 4, 2026); {ck['appts_after_2026_12_04_completed']:,} are marked "
     f"'completed'. Latest appointment date {ck['max_appt_date']}; {ck['lead_gt_365']} waits exceed a year.",
     'Kept: the board measure uses scheduled dates, not status. Status counts used for cancellations/no-shows are FY26 totals and the effect is small.',
     'Status-based metrics (no-show rate) slightly off; flag to the EHR team.'),
    ('Room utilization window (APP rule)',
     f"Monthly utilization swings about +/-5 pts. Neurology: FY26 average {fy26_neuro['util26']:.1f}% (passes) but Jan-Jun 2026 {fy26_neuro['util26_h2']:.1f}%.",
     'Rule tested on the FY26 12-month average; borderline clinics flagged; Neurology APP made conditional on a confirmed room, with a costed fallback.',
     'An APP hired into a clinic with no room cannot add slots.'),
    ('Sleep lab beds are not exam rooms',
     f"The March 2026 lab expansion added beds, but Sleep clinic still has 2 exam rooms; utilization was {fy26_sleep['util26']:.1f}% in FY26 and "
     f"{fy26_sleep['util26_h2']:.1f}% in Jan-Jun 2026.",
     'No APP in Sleep; evening/weekend sessions instead (rooms are free after hours).',
     'Counting beds as clinic capacity would overstate Sleep room availability.'),
    ('Behavioral Health intake change (Jan 2026)',
     f"BH new-patient volume stepped up in July 2025, six months before the change. Within-14-day share: Jul-Dec 2025 "
     f"{F['bh_intake']['pre_p']*100:.1f}%, Jan-Jun 2026 {F['bh_intake']['post_p']*100:.1f}%.",
     'Not treated as a cause of the decline; BH treated as a capacity problem.',
     'Blaming (or crediting) the intake change for changes it did not cause.'),
    ('Family survey is not an access measure',
     f"Negativity is highest in urgent care, which has the best access; across the {F['survey']['clinics']} surveyed clinics, % negative and "
     f"% within 14 days correlate at +{F['survey']['corr']:.2f}. One year only, {F['survey']['clinics']} of 40 clinics, self-selected comments; "
     '"wait_time" likely means time in the waiting room.',
     'Not used to choose clinics. Used for language access: Spanish comments\' top theme is language_access, so texts must be multilingual.',
     'Money would flow to urgent care, which already sees 95% within 14 days.'),
    ('Unexplained step change in July 2025',
     'All 8 primary and urgent care sites fell 20-30% at once in July 2025 while specialty rose; total requests flat. '
     'The data cannot tell a referral/market shift from a feed change.',
     'Treated as real demand. Action: reconcile FY26 primary/urgent visits with billing before the next board report.',
     'If primary/urgent visits are missing from the feed, part of the decline is a data artifact.'),
    ('Specialty volume up 18% with flat FTE and utilization',
     'Budgeted FTE and room counts are unchanged in every clinic, and room utilization barely moved, even though specialty visits rose about 18%.',
     'Validate utilization against scheduling templates before posting APP jobs.',
     'The room rule may be applied to stale numbers.'),
]
for i, (iss, found, how, risk) in enumerate(issues):
    r = 5 + i
    put(ws, f'A{r}', i + 1, align=CENTER)
    put(ws, f'B{r}', iss, font=BOLD, align=WRAP)
    put(ws, f'C{r}', found, align=WRAP)
    put(ws, f'D{r}', how, align=WRAP)
    put(ws, f'E{r}', risk, align=WRAP)
    ws.row_dimensions[r].height = 15 * max(3, max(len(found), len(how), len(risk)) // 62 + 1)
widths(ws, {'A': 5, 'B': 30, 'C': 68, 'D': 52, 'E': 44})
ws.freeze_panes = 'C5'

# =====================================================================================
# Survey
# =====================================================================================
ws = wb.create_sheet('Survey')
title(ws, 'Family survey vs. appointment access', 'Survey: family_survey_by_clinic.csv and family_survey_themes.md (this year only). Access: Clinic_Data (FY26).')
header(ws, 4, ['Clinic', 'Comments', '% negative', 'FY26 % within 14 d', 'FY26 median wait (days)'])
for i, s in enumerate(F['survey']['rows']):
    r = 5 + i
    put(ws, f'A{r}', s['clinic'])
    put(ws, f'B{r}', s['comments'], INT)
    put(ws, f'C{r}', s['pct_negative'] / 100, PCT)
    put(ws, f'D{r}', f'=INDEX(Clinic_Data!$J${CD0}:$J${CD1},MATCH(A{r},Clinic_Data!$B${CD0}:$B${CD1},0))', PCT)
    put(ws, f'E{r}', f'=INDEX(Clinic_Data!$M${CD0}:$M${CD1},MATCH(A{r},Clinic_Data!$B${CD0}:$B${CD1},0))', '0')
SV1 = 4 + len(F['survey']['rows'])
put(ws, f'A{SV1 + 1}', 'Total comments', font=BOLD, fill=TOT_FILL)
put(ws, f'B{SV1 + 1}', f'=SUM(B5:B{SV1})', INT, font=BOLD, fill=TOT_FILL)
put(ws, f'A{SV1 + 2}', 'Correlation: % negative vs. % within 14 days', font=BOLD)
put(ws, f'B{SV1 + 2}', f'=CORREL(C5:C{SV1},D5:D{SV1})', '+0.00;-0.00', font=BOLD)
put(ws, f'A{SV1 + 3}', 'Reading: positive = clinics with better appointment access have MORE negative comments. Negativity tracks urgent care '
                       '(in-clinic waits), not days-to-appointment.', font=SUBT, border=False)
put(ws, 'G4', 'Theme', font=WHITE_B, fill=HDR_FILL)
put(ws, 'H4', 'Unique comments', font=WHITE_B, fill=HDR_FILL)
for i, (k, v) in enumerate(F['survey_themes'].items()):
    put(ws, f'G{5 + i}', k)
    put(ws, f'H{5 + i}', v, INT)
put(ws, 'G16', 'Spanish-language comments: top theme is language_access.', font=SUBT, border=False)
widths(ws, {'A': 44, 'B': 12, 'C': 12, 'D': 16, 'E': 16, 'G': 22, 'H': 16})

# =====================================================================================
# Scenario sheets
# =====================================================================================
S0 = 16
S1 = S0 + NCL - 1
ST = S1 + 1
cidx = {c['cid']: i for i, c in enumerate(CL)}


def scenario_sheet(sname, ttl, desc, plan):
    ws = wb.create_sheet(sname)
    title(ws, ttl, desc)

    def lab(ref_from, ref_to, text, font=NORM, fill=None):
        ws.merge_cells(f'{ref_from}:{ref_to}')
        c = ws[ref_from]
        c.value = text
        c.font = font
        c.alignment = Alignment(vertical='center', wrap_text=True)
        if fill:
            c.fill = fill

    lab('A4', 'B4', 'Scenario switches (yellow = input)', BOLD, SUB_FILL)
    lab('A5', 'B5', 'Waitlist auto-fill + text reminders, all clinics (1 = buy)')
    put(ws, 'C5', plan['waitlist'], '0', font=BLUE_B, fill=INPUT_FILL)
    lab('A6', 'B6', 'Central scheduling team, all clinics (1 = buy)')
    put(ws, 'C6', plan['central'], '0', font=BLUE_B, fill=INPUT_FILL)
    lab('A7', 'B7', 'eConsult specialties (exact names from column C, one per cell)')
    for j, col in enumerate('CDE'):
        v = plan['econsult'][j] if j < len(plan['econsult']) else None
        put(ws, f'{col}7', v, font=BLUE_B, fill=INPUT_FILL)
    lab('A8', 'B8', 'APPs and sessions per clinic: yellow columns L and M below')
    lab('A10', 'B10', 'Total cost (12-month run-rate)', BOLD)
    put(ws, 'C10', f'=SUM(AH{S0}:AH{S1})+C5*WL_Cost+C6*CS_Cost+COUNTA(C7:E7)*EC_Cost', USD, font=BOLD)
    lab('A11', 'B11', 'Budget')
    put(ws, 'C11', '=Budget', USD)
    lab('A12', 'B12', 'Within budget?')
    put(ws, 'C12', '=IF(C10<=C11,"Yes","NO - over budget")', font=BOLD)
    lab('A13', 'B13', 'Rule violations (APP room rule, APP max, session max, closing clinic)')
    put(ws, 'C13', f'=COUNTIF(O{S0}:O{S1},"<>OK")', '0', font=BOLD)
    lab('G4', 'J4', 'Results', BOLD, SUB_FILL)
    res = [
        (5, 'FY26 baseline, clinics open in FY28 (like-for-like)', f'=F{ST}/E{ST}', PCT, BOLD),
        (6, 'Projected measure (12-month run-rate, FY26 demand)', f'=AE{ST}/P{ST}', PCT, Font(name='Calibri', bold=True, size=12, color=TEAL)),
        (7, 'Change vs. like-for-like baseline (pts, from the rounded %)', '=(ROUND(K6,3)-ROUND(K5,3))*100', '+0.0;-0.0', BOLD),
        (8, 'Families moved inside 14 days per year', f'=AD{ST}', INT, BOLD),
        (9, 'Referrals answered by eConsult (no visit)', f'=E{ST}-P{ST}', INT, BOLD),
        (10, 'Projected new-patient appts within 14 days', f'=AE{ST}', INT, NORM),
        (11, 'Projected new-patient appts (denominator)', f'=P{ST}', INT, NORM),
        (12, 'Projected specialty & therapy % within 14 days',
         f'=SUMIFS(AE{S0}:AE{S1},D{S0}:D{S1},"Specialty & therapy")/SUMIFS(P{S0}:P{S1},D{S0}:D{S1},"Specialty & therapy")', PCT, NORM),
        (13, 'APPs / sessions per week', f'=SUM(L{S0}:L{S1})&" APPs / "&SUM(M{S0}:M{S1})&" sessions"', None, NORM),
    ]
    for r, t, f, fmt, fnt in res:
        lab(f'G{r}', f'J{r}', t)
        put(ws, f'K{r}', f, fmt, font=fnt)
    lab('N4', 'Q4', 'Families moved by option', BOLD, SUB_FILL)
    for j, (t, col) in enumerate([('Waitlist + reminders', 'Y'), ('Central scheduling', 'Z'), ('eConsult', 'AA'),
                                  ('APPs', 'AB'), ('Evening/weekend sessions', 'AC')]):
        lab(f'N{5 + j}', f'Q{5 + j}', t)
        put(ws, f'R{5 + j}', f'={col}{ST}', INT)
    lab('N10', 'Q10', 'Total', BOLD)
    put(ws, 'R10', '=SUM(R5:R9)', INT, font=BOLD)
    FUND = f'((L{S0}:L{S1}+M{S0}:M{S1}+N{S0}:N{S1})>0)'
    lab('N11', 'Q11', 'Funded clinics (APP, session or eConsult)')
    put(ws, 'R11', f'=SUMPRODUCT({FUND}*1)', '0')
    lab('N12', 'Q12', 'Families waiting > 14 d in funded clinics, FY26')
    put(ws, 'R12', f'=SUMPRODUCT({FUND}*(E{S0}:E{S1}-F{S0}:F{S1}))', INT)
    lab('N13', 'Q13', '...with the plan (12-month run-rate, after eConsult)')
    put(ws, 'R13', f'=SUMPRODUCT({FUND}*(P{S0}:P{S1}-AE{S0}:AE{S1}))', INT, font=BOLD)
    lab('T4', 'V4', 'Annual cost by option', BOLD, SUB_FILL)
    costs = [('Waitlist + reminders', '=C5*WL_Cost'), ('Central scheduling', '=C6*CS_Cost'), ('eConsult', '=COUNTA(C7:E7)*EC_Cost'),
             ('APPs', f'=SUM(L{S0}:L{S1})*APP_Cost'), ('Evening/weekend sessions', f'=SUM(M{S0}:M{S1})*Ses_Cost')]
    for j, (t, f) in enumerate(costs):
        lab(f'T{5 + j}', f'V{5 + j}', t)
        put(ws, f'W{5 + j}', f, USD)
    lab('T10', 'V10', 'Total (equals C10)', BOLD)
    put(ws, 'W10', '=SUM(W5:W9)', USD, font=BOLD)
    lab('T11', 'V11', 'FY26 as reported (all 40 clinics)')
    put(ws, 'W11', '=Measure!D7', PCT)
    lab('T12', 'V12', 'Lift from the closure alone (pts)')
    put(ws, 'W12', '=Measure!E8', '+0.0;-0.0')
    lab('T13', 'V13', 'Change vs. FY26 as reported (pts)')
    put(ws, 'W13', '=(ROUND(K6,3)-ROUND(W11,3))*100', '+0.0;-0.0', font=BOLD)
    hdr = ['Clinic ID', 'Clinic', 'Specialty', 'Segment', 'FY26 new appts (N)', 'FY26 within 14 d (W)', 'Patient cancels',
           'Clinic cancels', 'No-shows', 'FY26 room util %', 'APP room rule met?', 'APPs (input)', 'Sessions / week (input)',
           'eConsult (1 = yes)', 'Rule check', "N after eConsult", "W after eConsult", 'Headroom to ceiling',
           'Slot-eq: waitlist', 'Slot-eq: central sched.', 'Slot-eq: eConsult', 'Slot-eq: APPs', 'Slot-eq: sessions', 'Slot-eq: total',
           'Moved: waitlist', 'Moved: central sched.', 'Moved: eConsult', 'Moved: APPs', 'Moved: sessions', 'Moved: total',
           'Projected within 14 d', 'Projected %', 'FY26 %', 'Direct cost (APPs + sessions)']
    header(ws, S0 - 1, hdr, height=48)
    for i, c in enumerate(CL):
        r = S0 + i
        s = CD0 + i
        f = {
            'A': f'=Clinic_Data!A{s}', 'B': f'=Clinic_Data!B{s}', 'C': f'=Clinic_Data!C{s}', 'D': f'=Clinic_Data!D{s}',
            'E': f'=IF(Clinic_Data!AB{s}="Yes",Clinic_Data!H{s},0)', 'F': f'=IF(Clinic_Data!AB{s}="Yes",Clinic_Data!I{s},0)',
            'G': f'=IF(Clinic_Data!AB{s}="Yes",Clinic_Data!N{s},0)', 'H': f'=IF(Clinic_Data!AB{s}="Yes",Clinic_Data!O{s},0)',
            'I': f'=IF(Clinic_Data!AB{s}="Yes",Clinic_Data!P{s},0)', 'J': f'=Clinic_Data!R{s}', 'K': f'=Clinic_Data!T{s}',
            'N': f'=IF(Clinic_Data!AA{s}="Yes",IF(COUNTIF($C$7:$E$7,C{r})>0,1,0),0)',
            'O': f'=IF(AND(Clinic_Data!AB{s}="No",L{r}+M{r}>0),"Clinic closing",IF(L{r}>IF(K{r}="Yes",APP_Max,0),"APP not allowed",IF(M{r}>Ses_Max,"Too many sessions",IF(AND(COUNTIF($C$7:$E$7,C{r})>0,Clinic_Data!AA{s}="No"),"eConsult n/a","OK"))))',
            'P': f'=E{r}*(1-EC_Share*N{r})', 'Q': f'=F{r}*(1-EC_Share*N{r})', 'R': f'=MAX(0,Ceiling*P{r}-Q{r})',
            'S': f'=$C$5*(WL_Refill*G{r}+WL_NoShow*I{r})', 'T': f'=$C$6*CS_Cut*H{r}', 'U': f'=N{r}*EC_Share*E{r}',
            'V': f'=L{r}*APP_Slots', 'W': f'=M{r}*Ses_Slots', 'X': f'=SUM(S{r}:W{r})',
            'Y': f'=MIN(Eff*S{r},R{r})', 'Z': f'=MIN(Eff*T{r},R{r}-Y{r})', 'AA': f'=MIN(Eff*U{r},R{r}-Y{r}-Z{r})',
            'AB': f'=MIN(Eff*V{r},R{r}-SUM(Y{r}:AA{r}))', 'AC': f'=MIN(Eff*W{r},R{r}-SUM(Y{r}:AB{r}))',
            'AD': f'=SUM(Y{r}:AC{r})', 'AE': f'=Q{r}+AD{r}', 'AF': f'=IF(P{r}>0,AE{r}/P{r},"closing")', 'AG': f'=IF(E{r}>0,F{r}/E{r},"closing")',
            'AH': f'=L{r}*APP_Cost+M{r}*Ses_Cost',
        }
        fm = {'E': INT, 'F': INT, 'G': INT, 'H': INT, 'I': INT, 'J': DEC1, 'N': '0', 'P': INT, 'Q': INT, 'R': INT, 'S': INT, 'T': INT,
              'U': INT, 'V': INT, 'W': INT, 'X': INT, 'Y': INT, 'Z': INT, 'AA': INT, 'AB': INT, 'AC': INT, 'AD': INT, 'AE': INT,
              'AF': PCT, 'AG': PCT, 'AH': USD}
        for col, val in f.items():
            put(ws, f'{col}{r}', val, fm.get(col))
        put(ws, f'L{r}', plan['apps'].get(c['cid'], 0), '0', font=BLUE_B, fill=INPUT_FILL)
        put(ws, f'M{r}', plan['sessions'].get(c['cid'], 0), '0', font=BLUE_B, fill=INPUT_FILL)
    put(ws, f'A{ST}', 'Total', font=BOLD, fill=TOT_FILL)
    for col in ['B', 'C', 'D', 'J', 'K', 'O']:
        put(ws, f'{col}{ST}', '', fill=TOT_FILL)
    for col in ['E', 'F', 'G', 'H', 'I', 'L', 'M', 'N', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z', 'AA', 'AB', 'AC', 'AD', 'AE', 'AH']:
        put(ws, f'{col}{ST}', f'=SUM({col}{S0}:{col}{S1})', USD if col == 'AH' else (INT if col not in 'LMN' else '0'), font=BOLD, fill=TOT_FILL)
    put(ws, f'AF{ST}', f'=AE{ST}/P{ST}', PCT, font=BOLD, fill=TOT_FILL)
    put(ws, f'AG{ST}', f'=F{ST}/E{ST}', PCT, font=BOLD, fill=TOT_FILL)
    ws.conditional_formatting.add(f'O{S0}:O{S1}', CellIsRule(operator='notEqual', formula=['"OK"'], font=Font(color='C00000', bold=True)))
    ws.conditional_formatting.add('C12', CellIsRule(operator='notEqual', formula=['"Yes"'], font=Font(color='C00000', bold=True)))
    dv = DataValidation(type='whole', operator='between', formula1='0', formula2='2', allow_blank=False)
    dv.error = 'Enter 0, 1 or 2'
    ws.add_data_validation(dv)
    dv.add(f'L{S0}:M{S1}')
    widths(ws, {'A': 9, 'B': 44, 'C': 18, 'D': 18, 'E': 18})
    for k in range(6, 35):
        ws.column_dimensions[get_column_letter(k)].width = 11
    ws.column_dimensions['O'].width = 15
    ws.freeze_panes = f'C{S0}'
    return ws


rec = F['scenarios'][0]['plan']
fb = F['scenarios'][1]['plan']
cs = F['scenarios'][2]['plan']
ah = F['scenarios'][3]['plan']
orb = F['scenarios'][4]['plan']
scenario_sheet('Scn_Recommended', 'Scenario: RECOMMENDED PLAN (revision 2)',
               'Optimised within the reduced $1,920,000 budget, the APP room rule and the NP/PA rule; no options in Developmental Pediatrics '
               '(closes July 1, 2027); ties broken toward clinics with the longest waits. Change any yellow cell to test variations.', rec)
scenario_sheet('Scn_Fallback', 'Scenario: FALLBACK if a Neurology exam room cannot be confirmed',
               'Same as recommended, but the Neurology APP is replaced by a second Neurology evening/weekend session and a Neurology eConsult.', fb)
scenario_sheet('Scn_WithCentral', 'Scenario: BEST PLAN THAT INCLUDES the central scheduling team',
               'Optimised within the same budget and rules with central scheduling ($320,000) forced in.', cs)
scenario_sheet('Scn_APPHeavy', 'Scenario: ALTERNATIVE that spends on APPs only',
               f"One APP in each of the {sum(ah['apps'].values())} APP-eligible open specialty clinics with the most long waits, plus the "
               f"waitlist tool. Shows diminishing returns.", ah)
scenario_sheet('Scn_OriginalBudget', 'Scenario: REFERENCE - what the original $2,400,000 would buy',
               'Optimised with the uncut budget and the closure applied. Shows what the 20% cut costs; it is over the revised budget by design.',
               orb)

# =====================================================================================
# Options (standalone economics, formulas)
# =====================================================================================
ws = wb.create_sheet('Options')
title(ws, 'Option economics: each option on its own vs. the like-for-like FY26 baseline (clinics open in FY28)',
      'Families moved = slot-equivalents x Eff, capped at each clinic\'s headroom to the Ceiling. Same arithmetic as the Scn_ sheets. '
      'The closing clinic (Clinic_Data column AB = No) is excluded.')
header(ws, 4, ['Option', 'Where (example)', 'Annual cost', 'Slot-equivalents per year', 'Families moved inside 14 days',
               'Cost per family moved', 'Measure gain (pts)', 'Gain per $100k (pts)', 'Notes'], height=40)
OPEN_ = f'(Clinic_Data!$AB${CD0}:$AB${CD1}="Yes")'
N_ = f'Clinic_Data!$H${CD0}:$H${CD1}'
W_ = f'Clinic_Data!$I${CD0}:$I${CD1}'
PC_ = f'Clinic_Data!$N${CD0}:$N${CD1}'
NS_ = f'Clinic_Data!$P${CD0}:$P${CD1}'
CC_ = f'Clinic_Data!$O${CD0}:$O${CD1}'
HEAD = f'({OPEN_}*(Ceiling*{N_}-{W_})*((Ceiling*{N_}-{W_})>0))'


def capped(se):
    return f'SUMPRODUCT((Eff*{se}<{HEAD})*Eff*{se}+(Eff*{se}>={HEAD})*{HEAD})'


neuro = CD0 + cidx['C18']
bhr = CD0 + cidx['C28']
TOTN = 'Measure!$B$8'
TOTW = 'Measure!$C$8'
opts = [
    ('APP (1.0 FTE)', 'Neurology', '=APP_Cost', '=APP_Slots',
     f'=MIN(Eff*D5,MAX(0,Ceiling*Clinic_Data!H{neuro}-Clinic_Data!I{neuro}))', 'Needs a room (util < 90%); max 2 per clinic. In smaller clinics headroom caps the gain.'),
    ('Evening/weekend session', 'Behavioral Health', '=Ses_Cost', '=Ses_Slots',
     f'=MIN(Eff*D6,MAX(0,Ceiling*Clinic_Data!H{bhr}-Clinic_Data!I{bhr}))', 'Uses rooms after hours, so works in room-constrained clinics.'),
    ('Waitlist auto-fill + reminders', 'All open clinics', '=WL_Cost',
     f'=WL_Refill*SUMPRODUCT({OPEN_}*{PC_})+WL_NoShow*SUMPRODUCT({OPEN_}*{NS_})',
     '=' + capped(f'({OPEN_}*(WL_Refill*{PC_}+WL_NoShow*{NS_}))'), 'Slots freed in primary/urgent care add nothing (already above the ceiling).'),
    ('eConsult (one specialty)', 'Behavioral Health', '=EC_Cost', f'=EC_Share*Clinic_Data!H{bhr}',
     f'=MIN(Eff*D8,MAX(0,Ceiling*Clinic_Data!H{bhr}*(1-EC_Share)-Clinic_Data!I{bhr}*(1-EC_Share)))',
     'Also answers referrals without a visit (they leave the denominator).'),
    ('Central scheduling team', 'All open clinics', '=CS_Cost', f'=CS_Cut*SUMPRODUCT({OPEN_}*{CC_})', '=' + capped(f'({OPEN_}*CS_Cut*{CC_})'),
     'Lowest gain per dollar; not funded in the recommended plan.'),
]
for i, (o, where, cost, se, moved, note) in enumerate(opts):
    r = 5 + i
    put(ws, f'A{r}', o, font=BOLD)
    put(ws, f'B{r}', where)
    put(ws, f'C{r}', cost, USD)
    put(ws, f'D{r}', se, INT)
    put(ws, f'E{r}', moved, INT)
    put(ws, f'F{r}', f'=C{r}/E{r}', USD)
    if i == 3:
        put(ws, f'G{r}', f'=(({TOTW}-EC_Share*Clinic_Data!I{bhr}+E{r})/({TOTN}-EC_Share*Clinic_Data!H{bhr})-{TOTW}/{TOTN})*100', '0.00')
    else:
        put(ws, f'G{r}', f'=(({TOTW}+E{r})/{TOTN}-{TOTW}/{TOTN})*100', '0.00')
    put(ws, f'H{r}', f'=G{r}/(C{r}/100000)', '0.00')
    put(ws, f'I{r}', note, align=WRAP)
    ws.row_dimensions[r].height = 30
_ec = F['econ']
put(ws, 'A11', f"Reading: an APP moves a family inside 14 days for about ${_ec['APP (Neurology)']['cost_per_moved']:,.0f}, the waitlist tool "
               f"for about ${_ec['Waitlist auto-fill + reminders']['cost_per_moved']:,.0f}, a session for about "
               f"${_ec['Evening/weekend session (Behavioral Health)']['cost_per_moved']:,.0f}, an eConsult for about "
               f"${_ec['eConsult (Behavioral Health)']['cost_per_moved']:,.0f} (plus referrals answered without a visit) and central "
               f"scheduling for about ${_ec['Central scheduling team']['cost_per_moved']:,.0f}.", font=SUBT, border=False)
widths(ws, {'A': 30, 'B': 20, 'C': 13, 'D': 16, 'E': 16, 'F': 14, 'G': 13, 'H': 13, 'I': 60})

# =====================================================================================
# Compare
# =====================================================================================
ws = wb.create_sheet('Compare')
title(ws, 'Scenario comparison (12-month run-rate on the FY26 demand of the clinics open in FY28)', 'All values link to the Scn_ sheets and Measure.')
header(ws, 4, ['Scenario', 'Annual cost', 'Within budget?', 'Rule violations', 'Projected measure', 'Change vs. like-for-like (pts)',
               'Families moved inside 14 d', 'Referrals answered by eConsult', 'APPs / sessions', 'What it is'], height=40)
put(ws, 'A5', 'FY26 as reported (all 40 clinics)', font=BOLD)
put(ws, 'B5', 0, USD)
put(ws, 'C5', '-')
put(ws, 'D5', '-')
put(ws, 'E5', '=Measure!D7', PCT)
put(ws, 'F5', '-')
put(ws, 'G5', '-')
put(ws, 'H5', '-')
put(ws, 'I5', '-')
put(ws, 'J5', 'Includes Developmental Pediatrics, which closes July 1, 2027. Not comparable with the projections below.', align=WRAP)
put(ws, 'A6', 'Do nothing (like-for-like: clinics open in FY28)', font=BOLD)
put(ws, 'B6', 0, USD)
put(ws, 'C6', 'Yes')
put(ws, 'D6', 0, '0')
put(ws, 'E6', '=Measure!D8', PCT)
put(ws, 'F6', 0, '+0.0;-0.0;0.0')
put(ws, 'G6', 0, INT)
put(ws, 'H6', 0, INT)
put(ws, 'I6', '-')
put(ws, 'J6', f"FY26 demand and performance of the 39 clinics that stay open (the closure alone adds {F['closure_pts']:.1f} points; "
              f"see Measure row 8).", align=WRAP)
for r_ in (5, 6):
    ws.row_dimensions[r_].height = 30
SCN_SHEETS = ['Scn_Recommended', 'Scn_Fallback', 'Scn_WithCentral', 'Scn_APPHeavy', 'Scn_OriginalBudget']
for i, (sh, sc) in enumerate(zip(SCN_SHEETS, F['scenarios'])):
    r = 7 + i
    put(ws, f'A{r}', sc['name'], font=BOLD)
    put(ws, f'B{r}', f'={sh}!C10', USD)
    put(ws, f'C{r}', f'={sh}!C12')
    put(ws, f'D{r}', f'={sh}!C13', '0')
    put(ws, f'E{r}', f'={sh}!K6', PCT, font=BOLD)
    put(ws, f'F{r}', f'={sh}!K7', '+0.0;-0.0')
    put(ws, f'G{r}', f'={sh}!K8', INT)
    put(ws, f'H{r}', f'={sh}!K9', INT)
    put(ws, f'I{r}', f'={sh}!K13')
    put(ws, f'J{r}', sc['note'], align=WRAP)
    ws.row_dimensions[r].height = 30
widths(ws, {'A': 34, 'B': 13, 'C': 14, 'D': 11, 'E': 13, 'F': 13, 'G': 14, 'H': 14, 'I': 22, 'J': 70})
cc = BarChart()
cc.title = 'Projected measure by scenario'
cc.height, cc.width = 8, 18
cc.add_data(Reference(ws, range_string='Compare!E4:E11'), titles_from_data=True)
cc.set_categories(Reference(ws, range_string='Compare!A5:A11'))
cc.y_axis.number_format = '0%'
cc.legend = None
ws.add_chart(cc, 'A14')

# =====================================================================================
# Sensitivity
# =====================================================================================
ws = wb.create_sheet('Sensitivity')
title(ws, 'Sensitivity of the recommended plan to the two planning assumptions',
      'Rows = Ceiling, columns = Eff. Each cell recomputes the whole plan with SUMPRODUCT over Scn_Recommended (headroom and capped moves).')
put(ws, 'A4', 'Ceiling \\ Eff', font=WHITE_B, fill=HDR_FILL, align=CENTER)
effs = [0.5, 0.75, 1.0]
ceils = [0.7, 0.8, 0.9]
for j, e in enumerate(effs):
    put(ws, f'{get_column_letter(2 + j)}4', e, PCT0, font=WHITE_B, fill=HDR_FILL, align=CENTER)
NP = f'Scn_Recommended!$P${S0}:$P${S1}'
WP = f'Scn_Recommended!$Q${S0}:$Q${S1}'
SE = f'Scn_Recommended!$X${S0}:$X${S1}'
for i, cv in enumerate(ceils):
    r = 5 + i
    put(ws, f'A{r}', cv, PCT0, font=BOLD, align=CENTER)
    for j in range(3):
        col = get_column_letter(2 + j)
        e = f'{col}$4'
        c_ = f'$A{r}'
        H = f'(({c_}*{NP}-{WP})*(({c_}*{NP}-{WP})>0))'
        formula = f'=(SUM({WP})+SUMPRODUCT(({e}*{SE}<{H})*{e}*{SE}+({e}*{SE}>={H})*{H}))/SUM({NP})'
        put(ws, f'{col}{r}', formula, PCT, font=BOLD if (i == 1 and j == 1) else NORM)
put(ws, 'A9', 'Base case (Eff 75%, Ceiling 80%) is in bold. Low case = Eff 50%; high case = Eff 100% (Ceiling 80%).', font=SUBT, border=False)


def mlab(r_, text, font=NORM):
    ws.merge_cells(f'A{r_}:D{r_}')
    ws[f'A{r_}'] = text
    ws[f'A{r_}'].font = font
    ws[f'A{r_}'].alignment = Alignment(wrap_text=True, vertical='center')


mlab(11, 'Closure sensitivity: what if Developmental Pediatrics referrals come to our own clinics instead of outside providers?', BOLD)
mlab(12, 'Share of its FY26 new-patient referrals redirected to our other clinics (input)')
put(ws, 'E12', F['redirect']['share'], PCT0, font=BLUE_B, fill=INPUT_FILL)
mlab(13, 'Redirected referrals per year')
put(ws, 'E13', '=E12*Measure!B61', INT)
mlab(14, 'Projected measure, recommended plan, no redirect')
put(ws, 'E14', '=Scn_Recommended!K6', PCT)
mlab(15, 'Projected measure if they arrive with no added capacity (they join the queue and wait more than 14 days)')
put(ws, 'E15', f'=Scn_Recommended!AE{ST}/(Scn_Recommended!P{ST}+E13)', PCT, font=BOLD)
mlab(16, 'Each redirected family needs one new-patient slot: an APP adds 2,200 a year and a session 500, so the plan would need more '
         'capacity in the receiving clinics to hold the projection.', SUBT)
for r_ in (11, 15, 16):
    ws.row_dimensions[r_].height = 30
widths(ws, {'A': 16, 'B': 14, 'C': 14, 'D': 14, 'E': 14})

# =====================================================================================
# Glide_Path
# =====================================================================================
ws = wb.create_sheet('Glide_Path')
title(ws, 'Glide path: quarterly targets for the board measure',
      'Projected % = (FY26 same-quarter within-14 + active share x annual families moved / 4 - eConsult adjustment) / (FY26 same-quarter appts - eConsult diversions). '
      'FY27 Q1-Q2 (Jul-Dec 2026) assumed equal to FY26 Q1-Q2 because the extract ends June 2026. FY27 quarters include Developmental '
      'Pediatrics (open until June 30, 2027); FY28 quarters use the clinics that stay open.')
qcols = ['C', 'D', 'E', 'F', 'G', 'H']
QL = ['FY27 Q3\nJan-Mar 2027', 'FY27 Q4\nApr-Jun 2027', 'FY28 Q1\nJul-Sep 2027', 'FY28 Q2\nOct-Dec 2027', 'FY28 Q3\nJan-Mar 2028',
      'FY28 Q4\nApr-Jun 2028']
header(ws, 4, ['Share of full annual effect active (input)', 'Annual families moved'] + QL + ['Basis for the ramp'], height=42)
ramp = [
    ('Waitlist + reminders', '=Scn_Recommended!Y{0}'.format(ST), 'waitlist', 'Live in all clinics Mar 1, 2027 (1 of 3 months in FY27 Q3).'),
    ('Central scheduling', '=Scn_Recommended!Z{0}'.format(ST), 'central', 'Not funded.'),
    ('eConsult', '=Scn_Recommended!AA{0}'.format(ST), 'econsult', 'Live Apr 1, 2027; referrer adoption ramps over the first quarter.'),
    ('APPs', '=Scn_Recommended!AB{0}'.format(ST), 'app', 'Start May 1, 2027 at 50% of a full template, 75% in June, 100% from July 1, 2027.'),
    ('Evening/weekend sessions', '=Scn_Recommended!AC{0}'.format(ST), 'sessions',
     'Wave 1 Feb 1, wave 2 Mar 1, 2027 = 46% of FY27 Q3 session-months; halved because early slots first clear families already waiting.'),
]
for i, (lab, f, key, basis) in enumerate(ramp):
    r = 5 + i
    put(ws, f'A{r}', lab, font=BOLD)
    put(ws, f'B{r}', f, INT)
    for j, col in enumerate(qcols):
        put(ws, f'{col}{r}', round(F['glide_act'][key][j], 6), PCT0, font=BLUE_B, fill=INPUT_FILL)
    put(ws, f'I{r}', basis, align=WRAP)
    ws.row_dimensions[r].height = 30
put(ws, 'A11', 'eConsult referrals diverted per year (D)', font=BOLD)
put(ws, 'B11', f'=Scn_Recommended!E{ST}-Scn_Recommended!P{ST}', INT)
put(ws, 'A12', 'Within-14 appts among diverted referrals (dW)', font=BOLD)
put(ws, 'B12', f'=Scn_Recommended!F{ST}-Scn_Recommended!Q{ST}', INT)
header(ws, 14, ['Projection', ''] + QL + [''], height=42)
qbase = ['FY26 Q3', 'FY26 Q4', 'FY26 Q1', 'FY26 Q2', 'FY26 Q3', 'FY26 Q4']
labs = [('Same quarter last year (FY26)', None), ('FY26 appts that quarter', 'C'), ('FY26 within 14 d that quarter', 'D'),
        ('FY26 % that quarter', 'E'), ('Projected within 14 d', None), ('Projected appts', None), ('TARGET: projected %', None)]
for k, (lab, _) in enumerate(labs):
    put(ws, f'A{15 + k}', lab, font=BOLD if k == 6 else NORM)
    put(ws, f'B{15 + k}', '')
for j, col in enumerate(qcols):
    qr = QROWS[qbase[j]]
    put(ws, f'{col}15', qbase[j] + (', all 40' if j < 2 else ', 39 open'), align=CENTER)
    put(ws, f'{col}16', f'=Measure!{"C" if j < 2 else "H"}{qr}', INT)
    put(ws, f'{col}17', f'=Measure!{"D" if j < 2 else "I"}{qr}', INT)
    put(ws, f'{col}18', f'={col}17/{col}16', PCT)
    put(ws, f'{col}19', f'={col}17+(SUMPRODUCT($B$5:$B$9,{col}5:{col}9)-$B$12*{col}7)/4', INT)
    put(ws, f'{col}20', f'={col}16-$B$11*{col}7/4', INT)
    put(ws, f'{col}21', f'={col}19/{col}20', PCT, font=Font(name='Calibri', bold=True, size=11, color=TEAL))
put(ws, 'A23', 'Fiscal-year projections', font=BOLD, border=False)
put(ws, 'A24', 'FY27 (Jul 2026-Jun 2027): FY26 Q1-Q2 actuals + projected Q3-Q4', font=BOLD)
put(ws, 'B24', '')
q1r, q2r = QROWS['FY26 Q1'], QROWS['FY26 Q2']
put(ws, 'C24', f'=(Measure!D{q1r}+Measure!D{q2r}+C19+D19)/(Measure!C{q1r}+Measure!C{q2r}+C20+D20)', PCT, font=BOLD)
put(ws, 'A25', 'FY28 (Jul 2027-Jun 2028): first full year at run-rate', font=BOLD)
put(ws, 'B25', '')
put(ws, 'C25', '=SUM(E19:H19)/SUM(E20:H20)', PCT, font=BOLD)
put(ws, 'A26', 'Full run-rate (Scn_Recommended)', font=BOLD)
put(ws, 'B26', '')
put(ws, 'C26', '=Scn_Recommended!K6', PCT, font=BOLD)
widths(ws, {'A': 46, 'B': 14, 'C': 13, 'D': 13, 'E': 13, 'F': 13, 'G': 13, 'H': 13, 'I': 70})
lc = LineChart()
lc.title = 'Quarterly target vs. same quarter FY26'
lc.height, lc.width = 8, 18
lc.add_data(Reference(ws, range_string='Glide_Path!B18:H18'), from_rows=True, titles_from_data=True)
lc.add_data(Reference(ws, range_string='Glide_Path!B21:H21'), from_rows=True, titles_from_data=True)
lc.y_axis.number_format = '0%'
ws.add_chart(lc, 'A28')

# =====================================================================================
# Spend
# =====================================================================================
ws = wb.create_sheet('Spend')
title(ws, 'Spend: 12-month run-rate vs. FY27 in-year spend given go-live dates',
      'Options are priced per year. Starting mid-FY27 means most of the first 12 months falls in FY28.')
header(ws, 4, ['Item', 'Units', 'Unit cost / year', 'Annual run-rate', 'Go-live date (input)', 'Months live in FY27',
               'FY27 spend (to Jun 30, 2027)', 'Which clinics'], height=40)
MED_ = f'Clinic_Data!$M${CD0}:$M${CD1}'
SES_ = f'Scn_Recommended!$M${S0}:$M${S1}'
w1_names = ', '.join(F['names'][k] for k in F['wave1'])
w2_names = ', '.join(F['names'][k] for k in F['wave2'])
apps_names = ', '.join(F['names'][k] for k in rec['apps'])
items = [
    ('Waitlist auto-fill + text reminders', '=Scn_Recommended!C5', '=WL_Cost', date(2027, 3, 1), 'All clinics'),
    ('eConsult', '=COUNTA(Scn_Recommended!C7:E7)', '=EC_Cost', date(2027, 4, 1), ', '.join(rec['econsult'])),
    ('Evening/weekend sessions, wave 1 (median wait >= 39 days)', f'=SUMPRODUCT(({MED_}>=39)*{SES_})', '=Ses_Cost', date(2027, 2, 1), w1_names),
    ('Evening/weekend sessions, wave 2', f'=SUM({SES_})-B7', '=Ses_Cost', date(2027, 3, 1), w2_names),
    ('Advanced practice providers (1.0 FTE each)', f'=SUM(Scn_Recommended!$L${S0}:$L${S1})', '=APP_Cost', date(2027, 5, 1), apps_names),
]
for i, (lab, units, uc, gl, who) in enumerate(items):
    r = 5 + i
    put(ws, f'A{r}', lab, font=BOLD, align=WRAP)
    put(ws, f'B{r}', units, '0')
    put(ws, f'C{r}', uc, USD)
    put(ws, f'D{r}', f'=B{r}*C{r}', USD)
    put(ws, f'E{r}', gl, 'mmm d, yyyy', font=BLUE_B, fill=INPUT_FILL)
    put(ws, f'F{r}', f'=MAX(0,MIN(12,(2027-YEAR(E{r}))*12+7-MONTH(E{r})))', '0')
    put(ws, f'G{r}', f'=D{r}*F{r}/12', USD)
    put(ws, f'H{r}', who, align=WRAP)
    ws.row_dimensions[r].height = 30
put(ws, 'A10', 'Total', font=BOLD, fill=TOT_FILL)
put(ws, 'B10', '', fill=TOT_FILL)
put(ws, 'C10', '', fill=TOT_FILL)
put(ws, 'D10', '=SUM(D5:D9)', USD, font=BOLD, fill=TOT_FILL)
put(ws, 'E10', '', fill=TOT_FILL)
put(ws, 'F10', '', fill=TOT_FILL)
put(ws, 'G10', '=SUM(G5:G9)', USD, font=BOLD, fill=TOT_FILL)
put(ws, 'H10', '', fill=TOT_FILL)
put(ws, 'A12', 'Check: run-rate equals Scn_Recommended total cost', font=BOLD)
put(ws, 'B12', '=IF(ROUND(D10-Scn_Recommended!C10,2)=0,"OK","MISMATCH")', font=BOLD)
put(ws, 'A13', 'FY27 budget not spent by June 30, 2027 (ask: carry forward)', font=BOLD)
put(ws, 'B13', '=Budget-G10', USD, font=BOLD)
put(ws, 'A14', 'Unallocated within the 12-month run-rate', font=BOLD)
put(ws, 'B14', '=Budget-D10', USD, font=BOLD)
widths(ws, {'A': 52, 'B': 10, 'C': 14, 'D': 15, 'E': 16, 'F': 12, 'G': 18, 'H': 90})

# =====================================================================================
# Board_QA: every figure quoted in board_qa.md, by formula (expected values written to work/board_qa_expect.json)
# =====================================================================================
ws = wb.create_sheet('Board_QA')
title(ws, "Board chair's six questions: the figures behind board_qa.md",
      'Each value is a formula linked to the model (or, where marked, a count from appointments.csv). board_qa.md quotes these cells.')
QA = F['qa']
EXP = {}
cd = lambda cid: CD0 + cidx[cid]
scr = lambda cid: S0 + cidx[cid]
SR = 'Scn_Recommended'
r = 4


def qhead(text):
    global r
    r += 1
    ws.merge_cells(f'A{r}:F{r}')
    c_ = ws[f'A{r}']
    c_.value = text
    c_.font = WHITE_B
    c_.fill = HDR_FILL
    c_.alignment = Alignment(vertical='center', wrap_text=True)
    ws.row_dimensions[r].height = 20
    r += 1


def qrow(label, formula, fmt, expected, note=''):
    global r
    put(ws, f'A{r}', label, align=WRAP)
    ws.merge_cells(f'A{r}:B{r}')
    put(ws, f'C{r}', formula, fmt, font=BOLD)
    put(ws, f'D{r}', note, font=SUBT, align=WRAP)
    ws.merge_cells(f'D{r}:F{r}')
    EXP[f'Board_QA!C{r}'] = expected
    r += 1


qhead('Q1. Share of new patients seen within 14 days, FY26 vs FY25, and how much of the change is real')
qrow('FY25: share of new-patient appointments within 14 days', '=Measure!D6', PCT, F['fy25']['p'], 'Measure!D6')
qrow('FY26: share within 14 days', '=Measure!D7', PCT, F['fy26']['p'], 'Measure!D7')
qrow('FY25 new-patient appointments within 14 days / all', '=Measure!C6', INT, F['fy25']['w'], 'Measure!C6 (of Measure!B6)')
qrow('FY26 new-patient appointments within 14 days', '=Measure!C7', INT, F['fy26']['w'], 'Measure!C7')
qrow('FY26 new-patient appointments, all', '=Measure!B7', INT, F['fy26']['n'], 'Measure!B7')
qrow('Change FY25 to FY26 (pts)', '=Measure!E7', '+0.0;-0.0', (round(F['fy26']['p'], 3) - round(F['fy25']['p'], 3)) * 100, 'Measure!E7')
qrow('FY26 measure if the clinic mix had stayed at FY25 levels', '=Why_It_Fell!C51', PCT, F['mix_adjusted']['fy26_at_fy25_mix'], 'Why_It_Fell!C51')
qrow('Clinic performance effect (pts)', '=Why_It_Fell!C50', '+0.0;-0.0',
     F['mix_adjusted']['fy26_at_fy25_mix'] * 100 - F['fy25']['p'] * 100, 'Why_It_Fell!C50')
qrow('Mix-shift effect (pts)', '=Why_It_Fell!C52', '+0.0;-0.0', F['fy26']['p'] * 100 - F['mix_adjusted']['fy26_at_fy25_mix'] * 100,
     'Why_It_Fell!C52')
qrow('Clinics that improved (of 40)', '=Why_It_Fell!C57', '0', F['clinic_sig']['improved_any'], 'Why_It_Fell!C57')
qrow('...significantly', '=Why_It_Fell!C58', '0', F['clinic_sig']['improved_sig'], 'Why_It_Fell!C58')
qrow('Clinics significantly worse', '=Why_It_Fell!C60', '0', F['clinic_sig']['worse_sig'], 'Why_It_Fell!C60')
qrow('Specialty & therapy share of new-patient requests, FY25', '=Measure!E13', PCT, F['segments']['Specialty & therapy']['2025']['share'],
     'Measure!E13')
qrow('Specialty & therapy share of new-patient requests, FY26', '=Measure!I13', PCT, F['segments']['Specialty & therapy']['2026']['share'],
     'Measure!I13')
qrow('New patients waiting more than 14 days, FY25', '=Measure!B6-Measure!C6', INT, QA['long25'], 'Measure!B6 - C6')
qrow('New patients waiting more than 14 days, FY26', '=Measure!B7-Measure!C7', INT, QA['long26'], 'Measure!B7 - C7')
L25, L26 = r - 2, r - 1
qrow('Change in families waiting more than 14 days', f'=C{L26}-C{L25}', '+#,##0;-#,##0', QA['long_chg'], 'Real for families')
qrow('Measure grouped by appointment date instead (change, pts) - wrong definition', '=(ROUND(Measure!G38,3)-ROUND(Measure!D38,3))*100',
     '+0.0;-0.0', (round(F['checks_p']['appt_date_fy_measure']['2026'], 3) - round(F['checks_p']['appt_date_fy_measure']['2025'], 3)) * 100,
     'Measure rows 37-41')

qhead('Q2. The three clinics that need help most: Behavioral Health, Neurology, Gastroenterology')
put(ws, f'A{r}', 'Figure', font=BOLD, fill=SUB_FILL)
ws.merge_cells(f'A{r}:B{r}')
for j_, cid in enumerate(['C28', 'C18', 'C14']):
    put(ws, f'{"CDE"[j_]}{r}', F['names'][cid], font=BOLD, fill=SUB_FILL, align=CENTER)
put(ws, f'F{r}', 'Source', font=BOLD, fill=SUB_FILL)
r += 1
t3 = {t['cid']: t for t in QA['top3']}
q2rows = [
    ('FY26 new patients waiting more than 14 days', lambda cid: f'=Clinic_Data!L{cd(cid)}', INT, 'long26', 'Clinic_Data!L'),
    ('Median wait (days)', lambda cid: f'=Clinic_Data!M{cd(cid)}', '0', 'med26', 'Clinic_Data!M'),
    ('Share within 14 days, FY26', lambda cid: f'=Clinic_Data!J{cd(cid)}', PCT, 'p26', 'Clinic_Data!J'),
    ('Exam-room use, FY26 average (%)', lambda cid: f'=Clinic_Data!R{cd(cid)}', DEC1, 'util26', 'Clinic_Data!R'),
    ('Exam-room use, Jan-Jun 2026 (%)', lambda cid: f'=Clinic_Data!S{cd(cid)}', DEC1, 'util26_h2', 'Clinic_Data!S'),
    ('New-patient requests, FY25', lambda cid: f'=Clinic_Data!E{cd(cid)}', INT, 'n25', 'Clinic_Data!E'),
    ('New-patient requests, FY26', lambda cid: f'=Clinic_Data!H{cd(cid)}', INT, 'n26', 'Clinic_Data!H'),
    ('Growth in requests', lambda cid: f'=Clinic_Data!H{cd(cid)}-Clinic_Data!E{cd(cid)}', '+#,##0;-#,##0', 'growth', 'H - E'),
    ('Growth in requests (%)', lambda cid: f'=Clinic_Data!H{cd(cid)}/Clinic_Data!E{cd(cid)}-1', '+0.0%;-0.0%', 'growth_pct', 'H / E - 1'),
    ('Share within 14 days with the plan', lambda cid: f'={SR}!AF{scr(cid)}', PCT, 'p_after', 'Scn_Recommended!AF'),
    ('Plan spend in the clinic (APPs, sessions, eConsult)', lambda cid: f'={SR}!AH{scr(cid)}+IF({SR}!N{scr(cid)}=1,EC_Cost,0)', USD,
     'spend', 'Scn_Recommended!AH + eConsult'),
]
Q2R = {}
for lab_, fn_, fmt_, key_, src_ in q2rows:
    put(ws, f'A{r}', lab_, align=WRAP)
    ws.merge_cells(f'A{r}:B{r}')
    for j_, cid in enumerate(['C28', 'C18', 'C14']):
        col_ = 'CDE'[j_]
        put(ws, f'{col_}{r}', fn_(cid), fmt_, font=BOLD)
        EXP[f'Board_QA!{col_}{r}'] = t3[cid][key_]
    put(ws, f'F{r}', src_, font=SUBT)
    Q2R[key_] = r
    r += 1
qrow('The three together: families waiting more than 14 days', f'=SUM(C{Q2R["long26"]}:E{Q2R["long26"]})', INT, QA['top3_long'])
qrow('...share of all FY26 long waits', f'=C{r - 1}/Measure!B45', PCT, QA['top3_long_share'], 'Measure!B45')
qrow('The three together: growth in new-patient requests', f'=SUM(C{Q2R["growth"]}:E{Q2R["growth"]})', '+#,##0;-#,##0', QA['top3_growth'])
qrow('...share of the extra specialty & therapy requests', f'=C{r - 1}/Measure!K13', PCT, QA['top3_growth_share'], 'Measure!K13')
qrow('Specialty & therapy growth in requests, FY25 to FY26', '=Measure!K13', '+#,##0;-#,##0', F['segments']['Specialty & therapy']['dn'],
     'Measure!K13')
qrow('The three together: plan spend', f'=SUM(C{Q2R["spend"]}:E{Q2R["spend"]})', USD, QA['top3_spend'])
qrow('...share of the plan cost', f'=C{r - 1}/{SR}!C10', PCT, QA['top3_spend_share'], 'Scn_Recommended!C10')
dpr = cd('C12')
qrow('Developmental Pediatrics (closing): families waiting more than 14 days', f'=Clinic_Data!L{dpr}', INT, F['closing']['long26'],
     'Ranks fourth; closes July 1, 2027')
GEN = next(c for c in CL if c['cid'] == 'C30')
qrow('Genetics: families waiting more than 14 days', f'=Clinic_Data!L{cd("C30")}', INT, GEN['n26'] - GEN['w26'],
     'Longest median wait among open clinics')
qrow('Genetics: median wait (days)', f'=Clinic_Data!M{cd("C30")}', '0', GEN['med26'])

qhead('Q3. Extra new-patient appointments and cost per appointment')
qrow('New-patient slots from APPs', f'={SR}!V{ST}', INT, QA['slots_app'], 'Scn_Recommended!V (3 x 2,200)')
qrow('APP cost', f'={SR}!W8', USD, F['rec']['cost_apps'], 'Scn_Recommended!W8')
qrow('Cost per APP slot', f'={SR}!W8/{SR}!V{ST}', USD, QA['cost_per_app_slot'])
qrow('New-patient slots from evening/weekend sessions', f'={SR}!W{ST}', INT, QA['slots_ses'], 'Scn_Recommended!W (18 x 500)')
qrow('Session cost', f'={SR}!W9', USD, F['rec']['cost_sessions'], 'Scn_Recommended!W9')
qrow('Cost per session slot', f'={SR}!W9/{SR}!W{ST}', USD, QA['cost_per_ses_slot'])
qrow('New appointment slots (APPs + sessions)', f'={SR}!V{ST}+{SR}!W{ST}', INT, QA['slots_new'])
qrow('Cost per new slot', f'=({SR}!W8+{SR}!W9)/({SR}!V{ST}+{SR}!W{ST})', USD, QA['cost_per_new_slot'])
qrow('Slots recovered by the waitlist tool (refills + avoided no-shows)', f'={SR}!S{ST}', INT, QA['slots_wl'], 'Scn_Recommended!S')
qrow('Cost per recovered slot', f'={SR}!W5/{SR}!S{ST}', USD, QA['cost_per_wl_slot'])
qrow('Referrals answered by eConsult without a visit', f'={SR}!U{ST}', INT, QA['slots_ec'], 'Scn_Recommended!U')
qrow('Cost per referral answered', f'={SR}!W7/{SR}!U{ST}', USD, QA['cost_per_ec'])
qrow('Total capacity added or freed (slot-equivalents)', f'={SR}!X{ST}', INT, QA['slots_total'], 'Scn_Recommended!X')
qrow('Plan cost', f'={SR}!C10', USD, F['rec']['cost'], 'Scn_Recommended!C10')
qrow('Plan cost per slot-equivalent', f'={SR}!C10/{SR}!X{ST}', USD, QA['cost_per_slot_all'])
qrow('Families moved inside 14 days a year', f'={SR}!K8', INT, F['rec']['moved'], 'Scn_Recommended!K8')
qrow('Cost per family moved inside 14 days', f'={SR}!C10/{SR}!K8', USD, QA['cost_per_moved'])

qhead("Q4. Where Clinic 12's (Developmental Pediatrics) patients go, and whether our clinics could absorb them")
qrow('FY26 new-patient appointments', '=Measure!B61', INT, F['closing']['n26'], 'Measure!B61')
qrow('FY26 return visits', '=Measure!B67', INT, F['closing']['ret26'], 'Measure!B67')
qrow('Families waiting for a first visit at any time', '=Measure!B66', INT, F['closing']['queue'], 'Measure!B66')
qrow('Share within 14 days, FY26', '=Measure!B63', PCT, F['closing']['p26'], 'Measure!B63')
qrow('Median wait (days)', f'=Clinic_Data!M{dpr}', '0', F['closing']['med26'], 'Clinic_Data!M')
qrow('FY26 new patients on Medicaid', f'=Clinic_Data!AE{dpr}', INT, QA['dp_medicaid'],
     'Clinic_Data!AE (payer_type = Medicaid in appointments.csv)')
qrow('...share of its new patients', f'=C{r - 1}/Measure!B61', PCT, QA['dp_medicaid_share'])
qrow('Exam rooms freed on July 1, 2027', f'=Clinic_Data!Q{dpr}', '0', QA['dp_rooms'], 'Clinic_Data!Q')
qrow('Behavioral Health exam-room use, FY26 (%)', f'=Clinic_Data!R{cd("C28")}', DEC1, t3['C28']['util26'], 'Rooms full: no APP')
qrow('Neurology exam-room use, Jan-Jun 2026 (%)', f'=Clinic_Data!S{cd("C18")}', DEC1, t3['C18']['util26_h2'], 'Borderline')
qrow('Share of referrals redirected to our clinics (test)', '=Sensitivity!E12', PCT0, F['redirect']['share'], 'Sensitivity!E12')
qrow('Redirected referrals a year', '=Sensitivity!E13', INT, F['redirect']['referrals'], 'Sensitivity!E13')
qrow('Projected measure, no redirect', '=Sensitivity!E14', PCT, F['rec']['measure'], 'Sensitivity!E14')
qrow('Projected measure if redirected with no added capacity', '=Sensitivity!E15', PCT, F['redirect']['measure'], 'Sensitivity!E15')
qrow('Evening/weekend sessions needed to serve them', '=ROUNDUP(Sensitivity!E13/Ses_Slots,0)', '0', QA['redirect_sessions'])
qrow('...cost a year', f'=C{r - 1}*Ses_Cost', USD, QA['redirect_sessions_cost'])
qrow('Or one APP (2,200 slots) if a room is found', '=APP_Cost', USD, QA['redirect_app_cost'], 'Inputs')
qrow('Left unallocated in the plan', '=Spend!B14', USD, F['budget']['revised'] - F['rec']['cost'], 'Spend!B14')

qhead('Q5. When results show, and what we track each month')
for j_, g in enumerate(F['glide']):
    col_ = 'CDEFGH'[j_]
    qrow(f"Target, {g['quarter']}", f'=Glide_Path!{col_}21', PCT, g['proj_p'], f'Glide_Path!{col_}21')
    qrow(f"Same quarter of FY26, {g['quarter']}", f'=Glide_Path!{col_}18', PCT, g['base_p'], f'Glide_Path!{col_}18')
qrow('FY27 projection (partial year)', '=Glide_Path!C24', PCT, F['fy27_proj'], 'Glide_Path!C24')
qrow('FY28 projection (first full year)', '=Glide_Path!C25', PCT, F['fy28_proj'], 'Glide_Path!C25')
qrow('APP new-patient visits a month at full template', '=APP_Slots/12', INT, F['params']['app_slots'] / 12, 'Inputs')
qrow('Session new-patient slots a month', '=Ses_Slots/12', INT, F['params']['ses_slots'] / 12, 'Inputs')
qrow('Waitlist refill target', '=WL_Refill', PCT0, F['params']['wl_refill'], 'Inputs')
qrow('New-patient no-show rate, FY26 (open clinics)', '=Measure!G54', PCT, F['sys']['ns26'] / F['sys']['n26'], 'Measure!G54')
qrow('...target', '=Measure!G57', PCT, F['sys']['ns26'] / F['sys']['n26'] * (1 - F['params']['wl_noshow']), 'Measure!G57')
qrow('BH eConsults a month', f'={SR}!K9/12', INT, F['rec']['diverted'] / 12, 'Scn_Recommended!K9 / 12')
qrow('Specialty & therapy within 14 days, FY26 (open clinics)', '=Measure!B71', PCT, F['sp26_lfl'], 'Measure!B71')
qrow('...with the plan', f'={SR}!K12', PCT, F['rec']['seg_after']['Specialty & therapy'], 'Scn_Recommended!K12')
_plan = F['rec']['plan']
_funded = set(_plan['apps']) | set(_plan['sessions']) | {c['cid'] for c in CL if c['specialty'] in _plan['econsult']
                                                         and c['cid'] not in F['closed']}
_rows = {x['cid']: x for x in F['rec']['rows']}
qrow('Funded clinics', f'={SR}!R11', '0', len(_funded), 'Scn_Recommended!R11')
qrow('Families waiting > 14 days in funded clinics, FY26', f'={SR}!R12', INT,
     sum(c['n26'] - c['w26'] for c in CL if c['cid'] in _funded), 'Scn_Recommended!R12')
qrow('...with the plan', f'={SR}!R13', INT, sum(_rows[k]['Np'] - _rows[k]['Wnew'] for k in _funded), 'Scn_Recommended!R13')
qrow('Primary care within 14 days, FY26 (guardrail)', '=Measure!H11', PCT, F['segments']['Primary care']['2026']['p'], 'Measure!H11')
qrow('Urgent care within 14 days, FY26 (guardrail)', '=Measure!H12', PCT, F['segments']['Urgent care']['2026']['p'], 'Measure!H12')
qrow('Clinic-cancellation rate, FY26 (open clinics; guardrail)', '=Measure!G56', PCT, F['sys']['cc26'] / F['sys']['n26'], 'Measure!G56')

qhead('Q6. What happens if we do nothing')
qrow('FY26 measure (do nothing: FY27 stays at this level on FY26 demand)', '=Measure!D7', PCT, F['fy26']['p'], 'Measure!D7')
qrow('FY26, clinics open in FY28 (do nothing: FY28 level)', '=Measure!D8', PCT, F['lfl']['p'], 'Measure!D8')
qrow('Lift from the closure alone (pts)', '=Measure!E8', '+0.0;-0.0', (round(F['lfl']['p'], 3) - round(F['fy26']['p'], 3)) * 100, 'Measure!E8')
qrow('With the plan', f'={SR}!K6', PCT, F['rec']['measure'], 'Scn_Recommended!K6')
qrow('Families waiting > 14 days a year, open clinics, do nothing', '=Measure!B8-Measure!C8', INT, QA['long_lfl'], 'Measure!B8 - C8')
qrow('...with the plan', f'={SR}!P{ST}-{SR}!AE{ST}', INT, QA['long_plan'], 'Scn_Recommended!P - AE')
qrow('...fewer families waiting > 14 days', f'=C{r - 2}-C{r - 1}', INT, QA['long_saved'])
qrow('...of which BH referrals answered by eConsult (would have waited)', f'=({SR}!E{ST}-{SR}!P{ST})-({SR}!F{ST}-{SR}!Q{ST})', INT,
     QA['ec_long_diverted'], 'Diverted referrals minus those seen within 14 days')
qrow('Specialty & therapy waiting > 14 days, do nothing (open clinics)', '=1-Measure!B71', PCT, QA['sp_wait_lfl'], '1 - Measure!B71')
qrow('Primary + urgent care within 14 days, FY26', '=(Measure!G11+Measure!G12)/(Measure!F11+Measure!F12)', PCT, QA['pu_rate26'],
     'Measure rows 11-12')
qrow('Points lost per percentage point of requests moving to specialty care', f'=C{r - 1}-Measure!H13', '0.0', QA['pts_per_mix_point'],
     'Primary/urgent rate minus specialty rate')
qrow('FY26 shift in specialty share of requests (pts)', '=(Measure!I13-Measure!E13)*100', DEC1, QA['sp_share_shift'], 'Measure!E13, I13')
qrow('FY26 mix-shift effect on the measure (pts)', '=Why_It_Fell!C52', '+0.0;-0.0',
     F['fy26']['p'] * 100 - F['mix_adjusted']['fy26_at_fy25_mix'] * 100, 'Why_It_Fell!C52')
qrow('Plan cost not spent if we do nothing (a year)', f'={SR}!C10', USD, F['rec']['cost'], 'Scn_Recommended!C10')
widths(ws, {'A': 34, 'B': 30, 'C': 18, 'D': 18, 'E': 18, 'F': 30})
ws.freeze_panes = 'A5'
json.dump({k: v for k, v in EXP.items() if v is not None}, open(f'{ROOT}/work/board_qa_expect.json', 'w'), indent=0)

# README link fix: Sensitivity Ceiling=80% row is row 6 -> low case B6, high case D6
wsr = wb['README']
for row in wsr.iter_rows(min_row=1, max_row=60, min_col=2, max_col=2):
    for c in row:
        if isinstance(c.value, str) and 'Sensitivity!B7' in c.value:
            c.value = '=TEXT(Sensitivity!B6,"0.0%")&" / "&TEXT(Sensitivity!D6,"0.0%")'

order = ['README', 'Board_QA', 'Inputs', 'Clinic_Data', 'Measure', 'Why_It_Fell', 'Monthly', 'Data_Checks', 'Survey', 'Options',
         'Scn_Recommended', 'Scn_Fallback', 'Scn_WithCentral', 'Scn_APPHeavy', 'Scn_OriginalBudget', 'Compare', 'Sensitivity',
         'Glide_Path', 'Spend']
wb._sheets = [wb[s] for s in order]
for s in ['Scn_Recommended']:
    wb[s].sheet_properties.tabColor = TEAL
for s in ['README', 'Inputs']:
    wb[s].sheet_properties.tabColor = NAVY
wb.calculation.fullCalcOnLoad = True
wb.save(OUT)
print('saved', OUT)
