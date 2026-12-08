Good catch reviewing this before relying on the numbers—the original query has two major logic bugs that corrupt the counts and four performance bottlenecks that prevent SQL Server from using your existing indexes effectively.

📌 Key Takeaway: Deduplicate Pulmonary patients first using IX_clinic_visits_clinic_patient, replace YEAR(arrival_time) = 2025 with a SARGable date range (>= '2025-01-01' AND < '2026-01-01'), and drop the unnecessary outer join to ed_visits and SELECT *.

🎯 What the Query Is Supposed to Do

The query is meant to return one row per unique patient who has ever been seen in the Pulmonary clinic, along with their count of 2025 ED visits (showing 0 for Pulmonary patients who had no ED visits in 2025), sorted from highest to lowest ED utilization.

❌ Why the Results Are Wrong

Bug	What the Original Query Does	Impact on Results
Drops patients with 0 ED visits	Puts AND YEAR(e.arrival_time) = 2025 in the WHERE clause after a LEFT JOIN ed_visits e.	Filtering on a right-side table column in WHERE rejects NULL rows, silently converting the LEFT JOIN into an INNER JOIN. Every Pulmonary patient with zero 2025 ED visits disappears.
Row multiplication (fan-out)	Joins patients to both clinic_visits and ed_visits at the visit grain without aggregating first.	Creates a per-patient Cartesian product (Pulmonary visits × 2025 ED visits). A patient with 5 Pulmonary visits and 4 ED visits appears 20 times, each showing ed_visits_2025 = 4.
Wrong output grain (SELECT *)	Returns all columns from patients, clinic_visits, and ed_visits.	Outputs visit-level columns (visit_date, disposition) and duplicate patient_id columns instead of a clean one-row-per-patient summary.

(Note: WHERE c.clinic = 'Pulmonary' also turns LEFT JOIN clinic_visits into an INNER JOIN. That part happens to match the goal of keeping only Pulmonary patients, but writing LEFT JOIN makes the intent misleading.)

🐢 Why the Query Is Slow

Bottleneck	Cause in Original Query	Performance Impact
Non-SARGable date filter	YEAR(arrival_time) = 2025 wraps the indexed column in a function.	Prevents SQL Server from performing a range seek on arrival_time in IX_ed_visits_patient_arrival (patient_id, arrival_time), forcing index scans and row-by-row function evaluation across ~900K rows.
Redundant correlated subquery on multiplied rows	Joins ed_visits in FROM and queries ed_visits again in the SELECT subquery.	Evaluates the COUNT(*) subquery across the fanned-out result set instead of once per unique patient.
Expensive Key Lookups (SELECT *)	Requests columns (visit_date, disposition, etc.) not present in either nonclustered index.	Forces SQL Server to perform heavy Key Lookups—or full clustered index scans—against the 2.1M-row clinic_visits and 900K-row ed_visits tables instead of using covering index seeks.
Bloated ORDER BY sort	Sorts wide SELECT * rows after row multiplication.	Consumes large memory grants and risks spilling the sort operation to tempdb.

✅ Rewritten Query (Correct & Fast)

WITH pulmonary_patients AS (
    SELECT DISTINCT c.patient_id
    FROM clinic_visits AS c
    WHERE c.clinic = 'Pulmonary'
)
SELECT
    p.patient_id,
    p.mrn,
    p.first_name,
    p.last_name,
    p.birth_date,
    ed.ed_visits_2025
FROM pulmonary_patients AS pp
INNER JOIN patients AS p
    ON p.patient_id = pp.patient_id
OUTER APPLY (
    SELECT COUNT(*) AS ed_visits_2025
    FROM ed_visits AS e
    WHERE e.patient_id = p.patient_id
      AND e.arrival_time >= '2025-01-01'
      AND e.arrival_time <  '2026-01-01'
) AS ed
ORDER BY ed.ed_visits_2025 DESC, p.patient_id;

Why This Is Both Correct and Fast

Optimization	How It Works with Your Existing Indexes
Covering Index Seek on clinic_visits	pulmonary_patients only reads clinic and patient_id, so SQL Server satisfies it entirely via a seek on IX_clinic_visits_clinic_patient without touching the 2.1M-row base table.
Covering Range Seek on ed_visits	The half-open range (>= '2025-01-01' and < '2026-01-01') is SARGable, allowing a tight seek on IX_ed_visits_patient_arrival (patient_id, arrival_time) for each Pulmonary patient—again without touching the 900K-row base table.
Guaranteed 1 Row per Patient (Including Zeros)	DISTINCT eliminates clinic-visit fan-out, and an ungrouped COUNT(*) inside OUTER APPLY always returns a single row (0 when no 2025 ED visits exist), preserving every Pulmonary patient.

⚠️ Watch Out For

Pitfall	Recommendation
Avoid BETWEEN '2025-01-01' AND '2025-12-31'	If arrival_time is DATETIME or DATETIME2, BETWEEN drops every visit on December 31 after 00:00:00. Always use the half-open >= '2025-01-01' AND < '2026-01-01' pattern.
High Pulmonary volume (>30–40% of all patients)	If Pulmonary represents a very large share of all patients, test replacing OUTER APPLY with a LEFT JOIN to a pre-aggregated 2025 GROUP BY patient_id CTE (with COALESCE(..., 0)) so SQL Server can choose a Hash or Merge Join instead of Nested Loops.

Would you like me to check the execution plan strategy for a specific Pulmonary patient volume, or expand this query to also include each patient's most recent Pulmonary visit date?