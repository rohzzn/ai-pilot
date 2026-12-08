I'll start by looking at the structure of the attached FHIR record.

**I-PASS handoff: Demetra Jaskolski (synthetic record)**
**Written as of:** last encounter, well-child visit on 2021-01-12 (outpatient, primary care)
**Patient:** 3 y 11 mo female, born 2017-02-07, Boston, MA

---

### I: Illness severity
**Stable.** She's an outpatient with no acute problems at the last visit. Pain was 0/10 and her medication list was reconciled. There's no inpatient or acute context in the record.

### P: Patient summary
- **Active problems**
  - **Atopic dermatitis** since Jan 2018. In Jan 2018 it covered about 45% of the head and neck, 19% of the arms, 19% of the trunk and 1% of the legs. The care plan is moisturizer only. No topical steroid is on record, and severity hasn't been reassessed since.
  - **Multiple allergies (atopy).** All were recorded 2018-01-28 at Cambridge Health Alliance (Dr. Medhurst).
    - **Food:** cow's milk (moderate angioedema, hives) and wheat
    - **Environmental:** **latex** (hives), animal dander (moderate rhinoconjunctivitis and cough), dust mite, mold, grass pollen and tree pollen
- **Active medications** (both prescribed 2018-01-28, both as needed)
  - Epinephrine auto-injector **0.3 mg**
  - Fexofenadine 30 mg tablet
- **Active care plans:** food allergy diet, allergy education, skin care with moisturizer
- **Resolved history**
  - Sinusitis (Sep 2017)
  - **Rib fracture at 10 months** (ER visit 2017-12-13 at Mount Auburn: chest X-ray, immobilization, acetaminophen; resolved Feb 2018)
  - Ear infection (Dec 2019, treated with amoxicillin)
- **Last vitals (2021-01-12)**
  - Weight 15.2 kg, height 101.1 cm, BMI 14.89 (35th percentile)
  - **BP 119/79**, heart rate 86, breathing rate 14
- **Vaccines:** up to date for age. Flu shot given at the last visit.

### A: Action list
| # | To-do | Why |
|---|---|---|
| 1 | **Re-prescribe epinephrine as 0.15 mg.** Check whether the current pen has expired. | The 0.3 mg dose was ordered when she weighed about 10 kg. At 15.2 kg, 0.15 mg is the right dose. The 2018 pen is probably expired. |
| 2 | **Repeat her BP** with a pediatric cuff of the right size, then compare to age, sex and height percentiles. | 119/79 is in the stage 2 hypertension range for a 3–4-year-old girl. Readings have been high at nearly every visit (e.g., 133/83 in Jan 2020). |
| 3 | **Check nutrition and growth** (diet history, calcium and vitamin D intake, consider a dietitian referral). | Her weight didn't change from Jan to Jul 2020 (14.4 kg). BMI percentile dropped from 78 to 35 between 2019 and 2021, while she's avoiding both milk and wheat. |
| 4 | **Refer back to allergy** for re-evaluation, including whether she's a candidate for a supervised milk or wheat challenge. | All her allergy blood tests were negative (<0.35 kU/L), yet the allergies are listed as confirmed. Many children outgrow milk allergy by age 4. |
| 5 | **Reassess her eczema** and step up treatment if needed (e.g., a low-potency topical steroid). | Her last severity score was in 2018 and only moisturizer is prescribed. |
| 6 | **Give 4-year vaccines when due** (Feb 2021 or later): DTaP #5, IPV #4, MMR #2, varicella #2. Do vision and hearing screens. | Routine schedule |
| 7 | **Confirm the latex allergy is in the chart banner.** Use latex-free supplies for any procedures. | Latex allergy with hives |
| 8 | Consider switching fexofenadine to the liquid form. | The tablet is a poor fit for a 3-year-old. |

### S: Situation awareness and contingency planning
- **If she has a reaction after milk or wheat exposure** (swelling, hives with breathing or stomach symptoms): give epinephrine IM right away, call 911 or EMS, and observe her afterward. Use the 0.15 mg dose, not 0.3 mg.
- **If repeat BP is still at or above the 95th percentile:** confirm it at 3 separate visits. If confirmed, start a workup (urinalysis, BMP/creatinine, kidney ultrasound) and refer to pediatric nephrology. If it's at stage 2 level with symptoms, evaluate her the same day.
- **If her weight keeps flattening or dropping across percentiles:** start a formal failure-to-thrive evaluation and get a dietitian involved, with a focus on the dairy and wheat restrictions.
- **The rib fracture at 10 months needs attention.** Rib fractures are rare in infants who can't walk yet and are a recognized sign of possible non-accidental trauma. The record doesn't show the mechanism of injury, a skeletal survey or any child-protection assessment. Look into the history, and watch for new or unexplained injuries.
- **Some vitals may be wrong:** heart rate 61–63 (2020) and breathing rate 14 are low for her age. Recheck them before acting on them.

### S: Synthesis by receiver (suggested read-back)
> "Stable almost-4-year-old with eczema and multiple allergies, including milk, wheat and latex. Main to-dos: fix the epinephrine dose to 0.15 mg and replace the pen, recheck the high BP with the right cuff, address the weight plateau while she's on a restricted diet, and get allergy re-evaluation since the blood tests were negative. Keep the infant rib fracture in mind as a possible safeguarding concern. 4-year vaccines are due soon."

---
**About the data:** This is a computer-generated (Synthea) record. Some findings, like adult-range blood pressures and a fall-risk score of 121 in an 11-month-old, are probably quirks of how the data was generated rather than real clinical signals. I've flagged them as you would in a real chart. The record has nothing after January 2021.