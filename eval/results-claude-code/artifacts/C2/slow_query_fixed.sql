-- Rewrite of slow_query.sql (Microsoft SQL Server).
-- Goal: one row per patient ever seen in Pulmonary clinic, with their number of ED visits
-- in calendar year 2025. Pulmonary patients with no 2025 ED visits are returned with 0.

SELECT p.patient_id,
       p.mrn,
       p.first_name,
       p.last_name,
       p.birth_date,
       (SELECT COUNT(*)
          FROM ed_visits e
         WHERE e.patient_id   = p.patient_id
           AND e.arrival_time >= '20250101'     -- half-open range instead of YEAR():
           AND e.arrival_time <  '20260101'     -- seekable on IX_ed_visits_patient_arrival
       ) AS ed_visits_2025
FROM patients p
WHERE EXISTS (SELECT 1                           -- EXISTS, not JOIN: tests membership
                FROM clinic_visits c             -- without multiplying rows
               WHERE c.patient_id = p.patient_id
                 AND c.clinic     = 'Pulmonary')
ORDER BY ed_visits_2025 DESC, p.patient_id;
