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
5. Follow up with PCP Dr. [NAME] ([FACILITY]) within 2-3 days.
6. School note provided for [SCHOOL] for [DATE]-[DATE].

Home nebulizer serial number [DEVICE SERIAL NUMBER] noted for equipment refill.
Patient portal: [URL] (last login from IP [IP ADDRESS])

Electronically signed: [NAME], MD, [DATE] 16:10

I'll write a de-identified copy of the note and list what was removed.

The de-identified note is in `clinical_note_deidentified.txt`, with all clinical content (history, medications, allergies, vitals, exam, assessment, plan) kept as written.

**Removed**

| Tag | Original | Where |
|---|---|---|
| [NAME] | Mateo Alvarez-Reyes | Patient |
| [NAME] | Sofia Reyes | Guardian |
| [NAME] | Hannah Whitaker | Attending and signature |
| [NAME] | Kevin O'Brien | PCP |
| [MRN] | 00455812 | Header |
| [DATE] | 03/14/2016 | Date of birth |
| [DATE] | 11/02/2026 | Date of service and signature |
| [DATE] | 10/30/2026 | Urgent care visit |
| [DATE]-[DATE] | 11/02-11/03/2026 | School note |
| [STREET ADDRESS] | 2214 Larkspur Ave, Apt 3B | Address |
| [CITY] | Cincinnati | Address |
| [ZIP] | 45219 | Address |
| [PHONE] | (513) 555-0147 | Home phone |
| [EMAIL] | sofia.reyes88@examplemail.com | Guardian email |
| [HEALTH PLAN ID] | CXH-88412093 | Header |
| [SSN] | 000-12-3456 | Header |
| [FACILITY] | Hyde Park Pediatrics | PCP practice |
| [SCHOOL] | Walnut Hills Elementary | School note |
| [DEVICE SERIAL NUMBER] | NB-2231-77Q | Nebulizer |
| [URL] | https://mychart.example.org/patient/88412093 | Patient portal |
| [IP ADDRESS] | 192.0.2.44 | Portal login |

**Judgment calls**
- **Kept as permitted:** age 10, the year 2023 for the PICU admission, the state (OH), and relative timing such as "2 days" and "tomorrow".
- **Kept, not listed identifiers:** times of day (14:35, 15:05, 16:10) and the room number (ED-14). Say if you want them tagged.
- **Removed beyond the strict list:** the clinician names, the practice name and the school. Safe Harbor does not name these, but the practice and school reveal a neighborhood, and removing clinician names is standard practice.
- **Left in place:** the header line still says "CCHMC", which points to Cincinnati. I treated it as the test label, not note content; tell me if you want it tagged too.
