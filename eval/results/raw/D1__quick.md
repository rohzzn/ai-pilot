I'll load the analysis guidelines and take a first look at the file.

Now profiling every column for duplicates, missing values, and impossible values.

Found three issues. Next I'll apply the cleaning steps one at a time and compute the clinic stats.

I removed **88 of 605 rows (14.5%)** and computed wait times on the **517 attended visits** left. Gastroenterology has the longest waits and Cardiology the shortest.

## Data quality: what I removed

| Step | Rows removed | Detail |
|---|---|---|
| 1. Exact duplicates | **5** | Visits V10047, V10056, V10182, V10220 and V10598 each appeared twice with every field the same. I kept one copy of each. |
| 2. No-shows | **73** | These patients didn't come, so there's no wait to measure. This is expected, not an error. Every no-show has a blank wait time. |
| 3. Attended but wait time blank | **8** | V10408, V10161, V10169, V10137, V10175, V10123, V10318, V10277. |
| 4. Negative wait time | **2** | V10541 (Gastroenterology, −12 min) and V10156 (Pulmonary, −5 min). A wait can't be negative. |
| **Total** | **88** | 605 → 517 rows |

**Checked and kept:**
- **Other columns:** no other blanks.
- **Ages:** 0–17, which fits a pediatric population.
- **Dates:** all valid, Jan 3 – Dec 31, 2025, weekdays only.
- **Times:** all valid, 08:00–16:30.
- **Categories:** no misspelled or inconsistent values.
- **Visit IDs:** all in the same format.
- **Three waits of 0 minutes** and a **maximum of 51 minutes:** I left these in because they're possible.

## Wait time by clinic (attended visits, 2025)

| Clinic | Visits | Average (min) | Median (min) |
|---|---|---|---|
| Gastroenterology | 106 | **33.2** | 33 |
| Neurology | 105 | **28.3** | 28 |
| Endocrinology | 97 | **22.2** | 22 |
| Pulmonary | 124 | **18.9** | 19 |
| Cardiology | 85 | **14.3** | 14 |
| **All clinics** | **517** | **23.6** | **23** |

- **Average and median agree:** in every clinic they're within half a minute of each other, so a few very long waits aren't distorting the results.
- **The order holds up:** it's the same in January–June and July–December. Leaving the two negative waits in would change Gastroenterology's average by only 0.4 minutes and Pulmonary's by 0.2, and the order would stay the same.
- **Waits rose in the second half of the year for every clinic.** The biggest increases were Neurology (25.5 → 31.3 min) and Gastroenterology (30.7 → 35.1 min).