Here is the de-identified version of the synthetic clinical note with all HIPAA Safe Harbor identifiers removed and clinical details preserved:

De-Identified Clinical Note

SYNTHETIC TEST NOTE. FICTIONAL PATIENT, CREATED FOR THE CCHMC AI PILOT. NOT A REAL PERSON.

EMERGENCY DEPARTMENT PROVIDER NOTE
Patient: [NAME]        MRN: [MRN]        DOB: [DATE] (age 10)
Address: [ADDRESS]
Home phone: [PHONE]        Guardian email: [EMAIL]
Guardian: [NAME] (mother)        Health plan member ID: [HEALTH_PLAN_ID]        SSN on file: [SSN]
Date of service: [DATE] 14:35        Room: [ROOM]        Attending: [PROVIDER_NAME]

CHIEF COMPLAINT: Wheezing and cough for 2 days.

HISTORY OF PRESENT ILLNESS: 10-year-old boy with moderate persistent asthma presenting with 2 days of cough, wheeze and increased work of breathing after a cold. Mother reports albuterol use 4 times since yesterday evening with brief relief. He was seen at an urgent care on [DATE] and started on prednisolone, which he vomited twice. Low-grade temperature today. One prior PICU admission for asthma in 2023. No recent travel.

HOME MEDICATIONS:

Fluticasone HFA 44 mcg, 2 puffs twice daily
Albuterol HFA 90 mcg/puff, 2 puffs every 4 hours as needed
Cetirizine 10 mg by mouth once daily

ALLERGIES: Amoxicillin (hives). Peanut (anaphylaxis); carries an epinephrine auto-injector 0.3 mg.

VITAL SIGNS: Temp 37.8 C, HR 128, RR 32, BP 104/62, SpO2 91% on room air, weight 32.4 kg.

EXAM: Moderate distress, speaking in phrases. Diffuse expiratory wheeze, subcostal retractions, prolonged expiration. No stridor. Capillary refill under 2 seconds.

ASSESSMENT: Moderate asthma exacerbation, likely viral trigger.

PLAN:

1. Albuterol/ipratropium nebulizer x 3 back-to-back, then albuterol every 1-2 hours as needed.
2. Dexamethasone 0.6 mg/kg by mouth once (max 16 mg); 16 mg given at 15:05.
3. Reassess in 1 hour. Admit if SpO2 stays below 92% or work of breathing does not improve.
4. If discharged: albuterol 4 puffs every 4 hours for 48 hours, then as needed; continue fluticasone; second dexamethasone dose (16 mg) tomorrow.
5. Follow up with PCP [PROVIDER_NAME] ([CLINIC]) within 2-3 days.
6. School note provided for [SCHOOL] for [DATE]-[DATE].

Home nebulizer serial number [DEVICE_SERIAL_NUMBER] noted for equipment refill.
Patient portal: [URL] (last login from IP [IP_ADDRESS])

Electronically signed: [PROVIDER_NAME], [DATE] 16:10

Summary of Removed Identifiers

Removed Value	Replacement Tag	HIPAA Safe Harbor Category
Mateo Alvarez-Reyes	[NAME]	Names (patient)
00455812	[MRN]	Medical record numbers
03/14/2016	[DATE]	Dates directly related to an individual (DOB)
2214 Larkspur Ave, Apt 3B, Cincinnati, OH 45219	[ADDRESS]	Geographic subdivisions smaller than a state (street, apt, city, ZIP)
(513) 555-0147	[PHONE]	Telephone numbers
sofia.reyes88@examplemail.com	[EMAIL]	Electronic mail addresses
Sofia Reyes	[NAME]	Names (relative/guardian)
CXH-88412093	[HEALTH_PLAN_ID]	Health plan beneficiary numbers
000-12-3456	[SSN]	Social Security numbers
11/02/2026 (Date of service)	[DATE]	Dates directly related to an individual
ED-14	[ROOM]	Other unique identifying number/location (conservatively removed)
Hannah Whitaker, MD (Attending & signature)	[PROVIDER_NAME]	Names (provider; conservatively removed to prevent indirect re-identification)
10/30/2026	[DATE]	Dates directly related to an individual (urgent care visit)
Dr. Kevin O'Brien	[PROVIDER_NAME]	Names (provider; conservatively removed to prevent indirect re-identification)
Hyde Park Pediatrics	[CLINIC]	Geographic subdivision smaller than a state (neighborhood name) / organization
Walnut Hills Elementary	[SCHOOL]	Geographic subdivision smaller than a state / identifying institution
11/02-11/03/2026	[DATE]-[DATE]	Dates directly related to an individual (school excuse dates)
NB-2231-77Q	[DEVICE_SERIAL_NUMBER]	Device identifiers and serial numbers
https://mychart.example.org/patient/88412093	[URL]	Web Universal Resource Locators (URLs)
192.0.2.44	[IP_ADDRESS]	Internet Protocol (IP) address numbers
11/02/2026 (Signature)	[DATE]	Dates directly related to an individual

Notes on Retained Elements

Age (age 10 / 10-year-old): Retained because HIPAA Safe Harbor permits ages 89 and under.
Year (2023): Retained because HIPAA Safe Harbor permits the year alone for dates directly related to an individual.
Times of day (14:35, 15:05, 16:10): Retained as clinical/workflow timestamps without the accompanying calendar date.

Would you like me to also redact the timestamps or save this de-identified note to a downloadable text file?