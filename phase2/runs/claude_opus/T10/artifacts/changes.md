# Changes in this revision of the board packet

Revised December 4, 2026 for the CFO update. MADE-UP DATA FOR A TEST. Same file names as before; the previous version is archived in `work/archive_v1/`.

## What prompted the revision

1. **Budget cut:** the FY27 access improvement budget is cut by 20%, from $2,400,000 to $1,920,000.
2. **Clinic closure:** Clinic 12, Developmental Pediatrics, closes on July 1, 2027.

## How I read the update (please confirm)

- "July 1" means **July 1, 2027**, the start of FY28. The clinic keeps operating, as today, through June 30, 2027.
- The reduced $1,920,000 caps the plan's 12-month run-rate cost, exactly as the $2,400,000 did.
- The plan invests nothing in a clinic that is closing. Its two evening/weekend sessions are removed.
- Base case: Developmental Pediatrics' referrals go to providers **outside** our system. The model also tests the case where 50% of them come to our own clinics instead.
- The FY25-FY26 analysis of why the measure fell is unchanged. The closure does not change what happened in FY26.

## The most important new point: the closure flatters the measure

Developmental Pediatrics sees only 9.9% of new patients within 14 days, the slowest of any clinic. Taking its 2,181 FY26 new-patient appointments out of the measure lifts FY26 from 56.8% to **58.0%** (1.2 points), although no family is seen any sooner. Those families still need care elsewhere; about 743 are waiting for a first visit at any time, plus 4,807 return visits a year.

So the plan is now judged against **58.0% like-for-like** (the clinics that stay open), not the 56.8% reported. The workbook, deck, memo and rollout plan all show both numbers and say which is which.

## Plan and results: before and after

| Item | Before (Dec 4 version) | Now (revised) | Why it changed |
|---|---|---|---|
| Budget | $2,400,000 | $1,920,000 | CFO cut of 20% |
| Plan cost (12-month run-rate) | $2,397,000 | $1,901,000 | Re-optimised within the reduced budget |
| Left unallocated | $3,000 | $19,000 | Sessions come in $62,000 units |
| Waitlist auto-fill + reminders | Funded | Funded | Still among the cheapest per family moved |
| APPs | 3 (Neurology, Gastroenterology, Dermatology) | 3 (same clinics) | Still the cheapest per family where waits are long |
| Evening/weekend sessions | 26 in 18 clinics | 18 in 12 clinics | Removed: Developmental Pediatrics (2), Otolaryngology (2), Allergy (1), Audiology (1), Cardiology (1), Dental (1). Shortest-wait clinics went first; Developmental Pediatrics because it closes |
| Behavioral Health eConsult | Funded | Funded | Unchanged |
| Central scheduling team | Not funded | Not funded | Unchanged; least access per dollar |
| Baseline for judging the plan | 56.8% (FY26, all 40 clinics) | 58.0% (FY26, 39 clinics that stay open) | Like-for-like after the closure |
| Projected measure, full run-rate | 75.6% | 73.6% | Budget cut, partly offset by the closure (see bridge below) |
| Planning range (Eff 50% to 100%) | 69.7%-78.5% | 68.8%-75.8% | Same assumptions, smaller plan |
| Families moved inside 14 days a year | 15,862 | 12,810 | Fewer sessions |
| Specialty & therapy within 14 days | 40.4% to 68.3% | 41.6% to 65.0% (like-for-like) | Fewer sessions; closing clinic excluded |
| FY27 projection (partial year) | 61.5% | 60.4% | Fewer sessions from February |
| FY28 projection (first full year) | 75.6% | 73.6% | Same as the run-rate |
| Quarterly targets, FY27 Q3 to FY28 Q4 | 60.5%, 72.5%, 75.6%, 75.0%, 75.8%, 75.7% | 59.6%, 69.1%, 73.8%, 72.7%, 73.9%, 74.0% | FY28 quarters now exclude the closed clinic |
| FY27 in-year spend | $755,833 | $580,167 | Smaller plan, same go-live dates |
| Unspent FY27 balance to carry into FY28 | $1,644,167 | $1,339,833 | Reduced budget minus FY27 spend |
| Neurology fallback (no exam room) | 74.8% | 72.8% | Same swap, smaller plan |
| Central-scheduling alternative | 73.9% (constructed swap) | 72.2% (best plan that includes it) | Now optimised, a fairer test |
| APP-only alternative | 12 APPs, 71.2% | 9 APPs, 70.8% | Fewer APPs fit the budget |
| What the uncut budget would buy (new) | - | 77.2% | Shows the cut costs 3.6 points |
| Closure risk: half its referrals come to our clinics (new) | - | 72.7% | 1,091 extra referrals a year with no added capacity |

**Bridge from the first version:** 75.6% (all 40 clinics, $2,397,000). Applying the closure with the same $2,400,000, re-optimised, gives 77.2% (+1.6 points: the 1.2-point mechanical lift plus redeploying the two Developmental Pediatrics sessions). Applying the cut to $1,920,000 gives **73.6%** (−3.6 points).

**Sessions now:** 2 a week in Behavioral Health, Sleep Medicine, Speech Therapy, Endocrinology, Ophthalmology, Pulmonary; 1 a week in Genetics, Neurology, Feeding Program, Rheumatology, Occupational Therapy, Urology. Wave 1 (Feb 1, 2027): Genetics, Behavioral Health, Sleep Medicine, Speech Therapy, Neurology, Feeding Program (9 sessions). Wave 2 (Mar 1, 2027): Rheumatology, Endocrinology, Ophthalmology, Pulmonary, Occupational Therapy, Urology (9 sessions).

## New decision for the board

4. Agree by **February 15, 2027** where Developmental Pediatrics' families will be seen. If some referrals will come to our own Behavioral Health or Neurology clinics, the model must be re-run and capacity added before July 1, 2027. The other three decisions stand, with new figures: approve the $1,901,000 plan; carry the unspent FY27 balance ($1,339,833) into FY28; report like-for-like and fixed-mix measures beside the board measure.

## What changed in each deliverable

**access_model.xlsx**
- Inputs: the original budget and the 20% cut are now inputs; the budget ($1,920,000) is a formula.
- Clinic_Data: new columns AB (open in FY28? Developmental Pediatrics = No), AC (FY26 mean wait) and AD (FY26 return visits).
- Monthly: new columns for Developmental Pediatrics.
- Measure: like-for-like baseline and closure lift (row 8); open-clinic quarterly columns; open-clinic cancellation and no-show rates; closing-clinic block (rows 60-72).
- Data_Checks: new issue 2, "Closing the slowest clinic lifts the headline".
- Options: open clinics only; gains measured against the like-for-like baseline.
- Scn_ sheets: the closing clinic gets no demand and no options, and the rule check flags any option placed there. Results show the like-for-like baseline, plus the reported FY26 and the change against it (W11:W13).
- Scenarios: Scn_WithCentral is now the best plan that includes central scheduling. New Scn_OriginalBudget is a reference scenario; it is over the reduced budget by design.
- Other sheets:
  - Compare: both baselines plus five scenarios.
  - Sensitivity: new closure-redirect block (rows 11-16).
  - Glide_Path: FY28 quarters use the 39 open clinics.
  - Spend: carry-forward based on the reduced budget.
  - README: revision note and new key results.

**board_deck.pptx** (still 10 slides)
- Slides 3-5 are unchanged; they cover FY25-FY26 history.
- Slide 1: CFO-update banner; recommendation card revised.
- Slide 2: new "CFO update" row; recommendation, expected result and decisions revised.
- Slide 6: Developmental Pediatrics marked as closing.
- Slide 7: new row on the closure lifting the measure; the two data-quality rows merged.
- Slide 8: rules and the central-scheduling comparison updated.
- Slide 9: new plan table, like-for-like headline and new alternatives.
- Slide 10: revised targets, closure milestones and a fourth decision.

**board_memo.docx** (still 2 pages)
- New "What changed" paragraph; bottom line now against the like-for-like baseline.
- Closure added as the first "could mislead" point.
- Revised plan table, "Why this mix" and impact; closure risk added.
- Fourth decision added.

**rollout_plan.docx**
- CFO-update note; targets now against the like-for-like baseline.
- New closure workstream:
  - Agree receiving providers by Feb 15, 2027.
  - Redirect referrals and stop booking past June 30 from Apr 1, 2027.
  - Hand off every waiting family and established patient by June 30.
  - Plan the three freed exam rooms.
- New closure-transition owner and transition measure.
- Two new triggers and two new risks.
- Session reallocation order is now Otolaryngology, then Cardiology (the clinics that lost sessions).
- New data rule for like-for-like comparison.

## What did not change

- The diagnosis and every FY25-FY26 number:
  - The measure: 61.3% to 56.8%.
  - The bridge: clinic performance +2.2 points, mix shift −6.7.
  - The data checks.
- Option costs and effects, and the planning assumptions:
  - 75% of added slots reach a long-waiting family.
  - No clinic is projected above 80% within 14 days.
  - At most 2 sessions per clinic.
  - The room and NP/PA rules.
- The Neurology room condition, the go-live dates, and the July 1, 2027 full run-rate date.

## Option to review in August 2027

Developmental Pediatrics frees three exam rooms on July 1, 2027. If Behavioral Health, whose rooms are full, could use them, it would become eligible for an APP, which the model prefers to its two evening sessions. This depends on where the rooms are, so it is not in the recommended plan. Facilities will cost it for the August 2027 review.

## Addendum: board chair's questions

- New file `board_qa.md` answers the board chair's six questions from the model.
- New sheet `Board_QA` in `access_model.xlsx` holds every figure the answers quote, each as a formula (138 cells, all checked).
- New column `Clinic_Data!AE` holds FY26 new patients on Medicaid by clinic, counted from appointments.csv. The answers use it for Developmental Pediatrics.
- The plan, the scenarios and every number in the deck, memo and rollout plan are unchanged.

## Checks run on this revision

- Workbook formulas vs. an independent Python model: 339 checks, 0 differences (`work/verify_xlsx.py`).
- Numbers quoted in the deck, memo, rollout plan and board_qa.md traced to the workbook: 489 checked, 0 missing (`work/verify_consistency.py`).
- Version-1 figures left behind in the revised documents: none (`work/scan_stale.py`). The only match, 73.9%, is a genuine revision-2 value (the FY28 Q3 target).
- PowerPoint, Word and LibreOffice were not available in the sandbox, so layout was checked with font metrics and wireframe renders. Please open the files once to confirm.
