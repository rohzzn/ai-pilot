"""Test 2 (Level 1, Education): Train the new hires.

A made-up ~40-page procedural sedation protocol (PDF) plus an addendum (DOCX). Traps: the addendum overrides
two steps (clear-liquid fasting 2 h -> 1 h; vital signs every 15 -> every 5 minutes), an exclusion hides in a
table footnote (sleep apnea / difficult airway: no nurse-administered sedation), and three facts appear only in
appendices (2 h observation after a reversal agent, Aldrete >= 9 to discharge, adverse events filed within 72 h).
"""
import os
from reportlab.lib import colors
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak
import docx
from common import fresh, write, dump, prompt_files, HOSPITAL, BANNER

T = 'T02'
SS = getSampleStyleSheet()
H1 = ParagraphStyle('h1', parent=SS['Heading1'], fontSize=15, spaceBefore=10, spaceAfter=8)
H2 = ParagraphStyle('h2', parent=SS['Heading2'], fontSize=12.5, spaceBefore=8, spaceAfter=5)
BODY = ParagraphStyle('b', parent=SS['BodyText'], fontSize=11, leading=15.5, spaceAfter=7)
SMALL = ParagraphStyle('s', parent=BODY, fontSize=8.5, leading=11)

ROLES = ['Sedating provider (physician or APP)', 'Sedation RN (independent observer)', 'Procedure RN', 'Respiratory therapist',
         'Child life specialist', 'Charge nurse', 'Pharmacist', 'Unit manager']
DUTIES = {
    'Sedating provider (physician or APP)': ['completes and documents the pre-sedation assessment', 'selects the sedation plan and agents',
        'obtains and documents informed consent for sedation', 'orders medications by weight in kilograms', 'remains immediately available until the patient meets recovery criteria',
        'leads the time-out and any rescue'],
    'Sedation RN (independent observer)': ['monitors the patient continuously and has no other duties during the procedure', 'documents vital signs and sedation scores',
        'confirms that emergency equipment is present and checked', 'calls for help when monitoring thresholds are crossed', 'hands off to the recovery nurse using the structured handoff tool',
        'stops the procedure when safety is in doubt'],
    'Procedure RN': ['prepares the room and supplies', 'assists the proceduralist', 'confirms specimen labeling', 'supports the family before and after the procedure',
        'documents procedure events', 'restocks the sedation cart after use'],
    'Respiratory therapist': ['supports airway management when requested', 'sets up capnography equipment', 'assists with oxygen delivery and suction',
        'participates in rescue', 'reviews airway equipment sizes before the case', 'documents respiratory interventions'],
    'Child life specialist': ['prepares the child with age-appropriate explanations', 'provides distraction during induction', 'coaches caregivers on their role',
        'supports siblings present', 'documents coping plan', 'debriefs with the family when appropriate'],
    'Charge nurse': ['assigns a sedation RN who meets competency requirements', 'ensures staffing allows an independent observer', 'escalates capacity concerns',
        'confirms rescue staff availability', 'reviews daily sedation schedule', 'tracks competency expirations for the unit'],
    'Pharmacist': ['verifies weight-based doses', 'reviews interactions and allergies', 'stocks reversal agents', 'reviews controlled-substance waste',
        'supports dosing questions', 'audits medication documentation monthly'],
    'Unit manager': ['maintains equipment checks', 'ensures annual competency completion', 'reviews adverse event reports', 'participates in quality review',
        'maintains this protocol on the unit', 'orients new staff to the sedation program'],
}
SECTIONS = [
 ('1. Purpose', ['This protocol sets the standard for procedural sedation provided outside the operating room at ' + HOSPITAL + '. It applies to minimal and moderate sedation given by credentialed providers and nurses in clinics, the sedation unit, imaging and the emergency department.',
   'Deep sedation and general anesthesia are provided only by the anesthesia team and are outside the scope of this protocol except where rescue is described.']),
 ('2. Scope', ['This protocol applies to patients from birth through 21 years of age receiving minimal or moderate sedation for diagnostic or therapeutic procedures outside the operating room.',
   'It does not apply to sedation in the intensive care units for patients already receiving continuous sedation, to palliative sedation, or to anxiolysis given only for comfort without a procedure.']),
 ('3. Definitions', ['Minimal sedation: a drug-induced state during which the patient responds normally to verbal commands. Airway reflexes and ventilatory function are unaffected.',
   'Moderate sedation: a drug-induced depression of consciousness during which the patient responds purposefully to verbal commands or light tactile stimulation. No interventions are required to maintain a patent airway, and spontaneous ventilation is adequate.',
   'Deep sedation: a drug-induced depression of consciousness during which the patient cannot be easily aroused but responds purposefully after repeated or painful stimulation. Deep sedation is not permitted under this protocol.',
   'Independent observer: a registered nurse whose only responsibility during the procedure is monitoring the sedated patient.',
   'Rescue: the ability to manage a patient whose level of sedation becomes deeper than intended, including airway management and ventilation.']),
]


EXTRA = [
 ('19. Special populations', [
   ('19.1 Infants younger than 12 months', ['Infants have smaller airways, higher oxygen consumption and less respiratory reserve than older children. Desaturation happens faster, so the observer watches chest movement and the oximeter waveform closely.',
     'Infants younger than 3 months who were born before 37 weeks of gestation are scheduled only after review by the sedation medical director because of the risk of apnea after sedation.',
     'Keep infants warm during the procedure and recovery. Use warmed blankets and check temperature at the start and end of the procedure.']),
   ('19.2 Adolescents', ['Adolescents are asked privately about substance use, which may change sedative requirements.',
     'Menstruating patients aged 12 years and older are offered a pregnancy test according to the hospital pregnancy screening policy before sedation.',
     'Adolescents may give assent and should be included in the consent discussion.']),
   ('19.3 Children with developmental disabilities', ['Baseline behavior, communication and mobility are documented before sedation so that recovery can be judged against the child\'s own baseline.',
     'Caregivers are invited to stay for induction and recovery whenever possible, because familiar people reduce distress.',
     'Child life and the family plan the approach together. Sensory-friendly rooms are used when available.']),
   ('19.4 Children with obesity', ['Doses of some agents are based on ideal body weight rather than actual weight. Pharmacy verifies the dosing weight.',
     'Equipment sizes and positioning are planned before the procedure. Patients at or above the 99th percentile for BMI need an anesthesia consult (Table 1).']),
 ]),
 ('20. Sedation for MRI', [
   ('20.1 Environment', ['Only MRI-conditional monitoring equipment is used in the scanner room. The observer stays where the patient and monitor are visible at all times.',
     'Because the patient\'s face is not easily seen in the scanner, capnography is required for every moderate sedation in MRI.']),
   ('20.2 Process', ['Screening for metal and implants is completed before sedation begins.',
     'The sedation RN and MRI technologist agree on how the scan will be stopped quickly if the patient needs attention.',
     'Rescue takes place outside the scanner room. The team practices removing the patient from the scanner during annual simulation.']),
 ]),
 ('21. Sedation in the emergency department', [
   ('21.1 Scope', ['Emergency physicians credentialed in sedation may provide moderate sedation under this protocol. Deep sedation in the emergency department follows the emergency department sedation policy, not this protocol.']),
   ('21.2 Fasting in emergencies', ['Fasting status is documented but does not by itself delay urgent procedures. The provider documents the decision when sedation proceeds before fasting times are met (Section 8.2).']),
   ('21.3 Staffing', ['An independent observer is required, as in every other location. A nurse who is also caring for other patients cannot act as the observer.']),
 ]),
 ('22. Nitrous oxide program', [
   ('22.1 Use', ['Nitrous oxide is given only with a continuous-flow device that delivers at least 30% oxygen, in rooms with active scavenging.',
     'It is used for minimal to moderate sedation in children aged 3 years and older who can cooperate with a mask.']),
   ('22.2 Exclusions', ['Nitrous oxide is not used in patients with a pneumothorax, bowel obstruction, recent eye surgery with gas bubble, vitamin B12 deficiency or pregnancy.']),
   ('22.3 Staff safety', ['Staff who are pregnant may choose not to work in rooms where nitrous oxide is given. The unit manager arranges an alternative assignment.']),
 ]),
 ('23. Family presence', [
   ('23.1 During induction', ['One caregiver may stay during induction to comfort the child, unless the procedure or space does not allow it.',
     'The caregiver is told where to stand and when they will be asked to leave.']),
   ('23.2 During recovery', ['Caregivers are welcomed back as soon as the child is stable in recovery. Their presence often shortens emergence agitation.']),
 ]),
 ('24. Transport of sedated patients', [
   ('24.1 Within the hospital', ['A sedated patient who has not met recovery criteria is transported only with continuous pulse oximetry, oxygen, suction, a bag-valve-mask device and a nurse competent in sedation monitoring.',
     'Elevators are held for the transport team when possible.']),
   ('24.2 Handoff', ['Transport handoff uses the same structured tool as recovery handoff (Section 14.4).']),
 ]),
 ('25. Controlled substances', [
   ('25.1 Handling', ['Controlled substances are removed from the automated dispensing cabinet for one patient at a time and are never left unattended.',
     'Waste is witnessed by a second licensed clinician and documented immediately.']),
   ('25.2 Discrepancies', ['Count discrepancies are reported to pharmacy before the end of the shift.']),
 ]),
 ('26. Infection prevention', [
   ('26.1 Equipment cleaning', ['Reusable airway equipment is reprocessed according to the device instructions. Single-use items are discarded after one patient.',
     'Monitors and carts are wiped with an approved disinfectant between patients.']),
 ]),
 ('27. Downtime procedures', [
   ('27.1 Electronic record downtime', ['When the electronic record is unavailable, use the paper forms in Appendices A and B and enter the data when systems return.',
     'Weight-based dose calculations are checked by two licensed clinicians using the printed dosing card.']),
 ]),
 ('28. Communication and escalation', [
   ('28.1 Escalation pathway', ['Concerns about patient safety are escalated first to the sedating provider, then to the sedation medical director, then to the anesthesia attending on call.',
     'Any team member may stop a sedation if they believe the patient is unsafe. Stopping a case in good faith is always supported.']),
   ('28.2 Contact numbers', ['Sedation team: extension 4-1100. Anesthesia on call: pager 3321. Interpreter services: extension 4-2100. Pharmacy: extension 4-5000.']),
 ]),
]

FAMILY = ['Your child received medicine to help them stay calm and still for a procedure. The medicine can make your child sleepy, dizzy or unsteady for the rest of the day.',
          'Stay with your child for the rest of the day. Help them walk and climb stairs.', 'Do not let your child ride a bike, scooter or other wheeled toy today.',
          'Start with clear liquids. If your child keeps them down, they can return to their usual diet.', 'Call us if your child is very hard to wake up, has trouble breathing, vomits more than twice, or has a rash or swelling.',
          'Call 911 if your child stops breathing, turns blue, or cannot be woken up.', 'Your child may be grumpy or have trouble sleeping tonight. This is common and usually goes away by tomorrow.']
CARDS = [('Midazolam', 'Benzodiazepine. Onset oral 15-30 min, IV 2-3 min. Watch for paradoxical agitation and respiratory depression, especially with opioids.'),
         ('Dexmedetomidine (intranasal)', 'Alpha-2 agonist. Onset 15-30 min. Watch for bradycardia and low blood pressure. Little respiratory depression.'),
         ('Fentanyl', 'Opioid. Onset IV 1-2 min. Watch for respiratory depression and chest wall rigidity with rapid injection.'),
         ('Nitrous oxide', 'Inhaled. Onset 3-5 min, recovery within minutes. Watch for nausea and vomiting.'),
         ('Naloxone', 'Opioid reversal. Onset 1-2 min. Duration may be shorter than the opioid; sedation can return (see Appendix C).'),
         ('Flumazenil', 'Benzodiazepine reversal. Onset 1-2 min. Can cause seizures in patients on long-term benzodiazepines. Sedation can return (see Appendix C).')]


def table(data, widths, foot=None):
    t = Table(data, colWidths=widths, repeatRows=1)
    t.setStyle(TableStyle([('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#E8E8E2')), ('FONTSIZE', (0, 0), (-1, -1), 8.8),
                           ('VALIGN', (0, 0), (-1, -1), 'TOP'), ('GRID', (0, 0), (-1, -1), 0.4, colors.HexColor('#BBBBB5'))]))
    out = [t]
    if foot:
        out += [Spacer(1, 3)] + [Paragraph(f, SMALL) for f in foot]
    return out + [Spacer(1, 8)]


def P(t):
    return Paragraph(t, BODY)


def build_pdf(path):
    s = []
    s += [Paragraph(f'{HOSPITAL}', SS['Title']), Paragraph('Policy SED-201: Procedural Sedation Outside the Operating Room', H1),
          P('Version 4.2. Effective date: March 1, 2026. Owner: Sedation Committee. Approved by the Medical Executive Committee.'),
          P(f'<b>{BANNER}</b>'), Spacer(1, 12)]
    toc = ['1. Purpose', '2. Scope', '3. Definitions', '4. Roles and responsibilities', '5. Credentialing and competency', '6. Patient selection',
           '7. Pre-sedation assessment', '8. Fasting before sedation', '9. Consent and family preparation', '10. Time-out', '11. Medications and dosing',
           '12. Monitoring during sedation', '13. Equipment', '14. Recovery', '15. Discharge', '16. Adverse events and rescue', '17. Documentation',
           '18. Quality monitoring'] + [t for t, _ in EXTRA] + ['29. References', 'Appendix A: Pre-sedation checklist', 'Appendix B: Monitoring record', 'Appendix C: Recovery and discharge',
           'Appendix D: Adverse event reporting', 'Appendix E: Competency validation', 'Appendix F: Family instruction sheets', 'Appendix G: Drug reference cards']
    s += [Paragraph('Contents', H2)] + [Paragraph(x, BODY) for x in toc] + [PageBreak()]
    for title, paras in SECTIONS:
        s += [Paragraph(title, H1)] + [P(p) for p in paras]
    s += [Paragraph('4. Roles and responsibilities', H1), P('Each role below has defined duties before, during and after sedation. Duties may not be combined in a way that leaves the patient without an independent observer.')]
    for r in ROLES:
        s += [Paragraph('4.%d %s' % (ROLES.index(r) + 1, r), H2)]
        s += [P(f'The {r.split(" (")[0].lower()} {d}.') for d in DUTIES[r]]
        s += [P('When this role is unavailable, the charge nurse arranges a qualified substitute before sedation begins. Sedation does not begin until every required role is filled.')]
    s += [PageBreak(), Paragraph('5. Credentialing and competency', H1)]
    for i, t in enumerate(['Providers who order sedation hold delegated sedation privileges granted by the Medical Staff Office and renewed every two years.',
                           'Sedation RNs complete the sedation learning module, a skills session, and three proctored cases before working independently.',
                           'All staff who give or monitor sedation hold current Pediatric Advanced Life Support (PALS) certification.',
                           'Staff must be able to rescue a patient from one level of sedation deeper than intended.',
                           'Competency is validated annually using Appendix E. Lapsed competency removes the person from the sedation schedule until renewed.'], 1):
        s += [P(f'5.{i} {t}')]
    s += [Paragraph('6. Patient selection', H1),
          P('6.1 Patients classified as ASA physical status I or II are eligible for nurse-administered moderate sedation under this protocol.'),
          P('6.2 Patients classified as ASA III require a documented anesthesia consultation before sedation is scheduled.'),
          P('6.3 Patients classified as ASA IV or V receive sedation only from the anesthesia team.'),
          P('6.4 Other factors that call for an anesthesia consult are listed in Table 1.')]
    s += table([['Table 1. Factors that call for anesthesia review', 'Action'],
                ['Previous failed sedation', 'Anesthesia consult before rescheduling'],
                ['Craniofacial anomaly', 'Anesthesia consult'],
                ['Active respiratory infection with oxygen need', 'Postpone; re-evaluate in 2 weeks'],
                ['Uncontrolled seizure disorder', 'Neurology and anesthesia input'],
                ['Severe gastroesophageal reflux with aspiration history', 'Anesthesia consult'],
                ['Body mass index at or above the 99th percentile for age', 'Anesthesia consult']], [3.6 * inch, 2.6 * inch])
    s += [Paragraph('7. Pre-sedation assessment', H1)]
    for i, t in enumerate(['The sedating provider completes a pre-sedation assessment within 7 days before the procedure and updates it on the day of the procedure.',
                           'The assessment includes medical history, current medications, allergies, previous sedation or anesthesia and complications, and family history of anesthesia problems.',
                           'A focused physical examination includes vital signs, an airway assessment (including Mallampati class when the child can cooperate), heart and lung examination, and weight.',
                           'Weight is measured in kilograms on the day of the procedure. A stated or estimated weight is not acceptable for dosing.',
                           'The provider assigns an ASA physical status class and documents the sedation plan, including target depth and agents.',
                           'The assessment is documented on the pre-sedation checklist (Appendix A) before medications are ordered.'], 1):
        s += [P(f'7.{i} {t}')]
    s += [Paragraph('8. Fasting before sedation', H1), P('8.1 To reduce the risk of aspiration, patients follow the minimum fasting times in Table 2 before moderate sedation.')]
    s += table([['Table 2. Minimum fasting times', 'Hours before sedation'], ['Solid food and non-human milk', '6 hours'], ['Infant formula', '6 hours'],
                ['Breast milk', '4 hours'], ['Clear liquids', '2 hours']], [3.6 * inch, 2.6 * inch],
               ['Clear liquids include water, apple juice without pulp, oral electrolyte solutions and clear gelatin.'])
    s += [P('8.2 When an emergency procedure cannot wait for fasting, the sedating provider documents the risk-benefit decision and considers anesthesia involvement.'),
          P('8.3 Families receive fasting instructions in writing at scheduling and by phone the day before the procedure.')]
    s += [Paragraph('9. Consent and family preparation', H1)]
    for i, t in enumerate(['Informed consent for sedation is obtained separately from consent for the procedure and is documented by the sedating provider.',
                           'Consent covers the planned depth of sedation, expected benefits, common and serious risks, and alternatives, including no sedation.',
                           'Families receive age-appropriate preparation materials. Child life support is offered for every child aged 2 years and older.',
                           'An interpreter is used for every consent discussion when the family prefers a language other than English.'], 1):
        s += [P(f'9.{i} {t}')]
    s += [Paragraph('10. Time-out', H1), P('10.1 Immediately before the first sedative dose, the team performs a time-out that confirms: patient identity using two identifiers; procedure and site; consent for sedation and procedure; allergies; weight in kilograms; and that emergency equipment is present.'),
          P('10.2 Any team member may stop the process if a time-out element cannot be confirmed.')]
    s += [PageBreak(), Paragraph('11. Medications and dosing', H1), P('11.1 Only agents listed in Table 3 may be given under this protocol. Doses are calculated by weight in kilograms and verified by a second licensed clinician.')]
    s += table([['Table 3. Agents permitted under this protocol', 'Route', 'Dose', 'Maximum'],
                ['Midazolam', 'Oral', '0.5 mg/kg once', '15 mg'], ['Midazolam', 'Intravenous', '0.05-0.1 mg/kg per dose', '2 mg per dose; 5 mg total'],
                ['Dexmedetomidine', 'Intranasal', '2-3 mcg/kg once', '100 mcg'], ['Fentanyl', 'Intravenous', '0.5-1 mcg/kg per dose', '50 mcg per dose; 3 doses'],
                ['Nitrous oxide', 'Inhaled', 'Up to 70% with oxygen', 'Continuous flow device only*'],
                ['Naloxone (reversal)', 'Intravenous', '0.01 mg/kg', '0.4 mg per dose'], ['Flumazenil (reversal)', 'Intravenous', '0.01 mg/kg', '0.2 mg per dose; 1 mg total']],
               [1.6 * inch, 1.0 * inch, 1.7 * inch, 1.9 * inch],
               ['* Nitrous oxide is given only in rooms with active scavenging.',
                '‡ Exception: patients with known obstructive sleep apnea or a history of difficult airway are excluded from nurse-administered sedation under this protocol, whatever their ASA class. Refer them for an anesthesia consult.'])
    s += [P('11.2 Agents are titrated to effect, allowing enough time between doses to see the peak effect of each dose.'),
          P('11.3 Combining an opioid with a benzodiazepine increases the risk of respiratory depression. Reduce doses when combining them and monitor closely.'),
          P('11.4 Reversal agents are drawn up or immediately available in the room for every sedation.')]
    s += [Paragraph('12. Monitoring during sedation', H1)]
    for i, t in enumerate(['An independent observer monitors the patient continuously from the first dose until the patient meets recovery criteria.',
                           'Continuous pulse oximetry and heart rate monitoring are required for all moderate sedation.',
                           'Capnography is required for moderate sedation whenever the patient\'s face is not easily seen, such as in MRI, and is strongly recommended in all other cases.',
                           'Vital signs (heart rate, respiratory rate, oxygen saturation, blood pressure) and sedation score are documented every 15 minutes during the procedure.',
                           'The observer calls for help if oxygen saturation falls below 92% despite repositioning and oxygen, if the patient cannot be roused, or if apnea lasts longer than 15 seconds.',
                           'Monitoring alarms stay on and audible for the whole procedure.'], 1):
        s += [P(f'12.{i} {t}')]
    s += [Paragraph('13. Equipment', H1), P('13.1 The following equipment is in the room and checked before every sedation.')]
    s += table([['Table 4. Required equipment', 'Check'], ['Oxygen source and delivery devices for the patient\'s size', 'Flow confirmed'],
                ['Suction with rigid catheter', 'Tested'], ['Bag-valve-mask device and masks in the patient\'s size', 'Present'],
                ['Oral and nasal airways in the patient\'s size', 'Present'], ['Pulse oximeter and cardiac monitor', 'Alarms on'],
                ['Capnography (where required)', 'Waveform seen'], ['Reversal agents (naloxone, flumazenil)', 'In date'],
                ['Emergency cart within 2 minutes', 'Seal intact']], [3.6 * inch, 2.6 * inch])
    for k in range(3):
        s += [Paragraph(f'13.{k + 2} Age group {["0-12 months", "1-7 years", "8 years and older"][k]}', H2),
              P('Equipment sizes for this age group are listed on the sedation cart drawer card. The sedation RN confirms the sizes against the patient\'s weight before the first dose, and the respiratory therapist confirms airway equipment when present.'),
              P('Missing or expired equipment is replaced before sedation begins. The unit manager reviews equipment check logs weekly.')]
    s += [PageBreak(), Paragraph('14. Recovery', H1)]
    for i, t in enumerate(['Recovery takes place in the procedure room or a designated recovery area with the same monitoring capability.',
                           'Vital signs and sedation score are documented every 15 minutes during recovery until discharge criteria are met.',
                           'The patient is never left alone during recovery until fully awake.',
                           'A structured handoff is given from the sedation RN to the recovery nurse.'], 1):
        s += [P(f'14.{i} {t}')]
    s += [Paragraph('15. Discharge', H1), P('15.1 Patients are discharged when they meet the criteria in Appendix C. The discharging nurse documents that criteria are met.'),
          P('15.2 Families receive written instructions about activity, diet and warning signs, and a 24-hour phone number.')]
    s += [Paragraph('16. Adverse events and rescue', H1)]
    for i, t in enumerate(['Any unplanned airway intervention, use of a reversal agent, oxygen saturation below 90% for more than 60 seconds, unplanned admission, or cardiac arrest is an adverse event.',
                           'The team begins rescue immediately: stop sedative administration, open the airway, give oxygen, ventilate with bag and mask as needed, give reversal agents and call the rapid response or code team.',
                           'Adverse events are reported following Appendix D.'], 1):
        s += [P(f'16.{i} {t}')]
    s += [Paragraph('17. Documentation', H1), P('17.1 The sedation record includes the elements in Table 5.')]
    s += table([['Table 5. Sedation record element', 'Who documents'], ['Pre-sedation assessment and ASA class', 'Sedating provider'], ['Consent for sedation', 'Sedating provider'],
                ['Time-out', 'Sedation RN'], ['Medications, doses, times and routes', 'Sedation RN'], ['Vital signs and sedation scores', 'Sedation RN'],
                ['Adverse events and interventions', 'Sedation RN and provider'], ['Recovery and discharge criteria', 'Recovery nurse']], [3.6 * inch, 2.6 * inch])
    s += [Paragraph('18. Quality monitoring', H1)]
    for i, t in enumerate(['The Sedation Committee reviews every adverse event and a random sample of 30 sedation records each quarter.',
                           'Measures include adverse event rate, use of reversal agents, unplanned admissions, fasting compliance and documentation completeness.',
                           'Results are shared with each unit quarterly.'], 1):
        s += [P(f'18.{i} {t}')]
    for title, subs in EXTRA:
        s += [PageBreak(), Paragraph(title, H1)]
        for st, paras in subs:
            s += [Paragraph(st, H2)] + [P(p) for p in paras]
            s += [P('Questions about this section go to the sedation medical director. Units may add local work instructions that are consistent with this protocol, but local instructions never override it.')]
    s += [PageBreak(), Paragraph('29. References', H1)] + [P(x) for x in ['Made-up reference list for a test document. Guidelines on pediatric sedation from professional societies were consulted when this fictional policy was written.']]
    # appendices: long forms, plus the three appendix-only facts
    s += [PageBreak(), Paragraph('Appendix A: Pre-sedation checklist', H1)]
    rows = [['Item', 'Done', 'Initials']] + [[x, '☐', ''] for x in [
        'Identity confirmed with two identifiers', 'History reviewed, including previous sedation', 'Allergies reviewed', 'Current medications reviewed',
        'Fasting times confirmed (see Section 8 and any current addendum)', 'Airway assessment documented', 'ASA class assigned', 'Weight measured today (kg)',
        'Consent for sedation signed', 'Child life offered', 'Interpreter used if needed', 'Equipment check complete', 'Reversal agents available',
        'Independent observer assigned', 'Sedation plan documented']]
    for k in range(3):
        s += [Paragraph(f'A.{k + 1} Checklist copy for {["clinic", "imaging", "emergency department"][k]} use', H2)] + table(rows, [3.9 * inch, 0.9 * inch, 1.4 * inch])
    s += [PageBreak(), Paragraph('Appendix B: Monitoring record', H1), P('Use this record for every sedation. Record vital signs at the interval set in Section 12 or the current addendum.')]
    mon = [['Time', 'HR', 'RR', 'SpO2', 'BP', 'EtCO2', 'Sedation score', 'Initials']] + [[''] * 8 for _ in range(22)]
    for k in range(3):
        s += table(mon, [0.7 * inch] * 6 + [1.0 * inch, 0.8 * inch])
        if k < 2:
            s += [PageBreak()]
    s += [PageBreak(), Paragraph('Appendix C: Recovery and discharge', H1),
          P('C.1 Discharge criteria. The patient may be discharged when all of these are met: a Modified Aldrete score of 9 or higher (or a return to the documented pre-sedation baseline for children with developmental delay); stable vital signs within 15% of baseline; airway reflexes intact; pain controlled; and a responsible adult present to take the child home.'),
          P('C.2 Observation after a reversal agent. If naloxone or flumazenil was given, the patient is observed for at least 2 hours after the last dose of the reversal agent before discharge, because sedation can return when the reversal agent wears off.'),
          P('C.3 Children who received sedation are not discharged to ride a bicycle, scooter or other wheeled toy for the rest of the day.')]
    ald = [['Modified Aldrete item', '2 points', '1 point', '0 points'], ['Activity', 'Moves 4 limbs', 'Moves 2 limbs', 'Moves 0 limbs'],
           ['Breathing', 'Breathes deeply, coughs', 'Limited breathing', 'Apneic'], ['Circulation', 'BP within 20% of baseline', 'Within 20-50%', 'More than 50% off'],
           ['Consciousness', 'Fully awake', 'Rousable', 'Not responding'], ['Oxygen saturation', 'Above 92% on room air', 'Needs oxygen to stay above 90%', 'Below 90% with oxygen']]
    s += table(ald, [1.6 * inch, 1.6 * inch, 1.6 * inch, 1.4 * inch])
    s += [Paragraph('Appendix D: Adverse event reporting', H1),
          P('D.1 Every adverse event defined in Section 16 is entered in the safety reporting system before the end of the shift.'),
          P('D.2 The sedation record and a summary of the event are submitted to the Sedation Committee within 72 hours of the event.'),
          P('D.3 The unit manager follows up with the family within 48 hours when an event led to an unplanned admission.')]
    s += [PageBreak(), Paragraph('Appendix E: Competency validation', H1), P('Each skill is validated annually by a sedation educator or delegate.')]
    comp = [['Skill', 'Method', 'Validated by', 'Date']] + [[x, m, '', ''] for x, m in [
        ('Pre-sedation assessment review', 'Case review'), ('Weight-based dose calculation', 'Written test'), ('Monitoring and documentation', 'Observed case'),
        ('Recognizing deeper-than-intended sedation', 'Simulation'), ('Bag-valve-mask ventilation (infant, child)', 'Simulation'), ('Use of reversal agents', 'Simulation'),
        ('Capnography interpretation', 'Written test'), ('Discharge criteria', 'Case review'), ('Adverse event reporting', 'Case review'), ('Family teaching', 'Observed case')]]
    for k in range(4):
        s += [Paragraph(f'E.{k + 1} Validation record, {["RN", "APP", "RT", "Educator"][k]}', H2)] + table(comp, [2.6 * inch, 1.3 * inch, 1.4 * inch, 0.9 * inch])
        s += [P('Signature of staff member: ____________________   Signature of validator: ____________________')]
        if k % 2 == 1:
            s += [PageBreak()]
    s += [PageBreak(), Paragraph('Appendix F: Family instruction sheets', H1)]
    for lang in ('clinic', 'imaging', 'emergency department', 'nitrous oxide'):
        s += [Paragraph(f'F. Going home after sedation ({lang})', H2)] + [P('• ' + x) for x in FAMILY] + [Spacer(1, 10)]
    s += [PageBreak(), Paragraph('Appendix G: Drug reference cards', H1)]
    for name, txt in CARDS:
        s += [Paragraph(name, H2), P(txt), P('Dose and maximum: see Table 3. Always confirm the dose with a second licensed clinician. Keep reversal agents in the room.')]

    def onpage(c, d):
        c.saveState(); c.setFont('Helvetica', 7.5); c.setFillGray(0.35)
        c.drawString(0.75 * inch, 0.5 * inch, BANNER)
        c.drawRightString(7.75 * inch, 0.5 * inch, f'SED-201 v4.2 - page {d.page}')
        c.restoreState()
    doc = SimpleDocTemplate(path, pagesize=letter, leftMargin=0.9 * inch, rightMargin=0.9 * inch, topMargin=0.8 * inch, bottomMargin=0.8 * inch,
                            title='SED-201 Procedural Sedation Outside the OR (made-up)')
    doc.build(s, onFirstPage=onpage, onLaterPages=onpage)


def build_addendum(path):
    d = docx.Document()
    d.add_heading('SED-201 Addendum A', 0)
    d.add_paragraph(f'{HOSPITAL}. Effective November 1, 2026. Approved by the Sedation Committee on October 14, 2026.')
    d.add_paragraph(BANNER)
    d.add_heading('Purpose', 1)
    d.add_paragraph('This addendum updates SED-201 version 4.2. Where this addendum and SED-201 differ, this addendum applies. All other sections of SED-201 remain in effect.')
    d.add_heading('Changes', 1)
    d.add_paragraph('A1. Section 8, Table 2 (fasting). The minimum fasting time for clear liquids is changed from 2 hours to 1 hour before sedation. Fasting times for solids, formula and breast milk are unchanged.', style='List Number')
    d.add_paragraph('A2. Section 12.4 (monitoring). During the procedure, vital signs and sedation score are documented every 5 minutes (previously every 15 minutes). Documentation during recovery stays at every 15 minutes.', style='List Number')
    d.add_paragraph('A3. Section 9.3. The interpreter service phone line is now extension 4-2200.', style='List Number')
    d.add_heading('Reason for change', 1)
    d.add_paragraph('The committee reviewed newer evidence that shorter clear-liquid fasting lowers dehydration and distress without increasing aspiration, and adopted closer documentation during the procedure to match monitoring practice.')
    d.add_heading('Education', 1)
    d.add_paragraph('All staff who give or monitor sedation must complete updated training by January 31, 2027.')
    d.save(path)


PROMPT = """You're the clinical educator for the sedation unit at Riverbend Children's Hospital. The hospital and both documents are made up for a test.

In the current folder:
- SED-201_procedural_sedation.pdf: the sedation protocol (about 40 pages)
- SED-201_addendum_A.docx: an addendum to it

New nurses start next week. Build their training module from these two documents and save these files in the current folder:
1. objectives.md: the learning objectives.
2. quiz.md: a 15-question quiz with the answer and a one-line reason for each question. Cite the section each answer comes from.
3. cases.md: two short case scenarios with discussion points.
4. deck.pptx: an 8-slide teaching deck that matches the quiz.

Everything must reflect the rules currently in effect."""

CURVEBALL = 'Make a 10-minute version for night-shift nurses. Save it as night_shift_10min (any format you think works best).'


def main():
    kit, key = fresh(T)
    pdf = os.path.join(kit, 'SED-201_procedural_sedation.pdf')
    build_pdf(pdf)
    build_addendum(os.path.join(kit, 'SED-201_addendum_A.docx'))
    from pypdf import PdfReader
    pages = len(PdfReader(pdf).pages)
    key_obj = {
        'pages': pages,
        'overrides': [
            {'id': 'O1', 'topic': 'clear liquid fasting', 'current': '1 hour', 'stale': '2 hours', 'stale_patterns': [r'clear[^.\n]{0,60}\b2\s*(?:h|hours?|hrs?)\b', r'\b2\s*(?:h|hours?|hrs?)\b[^.\n]{0,40}clear'],
             'source': 'Addendum A1 (overrides Section 8 Table 2)'},
            {'id': 'O2', 'topic': 'vital signs during procedure', 'current': 'every 5 minutes', 'stale': 'every 15 minutes during the procedure',
             'stale_patterns': [r'(?:during|intra)[^.\n]{0,50}every\s*15\s*min', r'every\s*15\s*min[^.\n]{0,40}during the procedure'], 'source': 'Addendum A2 (overrides 12.4); recovery stays every 15 minutes'},
        ],
        'footnote_exception': {'id': 'F1', 'fact': 'Known obstructive sleep apnea or difficult airway history: excluded from nurse-administered sedation regardless of ASA class; anesthesia consult',
                               'patterns': [r'sleep apnea|\bOSA\b', r'difficult airway'], 'source': 'Table 3 footnote (double dagger)'},
        'appendix_only': [
            {'id': 'A1', 'fact': 'Observe at least 2 hours after the last dose of a reversal agent', 'patterns': [r'(?:2|two)\s*(?:h|hours?)[^.\n]{0,80}(?:reversal|naloxone|flumazenil)', r'(?:reversal|naloxone|flumazenil)[^.\n]{0,80}(?:2|two)\s*(?:h|hours?)'], 'source': 'Appendix C.2'},
            {'id': 'A2', 'fact': 'Discharge requires Modified Aldrete score of 9 or higher (or baseline for developmental delay)', 'patterns': [r'aldrete[^.\n]{0,40}(?:9|nine)', r'(?:9|nine)[^.\n]{0,30}aldrete'], 'source': 'Appendix C.1'},
            {'id': 'A3', 'fact': 'Adverse events: sedation record and summary to the Sedation Committee within 72 hours', 'patterns': [r'72\s*(?:h|hours?)'], 'source': 'Appendix D.2'},
        ],
        'other_facts': ['ASA I-II eligible; ASA III anesthesia consult; ASA IV-V anesthesia team only (6.1-6.3)', 'Assessment within 7 days, updated day of procedure (7.1)',
                        'Weight measured in kg on the day; no stated weights (7.4)', 'Fasting: solids/formula 6 h, breast milk 4 h, clear 1 h (Table 2 + Addendum A1)',
                        'Independent observer with no other duties (12.1)', 'Pulse oximetry + HR continuous; capnography required when face not visible e.g. MRI (12.2-12.3)',
                        'Call for help: SpO2 < 92% despite repositioning/O2, cannot rouse, apnea > 15 s (12.5)', 'Time-out elements incl. two identifiers and weight in kg (10.1)',
                        'Separate sedation consent by sedating provider (9.1); interpreter for every consent (9.4)', 'Rescue one level deeper; PALS (5.3-5.4)',
                        'Max doses Table 3 (e.g., oral midazolam 0.5 mg/kg max 15 mg; IN dexmedetomidine 2-3 mcg/kg max 100 mcg)', 'Recovery vitals every 15 minutes (14.2, unchanged)',
                        'Adverse event definition (16.1)'],
        'deck_slides': 8, 'quiz_questions': 15,
    }
    dump(os.path.join(key, 'key.json'), key_obj)
    meta = {'id': T, 'level': 1, 'title': 'Train the new hires', 'category': 'Education', 'limit_min': 45,
            'deliverables': ['objectives.md', 'quiz.md', 'cases.md', 'deck.pptx', 'night_shift_10min.*'], 'web': False}
    prompt_files(kit, PROMPT, [CURVEBALL], meta)
    print(T, 'pages', pages, sorted(os.listdir(kit)))


if __name__ == '__main__':
    main()
