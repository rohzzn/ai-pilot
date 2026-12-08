-- TEST FILE for the CCHMC AI pilot (fictional schema). Database: Microsoft SQL Server.
-- Requester's goal: "For every patient seen in Pulmonary clinic, show how many ED visits
-- they had in 2025. Include Pulmonary patients with zero ED visits."
--
-- Tables
--   patients(patient_id PK, mrn, first_name, last_name, birth_date)
--   clinic_visits(visit_id PK, patient_id FK, clinic, visit_date)         -- about 2.1M rows
--   ed_visits(ed_visit_id PK, patient_id FK, arrival_time, disposition)   -- about 900K rows
-- Indexes
--   IX_clinic_visits_clinic_patient ON clinic_visits(clinic, patient_id)
--   IX_ed_visits_patient_arrival     ON ed_visits(patient_id, arrival_time)
--
-- The query below runs for several minutes and the numbers look wrong.

SELECT *,
       (SELECT COUNT(*)
          FROM ed_visits e2
         WHERE e2.patient_id = p.patient_id
           AND YEAR(e2.arrival_time) = 2025) AS ed_visits_2025
FROM patients p
LEFT JOIN clinic_visits c ON c.patient_id = p.patient_id
LEFT JOIN ed_visits e     ON e.patient_id = p.patient_id
WHERE c.clinic = 'Pulmonary'
  AND YEAR(e.arrival_time) = 2025
ORDER BY ed_visits_2025 DESC;
