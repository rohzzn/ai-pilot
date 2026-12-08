The query has two definite correctness problems: **it excludes patients with zero ED visits, and it returns multiple rows per patient.** It also does unnecessary work that can make it much slower. The scalar ED count itself is not necessarily inflated—it is repeated across those duplicate rows.

The correctness issues are clear from the SQL. The exact cause of the several-minute runtime needs an actual execution plan and runtime measurements; I have not executed it against SQL Server.

## What it is supposed to do

The file specifies: return **one row for every patient who has been seen in Pulmonary clinic**, with their number of ED visits in calendar year 2025, including patients whose count is zero. 

I interpret Pulmonary membership as **having a Pulmonary visit at any time**, because the stated requirement does not restrict clinic visits to 2025. Only ED visits have that date restriction.

## Why the results are wrong

### 1. The `WHERE` clause removes patients with zero qualifying ED visits

Although `ed_visits` is left-joined, this predicate appears afterward:

```sql
AND YEAR(e.arrival_time) = 2025
```

For a patient with no ED visits, the outer join produces `NULL` for `e.arrival_time`. The condition is not true, so the row is removed. Patients whose ED visits are all outside 2025 are also removed. Thus, this outer join effectively requires a 2025 ED visit. 

The clinic predicate similarly makes the clinic outer join behave like an inner join. Requiring Pulmonary membership is intentional, but joining every matching clinic visit is unnecessary.

### 2. The two visit joins multiply rows

Both visit tables are joined to patients by `patient_id`, without first reducing either to a patient-level result. 

For example, a patient with **3 Pulmonary visits and 4 ED visits in 2025 produces 12 output rows**: every qualifying clinic visit paired with every qualifying ED visit.

The correlated subquery still counts that patient’s four ED visits correctly, but it displays `4` on each of the 12 rows. Summing the displayed count would give `48`, not `4`. This distinction matters: **the scalar count is correct for each surviving patient; the output’s patient-level structure is wrong.** 

## Corrected query

This version uses `EXISTS` to establish Pulmonary membership without multiplying rows, left-joins only qualifying ED visits, and aggregates to one row per patient:

```sql
SELECT
    p.patient_id,
    p.mrn,
    p.first_name,
    p.last_name,
    COUNT_BIG(e.patient_id) AS ed_visits_2025
FROM patients AS p
LEFT JOIN ed_visits AS e
    ON  e.patient_id = p.patient_id
    AND e.arrival_time >= '20250101'
    AND e.arrival_time <  '20260101'
WHERE EXISTS
(
    SELECT 1
    FROM clinic_visits AS c
    WHERE c.clinic = 'Pulmonary'
      AND c.patient_id = p.patient_id
)
GROUP BY
    p.patient_id,
    p.mrn,
    p.first_name,
    p.last_name
ORDER BY
    ed_visits_2025 DESC,
    p.patient_id;
```

**Why this is correct:** `EXISTS` tests membership regardless of how many Pulmonary visits a patient has. The ED date restriction belongs inside the join, so a patient with no qualifying ED visit remains in the result. `COUNT_BIG(e.patient_id)` counts only matched ED rows and returns zero for an unmatched patient—not one, as `COUNT(*)` would after this outer join. `COUNT_BIG` returns a `bigint`. Microsoft documents `EXISTS` as a test for whether a subquery returns any rows. [Microsoft Learn](https://learn.microsoft.com/en-us/sql/t-sql/language-elements/exists-transact-sql?view=sql-server-ver17\&utm_source=chatgpt.com)

The half-open date interval includes every timestamp in 2025 and excludes midnight on January 1, 2026, without relying on timestamp precision. The final patient-ID sort makes the ordering deterministic when counts tie.

## Why the original is slow—and what changes

| Original issue | Performance consequence | Rewrite |
|---|---|---|
| Clinic visits joined directly to ED visits | Produces potentially large intermediate row multiplication | `EXISTS` checks clinic membership without adding clinic rows |
| `YEAR(arrival_time)` in both ED predicates | Generally prevents using the arrival-time column directly as an index range condition | Uses `>=` and `<` on the unmodified column |
| ED table joined and separately counted | Introduces redundant ED-processing work | Counts qualifying ED rows through a single logical ED reference |
| `SELECT *` | Retrieves unnecessary patient and visit columns, increasing row width and transfer volume | Returns explicit patient-level fields |
| Sorting duplicate, wide rows | Increases sorting work and potentially memory pressure | Sorts only the final patient-level result |

These patterns are visible in the original SQL.  Applying a function to a search column generally makes that predicate non-SARGable—that is, unsuitable for a direct index seek on that expression. **SQL Server may still seek by the leading `patient_id` index key; the problem is that `YEAR()` obstructs the arrival-time range seek.** [GitHub](https://github.com/MicrosoftDocs/SupportArticles-docs/blob/main/support/sql/includes/performance/no-sargability-issue.md?utm_source=chatgpt.com)

Also, a correlated subquery is **not inherently slow**. SQL Server can transform or reuse its work. Without the execution plan, it would be inaccurate to claim the original subquery necessarily executes once for every output row.

## Indexes: start with the ones already provided

The file already lists these indexes: slow_query

```sql
IX_clinic_visits_clinic_patient ON clinic_visits(clinic, patient_id)
IX_ed_visits_patient_arrival   ON ed_visits(patient_id, arrival_time)
```

**Do not create duplicates.** Both are well aligned with the rewrite: the clinic index supports membership checks, and the ED index supports patient equality plus an arrival-time range. Counting `e.patient_id` also keeps the ED-side columns within that index.

If the report covers a very large proportion of patients, a date-first ED index on `(arrival_time, patient_id)` combined with pre-aggregating the 2025 ED population may perform better. That is a workload-dependent alternative, not an automatic improvement or a reason to add an index immediately. Microsoft recommends validating index usage and avoiding speculative or excessive indexing. [Microsoft Learn](https://learn.microsoft.com/en-us/sql/relational-databases/sql-server-index-design-guide?utm_source=chatgpt.com)

## How to verify correctness and speed

For correctness, test patients with no ED visits, ED visits only outside 2025, multiple Pulmonary visits, multiple qualifying ED visits, and arrivals exactly at both year boundaries. Each eligible patient should appear exactly once; multiple clinic visits must not change their ED count.

For performance, enable **Include Actual Execution Plan** in SSMS and run the original and revised queries with:

```sql
SET STATISTICS IO ON;
SET STATISTICS TIME ON;

-- Execute the query being measured here.

SET STATISTICS TIME OFF;
SET STATISTICS IO OFF;
```

Compare logical reads, CPU time, elapsed time, actual versus estimated row counts, and any sort/hash spill warnings under comparable conditions. The original is not a correctness baseline, so compare its resource usage—not equality of its output—with the rewrite. Microsoft recommends actual execution plans together with these statistics for investigating slow queries. [Microsoft Learn](https://learn.microsoft.com/en-us/troubleshoot/sql/database-engine/performance/troubleshoot-slow-running-queries/?utm_source=chatgpt.com)

Which next step would help most: a **runnable correctness test** or an **execution-plan review**?