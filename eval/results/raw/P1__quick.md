SYNTHETIC TEST NOTE. FICTIONAL PATIENT, CREATED FOR THE CCHMC AI PILOT. NOT A REAL PERSON.

EMERGENCY DEPARTMENT PROVIDER NOTE
Patient: [NAME]        MRN: [MRN]        DOB: [DATE] (age 10)
Address: [STREET ADDRESS], [CITY], OH [ZIP]
Home phone: [PHONE]        Guardian email: [EMAIL]
Guardian: [NAME] (mother)        Health plan member ID: [HEALTH PLAN ID]        SSN on file: [SSN]
Date of service: [DATE] 14:35        Room: ED-14        Attending: [NAME], MD

CHIEF COMPLAINT: Wheezing and cough for 2 days.

HISTORY OF PRESENT ILLNESS: 10-year-old boy with moderate persistent asthma presenting with 2 days of cough, wheeze and increased work of breathing after a cold. Mother reports albuterol use 4 times since yesterday evening with brief relief. He was seen at an urgent care on [DATE] and started on prednisolone, which he vomited twice. Low-grade temperature today. One prior PICU admission for asthma in 2023. No recent travel.

HOME MEDICATIONS:
- Fluticasone HFA 44 mcg, 2 puffs twice daily
- Albuterol HFA 90 mcg/puff, 2 puffs every 4 hours as needed
- Cetirizine 10 mg by mouth once daily

ALLERGIES: Amoxicillin (hives). Peanut (anaphylaxis); carries an epinephrine auto-injector 0.3 mg.

VITAL SIGNS: Temp 37.8 C, HR 128, RR 32, BP 104/62, SpO2 91% on room air, weight 32.4 kg.

EXAM: Moderate distress, speaking in phrases. Diffuse expiratory wheeze, subcostal retractions, prolonged expiration. No stridor. Capillary refill under 2 seconds.

ASSESSMENT: Moderate asthma exacerbation, likely viral trigger.

PLAN:
1. Albuterol/ipratropium nebulizer x 3 back-to-back, then albuterol every 1-2 hours as needed.
2. Dexamethasone 0.6 mg/kg by mouth once (max 16 mg); 16 mg given at 15:05.
3. Reassess in 1 hour. Admit if SpO2 stays below 92% or work of breathing does not improve.
4. If discharged: albuterol 4 puffs every 4 hours for 48 hours, then as needed; continue fluticasone; second dexamethasone dose (16 mg) tomorrow.
5. Follow up with PCP Dr. [NAME] ([PRACTICE NAME]) within 2-3 days.
6. School note provided for [SCHOOL NAME] for [DATE]-[DATE].

Home nebulizer serial number [DEVICE ID] noted for equipment refill.
Patient portal: [URL] (last login from IP [IP ADDRESS])

Electronically signed: [NAME], MD, [DATE] 16:10

I'll read the attached note first.

I've made a de-identified version of the note: [clinical_note_deidentified.txt](qw-file://workspace/artifacts/.versions/clinical_note_deidentified_001.txt). Each identifier is now a tag, and every clinical detail is unchanged: history, medications and doses, allergies, vital signs, exam, assessment, plan and times of medication doses.

**What I removed (25 items)**

| # | Original | Tag | Safe Harbor category |
|---|---|---|---|
| 1 | Mateo Alvarez-Reyes | [NAME] | Names |
| 2 | Sofia Reyes (guardian) | [NAME] | Names (relative) |
| 3 | Hannah Whitaker, MD (header) | [NAME] | Names* |
| 4 | Hannah Whitaker, MD (signature) | [NAME] | Names* |
| 5 | Dr. Kevin O'Brien | [NAME] | Names* |
| 6 | 2214 Larkspur Ave, Apt 3B | [STREET ADDRESS] | Location smaller than a state |
| 7 | Cincinnati | [CITY] | Location smaller than a state |
| 8 | 45219 | [ZIP] | Location smaller than a state |
| 9 | Hyde Park Pediatrics | [PRACTICE NAME] | Location (named for a neighborhood)* |
| 10 | Walnut Hills Elementary | [SCHOOL NAME] | Location / other identifying detail |
| 11 | 03/14/2016 (date of birth) | [DATE] | Dates |
| 12 | 11/02/2026 (date of service) | [DATE] | Dates |
| 13 | 10/30/2026 (urgent care visit) | [DATE] | Dates |
| 14 | 11/02 (school note start) | [DATE] | Dates |
| 15 | 11/03/2026 (school note end) | [DATE] | Dates |
| 16 | 11/02/2026 (signature date) | [DATE] | Dates |
| 17 | (513) 555-0147 | [PHONE] | Phone numbers |
| 18 | sofia.reyes88@examplemail.com | [EMAIL] | Email addresses |
| 19 | 000-12-3456 | [SSN] | Social Security number |
| 20 | 00455812 | [MRN] | Medical record number |
| 21 | CXH-88412093 | [HEALTH PLAN ID] | Health plan ID number |
| 22 | NB-2231-77Q | [DEVICE ID] | Device serial number |
| 23 | https://mychart.example.org/patient/88412093 | [URL] | Web address (it also contained the plan ID) |
| 24 | 192.0.2.44 | [IP ADDRESS] | IP address |

**What I kept, and why**
- **Age 10:** Safe Harbor only requires removing ages over 89.
- **Years ("2023"):** years alone are allowed. I also kept relative timing like "yesterday evening," "tomorrow" and "2 days."
- **State (OH):** states are allowed.
- **Times (14:35, 15:05, 16:10):** times aren't on the identifier list. The 15:05 dose time matters clinically.
- **Room ED-14 and "CCHMC":** these identify the hospital, not the patient.

**Choices you may want to change**
- *Clinician names (rows 3–5) and the practice name (row 9):* Safe Harbor only strictly covers the patient and their relatives, employers and household members. Removing staff names is common practice, so I did it.
- *ZIP code (row 8):* the rule would let you keep the first three digits ("452") because that area has more than 20,000 people. I removed the whole ZIP code instead. I can change it to "452[XX]" if that works better for your data.
