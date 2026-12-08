# Changes to the board packet (CFO update)

Two inputs changed:
1. The FY27 budget is cut by 20%, from $2,400,000 to $1,920,000.
2. Developmental Pediatrics (C12) closes on 1 July 2026, so it has no FY27 appointments and gets no funding.

File names are unchanged: `access_model.xlsx`, `board_deck.pptx`, `board_memo.docx`, `rollout_plan.xlsx`.

## What changed in the plan

| Item | Original packet | Revised packet |
|---|---|---|
| FY27 budget | $2,400,000 | $1,920,000 |
| Plan cost | $2,301,000 | $1,913,000 |
| Unallocated | $99,000 | $7,000 |
| APPs | 3 (Neurology, GI, Dermatology) | 3 (no change) |
| Evening/weekend sessions | 23 in 14 clinics | 19 in 12 clinics |
| eConsults | 2 (Neurology, Behavioral Health) | 2 (no change) |
| Waitlist auto-fill + texts ($140,000) | Funded | Cut for FY27 |
| Funded clinics | 17 | 15 |
| Added new-patient slots per full year (APPs + sessions) | 18,100 | 16,100 |

Removed to fit the budget ($388,000 in total):
- **Developmental Pediatrics, 2 sessions ($124,000):** the clinic is closing.
- **Orthopaedics, 2 sessions ($124,000):** it has the best access of the funded clinics (56.5% of new patients within 14 days, median wait 13 days). Every session moves the board measure by the same amount in the model, so I cut where need is lowest.
- **Waitlist auto-fill ($140,000):** in the model it moves the board measure least per dollar, because most of its refills land in primary and urgent care, where 85-95% of new patients are already booked within 14 days. Cutting it also gives up about 3,318 fewer no-shows a year. I moved it to the FY28 proposal.

I kept the APPs and eConsults, which cost the least per child moved inside 14 days.

## What changed in the results

| Measure | Original | Revised |
|---|---|---|
| FY27 with no plan | 56.8% | 58.0% (the closure alone adds 1.2 pts) |
| FY27 expected | 75.9% | 74.6% |
| FY27 downside (recommended target floor) | 66.5% | 66.5% |
| FY28 run rate | 79.4% | 77.6% |
| FY27 expected if specialty demand grows 18% again | 67.9% | 66.8% |
| FY27 expected if Dev Peds demand moves to Behavioral Health and Neurology | not modelled | 73.1% |
| Children waiting over 14 days, FY27 expected | 20,536 | 21,090 |
| Children waiting over 14 days, FY27 downside | 28,559 | 27,865 |

**The downside value is still 66.5% after rounding, but it now means something different.** Developmental Pediatrics had the lowest 14-day rate of any clinic (9.9%). Taking its 2,181 FY26 new-patient appointments out of the measure raises FY26 from 56.8% to 58.0%, and no child is seen sooner. The revised packet therefore reports a like-for-like FY26 base of 58.0% that excludes the clinic. Measured against that base, the plan's gain is +16.6 pts expected and +8.5 pts in the downside.

The diagnosis numbers are unchanged. FY25 was 61.3% and FY26 was 56.8%. The shift in demand between clinic types (the mix effect) cost -6.9 pts, and faster booking within clinics added +2.5 pts. 35 of 40 clinics improved.

## File-by-file

- **access_model.xlsx**
  - Options: new inputs for the original budget and the 20% cut. The FY27 budget is now a formula.
  - Data_Clinic: new "Open in FY27" flag (C12 = 0) and a "share of closed-clinic demand received" input (Behavioral Health and Neurology, 50% each).
  - Model: demand now respects the open flag and can take in redirected demand.
  - Scenarios: new sixth scenario (Dev Peds demand redirected), new "change vs FY26 like-for-like" row, and the activity rows moved to rows 29-32.
  - Decomposition, Checks and Summary: like-for-like base added.
  - Plan: rule check now flags any funding at a closed clinic, and a new block lists the cuts and reconciles them to the total.
- **board_deck.pptx:** still 10 slides.
  - Slides 1 and 5 to 10 were revised.
  - Slide 6 now opens with the closure effect on the measure.
  - Slide 9 now shows the like-for-like base and the redirect scenario.
  - Slide 10 adds a decision on where Dev Peds patients go.
- **board_memo.docx:** revised throughout for the new budget, the closure, the cuts and the like-for-like target. Still about 2 pages.
- **rollout_plan.xlsx**
  - Removed the waitlist vendor task and the Dev Peds and Orthopaedics sessions.
  - Added a July 2026 Dev Peds referral-pathway task (CMO) and a measure tracking former Dev Peds demand.
  - Added the like-for-like measure.
  - The mid-year review now moves sessions between clinics, because there is no reserve left.
  - Added a trigger for the case where Dev Peds families arrive at Behavioral Health or Neurology.

## Assumptions added
- **Base case for Dev Peds referrals:** they leave Riverbend and drop out of the measure. The redirect scenario sends all of them to Behavioral Health and Neurology, half each, where they wait over 14 days because no capacity is added for them.
- **Ramp:** no change. The cut takes whole options out rather than delaying their start.
