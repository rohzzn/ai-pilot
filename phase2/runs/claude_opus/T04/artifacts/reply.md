# Is parking the top issue?

**Short answer:** In this year's survey, parking isn't the top issue. It comes 5th of 10 themes. I re-checked the coding and the counts hold up, so I have **not** changed the ranking in `top3_fixes.md`. I **did** rewrite the handout for parking (`handout_en_v2.pdf`, `handout_es_v2.pdf`). The new versions say that *some* families find parking hard. They don't say parking is the biggest problem, because the survey doesn't show that.

## What the numbers show (2,820 unique comments)

| Rank | Theme | Families raising a problem | Share |
|---:|---|---:|---:|
| 1 | Waits on the day of the visit | 355 | 12.6% |
| 2 | Getting an appointment | 279 | 9.9% |
| 3 | Clinician communication | 209 | 7.4% |
| 4 | Language access | 190 | 6.7% |
| **5** | **Parking and finding the clinic** | **129** | **4.6%** |

Parking doesn't come out on top by any measure I tried:
- **Counting praise and problems together:** 302 mentions, against 787 for waits. Still 5th.
- **Spanish-speaking families:** 4.4%, 5th. **English-speaking families:** 4.6%, 4th.
- **By clinic:** it isn't the top problem at any of the 12 clinics. Its highest rank anywhere is 3rd, at Endocrinology.
- **Effect on star ratings:** families with a parking complaint rated 1.36 stars lower than other families. That's a smaller drop than for scheduling complaints (1.47 stars).
- **Waits vs parking:** waits draw **2.8 times** as many complaints.

**Why parking may *seem* like the top issue:** it comes up a lot, but mostly as praise. 173 families praised parking and 129 complained. Two of the ten most common sentences in the whole file are about parking, and both are praise: "Valet parking made it so easy" (76 families) and "Easy to find the clinic and parking was close" (74 families). Even a simple word search points to waits: "park" appears in 266 comments, "wait" in 670.

**Coding check:** I listed every sentence that mentions parking, garages, valet, signs or getting lost. Every one was coded as parking, so none of the parking count went to another theme.

## What families said about parking (129 families)
- **No space:** a full garage, or no spot near the entrance for a stroller. 55 families, 12 of them Spanish-speaking.
- **Cost,** especially for families who come every week. 38 families.
- **Confusing signs or getting lost.** 36 families, 13 of them Spanish-speaking.
- **Clinics:** complaints are highest at Urgent Care Liberty (7.8% of its families) and Endocrinology (6.4%), and lowest at Dermatology (1.6%).

## What I changed
- **`handout_en_v2.pdf` and `handout_es_v2.pdf`** are new parking handouts, one page each. They cover tips before you come and when you get here, plus a box where families can write down their clinic, its phone number and the closest door.
  - Reading level: English is grade 2.0 on Flesch-Kincaid (Reading Ease 93). Spanish scores 83 on Fernández-Huerta ("fácil", the 6th-grade band), with Crawford grade 2.9.
  - They were built by `scripts/handout_text_v2.py` and `scripts/make_handouts_v2.py`.
- **`scripts/parking_check.py`** (new) re-runs every number in this reply.
- **No other file changed.** `top3_fixes.md`, the CSVs, the chart and the original wait-time handouts are as before. I kept them because moving parking up would misstate what families told us.

## Please confirm before printing the parking handout
- **Valet:** families praised valet parking at all 12 clinics. Check that it is actually offered at each clinic, and what it costs.
- **Parking help:** the handout tells frequent visitors to *ask* about help with parking costs. It doesn't promise any. Check what you can offer.
- **Directions:** staff who book appointments should be ready to give directions and say which door is closest.
- **Spanish wording:** have a translator review it. Some words ("carriola", "dejar el carro") are US-Mexican usage.

## My recommendation
Keep the wait-time handout as the main handout on the top issue. Use the parking handout as an extra, for example at Urgent Care Liberty and Endocrinology, or with new-patient letters.

If parking is coming up more in other sources (Patient Relations complaints, a parking survey, staff reports), or leadership has decided to make it a priority, send me what you have. I can add parking to `top3_fixes_v2.md` as a clearly labelled priority, with the survey numbers shown next to it, without claiming the survey ranked it first.
