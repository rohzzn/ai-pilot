# What changed in revision 2 of the board packet

Riverbend Children's Hospital, new-patient access. Revision 2 is dated 4 December 2026. All data is made up for a test.

The CFO's update had two parts: the FY27 access budget is cut by 20%, and Clinic 12 (Developmental Pediatrics) will close on July 1. The four deliverables keep their file names and replace the first version. Every revision 2 figure below is read from `access_model.xlsx`, as are the figures in the deck, the memo and the rollout plan. The first version of each file is kept in `_build/v1/` for comparison.

## In short

- **The diagnosis is unchanged.** The measure fell from 61.3% to 56.8% because bookings moved from fast clinics to slow ones; 35 of 40 clinics improved their own share.
- **The plan is smaller.** It costs $1,902,000 a year (was $2,398,000) and adds capacity in 13 clinics (was 22), with 21 evening or weekend sessions a week (was 29).
- **The expected FY28 result is lower.** 76.5% as modelled and 73.3% if three-quarters of new slots convert (were 79.9% and 75.3%). The recommended target is 73% (was 75%).
- **The starting point has moved.** Closing the slowest clinic lifts the measure from 56.8% to 58.0% with no child seen sooner, so FY28 is now judged against 58.0%.
- **The board has four decisions, not three.** The new one: name who is responsible for Developmental Pediatrics families and for the use of its rooms.

## How I read the update: three things to confirm

1. **"July 1" is 1 July 2027**, the first day of FY28, because 1 July 2026 has already passed. If another date is meant, the FY28 plan and its figures do not change; only the FY27 rows on the Phasing sheet do.
2. **The budget is $1,920,000** ($2,400,000 less 20%), and I treat it as the limit on what the plan may cost per year. Only $368,833 of the plan falls in FY27, so the board still has to confirm that the money continues after June 2027, as in the first version.
3. **Developmental Pediatrics families.** The update does not say where they will be seen. In the base case its referrals leave Riverbend's count. The workbook also carries the opposite case, in which every one of them re-books in another Riverbend clinic beyond 14 days (Inputs sheet, `Closed_Rebooked_Share`).

## What did not change

- Why access fell, and every FY25 and FY26 figure: 61.3% and 56.8%, the split into clinic performance (+2.2 points) and mix (−6.7 points), the monthly series, the survey analysis and the data checks.
- The option costs and yields, the rules (an APP needs a free exam room and suitable work, at most 2 APPs and 3 extra sessions per clinic, every open clinic under 30% gets direct help), the 85% ceiling and the way the model works.
- What is bought apart from sessions: auto-fill and reminders, 2 APPs (Gastroenterology and Dermatology) and eConsults in Neurology. The central scheduling team is still not bought.
- The go-live dates: wave 1 on 1 March 2027, wave 2 with auto-fill and eConsults on 1 May 2027, APPs on 1 July 2027.

## The plan, before and after

| | First version | Revision 2 |
|---|---|---|
| FY27 access budget | $2,400,000 | $1,920,000 |
| Plan cost per year | $2,398,000 | $1,902,000 |
| Left unallocated | $2,000 | $18,000 |
| Evening or weekend sessions a week | 29 in 20 clinics ($1,798,000) | 21 in 11 clinics ($1,302,000) |
| Wave 1 sessions, from 1 March 2027 | 11 in 5 clinics | 8 in 4 clinics |
| Wave 2 sessions, from 1 May 2027 | 18 in 15 clinics | 13 in 7 clinics |
| APPs | 2 ($370,000) | 2 ($370,000) |
| Waitlist auto-fill and text reminders | $140,000 | $140,000 |
| eConsults in Neurology | $90,000 | $90,000 |
| Clinics with an APP or sessions | 22 | 13 |
| Recommended FY28 target | 75% | 73% |

Sessions a week, for the clinics whose number changed (slowest clinic first):

| Clinic | First version | Revision 2 | Why |
|---|---|---|---|
| Developmental Pediatrics | 3 | 0 | The clinic closes on 1 July 2027 |
| Speech Therapy | 2 | 3 | It can fill another session even at three-quarters conversion |
| Endocrinology | 1 | 2 | It can fill another session even at three-quarters conversion |
| Pulmonary | 1 | 2 | It can fill another session even at three-quarters conversion |
| Ophthalmology | 1 | 2 | It can fill another session even at three-quarters conversion |
| Urology | 1 | 0 | No longer fits the budget |
| Cardiology | 1 | 0 | No longer fits the budget |
| Otolaryngology | 2 | 0 | No longer fits the budget |
| Dental | 1 | 0 | No longer fits the budget |
| Audiology | 1 | 0 | No longer fits the budget |
| Allergy | 1 | 0 | No longer fits the budget |
| Orthopaedics | 1 | 0 | No longer fits the budget |
| Physical Therapy | 1 | 0 | No longer fits the budget |

No change: Behavioral Health 3, Neurology 3, Sleep Medicine 2, Genetics 1, Feeding Program 1, Rheumatology 1, Occupational Therapy 1.

**How the plan is chosen.** It is still an exact search of every combination that fits the budget and the rules. In the first version one allocation was the best whether 75%, 90% or 100% of new slots converted. With less money that is no longer true: the allocation that is best at full conversion spreads sessions over more clinics and falls behind at three-quarters. The revised plan is the one that is best at 75% and at 90%, because 75% is the case the targets are set on. The other is shown as the alternative "Spread thinner": 77.0% against 76.5% at full conversion, 72.9% against 73.3% at three-quarters.

## The numbers, before and after

| | First version | Revision 2 | Note |
|---|---|---|---|
| Board measure, FY26 as measured | 56.8% | 56.8% | No change |
| FY28 with no plan | 56.8% | 58.0% | The closure takes the slowest clinic out of the count. No child is seen sooner |
| FY28 with the plan, every new slot converts | 79.9% | 76.5% |  |
| …if three-quarters convert | 75.3% | 73.3% | The case the targets are set on |
| …if half convert | 69.3% | 68.4% |  |
| More new patients a year booked inside 14 days | 19,519 | 15,098 |  |
| If last year's demand shift repeats: no plan, then with the plan | 50.1%, 73.9% | 51.7%, 71.7% |  |
| Stress case | 71.6% | 70.0% |  |
| Stage 1, from 1 March 2027: every slot converts, then three-quarters | 63.1%, 61.6% | 61.4%, 60.3% | Developmental Pediatrics gets no sessions |
| Stage 2, from 1 May 2027: the same two cases | 76.3%, 71.6% | 71.2%, 68.1% |  |
| Full plan, from 1 July 2027: the same two cases | 79.9%, 75.3% | 76.5%, 73.3% | Counted on the 39 clinics that stay open |
| FY27 as the board will see it | 61.1% | 60.0% |  |
| Cost falling in FY27 | $482,500 | $368,833 |  |
| FY27 budget left unspent on 30 June 2027 | $1,917,500 | $1,551,167 | Of the budget in force in each version |
| Cost per useful slot, auto-fill | $82 | $85 | Now worked out on the clinics that stay open |
| Cost per useful slot, central scheduling team | $291 | $306 | Same reason |
| Alternative: buy the central scheduling team as well | 78.0% | 74.6% |  |
| Alternative: hire only | 71.6% with 12 APPs | 71.3% with 9 APPs |  |
| Alternative: spread evenly | 74.6% with 31 sessions | 73.9% with 23 sessions |  |
| Alternative: follow the survey | 64.6% | 63.6% |  |
| Guardrail: new patients booked more than 60 days out | 12,084, all clinics | 10,736, clinics that stay open |  |

New in revision 2, with no first-version equivalent:

- **The closure alone.** FY26 re-counted without Developmental Pediatrics: 58.0%, a rise of 1.2 points. The clinic booked 216 of its 2,181 new patients within 14 days (9.9%), the lowest of any clinic.
- **If its families re-book in our other clinics** beyond 14 days: FY28 starts at 56.6% and the plan reaches 74.5%.
- **What the cut costs.** With the clinic closed, the best plan at $2,400,000 costs $2,398,000 and reaches 81.4% as modelled and 76.9% at three-quarters conversion. The cut takes 4.9 points off the first figure and 3.6 off the second: 3,000 fewer new patients a year booked inside 14 days.
- **Rooms released.** The closure frees 3 exam rooms and 1.6 budgeted provider FTE. If a room can go to Behavioral Health or Neurology, an APP becomes possible there: 2,200 slots for $185,000, against 1,500 slots for the $186,000 its 3 sessions cost. This is a decision gate in the rollout plan, not part of the plan.
- **Timing of the closure for families.** At the clinic's FY26 median wait of 86 days, referrals from about April 2027 would already be dated past the closure, so a destination is needed by then.

### What each part of the update does to the FY28 result

| | Every new slot converts | Three-quarters convert |
|---|---|---|
| First version: $2,400,000, all 40 clinics | 79.9% | 75.3% |
| Developmental Pediatrics closed, budget as first approved | 81.4% | 76.9% |
| …and the budget cut to $1,920,000 (revision 2) | 76.5% | 73.3% |

The closure raises the figures by itself, because the slowest clinic leaves the count and the sessions it would have had go elsewhere. The cut then lowers them.

## File by file

### access_model.xlsx

The same 14 sheets. 6,340 formulas (were 5,801).

- **README:** revision note; the headline list now shows both budgets, FY28 with no plan, the re-booking case and the reference plan at the first budget; two new reading notes (the closure, and rounding of point changes).
- **Inputs:** new section B with the budget cut (`Budget_Cut`), the budget after the cut as a formula (`Budget_FY27`), the closing date, and the share of the closed clinic's referrals that re-book (`Closed_Rebooked_Share`).
- **Clinics:** new column AG, open in FY28 (1 or 0).
- **Why_it_fell:** new section 6, what the closure does to the measure, with the clinic's FY26 volumes.
- **Data_checks:** new entry for the closure.
- **Options:** every option is now costed on the clinics that stay open.
- **Scenario:** new plan; new column for open clinics; the summary shows FY26 as measured, FY28 with no plan and FY28 with the plan; new rule check that nothing is allocated to a closed clinic; the budget check uses the reduced budget.
- **Sensitivity:** 11 cases (were 10). New: Developmental Pediatrics referrals re-book in other Riverbend clinics.
- **Alternatives:** five alternatives (were four), each compared at full and at 75% conversion. New: "Spread thinner". New reference row: the best plan at the first budget, and what the cut costs.
- **Phasing:** 8 and 13 sessions; the FY27 stages count all 40 clinics; new rows for FY28 with no plan and with the plan.
- **Measures:** target 73%; new measure for former Developmental Pediatrics referrals; the long-wait guardrail is restated on the clinics that stay open; the clinic table shows Developmental Pediatrics as closing.

### board_deck.pptx (still 10 slides)

- **Slide 1:** marked revision 2; the subtitle states the update; new cost, FY28 figures and target; four decisions.
- **Slides 2 to 4:** unchanged on the slide. The notes for slide 4 add that Developmental Pediatrics, one of the nine fast-growing clinics, closes.
- **Slide 5:** seven rows (were six). New row: "A clinic closing".
- **Slide 6:** costs per slot recomputed on open clinics ($85 and $306; were $82 and $291); new rule, a closing clinic gets nothing; four open clinics have no free room (were five).
- **Slide 7:** new plan table and waves; new boxes for what the cut costs and for the closure. The title no longer says "two system-wide changes": only auto-fill is system-wide.
- **Slide 8:** rebuilt around four figures: FY26 as measured, FY28 with no plan, FY28 with the plan, and FY28 if three-quarters convert. The chart shows the 13 clinics in the plan.
- **Slide 9:** new sensitivity case (re-booking) and a target line; alternatives are compared at three-quarters conversion with the full-conversion figure marked; six risks (were four).
- **Slide 10:** new stage figures; two new measures (the measure without the closed clinic, and former Developmental Pediatrics referrals); four decisions (were three).

### board_memo.docx (still two pages)

- Subject, date line and bottom line state the update and the new figures.
- "Where the data could mislead" opens with the closure. The two shortest items are merged, and the before and after figures for the Behavioral Health and Sleep changes are now only in the deck and the workbook.
- New section, "What the update changes": what the cut costs, the eight clinics that lose sessions, and what the update leaves open.
- "What it buys" and "Risks" are merged. The alternatives are summarised by their range instead of listed one by one.
- Four decisions (were three).

### rollout_plan.docx (7 pages by my layout estimate, was 6)

- **Section 1:** new rows for FY28 with no plan and with the plan; target 73%.
- **Section 2:** 31 steps (were 26). Developmental Pediatrics is out of wave 1. New part F, steps 24 to 28, for the closure: who is responsible, the list of families, stopping bookings, the released rooms, and the monthly count after closing. The old part F is now part G.
- **Section 3:** 13 clinics (were 22) and a row for the closing clinic; the next-in-line list is now the eight clinics that lose sessions.
- **Section 4:** two new measures (like-for-like measure, former Developmental Pediatrics referrals); the clinic-share row moved into section 3.
- **Section 5:** three new gates: no destination agreed for the families, families re-booking in our other clinics, and a released room that allows an APP.
- **Section 6:** two new questions: which 1 July, and whether the reduced budget is the level for FY28.

## Other edits made while revising

These are not caused by the update. I list them so that nothing in the files changes unannounced.

- **Plainer wording.** "Run-rate" is gone from all four files; they now say "monthly board measure" or "once everything is running". The target is stated as a figure for FY28.
- **Record quality.** The deck and memo now quote the 1,470 appointments dated after today that already carry outcomes. The first version quoted the 20,632 dated after the extract ends. Both figures are on the Data_checks sheet.
- **Workbook labels.** "1 session(s)" now reads "1 session" or "2 sessions".
- **Word files.** Each table carried a duplicate layout tag, now removed. The page number in the footer now sits at the right margin; in the first version the footer style's built-in tab stops could pull it left.
- **Slides.** Small spacing changes so that text boxes keep more clearance.

## How revision 2 was checked

- All 6,340 workbook formulas were recalculated by an independent evaluator and agree with the values stored in the file.
- The figures quoted in the packet were recomputed from the CSV files by a separate calculation and agree with the workbook.
- Every number in the deck, the memo, the rollout plan and this file was traced to a workbook cell: revision 2 figures to the new workbook, first-version figures to the first-version workbook.
- **Not checked:** the files have not been opened in Excel, PowerPoint or Word, which cannot run where this was built. The slide layouts and the two-page memo are checked by my own layout estimate, with a margin for error.
