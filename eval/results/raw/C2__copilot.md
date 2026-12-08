What it is supposed to do

Return one row per patient who has ever had a Pulmonary clinic visit, showing their number of ED visits during calendar year 2025, including 0 for patients with none.

I’m interpreting “seen in Pulmonary clinic” as any time, because the request places the 2025 restriction only on ED visits.

Why the results are wrong
1. The WHERE clause removes patients with zero ED visits

Although ed_visits is left-joined, this condition rejects the NULL rows produced for patients without a matching ED visit:

AND YEAR(e.arrival_time) = 2025


That effectively makes the ED join an inner join for this purpose. Patients with ED visits only outside 2025 are also excluded.

Similarly, WHERE c.clinic = 'Pulmonary' makes the clinic join behave like an inner join. Requiring a Pulmonary visit is appropriate, but joining all matching visits is unnecessary.

2. The joins multiply rows

Each patient’s Pulmonary visits are combined with each of their 2025 ED visits.

For example, a patient with 3 Pulmonary visits and 4 ED visits produces 12 output rows, not one.

Important distinction: the scalar subquery’s count is not itself inflated by those joins. It independently counts ED visits and would return 4 on each of those 12 rows. The wrong result is the duplicated patient rows and missing zero-visit patients. Summing the repeated counts downstream would inflate totals.

3. SELECT * returns visit-level details

It includes columns from all three tables, even though the requested output is patient-level. It also produces repeated column names and unnecessarily wide rows.

Corrected query

Use EXISTS to identify Pulmonary patients without duplicating them, and count only their ED visits within a date range:

SELECT
    p.patient_id,
    p.mrn,
    p.first_name,
    p.last_name,
    (
        SELECT COUNT_BIG(*)
        FROM dbo.ed_visits AS e
        WHERE e.patient_id = p.patient_id
          AND e.arrival_time >= '20250101'
          AND e.arrival_time <  '20260101'
    ) AS ed_visits_2025
FROM dbo.patients AS p
WHERE EXISTS
(
    SELECT 1
    FROM dbo.clinic_visits AS c
    WHERE c.patient_id = p.patient_id
      AND c.clinic = 'Pulmonary'
)
ORDER BY
    ed_visits_2025 DESC,
    p.patient_id;


Assumes the tables use the dbo schema. Substitute the actual schema if different.

Why this is correct
One row per patient: the outer query reads only patients; EXISTS tests membership without adding rows.
Zero visits included: a scalar COUNT_BIG(*) aggregate returns 0 when no ED visits match.
All of 2025 included: the half-open interval includes January 1, 2025, through the end of December 31, regardless of fractional-second precision.
Stable ordering: patient_id breaks ties between equal counts.
No accidental deduplication: separate patients remain separate even if their names match.
Why the original is slow, and why this should improve it
Original issue	Effect	RewriteJoining every matching clinic visit to every matching ED visit	Potentially large intermediate result	EXISTS avoids row multiplication
YEAR(e.arrival_time) = 2025	Applying a function to the indexed timestamp prevents a straightforward seek on its date range	Direct timestamp comparisons allow an index range seek
ED visits referenced through both a join and a counting subquery	Logically redundant ED work	Only the counting reference remains
SELECT *	More data to read, carry, sort, and return	Returns only requested patient fields and count
Sorting duplicated, wide rows	Greater memory demand and possible spills	Sorts one narrow row per qualifying patient

A correlated subquery is not inherently slow. Here, it expresses a count per patient that your existing index can support well. The original problem is the combination of row multiplication, unnecessary ED joining, and non-seekable date filtering.

Indexes and verification

Your existing indexes are well suited to this rewrite:

IX_clinic_visits_clinic_patient (clinic, patient_id)
IX_ed_visits_patient_arrival    (patient_id, arrival_time)


The clinic index supports the Pulmonary membership check. The ED index supports seeking to a patient and then to that patient’s 2025 arrival-time range; no disposition or other ED columns are needed.

I would not add another index initially. If nearly all patients qualify, a plan that aggregates ED visits in bulk could outperform repeated patient-range seeks. The best choice depends on data distribution and the actual execution plan, not just table sizes.

To compare both versions in a test environment, enable the actual execution plan and run:

SET STATISTICS IO ON;
SET STATISTICS TIME ON;

-- Run the original and rewritten queries separately.

SET STATISTICS TIME OFF;
SET STATISTICS IO OFF;


Compare logical reads, CPU time, elapsed time, intermediate row counts, and sort spills. Validate these cases explicitly:

Pulmonary patient with no ED visits → one row, count 0
Patient with 3 Pulmonary visits and 4 ED visits in 2025 → one row, count 4
Pulmonary patient with ED visits only outside 2025 → one row, count 0
Patient without a Pulmonary visit → no row

The rewrite fixes the logical errors and enables efficient use of the supplied indexes. Actual runtime improvement needs measurement against your database.