## I-PASS handoff — as of January 12, 2021

*Based on the synthetic FHIR record’s latest encounter, a completed ambulatory well-child visit. Suggested verification steps below are distinguished from documented plans.* 

### I — Illness severity
**Provisionally stable, based on the encounter context; severity is not explicitly documented.** No acute diagnosis or escalation is recorded at this visit, and pain is 0/10. The structured record lacks a narrative examination, temperature, and oxygen saturation, so it does not establish a complete clinical assessment.  

### P — Patient summary
**Demetra94 Jaskolski867**, female, DOB February 7, 2017, nearly 4 years old at the last encounter. Active problems are **atopic dermatitis** and multiple confirmed allergies. Dermatitis remains active with a moisturizer-based skin-care plan; current skin findings are not described.   

Allergies include **cow’s milk**—moderate allergic angioedema and mild wheals; **latex**—mild wheals; **animal dander**—moderate rhinoconjunctivitis and cough; plus **wheat, mold, house dust mite, grass pollen, and tree pollen**, without reactions specified for those entries. 

Active medication orders list **fexofenadine 30-mg oral tablet** and **epinephrine auto-injector, 0.3 mL at 1 mg/mL**, both with only “Take as needed” instructions; administered doses and detailed frequency/route instructions are not supplied. Medication reconciliation and seasonal influenza immunization were completed at the last visit.  

Latest measurements: **weight 15.2 kg, height 101.1 cm, BP 119/79 mmHg, HR 86/min, RR 14/min**, pain 0/10. Prior rib fracture and otitis media are documented as resolved.    

### A — Action list
- **Documented ongoing plans:** moisturizer application for dermatitis; allergy education and food-allergy diet remain active/in progress.  
- **Suggested verification:** confirm actual home use, dose, route, and frequency of both PRN medications; verify the epinephrine device’s appropriateness for the recorded weight and caregiver understanding. The listed product strengths are not a complete administration plan.  
- **Suggested verification:** recheck BP and RR and obtain missing clinical context rather than assuming all vitals are normal. No repeat measurements or related assessment is documented at this encounter. 
- **Handoff gaps:** no pending tests, assigned follow-up tasks, or next appointment are documented in the supplied bundle.

### S — Situation awareness
**Key safety flags are the milk-associated angioedema and latex allergy.** Preserve these alerts during care and dietary planning. All allergy entries carry “low” criticality in FHIR, but the milk reaction is separately recorded as moderate angioedema; retain both details rather than interpreting “low” as no meaningful risk. No patient-specific emergency contingency instructions are documented, and the epinephrine order alone does not establish prior anaphylaxis.   synthetic_patient_fhir(1)

### S — Synthesis by receiver
**Proposed read-back—not a documented receiver response:** Nearly 4-year-old female following a routine well-child visit, with ongoing dermatitis and multiple allergies, especially milk-associated angioedema and latex sensitivity. Continue the recorded skin-care and allergy plans; verify PRN medication instructions and epinephrine device selection, recheck the recorded BP/RR, and clarify follow-up ownership. No pending testing is identified in the supplied record.