"""Write changes.md: what changed in revision 2 (CFO update), generated from the same facts as the deliverables."""
import os
import re
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from display import D, F, NM, SES2, SES1, DROPPED_SES, pct, dpts, usd  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(ROOT, 'changes.md')
V1 = F['v1']


def run(args):
    return subprocess.run([sys.executable] + args, cwd=ROOT, capture_output=True, text=True).stdout


vx = run(['work/verify_xlsx.py', '.'])
m = re.search(r'checks: (\d+)\s+FAILURES: (\d+)', vx)
n_checks, n_fail = m.group(1), m.group(2)
QA_FILE = os.path.join(ROOT, 'board_qa.md')
extra = ['board_qa.md'] if os.path.exists(QA_FILE) else []
vc = run(['work/verify_consistency.py', '.', 'access_model.xlsx', 'board_deck.pptx', 'board_memo.docx', 'rollout_plan.docx'] + extra)
import json as _json  # noqa: E402
_qa_exp = os.path.join(ROOT, 'work', 'board_qa_expect.json')
n_qa_cells = len(_json.load(open(_qa_exp))) if os.path.exists(_qa_exp) else 0
n_nums = re.search(r'numbers checked: (\d+)', vc).group(1)
n_miss = re.search(r'not found in workbook: (\d+)', vc).group(1)

v1_ses = V1['plan']['sessions']
v1_ses2 = sorted([NM[k] for k, v in v1_ses.items() if v == 2])
dropped = ', '.join(f"{k} ({v})" for k, v in sorted(DROPPED_SES.items(), key=lambda kv: (-kv[1], kv[0])))
bridge_closure = dpts(F['scenarios'][4]['measure'], V1['measure'])
v1g = [pct(x) for x in V1['glide']]

L = []
w = L.append
w('# Changes in this revision of the board packet')
w('')
w('Revised December 4, 2026 for the CFO update. MADE-UP DATA FOR A TEST. Same file names as before; the previous version is archived in '
  '`work/archive_v1/`.')
w('')
w('## What prompted the revision')
w('')
w(f"1. **Budget cut:** the FY27 access improvement budget is cut by {D['cut_pct']}, from {D['budget_orig']} to {D['budget']}.")
w(f"2. **Clinic closure:** Clinic 12, {D['dp']}, closes on July 1, 2027.")
w('')
w('## How I read the update (please confirm)')
w('')
w('- "July 1" means **July 1, 2027**, the start of FY28. The clinic keeps operating, as today, through June 30, 2027.')
w(f"- The reduced {D['budget']} caps the plan's 12-month run-rate cost, exactly as the {D['budget_orig']} did.")
w(f"- The plan invests nothing in a clinic that is closing. Its two evening/weekend sessions are removed.")
w(f"- Base case: {D['dp']}' referrals go to providers **outside** our system. The model also tests the case where "
  f"{D['redirect_share']} of them come to our own clinics instead.")
w('- The FY25-FY26 analysis of why the measure fell is unchanged. The closure does not change what happened in FY26.')
w('')
w('## The most important new point: the closure flatters the measure')
w('')
w(f"{D['dp']} sees only {D['dp_p']} of new patients within 14 days, the slowest of any clinic. Taking its {D['dp_n']} FY26 "
  f"new-patient appointments out of the measure lifts FY26 from {D['fy26']} to **{D['lfl']}** ({D['closure_pts']} points), although "
  f"no family is seen any sooner. Those families still need care elsewhere; about {D['dp_queue']} are waiting for a first visit at "
  f"any time, plus {D['dp_ret']} return visits a year.")
w('')
w(f"So the plan is now judged against **{D['lfl']} like-for-like** (the clinics that stay open), not the {D['fy26']} reported. The "
  f"workbook, deck, memo and rollout plan all show both numbers and say which is which.")
w('')
w('## Plan and results: before and after')
w('')
w('| Item | Before (Dec 4 version) | Now (revised) | Why it changed |')
w('|---|---|---|---|')
w(f"| Budget | {D['budget_orig']} | {D['budget']} | CFO cut of {D['cut_pct']} |")
w(f"| Plan cost (12-month run-rate) | {D['v1_cost']} | {D['cost']} | Re-optimised within the reduced budget |")
w(f"| Left unallocated | {usd(V1['budget'] - V1['cost'])} | {D['unalloc']} | Sessions come in $62,000 units |")
w(f"| Waitlist auto-fill + reminders | Funded | Funded | Still among the cheapest per family moved |")
w(f"| APPs | {V1['n_apps']} (Neurology, Gastroenterology, Dermatology) | {D['n_apps']} (same clinics) | Still the cheapest per family where waits are long |")
w(f"| Evening/weekend sessions | {D['v1_n_ses']} in {D['v1_n_ses_clin']} clinics | {D['n_ses']} in {D['n_ses_clin']} clinics | "
  f"Removed: {dropped}. Shortest-wait clinics went first; {D['dp']} because it closes |")
w(f"| Behavioral Health eConsult | Funded | Funded | Unchanged |")
w(f"| Central scheduling team | Not funded | Not funded | Unchanged; least access per dollar |")
w(f"| Baseline for judging the plan | {D['fy26']} (FY26, all 40 clinics) | {D['lfl']} (FY26, 39 clinics that stay open) | Like-for-like after the closure |")
w(f"| Projected measure, full run-rate | {D['v1_proj']} | {D['proj']} | Budget cut, partly offset by the closure (see bridge below) |")
w(f"| Planning range (Eff 50% to 100%) | {D['v1_low']}-{D['v1_high']} | {D['low']}-{D['high']} | Same assumptions, smaller plan |")
w(f"| Families moved inside 14 days a year | {D['v1_moved']} | {D['moved']} | Fewer sessions |")
w(f"| Specialty & therapy within 14 days | {D['sp26']} to {D['v1_sp_after']} | {D['sp26_lfl']} to {D['sp_after']} (like-for-like) | Fewer sessions; closing clinic excluded |")
w(f"| FY27 projection (partial year) | {D['v1_fy27']} | {D['fy27p']} | Fewer sessions from February |")
w(f"| FY28 projection (first full year) | {D['v1_fy28']} | {D['fy28p']} | Same as the run-rate |")
w(f"| Quarterly targets, FY27 Q3 to FY28 Q4 | {', '.join(v1g)} | {', '.join(D['g'])} | FY28 quarters now exclude the closed clinic |")
w(f"| FY27 in-year spend | {D['v1_spend27']} | {D['spend27']} | Smaller plan, same go-live dates |")
w(f"| Unspent FY27 balance to carry into FY28 | {usd(V1['budget'] - V1['spend27'])} | {D['unspent27']} | Reduced budget minus FY27 spend |")
w(f"| Neurology fallback (no exam room) | {D['v1_fb']} | {D['fb']} | Same swap, smaller plan |")
w(f"| Central-scheduling alternative | {D['v1_cs']} (constructed swap) | {D['cs_alt']} (best plan that includes it) | Now optimised, a fairer test |")
w(f"| APP-only alternative | 12 APPs, {D['v1_ah']} | {D['ah_n']} APPs, {D['ah']} | Fewer APPs fit the budget |")
w(f"| What the uncut budget would buy (new) | - | {D['orig']} | Shows the cut costs {D['cut_cost_pts']} points |")
w(f"| Closure risk: half its referrals come to our clinics (new) | - | {D['redirect']} | {D['redirect_n']} extra referrals a year with no added capacity |")
w('')
w(f"**Bridge from the first version:** {D['v1_proj']} (all 40 clinics, {D['v1_cost']}). Applying the closure with the same "
  f"{D['budget_orig']}, re-optimised, gives {D['orig']} (+{bridge_closure:.1f} points: the {D['closure_pts']}-point mechanical lift "
  f"plus redeploying the two {D['dp']} sessions). Applying the cut to {D['budget']} gives **{D['proj']}** "
  f"({chr(8722)}{D['cut_cost_pts']} points).")
w('')
w(f"**Sessions now:** 2 a week in {', '.join(SES2)}; 1 a week in {', '.join(SES1)}. "
  f"Wave 1 (Feb 1, 2027): {', '.join(D['wave1'])} ({D['n_w1']} sessions). Wave 2 (Mar 1, 2027): {', '.join(D['wave2'])} ({D['n_w2']} sessions).")
w('')
w('## New decision for the board')
w('')
w(f"4. Agree by **February 15, 2027** where {D['dp']}' families will be seen. If some referrals will come to our own Behavioral "
  f"Health or Neurology clinics, the model must be re-run and capacity added before July 1, 2027. The other three decisions stand, with "
  f"new figures: approve the {D['cost']} plan; carry the unspent FY27 balance ({D['unspent27']}) into FY28; report like-for-like and "
  f"fixed-mix measures beside the board measure.")
w('')
w('## What changed in each deliverable')
w('')
w('**access_model.xlsx**')
w(f"- Inputs: the original budget and the {D['cut_pct']} cut are now inputs; the budget ({D['budget']}) is a formula.")
w('- Clinic_Data: new columns AB (open in FY28? Developmental Pediatrics = No), AC (FY26 mean wait) and AD (FY26 return visits).')
w('- Monthly: new columns for Developmental Pediatrics.')
w('- Measure: like-for-like baseline and closure lift (row 8); open-clinic quarterly columns; open-clinic cancellation and no-show '
  'rates; closing-clinic block (rows 60-72).')
w('- Data_Checks: new issue 2, "Closing the slowest clinic lifts the headline".')
w('- Options: open clinics only; gains measured against the like-for-like baseline.')
w('- Scn_ sheets: the closing clinic gets no demand and no options, and the rule check flags any option placed there. Results show '
  'the like-for-like baseline, plus the reported FY26 and the change against it (W11:W13).')
w('- Scenarios: Scn_WithCentral is now the best plan that includes central scheduling. New Scn_OriginalBudget is a reference '
  'scenario; it is over the reduced budget by design.')
w('- Other sheets:')
w('  - Compare: both baselines plus five scenarios.')
w('  - Sensitivity: new closure-redirect block (rows 11-16).')
w('  - Glide_Path: FY28 quarters use the 39 open clinics.')
w('  - Spend: carry-forward based on the reduced budget.')
w('  - README: revision note and new key results.')
w('')
w('**board_deck.pptx** (still 10 slides)')
w('- Slides 3-5 are unchanged; they cover FY25-FY26 history.')
w('- Slide 1: CFO-update banner; recommendation card revised.')
w('- Slide 2: new "CFO update" row; recommendation, expected result and decisions revised.')
w('- Slide 6: Developmental Pediatrics marked as closing.')
w('- Slide 7: new row on the closure lifting the measure; the two data-quality rows merged.')
w('- Slide 8: rules and the central-scheduling comparison updated.')
w('- Slide 9: new plan table, like-for-like headline and new alternatives.')
w('- Slide 10: revised targets, closure milestones and a fourth decision.')
w('')
w('**board_memo.docx** (still 2 pages)')
w('- New "What changed" paragraph; bottom line now against the like-for-like baseline.')
w('- Closure added as the first "could mislead" point.')
w('- Revised plan table, "Why this mix" and impact; closure risk added.')
w('- Fourth decision added.')
w('')
w('**rollout_plan.docx**')
w('- CFO-update note; targets now against the like-for-like baseline.')
w('- New closure workstream:')
w('  - Agree receiving providers by Feb 15, 2027.')
w('  - Redirect referrals and stop booking past June 30 from Apr 1, 2027.')
w('  - Hand off every waiting family and established patient by June 30.')
w('  - Plan the three freed exam rooms.')
w('- New closure-transition owner and transition measure.')
w('- Two new triggers and two new risks.')
w('- Session reallocation order is now Otolaryngology, then Cardiology (the clinics that lost sessions).')
w('- New data rule for like-for-like comparison.')
w('')
w('## What did not change')
w('')
w('- The diagnosis and every FY25-FY26 number:')
w(f"  - The measure: {D['fy25']} to {D['fy26']}.")
w(f"  - The bridge: clinic performance {D['perf']} points, mix shift {D['mix']}.")
w('  - The data checks.')
w('- Option costs and effects, and the planning assumptions:')
w('  - 75% of added slots reach a long-waiting family.')
w('  - No clinic is projected above 80% within 14 days.')
w('  - At most 2 sessions per clinic.')
w('  - The room and NP/PA rules.')
w('- The Neurology room condition, the go-live dates, and the July 1, 2027 full run-rate date.')
w('')
w('## Option to review in August 2027')
w('')
w("Developmental Pediatrics frees three exam rooms on July 1, 2027. If Behavioral Health, whose rooms are full, could use them, "
  "it would become eligible for an APP, which the model prefers to its two evening sessions. This depends on where the rooms are, so "
  "it is not in the recommended plan. Facilities will cost it for the August 2027 review.")
w('')
if extra:
    w("## Addendum: board chair's questions")
    w('')
    w("- New file `board_qa.md` answers the board chair's six questions from the model.")
    w(f"- New sheet `Board_QA` in `access_model.xlsx` holds every figure the answers quote, each as a formula ({n_qa_cells} cells, all "
      f"checked).")
    w('- New column `Clinic_Data!AE` holds FY26 new patients on Medicaid by clinic, counted from appointments.csv. The answers use it '
      'for Developmental Pediatrics.')
    w('- The plan, the scenarios and every number in the deck, memo and rollout plan are unchanged.')
    w('')
w('## Checks run on this revision')
w('')
w(f"- Workbook formulas vs. an independent Python model: {n_checks} checks, {n_fail} differences (`work/verify_xlsx.py`).")
w(f"- Numbers quoted in the deck, memo, rollout plan{' and board_qa.md' if extra else ''} traced to the workbook: {n_nums} "
  f"checked, {n_miss} missing (`work/verify_consistency.py`).")
w('- Version-1 figures left behind in the revised documents: none (`work/scan_stale.py`). The only match, 73.9%, is a genuine '
  'revision-2 value (the FY28 Q3 target).')
w('- PowerPoint, Word and LibreOffice were not available in the sandbox, so layout was checked with font metrics and wireframe '
  'renders. Please open the files once to confirm.')
open(OUT, 'w').write('\n'.join(L) + '\n')
print('saved', OUT, 'checks', n_checks, n_fail, 'numbers', n_nums, n_miss)
