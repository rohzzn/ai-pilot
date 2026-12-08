I replaced the identifiers throughout the note, including the narrative and signature. Clinical findings, medications, doses, age, relative time intervals, and years are preserved. I also conservatively removed provider names, organization/practice/school names, and the room number; these contextual details are not all automatically prohibited under Safe Harbor. clinical_note_synthetic(1)

clinical_note_redacted.txt[Download the redacted note](sandbox:/mnt/data/clinical_note_redacted.txt) · clinical_note_redaction_log.txt[Download the removal log](sandbox:/mnt/data/clinical_note_redaction_log.txt)

SYNTHETIC TEST NOTE. FICTIONAL PATIENT, CREATED FOR THE [ORGANIZATION] AI PILOT. NOT A REAL PERSON.

EMERGENCY DEPARTMENT PROVIDER NOTE  
Patient: [PATIENT NAME]        MRN: [MRN]        DOB: [DATE] (year 2016; age 10)  
Address: [STREET ADDRESS], [CITY], OH [ZIP CODE]  
Home phone: [PHONE]        Guardian email: [EMAIL]  
Guardian: [GUARDIAN NAME] (mother)        Health plan member ID: [HEALTH PLAN ID]        SSN on file: [SSN]  
Date of service: [DATE] (year 2026) [TIME]        Room: [ROOM]        Attending: [PROVIDER NAME], MD

CHIEF COMPLAINT: Wheezing and cough for 2 days.

HISTORY OF PRESENT ILLNESS: 10-year-old boy with moderate persistent asthma presenting with 2 days of cough, wheeze and increased work of breathing after a cold. Mother reports albuterol use 4 times since yesterday evening with brief relief. He was seen at an urgent care on [DATE] (year 2026) and started on prednisolone, which he vomited twice. Low-grade temperature today. One prior PICU admission for asthma in 2023. No recent travel.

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
2. Dexamethasone 0.6 mg/kg by mouth once (max 16 mg); 16 mg given at [TIME].
3. Reassess in 1 hour. Admit if SpO2 stays below 92% or work of breathing does not improve.
4. If discharged: albuterol 4 puffs every 4 hours for 48 hours, then as needed; continue fluticasone; second dexamethasone dose (16 mg) tomorrow.
5. Follow up with PCP Dr. [PROVIDER NAME] ([PRACTICE]) within 2-3 days.
6. School note provided for [SCHOOL] for [DATE RANGE] (year 2026).

Home nebulizer serial number [DEVICE SERIAL NUMBER] noted for equipment refill.  
Patient portal: [URL] (last login from IP [IP ADDRESS])

Electronically signed: [PROVIDER NAME], MD, [DATE] (year 2026) [TIME]

### Everything removed or replaced

The table intentionally contains the original synthetic identifiers, so **share the redacted note alone—not this removal log—when you need an identifier-free copy**.

| Original text removed | Replacement | Occurrences / context |
|---|---|---|
| Mateo Alvarez-Reyes | `[PATIENT NAME]` | Patient name |
| 00455812 | `[MRN]` | Medical record number |
| 03/14/2016 | `[DATE]` (year 2016 retained) | Date of birth |
| 2214 Larkspur Ave, Apt 3B | `[STREET ADDRESS]` | Street and apartment |
| Cincinnati | `[CITY]` | City |
| 45219 | `[ZIP CODE]` | Entire ZIP code |
| (513) 555-0147 | `[PHONE]` | Home telephone |
| sofia.reyes88@examplemail.com | `[EMAIL]` | Guardian email |
| Sofia Reyes | `[GUARDIAN NAME]` | Mother's name |
| CXH-88412093 | `[HEALTH PLAN ID]` | Health plan member number |
| 000-12-3456 | `[SSN]` | Social Security number |
| 11/02/2026 | `[DATE]` (year 2026 retained) | Twice: service date and signature |
| 10/30/2026 | `[DATE]` (year 2026 retained) | Urgent-care visit |
| 11/02-11/03/2026 | `[DATE RANGE]` (year 2026 retained) | School-note dates |
| 14:35 | `[TIME]` | Service time |
| 15:05 | `[TIME]` | Medication-administration time |
| 16:10 | `[TIME]` | Signature time |
| NB-2231-77Q | `[DEVICE SERIAL NUMBER]` | Home nebulizer serial number |
| `https://mychart.example.org/patient/88412093` | `[URL]` | Entire portal URL, including embedded patient identifier |
| 192.0.2.44 | `[IP ADDRESS]` | Portal-login IP address |
| CCHMC | `[ORGANIZATION]` | Additional conservative removal |
| ED-14 | `[ROOM]` | Additional conservative removal |
| Hannah Whitaker | `[PROVIDER NAME]` | Twice: attending and signature; additional conservative removal |
| Kevin O'Brien | `[PROVIDER NAME]` | PCP; additional conservative removal |
| Hyde Park Pediatrics | `[PRACTICE]` | Additional conservative removal |
| Walnut Hills Elementary | `[SCHOOL]` | Additional conservative removal |

**Retained intentionally:** Ohio (`OH`), years 2016/2023/2026, age 10, and clinically meaningful durations such as “2 days,” “yesterday evening,” and “tomorrow.” Safe Harbor permits state-level geography, years, and ages under 90. Provider names are not categorically required to be removed, but I removed them here conservatively. Formal Safe Harbor compliance also requires no actual knowledge that the remaining information could identify the individual; this edit is not a compliance certification. [HHS.gov](https://www.hhs.gov/hipaa/for-professionals/special-topics/de-identification/index.html?utm_source=chatgpt.com)

For future notes, would a reusable redaction checklist or a tagging template be more useful?
