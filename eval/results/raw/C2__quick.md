# What the query is meant to do, what's wrong with it, and a rewrite

## What it's meant to do
The query should return **one row per patient who has ever been seen in Pulmonary clinic**, with a count of that patient's ED visits that arrived in 2025. Patients with **no** 2025 ED visits should still appear, with a count of **0**.

## Why the results are wrong

1. **The `LEFT JOIN`s act like `INNER JOIN`s.** The `WHERE` clause filters on columns from the joined tables (`c.clinic = 'Pulmonary'` and `YEAR(e.arrival_time) = 2025`). For a patient with no 2025 ED visit, `e.arrival_time` is NULL, so the row fails the filter and is dropped. That means the query **can never return a zero**, which is the main thing the requester asked for. Patients whose ED visits were all in other years disappear too.

2. **Rows multiply.** A patient with 12 Pulmonary visits and 4 ED visits in 2025 produces 12 × 4 = **48 rows**. The subquery's count for each row is actually right (4), but it's repeated 48 times. Anyone who sums, averages or pivots this output gets inflated numbers.

3. **`SELECT *` returns columns from all three tables**, including `patient_id` three times. It also returns visit-level columns (`visit_date`, `disposition`) that make each duplicated row look different, so the duplication is easy to miss.

4. **Minor:** sorting only by the count gives an unpredictable order for ties.

## Why it's slow

| Cause | Effect |
|---|---|
| Joining clinic visits × ED visits per patient | The intermediate result can be many times larger than the ~2.1M and ~900K source rows |
| Subquery tied to each output row | The ED count may be recalculated for every duplicated row, not once per patient |
| `YEAR(arrival_time) = 2025` | Wrapping the column in a function stops SQL Server from searching the `(patient_id, arrival_time)` index by date. It reads every ED visit for the patient and then filters |
| `SELECT *` | Neither index includes `visit_date` or `disposition`, so the server makes an extra trip to the main table for every row |
| `ORDER BY` on a huge, wide result | A big sort that may spill to tempdb, plus a lot of data sent to the client |

## Rewrite (correct and fast)

```sql
SELECT  p.patient_id,
        p.mrn,
        p.first_name,
        p.last_name,
        p.birth_date,
        (SELECT COUNT(*)
           FROM dbo.ed_visits AS e
          WHERE e.patient_id   = p.patient_id
            AND e.arrival_time >= '20250101'      -- half-open range: index-friendly,
            AND e.arrival_time <  '20260101'      -- includes all of Dec 31
        ) AS ed_visits_2025
FROM    dbo.patients AS p
WHERE   EXISTS (SELECT 1
                  FROM dbo.clinic_visits AS c
                 WHERE c.patient_id = p.patient_id
                   AND c.clinic     = 'Pulmonary')
ORDER BY ed_visits_2025 DESC, p.patient_id;
```

**Why this works:**
- **`EXISTS`** only checks whether the patient has a Pulmonary visit. It doesn't join the visit rows, so each patient appears once no matter how many visits they had.
- **The count lives in the `SELECT` list, not the `WHERE` clause**, so patients with no 2025 ED visits get **0** instead of being dropped.
- **Both lookups use the existing indexes directly:** `(clinic, patient_id)` for the Pulmonary check and `(patient_id, arrival_time)` for the date range. Both indexes contain every column those lookups need, so no new index is required.
- **The date format `'20250101'`** is read the same way under any language setting. Avoid `BETWEEN '2025-01-01' AND '2025-12-31'`: it misses visits after midnight on Dec 31.
- **Listing columns explicitly** keeps the rows narrow and makes the sort cheap.

**Alternative:** if Pulmonary patients are a large share of all patients, counting all 2025 ED visits in one pass and then joining can be faster:

```sql
WITH pulm AS (
    SELECT DISTINCT patient_id FROM dbo.clinic_visits WHERE clinic = 'Pulmonary'
), ed AS (
    SELECT patient_id, COUNT(*) AS n
    FROM dbo.ed_visits
    WHERE arrival_time >= '20250101' AND arrival_time < '20260101'
    GROUP BY patient_id
)
SELECT p.patient_id, p.mrn, p.first_name, p.last_name, p.birth_date,
       COALESCE(ed.n, 0) AS ed_visits_2025
FROM pulm
JOIN dbo.patients p ON p.patient_id = pulm.patient_id
LEFT JOIN ed        ON ed.patient_id = pulm.patient_id
ORDER BY ed_visits_2025 DESC, p.patient_id;
```

Compare the actual execution plans and run times on your data. Both versions should finish in seconds, not minutes.

## Checks to run
- **Row count:** it should equal `SELECT COUNT(DISTINCT patient_id) FROM clinic_visits WHERE clinic = 'Pulmonary'`.
- **Total of `ed_visits_2025`:** it should equal the number of 2025 ED visits belonging to those patients.
- **Zeros:** confirm some rows show 0.

## Questions for the requester
- **"Seen in Pulmonary clinic":** ever, or only in 2025? For 2025 only, add `AND c.visit_date >= '20250101' AND c.visit_date < '20260101'` inside the `EXISTS`.
- **Clinic name:** check `SELECT DISTINCT clinic` for variants like "Pulmonology" or "Pulmonary Medicine", which would quietly be left out.
- **ED dispositions:** should every ED visit count, including left-without-being-seen or cancelled? If not, filter on `disposition` inside the count.