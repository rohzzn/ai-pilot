I'll take a look at the file and load the analysis workflow.My recommendation is to **move in-person follow-up visits to telehealth wherever that's clinically appropriate.** It's the only change this file supports that the clinics control and that holds up when I test it. One caveat: this file can only show that the two go together, not that telehealth causes fewer no-shows.

## What the numbers show
I worked from 600 visits across 2025. The file had 600 unique visits; 5 rows were exact duplicates, so I dropped them. Overall, **73 visits were no-shows (12.2%)**.

| | Visits | No-shows | Rate |
|---|---|---|---|
| In-person | 462 | 65 | **14.1%** |
| Telehealth | 138 | 8 | **5.8%** |

**Almost all of the gap comes from follow-up visits:**
- **Follow-ups:** 12.9% in person (40 of 311) vs **2.2% by telehealth (2 of 93)**. That's very unlikely to be chance (p ≈ 0.002).
- **New visits:** 16.6% vs 13.3%, which could easily be chance (p ≈ 0.82). Don't count on telehealth for new patients.

**The gap doesn't come from which patients get telehealth:**
- Both groups have nearly the same mix of follow-up and new visits (67% follow-up in each).
- Telehealth is lower in every clinic: 3.0–5.3% vs 9.6–15.0%, and 12.9% vs 20.2% in Neurology.
- It's lower for every insurance type. For follow-ups: Commercial 2.1% vs 6.8%, Medicaid 2.9% vs 17.4%.
- After adjusting for insurance and visit type, telehealth is still **about 7.7 points lower**.
- It holds in both halves of the year: follow-ups were 2.0% vs 14.2% in January–June and 2.3% vs 11.4% in July–December.

**Rough impact:** If the 311 in-person follow-ups had the telehealth follow-up rate, there would be about **33 fewer no-shows a year**. That's roughly **45% of all 73 no-shows**. The range is wide, about **17 to 38**, because the telehealth rate rests on just 2 no-shows.

## Other options I checked and ranked lower
- **Insurance** is the strongest signal: Medicaid 16.7% and self-pay 19.0% vs commercial 7.3%. But insurance isn't something a clinic can change, and telehealth cuts no-shows within each insurance group anyway.
- **Neurology** runs higher: 18.5% (24 of 130) vs 10.4% for the other clinics (p ≈ 0.02). That's about 10 extra no-shows a year, under a third of the telehealth estimate. The file doesn't say why Neurology is higher, so there's no clear fix to point to. Its insurance mix doesn't explain it, since even its commercial patients miss 16.4% of visits. It's worth looking into separately.
- **Appointment time, weekday, month and patient age** show no gap bigger than chance. 3 pm looks high at 19%, but that's only 63 visits (p ≈ 0.10).

## What the data can't tell us
- **Whether telehealth causes the drop.** Nothing in the file says how patients ended up with telehealth. Staff may offer it to families who are more reliable or more engaged, and that alone would produce this gap.
- **Which follow-ups can safely be done remotely.** There's no information on diagnosis, exams or procedures.
- **Why patients miss visits.** The file has no data on reminders, how far ahead visits were booked, past no-shows, travel distance or transportation.
- **Whether waiting affects no-shows.** Wait time is recorded only for visits that happened; it's blank for every no-show. So it can't be used to check whether long waits drive no-shows.
- **The trade-offs.** There's no information on quality of care, follow-up outcomes, cost or capacity.
- **Small numbers.** This is one year, five clinics, and only 8 telehealth no-shows, so the size of the effect is uncertain.