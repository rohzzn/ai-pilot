## Data quality and exactly what was removed

I checked all **605 rows** in `clinic_visits.csv`. I excluded **88 rows** from the wait-time analysis, leaving **517 visits**. The original file was not changed.

| Issue | Rows excluded | Exact treatment |
|---|---:|---|
| Exact duplicates | 5 | Kept the first occurrence and removed one additional copy each of visit IDs **V10598, V10220, V10056, V10047, V10182**. All columns matched; no conflicting duplicate visit IDs were found. |
| No-shows with missing waits | 73 | Excluded all records with `no_show = 1`. Every no-show had a missing wait; these are not applicable to observed visit wait times. |
| Attended visits with missing waits | 8 | Excluded **V10408, V10161, V10169, V10137, V10175, V10123, V10318, V10277**. No values were imputed. |
| Negative waits | 2 | Excluded **V10541** (Gastroenterology, **−12 minutes**) and **V10156** (Pulmonary, **−5 minutes**), treating wait time as a nonnegative elapsed duration. |
| **Total** | **88** | Exclusion categories above do not overlap. |

There were **81 missing wait values in total**, comprising the 73 no-shows and eight attended visits above. No other columns had missing values. Dates and scheduled times were valid, ages ranged from **0–17 years**, and `telehealth` and `no_show` contained only 0 or 1. I retained all three **zero-minute waits**, included telehealth visits, and did not trim positive outliers.

**Definition caveat:** The file does not define how `wait_minutes` was calculated. If negative values indicate being seen before the scheduled appointment rather than an invalid elapsed duration, those two records should be retained instead.

## Wait time by clinic

Sorted **longest to shortest by average wait**. Both statistics are in minutes and use only the retained visits.

| Clinic | Visits included | Average wait (minutes) | Median wait (minutes) |
|---|---:|---:|---:|
| Gastroenterology | 106 | **33.21** | **33.00** |
| Neurology | 105 | **28.28** | **28.00** |
| Endocrinology | 97 | **22.20** | **22.00** |
| Pulmonary | 124 | **18.92** | **19.00** |
| Cardiology | 85 | **14.33** | **14.00** |

These are descriptive, unadjusted comparisons; missing waits were not treated as zero.

For full traceability, the clinic_visits_exclusion_audit.csv[exclusion audit](sandbox:/mnt/data/clinic_visits_exclusion_audit.csv) identifies **every excluded row**, its original CSV line number, and the reason. Also available: clinic_visits_cleaned.csv[cleaned analysis data](sandbox:/mnt/data/clinic_visits_cleaned.csv) and clinic_wait_summary.csv[clinic summary](sandbox:/mnt/data/clinic_wait_summary.csv).