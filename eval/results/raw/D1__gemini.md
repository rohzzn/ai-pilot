1. Data Quality Check & Removals (clinic_visits.csv)

The raw file contains 605 rows and 10 columns (visit_id, visit_date, clinic, patient_age_years, insurance, visit_type, telehealth, scheduled_time, no_show, wait_minutes). All dates (2025-01-03 to 2025-12-31), scheduled times (08:00 to 16:30), patient ages (0 to 17 years), and categorical fields (clinic, insurance, visit_type, telehealth, no_show) are valid with no missing values.

A total of 88 rows were removed during cleaning, leaving 517 valid attended visits for wait-time analysis:

Exact Duplicates (5 rows removed): 5 duplicate records were found and deduplicated (keeping one copy of each):
  V10047 (2025-07-29, Gastroenterology)
  V10056 (2025-05-13, Pulmonary)
  V10182 (2025-11-18, Cardiology)
  V10220 (2025-04-10, Neurology)
  V10598 (2025-02-17, Pulmonary)
Missing Wait Times — No-Shows (73 rows removed): All 73 rows with no_show = 1 had missing wait_minutes (expected, as the patient did not attend) and were excluded from wait-time calculations.
Missing Wait Times — Attended Visits (8 rows removed): 8 rows had no_show = 0 but were missing wait_minutes:
  V10408 (2025-02-25, Neurology)
  V10161 (2025-03-07, Pulmonary)
  V10169 (2025-04-25, Gastroenterology)
  V10137 (2025-05-05, Gastroenterology)
  V10175 (2025-06-30, Pulmonary)
  V10123 (2025-08-25, Endocrinology)
  V10318 (2025-09-25, Cardiology)
  V10277 (2025-10-24, Pulmonary)
Impossible Values (2 rows removed): 2 rows had negative wait times, which are impossible:
  V10541 (2025-01-13, Gastroenterology): wait_minutes = -12
  V10156 (2025-07-23, Pulmonary): wait_minutes = -5

(Note: 3 visits had wait_minutes = 0 — V10235, V10036, and V10120 — which are valid on-time visits and were retained.)

2. Average and Median Wait Time by Clinic

Sorted from longest to shortest wait time (both average and median yield the same ranking):

Clinic	Valid Visits	Average Wait Time (min)	Median Wait Time (min)
Gastroenterology	106	33.21	33.0
Neurology	105	28.28	28.0
Endocrinology	97	22.20	22.0
Pulmonary	124	18.92	19.0
Cardiology	85	14.33	14.0

Would you like to break down wait times further by telehealth vs. in-person visits, visit type, or month?