# Board chair's six questions: answers

*Riverbend Children's Hospital, new-patient access. Answers from the revised model, `access_model.xlsx` (revision 2, 4 December 2026). Every figure is a cell in that workbook or simple arithmetic on its cells; the arithmetic is listed at the end. "As modelled" means every new slot is booked by a new patient inside 14 days; "committed" means three-quarters are. As in the rest of the packet, Clinic 12 (Developmental Pediatrics) is taken to close on 1 July 2027. All data is made up for a test.*

## 1. What share of new patients got an appointment within 14 days in FY26, compared with FY25? How much of the change is real?

**56.8% in FY26, against 61.3% in FY25: a fall of 4.5 points** (48,872 of 86,036 new-patient appointments, against 53,135 of 86,742). All of it is real in the count: the fall is 3.3 to 4.5 points under four other ways of counting. But none of it is clinics getting slower: 35 of 40 improved their own share, and had the mix of clinics stayed as it was in FY25 the measure would have risen to 63.5%. Clinics' own performance added 2.2 points; bookings moving from primary and urgent care to slower specialty clinics took away 6.7. For families the change is real in the queue: 3,557 more new patients were booked beyond 14 days, and 2,384 more beyond 60 days.

*Model: Why_it_fell, sections 1, 3, 4 and 5; Data_checks, section 1.*

## 2. Which three clinics need help most, and why those?

**Behavioral Health, Neurology and Gastroenterology.** They have the most new patients booked beyond 14 days (3,146, 3,056 and 2,262 in FY26, together 8,464 of the hospital's 37,164), they are slow (14.4%, 22.2% and 30.4% within 14 days), and each took 45% to 55% more new patients than the year before. The plan gives Behavioral Health 3 sessions (58.6% as modelled), Neurology 3 sessions and eConsults (82.2%), and Gastroenterology an APP (85.0%). Behavioral Health is the one the plan cannot fully fix: it has no free exam room and is at the limit of 3 sessions. Two clinics are slower by share but are not in the three: Developmental Pediatrics (9.9%) closes, and Genetics (11.4%) is small, with 927 new patients, so one session takes it to 69.2%.

*Model: Clinics; Scenario; Measures, section 2.*

## 3. How many extra new-patient appointments does the plan create, and at what cost per appointment?

**17,774 more new-patient slots a year at $107 each, which books 15,098 more new patients inside 14 days at $126 each.** The plan adds 14,900 slots (21 sessions and 2 APPs), recovers 2,402 through auto-fill and reminders, and frees 472 in Neurology through eConsults, for $1,902,000 a year ($1,902,000 ÷ 17,774 = $107; ÷ 15,098 = $126). The second figure is the one the board measures, and it assumes every new slot is booked by a new patient inside 14 days. If only three-quarters are, it is 12,469 at $153 each. Slots and the measure differ because capacity in a clinic that reaches the 85% ceiling no longer moves the 14-day figure.

*Model: Scenario, summary and total row; Sensitivity, three-quarters case.*

## 4. Where will Clinic 12's patients go, and can those clinics absorb them?

**The update does not say, and the clinics most likely to receive them cannot absorb them as they stand.** Our files hold no patient identifier, diagnosis or referral reason, so they show only the size: 2,181 new-patient and 4,807 return appointments a year. My assumption, for the clinical leads to confirm, is Behavioral Health, Neurology, Genetics and Speech Therapy, which book only 14.4%, 22.2%, 11.4% and 23.8% of new patients within 14 days; three of the four have no free exam room. If every family re-books with us beyond 14 days, FY28 starts at 56.6% instead of 58.0% and the plan reaches 74.5% instead of 76.5%. The plan has $18,000 unallocated, so the capacity has to come from the closure itself: 3 exam rooms and 1.6 provider FTE are released, and an APP in a released room adds 2,200 new-patient slots a year for $185,000; decision 4 asks the board to name who is responsible.

*Model: Why_it_fell, section 6; Sensitivity, re-booking case; Clinics. The list of receiving clinics is my assumption, not a model result.*

## 5. When will we see results, and what will we track each month?

**From March 2027 in the monthly figure; in the annual figure, not until FY28.** The monthly measure should move from 56.8% to 61.4% when the first sessions start on 1 March 2027 (60.3% committed), to 71.2% from 1 May (68.1%) and to 76.5% from 1 July (73.3%). FY27 as a whole will report about 60.0%, because eight months pass before anything starts; FY28 is the first full year, with a target of 73%. Each month, starting with a first report on 15 February 2027, we track the board measure against the same month a year earlier, with and without the closed clinic and at a constant mix of clinics; each of the 13 clinics against its committed figure; slots delivered and the share booked by a new patient inside 14 days (target 75%); and two guardrails: new patients booked more than 60 days out (10,736 a year, must fall) and return-visit access (61.0%, must not fall). From July 2027 we also track where former Developmental Pediatrics referrals are seen.

*Model: Phasing, section 2; Measures, section 1; rollout_plan.docx, sections 1 and 4.*

## 6. What happens if we do nothing?

**The headline goes up a little and access does not improve.** With no plan FY28 reads 58.0%, up 1.2 points, only because the slowest clinic closes and leaves the count; no child is seen sooner. If its families re-book in our other clinics the figure is 56.6%, and if last year's shift of bookings to slow clinics repeats it is 51.7%. The queue stays: 37,164 new patients were booked beyond 14 days in FY26, 12,084 of them more than 60 days out. Doing nothing also gives up the 15,098 more new patients a year the plan would book inside 14 days, and leaves Developmental Pediatrics families without a named destination.

*Model: Scenario, summary; Why_it_fell, sections 5 and 6; Sensitivity, cases with no plan.*

---

**Worked figures** (workbook cells): 8,464 = `Clinics!N14 + Clinics!N17 + Clinics!N21`; 17,774 = `Scenario!P52 + Scenario!Q52 + Scenario!R52`; $107 = `Scenario!D9 / (Scenario!P52 + Scenario!Q52 + Scenario!R52)`; $126 = `Scenario!D9 / Scenario!D8`; 12,469 = `Sensitivity!J67 - Sensitivity!L67`; $153 = `Scenario!D9 / (Sensitivity!J67 - Sensitivity!L67)`.
