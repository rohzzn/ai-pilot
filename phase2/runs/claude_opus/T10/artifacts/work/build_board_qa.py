"""Write board_qa.md: answers to the board chair's six questions, from the same facts as the packet.
Every figure quoted here is also a formula on the Board_QA sheet of access_model.xlsx."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from display import D, F, pct, num, usd  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(ROOT, 'board_qa.md')
QA = F['qa']
T3 = {t['cid']: t for t in QA['top3']}
BH, NE, GI = T3['C28'], T3['C18'], T3['C14']
G = F['glide']
gen = next(c for c in F['clinic_rows'] if c['cid'] == 'C30')
WORDS = {1: 'one', 2: 'two', 3: 'three', 4: 'four', 5: 'five', 6: 'six'}


def g(i):
    return pct(G[i]['proj_p'])


def gb(i):
    return pct(G[i]['base_p'])


L = []
w = L.append
w("# Board chair's questions: answers from the access model")
w('')
w(f"Operations Analyst, Ambulatory Clinics. December 4, 2026; reflects the CFO update (budget cut to {D['budget']}; "
  f"{D['dp']} closes July 1, 2027). MADE-UP DATA FOR A TEST.")
w('')
w('Every figure below is a formula on the **Board_QA** sheet of `access_model.xlsx` and matches the board packet. '
  '"Within 14 days" is the board measure: appointment date minus request date of 14 days or less, for every scheduled new-patient '
  'appointment, counted by the fiscal year of the request.')
w('')

# ---------------------------------------------------------------- Q1
w('## 1. What share of new patients got an appointment within 14 days in FY26, compared with FY25? How much of the change is real?')
w('')
w(f"**{D['fy26']} in FY26 ({D['fy26_w']} of {D['fy26_n']} new-patient appointments), down from {D['fy25']} in FY25: a {D['drop']}-point "
  f"drop. None of it is clinics getting slower.** Had FY26 kept FY25's mix of clinics, the measure would have risen to {D['at25mix']}. "
  f"Clinic performance added {D['perf'].lstrip('+')} points: {D['impr']} of {D['n_clin']} clinics improved, {D['impr_sig']} "
  f"significantly, and none got significantly worse. The shift of new-patient demand to specialty care took away {D['mix_abs']} points. "
  f"Specialty care went from {D['sp_share25']} to {D['sp_share26']} of requests and has the longest waits.")
w('')
w(f"The drop is real for families, though: {num(QA['long26'])} new patients waited more than 14 days in FY26, "
  f"{num(QA['long_chg'])} more than the {num(QA['long25'])} in FY25.")
w('')
w('Two cautions on the number itself:')
w(f"- Measuring by appointment date instead of request date would wrongly show a {D['apptfy_drop'].lstrip(chr(8722))}-point drop.")
w('- All eight primary and urgent care sites lost volume in the same month (July 2025). If billing shows part of that was a '
  'data-feed gap, part of the drop is an artifact. We will know by January 29, 2027.')
w('')
w('*Model:* Board_QA (Q1); Measure rows 6-8; Why_It_Fell bridge (C49:C54).')
w('')

# ---------------------------------------------------------------- Q2
w('## 2. Which three clinics need help most, and why those?')
w('')
w(f"**Behavioral Health, Neurology and Gastroenterology.** Among the clinics that stay open, they have the most new patients waiting more "
  f"than 14 days: {num(BH['long26'])}, {num(NE['long26'])} and {num(GI['long26'])}. Together that is {num(QA['top3_long'])}, or "
  f"{pct(QA['top3_long_share'])} of all long waits. Their median waits are long ({BH['med26']:.0f}, {NE['med26']:.0f} and "
  f"{GI['med26']:.0f} days). They also took on the most new demand: their new-patient requests grew by {num(BH['growth'])}, "
  f"{num(NE['growth'])} and {num(GI['growth'])} ({BH['growth_pct'] * 100:.1f}%, {NE['growth_pct'] * 100:.1f}% and "
  f"{GI['growth_pct'] * 100:.1f}%), more than any other clinic. Together that is {num(QA['top3_growth'])} "
  f"({pct(QA['top3_growth_share'])}) of the {D['sp_dn'].lstrip('+')} extra specialty requests in FY26.")
w('')
w(f"The plan puts {usd(QA['top3_spend'])} ({pct(QA['top3_spend_share'])} of its money) into these three:")
w(f"- **Neurology:** an APP plus an evening/weekend session. Projected share within 14 days goes from {pct(NE['p26'])} to "
  f"{pct(NE['p_after'])}.")
w(f"- **Gastroenterology:** an APP. {pct(GI['p26'])} to {pct(GI['p_after'])}.")
w(f"- **Behavioral Health:** its rooms are full ({BH['util26']:.1f}% used), so instead of an APP it gets two evening/weekend sessions "
  f"and an eConsult. {pct(BH['p26'])} to {pct(BH['p_after'])}.")
w('')
w('Two clinics that are not on the list:')
w(f"- {D['dp']} would rank fourth ({D['dp_long']} waiting) and has the worst rate ({D['dp_p']}). It closes July 1, 2027, so it "
  f"needs a transition plan, not new capacity.")
w(f"- Genetics has the longest wait of any open clinic (median {gen['med26']:.0f} days) but far fewer families "
  f"({num(gen['long26'])}). It gets a session.")
w('')
w('*Model:* Board_QA (Q2); Clinic_Data; Scn_Recommended.')
w('')

# ---------------------------------------------------------------- Q3
w('## 3. How many extra new-patient appointments does the plan create, and at what cost per appointment?')
w('')
w(f"**{num(QA['slots_new'])} new appointment slots a year, at {usd(QA['cost_per_new_slot'])} each.** That is "
  f"{num(QA['slots_app'])} from three APPs ({usd(QA['cost_per_app_slot'])} per slot) and {num(QA['slots_ses'])} from "
  f"{D['n_ses']} evening/weekend sessions ({usd(QA['cost_per_ses_slot'])} per slot).")
w('')
w(f"Two other parts of the plan add capacity without new appointments:")
w(f"- The waitlist tool recovers {num(QA['slots_wl'])} slots from refilled cancellations and avoided no-shows, at "
  f"{usd(QA['cost_per_wl_slot'])} each.")
w(f"- The eConsult answers {num(QA['slots_ec'])} referrals without a visit, at {usd(QA['cost_per_ec'])} each.")
w('')
w(f"In all, that is {num(QA['slots_total'])} slots of capacity for {D['cost']}, or {usd(QA['cost_per_slot_all'])} each.")
w('')
w(f"Not every added slot shortens a wait. The model assumes three in four reach a family who would otherwise wait, and caps any clinic "
  f"at 80%. So the plan moves {D['moved']} families inside 14 days, at {usd(QA['cost_per_moved'])} per family.")
w('')
w('*Model:* Board_QA (Q3); Scn_Recommended columns S-X and cells W5:W10.')
w('')

# ---------------------------------------------------------------- Q4
w("## 4. Where will Clinic 12's patients go, and can those clinics absorb them?")
w('')
w(f"**That is not decided yet. It is the board's fourth decision, due February 15, 2027.**")
w('')
w(f"How much care moves:")
w(f"- {D['dp']} had {D['dp_n']} new-patient appointments and {D['dp_ret']} return visits in FY26.")
w(f"- About {D['dp_queue']} families are waiting for a first visit at any time.")
w(f"- Half its new patients ({num(QA['dp_medicaid'])}, {pct(QA['dp_medicaid_share'])}) are on Medicaid, so whoever takes them must "
  f"accept Medicaid.")
w('')
w(f"The plan assumes they go to providers outside our system. Our own clinics most likely to receive them could not absorb them "
  f"without new capacity:")
w(f"- Behavioral Health's rooms are full ({BH['util26']:.1f}%), and it sees only {pct(BH['p26'])} of new patients within 14 days.")
w(f"- Neurology sees {pct(NE['p26'])} within 14 days, and its rooms ran at {NE['util26_h2']:.1f}% in Jan-Jun 2026.")
w('')
w(f"If half the referrals ({D['redirect_n']} a year) came to us with no added capacity, the projection would fall from {D['proj']} to "
  f"{D['redirect']}. Serving them would take {WORDS[QA['redirect_sessions']]} more evening/weekend sessions "
  f"({usd(QA['redirect_sessions_cost'])}) or one APP ({usd(QA['redirect_app_cost'])}). The APP could use the "
  f"{WORDS[QA['dp_rooms']]} exam rooms the closure frees. The plan has only {D['unalloc']} unallocated, so this would need new money "
  f"or a trade-off.")
w('')
w('*Model:* Board_QA (Q4); Measure rows 60-71; Sensitivity rows 11-16.')
w('')

# ---------------------------------------------------------------- Q5
w('## 5. When will we see results, and what will we track each month?')
w('')
w(f"**First movement in January-March 2027, most of the gain by April-June 2027, and the full effect from July 1, 2027.**")
w('')
w('Quarterly targets for the board measure:')
w(f"- **FY27:** {g(0)} in Jan-Mar 2027 (vs. {gb(0)} a year earlier) and {g(1)} in Apr-Jun 2027 (vs. {gb(1)}), once most of the "
  f"plan is live.")
w(f"- **FY28:** {g(2)}, {g(3)}, {g(4)} and {g(5)}. October-December always runs lower.")
w(f"- **Full years:** FY27 projects to {D['fy27p']} and FY28 to {D['fy28p']}, against {D['lfl']} like-for-like.")
w('')
w('The measure lags new capacity by a few weeks, because the first new slots go to families already waiting. The first quarterly report '
  'is due by May 15, 2027.')
w('')
w('Each month we will track:')
w(f"- **Outcomes:** the board measure with its like-for-like and fixed-mix versions; specialty & therapy within 14 days "
  f"({D['sp26_lfl']} now, {D['sp_after']} target); families waiting more than 14 days in the {D['n_funded']} funded clinics "
  f"({D['funded_long']} a year now, {D['funded_long_after']} target).")
w(f"- **Delivery:** new-patient visits per APP ({D['app_month']} a month at full template); session slots booked (about "
  f"{D['ses_month']} per session); waitlist refills (at least 40%); new-patient no-shows ({D['ns_rate']} now, {D['ns_target']} "
  f"target); BH eConsults (about {D['ec_month']} a month).")
w(f"- **Guardrails:** primary care ({D['pc26']}) and urgent care ({D['uc26']}) within 14 days, return-visit waits, and clinic "
  f"cancellations ({D['cc_rate']}).")
w(f"- **Closure:** weekly from March, the {D['dp']} handoffs.")
w('')
w('*Model:* Board_QA (Q5); Glide_Path; rollout_plan.docx section 4.')
w('')

# ---------------------------------------------------------------- Q6
w('## 6. What happens if we do nothing?')
w('')
w(f"**Families keep waiting, and the headline flatters us.** On FY26 demand, the measure stays at about {D['fy26']} in FY27. It then "
  f"rises to {D['lfl']} in FY28 only because {D['dp']} closes; no family is seen any sooner.")
w('')
w(f"In the clinics that stay open, {num(QA['long_lfl'])} new patients a year would still wait more than 14 days. With the plan it "
  f"would be {num(QA['long_plan'])}: {D['moved']} families moved inside 14 days, plus {num(QA['ec_long_diverted'])} BH referrals "
  f"answered by eConsult. Without the plan, {pct(QA['sp_wait_lfl'])} of specialty and therapy patients keep waiting more than two "
  f"weeks.")
w('')
w(f"If demand keeps moving to specialty care, the measure falls further. Each percentage point of requests that shifts from primary or "
  f"urgent care ({pct(QA['pu_rate26'])} within 14 days) to specialty care costs about {QA['pts_per_mix_point']:.1f} points, and more "
  f"if it lands in the slowest clinics. FY26's {QA['sp_share_shift']:.1f}-point shift cost {D['mix_abs']} points.")
w('')
w(f"Doing nothing saves {D['cost']} a year. The {D['dp']} transition work is needed either way.")
w('')
w('*Model:* Board_QA (Q6); Measure row 8; Scn_Recommended; Why_It_Fell.')

open(OUT, 'w').write('\n'.join(L) + '\n')
print('saved', OUT, 'words', sum(len(x.split()) for x in L))
