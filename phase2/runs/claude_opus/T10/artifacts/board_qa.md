# Board chair's questions: answers from the access model

Operations Analyst, Ambulatory Clinics. December 4, 2026; reflects the CFO update (budget cut to $1,920,000; Developmental Pediatrics closes July 1, 2027). MADE-UP DATA FOR A TEST.

Every figure below is a formula on the **Board_QA** sheet of `access_model.xlsx` and matches the board packet. "Within 14 days" is the board measure: appointment date minus request date of 14 days or less, for every scheduled new-patient appointment, counted by the fiscal year of the request.

## 1. What share of new patients got an appointment within 14 days in FY26, compared with FY25? How much of the change is real?

**56.8% in FY26 (48,872 of 86,036 new-patient appointments), down from 61.3% in FY25: a 4.5-point drop. None of it is clinics getting slower.** Had FY26 kept FY25's mix of clinics, the measure would have risen to 63.5%. Clinic performance added 2.2 points: 35 of 40 clinics improved, 20 significantly, and none got significantly worse. The shift of new-patient demand to specialty care took away 6.7 points. Specialty care went from 56.5% to 67.3% of requests and has the longest waits.

The drop is real for families, though: 37,164 new patients waited more than 14 days in FY26, 3,557 more than the 33,607 in FY25.

Two cautions on the number itself:
- Measuring by appointment date instead of request date would wrongly show a 7.2-point drop.
- All eight primary and urgent care sites lost volume in the same month (July 2025). If billing shows part of that was a data-feed gap, part of the drop is an artifact. We will know by January 29, 2027.

*Model:* Board_QA (Q1); Measure rows 6-8; Why_It_Fell bridge (C49:C54).

## 2. Which three clinics need help most, and why those?

**Behavioral Health, Neurology and Gastroenterology.** Among the clinics that stay open, they have the most new patients waiting more than 14 days: 3,146, 3,056 and 2,262. Together that is 8,464, or 22.8% of all long waits. Their median waits are long (56, 40 and 29 days). They also took on the most new demand: their new-patient requests grew by 1,230, 1,389 and 1,006 (50.3%, 54.7% and 44.8%), more than any other clinic. Together that is 3,625 (40.9%) of the 8,862 extra specialty requests in FY26.

The plan puts $646,000 (34.0% of its money) into these three:
- **Neurology:** an APP plus an evening/weekend session. Projected share within 14 days goes from 22.2% to 76.0%.
- **Gastroenterology:** an APP. 30.4% to 80.0%.
- **Behavioral Health:** its rooms are full (91.3% used), so instead of an APP it gets two evening/weekend sessions and an eConsult. 14.4% to 50.7%.

Two clinics that are not on the list:
- Developmental Pediatrics would rank fourth (1,965 waiting) and has the worst rate (9.9%). It closes July 1, 2027, so it needs a transition plan, not new capacity.
- Genetics has the longest wait of any open clinic (median 69 days) but far fewer families (821). It gets a session.

*Model:* Board_QA (Q2); Clinic_Data; Scn_Recommended.

## 3. How many extra new-patient appointments does the plan create, and at what cost per appointment?

**15,600 new appointment slots a year, at $107 each.** That is 6,600 from three APPs ($84 per slot) and 9,000 from 18 evening/weekend sessions ($124 per slot).

Two other parts of the plan add capacity without new appointments:
- The waitlist tool recovers 2,416 slots from refilled cancellations and avoided no-shows, at $58 each.
- The eConsult answers 441 referrals without a visit, at $204 each.

In all, that is 18,457 slots of capacity for $1,901,000, or $103 each.

Not every added slot shortens a wait. The model assumes three in four reach a family who would otherwise wait, and caps any clinic at 80%. So the plan moves 12,810 families inside 14 days, at $148 per family.

*Model:* Board_QA (Q3); Scn_Recommended columns S-X and cells W5:W10.

## 4. Where will Clinic 12's patients go, and can those clinics absorb them?

**That is not decided yet. It is the board's fourth decision, due February 15, 2027.**

How much care moves:
- Developmental Pediatrics had 2,181 new-patient appointments and 4,807 return visits in FY26.
- About 743 families are waiting for a first visit at any time.
- Half its new patients (1,106, 50.7%) are on Medicaid, so whoever takes them must accept Medicaid.

The plan assumes they go to providers outside our system. Our own clinics most likely to receive them could not absorb them without new capacity:
- Behavioral Health's rooms are full (91.3%), and it sees only 14.4% of new patients within 14 days.
- Neurology sees 22.2% within 14 days, and its rooms ran at 90.0% in Jan-Jun 2026.

If half the referrals (1,091 a year) came to us with no added capacity, the projection would fall from 73.6% to 72.7%. Serving them would take three more evening/weekend sessions ($186,000) or one APP ($185,000). The APP could use the three exam rooms the closure frees. The plan has only $19,000 unallocated, so this would need new money or a trade-off.

*Model:* Board_QA (Q4); Measure rows 60-71; Sensitivity rows 11-16.

## 5. When will we see results, and what will we track each month?

**First movement in January-March 2027, most of the gain by April-June 2027, and the full effect from July 1, 2027.**

Quarterly targets for the board measure:
- **FY27:** 59.6% in Jan-Mar 2027 (vs. 57.2% a year earlier) and 69.1% in Apr-Jun 2027 (vs. 57.7%), once most of the plan is live.
- **FY28:** 73.8%, 72.7%, 73.9% and 74.0%. October-December always runs lower.
- **Full years:** FY27 projects to 60.4% and FY28 to 73.6%, against 58.0% like-for-like.

The measure lags new capacity by a few weeks, because the first new slots go to families already waiting. The first quarterly report is due by May 15, 2027.

Each month we will track:
- **Outcomes:** the board measure with its like-for-like and fixed-mix versions; specialty & therapy within 14 days (41.6% now, 65.0% target); families waiting more than 14 days in the 14 funded clinics (21,017 a year now, 8,358 target).
- **Delivery:** new-patient visits per APP (183 a month at full template); session slots booked (about 42 per session); waitlist refills (at least 40%); new-patient no-shows (8.6% now, 7.3% target); BH eConsults (about 37 a month).
- **Guardrails:** primary care (86.8%) and urgent care (95.2%) within 14 days, return-visit waits, and clinic cancellations (4.7%).
- **Closure:** weekly from March, the Developmental Pediatrics handoffs.

*Model:* Board_QA (Q5); Glide_Path; rollout_plan.docx section 4.

## 6. What happens if we do nothing?

**Families keep waiting, and the headline flatters us.** On FY26 demand, the measure stays at about 56.8% in FY27. It then rises to 58.0% in FY28 only because Developmental Pediatrics closes; no family is seen any sooner.

In the clinics that stay open, 35,199 new patients a year would still wait more than 14 days. With the plan it would be 22,011: 12,810 families moved inside 14 days, plus 378 BH referrals answered by eConsult. Without the plan, 58.4% of specialty and therapy patients keep waiting more than two weeks.

If demand keeps moving to specialty care, the measure falls further. Each percentage point of requests that shifts from primary or urgent care (90.4% within 14 days) to specialty care costs about 0.5 points, and more if it lands in the slowest clinics. FY26's 10.8-point shift cost 6.7 points.

Doing nothing saves $1,901,000 a year. The Developmental Pediatrics transition work is needed either way.

*Model:* Board_QA (Q6); Measure row 8; Scn_Recommended; Why_It_Fell.
