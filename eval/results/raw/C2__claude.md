**What it's meant to do:** return one row per patient who has ever had a Pulmonary clinic visit, with their count of 2025 ED visits, including patients whose count is zero.

**Why the results are wrong**
- **Zero-visit patients are dropped.** `WHERE YEAR(e.arrival_time) = 2025` rejects the NULL rows the `LEFT JOIN` produces, so it behaves as an inner join.
- **Patients are duplicated.** Joining both visit tables to `patients` gives each patient (Pulmonary visits × 2025 ED visits) rows. Someone with 10 clinic visits and 4 ED visits shows up 40 times.
- **`SELECT *` returns visit-level columns** from all three tables, so the output isn't patient-level at all. The subquery count itself is correct, just repeated on every duplicate row.

**Why it's slow**
- The row multiplication creates a huge intermediate result, which is then sorted.
- `SELECT *` means the two indexes can't cover the query, forcing lookups into the base tables for millions of rows.
- `YEAR(e.arrival_time)` isn't sargable, so the index can seek on `patient_id` but not on the date range.
- `ed_visits` is read twice: once in the join and once in the subquery.

**Rewrite**

```sql
SELECT p.patient_id,
       p.mrn,
       p.first_name,
       p.last_name,
       p.birth_date,
       (SELECT COUNT(*)
          FROM ed_visits AS e
         WHERE e.patient_id   = p.patient_id
           AND e.arrival_time >= '20250101'
           AND e.arrival_time <  '20260101') AS ed_visits_2025
FROM patients AS p
WHERE EXISTS (SELECT 1
                FROM clinic_visits AS c
               WHERE c.clinic     = 'Pulmonary'
                 AND c.patient_id = p.patient_id)
ORDER BY ed_visits_2025 DESC, p.patient_id;
```

**Why this is correct and fast**
- `EXISTS` filters to Pulmonary patients without multiplying rows, and is a covered seek on `IX_clinic_visits_clinic_patient`.
- The count is a covered range seek on `IX_ed_visits_patient_arrival`, and `COUNT(*)` returns 0 when there are no visits.
- The result is exactly one row per patient, so the sort is small. No new indexes are needed.

I haven't run this, since there is no SQL Server instance or data here. I also read "seen in Pulmonary" as ever seen; if it should mean seen in 2025, add the same date range on `c.visit_date` inside the `EXISTS`.