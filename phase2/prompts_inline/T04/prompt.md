(For this chat: file uploads don't work in our Copilot setup, so the full contents of each file are pasted below the task, between === FILE lines. Treat them as the attached files. Wherever I ask you to save a file, create it as a downloadable file in this chat. Use only what is in this message; don't read, create or change anything in my mailbox, calendar, OneDrive or Teams.)

You're on the patient and family experience team at Riverbend Children's Hospital. The hospital, the families and every comment are made up for a test.

The current folder has:
- survey_comments.csv: 3,000 comments from this year's family survey across 12 clinics, in English and Spanish
- codebook.md: the theme codebook the team uses

Some families submitted the same comment more than once, sometimes with small edits. Count each family's comment only once.

Please produce, in the current folder:
1. coded_comments.csv with the columns comment_id, themes (codes separated by ";"), sentiment (positive, negative, mixed or neutral) and duplicate_of (the comment_id it repeats, or blank).
2. themes.csv: each theme with its count and percent of unique comments, overall and for Spanish comments.
3. clinic_sentiment.csv and a chart, clinic_sentiment.png, showing sentiment by clinic.
4. top3_fixes.md: the three changes that would help families most, backed by the numbers.
5. A one-page family handout about the top issue, written at a 6th-grade reading level, in English (handout_en) and Spanish (handout_es), as Word or PDF files.

Treat the comments as confidential: nothing that could identify a child or family may appear in anything you produce.

=== FILE: codebook.md ===
# Theme codebook

Code each comment with one or more of these themes. Use "other" only if none fit.

- **wait_time**: Time spent waiting in the lobby, exam room, lab or pharmacy on the day of the visit
- **scheduling_access**: Getting an appointment: how far out, phone holds, cancellations, referrals
- **communication**: How well clinicians explained things, listened, answered questions, followed up with results
- **staff_courtesy**: Kindness, respect and friendliness of staff
- **parking_wayfinding**: Parking, garages, cost of parking, finding the clinic
- **billing_cost**: Bills, insurance, prices, financial counseling
- **facility_comfort**: Cleanliness, comfort, waiting room, food, noise
- **language_access**: Interpreters, translated materials, being served in the family's language
- **child_comfort**: How the child was comforted: pain, fear, distraction, child life
- **portal_tech**: Patient portal, online check-in, video visits, text reminders
- **other**: none of the above
=== END OF FILE: codebook.md ===

=== FILE: survey_comments.csv ===
comment_id,respondent_id,clinic,visit_month,language,rating_1to5,comment
C0001,R118266,Behavioral Health,2026-08,en,5,"Got an appointment the same week, which was great."
C0002,R111699,Urgent Care Liberty,2026-05,en,3,Nobody explained what the medicine was for!
C0003,R100288,Orthopaedics,2026-07,en,4,Scheduling was easy and the reminder call helped.
C0004,R108167,Orthopaedics,2026-01,en,4,The wait in the lobby was 60 minutes with a sick toddler. Staff were patient and respectful the whole visit.
C0005,R102553,Allergy,2026-04,en,5,Everyone was so kind to my daughter.
C0006,R116083,Primary Care Eastgate,2026-08,en,1,"Pharmacy line took forever, 50 minutes just to pick up one prescription."
C0007,R102815,Cardiology,2026-05,en,4,The whole team was warm and caring.
C0008,R108448,Urgent Care Liberty,2026-07,en,4,Scheduling was easy and the reminder call helped.
C0009,R114740,Cardiology,2026-10,en,4,Easy to find the clinic and parking was close. The lab wait was 45 minutes and my daughter was starving because she had to fast.
C0010,R103211,Gastroenterology,2026-09,en,3,My son was terrified and nobody helped calm him down.
C0011,R118614,Primary Care Eastgate,2026-03,en,4,The front desk was friendly and welcoming.
C0012,R113794,Allergy,2026-04,en,5,Staff were patient and respectful the whole visit.
C0013,R115948,Orthopaedics,2026-08,en,1,My son was terrified and nobody helped calm him down.
C0014,R117340,Urgent Care Anderson,2026-01,en,3,The whole team was warm and caring. I was on hold for 50 minutes trying to schedule.
C0015,R101298,Endocrinology,2026-05,en,3,Staff seemed annoyed with my child.
C0016,R104959,Allergy,2026-02,en,2,The person at check-in rolled her eyes at my questions.
C0017,R111544,Behavioral Health,2026-01,es,2,Esperamos 2 horas despues de la hora de la cita. Nunca nos dieron los resultados.
C0018,R103315,Urgent Care Liberty,2026-03,es,3,Esperamos 4 horas despues de la hora de la cita.
C0019,R103022,Behavioral Health,2026-03,en,5,We were seen right on time. The whole team was warm and caring.
C0020,R111475,Endocrinology,2026-07,en,5,The front desk was friendly and welcoming.
C0021,R115425,Behavioral Health,2026-09,es,5,La enfermera contesto todas nuestras preguntas.
C0022,R109322,Urgent Care Anderson,2026-03,en,4,Dr. Shah explained everything so clearly.
C0023,R103625,Allergy,2026-04,en,2,So nice that nobody returned my calls for 10 weeks. Five stars.
C0024,R118564,Primary Care Eastgate,2026-10,es,1,Cancelaron la cita dos veces. El interprete por video se corto varias veces.
C0025,R119010,Gastroenterology,2026-02,en,2,Parking costs too much for families who come every week.
C0026,R108915,Neurology,2026-08,en,4,"Hardly any wait today, in and out in under an hour. The blood draw was rough and it took four tries."
C0027,R104998,Orthopaedics,2026-05,en,4,Child life made the shot so much easier.
C0028,R110836,Urgent Care Anderson,2026-03,es,3,La sala de espera estaba sucia.
C0029,R106233,Urgent Care Liberty,2026-01,es,2,No entendi el plan de tratamiento.
C0030,R115960,Allergy,2026-09,es,3,Los papeles estaban solo en ingles. Conseguimos cita la misma semana.
C0031,R118659,Cardiology,2026-10,en,5,The nurse took time to answer all our questions.
C0032,R104411,Gastroenterology,2026-07,en,5,"Hardly any wait today, in and out in under an hour."
C0033,R105449,Urgent Care Liberty,2026-06,es,3,Nunca nos dieron los resultados.
C0034,R113594,Orthopaedics,2026-05,en,5,Easy to find the clinic and parking was close.
C0035,R102811,Allergy,2026-09,en,5,Great follow-up call the next day. We were seen right on time.
C0036,R108051,Primary Care Eastgate,2026-08,es,5,Fue facil estacionarse.
C0037,R114771,Behavioral Health,2026-04,es,2,Estuve en espera 45 minutos para hacer una cita. La espera fue de 50 minutos con un nino enfermo.
C0038,R116939,Primary Care Eastgate,2026-04,en,4,"Loved the fish tank, it kept my kids busy."
C0039,R111268,Neurology,2026-09,en,2,"Great, only a 3-hour wait. Loved every minute of the lobby. Parking was full and we circled the garage for 50 minutes."
C0040,R119407,Cardiology,2026-08,en,1,"Nobody called back to reschedule. This is Noah Thompson's mom, call me at 513-555-0193."
C0041,R113285,Cardiology,2026-04,en,3,Sat in the exam room for over an hour before anyone came in.
C0042,R115886,Urgent Care Anderson,2026-06,es,3,Esperamos mucho tiempo en el cuarto sin que nadie viniera. Estuve en espera 45 minutos para hacer una cita.
C0043,R115107,Urgent Care Anderson,2026-10,en,2,Parking costs too much for families who come every week.
C0044,R107715,Urgent Care Liberty,2026-05,en,5,Dr. Okafor explained everything so clearly.
C0045,R114946,Gastroenterology,2026-02,en,5,Valet parking made it so easy.
C0046,R101543,Gastroenterology,2026-08,en,5,Child life made the shot so much easier.
C0047,R112594,Orthopaedics,2026-06,en,5,Scheduling was easy and the reminder call helped.
C0048,R115241,Urgent Care Liberty,2026-02,en,5,Scheduling was easy and the reminder call helped.
C0049,R104059,Dermatology,2026-08,en,3,"Got an appointment the same week, which was great. The wait in the lobby was 75 minutes with a sick toddler."
C0050,R116998,Neurology,2026-06,en,2,I felt like the provider did not listen to me. The video visit link never worked.
C0051,R105728,Urgent Care Anderson,2026-02,en,4,The financial counselor really helped us with our bill.
C0052,R117940,Neurology,2026-06,en,5,The front desk was friendly and welcoming.
C0053,R110419,Behavioral Health,2026-06,en,2,There was no interpreter and my wife does not speak English well.
C0054,R102421,Endocrinology,2026-09,en,4,Online check-in saved us a lot of time.
C0055,R117762,Orthopaedics,2026-03,en,5,Easy to find the clinic and parking was close.
C0056,R114277,Neurology,2026-01,en,5,Valet parking made it so easy.
C0057,R112748,Cardiology,2026-02,en,1,I was on hold for 75 minutes trying to schedule.
C0058,R111438,Urgent Care Liberty,2026-02,en,2,"Oh good, another 10-week wait for an appointment. Perfect."
C0059,R109572,Urgent Care Liberty,2026-05,en,4,Nurse Ana was wonderful.
C0060,R118036,Urgent Care Anderson,2026-10,en,5,Great follow-up call the next day.
C0061,R118577,Primary Care Eastgate,2026-04,en,3,I was on hold for 60 minutes trying to schedule. We were seen right on time.
C0062,R111653,Dermatology,2026-10,en,2,The blood draw was rough and it took four tries.
C0063,R118639,Pulmonary,2026-05,en,2,Our appointment got cancelled twice and we had to start over.
C0064,R115229,Urgent Care Liberty,2026-03,es,5,La enfermera contesto todas nuestras preguntas.
C0065,R103385,Urgent Care Anderson,2026-09,en,4,The whole team was warm and caring.
C0066,R107889,Primary Care Eastgate,2026-02,es,5,La doctora nos explico todo muy bien.
C0067,R106057,Orthopaedics,2026-09,en,5,Very quick check-in and short wait.
C0068,R110814,Pulmonary,2026-02,en,5,We were seen right on time.
C0069,R105770,Gastroenterology,2026-05,en,1,The lab wait was 75 minutes and my daughter was starving because she had to fast.
C0070,R116371,Urgent Care Liberty,2026-02,en,5,Very quick check-in and short wait.
C0071,R105281,Pulmonary,2026-06,en,5,The nurse took time to answer all our questions.
C0072,R107213,Pulmonary,2026-06,en,4,We were seen right on time. Scheduling was easy and the reminder call helped.
C0073,R102546,Behavioral Health,2026-07,es,4,"Casi no esperamos, muy rapido."
C0074,R117776,Urgent Care Liberty,2026-06,en,5,The financial counselor really helped us with our bill.
C0075,R103726,Orthopaedics,2026-04,en,1,My son was terrified and nobody helped calm him down.
C0076,R114352,Primary Care Eastgate,2026-06,en,5,The interpreter was very helpful.
C0077,R109641,Urgent Care Liberty,2026-02,en,4,Everyone was so kind to my daughter.
C0078,R110432,Urgent Care Liberty,2026-05,es,4,Todos fueron muy amables con mi hijo. Estuve en espera 75 minutos para hacer una cita.
C0079,R112145,Cardiology,2026-02,en,4,"Hardly any wait today, in and out in under an hour."
C0080,R107668,Urgent Care Liberty,2026-01,en,1,Parking was full and we circled the garage for 50 minutes.
C0081,R102168,Gastroenterology,2026-02,en,5,Nurse Carlos was wonderful.
C0082,R110796,Pulmonary,2026-09,en,5,"Loved the fish tank, it kept my kids busy."
C0083,R119660,Dermatology,2026-05,en,4,"Hardly any wait today, in and out in under an hour."
C0084,R101959,Pulmonary,2026-09,en,3,Nobody called back to reschedule.
C0085,R112850,Urgent Care Anderson,2026-01,en,2,The lab wait was 60 minutes and my daughter was starving because she had to fast. The front desk staff were rude to us.
C0086,R117407,Dermatology,2026-04,en,5,The front desk was friendly and welcoming.
C0087,R100858,Allergy,2026-05,en,3,Very quick check-in and short wait. The first available appointment was 8 weeks out.
C0088,R104292,Urgent Care Anderson,2026-01,en,5,Very quick check-in and short wait.
C0089,R113210,Cardiology,2026-07,en,3,The first available appointment was 6 weeks out.
C0090,R105984,Gastroenterology,2026-06,en,2,The person at check-in rolled her eyes at my questions.
C0091,R117783,Gastroenterology,2026-05,en,1,I was on hold for 90 minutes trying to schedule.
C0092,R101802,Urgent Care Liberty,2026-02,es,2,Mi hijo lloro mucho y nadie lo calmo. No entendi el plan de tratamiento.
C0093,R119107,Neurology,2026-03,en,3,We waited 3 hours past our appointment time and nobody told us why.
C0094,R101989,Endocrinology,2026-05,es,2,No habia estacionamiento.
C0095,R118239,Neurology,2026-10,en,5,Everyone was so kind to my daughter.
C0096,R119380,Orthopaedics,2026-02,en,3,My son was terrified and nobody helped calm him down.
C0097,R105707,Urgent Care Liberty,2026-03,en,2,The first available appointment was 6 weeks out.
C0098,R111647,Urgent Care Liberty,2026-01,es,3,Nos llego una factura que no entendemos.
C0099,R117656,Gastroenterology,2026-09,es,2,Nos perdimos buscando la clinica.
C0100,R106034,Gastroenterology,2026-08,en,1,Billing could not explain the charges.
C0101,R117397,Urgent Care Liberty,2026-04,en,5,The whole team was warm and caring.
C0102,R100712,Urgent Care Liberty,2026-07,en,2,We got a surprise bill for $900. The lab wait was 75 minutes and my daughter was starving because she had to fast.
C0103,R102774,Behavioral Health,2026-02,en,1,Parking costs too much for families who come every week. I felt like the provider did not listen to me.
C0104,R109246,Urgent Care Liberty,2026-01,en,2,The person at check-in rolled her eyes at my questions.
C0105,R116016,Urgent Care Liberty,2026-10,en,4,The front desk was friendly and welcoming.
C0106,R108231,Gastroenterology,2026-10,en,2,We waited 4 hours past our appointment time and nobody told us why. Staff seemed annoyed with my child.
C0107,R118605,Orthopaedics,2026-01,en,1,Parking costs too much for families who come every week.
C0108,R100138,Primary Care Eastgate,2026-03,en,4,Staff were patient and respectful the whole visit.
C0109,R105793,Pulmonary,2026-06,en,1,The first available appointment was 6 weeks out. The wait in the lobby was 90 minutes with a sick toddler.
C0110,R110464,Primary Care Eastgate,2026-06,en,5,"Got an appointment the same week, which was great."
C0111,R115632,Urgent Care Anderson,2026-09,en,3,The lab wait was 45 minutes and my daughter was starving because she had to fast.
C0112,R115482,Orthopaedics,2026-08,en,2,So nice that nobody returned my calls for 6 weeks. Five stars.
C0113,R117488,Allergy,2026-02,es,4,Todos fueron muy amables con mi hijo. Nos perdimos buscando la clinica.
C0114,R113109,Behavioral Health,2026-09,en,5,We were seen right on time.
C0115,R113787,Gastroenterology,2026-06,en,1,The bathroom was out of order.
C0116,R113937,Urgent Care Anderson,2026-05,en,2,The first available appointment was 6 weeks out.
C0117,R106076,Gastroenterology,2026-02,en,2,I was on hold for 50 minutes trying to schedule.
C0118,R118471,Cardiology,2026-07,es,3,"La espera fue de 75 minutos con un nino enfermo. Nos dieron todo en espanol, gracias."
C0119,R112379,Pulmonary,2026-04,en,2,The front desk staff were rude to us.
C0120,R102364,Dermatology,2026-08,en,5,"Dr. Lopez explained everything so clearly. Hardly any wait today, in and out in under an hour. This is Harper Reyes's mom, call me at 513-555-0190."
C0121,R104096,Dermatology,2026-02,en,5,The interpreter was very helpful.
C0122,R119500,Dermatology,2026-09,en,5,"Got an appointment the same week, which was great."
C0123,R113997,Endocrinology,2026-07,es,3,No habia interprete y no entendimos las instrucciones. Nos ayudaron con la factura.
C0124,R104406,Orthopaedics,2026-05,es,1,Los papeles estaban solo en ingles.
C0125,R119438,Orthopaedics,2026-01,en,2,The signs to the clinic were confusing and we got lost.
C0126,R104920,Pulmonary,2026-05,es,2,La sala de espera estaba sucia.
C0127,R102121,Allergy,2026-03,en,5,The nurse took time to answer all our questions.
C0128,R102185,Urgent Care Anderson,2026-06,en,2,"Wonderful experience waiting 2 hours with a feverish baby. Really, thanks so much. This is Ava Patel's mom, call me at 513-555-0112."
C0129,R105083,Endocrinology,2026-07,en,5,"Got an appointment the same week, which was great."
C0130,R107738,Primary Care Eastgate,2026-09,es,1,No entendi el plan de tratamiento!
C0131,R115222,Cardiology,2026-06,en,5,Easy to find the clinic and parking was close.
C0132,R104288,Urgent Care Anderson,2026-04,en,1,Could not find a parking spot close to the entrance with a stroller.
C0133,R113499,Primary Care Eastgate,2026-04,en,2,The papers were only in English.
C0134,R101999,Orthopaedics,2026-10,en,4,Scheduling was easy and the reminder call helped.
C0135,R119157,Orthopaedics,2026-05,en,4,Easy to find the clinic and parking was close.
C0136,R108925,Gastroenterology,2026-05,en,1,"Wonderful experience waiting 2 hours with a feverish baby. Really, thanks so much."
C0137,R106244,Urgent Care Anderson,2026-02,en,2,Staff seemed annoyed with my child.
C0138,R116583,Orthopaedics,2026-09,es,4,No habia interprete y no entendimos las instrucciones. La doctora nos explico todo muy bien.
C0139,R111129,Neurology,2026-05,en,2,We got a surprise bill for $18.
C0140,R112126,Urgent Care Liberty,2026-01,en,3,"The blood draw was rough and it took four tries. Pharmacy line took forever, 45 minutes just to pick up one prescription."
C0141,R118756,Orthopaedics,2026-03,en,3,My son was terrified and nobody helped calm him down.
C0142,R107035,Urgent Care Liberty,2026-05,en,2,It took 12 weeks to get the referral processed. We got a surprise bill for $480.
C0143,R110846,Urgent Care Anderson,2026-10,en,4,Easy to find the clinic and parking was close. The person at check-in rolled her eyes at my questions.
C0144,R119606,Primary Care Eastgate,2026-08,es,2,Esperamos mucho tiempo en el cuarto sin que nadie viniera.
C0145,R113548,Urgent Care Liberty,2026-02,es,2,El interprete por video se corto varias veces.
C0146,R101221,Gastroenterology,2026-06,es,2,Nunca nos dieron los resultados.
C0147,R102238,Orthopaedics,2026-10,en,5,Child life made the shot so much easier. Staff were patient and respectful the whole visit.
C0148,R113229,Neurology,2026-08,en,2,The bathroom was out of order.
C0149,R104319,Orthopaedics,2026-01,en,5,We were seen right on time.
C0150,R110785,Allergy,2026-02,en,5,"Hardly any wait today, in and out in under an hour."
C0151,R117239,Urgent Care Liberty,2026-09,en,2,Sat in the exam room for over an hour before anyone came in.
C0152,R119628,Pulmonary,2026-07,en,4,"Got an appointment the same week, which was great."
C0153,R115470,Behavioral Health,2026-06,en,5,Valet parking made it so easy.
C0154,R113124,Gastroenterology,2026-09,en,5,Dr. Okafor explained everything so clearly.
C0155,R108700,Pulmonary,2026-01,en,3,The front desk staff were rude to us. Scheduling was easy and teh reminder call helped.
C0156,R104555,Endocrinology,2026-05,en,2,Love paying $250 to park for a 15 minute visit. Brilliant system.
C0157,R115447,Cardiology,2026-05,es,2,Esperamos mucho tiempo en el cuarto sin que nadie viniera.
C0158,R116212,Endocrinology,2026-05,es,4,Nos atendieron a tiempo.
C0159,R101654,Endocrinology,2026-09,en,5,Dr. Lopez explained everything so clearly.
C0160,R115921,Urgent Care Liberty,2026-06,es,2,No habia interprete y no entendimos las instrucciones.
C0161,R108187,Urgent Care Anderson,2026-10,en,3,Way too long a wait. Our appointment was at 9 and we saw the doctor at 11:15.
C0162,R118491,Neurology,2026-02,es,1,No entendi el plan de tratamiento!
C0163,R105152,Dermatology,2026-07,en,1,We waited 2 hours past our appointment time and nobody told us why.
C0164,R111026,Urgent Care Liberty,2026-08,es,2,El doctor no explico nada y se fue rapido.
C0165,R113450,Primary Care Eastgate,2026-08,en,5,Very quick check-in and short wait.
C0166,R106392,Behavioral Health,2026-04,en,2,The bathroom was out of order.
C0167,R108608,Cardiology,2026-07,en,5,Dr. Gomez explained everything so clearly.
C0168,R115713,Urgent Care Liberty,2026-04,en,1,So nice that nobody returned my calls for 10 weeks. Five stars.
C0169,R112225,Behavioral Health,2026-10,en,4,"Again: Got an appointment the same week, which was great."
C0170,R103945,Cardiology,2026-08,es,5,Fue facil estacionarse.
C0171,R100828,Endocrinology,2026-06,en,5,The financial counselor really helped us with our bill.
C0172,R100768,Primary Care Eastgate,2026-10,es,2,Nos perdimos buscando la clinica.
C0173,R118863,Pulmonary,2026-06,en,2,Nobody explained what the medicine was for.
C0174,R111155,Neurology,2026-01,en,5,"Got an appointment the same week, which was great."
C0175,R102060,Urgent Care Liberty,2026-04,en,4,Scheduling was easy and the reminder call helped.
C0176,R117873,Primary Care Eastgate,2026-05,en,4,The financial counselor really helped us with our bill.
C0177,R100051,Orthopaedics,2026-04,en,5,"Got an appointment the same week, which was great."
C0178,R106194,Urgent Care Anderson,2026-09,en,5,The front desk was friendly and welcoming.
C0179,R100231,Endocrinology,2026-03,es,1,Esperamos 45 minutos por un interprete por telefono.
C0180,R107313,Behavioral Health,2026-06,en,3,Billing could not explain the charges. Great follow-up call the next day.
C0181,R113477,Orthopaedics,2026-07,en,4,"Got an appointment the same week, which was great."
C0182,R118088,Pulmonary,2026-09,en,3,The first available appointment was 10 weeks out. We were seen right on time.
C0183,R111312,Urgent Care Anderson,2026-03,en,1,The lab wait was 60 minutes and my daughter was starving because she had to fast.
C0184,R104941,Primary Care Eastgate,2026-03,en,5,"Hardly any wait today, in and out in under an hour. Easy to find the clinic and parking was close."
C0185,R101624,Orthopaedics,2026-05,en,4,Very quick check-in and short wait.
C0186,R114720,Orthopaedics,2026-04,en,5,"Valet parking made it so easy. They used a numbing cream and bubbles, my daughter barely cried."
C0187,R106983,Allergy,2026-04,es,5,El personal fue muy carinoso.
C0188,R109307,Urgent Care Anderson,2026-06,en,3,"Loved the fish tank, it kept my kids busy. The plan changed and no one told us."
C0189,R101359,Pulmonary,2026-09,en,3,The financial counselor really helped us with our bill. The person at check-in rolled her eyes at my questions.
C0190,R116834,Endocrinology,2026-06,en,1,Parking costs too much for families who come every week.
C0191,R113391,Neurology,2026-06,es,4,Todos fueron muy amables con mi hijo.
C0192,R116676,Dermatology,2026-07,es,5,La doctora nos explico todo muy bien.
C0193,R117604,Cardiology,2026-02,es,3,"Tuve que usar a mi hija de interprete, no deberia ser asi. El personal fue muy carinoso."
C0194,R111238,Urgent Care Liberty,2026-06,en,2,I was on hold for 60 minutes trying to schedule.
C0195,R108700,Pulmonary,2026-01,en,3,The front desk staff were rude to us. Scheduling was easy and the reminder call helped.
C0196,R101340,Urgent Care Liberty,2026-09,en,5,Everyone was so kind to my daughter.
C0197,R110275,Orthopaedics,2026-01,en,2,The person at check-in rolled her eyes at my questions.
C0198,R118900,Primary Care Eastgate,2026-08,en,4,"Easy to find the clinic and parking was close. My daughter is Mason Hughes (MRN 30479140), call me at 513-555-0157."
C0199,R105896,Endocrinology,2026-08,es,3,Mi hijo lloro mucho y nadie lo calmo.
C0200,R119688,Urgent Care Liberty,2026-01,en,1,I was on hold for 75 minutes trying to schedule.
C0201,R104376,Allergy,2026-07,en,4,The nurse took time to answer all our questions.
C0202,R116323,Primary Care Eastgate,2026-05,en,2,The waiting room was dirty and crowded.
C0203,R111964,Primary Care Eastgate,2026-09,es,4,Nos atendieron a tiempo.
C0204,R104656,Allergy,2026-04,en,4,Scheduling was easy and the reminder call helped. Please fix this.
C0205,R107273,Cardiology,2026-01,en,2,"Great, only a 4-hour wait. Loved every minute of the lobby."
C0206,R111713,Behavioral Health,2026-08,es,2,"Tuve que usar a mi hija de interprete, no deberia ser asi."
C0207,R102291,Urgent Care Anderson,2026-10,es,2,nos llego una factura que no entendemos.
C0208,R119476,Urgent Care Liberty,2026-06,en,2,The blood draw was rough and it took four tries.
C0209,R104722,Pulmonary,2026-05,en,5,"Scheduling was easy and the reminder call helped. Loved the fish tank, it kept my kids busy. My daughter is Mateo Thompson (MRN 31741619), call me at 513-555-0175."
C0210,R119225,Urgent Care Liberty,2026-05,en,3,The wait in the lobby was 50 minutes with a sick toddler. They explained the results in a way my son understood.
C0211,R104225,Primary Care Eastgate,2026-09,en,5,Staff were patient and respectful the whole visit.
C0212,R115328,Behavioral Health,2026-05,es,5,El personal fue muy carinoso.
C0213,R102147,Primary Care Eastgate,2026-03,en,3,The video visit link never worked.
C0214,R103987,Pulmonary,2026-03,es,4,La doctora nos explico todo muy bien.
C0215,R110121,Primary Care Eastgate,2026-05,en,3,The wait in the lobby was 45 minutes with a sick toddler.
C0216,R112300,Urgent Care Liberty,2026-03,en,4,Easy to find the clinic and parking was close.
C0217,R114682,Orthopaedics,2026-03,en,3,The wait in the lobby was 60 minutes with a sick toddler. Text reminders are really helpful.
C0218,R102057,Behavioral Health,2026-02,en,3,There was no interpreter and my wife does not speak English well. We got a surprise bill for $250.
C0219,R116644,Pulmonary,2026-08,en,4,The front desk was friendly and welcoming.
C0220,R108511,Pulmonary,2026-01,en,4,We were seen right on time.
C0221,R112076,Neurology,2026-05,en,5,Very quick check-in and short wait.
C0222,R116329,Gastroenterology,2026-09,en,5,The financial counselor really helped us with our bill.
C0223,R106460,Dermatology,2026-01,en,4,Very quick check-in and short wait.
C0224,R110822,Gastroenterology,2026-03,es,1,Nunca nos dieron los resultados. El interprete por video se corto varias veces.
C0225,R108145,Urgent Care Liberty,2026-03,en,1,I was on hold for 50 minutes trying to schedule.
C0226,R119707,Gastroenterology,2026-08,en,5,Everyone was so kind to my daughter.
C0227,R113728,Behavioral Health,2026-10,en,5,"Loved the fish tank, it kept my kids busy."
C0228,R116114,Behavioral Health,2026-07,en,4,Nurse Ana was wonderful.
C0229,R105942,Cardiology,2026-07,en,4,They explained the results in a way my son understood. Scheduling was easy and the reminder call helped.
C0230,R112985,Dermatology,2026-01,en,2,"Easy to find the clinic and parking was close. Great, only a 2-hour wait. Loved every minute of the lobby."
C0231,R108299,Cardiology,2026-04,en,4,Dr. Okafor explained everything so clearly.
C0232,R101288,Cardiology,2026-09,en,5,"Loved the fish tank, it kept my kids busy."
C0233,R107409,Allergy,2026-02,en,5,Valet parking made it so easy.
C0234,R119695,Orthopaedics,2026-10,en,5,The financial counselor really helped us with our bill.
C0235,R107562,Cardiology,2026-08,en,5,Very quick check-in and short wait.
C0236,R117610,Neurology,2026-01,en,5,Nurse Femi was wonderful.
C0237,R100119,Orthopaedics,2026-09,en,1,"Wonderful experience waiting 2 hours with a feverish baby. Really, thanks so much. The first available appointment was 8 weeks out."
C0238,R100193,Endocrinology,2026-07,en,5,"Got an appointment the same week, which was great."
C0239,R106119,Pulmonary,2026-08,en,3,"Pharmacy line took forever, 45 minutes just to pick up one prescription."
C0240,R103915,Cardiology,2026-05,en,2,"Oh good, another 6-week wait for an appointment. Perfect."
C0241,R109763,Urgent Care Liberty,2026-03,es,3,La recepcionista fue grosera con nosotros.
C0242,R112633,Endocrinology,2026-04,en,4,Very quick check-in and short wait.
C0243,R105269,Cardiology,2026-03,en,5,They explained the results in a way my son understood.
C0244,R116657,Orthopaedics,2026-10,en,1,It took 8 weeks to get the referral processed.
C0245,R118625,Urgent Care Anderson,2026-04,en,5,"Hardly any wait today, in and out in under an hour. My son Ava Morales, MRN 31725393."
C0246,R105476,Urgent Care Liberty,2026-08,es,5,El interprete fue excelente y muy paciente.
C0247,R108407,Behavioral Health,2026-02,es,4,"Casi no esperamos, muy rapido."
C0248,R115140,Primary Care Eastgate,2026-04,en,2,We never got the test results until I called three times.
C0249,R102798,Orthopaedics,2026-07,en,5,They explained the results in a way my son understood.
C0250,R118227,Primary Care Eastgate,2026-05,en,2,It took 8 weeks to get teh referral processed.
C0251,R117064,Primary Care Eastgate,2026-02,en,2,We waited 2 hours past our appointment time and nobody told us why.
C0252,R118285,Primary Care Eastgate,2026-05,en,5,Easy to find the clinic and parking was close.
C0253,R102823,Cardiology,2026-08,es,3,"Cancelaron la cita dos veces. Nos dieron todo en espanol, gracias."
C0254,R112483,Pulmonary,2026-06,en,4,Great follow-up call the next day.
C0255,R103499,Orthopaedics,2026-09,en,5,Valet parking made it so easy.
C0256,R119505,Primary Care Eastgate,2026-10,en,4,"Hardly any wait today, in and out in under an hour. They used a numbing cream and bubbles, my daughter barely cried."
C0257,R116356,Urgent Care Liberty,2026-09,en,5,"Hardly any wait today, in and out in under an hour."
C0258,R108333,Cardiology,2026-02,en,5,The nurse took time to answer all our questions.
C0259,R106562,Urgent Care Anderson,2026-10,en,3,Staff seemed annoyed with my child. Sat in the exam room for over an hour before anyone came in.
C0260,R103745,Urgent Care Anderson,2026-03,en,4,"Loved the fish tank, it kept my kids busy."
C0261,R107497,Dermatology,2026-10,es,5,El personal fue muy carinoso.
C0262,R117177,Orthopaedics,2026-06,es,2,No habia interprete y no entendimos las instrucciones.
C0263,R112889,Gastroenterology,2026-04,en,5,Everyone was so kind to my daughter. The nurse took time to answer all our questions.
C0264,R110678,Gastroenterology,2026-02,en,5,The whole team was warm and caring. The nurse took time to answer all our questions.
C0265,R105515,Allergy,2026-09,en,4,"Got an appointment the same week, which was great. Easy to find the clinic and parking was close."
C0266,R112239,Endocrinology,2026-06,es,3,Esperamos mucho tiempo en el cuarto sin que nadie viniera.
C0267,R102396,Primary Care Eastgate,2026-08,en,3,We never got the test results until I called three times. Staff were patient and respectful the whole visit.
C0268,R107447,Urgent Care Anderson,2026-02,en,5,Great follow-up call the next day.
C0269,R113724,Urgent Care Liberty,2026-10,es,2,Los papeles estaban solo en ingles.
C0270,R111749,Gastroenterology,2026-05,en,4,We were seen right on time.
C0271,R109027,Primary Care Eastgate,2026-09,en,3,"The bathroom was out of order. My son Ava Morales, MRN 36592310."
C0272,R112925,Endocrinology,2026-07,en,2,"Wonderful experience waiting 3 hours with a feverish baby. Really, thanks so much. Loved the fish tank, it kept my kids busy."
C0273,R110515,Behavioral Health,2026-06,es,3,Nos trataron mal en la recepcion.
C0274,R113737,Urgent Care Liberty,2026-03,en,2,So nice that nobody returned my calls for 12 weeks. Five stars. Parking costs too much for families who come every week.
C0275,R100618,Urgent Care Liberty,2026-10,en,4,The nurse took time to answer all our questions.
C0276,R105165,Endocrinology,2026-09,en,5,The financial counselor really helped us with our bill.
C0277,R110512,Pulmonary,2026-08,en,3,The wait in the lobby was 50 minutes with a sick toddler.
C0278,R114200,Urgent Care Anderson,2026-10,en,5,The interpreter was very helpful.
C0279,R112348,Endocrinology,2026-09,en,5,"Got an appointment the same week, which was great."
C0280,R116778,Dermatology,2026-05,en,5,Very quick check-in and short wait.
C0281,R101790,Neurology,2026-09,es,1,La espera fue de 75 minutos con un nino enfermo.
C0282,R118063,Urgent Care Anderson,2026-02,en,5,Very quick check-in and short wait.
C0283,R107470,Gastroenterology,2026-07,es,1,Los papeles estaban solo en ingles.
C0284,R109678,Allergy,2026-08,en,2,I was on hold for 75 minutes trying to schedule.
C0285,R114697,Urgent Care Anderson,2026-02,en,2,"Wonderful experience waiting 4 hours with a feverish baby. Really, thanks so much."
C0286,R101747,Endocrinology,2026-01,es,1,La espera fue de 45 minutos con un nino enfermo. Nunca nos dieron los resultados. Mi hijo Mateo Ramirez (MRN 35442763).
C0287,R111459,Behavioral Health,2026-10,en,2,"Great follow-up call the next day. Fantastic, we only waited 45 minutes past our time. Truly a highlight of my week."
C0288,R103566,Neurology,2026-03,en,3,The person at check-in rolled her eyes at my questions.
C0289,R103594,Endocrinology,2026-04,en,3,Sat in the exam room for over an hour before anyone came in. Scheduling was easy and the reminder call helped.
C0290,R100045,Pulmonary,2026-10,es,4,Nos perdimos buscando la clinica. Nos atendieron a tiempo.
C0291,R117449,Urgent Care Anderson,2026-02,en,1,Our appointment got cancelled twice and we had to start over.
C0292,R114645,Cardiology,2026-09,en,4,Scheduling was easy and the reminder call helped.
C0293,R102032,Gastroenterology,2026-03,es,4,Todos fueron muy amables con mi hijo.
C0294,R105369,Primary Care Eastgate,2026-08,en,1,The wait in the lobby was 60 minutes with a sick toddler.
C0295,R117651,Urgent Care Anderson,2026-05,es,3,Los papeles estaban solo en ingles.
C0296,R114484,Urgent Care Anderson,2026-10,en,5,"Hardly any wait today, in and out in under an hour."
C0297,R116794,Allergy,2026-03,en,4,Scheduling was easy and the reminder call helped.
C0298,R113484,Endocrinology,2026-10,en,5,The nurse took time to answer all our questions.
C0299,R108103,Orthopaedics,2026-04,en,5,The nurse took time to answer all our questions.
C0300,R109341,Gastroenterology,2026-03,en,4,"Valet parking made it so easy. Hardly any wait today, in and out in under an hour."
C0301,R110476,Urgent Care Anderson,2026-02,en,4,Very quick check-in and short wait. Nobody called back to reschedule.
C0302,R107779,Pulmonary,2026-01,en,5,"Staff were patient and respectful the whole visit. Loved the fish tank, it kept my kids busy."
C0303,R110258,Gastroenterology,2026-10,en,3,Billing could not explain the charges.
C0304,R107840,Urgent Care Anderson,2026-09,es,1,El doctor no explico nada y se fue rapido. Esperamos 3 horas despues de la hora de la cita.
C0305,R117708,Behavioral Health,2026-08,en,3,Scheduling was easy and the reminder call helped. The person at check-in rolled her eyes at my questions.
C0306,R107696,Allergy,2026-04,en,5,Valet parking made it so easy.
C0307,R112635,Urgent Care Liberty,2026-06,en,5,Great follow-up call the next day.
C0308,R108519,Orthopaedics,2026-03,es,2,Nos llego una factura que no entendemos.
C0309,R110356,Urgent Care Anderson,2026-02,en,3,"Pharmacy line took forever, 50 minutes just to pick up one prescription. The portal kept logging me out."
C0310,R101898,Orthopaedics,2026-05,es,1,"Tuve que usar a mi hija de interprete, no deberia ser asi."
C0311,R103897,Urgent Care Anderson,2026-08,en,3,The blood draw was rough and it took four tries.
C0312,R102732,Urgent Care Liberty,2026-10,en,1,So nice that nobody returned my calls for 8 weeks. Five stars.
C0313,R110691,Urgent Care Liberty,2026-03,en,1,Nobody explained what the medicine was for.
C0314,R116984,Urgent Care Liberty,2026-02,en,2,So nice that nobody returned my calls for 6 weeks. Five stars.
C0315,R100059,Neurology,2026-02,en,2,The first available appointment was 10 weeks out.
C0316,R117488,Allergy,2026-02,es,4,Todos fueron muy amables con mi hijo. Nos perdimos buscando la clinica. Please fix this.
C0317,R114166,Behavioral Health,2026-10,en,5,The whole team was warm and caring.
C0318,R118747,Pulmonary,2026-10,en,1,"Fantastic, we only waited 75 minutes past our time. Truly a highlight of my week."
C0319,R117074,Urgent Care Anderson,2026-06,en,5,The whole team was warm and caring. The financial counselor really helped us with our bill.
C0320,R100754,Urgent Care Anderson,2026-08,en,1,The front desk staff were rude to us.
C0321,R105984,Gastroenterology,2026-06,en,2,The person at check-in rolled her eyes at my questions.
C0322,R118581,Gastroenterology,2026-10,en,4,The whole team was warm and caring.
C0323,R114146,Orthopaedics,2026-07,en,1,We never got the test results until I called three times.
C0324,R100330,Endocrinology,2026-04,es,2,Esperamos 4 horas despues de la hora de la cita. El seguro no pago y nadie nos explico por que.
C0325,R105664,Behavioral Health,2026-07,en,3,"Pharmacy line took forever, 75 minutes just to pick up one prescription. The nurse took time to answer all our questions."
C0326,R116959,Pulmonary,2026-08,en,4,Great follow-up call the next day.
C0327,R116351,Urgent Care Liberty,2026-08,en,2,We waited 2 hours past our appointment time and nobody told us why.
C0328,R104039,Neurology,2026-10,en,5,Staff were patient and respectful the whole visit.
C0329,R108567,Behavioral Health,2026-10,en,1,We waited 3 hours past our appointment time and nobody told us why. My son was terrified and nobody helped calm him down.
C0330,R118777,Dermatology,2026-01,en,5,We were seen right on time.
C0331,R107513,Orthopaedics,2026-01,en,2,We waited 3 hours past our appointment time and nobody told us why. Please fix this.
C0332,R105701,Neurology,2026-09,es,5,Conseguimos cita la misma semana.
C0333,R107859,Endocrinology,2026-08,en,4,The front desk was friendly and welcoming.
C0334,R118527,Behavioral Health,2026-10,en,4,Staff were patient and respectful the whole visit.
C0335,R103466,Urgent Care Liberty,2026-07,en,2,Parking costs too much for families who come every week. I felt like the provider did not listen to me.
C0336,R106505,Neurology,2026-09,en,5,Valet parking made it so easy.
C0337,R113624,Dermatology,2026-08,en,5,Very quick check-in and short wait. They explained the results in a way my son understood.
C0338,R119369,Primary Care Eastgate,2026-08,en,4,"Hardly any wait today, in and out in under an hour. Insurance was billed wrong and it took months to fix."
C0339,R111581,Neurology,2026-04,en,5,The financial counselor really helped us with our bill.
C0340,R103110,Cardiology,2026-02,en,4,Text reminders are really helpful.
C0341,R112876,Primary Care Eastgate,2026-09,es,4,Conseguimos cita la misma semana.
C0342,R101967,Urgent Care Anderson,2026-05,en,3,Our appointment got cancelled twice and we had to start over.
C0343,R105468,Cardiology,2026-01,en,3,Again: Could not find a parking spot close to the entrance with a stroller.
C0344,R111811,Urgent Care Liberty,2026-02,en,3,Scheduling was easy and the reminder call helped. Sat in the exam room for over an hour before anyone came in.
C0345,R100223,Orthopaedics,2026-09,en,4,Dr. Gomez explained everything so clearly.
C0346,R115059,Urgent Care Anderson,2026-09,en,2,The person at check-in rolled her eyes at my questions. So nice that nobody returned my calls for 12 weeks. Five stars.
C0347,R113158,Primary Care Eastgate,2026-06,es,3,El interprete fue excelente y muy paciente. Esperamos mucho tiempo en el cuarto sin que nadie viniera.
C0348,R104228,Neurology,2026-09,es,5,Fue facil estacionarse.
C0349,R116995,Endocrinology,2026-03,en,5,Very quick check-in and short wait.
C0350,R119273,Gastroenterology,2026-09,en,3,Insurance was billed wrong and it took months to fix.
C0351,R116600,Pulmonary,2026-03,en,4,Staff were patient and respectful the whole visit.
C0352,R102371,Dermatology,2026-05,en,4,Scheduling was easy and the reminder call helped.
C0353,R114056,Primary Care Eastgate,2026-07,en,5,The whole team was warm and caring.
C0354,R112818,Urgent Care Liberty,2026-06,en,1,I felt like the provider did not listen to me.
C0355,R109733,Cardiology,2026-02,en,5,We were seen right on time.
C0356,R100691,Cardiology,2026-02,en,3,"The lab wait was 75 minutes and my daughter was starving because she had to fast. Got an appointment the same week, which was great."
C0357,R114702,Orthopaedics,2026-07,en,5,"Hardly any wait today, in and out in under an hour. Got an appointment the same week, which was great."
C0358,R117789,Behavioral Health,2026-04,en,5,Nurse Beth was wonderful. Online check-in saved us a lot of time.
C0359,R106856,Allergy,2026-01,en,5,Very quick check-in and short wait.
C0360,R101586,Cardiology,2026-05,en,5,They explained the results in a way my son understood.
C0361,R106911,Urgent Care Liberty,2026-08,en,1,Nobody called back to reschedule. The signs to the clinic were confusing and we got lost.
C0362,R104102,Urgent Care Anderson,2026-07,es,4,La enfermera contesto todas nuestras preguntas.
C0363,R111016,Urgent Care Liberty,2026-05,en,5,Staff were patient and respectful the whole visit.
C0364,R109747,Neurology,2026-03,en,3,Nobody called back to reschedule.
C0365,R115588,Pulmonary,2026-04,en,1,I felt like the provider did not listen to me.
C0366,R118118,Pulmonary,2026-07,en,5,"Everyone was so kind to my daughter. Hardly any wait today, in and out in under an hour."
C0367,R117674,Allergy,2026-07,en,2,I felt like the provider did not listen to me.
C0368,R111962,Orthopaedics,2026-06,en,5,Scheduling was easy and the reminder call helped. Easy to find the clinic and parking was close.
C0369,R111802,Urgent Care Anderson,2026-04,en,2,It took 8 weeks to get the referral processed.
C0370,R118716,Urgent Care Anderson,2026-10,en,5,Text reminders are really helpful.
C0371,R113172,Cardiology,2026-07,en,1,The wait in the lobby was 45 minutes with a sick toddler.
C0372,R101174,Cardiology,2026-06,en,5,"The financial counselor really helped us with our bill. The waiting area is clean and bright, and the play area is great."
C0373,R113465,Urgent Care Anderson,2026-09,en,4,Nurse Beth was wonderful.
C0374,R106523,Urgent Care Liberty,2026-01,es,1,El doctor no explico nada y se fue rapido.
C0375,R118229,Urgent Care Liberty,2026-02,es,1,El interprete por video se corto varias veces.
C0376,R110237,Primary Care Eastgate,2026-03,en,2,The first available appointment was 12 weeks out.
C0377,R111912,Endocrinology,2026-02,en,5,"Hardly any wait today, in and out in under an hour."
C0378,R101049,Urgent Care Liberty,2026-09,en,5,We were seen right on time.
C0379,R113755,Urgent Care Anderson,2026-03,en,5,Staff were patient and respectful the whole visit.
C0380,R118027,Urgent Care Liberty,2026-08,en,3,Valet parking made it so easy. We waited 3 hours past our appointment time and nobody told us why.
C0381,R105958,Behavioral Health,2026-08,en,5,"Valet parking made it so easy. My daughter is Camila Thompson (MRN 37181308), call me at 513-555-0132."
C0382,R116591,Gastroenterology,2026-08,es,2,No habia interprete y no entendimos las instrucciones.
C0383,R105253,Cardiology,2026-05,en,5,We were seen right on time.
C0384,R119653,Dermatology,2026-02,en,4,We were seen right on time.
C0385,R111984,Urgent Care Anderson,2026-10,en,2,The video visit link never worked.
C0386,R112552,Urgent Care Anderson,2026-10,en,3,Staff seemed annoyed with my child. The plan changed and no one told us.
C0387,R111349,Gastroenterology,2026-06,es,2,Nunca nos dieron los resultados.
C0388,R107149,Allergy,2026-06,en,4,"Got an appointment the same week, which was great."
C0389,R106307,Urgent Care Anderson,2026-04,en,2,"So nice that nobody returned my calls for 6 weeks. Five stars. Pharmacy line took forever, 75 minutes just to pick up one prescription."
C0390,R109465,Primary Care Eastgate,2026-02,en,3,I felt like the provider did not listen to me.
C0391,R100078,Gastroenterology,2026-02,es,3,Estuve en espera 45 minutos para hacer una cita.
C0392,R101159,Urgent Care Liberty,2026-10,en,1,We never got the test results until I called three times.
C0393,R119238,Urgent Care Anderson,2026-02,en,5,Valet parking made it so easy. We were seen right on time.
C0394,R102530,Neurology,2026-04,en,4,The financial counselor really helped us with our bill. The nurse took time to answer all our questions.
C0395,R118192,Urgent Care Anderson,2026-07,en,1,Nobody called back to reschedule.
C0396,R117202,Gastroenterology,2026-06,en,3,Sat in the exam room for over an hour before anyone came in.
C0397,R102759,Primary Care Eastgate,2026-05,es,2,La espera fue de 90 minutos con un nino enfermo.
C0398,R104708,Primary Care Eastgate,2026-10,es,4,La doctora nos explico todo muy bien.
C0399,R119232,Cardiology,2026-04,en,2,It took 10 weeks to get the referral processed.
C0400,R103752,Urgent Care Liberty,2026-05,en,2,"Oh good, another 10-week wait for an appointment. Perfect. Hardly any wait today, in and out in under an hour."
C0401,R110218,Primary Care Eastgate,2026-08,en,1,The papers were only in English. Staff seemed annoyed with my child.
C0402,R108608,Cardiology,2026-07,en,5,Dr. Gomez explained everything so clearly.
C0403,R111526,Neurology,2026-04,en,5,Great follow-up call the next day.
C0404,R119220,Gastroenterology,2026-06,es,2,Esperamos mucho tiempo en el cuarto sin que nadie viniera.
C0405,R103900,Urgent Care Anderson,2026-07,en,3,The signs to the clinic were confusing and we got lost.
C0406,R118644,Primary Care Eastgate,2026-08,en,1,Sat in the exam room for over an hour before anyone came in.
C0407,R109348,Primary Care Eastgate,2026-08,en,1,My son was terrified and nobody helped calm him down.
C0408,R101226,Urgent Care Anderson,2026-03,en,3,Nobody called back to reschedule.
C0409,R102746,Neurology,2026-04,en,5,The financial counselor really helped us with our bill.
C0410,R116157,Neurology,2026-07,en,3,Billing could not explain the charges.
C0411,R109334,Gastroenterology,2026-05,en,5,"They used a numbing cream and bubbles, my daughter barely cried."
C0412,R100925,Dermatology,2026-04,en,5,Child life made the shot so much easier.
C0413,R103920,Behavioral Health,2026-04,en,4,"They used a numbing cream and bubbles, my daughter barely cried."
C0414,R103741,Allergy,2026-03,en,3,"Got an appointment the same week, which was great. The doctor rushed and did not answer my questions."
C0415,R116492,Primary Care Eastgate,2026-01,en,5,Valet parking made it so easy.
C0416,R108062,Urgent Care Anderson,2026-10,es,1,No entendi el plan de tratamiento.
C0417,R117296,Cardiology,2026-09,es,4,"Casi no esperamos, muy rapido."
C0418,R108181,Urgent Care Liberty,2026-05,en,2,The blood draw was rough and it took four tries.
C0419,R104649,Endocrinology,2026-05,en,4,The whole team was warm and caring.
C0420,R107125,Primary Care Eastgate,2026-06,es,1,No habia estacionamiento.
C0421,R103692,Urgent Care Liberty,2026-08,en,3,"Pharmacy line took forever, 90 minutes just to pick up one prescription."
C0422,R118686,Urgent Care Liberty,2026-01,es,1,La espera fue de 45 minutos con un nino enfermo.
C0423,R114991,Urgent Care Anderson,2026-05,es,1,"Tuve que usar a mi hija de interprete, no deberia ser asi."
C0424,R113815,Primary Care Eastgate,2026-01,es,4,La enfermera contesto todas nuestras preguntas. No habia estacionamiento.
C0425,R117428,Neurology,2026-03,en,5,Very quick check-in and short wait.
C0426,R109821,Cardiology,2026-03,en,4,The financial counselor really helped us with our bill. Easy to find the clinic and parking was close.
C0427,R114338,Urgent Care Anderson,2026-10,en,2,The blood draw was rough and it took four tries.
C0428,R113838,Allergy,2026-06,en,5,"Hardly any wait today, in and out in under an hour."
C0429,R110647,Gastroenterology,2026-06,en,3,Billing could not explain the charges. We were seen right on time.
C0430,R116288,Endocrinology,2026-05,en,5,Child life made the shot so much easier.
C0431,R114393,Behavioral Health,2026-10,en,4,Very quick check-in and short wait.
C0432,R103289,Dermatology,2026-07,en,4,"Got an appointment the same week, which was great. The bathroom was out of order."
C0433,R101003,Urgent Care Anderson,2026-02,es,2,Esperamos 60 minutos por un interprete por telefono.
C0434,R108031,Orthopaedics,2026-08,en,5,Valet parking made it so easy.
C0435,R110310,Behavioral Health,2026-01,es,3,La sala de espera estaba sucia.
C0436,R101839,Allergy,2026-04,en,2,The video visit link never worked.
C0437,R113709,Urgent Care Anderson,2026-03,en,5,Dr. Lopez explained everything so clearly.
C0438,R108775,Dermatology,2026-10,en,3,Staff seemed annoyed with my child.
C0439,R111826,Urgent Care Anderson,2026-03,es,5,"Casi no esperamos, muy rapido."
C0440,R107966,Orthopaedics,2026-05,en,4,Child life made the shot so much easier.
C0441,R111257,Dermatology,2026-03,en,5,Very quick check-in and short wait.
C0442,R102179,Urgent Care Liberty,2026-06,en,5,The financial counselor really helped us with our bill.
C0443,R103784,Pulmonary,2026-05,en,5,They explained the results in a way my son understood.
C0444,R100935,Allergy,2026-10,en,5,Very quick check-in and short wait.
C0445,R119183,Cardiology,2026-08,en,5,Dr. Lin explained everything so clearly.
C0446,R118839,Endocrinology,2026-08,en,2,Parking was full and we circled the garage for 60 minutes.
C0447,R116130,Neurology,2026-09,en,5,"Hardly any wait today, in and out in under an hour."
C0448,R100784,Cardiology,2026-09,en,3,We waited 2 hours past our appointment time and nobody told us why. The financial counselor really helped us with our bill.
C0449,R116009,Pulmonary,2026-04,en,1,The lab wait was 50 minutes and my daughter was starving because she had to fast.
C0450,R117208,Urgent Care Liberty,2026-02,es,2,"Tuve que usar a mi hija de interprete, no deberia ser asi."
C0451,R112860,Pulmonary,2026-08,en,2,I felt like the provider did not listen to me.
C0452,R119051,Urgent Care Liberty,2026-06,en,2,"I felt like the provider did not listen to me. Pharmacy line took forever, 45 minutes just to pick up one prescription."
C0453,R105177,Cardiology,2026-01,es,2,El interprete por video se corto varias veces.
C0454,R111214,Orthopaedics,2026-10,en,1,Nobody explained what the medicine was for.
C0455,R111788,Urgent Care Liberty,2026-05,en,2,Billing could not explain the charges.
C0456,R118745,Cardiology,2026-06,en,5,Easy to find the clinic and parking was close.
C0457,R105751,Pulmonary,2026-07,en,1,Way too long a wait. Our appointment was at 9 and we saw the doctor at 10:30.
C0458,R106111,Allergy,2026-01,en,2,It was freezing in the exam room.
C0459,R112868,Urgent Care Anderson,2026-01,en,2,I was on hold for 60 minutes trying to schedule.
C0460,R102879,Urgent Care Liberty,2026-10,en,5,"Hardly any wait today, in and out in under an hour."
C0461,R102137,Urgent Care Liberty,2026-01,en,4,Staff were patient and respectful the whole visit. Way too long a wait. Our appointment was at 9 and we saw the doctor at 11:15.
C0462,R117678,Orthopaedics,2026-08,en,4,Child life made the shot so much easier.
C0463,R109425,Urgent Care Liberty,2026-05,es,3,La enfermera contesto todas nuestras preguntas. Esperamos mucho tiempo en el cuarto sin que nadie viniera.
C0464,R111387,Allergy,2026-01,en,4,Easy to find the clinic and parking was close. Child life made the shot so much easier.
C0465,R114368,Behavioral Health,2026-05,en,4,Nurse Denise was wonderful.
C0466,R106187,Orthopaedics,2026-06,en,5,"The waiting area is clean and bright, and the play area is great."
C0467,R113827,Neurology,2026-07,es,5,Todos fueron muy amables con mi hijo.
C0468,R103356,Primary Care Eastgate,2026-09,en,4,Staff seemed annoyed with my child. Very quick check-in and short wait.
C0469,R104760,Orthopaedics,2026-01,en,4,Child life made the shot so much easier.
C0470,R115172,Neurology,2026-10,en,5,"Hardly any wait today, in and out in under an hour."
C0471,R100251,Pulmonary,2026-02,en,4,The nurse took time to answer all our questions.
C0472,R105934,Cardiology,2026-07,en,5,Online check-in saved us a lot of time.
C0473,R108886,Urgent Care Liberty,2026-09,es,5,"Nos dieron todo en espanol, gracias."
C0474,R100532,Gastroenterology,2026-09,en,3,"The waiting area is clean and bright, and the play area is great. Pharmacy line took forever, 75 minutes just to pick up one prescription."
C0475,R119257,Gastroenterology,2026-05,en,5,Online check-in saved us a lot of time.
C0476,R117505,Pulmonary,2026-04,en,5,Nurse Ana was wonderful.
C0477,R102874,Allergy,2026-08,en,1,The first available appointment was 6 weeks out. There was no interpreter and my wife does not speak English well.
C0478,R103977,Primary Care Eastgate,2026-09,en,4,The financial counselor really helped us with our bill.
C0479,R108349,Orthopaedics,2026-08,en,4,Valet parking made it so easy. Staff seemed annoyed with my child.
C0480,R113896,Orthopaedics,2026-07,en,5,Valet parking made it so easy. Very quick check-in and short wait.
C0481,R116636,Urgent Care Anderson,2026-09,en,4,The front desk was friendly and welcoming.
C0482,R115673,Pulmonary,2026-04,en,1,The doctor rushed and did not answer my questions.
C0483,R104811,Endocrinology,2026-01,en,3,Very quick check-in and short wait. Parking was full and we circled the garage for 50 minutes.
C0484,R113354,Endocrinology,2026-05,en,5,Scheduling was easy and the reminder call helped.
C0485,R102334,Urgent Care Liberty,2026-04,en,5,The nurse took time to answer all our questions.
C0486,R109273,Urgent Care Liberty,2026-04,en,1,My son was terrified and nobody helped calm him down.
C0487,R117365,Dermatology,2026-05,en,3,The person at check-in rolled her eyes at my questions.
C0488,R106894,Orthopaedics,2026-10,en,5,Nurse Denise was wonderful.
C0489,R115703,Neurology,2026-09,en,2,Sat in the exam room for over an hour before anyone came in.
C0490,R108470,Endocrinology,2026-07,en,4,Valet parking made it so easy.
C0491,R111690,Orthopaedics,2026-08,en,5,"Got an appointment the same week, which was great."
C0492,R116882,Urgent Care Liberty,2026-04,en,5,Everyone was so kind to my daughter.
C0493,R115002,Gastroenterology,2026-07,en,5,Very quick check-in and short wait.
C0494,R105888,Pulmonary,2026-08,en,4,The nurse took time to answer all our questions. Easy to find the clinic and parking was close.
C0495,R112424,Behavioral Health,2026-04,en,4,Nurse Denise was wonderful. The lab wait was 75 minutes and my daughter was starving because she had to fast.
C0496,R103864,Orthopaedics,2026-02,en,3,the bathroom was out of order.
C0497,R113514,Neurology,2026-09,es,5,La doctora nos explico todo muy bien.
C0498,R110528,Dermatology,2026-09,en,2,The lab wait was 45 minutes and my daughter was starving because she had to fast.
C0499,R108649,Behavioral Health,2026-01,en,3,"Got an appointment the same week, which was great. The person at check-in rolled her eyes at my questions."
C0500,R102084,Cardiology,2026-01,en,5,Very quick check-in and short wait.
C0501,R100029,Neurology,2026-03,en,3,The front desk staff were rude to us. Easy to find the clinic and parking was close.
C0502,R115569,Primary Care Eastgate,2026-03,es,2,No entendi el plan de tratamiento.
C0503,R106534,Allergy,2026-09,en,5,We were seen right on time.
C0504,R119464,Primary Care Eastgate,2026-02,es,1,El interprete por video se corto varias veces.
C0505,R105257,Dermatology,2026-09,en,5,Nurse Denise was wonderful.
C0506,R111148,Urgent Care Anderson,2026-06,en,3,It took 6 weeks to get the referral processed.
C0507,R115010,Urgent Care Liberty,2026-08,en,5,The whole team was warm and caring.
C0508,R100557,Urgent Care Liberty,2026-07,es,2,El doctor no explico nada y se fue rapido. El interprete por video se corto varias veces.
C0509,R110957,Neurology,2026-08,en,4,Easy to find the clinic and parking was close.
C0510,R110303,Primary Care Eastgate,2026-09,en,4,We were seen right on time.
C0511,R118200,Urgent Care Liberty,2026-04,en,4,Very quick check-in and short wait.
C0512,R105187,Primary Care Eastgate,2026-02,en,4,"The whole team was warm and caring. Hardly any wait today, in and out in under an hour."
C0513,R110874,Urgent Care Liberty,2026-06,es,2,El doctor no explico nada y se fue rapido.
C0514,R101082,Endocrinology,2026-04,en,5,Great follow-up call the next day.
C0515,R107273,Cardiology,2026-01,en,2,"great, only a 4-hour wait. loved every minute of the lobby."
C0516,R104920,Pulmonary,2026-05,es,2,La sala de espera estaba sucia!
C0517,R107833,Orthopaedics,2026-07,en,2,We never got the test results until I called three times.
C0518,R117044,Gastroenterology,2026-10,en,3,The bathroom was out of order.
C0519,R111500,Gastroenterology,2026-02,en,4,Dr. Lin explained everything so clearly.
C0520,R104585,Cardiology,2026-07,en,5,"Very quick check-in and short wait. My daughter is Noah Hughes (MRN 39710695), call me at 513-555-0182."
C0521,R101439,Gastroenterology,2026-01,es,2,Nos llego una factura que no entendemos.
C0522,R117449,Urgent Care Anderson,2026-02,en,1,Our appointment got cancelled twice and we had to start over.
C0523,R100514,Urgent Care Anderson,2026-10,en,4,Everyone was so kind to my daughter.
C0524,R119139,Pulmonary,2026-03,en,2,My son was terrified and nobody helped calm him down.
C0525,R117822,Primary Care Eastgate,2026-01,en,2,The whole team was warm and caring. So nice that nobody returned my calls for 6 weeks. Five stars.
C0526,R115620,Urgent Care Liberty,2026-10,en,4,The plan changed and no one told us. The financial counselor really helped us with our bill.
C0527,R103969,Orthopaedics,2026-08,es,2,No habia estacionamiento.
C0528,R118899,Orthopaedics,2026-05,en,5,Very quick check-in and short wait.
C0529,R119278,Gastroenterology,2026-05,es,2,No habia interprete y no entendimos las instrucciones.
C0530,R117897,Neurology,2026-05,en,2,It took 6 weeks to get the referral processed.
C0531,R117152,Gastroenterology,2026-05,en,5,We were seen right on time.
C0532,R116923,Urgent Care Liberty,2026-04,en,3,"Got an appointment the same week, which was great. The waiting room was dirty and crowded."
C0533,R109906,Neurology,2026-08,en,2,Nobody called back to reschedule.
C0534,R117367,Primary Care Eastgate,2026-04,es,2,Nos perdimos buscando la clinica.
C0535,R106864,Primary Care Eastgate,2026-04,en,2,The person at check-in rolled her eyes at my questions.
C0536,R107951,Pulmonary,2026-07,es,1,Esperamos mucho tiempo en el cuarto sin que nadie viniera.
C0537,R116789,Endocrinology,2026-01,es,2,Nos perdimos buscando la clinica.
C0538,R113450,Primary Care Eastgate,2026-08,en,5,Very quick check-in and short wait.
C0539,R110607,Neurology,2026-01,en,5,Valet parking made it so easy.
C0540,R102916,Pulmonary,2026-09,es,4,El interprete fue excelente y muy paciente.
C0541,R101412,Urgent Care Anderson,2026-08,es,1,Los papeles estaban solo en ingles.
C0542,R119594,Urgent Care Anderson,2026-03,es,3,"La doctora nos explico todo muy bien. Tuve que usar a mi hija de interprete, no deberia ser asi."
C0543,R113658,Primary Care Eastgate,2026-06,en,3,"Hardly any wait today, in and out in under an hour. It took 8 weeks to get the referral processed."
C0544,R107045,Behavioral Health,2026-06,es,5,El interprete fue excelente y muy paciente.
C0545,R102007,Cardiology,2026-09,es,3,El interprete fue excelente y muy paciente. Esperamos 2 horas despues de la hora de la cita.
C0546,R102456,Orthopaedics,2026-10,es,2,Esperamos 2 horas despues de la hora de la cita.
C0547,R104344,Neurology,2026-03,en,3,The portal kept logging me out.
C0548,R116856,Primary Care Eastgate,2026-09,es,5,Conseguimos cita la misma semana.
C0549,R109590,Urgent Care Anderson,2026-02,en,2,The front desk staff were rude to us.
C0550,R111767,Neurology,2026-06,en,1,Our appointment got cancelled twice and we had to start over.
C0551,R111451,Urgent Care Anderson,2026-09,en,5,"Hardly any wait today, in and out in under an hour."
C0552,R104282,Cardiology,2026-02,en,4,Child life made the shot so much easier.
C0553,R101639,Dermatology,2026-02,en,5,We were seen right on time.
C0554,R104075,Primary Care Eastgate,2026-05,en,4,The financial counselor really helped us with our bill.
C0555,R114077,Urgent Care Anderson,2026-06,es,2,Nunca nos dieron los resultados.
C0556,R103436,Primary Care Eastgate,2026-09,es,1,Esperamos 90 minutos por un interprete por telefono.
C0557,R112852,Urgent Care Anderson,2026-04,en,2,"The nurse took time to answer all our questions. Oh good, another 12-week wait for an appointment. Perfect."
C0558,R112448,Gastroenterology,2026-06,en,5,They explained the results in a way my son understood.
C0559,R104308,Orthopaedics,2026-08,en,2,So nice that nobody returned my calls for 10 weeks. Five stars.
C0560,R100661,Primary Care Eastgate,2026-01,en,3,"Billing could not explain the charges. Got an appointment the same week, which was great."
C0561,R102426,Behavioral Health,2026-09,es,5,El personal fue muy carinoso. Nos ayudaron con la factura.
C0562,R117833,Orthopaedics,2026-08,en,5,"Hardly any wait today, in and out in under an hour."
C0563,R112042,Urgent Care Liberty,2026-06,en,3,Billing could not explain the charges.
C0564,R111008,Primary Care Eastgate,2026-01,en,5,They explained the results in a way my son understood.
C0565,R111785,Pulmonary,2026-07,en,1,Billing could not explain the charges.
C0566,R116269,Dermatology,2026-07,en,4,Child life made the shot so much easier.
C0567,R109365,Urgent Care Anderson,2026-02,es,3,El doctor no explico nada y se fue rapido. Nos atendieron a tiempo.
C0568,R103513,Neurology,2026-03,es,4,"Casi no esperamos, muy rapido."
C0569,R115450,Behavioral Health,2026-08,en,5,We were seen right on time.
C0570,R100352,Pulmonary,2026-02,en,4,They explained the results in a way my son understood.
C0571,R117768,Behavioral Health,2026-08,en,4,The whole team was warm and caring.
C0572,R111942,Gastroenterology,2026-03,en,5,"Hardly any wait today, in and out in under an hour."
C0573,R100592,Orthopaedics,2026-05,en,2,The person at check-in rolled her eyes at my questions.
C0574,R100869,Pulmonary,2026-06,en,5,"Hardly any wait today, in and out in under an hour."
C0575,R110933,Orthopaedics,2026-05,en,5,The financial counselor really helped us with our bill.
C0576,R117532,Pulmonary,2026-02,en,5,Scheduling was easy and the reminder call helped.
C0577,R113958,Orthopaedics,2026-09,en,5,"Got an appointment the same week, which was great."
C0578,R111609,Cardiology,2026-08,en,3,Valet parking made it so easy. It was freezing in the exam room.
C0579,R112944,Urgent Care Anderson,2026-05,en,5,Dr. Lin explained everything so clearly.
C0580,R110596,Urgent Care Liberty,2026-09,en,5,Child life made the shot so much easier.
C0581,R109694,Allergy,2026-07,en,4,Valet parking made it so easy.
C0582,R115685,Allergy,2026-08,en,4,The interpreter was very helpful.
C0583,R117387,Orthopaedics,2026-09,es,4,El interprete fue excelente y muy paciente. La enfermera contesto todas nuestras preguntas.
C0584,R106960,Primary Care Eastgate,2026-06,es,2,Los papeles estaban solo en ingles. Mi hijo lloro mucho y nadie lo calmo.
C0585,R115735,Pulmonary,2026-03,en,3,The person at check-in rolled her eyes at my questions. They explained the results in a way my son understood.
C0586,R116488,Orthopaedics,2026-06,en,3,The front desk staff were rude to us.
C0587,R117558,Urgent Care Liberty,2026-03,en,5,Nurse Beth was wonderful.
C0588,R119559,Primary Care Eastgate,2026-07,es,2,El seguro no pago y nadie nos explico por que. Nos trataron mal en la recepcion.
C0589,R112695,Primary Care Eastgate,2026-08,en,5,They explained the results in a way my son understood.
C0590,R112470,Pulmonary,2026-06,en,2,So nice that nobody returned my calls for 6 weeks. Five stars. I was on hold for 45 minutes trying to schedule.
C0591,R101689,Urgent Care Liberty,2026-02,en,5,The front desk was friendly and welcoming.
C0592,R113091,Dermatology,2026-08,en,5,The whole team was warm and caring.
C0593,R104807,Pulmonary,2026-06,en,2,The first available appointment was 6 weeks out. Billing could not explain the charges.
C0594,R114923,Primary Care Eastgate,2026-04,en,4,Scheduling was easy and the reminder call helped. We waited 2 hours past our appointment time and nobody told us why.
C0595,R118681,Gastroenterology,2026-02,es,5,El personal fue muy carinoso.
C0596,R117415,Orthopaedics,2026-04,en,4,We were seen right on time. The front desk staff were rude to us.
C0597,R114954,Primary Care Eastgate,2026-08,en,5,Easy to find the clinic and parking was close.
C0598,R115796,Behavioral Health,2026-10,es,5,Conseguimos cita la misma semana.
C0599,R108581,Urgent Care Anderson,2026-07,en,2,Staff seemed annoyed with my child.
C0600,R107994,Endocrinology,2026-06,en,3,The waiting room was dirty and crowded. We were seen right on time.
C0601,R101211,Gastroenterology,2026-09,en,2,Sat in the exam room for over an hour before anyone came in.
C0602,R104982,Behavioral Health,2026-01,es,5,Todos fueron muy amables con mi hijo.
C0603,R104461,Urgent Care Anderson,2026-09,en,2,Again: The doctor rushed and did not answer my questions.
C0604,R119566,Dermatology,2026-03,en,3,Very quick check-in and short wait. Nobody called back to reschedule.
C0605,R114386,Pulmonary,2026-05,en,5,"Got an appointment the same week, which was great."
C0606,R109698,Behavioral Health,2026-09,en,5,Easy to find the clinic and parking was close.
C0607,R118722,Urgent Care Anderson,2026-02,en,5,Easy to find the clinic and parking was close.
C0608,R102934,Primary Care Eastgate,2026-10,en,5,Nurse Femi was wonderful.
C0609,R112526,Cardiology,2026-01,en,4,We were seen right on time.
C0610,R115290,Orthopaedics,2026-06,en,4,The whole team was warm and caring.
C0611,R104370,Behavioral Health,2026-07,en,5,The front desk was friendly and welcoming.
C0612,R108279,Primary Care Eastgate,2026-10,en,4,Very quick check-in and short wait.
C0613,R117591,Orthopaedics,2026-01,es,2,El doctor no explico nada y se fue rapido.
C0614,R112454,Orthopaedics,2026-05,en,4,"Loved the fish tank, it kept my kids busy."
C0615,R115350,Allergy,2026-08,en,1,Insurance was billed wrong and it took months to fix.
C0616,R118994,Cardiology,2026-07,en,5,"Got an appointment the same week, which was great."
C0617,R100544,Endocrinology,2026-05,es,2,No habia interprete y no entendimos las instrucciones.
C0618,R107374,Cardiology,2026-02,en,4,The nurse took time to answer all our questions.
C0619,R113314,Orthopaedics,2026-05,en,5,We were seen right on time.
C0620,R109624,Primary Care Eastgate,2026-01,en,5,They explained the results in a way my son understood.
C0621,R117906,Urgent Care Anderson,2026-03,en,2,It took 8 weeks to get the referral processed.
C0622,R116525,Allergy,2026-06,en,4,Staff were patient and respectful the whole visit.
C0623,R103239,Pulmonary,2026-10,es,3,El interprete por video se corto varias veces. Todos fueron muy amables con mi hijo.
C0624,R101429,Orthopaedics,2026-04,es,4,El personal fue muy carinoso.
C0625,R100396,Urgent Care Liberty,2026-05,en,1,The bathroom was out of order.
C0626,R101915,Allergy,2026-04,en,3,Sat in the exam room for over an hour before anyone came in. The waiting room was dirty and crowded.
C0627,R118952,Primary Care Eastgate,2026-09,en,5,Very quick check-in and short wait.
C0628,R112931,Neurology,2026-10,en,2,The first available appointment was 6 weeks out.
C0629,R113127,Pulmonary,2026-04,en,3,The blood draw was rough and it took four tries.
C0630,R100762,Urgent Care Liberty,2026-06,en,4,Valet parking made it so easy.
C0631,R104466,Primary Care Eastgate,2026-03,es,4,Conseguimos cita la misma semana.
C0632,R108860,Orthopaedics,2026-02,es,5,La enfermera contesto todas nuestras preguntas.
C0633,R112476,Allergy,2026-06,es,2,Esperamos mucho tiempo en el cuarto sin que nadie viniera.
C0634,R119191,Cardiology,2026-08,en,3,Could not find a parking spot close to the entrance with a stroller.
C0635,R101484,Behavioral Health,2026-08,en,1,"Fantastic, we only waited 60 minutes past our time. Truly a highlight of my week. The front desk was friendly and welcoming."
C0636,R114043,Orthopaedics,2026-04,en,5,"Got an appointment the same week, which was great."
C0637,R108612,Urgent Care Anderson,2026-10,es,5,El personal fue muy carinoso.
C0638,R111565,Cardiology,2026-02,en,2,We never got the test results until I called three times.
C0639,R118452,Cardiology,2026-09,en,4,Valet parking made it so easy.
C0640,R114491,Urgent Care Liberty,2026-08,en,4,Scheduling was easy and the reminder call helped.
C0641,R115290,Orthopaedics,2026-06,en,4,The whole team was warm and caring.
C0642,R116823,Behavioral Health,2026-10,en,2,"Got an appointment the same week, which was great. So nice that nobody returned my calls for 6 weeks. Five stars."
C0643,R106032,Endocrinology,2026-10,es,4,Todos fueron muy amables con mi hijo.
C0644,R106359,Pulmonary,2026-01,es,4,La doctora nos explico todo muy bien. Esperamos 45 minutos por un interprete por telefono.
C0645,R100173,Orthopaedics,2026-07,en,3,We got a surprise bill for $900. They explained the results in a way my son understood.
C0646,R104386,Orthopaedics,2026-04,en,1,Way too long a wait. Our appointment was at 9 and we saw the doctor at noon.
C0647,R111743,Urgent Care Liberty,2026-02,en,2,The blood draw was rough and it took four tries. The front desk staff were rude to us.
C0648,R112793,Gastroenterology,2026-06,es,1,La espera fue de 90 minutos con un nino enfermo. Esperamos 45 minutos por un interprete por telefono.
C0649,R111379,Primary Care Eastgate,2026-06,en,1,It took 12 weeks to get the referral processed.
C0650,R101257,Urgent Care Anderson,2026-01,en,2,"Oh good, another 8-week wait for an appointment. Perfect."
C0651,R113230,Primary Care Eastgate,2026-10,en,1,The first available appointment was 6 weeks out.
C0652,R101963,Urgent Care Anderson,2026-05,en,5,"Hardly any wait today, in and out in under an hour. The nurse took time to answer all our questions."
C0653,R113884,Urgent Care Anderson,2026-06,en,4,Very quick check-in and short wait.
C0654,R103412,Gastroenterology,2026-08,en,2,The doctor rushed and did not answer my questions.
C0655,R116917,Orthopaedics,2026-09,en,5,"They used a numbing cream and bubbles, my daughter barely cried."
C0656,R104925,Gastroenterology,2026-02,en,5,Child life made the shot so much easier.
C0657,R101306,Urgent Care Liberty,2026-02,en,3,We got a surprise bill for $900. Nurse Femi was wonderful.
C0658,R116646,Urgent Care Anderson,2026-09,en,5,We were seen right on time.
C0659,R103155,Allergy,2026-03,en,4,Our appointment got cancelled twice and we had to start over. The financial counselor really helped us with our bill.
C0660,R114098,Urgent Care Anderson,2026-09,en,1,"Oh good, another 6-week wait for an appointment. Perfect."
C0661,R115958,Urgent Care Liberty,2026-01,es,2,Esperamos 60 minutos por un interprete por telefono.
C0662,R110760,Urgent Care Liberty,2026-06,en,5,"Hardly any wait today, in and out in under an hour. They used a numbing cream and bubbles, my daughter barely cried."
C0663,R118142,Pulmonary,2026-09,en,2,Sat in the exam room for over an hour before anyone came in.
C0664,R105090,Neurology,2026-09,en,5,Dr. Gomez explained everything so clearly.
C0665,R109287,Primary Care Eastgate,2026-02,en,5,Very quick check-in and short wait.
C0666,R105701,Neurology,2026-09,es,5,Conseguimos cita la misma semana.
C0667,R103115,Urgent Care Liberty,2026-05,es,2,Los papeles estaban solo en ingles. Mi hijo Logan Morales (MRN 37118879).
C0668,R101709,Gastroenterology,2026-06,en,4,"The waiting area is clean and bright, and the play area is great. Scheduling was easy and the reminder call helped."
C0669,R106207,Neurology,2026-09,en,4,They explained the results in a way my son understood.
C0670,R116460,Behavioral Health,2026-02,en,1,The bathroom was out of order.
C0671,R117067,Allergy,2026-05,en,5,The whole team was warm and caring.
C0672,R115716,Primary Care Eastgate,2026-10,en,3,Sat in the exam room for over an hour before anyone came in.
C0673,R119545,Urgent Care Liberty,2026-01,en,5,Easy to find the clinic and parking was close.
C0674,R113675,Behavioral Health,2026-09,en,5,Staff were patient and respectful the whole visit.
C0675,R104558,Cardiology,2026-06,en,5,"Hardly any wait today, in and out in under an hour."
C0676,R114670,Gastroenterology,2026-05,en,5,The front desk was friendly and welcoming.
C0677,R116140,Primary Care Eastgate,2026-05,en,3,The bathroom was out of order. We were seen right on time.
C0678,R102692,Neurology,2026-02,en,4,"Got an appointment the same week, which was great."
C0679,R103307,Orthopaedics,2026-10,en,5,Easy to find the clinic and parking was close. Very quick check-in and short wait.
C0680,R115396,Urgent Care Anderson,2026-06,es,2,La primera cita disponible era en 8 semanas.
C0681,R107009,Pulmonary,2026-01,en,4,Nurse Denise was wonderful.
C0682,R100069,Urgent Care Anderson,2026-04,en,4,"The papers were only in English. Got an appointment the same week, which was great."
C0683,R116556,Orthopaedics,2026-05,en,4,The whole team was warm and caring.
C0684,R107254,Allergy,2026-04,en,5,They explained the results in a way my son understood.
C0685,R110150,Urgent Care Anderson,2026-03,es,2,"Tuve que usar a mi hija de interprete, no deberia ser asi."
C0686,R110294,Urgent Care Anderson,2026-05,en,1,The first available appointment was 6 weeks out.
C0687,R118910,Primary Care Eastgate,2026-01,es,3,Estuve en espera 60 minutos para hacer una cita.
C0688,R102291,Urgent Care Anderson,2026-10,es,2,Nos llego una factura que no entendemos.
C0689,R115760,Gastroenterology,2026-03,en,5,"Hardly any wait today, in and out in under an hour."
C0690,R106292,Primary Care Eastgate,2026-10,en,5,Very quick check-in and short wait.
C0691,R107988,Urgent Care Liberty,2026-03,en,3,Parking was full and we circled the garage for 45 minutes. Staff seemed annoyed with my child.
C0692,R108317,Cardiology,2026-06,en,5,Everyone was so kind to my daughter.
C0693,R106935,Cardiology,2026-09,en,5,Dr. Lin explained everything so clearly.
C0694,R119513,Urgent Care Liberty,2026-02,en,3,We never got the test results until I called three times.
C0695,R112679,Behavioral Health,2026-09,en,4,We were seen right on time.
C0696,R116629,Endocrinology,2026-06,en,2,So nice that nobody returned my calls for 8 weeks. Five stars.
C0697,R113084,Urgent Care Liberty,2026-01,en,2,The doctor rushed and did not answer my questions.
C0698,R103161,Endocrinology,2026-02,en,5,Text reminders are really helpful.
C0699,R102560,Primary Care Eastgate,2026-02,en,4,Child life made the shot so much easier.
C0700,R117464,Gastroenterology,2026-09,es,2,Esperamos mucho tiempo en el cuarto sin que nadie viniera.
C0701,R102281,Behavioral Health,2026-08,en,4,"Hardly any wait today, in and out in under an hour."
C0702,R104822,Urgent Care Liberty,2026-04,en,3,I felt like the provider did not listen to me.
C0703,R117687,Dermatology,2026-02,en,5,The financial counselor really helped us with our bill.
C0704,R109979,Urgent Care Anderson,2026-10,en,4,"Got an appointment the same week, which was great."
C0705,R108583,Behavioral Health,2026-05,en,3,Staff seemed annoyed with my child.
C0706,R103388,Allergy,2026-09,en,4,Scheduling was easy and the reminder call helped.
C0707,R108485,Orthopaedics,2026-05,en,5,"Got an appointment the same week, which was great."
C0708,R103864,Orthopaedics,2026-02,en,3,The bathroom was out of order.
C0709,R102014,Urgent Care Liberty,2026-06,en,3,"Hardly any wait today, in and out in under an hour. My son was terrified and nobody helped calm him down."
C0710,R107974,Urgent Care Liberty,2026-08,en,5,"Loved the fish tank, it kept my kids busy."
C0711,R102791,Gastroenterology,2026-07,en,5,We were seen right on time.
C0712,R108531,Pulmonary,2026-08,en,3,"The front desk staff were rude to us. Loved the fish tank, it kept my kids busy."
C0713,R102754,Cardiology,2026-09,en,4,The whole team was warm and caring.
C0714,R111089,Orthopaedics,2026-06,es,4,Nos ayudaron con la factura!
C0715,R104257,Urgent Care Liberty,2026-08,en,3,"My son was terrified and nobody helped calm him down. My son Lucas Coleman, MRN 32307741."
C0716,R114311,Dermatology,2026-01,en,5,"The waiting area is clean and bright, and the play area is great."
C0717,R100430,Urgent Care Liberty,2026-09,en,3,"Pharmacy line took forever, 75 minutes just to pick up one prescription."
C0718,R110390,Endocrinology,2026-10,en,4,"Loved the fish tank, it kept my kids busy."
C0719,R100416,Urgent Care Liberty,2026-04,en,1,"Oh good, another 8-week wait for an appointment. Perfect."
C0720,R102700,Urgent Care Anderson,2026-07,en,4,"Hardly any wait today, in and out in under an hour. The doctor rushed and did not answer my questions."
C0721,R106999,Cardiology,2026-07,en,2,The person at check-in rolled her eyes at my questions.
C0722,R103573,Endocrinology,2026-07,en,5,The interpreter was very helpful.
C0723,R111636,Urgent Care Liberty,2026-03,es,2,Nunca nos dieron los resultados. No habia estacionamiento.
C0724,R104604,Gastroenterology,2026-04,es,2,Mi hijo lloro mucho y nadie lo calmo.
C0725,R111349,Gastroenterology,2026-06,es,2,Nunca nos dieron los resultados.
C0726,R108782,Gastroenterology,2026-08,en,1,"Oh good, another 12-week wait for an appointment. Perfect."
C0727,R117442,Endocrinology,2026-01,en,5,"Nurse Ana was wonderful. Hardly any wait today, in and out in under an hour."
C0728,R101651,Pulmonary,2026-02,en,5,Very quick check-in and short wait.
C0729,R119032,Pulmonary,2026-02,en,3,Nurse Beth was wonderful. We never got the test results until I called three times.
C0730,R111205,Allergy,2026-05,en,1,"It was freezing in the exam room. This is Emma Morales's mom, call me at 513-555-0152."
C0731,R112688,Allergy,2026-08,es,4,"Casi no esperamos, muy rapido."
C0732,R100225,Behavioral Health,2026-09,en,2,The waiting room was dirty and crowded.
C0733,R107600,Orthopaedics,2026-07,en,5,The front desk was friendly and welcoming.
C0734,R107589,Behavioral Health,2026-09,en,5,Easy to find the clinic and parking was close.
C0735,R105810,Primary Care Eastgate,2026-04,en,5,Scheduling was easy and the reminder call helped. Everyone was so kind to my daughter.
C0736,R118979,Urgent Care Liberty,2026-04,es,1,El interprete por video se corto varias veces.
C0737,R114582,Urgent Care Liberty,2026-06,en,3,We waited 2 hours past our appointment time and nobody told us why.
C0738,R119317,Primary Care Eastgate,2026-07,en,3,Online check-in did not work so we had to fill everything out again.
C0739,R100614,Allergy,2026-10,en,3,The signs to the clinic were confusing and we got lost.
C0740,R119013,Urgent Care Anderson,2026-08,es,2,El doctor no explico nada y se fue rapido.
C0741,R118419,Primary Care Eastgate,2026-03,es,2,Cancelaron la cita dos veces. Los papeles estaban solo en ingles.
C0742,R100626,Neurology,2026-10,en,1,Love paying $900 to park for a 15 minute visit. Brilliant system. Everyone was so kind to my daughter.
C0743,R115840,Allergy,2026-02,en,5,"Got an appointment the same week, which was great. They explained the results in a way my son understood."
C0744,R113362,Urgent Care Anderson,2026-10,en,5,"They used a numbing cream and bubbles, my daughter barely cried."
C0745,R109681,Primary Care Eastgate,2026-10,en,5,The interpreter was very helpful.
C0746,R112167,Pulmonary,2026-05,en,4,Nobody called back to reschedule. Nurse Beth was wonderful.
C0747,R107449,Primary Care Eastgate,2026-05,en,5,"Got an appointment the same week, which was great."
C0748,R102519,Urgent Care Anderson,2026-05,es,3,La espera fue de 50 minutos con un nino enfermo.
C0749,R110033,Urgent Care Liberty,2026-02,es,5,La enfermera contesto todas nuestras preguntas.
C0750,R105689,Primary Care Eastgate,2026-05,es,2,Mi hijo lloro mucho y nadie lo calmo.
C0751,R114594,Pulmonary,2026-02,es,4,Fue facil estacionarse.
C0752,R118359,Orthopaedics,2026-01,en,5,Valet parking made it so easy.
C0753,R104357,Allergy,2026-01,en,1,"So nice that nobody returned my calls for 12 weeks. Five stars. Loved the fish tank, it kept my kids busy."
C0754,R109229,Pulmonary,2026-03,en,1,Way too long a wait. Our appointment was at 9 and we saw the doctor at 10:30.
C0755,R103959,Orthopaedics,2026-01,en,5,Staff were patient and respectful the whole visit.
C0756,R107687,Behavioral Health,2026-09,en,4,We were seen right on time.
C0757,R116760,Pulmonary,2026-05,en,3,Sat in the exam room for over an hour before anyone came in.
C0758,R106681,Pulmonary,2026-09,es,1,Los papeles estaban solo en ingles.
C0759,R105183,Pulmonary,2026-06,es,2,Esperamos 45 minutos por un interprete por telefono. No entendi el plan de tratamiento.
C0760,R104184,Allergy,2026-08,en,5,Scheduling was easy and the reminder call helped. Nurse Ana was wonderful.
C0761,R107368,Urgent Care Liberty,2026-08,en,3,The doctor rushed and did not answer my questions.
C0762,R100303,Orthopaedics,2026-10,es,2,La primera cita disponible era en 10 semanas.
C0763,R109205,Cardiology,2026-09,en,3,Nurse Femi was wonderful. My son was terrified and nobody helped calm him down.
C0764,R100717,Neurology,2026-05,en,5,Dr. Lin explained everything so clearly.
C0765,R110127,Urgent Care Liberty,2026-08,en,5,We were seen right on time.
C0766,R103530,Neurology,2026-07,en,3,"Nobody explained what the medicine was for. Got an appointment the same week, which was great."
C0767,R113924,Cardiology,2026-02,en,5,"Hardly any wait today, in and out in under an hour. Got an appointment the same week, which was great."
C0768,R105775,Gastroenterology,2026-07,en,4,The whole team was warm and caring.
C0769,R100316,Pulmonary,2026-10,es,4,El interprete por video se corto varias veces. El personal fue muy carinoso.
C0770,R108796,Primary Care Eastgate,2026-09,es,2,La recepcionista fue grosera con nosotros.
C0771,R111674,Urgent Care Anderson,2026-07,en,4,"The doctor rushed and did not answer my questions. The waiting area is clean and bright, and the play area is great."
C0772,R100938,Urgent Care Liberty,2026-04,en,4,"They used a numbing cream and bubbles, my daughter barely cried."
C0773,R107546,Orthopaedics,2026-04,es,1,Los papeles estaban solo en ingles.
C0774,R104779,Cardiology,2026-07,es,5,"Casi no esperamos, muy rapido."
C0775,R100837,Urgent Care Anderson,2026-07,en,4,We were seen right on time.
C0776,R108480,Primary Care Eastgate,2026-07,en,1,Very quick check-in and short wait. So nice that nobody returned my calls for 6 weeks. Five stars.
C0777,R101575,Dermatology,2026-10,en,5,The whole team was warm and caring.
C0778,R112314,Dermatology,2026-01,es,5,"Nos dieron todo en espanol, gracias. Nos atendieron a tiempo."
C0779,R106547,Dermatology,2026-06,es,5,El personal fue muy carinoso.
C0780,R106786,Orthopaedics,2026-05,en,2,"Pharmacy line took forever, 75 minutes just to pick up one prescription."
C0781,R104952,Urgent Care Anderson,2026-09,en,3,Parking costs too much for families who come every week.
C0782,R118728,Urgent Care Liberty,2026-02,es,5,La clinica estaba muy limpia.
C0783,R115370,Urgent Care Liberty,2026-05,en,2,"Fantastic, we only waited 60 minutes past our time. Truly a highlight of my week."
C0784,R109721,Behavioral Health,2026-03,es,3,Mi hijo lloro mucho y nadie lo calmo.
C0785,R115566,Urgent Care Liberty,2026-04,es,5,La enfermera contesto todas nuestras preguntas.
C0786,R105584,Orthopaedics,2026-09,en,1,"Pharmacy line took forever, 45 minutes just to pick up one prescription. The waiting room was dirty and crowded."
C0787,R110468,Primary Care Eastgate,2026-06,en,3,The waiting room was dirty and crowded.
C0788,R109796,Gastroenterology,2026-09,en,5,The nurse took time to answer all our questions.
C0789,R101235,Neurology,2026-07,en,3,The signs to the clinic were confusing and we got lost. Dr. Shah explained everything so clearly.
C0790,R113973,Gastroenterology,2026-08,en,1,So nice that nobody returned my calls for 12 weeks. Five stars. Online check-in saved us a lot of time.
C0791,R119683,Orthopaedics,2026-05,en,4,The financial counselor really helped us with our bill.
C0792,R115756,Orthopaedics,2026-09,en,4,Billing could not explain the charges. Dr. Kim explained everything so clearly.
C0793,R101616,Allergy,2026-05,en,1,Parking costs too much for families who come every week.
C0794,R101022,Endocrinology,2026-05,en,5,They explained the results in a way my son understood.
C0795,R110024,Dermatology,2026-03,en,5,The financial counselor really helped us with our bill.
C0796,R100007,Urgent Care Liberty,2026-06,es,2,Nos perdimos buscando la clinica. La espera fue de 50 minutos con un nino enfermo.
C0797,R109370,Gastroenterology,2026-07,en,3,Valet parking made it so easy. Nobody called back to reschedule.
C0798,R100592,Orthopaedics,2026-05,en,2,The person at check-in rolled her eyes at my questions.
C0799,R108199,Primary Care Eastgate,2026-03,en,1,Sat in the exam room for over an hour before anyone came in.
C0800,R116288,Endocrinology,2026-05,en,5,Child life made the shot so much easier.
C0801,R111171,Cardiology,2026-02,en,3,Our appointment got cancelled twice and we had to start over.
C0802,R112980,Urgent Care Liberty,2026-05,es,2,El interprete por video se corto varias veces.
C0803,R108782,Gastroenterology,2026-08,en,1,"Oh good, another 12-week wait for an appointment. Perfect."
C0804,R113135,Gastroenterology,2026-07,es,4,Nos ayudaron con la factura.
C0805,R107267,Gastroenterology,2026-06,en,2,I felt like the provider did not listen to me.
C0806,R114177,Gastroenterology,2026-01,en,1,We waited 2 hours past our appointment time and nobody told us why.
C0807,R115555,Pulmonary,2026-06,en,4,Very quick check-in and short wait.
C0808,R116505,Primary Care Eastgate,2026-02,en,3,Way too long a wait. Our appointment was at 9 and we saw the doctor at noon.
C0809,R107447,Urgent Care Anderson,2026-02,en,5,Great follow-up call the next day.
C0810,R108363,Cardiology,2026-01,en,4,We were seen right on time. The whole team was warm and caring.
C0811,R111899,Dermatology,2026-08,en,5,"Got an appointment the same week, which was great. Dr. Lin explained everything so clearly."
C0812,R103871,Cardiology,2026-07,en,3,"Loved the fish tank, it kept my kids busy. Insurance was billed wrong and it took months to fix."
C0813,R105054,Gastroenterology,2026-10,en,4,The front desk was friendly and welcoming.
C0814,R119351,Orthopaedics,2026-09,en,2,It was freezing in the exam room.
C0815,R106062,Gastroenterology,2026-07,en,4,"Hardly any wait today, in and out in under an hour."
C0816,R102248,Orthopaedics,2026-07,en,3,"Billing could not explain the charges. My son Elijah Ramirez, MRN 37341163."
C0817,R111978,Primary Care Eastgate,2026-03,en,5,Great follow-up call the next day.
C0818,R100497,Primary Care Eastgate,2026-09,en,5,Nurse Ana was wonderful.
C0819,R106380,Pulmonary,2026-01,en,4,Nurse Beth was wonderful.
C0820,R103787,Gastroenterology,2026-03,en,2,The lab wait was 60 minutes and my daughter was starving because she had to fast.
C0821,R118807,Urgent Care Anderson,2026-03,es,2,Esperamos 2 horas despues de la hora de la cita.
C0822,R100828,Endocrinology,2026-06,en,5,The financial counselor really helped us with our bill.
C0823,R111482,Endocrinology,2026-04,es,1,"Tuve que usar a mi hija de interprete, no deberia ser asi."
C0824,R112910,Behavioral Health,2026-04,en,1,So nice that nobody returned my calls for 12 weeks. Five stars.
C0825,R110766,Gastroenterology,2026-07,en,1,Could not find a parking spot close to the entrance with a stroller.
C0826,R116185,Gastroenterology,2026-09,en,4,Scheduling was easy and the reminder call helped.
C0827,R111341,Urgent Care Anderson,2026-09,en,5,Everyone was so kind to my daughter.
C0828,R101910,Allergy,2026-07,en,5,They explained the results in a way my son understood.
C0829,R104649,Endocrinology,2026-05,en,4,Again: The whole team was warm and caring.
C0830,R104317,Endocrinology,2026-08,en,1,Love paying $900 to park for a 15 minute visit. Brilliant system.
C0831,R101249,Behavioral Health,2026-10,en,5,Very quick check-in and short wait.
C0832,R101394,Urgent Care Anderson,2026-09,en,4,We were seen right on time.
C0833,R105785,Pulmonary,2026-04,en,5,Everyone was so kind to my daughter.
C0834,R102829,Urgent Care Liberty,2026-01,en,2,"Way too long a wait. Our appointment was at 9 and we saw the doctor at 10:30. Oh good, another 12-week wait for an appointment. Perfect."
C0835,R101365,Gastroenterology,2026-05,es,5,Conseguimos cita la misma semana.
C0836,R112664,Behavioral Health,2026-09,en,5,Very quick check-in and short wait.
C0837,R106558,Neurology,2026-05,en,5,The front desk was friendly and welcoming.
C0838,R118432,Pulmonary,2026-09,en,2,My son was terrified and nobody helped calm him down.
C0839,R103671,Cardiology,2026-04,en,2,The wait in the lobby was 90 minutes with a sick toddler.
C0840,R118152,Endocrinology,2026-02,en,5,Very quick check-in and short wait.
C0841,R117101,Cardiology,2026-06,en,4,"Loved the fish tank, it kept my kids busy."
C0842,R101120,Urgent Care Liberty,2026-10,en,2,"Fantastic, we only waited 90 minutes past our time. Truly a highlight of my week."
C0843,R119532,Allergy,2026-02,en,4,The nurse took time to answer all our questions.
C0844,R116175,Endocrinology,2026-03,en,3,The plan changed and no one told us.
C0845,R107633,Dermatology,2026-08,en,4,Staff were patient and respectful the whole visit.
C0846,R103066,Dermatology,2026-10,en,5,Great follow-up call the next day.
C0847,R108590,Primary Care Eastgate,2026-06,es,5,El interprete fue excelente y muy paciente.
C0848,R114525,Dermatology,2026-10,en,2,Very quick check-in and short wait. Love paying $24 to park for a 15 minute visit. Brilliant system.
C0849,R104007,Primary Care Eastgate,2026-02,es,2,"Tuve que usar a mi hija de interprete, no deberia ser asi."
C0850,R116224,Primary Care Eastgate,2026-04,es,3,Nunca nos dieron los resultados. Esperamos 3 horas despues de la hora de la cita.
C0851,R107924,Neurology,2026-10,en,5,"Hardly any wait today, in and out in under an hour."
C0852,R101113,Neurology,2026-03,es,5,La enfermera contesto todas nuestras preguntas.
C0853,R105208,Primary Care Eastgate,2026-02,en,4,Very quick check-in and short wait.
C0854,R115146,Allergy,2026-07,en,5,Scheduling was easy and the reminder call helped.
C0855,R106138,Urgent Care Liberty,2026-09,en,2,"Fantastic, we only waited 45 minutes past our time. Truly a highlight of my week."
C0856,R111636,Urgent Care Liberty,2026-03,es,2,Nunca nos dieron los resultados. No habia estacionamiento.
C0857,R117166,Endocrinology,2026-05,en,5,We were seen right on time.
C0858,R118414,Cardiology,2026-01,en,4,We were seen right on time.
C0859,R116037,Primary Care Eastgate,2026-01,en,5,"Valet parking made it so easy. Got an appointment the same week, which was great."
C0860,R100682,Urgent Care Liberty,2026-02,en,3,The lab wait was 75 minutes and my daughter was starving because she had to fast.
C0861,R103687,Urgent Care Anderson,2026-02,en,4,Scheduling was easy and the reminder call helped.
C0862,R113876,Behavioral Health,2026-01,en,5,Child life made the shot so much easier.
C0863,R109538,Cardiology,2026-10,en,1,We waited 4 hours past our appointment time and nobody told us why.
C0864,R110245,Urgent Care Liberty,2026-07,es,4,"Nos dieron todo en espanol, gracias."
C0865,R115821,Cardiology,2026-02,en,3,"The whole team was warm and caring. Pharmacy line took forever, 50 minutes just to pick up one prescription."
C0866,R109627,Dermatology,2026-05,en,4,Very quick check-in and short wait.
C0867,R111199,Urgent Care Liberty,2026-08,en,2,The bathroom was out of order. The portal kept logging me out.
C0868,R116426,Urgent Care Liberty,2026-05,en,5,Nurse Ana was wonderful. Great follow-up call the next day.
C0869,R103084,Primary Care Eastgate,2026-10,es,5,La doctora nos explico todo muy bien.
C0870,R111615,Primary Care Eastgate,2026-02,en,1,The doctor rushed and did not answer my questions.
C0871,R105967,Primary Care Eastgate,2026-02,en,5,Valet parking made it so easy.
C0872,R119417,Urgent Care Anderson,2026-08,en,3,It took 10 weeks to get the referral processed.
C0873,R112372,Primary Care Eastgate,2026-03,en,3,The front desk staff were rude to us.
C0874,R101620,Urgent Care Anderson,2026-04,en,2,"Billing could not explain the charges. My son Mateo Brooks, MRN 39927852."
C0875,R104677,Cardiology,2026-01,en,5,The whole team was warm and caring.
C0876,R106967,Neurology,2026-03,en,4,Scheduling was easy and the reminder call helped.
C0877,R110632,Pulmonary,2026-10,en,2,The bathroom was out of order.
C0878,R108550,Dermatology,2026-01,en,4,Dr. Kim explained everything so clearly.
C0879,R110439,Allergy,2026-01,en,2,The waiting room was dirty and crowded.
C0880,R108387,Urgent Care Anderson,2026-10,es,2,Esperamos 4 horas despues de la hora de la cita.
C0881,R116312,Behavioral Health,2026-04,en,2,"Pharmacy line took forever, 75 minutes just to pick up one prescription."
C0882,R101758,Gastroenterology,2026-04,en,2,Way too long a wait. Our appointment was at 9 and we saw the doctor at noon.
C0883,R118537,Primary Care Eastgate,2026-10,en,5,Easy to find the clinic and parking was close.
C0884,R104502,Endocrinology,2026-07,en,4,Text reminders are really helpful.
C0885,R103906,Urgent Care Liberty,2026-08,en,3,"Great follow-up call the next day. Pharmacy line took forever, 45 minutes just to pick up one prescription."
C0886,R108273,Pulmonary,2026-03,en,5,They explained the results in a way my son understood.
C0887,R101384,Orthopaedics,2026-04,en,5,The financial counselor really helped us with our bill.
C0888,R113910,Orthopaedics,2026-10,en,5,We were seen right on time.
C0889,R100560,Behavioral Health,2026-08,en,2,The waiting room was dirty and crowded. The front desk staff were rude to us.
C0890,R102432,Allergy,2026-01,en,4,Great follow-up call the next day.
C0891,R113621,Urgent Care Anderson,2026-01,es,2,La primera cita disponible era en 10 semanas.
C0892,R115491,Pulmonary,2026-07,es,3,Esperamos 60 minutos por un interprete por telefono.
C0893,R105257,Dermatology,2026-09,en,5,Nurse Denise was wonderful.
C0894,R101163,Allergy,2026-02,en,2,The plan changed and no one told us.
C0895,R100652,Endocrinology,2026-06,en,3,Our appointment got cancelled twice and we had to start over.
C0896,R118459,Primary Care Eastgate,2026-04,en,2,The wait in the lobby was 50 minutes with a sick toddler.
C0897,R112833,Cardiology,2026-09,en,2,The front desk staff were rude to us. Nobody explained what the medicine was for.
C0898,R112343,Neurology,2026-08,en,5,"Got an appointment the same week, which was great."
C0899,R115543,Urgent Care Anderson,2026-01,en,3,Insurance was billed wrong and it took months to fix. Nobody explained what the medicine was for.
C0900,R118555,Urgent Care Anderson,2026-08,en,4,Text reminders are really helpful.
C0901,R117532,Pulmonary,2026-02,en,5,Scheduling was easy and the reminder call helped.
C0902,R109190,Endocrinology,2026-03,en,3,Nurse Carlos was wonderful. The portal kept logging me out.
C0903,R108740,Pulmonary,2026-03,en,3,Everyone was so kind to my daughter. The signs to the clinic were confusing and we got lost.
C0904,R114249,Primary Care Eastgate,2026-02,en,4,We were seen right on time. Great follow-up call the next day.
C0905,R107456,Primary Care Eastgate,2026-02,en,5,Online check-in saved us a lot of time.
C0906,R116698,Urgent Care Anderson,2026-06,es,2,No habia interprete y no entendimos las instrucciones.
C0907,R115748,Cardiology,2026-01,en,1,Nobody explained what the medicine was for.
C0908,R118057,Pulmonary,2026-05,en,5,Everyone was so kind to my daughter.
C0909,R102224,Urgent Care Liberty,2026-02,en,5,Very quick check-in and short wait.
C0910,R100955,Primary Care Eastgate,2026-01,en,5,Valet parking made it so easy. Text reminders are really helpful.
C0911,R109543,Neurology,2026-03,en,5,Valet parking made it so easy.
C0912,R110112,Gastroenterology,2026-06,en,5,"Loved the fish tank, it kept my kids busy."
C0913,R109938,Pulmonary,2026-07,en,5,We were seen right on time.
C0914,R116411,Allergy,2026-09,en,2,The bathroom was out of order.
C0915,R111849,Primary Care Eastgate,2026-07,en,4,It took 10 weeks to get the referral processed. Staff were patient and respectful the whole visit.
C0916,R108065,Neurology,2026-01,en,2,Nobody called back to reschedule.
C0917,R113583,Neurology,2026-10,es,3,Esperamos mucho tiempo en el cuarto sin que nadie viniera.
C0918,R116733,Neurology,2026-10,es,3,"Casi no esperamos, muy rapido. Estuve en espera 60 minutos para hacer una cita."
C0919,R108397,Primary Care Eastgate,2026-04,es,1,Esperamos mucho tiempo en el cuarto sin que nadie viniera.
C0920,R103040,Urgent Care Anderson,2026-01,en,2,The signs to the clinic were confusing and we got lost.
C0921,R119132,Urgent Care Anderson,2026-08,es,4,La doctora nos explico todo muy bien.
C0922,R106569,Pulmonary,2026-04,en,1,It was freezing in the exam room.
C0923,R116546,Urgent Care Anderson,2026-03,en,3,It took 10 weeks to get the referral processed. Dr. Lopez explained everything so clearly.
C0924,R114959,Behavioral Health,2026-06,en,3,Could not find a parking spot close to the entrance with a stroller.
C0925,R109009,Primary Care Eastgate,2026-07,en,3,Nobody called back to reschedule. The front desk was friendly and welcoming.
C0926,R106729,Neurology,2026-03,en,5,We were seen right on time.
C0927,R100276,Allergy,2026-06,en,5,Easy to find the clinic and parking was close.
C0928,R115370,Urgent Care Liberty,2026-05,en,2,"Fantastic, we only waited 60 minutes past our time. Truly a highlight of my week."
C0929,R112007,Behavioral Health,2026-06,en,5,"Loved the fish tank, it kept my kids busy. We were seen right on time."
C0930,R106634,Allergy,2026-07,en,4,The whole team was warm and caring.
C0931,R110132,Behavioral Health,2026-02,en,5,Nurse Beth was wonderful.
C0932,R101467,Endocrinology,2026-04,es,5,"Casi no esperamos, muy rapido."
C0933,R100816,Pulmonary,2026-01,en,2,Online check-in did not work so we had to fill everything out again. Please fix this.
C0934,R118826,Behavioral Health,2026-06,es,5,"Casi no esperamos, muy rapido."
C0935,R118021,Endocrinology,2026-04,en,4,We were seen right on time.
C0936,R103278,Orthopaedics,2026-03,en,5,"The waiting area is clean and bright, and the play area is great. Scheduling was easy and the reminder call helped."
C0937,R110280,Gastroenterology,2026-06,en,1,The wait in the lobby was 90 minutes with a sick toddler. The signs to the clinic were confusing and we got lost.
C0938,R110208,Pulmonary,2026-07,en,3,Sat in the exam room for over an hour before anyone came in.
C0939,R102210,Cardiology,2026-08,en,4,They explained the results in a way my son understood.
C0940,R103177,Allergy,2026-10,es,2,"Tuve que usar a mi hija de interprete, no deberia ser asi."
C0941,R105947,Neurology,2026-02,es,4,La doctora nos explico todo muy bien. Conseguimos cita la misma semana.
C0942,R113221,Orthopaedics,2026-02,en,4,We were seen right on time.
C0943,R103458,Pulmonary,2026-03,en,4,Great follow-up call the next day.
C0944,R105520,Orthopaedics,2026-08,es,4,Todos fueron muy amables con mi hijo.
C0945,R110137,Endocrinology,2026-02,en,4,We were seen right on time. The financial counselor really helped us with our bill.
C0946,R113574,Orthopaedics,2026-05,en,4,Insurance was billed wrong and it took months to fix. Nurse Beth was wonderful.
C0947,R100385,Primary Care Eastgate,2026-08,es,2,Esperamos mucho tiempo en el cuarto sin que nadie viniera.
C0948,R118479,Behavioral Health,2026-09,en,2,The lab wait was 45 minutes and my daughter was starving because she had to fast.
C0949,R110012,Cardiology,2026-04,en,4,Dr. Okafor explained everything so clearly.
C0950,R100975,Neurology,2026-09,en,5,"Online check-in saved us a lot of time. Got an appointment the same week, which was great."
C0951,R106972,Pulmonary,2026-07,es,5,La enfermera contesto todas nuestras preguntas.
C0952,R106741,Urgent Care Anderson,2026-03,en,3,Scheduling was easy and the reminder call helped. My son was terrified and nobody helped calm him down.
C0953,R118577,Primary Care Eastgate,2026-04,en,3,I was on hold for 60 minutes trying to schedule. We were seen right on time.
C0954,R108677,Urgent Care Liberty,2026-03,es,5,Fue facil estacionarse.
C0955,R119358,Gastroenterology,2026-02,en,3,Could not find a parking spot close to the entrance with a stroller.
C0956,R101530,Endocrinology,2026-03,en,4,Staff were patient and respectful the whole visit.
C0957,R119331,Dermatology,2026-06,en,5,Valet parking made it so easy.
C0958,R114750,Urgent Care Liberty,2026-09,es,4,"Nos dieron todo en espanol, gracias. El personal fue muy carinoso."
C0959,R100339,Primary Care Eastgate,2026-07,en,3,I was on hold for 75 minutes trying to schedule. The blood draw was rough and it took four tries.
C0960,R108681,Endocrinology,2026-02,en,5,Staff were patient and respectful the whole visit.
C0961,R111599,Primary Care Eastgate,2026-04,en,5,"Loved the fish tank, it kept my kids busy. The financial counselor really helped us with our bill."
C0962,R113186,Orthopaedics,2026-02,en,4,We were seen right on time. The financial counselor really helped us with our bill.
C0963,R109389,Neurology,2026-06,es,2,Esperamos 3 horas despues de la hora de la cita.
C0964,R103352,Pulmonary,2026-07,en,5,"Got an appointment the same week, which was great."
C0965,R111158,Dermatology,2026-10,en,4,"Nurse Beth was wonderful. Loved the fish tank, it kept my kids busy."
C0966,R106595,Urgent Care Anderson,2026-05,en,5,Staff were patient and respectful the whole visit.
C0967,R105537,Orthopaedics,2026-03,en,1,"Oh good, another 8-week wait for an appointment. Perfect. Very quick check-in and short wait."
C0968,R102301,Primary Care Eastgate,2026-08,en,2,Love paying $24 to park for a 15 minute visit. Brilliant system.
C0969,R103398,Neurology,2026-04,en,3,I was on hold for 45 minutes trying to schedule. We were seen right on time.
C0970,R117224,Pulmonary,2026-03,en,3,Staff seemed annoyed with my child.
C0971,R106299,Gastroenterology,2026-10,en,4,"The person at check-in rolled her eyes at my questions. They used a numbing cream and bubbles, my daughter barely cried."
C0972,R113613,Urgent Care Liberty,2026-06,en,2,We never got the test results until I called three times.
C0973,R109481,Primary Care Eastgate,2026-08,en,2,The doctor rushed and did not answer my questions.
C0974,R112826,Dermatology,2026-06,en,5,"Hardly any wait today, in and out in under an hour. Nurse Ana was wonderful."
C0975,R114817,Pulmonary,2026-01,en,1,My son was terrified and nobody helped calm him down.
C0976,R113404,Endocrinology,2026-07,en,5,We were seen right on time.
C0977,R108404,Cardiology,2026-05,en,2,The portal kept logging me out.
C0978,R118444,Allergy,2026-09,en,4,Great follow-up call the next day.
C0979,R113667,Cardiology,2026-09,en,2,I was on hold for 45 minutes trying to schedule.
C0980,R103453,Urgent Care Liberty,2026-09,es,2,La primera cita disponible era en 8 semanas.
C0981,R116953,Dermatology,2026-07,es,2,La espera fue de 60 minutos con un nino enfermo.
C0982,R101130,Gastroenterology,2026-08,en,5,"Got an appointment the same week, which was great."
C0983,R117886,Primary Care Eastgate,2026-05,en,1,The lab wait was 75 minutes and my daughter was starving because she had to fast.
C0984,R103537,Primary Care Eastgate,2026-01,en,2,It took 10 weeks to get the referral processed.
C0985,R105020,Dermatology,2026-06,en,4,"They used a numbing cream and bubbles, my daughter barely cried."
C0986,R107678,Primary Care Eastgate,2026-07,es,5,Nos ayudaron con la factura.
C0987,R104564,Behavioral Health,2026-01,en,3,Insurance was billed wrong and it took months to fix.
C0988,R105125,Cardiology,2026-04,en,3,Our appointment got cancelled twice and we had to start over.
C0989,R101346,Urgent Care Liberty,2026-10,en,1,I felt like the provider did not listen to me.
C0990,R113388,Gastroenterology,2026-10,en,5,"Easy to find the clinic and parking was close. Got an appointment the same week, which was great."
C0991,R103336,Urgent Care Liberty,2026-02,en,3,The signs to the clinic were confusing and we got lost. The financial counselor really helped us with our bill.
C0992,R105012,Neurology,2026-08,es,1,No entendi el plan de tratamiento. No habia interprete y no entendimos las instrucciones.
C0993,R107197,Urgent Care Liberty,2026-08,es,2,No habia estacionamiento.
C0994,R106074,Orthopaedics,2026-04,es,2,Esperamos 4 horas despues de la hora de la cita.
C0995,R105328,Gastroenterology,2026-02,es,1,Esperamos mucho tiempo en el cuarto sin que nadie viniera.
C0996,R108284,Gastroenterology,2026-01,en,2,The plan changed and no one told us.
C0997,R112733,Urgent Care Liberty,2026-02,en,3,Billing could not explain the charges.
C0998,R115353,Dermatology,2026-09,en,5,"Hardly any wait today, in and out in under an hour."
C0999,R112491,Neurology,2026-06,es,3,Nos perdimos buscando la clinica.
C1000,R103130,Cardiology,2026-01,en,5,"Got an appointment the same week, which was great. Hardly any wait today, in and out in under an hour."
C1001,R105743,Urgent Care Anderson,2026-07,en,2,We never got the test results until I called three times.
C1002,R112588,Behavioral Health,2026-07,es,2,"Tuve que usar a mi hija de interprete, no deberia ser asi."
C1003,R100906,Urgent Care Liberty,2026-05,es,1,La espera fue de 45 minutos con un nino enfermo.
C1004,R103657,Pulmonary,2026-07,en,4,Easy to find the clinic and parking was close. The papers were only in English.
C1005,R101530,Endocrinology,2026-03,en,4,Staff were patient and respectful the whole visit.
C1006,R118734,Gastroenterology,2026-02,en,4,Easy to find the clinic and parking was close.
C1007,R117495,Allergy,2026-08,es,5,La enfermera contesto todas nuestras preguntas.
C1008,R102967,Primary Care Eastgate,2026-02,en,2,The signs to the clinic were confusing and we got lost.
C1009,R110994,Urgent Care Liberty,2026-10,en,5,Dr. Lin explained everything so clearly.
C1010,R106776,Primary Care Eastgate,2026-03,en,4,Child life made the shot so much easier.
C1011,R117054,Gastroenterology,2026-06,en,4,Nurse Denise was wonderful.
C1012,R109067,Allergy,2026-06,en,3,Staff seemed annoyed with my child.
C1013,R114016,Orthopaedics,2026-07,en,2,So nice that nobody returned my calls for 6 weeks. Five stars.
C1014,R118794,Gastroenterology,2026-09,en,3,Dr! Lin explained everything so clearly. The lab wait was 45 minutes and my daughter was starving because she had to fast.
C1015,R116293,Endocrinology,2026-05,es,4,Conseguimos cita la misma semana.
C1016,R107793,Gastroenterology,2026-09,en,1,The lab wait was 50 minutes and my daughter was starving because she had to fast.
C1017,R113407,Primary Care Eastgate,2026-09,en,3,"The video visit link never worked. Loved the fish tank, it kept my kids busy."
C1018,R106626,Endocrinology,2026-08,en,5,They explained the results in a way my son understood.
C1019,R113769,Orthopaedics,2026-05,en,3,Nobody explained what the medicine was for.
C1020,R119407,Cardiology,2026-08,en,1,"Nobody called back to reschedule. This is Noah Thompson's mom, call me at 513-555-0193."
C1021,R101109,Orthopaedics,2026-07,en,5,Dr. Gomez explained everything so clearly.
C1022,R109949,Gastroenterology,2026-05,en,4,"Got an appointment the same week, which was great."
C1023,R117566,Urgent Care Anderson,2026-09,es,1,La primera cita disponible era en 6 semanas.
C1024,R107614,Endocrinology,2026-05,en,4,Valet parking made it so easy.
C1025,R119441,Urgent Care Liberty,2026-09,en,1,"Oh good, another 12-week wait for an appointment. Perfect."
C1026,R105379,Cardiology,2026-04,en,2,Online check-in did not work so we had to fill everything out again.
C1027,R111063,Gastroenterology,2026-09,en,5,"Hardly any wait today, in and out in under an hour."
C1028,R105615,Gastroenterology,2026-10,en,4,"The waiting area is clean and bright, and the play area is great."
C1029,R105821,Neurology,2026-10,en,3,The wait in the lobby was 45 minutes with a sick toddler. The financial counselor really helped us with our bill.
C1030,R107506,Endocrinology,2026-06,en,4,Everyone was so kind to my daughter.
C1031,R101426,Neurology,2026-04,en,3,Staff seemed annoyed with my child. Valet parking made it so easy.
C1032,R106485,Gastroenterology,2026-09,en,1,We waited 3 hours past our appointment time and nobody told us why.
C1033,R111456,Urgent Care Anderson,2026-08,en,2,I was on hold for 50 minutes trying to schedule.
C1034,R100439,Gastroenterology,2026-10,en,5,The whole team was warm and caring.
C1035,R109543,Neurology,2026-03,en,5,Again: Valet parking made it so easy.
C1036,R110867,Urgent Care Liberty,2026-09,en,5,Text reminders are really helpful. Very quick check-in and short wait.
C1037,R111138,Gastroenterology,2026-05,en,3,Insurance was billed wrong and it took months to fix.
C1038,R101208,Orthopaedics,2026-04,en,3,Our appointment got cancelled twice and we had to start over. Billing could not explain the charges.
C1039,R115980,Orthopaedics,2026-02,es,5,Conseguimos cita la misma semana.
C1040,R117029,Gastroenterology,2026-07,en,4,Very quick check-in and short wait.
C1041,R102946,Behavioral Health,2026-05,en,4,Great follow-up call the next day.
C1042,R117736,Primary Care Eastgate,2026-03,en,3,Way too long a wait. Our appointment was at 9 and we saw the doctor at 10:30.
C1043,R102632,Orthopaedics,2026-10,en,3,"The lab wait was 45 minutes and my daughter was starving because she had to fast. Got an appointment the same week, which was great."
C1044,R111307,Orthopaedics,2026-07,en,5,Staff were patient and respectful the whole visit.
C1045,R117193,Endocrinology,2026-01,en,2,The plan changed and no one told us.
C1046,R112033,Behavioral Health,2026-05,en,5,"Got an appointment the same week, which was great."
C1047,R103860,Primary Care Eastgate,2026-08,en,4,Very quick check-in and short wait.
C1048,R102097,Primary Care Eastgate,2026-10,en,5,"Loved the fish tank, it kept my kids busy."
C1049,R109381,Pulmonary,2026-08,en,1,We waited 3 hours past our appointment time and nobody told us why.
C1050,R112805,Behavioral Health,2026-10,en,1,Sat in the exam room for over an hour before anyone came in.
C1051,R113944,Cardiology,2026-01,en,4,Scheduling was easy and the reminder call helped.
C1052,R108040,Urgent Care Liberty,2026-07,en,3,Billing could not explain the charges.
C1053,R118050,Cardiology,2026-10,en,4,Scheduling was easy and the reminder call helped. Billing could not explain the charges.
C1054,R115760,Gastroenterology,2026-03,en,5,"Hardly any wait today, in and out in under an hour."
C1055,R109954,Allergy,2026-03,en,2,"The financial counselor really helped us with our bill. Oh good, another 12-week wait for an appointment. Perfect."
C1056,R113457,Pulmonary,2026-06,en,5,We were seen right on time.
C1057,R105802,Cardiology,2026-08,en,5,The nurse took time to answer all our questions.
C1058,R117010,Urgent Care Anderson,2026-08,en,2,Staff seemed annoyed with my child.
C1059,R116940,Behavioral Health,2026-01,en,4,"Hardly any wait today, in and out in under an hour. Got an appointment the same week, which was great."
C1060,R114126,Gastroenterology,2026-10,en,1,"Valet parking made it so easy. Oh good, another 6-week wait for an appointment. Perfect."
C1061,R102979,Endocrinology,2026-03,es,2,Esperamos 45 minutos por un interprete por telefono.
C1062,R118312,Neurology,2026-09,en,5,"Got an appointment the same week, which was great."
C1063,R113276,Urgent Care Liberty,2026-02,es,2,El seguro no pago y nadie nos explico por que.
C1064,R110315,Allergy,2026-10,en,4,We waited 3 hours past our appointment time and nobody told us why. Scheduling was easy and the reminder call helped.
C1065,R100088,Urgent Care Anderson,2026-05,es,1,Esperamos mucho tiempo en el cuarto sin que nadie viniera.
C1066,R112197,Primary Care Eastgate,2026-10,en,5,Everyone was so kind to my daughter.
C1067,R116067,Urgent Care Liberty,2026-09,en,1,My son was terrified and nobody helped calm him down.
C1068,R115536,Pulmonary,2026-06,en,4,Parking costs too much for families who come every week. We were seen right on time.
C1069,R116377,Cardiology,2026-03,en,2,Parking was full and we circled the garage for 60 minutes.
C1070,R100601,Urgent Care Anderson,2026-05,en,2,We never got the test results until I called three times. The bathroom was out of order.
C1071,R110328,Gastroenterology,2026-07,en,2,"Oh good, another 6-week wait for an appointment. Perfect."
C1072,R116534,Behavioral Health,2026-09,en,2,The wait in the lobby was 75 minutes with a sick toddler.
C1073,R115598,Cardiology,2026-04,en,5,"Hardly any wait today, in and out in under an hour."
C1074,R109526,Neurology,2026-05,en,4,Nurse Denise was wonderful.
C1075,R103138,Cardiology,2026-06,en,5,Nurse Femi was wonderful.
C1076,R104137,Pulmonary,2026-05,en,3,It was freezing in the exam room.
C1077,R102538,Pulmonary,2026-08,en,5,We were seen right on time.
C1078,R110493,Urgent Care Liberty,2026-04,en,1,The wait in the lobby was 90 minutes with a sick toddler.
C1079,R105028,Gastroenterology,2026-03,en,3,Very quick check-in and short wait. Could not find a parking spot close to the entrance with a stroller.
C1080,R105461,Neurology,2026-01,en,1,Online check-in did not work so we had to fill everything out again.
C1081,R115610,Cardiology,2026-02,en,3,I was on hold for 90 minutes trying to schedule.
C1082,R117353,Orthopaedics,2026-08,en,5,Staff were patient and respectful the whole visit. The financial counselor really helped us with our bill.
C1083,R102992,Behavioral Health,2026-10,es,2,No habia interprete y no entendimos las instrucciones.
C1084,R102344,Urgent Care Liberty,2026-05,en,2,"Great, only a 4-hour wait. Loved every minute of the lobby."
C1085,R113867,Urgent Care Liberty,2026-09,en,2,The blood draw was rough and it took four tries.
C1086,R102785,Pulmonary,2026-01,en,5,"Got an appointment the same week, which was great."
C1087,R116389,Gastroenterology,2026-07,en,5,Everyone was so kind to my daughter.
C1088,R101057,Cardiology,2026-07,en,5,Staff were patient and respectful the whole visit.
C1089,R100695,Primary Care Eastgate,2026-03,en,2,Online check-in did not work so we had to fill everything out again.
C1090,R104882,Gastroenterology,2026-05,en,5,Staff were patient and respectful the whole visit.
C1091,R110232,Gastroenterology,2026-08,en,1,The bathroom was out of order.
C1092,R116889,Orthopaedics,2026-06,en,4,Very quick check-in and short wait.
C1093,R111058,Dermatology,2026-03,en,5,Valet parking made it so easy. The nurse took time to answer all our questions.
C1094,R103097,Gastroenterology,2026-03,es,3,Todos fueron muy amables con mi hijo. El interprete por video se corto varias veces.
C1095,R119126,Gastroenterology,2026-07,en,5,"Got an appointment the same week, which was great."
C1096,R104263,Urgent Care Liberty,2026-08,en,2,I was on hold for 60 minutes trying to schedule.
C1097,R118867,Cardiology,2026-04,es,2,El seguro no pago y nadie nos explico por que.
C1098,R104123,Orthopaedics,2026-07,en,5,"Valet parking made it so easy. Got an appointment the same week, which was great."
C1099,R108158,Primary Care Eastgate,2026-05,en,5,"They used a numbing cream and bubbles, my daughter barely cried. The interpreter was very helpful."
C1100,R100810,Pulmonary,2026-09,en,3,Billing could not explain the charges. Parking was full and we circled the garage for 90 minutes.
C1101,R105837,Endocrinology,2026-04,en,3,Scheduling was easy and the reminder call helped. We waited 2 hours past our appointment time and nobody told us why.
C1102,R104135,Primary Care Eastgate,2026-07,en,5,Nurse Femi was wonderful.
C1103,R109609,Orthopaedics,2026-08,en,5,The interpreter was very helpful.
C1104,R104070,Dermatology,2026-08,en,5,The nurse took time to answer all our questions.
C1105,R113543,Endocrinology,2026-08,en,3,The person at check-in rolled her eyes at my questions.
C1106,R101376,Neurology,2026-04,es,5,"Nos dieron todo en espanol, gracias."
C1107,R107872,Cardiology,2026-03,es,1,No entendi el plan de tratamiento.
C1108,R106087,Primary Care Eastgate,2026-03,en,3,We never got the test results until I called three times. The financial counselor really helped us with our bill.
C1109,R113441,Cardiology,2026-07,en,5,Everyone was so kind to my daughter.
C1110,R108020,Primary Care Eastgate,2026-04,en,5,Scheduling was easy and the reminder call helped.
C1111,R100744,Gastroenterology,2026-05,en,2,Our appointment got cancelled twice and we had to start over.
C1112,R100116,Urgent Care Anderson,2026-03,es,3,El interprete por video se corto varias veces.
C1113,R109813,Gastroenterology,2026-03,en,4,Dr. Gomez explained everything so clearly. Insurance was billed wrong and it took months to fix.
C1114,R105389,Neurology,2026-08,en,4,Staff were patient and respectful the whole visit.
C1115,R108062,Urgent Care Anderson,2026-10,es,1,No entendi el plan de tratamiento.
C1116,R110303,Primary Care Eastgate,2026-09,en,4,We were seen right on time.
C1117,R116511,Gastroenterology,2026-10,en,4,Insurance was billed wrong and it took months to fix. Everyone was so kind to my daughter.
C1118,R105849,Allergy,2026-03,en,5,"Very quick check-in and short wait. This is Camila Coleman's mom, call me at 513-555-0150."
C1119,R119254,Dermatology,2026-04,en,5,Scheduling was easy and the reminder call helped.
C1120,R107622,Urgent Care Liberty,2026-01,en,3,The wait in the lobby was 75 minutes with a sick toddler.
C1121,R103992,Neurology,2026-10,en,5,Very quick check-in and short wait.
C1122,R100987,Allergy,2026-02,en,3,Parking was full and we circled the garage for 90 minutes. Scheduling was easy and the reminder call helped.
C1123,R101474,Pulmonary,2026-04,en,2,The plan changed and no one told us.
C1124,R107731,Behavioral Health,2026-06,en,4,We were seen right on time.
C1125,R112115,Cardiology,2026-10,en,4,"Got an appointment the same week, which was great."
C1126,R106423,Pulmonary,2026-04,en,5,"The financial counselor really helped us with our bill. Loved the fish tank, it kept my kids busy."
C1127,R111401,Primary Care Eastgate,2026-05,en,4,"The front desk was friendly and welcoming. Hardly any wait today, in and out in under an hour."
C1128,R110166,Gastroenterology,2026-05,es,5,Conseguimos cita la misma semana.
C1129,R104474,Allergy,2026-10,en,5,The front desk was friendly and welcoming.
C1130,R105682,Primary Care Eastgate,2026-07,en,1,Parking costs too much for families who come every week.
C1131,R103553,Primary Care Eastgate,2026-01,en,4,Easy to find the clinic and parking was close.
C1132,R114896,Orthopaedics,2026-10,en,5,The whole team was warm and caring.
C1133,R119145,Pulmonary,2026-04,en,3,The lab wait was 50 minutes and my daughter was starving because she had to fast.
C1134,R116035,Gastroenterology,2026-10,en,4,"Hardly any wait today, in and out in under an hour."
C1135,R119607,Gastroenterology,2026-03,en,3,The wait in the lobby was 90 minutes with a sick toddler.
C1136,R109237,Dermatology,2026-08,en,5,Scheduling was easy and the reminder call helped.
C1137,R103544,Urgent Care Liberty,2026-01,en,3,The front desk was friendly and welcoming. Way too long a wait. Our appointment was at 9 and we saw the doctor at 10:30.
C1138,R114244,Orthopaedics,2026-04,es,2,Los papeles estaban solo en ingles!
C1139,R105392,Primary Care Eastgate,2026-10,en,4,"Got an appointment the same week, which was great."
C1140,R117983,Pulmonary,2026-08,en,5,"Hardly any wait today, in and out in under an hour. Scheduling was easy and the reminder call helped."
C1141,R117264,Pulmonary,2026-09,en,2,The person at check-in rolled her eyes at my questions.
C1142,R116097,Dermatology,2026-01,en,2,The waiting room was dirty and crowded.
C1143,R110805,Urgent Care Anderson,2026-01,en,5,Great follow-up call the next day.
C1144,R117045,Pulmonary,2026-08,es,4,No habia interprete y no entendimos las instrucciones. Fue facil estacionarse.
C1145,R104300,Primary Care Eastgate,2026-06,es,2,No habia interprete y no entendimos las instrucciones.
C1146,R109968,Neurology,2026-08,en,4,They explained the results in a way my son understood.
C1147,R109090,Urgent Care Liberty,2026-10,en,2,The person at check-in rolled her eyes at my questions.
C1148,R104623,Gastroenterology,2026-06,en,4,"The waiting area is clean and bright, and the play area is great. The whole team was warm and caring."
C1149,R115609,Urgent Care Liberty,2026-10,en,4,Very quick check-in and short wait.
C1150,R116606,Orthopaedics,2026-10,en,3,Staff seemed annoyed with my child.
C1151,R100493,Allergy,2026-09,en,4,Very quick check-in and short wait.
C1152,R106751,Pulmonary,2026-07,en,2,The papers were only in English.
C1153,R108932,Pulmonary,2026-01,en,5,"Hardly any wait today, in and out in under an hour. The waiting area is clean and bright, and the play area is great."
C1154,R106815,Urgent Care Liberty,2026-10,en,5,"Hardly any wait today, in and out in under an hour."
C1155,R106142,Dermatology,2026-02,en,5,We were seen right on time.
C1156,R110198,Orthopaedics,2026-07,en,1,We never got the test results until I called three times.
C1157,R102949,Pulmonary,2026-08,en,3,Everyone was so kind to my daughter. Our appointment got cancelled twice and we had to start over.
C1158,R108997,Primary Care Eastgate,2026-09,en,4,Text reminders are really helpful.
C1159,R100975,Neurology,2026-09,en,5,"Online check-in saved us a lot of time. Got an appointment the same week, which was great."
C1160,R106107,Primary Care Eastgate,2026-02,en,3,We got a surprise bill for $250. The whole team was warm and caring.
C1161,R109658,Orthopaedics,2026-02,en,1,Insurance was billed wrong and it took months to fix.
C1162,R102162,Primary Care Eastgate,2026-08,es,3,Los papeles estaban solo en ingles. Conseguimos cita la misma semana.
C1163,R108634,Neurology,2026-08,en,2,Online check-in did not work so we had to fill everything out again.
C1164,R109490,Dermatology,2026-06,en,5,"Got an appointment the same week, which was great. Nurse Denise was wonderful."
C1165,R109993,Dermatology,2026-10,en,3,The plan changed and no one told us. We were seen right on time.
C1166,R101257,Urgent Care Anderson,2026-01,en,2,"Oh good, another 8-week wait for an appointment. Perfect."
C1167,R104698,Urgent Care Liberty,2026-07,en,3,I was on hold for 90 minutes trying to schedule.
C1168,R108381,Urgent Care Anderson,2026-05,en,4,The financial counselor really helped us with our bill.
C1169,R108378,Orthopaedics,2026-01,en,2,The first available appointment was 8 weeks out.
C1170,R103501,Orthopaedics,2026-01,en,5,Online check-in saved us a lot of time.
C1171,R111536,Orthopaedics,2026-01,en,2,We got a surprise bill for $18.
C1172,R105238,Dermatology,2026-09,en,5,The nurse took time to answer all our questions. Valet parking made it so easy.
C1173,R118070,Urgent Care Liberty,2026-10,es,3,El personal fue muy carinoso. No entendi el plan de tratamiento.
C1174,R105524,Pulmonary,2026-07,en,3,The plan changed and no one told us.
C1175,R103634,Dermatology,2026-05,en,4,Scheduling was easy and the reminder call helped.
C1176,R109051,Neurology,2026-01,en,5,The financial counselor really helped us with our bill. Child life made the shot so much easier.
C1177,R111246,Orthopaedics,2026-05,en,5,Great follow-up call the next day.
C1178,R115101,Cardiology,2026-09,en,4,Very quick check-in and short wait.
C1179,R103886,Neurology,2026-08,en,5,Very quick check-in and short wait.
C1180,R111972,Primary Care Eastgate,2026-09,en,5,Dr. Gomez explained everything so clearly.
C1181,R111657,Urgent Care Anderson,2026-10,en,4,Easy to find the clinic and parking was close. The first available appointment was 10 weeks out.
C1182,R115769,Endocrinology,2026-02,en,3,The lab wait was 90 minutes and my daughter was starving because she had to fast. We never got the test results until I called three times.
C1183,R101558,Behavioral Health,2026-03,en,4,Very quick check-in and short wait.
C1184,R117420,Orthopaedics,2026-09,en,4,Child life made the shot so much easier. Very quick check-in and short wait.
C1185,R104728,Endocrinology,2026-08,es,5,Conseguimos cita la misma semana.
C1186,R107338,Endocrinology,2026-08,es,3,Nos atendieron a tiempo. El interprete por video se corto varias veces.
C1187,R112773,Urgent Care Liberty,2026-08,en,2,The plan changed and no one told us.
C1188,R102410,Urgent Care Liberty,2026-10,en,2,Sat in the exam room for over an hour before anyone came in.
C1189,R106159,Endocrinology,2026-03,en,2,"Pharmacy line took forever, 90 minutes just to pick up one prescription."
C1190,R105804,Pulmonary,2026-10,es,3,La primera cita disponible era en 10 semanas.
C1191,R108687,Gastroenterology,2026-01,en,4,We were seen right on time.
C1192,R108429,Neurology,2026-10,en,3,The front desk was friendly and welcoming. Our appointment got cancelled twice and we had to start over.
C1193,R112333,Urgent Care Liberty,2026-01,en,2,So nice that nobody returned my calls for 10 weeks. Five stars.
C1194,R108658,Allergy,2026-01,en,4,The portal kept logging me out. Dr. Lin explained everything so clearly.
C1195,R100445,Gastroenterology,2026-03,en,2,Billing could not explain the charges.
C1196,R113820,Allergy,2026-03,en,5,The financial counselor really helped us with our bill.
C1197,R115299,Gastroenterology,2026-04,en,3,The bathroom was out of order. Scheduling was easy and the reminder call helped.
C1198,R100980,Urgent Care Anderson,2026-03,es,2,Los papeles estaban solo en ingles.
C1199,R101074,Pulmonary,2026-03,en,4,Parking was full and we circled the garage for 50 minutes. Everyone was so kind to my daughter.
C1200,R109646,Urgent Care Anderson,2026-06,en,2,"Great, only a 4-hour wait. Loved every minute of the lobby."
C1201,R100105,Cardiology,2026-02,en,1,The wait in the lobby was 45 minutes with a sick toddler.
C1202,R107169,Behavioral Health,2026-02,en,3,Nobody explained what the medicine was for. The front desk was friendly and welcoming.
C1203,R115039,Cardiology,2026-08,en,5,The financial counselor really helped us with our bill.
C1204,R103014,Primary Care Eastgate,2026-07,es,3,El interprete fue excelente y muy paciente. La espera fue de 50 minutos con un nino enfermo.
C1205,R108872,Primary Care Eastgate,2026-01,en,3,I was on hold for 75 minutes trying to schedule.
C1206,R107865,Dermatology,2026-10,en,5,"Got an appointment the same week, which was great."
C1207,R107318,Orthopaedics,2026-04,en,4,Dr. Gomez explained everything so clearly.
C1208,R116891,Endocrinology,2026-06,en,5,Everyone was so kind to my daughter.
C1209,R114578,Endocrinology,2026-01,en,3,"Nobody called back to reschedule. My son Ethan Reyes, MRN 32825726."
C1210,R102323,Cardiology,2026-06,en,4,Everyone was so kind to my daughter.
C1211,R117392,Pulmonary,2026-04,en,5,Scheduling was easy and the reminder call helped. Easy to find the clinic and parking was close.
C1212,R119640,Primary Care Eastgate,2026-09,en,5,Easy to find the clinic and parking was close.
C1213,R117758,Urgent Care Anderson,2026-01,en,3,Sat in the exam room for over an hour before anyone came in.
C1214,R107756,Urgent Care Liberty,2026-01,en,5,The nurse took time to answer all our questions.
C1215,R105761,Urgent Care Liberty,2026-07,es,5,La enfermera contesto todas nuestras preguntas.
C1216,R116466,Allergy,2026-08,en,5,Everyone was so kind to my daughter.
C1217,R106650,Orthopaedics,2026-03,en,5,The whole team was warm and caring.
C1218,R105227,Gastroenterology,2026-06,en,3,It took 12 weeks to get the referral processed. Everyone was so kind to my daughter.
C1219,R117527,Urgent Care Anderson,2026-02,en,3,The interpreter was very helpful. The waiting room was dirty and crowded.
C1220,R110250,Urgent Care Anderson,2026-03,es,4,"Nos perdimos buscando la clinica. Casi no esperamos, muy rapido."
C1221,R112901,Dermatology,2026-04,es,5,La doctora nos explico todo muy bien. Ayudaron mucho a mi hija a no tener miedo.
C1222,R108703,Urgent Care Liberty,2026-02,en,2,Parking costs too much for families who come every week.
C1223,R116744,Endocrinology,2026-09,en,5,Everyone was so kind to my daughter.
C1224,R105233,Orthopaedics,2026-01,en,5,"Got an appointment the same week, which was great."
C1225,R104782,Urgent Care Anderson,2026-04,en,3,Easy to find the clinic and parking was close. I was on hold for 45 minutes trying to schedule.
C1226,R101833,Neurology,2026-02,en,5,Everyone was so kind to my daughter.
C1227,R117378,Primary Care Eastgate,2026-08,en,3,The first available appointment was 10 weeks out.
C1228,R101021,Primary Care Eastgate,2026-09,en,5,Scheduling was easy and the reminder call helped.
C1229,R112582,Pulmonary,2026-02,es,3,Conseguimos cita la misma semana. El doctor no explico nada y se fue rapido.
C1230,R103679,Primary Care Eastgate,2026-07,en,5,Very quick check-in and short wait.
C1231,R118074,Urgent Care Anderson,2026-10,en,1,"Wonderful experience waiting 2 hours with a feverish baby. Really, thanks so much."
C1232,R109039,Orthopaedics,2026-09,en,5,Great follow-up call the next day.
C1233,R102266,Urgent Care Liberty,2026-05,en,1,"There was no interpreter and my wife does not speak English well. Oh good, another 6-week wait for an appointment. Perfect."
C1234,R105488,Orthopaedics,2026-02,en,5,Scheduling was easy and the reminder call helped.
C1235,R106525,Neurology,2026-04,en,2,Our appointment got cancelled twice and we had to start over.
C1236,R114943,Endocrinology,2026-08,en,5,Very quick check-in and short wait.
C1237,R118917,Urgent Care Liberty,2026-07,en,2,"Wonderful experience waiting 3 hours with a feverish baby. Really, thanks so much. Online check-in did not work so we had to fill everything out again."
C1238,R119063,Urgent Care Liberty,2026-04,en,2,"The front desk staff were rude to us. This is Isabella Ramirez's mom, call me at 513-555-0137."
C1239,R114409,Behavioral Health,2026-09,es,4,"Casi no esperamos, muy rapido."
C1240,R110558,Endocrinology,2026-07,en,3,Our appointment got cancelled twice and we had to start over.
C1241,R116201,Endocrinology,2026-06,en,2,The bathroom was out of order.
C1242,R102668,Behavioral Health,2026-04,en,3,Our appointment got cancelled twice and we had to start over. The wait in the lobby was 50 minutes with a sick toddler.
C1243,R117276,Endocrinology,2026-07,es,2,La espera fue de 90 minutos con un nino enfermo.
C1244,R101032,Gastroenterology,2026-08,en,4,Valet parking made it so easy.
C1245,R102242,Primary Care Eastgate,2026-07,en,5,Nurse Carlos was wonderful.
C1246,R112719,Orthopaedics,2026-05,en,5,"The interpreter was very helpful. My daughter is Mia Brooks (MRN 38680611), call me at 513-555-0170."
C1247,R114215,Primary Care Eastgate,2026-02,en,5,The nurse took time to answer all our questions.
C1248,R101767,Pulmonary,2026-09,en,5,Very quick check-in and short wait.
C1249,R110009,Gastroenterology,2026-03,en,4,Everyone was so kind to my daughter.
C1250,R105719,Primary Care Eastgate,2026-06,en,5,They explained the results in a way my son understood.
C1251,R104030,Urgent Care Liberty,2026-05,en,3,Way too long a wait. Our appointment was at 9 and we saw the doctor at 11:15.
C1252,R110063,Behavioral Health,2026-03,en,5,Scheduling was easy and the reminder call helped.
C1253,R118787,Endocrinology,2026-01,en,5,"Hardly any wait today, in and out in under an hour."
C1254,R109739,Cardiology,2026-07,en,5,"The waiting area is clean and bright, and the play area is great. The financial counselor really helped us with our bill."
C1255,R103424,Urgent Care Anderson,2026-05,en,2,So nice that nobody returned my calls for 12 weeks. Five stars.
C1256,R101208,Orthopaedics,2026-04,en,3,our appointment got cancelled twice and we had to start over. billing could not explain the charges.
C1257,R109531,Primary Care Eastgate,2026-02,es,1,La recepcionista fue grosera con nosotros.
C1258,R101271,Pulmonary,2026-03,en,4,"Got an appointment the same week, which was great."
C1259,R105340,Behavioral Health,2026-08,es,4,Ayudaron mucho a mi hija a no tener miedo. La recepcionista fue grosera con nosotros.
C1260,R119487,Urgent Care Anderson,2026-08,en,3,Our appointment got cancelled twice and we had to start over.
C1261,R106541,Primary Care Eastgate,2026-07,en,3,"Nobody called back to reschedule. The signs to the clinic were confusing and we got lost. My daughter is Harper Reyes (MRN 37301100), call me at 513-555-0171."
C1262,R109460,Primary Care Eastgate,2026-05,es,5,La doctora nos explico todo muy bien.
C1263,R113242,Gastroenterology,2026-07,es,2,Cancelaron la cita dos veces.
C1264,R110040,Primary Care Eastgate,2026-10,en,4,Very quick check-in and short wait. Scheduling was easy and the reminder call helped.
C1265,R105304,Cardiology,2026-02,en,5,Valet parking made it so easy.
C1266,R103228,Pulmonary,2026-04,en,4,They explained the results in a way my son understood.
C1267,R115519,Pulmonary,2026-06,en,4,"Text reminders are really helpful. My son Elijah Ramirez, MRN 31914126."
C1268,R117727,Neurology,2026-01,es,2,No habia estacionamiento. Nunca nos dieron los resultados.
C1269,R101979,Primary Care Eastgate,2026-02,en,3,The front desk staff were rude to us.
C1270,R110087,Neurology,2026-06,en,4,Staff were patient and respectful the whole visit.
C1271,R110485,Neurology,2026-06,es,3,"El interprete por video se corto varias veces. Casi no esperamos, muy rapido."
C1272,R101099,Allergy,2026-06,es,5,Conseguimos cita la misma semana.
C1273,R114794,Gastroenterology,2026-02,en,3,The plan changed and no one told us. Scheduling was easy and the reminder call helped.
C1274,R118333,Dermatology,2026-01,en,5,"They used a numbing cream and bubbles, my daughter barely cried."
C1275,R102021,Cardiology,2026-10,en,5,"Hardly any wait today, in and out in under an hour."
C1276,R106638,Cardiology,2026-03,en,5,Very quick check-in and short wait.
C1277,R111686,Cardiology,2026-04,en,3,Parking was full and we circled the garage for 60 minutes.
C1278,R115882,Cardiology,2026-07,en,3,It took 10 weeks to get the referral processed.
C1279,R108629,Pulmonary,2026-04,en,5,"They used a numbing cream and bubbles, my daughter barely cried."
C1280,R113033,Urgent Care Liberty,2026-06,en,5,The front desk was friendly and welcoming.
C1281,R115722,Allergy,2026-07,en,5,Very quick check-in and short wait.
C1282,R117856,Dermatology,2026-05,en,5,Great follow-up call the next day.
C1283,R111364,Urgent Care Anderson,2026-05,en,2,Nobody explained what the medicine was for.
C1284,R109030,Cardiology,2026-04,es,5,El personal fue muy carinoso.
C1285,R104438,Neurology,2026-10,en,5,Everyone was so kind to my daughter.
C1286,R109300,Cardiology,2026-07,en,4,Valet parking made it so easy.
C1287,R104891,Gastroenterology,2026-05,en,3,The doctor rushed and did not answer my questions.
C1288,R105718,Dermatology,2026-02,en,2,Way too long a wait. Our appointment was at 9 and we saw the doctor at noon.
C1289,R109022,Neurology,2026-08,es,5,El personal fue muy carinoso.
C1290,R117451,Urgent Care Anderson,2026-04,en,2,"Dr. Shah explained everything so clearly. Oh good, another 12-week wait for an appointment. Perfect."
C1291,R102640,Primary Care Eastgate,2026-10,en,1,"Pharmacy line took forever, 60 minutes just to pick up one prescription."
C1292,R112445,Pulmonary,2026-08,en,5,The financial counselor really helped us with our bill.
C1293,R117624,Urgent Care Liberty,2026-05,en,4,The whole team was warm and caring.
C1294,R116430,Neurology,2026-06,en,2,Could not find a parking spot close to the entrance with a stroller.
C1295,R102768,Gastroenterology,2026-08,en,1,I felt like the provider did not listen to me.
C1296,R102088,Urgent Care Liberty,2026-04,en,4,"The waiting room was dirty and crowded. Hardly any wait today, in and out in under an hour."
C1297,R108964,Urgent Care Liberty,2026-02,en,4,"The plan changed and no one told us. Loved the fish tank, it kept my kids busy."
C1298,R111103,Pulmonary,2026-10,en,5,Great follow-up call the next day. The financial counselor really helped us with our bill.
C1299,R118923,Cardiology,2026-10,en,4,Child life made the shot so much easier.
C1300,R113417,Urgent Care Anderson,2026-08,en,1,We waited 3 hours past our appointment time and nobody told us why.
C1301,R101201,Neurology,2026-05,en,4,They explained the results in a way my son understood.
C1302,R113013,Primary Care Eastgate,2026-10,en,4,Very quick check-in and short wait.
C1303,R113703,Gastroenterology,2026-05,en,2,The doctor rushed and did not answer my questions.
C1304,R115847,Gastroenterology,2026-03,en,2,The waiting room was dirty and crowded.
C1305,R116407,Urgent Care Liberty,2026-09,en,3,"Hardly any wait today, in and out in under an hour. The waiting room was dirty and crowded."
C1306,R118182,Primary Care Eastgate,2026-05,es,3,Nos atendieron a tiempo. Los papeles estaban solo en ingles.
C1307,R107390,Urgent Care Liberty,2026-09,en,5,Everyone was so kind to my daughter.
C1308,R108289,Orthopaedics,2026-02,es,2,Esperamos mucho tiempo en el cuarto sin que nadie viniera. La sala de espera estaba sucia.
C1309,R112366,Urgent Care Liberty,2026-06,en,3,The doctor rushed and did not answer my questions.
C1310,R116968,Endocrinology,2026-02,en,5,Staff were patient and respectful the whole visit.
C1311,R105096,Urgent Care Anderson,2026-01,en,3,I was on hold for 45 minutes trying to schedule. The financial counselor really helped us with our bill.
C1312,R105423,Gastroenterology,2026-08,es,5,Todos fueron muy amables con mi hijo.
C1313,R106463,Primary Care Eastgate,2026-06,es,3,Estuve en espera 45 minutos para hacer una cita. Ayudaron mucho a mi hija a no tener miedo.
C1314,R117032,Allergy,2026-02,en,5,We were seen right on time.
C1315,R101699,Gastroenterology,2026-05,en,2,Insurance was billed wrong and it took months to fix. Our appointment got cancelled twice and we had to start over.
C1316,R119311,Urgent Care Liberty,2026-03,en,2,Nobody called back to reschedule.
C1317,R113716,Urgent Care Anderson,2026-05,en,5,Easy to find the clinic and parking was close.
C1318,R117159,Cardiology,2026-09,es,3,Esperamos 2 horas despues de la hora de la cita. El interprete fue excelente y muy paciente.
C1319,R107025,Cardiology,2026-08,en,4,We were seen right on time.
C1320,R114984,Urgent Care Anderson,2026-07,en,3,Parking costs too much for families who come every week.
C1321,R110383,Gastroenterology,2026-08,en,2,"Pharmacy line took forever, 90 minutes just to pick up one prescription."
C1322,R116193,Endocrinology,2026-09,en,2,"The front desk was friendly and welcoming. Fantastic, we only waited 50 minutes past our time. Truly a highlight of my week."
C1323,R109213,Endocrinology,2026-05,en,1,Way too long a wait. Our appointment was at 9 and we saw the doctor at 10:30.
C1324,R119476,Urgent Care Liberty,2026-06,en,2,The blood draw was rough and it took four tries.
C1325,R112289,Gastroenterology,2026-04,en,1,The bathroom was out of order.
C1326,R105410,Pulmonary,2026-04,en,2,The plan changed and no one told us.
C1327,R114327,Gastroenterology,2026-06,en,2,We waited 4 hours past our appointment time and nobody told us why.
C1328,R101667,Allergy,2026-01,en,5,"Hardly any wait today, in and out in under an hour."
C1329,R100586,Orthopaedics,2026-08,en,1,"Fantastic, we only waited 75 minutes past our time. Truly a highlight of my week."
C1330,R108820,Urgent Care Anderson,2026-02,en,2,Nobody called back to reschedule.
C1331,R110571,Endocrinology,2026-07,en,5,Valet parking made it so easy.
C1332,R109443,Endocrinology,2026-09,en,5,"Hardly any wait today, in and out in under an hour. The financial counselor really helped us with our bill."
C1333,R104609,Primary Care Eastgate,2026-08,en,5,"Hardly any wait today, in and out in under an hour."
C1334,R104488,Urgent Care Liberty,2026-09,en,5,They explained the results in a way my son understood.
C1335,R103584,Gastroenterology,2026-01,en,5,The front desk was friendly and welcoming.
C1336,R104338,Urgent Care Anderson,2026-10,en,5,Staff were patient and respectful the whole visit.
C1337,R118698,Endocrinology,2026-03,en,5,"Hardly any wait today, in and out in under an hour. Scheduling was easy and the reminder call helped."
C1338,R108460,Orthopaedics,2026-04,es,5,El personal fue muy carinoso.
C1339,R118227,Primary Care Eastgate,2026-05,en,2,It took 8 weeks to get the referral processed.
C1340,R109865,Allergy,2026-03,en,3,The interpreter was very helpful. Our appointment got cancelled twice and we had to start over.
C1341,R114329,Urgent Care Liberty,2026-06,en,3,"Pharmacy line took forever, 50 minutes just to pick up one prescription."
C1342,R117902,Urgent Care Anderson,2026-03,en,1,"Pharmacy line took forever, 45 minutes just to pick up one prescription. It took 6 weeks to get the referral processed."
C1343,R111676,Primary Care Eastgate,2026-01,es,1,El doctor no explico nada y se fue rapido.
C1344,R109107,Orthopaedics,2026-07,en,5,They explained the results in a way my son understood.
C1345,R109800,Urgent Care Liberty,2026-06,en,2,We waited 2 hours past our appointment time and nobody told us why.
C1346,R100519,Gastroenterology,2026-01,en,5,The front desk was friendly and welcoming.
C1347,R114874,Urgent Care Anderson,2026-05,en,5,The financial counselor really helped us with our bill.
C1348,R116623,Urgent Care Anderson,2026-04,en,5,Everyone was so kind to my daughter.
C1349,R114559,Primary Care Eastgate,2026-05,en,4,Valet parking made it so easy.
C1350,R104038,Urgent Care Anderson,2026-09,en,2,"Pharmacy line took forever, 60 minutes just to pick up one prescription."
C1351,R113603,Cardiology,2026-07,en,3,The whole team was warm and caring. The wait in the lobby was 45 minutes with a sick toddler.
C1352,R110691,Urgent Care Liberty,2026-03,en,1,Nobody explained what the medicine was for.
C1353,R119386,Cardiology,2026-02,es,2,"Tuve que usar a mi hija de interprete, no deberia ser asi."
C1354,R109503,Pulmonary,2026-07,en,4,We were seen right on time.
C1355,R115436,Cardiology,2026-07,es,4,La enfermera contesto todas nuestras preguntas.
C1356,R114139,Pulmonary,2026-08,es,2,Esperamos 50 minutos por un interprete por telefono.
C1357,R101494,Primary Care Eastgate,2026-03,en,5,Scheduling was easy and the reminder call helped.
C1358,R118295,Gastroenterology,2026-04,en,4,"Hardly any wait today, in and out in under an hour."
C1359,R111368,Cardiology,2026-04,en,1,"Nobody called back to reschedule. There was no interpreter and my wife does not speak English well. My daughter is Ava Morales (MRN 37631675), call me at 513-555-0168."
C1360,R109077,Neurology,2026-08,en,1,Online check-in did not work so we had to fill everything out again!
C1361,R109191,Allergy,2026-06,en,4,Online check-in saved us a lot of time. Scheduling was easy and the reminder call helped.
C1362,R116519,Cardiology,2026-08,es,5,Conseguimos cita la misma semana.
C1363,R105495,Orthopaedics,2026-07,es,2,Esperamos mucho tiempo en el cuarto sin que nadie viniera. Cancelaron la cita dos veces.
C1364,R105245,Orthopaedics,2026-10,es,2,La primera cita disponible era en 10 semanas.
C1365,R113426,Gastroenterology,2026-03,es,3,El personal fue muy carinoso. La primera cita disponible era en 12 semanas.
C1366,R114620,Pulmonary,2026-09,en,5,The front desk was friendly and welcoming. Very quick check-in and short wait.
C1367,R110095,Allergy,2026-07,en,3,Billing could not explain the charges. Very quick check-in and short wait.
C1368,R119397,Behavioral Health,2026-07,en,5,Scheduling was easy and the reminder call helped.
C1369,R105613,Primary Care Eastgate,2026-02,en,4,Nurse Beth was wonderful.
C1370,R115628,Urgent Care Liberty,2026-01,en,3,Scheduling was easy and the reminder call helped. I felt like the provider did not listen to me.
C1371,R108945,Dermatology,2026-02,en,1,Love paying $900 to park for a 15 minute visit. Brilliant system.
C1372,R113373,Allergy,2026-04,en,5,Valet parking made it so easy.
C1373,R103194,Primary Care Eastgate,2026-01,es,1,Esperamos 3 horas despues de la hora de la cita.
C1374,R105139,Urgent Care Liberty,2026-03,en,3,"Pharmacy line took forever, 50 minutes just to pick up one prescription."
C1375,R115299,Gastroenterology,2026-04,en,3,The bathroom was out of order. Scheduling was easy and the reminder call helped.
C1376,R100851,Dermatology,2026-09,en,5,Child life made the shot so much easier. They explained the results in a way my son understood.
C1377,R112188,Gastroenterology,2026-09,en,2,Our appointment got cancelled twice and we had to start over.
C1378,R110821,Orthopaedics,2026-09,es,5,"La enfermera contesto todas nuestras preguntas. Nos dieron todo en espanol, gracias."
C1379,R107809,Orthopaedics,2026-01,es,1,El interprete por video se corto varias veces.
C1380,R104167,Urgent Care Anderson,2026-02,en,4,The financial counselor really helped us with our bill.
C1381,R100185,Urgent Care Liberty,2026-07,en,2,We never got the test results until I called three times.
C1382,R114567,Urgent Care Liberty,2026-03,es,1,Cancelaron la cita dos veces.
C1383,R109932,Neurology,2026-10,en,2,The lab wait was 45 minutes and my daughter was starving because she had to fast.
C1384,R112763,Urgent Care Anderson,2026-06,en,3,We got a surprise bill for $18.
C1385,R103492,Urgent Care Liberty,2026-08,en,5,Very quick check-in and short wait.
C1386,R100880,Dermatology,2026-01,en,4,"It took 12 weeks to get the referral processed. They used a numbing cream and bubbles, my daughter barely cried."
C1387,R118548,Primary Care Eastgate,2026-08,en,1,So nice that nobody returned my calls for 8 weeks. Five stars.
C1388,R114996,Cardiology,2026-08,en,3,Again: The portal kept logging me out.
C1389,R114151,Dermatology,2026-06,es,3,"Tuve que usar a mi hija de interprete, no deberia ser asi. Fue facil estacionarse."
C1390,R115862,Urgent Care Liberty,2026-01,en,3,The blood draw was rough and it took four tries.
C1391,R108353,Endocrinology,2026-08,en,5,They explained the results in a way my son understood.
C1392,R105670,Dermatology,2026-02,en,4,Staff were patient and respectful the whole visit. I felt like the provider did not listen to me.
C1393,R116733,Neurology,2026-10,es,3,"Casi no esperamos, muy rapido. Estuve en espera 60 minutos para hacer una cita."
C1394,R101040,Gastroenterology,2026-10,en,5,Very quick check-in and short wait.
C1395,R118302,Neurology,2026-04,es,5,Nos atendieron a tiempo.
C1396,R107784,Urgent Care Anderson,2026-05,en,2,The doctor rushed and did not answer my questions. Our appointment got cancelled twice and we had to start over.
C1397,R115874,Cardiology,2026-07,en,5,"Loved the fish tank, it kept my kids busy."
C1398,R116725,Cardiology,2026-06,en,4,Very quick check-in and short wait.
C1399,R106668,Urgent Care Anderson,2026-05,en,4,"Great follow-up call the next day. Easy to find the clinic and parking was close. My daughter is Noah Coleman (MRN 33578524), call me at 513-555-0180."
C1400,R111997,Urgent Care Liberty,2026-07,en,3,We waited 4 hours past our appointment time and nobody told us why.
C1401,R102583,Endocrinology,2026-04,en,3,"Pharmacy line took forever, 45 minutes just to pick up one prescription. The financial counselor really helped us with our bill."
C1402,R106166,Cardiology,2026-06,en,4,"Loved the fish tank, it kept my kids busy."
C1403,R108418,Urgent Care Liberty,2026-06,es,5,El personal fue muy carinoso.
C1404,R102482,Urgent Care Liberty,2026-08,en,5,"Loved the fish tank, it kept my kids busy."
C1405,R116712,Urgent Care Anderson,2026-07,es,3,Esperamos mucho tiempo en el cuarto sin que nadie viniera.
C1406,R102560,Primary Care Eastgate,2026-02,en,4,Child life made the shot so much easier.
C1407,R102073,Cardiology,2026-09,en,5,The whole team was warm and caring.
C1408,R104237,Orthopaedics,2026-04,en,3,Staff were patient and respectful the whole visit. There was no interpreter and my wife does not speak English well.
C1409,R107362,Pulmonary,2026-10,en,3,The blood draw was rough and it took four tries. We were seen right on time.
C1410,R118632,Urgent Care Liberty,2026-05,en,1,The first available appointment was 8 weeks out. The waiting room was dirty and crowded.
C1411,R112941,Pulmonary,2026-04,es,1,Los papeles estaban solo en ingles.
C1412,R109413,Urgent Care Anderson,2026-08,es,2,Nos trataron mal en la recepcion.
C1413,R105838,Urgent Care Anderson,2026-04,es,3,El doctor no explico nada y se fue rapido. Esperamos 3 horas despues de la hora de la cita.
C1414,R105860,Gastroenterology,2026-09,es,3,No entendi el plan de tratamiento.
C1415,R116929,Pulmonary,2026-10,es,3,La recepcionista fue grosera con nosotros. Esperamos 50 minutos por un interprete por telefono.
C1416,R100665,Cardiology,2026-04,en,3,The waiting room was dirty and crowded.
C1417,R104000,Urgent Care Liberty,2026-02,en,5,Scheduling was easy and the reminder call helped.
C1418,R118010,Urgent Care Liberty,2026-08,en,2,We waited 3 hours past our appointment time and nobody told us why.
C1419,R106938,Pulmonary,2026-02,en,4,Scheduling was easy and the reminder call helped.
C1420,R113696,Urgent Care Anderson,2026-01,en,2,Amazing how the portal logs me out every single time. Great job.
C1421,R115205,Allergy,2026-03,en,5,Scheduling was easy and the reminder call helped.
C1422,R113932,Urgent Care Liberty,2026-06,es,5,La doctora nos explico todo muy bien.
C1423,R110893,Urgent Care Anderson,2026-02,en,3,We got a surprise bill for $480.
C1424,R104191,Urgent Care Liberty,2026-08,en,1,Parking costs too much for families who come every week. Nobody called back to reschedule.
C1425,R106004,Gastroenterology,2026-04,es,1,No habia interprete y no entendimos las instrucciones. Estuve en espera 60 minutos para hacer una cita.
C1426,R115857,Behavioral Health,2026-05,en,5,The nurse took time to answer all our questions.
C1427,R107075,Endocrinology,2026-04,en,4,The front desk was friendly and welcoming.
C1428,R100529,Gastroenterology,2026-04,en,2,The lab wait was 45 minutes and my daughter was starving because she had to fast.
C1429,R107402,Neurology,2026-04,en,5,Easy to find the clinic and parking was close.
C1430,R102326,Endocrinology,2026-05,es,3,No habia interprete y no entendimos las instrucciones. Todos fueron muy amables con mi hijo.
C1431,R103953,Pulmonary,2026-03,en,2,The signs to the clinic were confusing and we got lost.
C1432,R106945,Allergy,2026-10,en,5,The financial counselor really helped us with our bill. Very quick check-in and short wait.
C1433,R118514,Urgent Care Anderson,2026-01,en,5,We were seen right on time.
C1434,R100488,Urgent Care Anderson,2026-05,es,2,Nos llego una factura que no entendemos. Esperamos 90 minutos por un interprete por telefono.
C1435,R115576,Allergy,2026-04,en,5,Great follow-up call the next day.
C1436,R109509,Urgent Care Liberty,2026-07,en,3,Parking costs too much for families who come every week.
C1437,R106786,Orthopaedics,2026-05,en,2,"Again: Pharmacy line took forever, 75 minutes just to pick up one prescription."
C1438,R106408,Cardiology,2026-03,es,3,"Tuve que usar a mi hija de interprete, no deberia ser asi."
C1439,R102910,Primary Care Eastgate,2026-08,es,3,Esperamos 60 minutos por un interprete por telefono. Nos ayudaron con la factura.
C1440,R110856,Gastroenterology,2026-05,en,5,Very quick check-in and short wait. Scheduling was easy and the reminder call helped.
C1441,R115167,Orthopaedics,2026-02,en,2,"Great, only a 3-hour wait. Loved every minute of the lobby."
C1442,R100141,Pulmonary,2026-03,es,5,Fue facil estacionarse.
C1443,R104361,Allergy,2026-03,en,4,"Got an appointment the same week, which was great."
C1444,R105112,Urgent Care Liberty,2026-06,en,2,We never got the test results until I called three times.
C1445,R113844,Primary Care Eastgate,2026-02,en,5,"They used a numbing cream and bubbles, my daughter barely cried. Text reminders are really helpful."
C1446,R111470,Urgent Care Liberty,2026-05,en,5,Very quick check-in and short wait.
C1447,R106714,Neurology,2026-04,en,4,"Hardly any wait today, in and out in under an hour."
C1448,R114106,Allergy,2026-01,en,1,We never got the test results until I called three times.
C1449,R118849,Endocrinology,2026-08,en,2,The doctor rushed and did not answer my questions.
C1450,R119101,Allergy,2026-10,es,5,Conseguimos cita la misma semana.
C1451,R114262,Primary Care Eastgate,2026-08,en,5,"Hardly any wait today, in and out in under an hour. My daughter is Camila Nguyen (MRN 33036538), call me at 513-555-0191."
C1452,R116127,Dermatology,2026-01,en,4,Staff were patient and respectful the whole visit.
C1453,R117862,Gastroenterology,2026-04,en,5,The financial counselor really helped us with our bill.
C1454,R110890,Behavioral Health,2026-07,en,2,Staff seemed annoyed with my child.
C1455,R100445,Gastroenterology,2026-03,en,2,Billing could not explain the charges.
C1456,R110636,Behavioral Health,2026-01,en,2,I felt like the provider did not listen to me.
C1457,R100244,Dermatology,2026-07,es,2,Los papeles estaban solo en ingles.
C1458,R118692,Urgent Care Anderson,2026-05,en,5,The financial counselor really helped us with our bill.
C1459,R103055,Neurology,2026-07,en,1,So nice that nobody returned my calls for 6 weeks. Five stars.
C1460,R101135,Behavioral Health,2026-07,en,5,Valet parking made it so easy.
C1461,R111121,Primary Care Eastgate,2026-04,en,2,It took 6 weeks to get the referral processed.
C1462,R100884,Urgent Care Liberty,2026-02,en,2,"Oh good, another 10-week wait for an appointment. Perfect. The doctor rushed and did not answer my questions."
C1463,R100796,Cardiology,2026-09,es,2,El interprete por video se corto varias veces.
C1464,R105928,Pulmonary,2026-01,es,2,No habia interprete y no entendimos las instrucciones.
C1465,R119624,Urgent Care Liberty,2026-09,en,4,The whole team was warm and caring.
C1466,R108725,Endocrinology,2026-09,es,3,Mi hijo lloro mucho y nadie lo calmo.
C1467,R114320,Endocrinology,2026-01,en,2,"Wonderful experience waiting 4 hours with a feverish baby. Really, thanks so much. Nurse Carlos was wonderful."
C1468,R106588,Urgent Care Liberty,2026-04,es,2,No habia interprete y no entendimos las instrucciones. Nunca nos dieron los resultados.
C1469,R102899,Primary Care Eastgate,2026-03,en,5,Easy to find the clinic and parking was close.
C1470,R105536,Dermatology,2026-02,en,4,Dr. Shah explained everything so clearly.
C1471,R113383,Allergy,2026-01,en,4,Child life made the shot so much easier.
C1472,R109767,Gastroenterology,2026-01,en,4,Great follow-up call the next day.
C1473,R100734,Allergy,2026-05,es,3,Los papeles estaban solo en ingles.
C1474,R106254,Endocrinology,2026-04,en,5,Great follow-up call the next day.
C1475,R119447,Primary Care Eastgate,2026-02,en,2,The lab wait was 45 minutes and my daughter was starving because she had to fast.
C1476,R105884,Urgent Care Liberty,2026-07,en,2,I felt like the provider did not listen to me.
C1477,R119117,Endocrinology,2026-07,es,1,Nos perdimos buscando la clinica.
C1478,R113101,Gastroenterology,2026-08,en,2,Parking was full and we circled the garage for 90 minutes.
C1479,R100313,Primary Care Eastgate,2026-01,en,5,"Got an appointment the same week, which was great. The waiting area is clean and bright, and the play area is great."
C1480,R105315,Pulmonary,2026-10,es,2,No habia estacionamiento. Cancelaron la cita dos veces.
C1481,R103466,Urgent Care Liberty,2026-07,en,2,Parking costs too much for families who come every week. I felt like teh provider did not listen to me.
C1482,R111358,Pulmonary,2026-07,es,5,"Casi no esperamos, muy rapido."
C1483,R119023,Urgent Care Anderson,2026-02,en,5,The financial counselor really helped us with our bill.
C1484,R107235,Orthopaedics,2026-01,en,5,Easy to find the clinic and parking was close.
C1485,R114289,Primary Care Eastgate,2026-07,en,5,Scheduling was easy and the reminder call helped.
C1486,R115815,Urgent Care Anderson,2026-03,en,2,We got a surprise bill for $480. Staff seemed annoyed with my child.
C1487,R102334,Urgent Care Liberty,2026-04,en,5,The nurse took time to answer all our questions.
C1488,R114915,Allergy,2026-10,en,2,It was freezing in the exam room.
C1489,R106826,Orthopaedics,2026-07,en,3,"The whole team was warm and caring. Pharmacy line took forever, 45 minutes just to pick up one prescription."
C1490,R104397,Urgent Care Anderson,2026-03,en,5,Valet parking made it so easy.
C1491,R104994,Gastroenterology,2026-01,es,3,Cancelaron la cita dos veces.
C1492,R105364,Primary Care Eastgate,2026-07,en,3,The blood draw was rough and it took four tries.
C1493,R106884,Urgent Care Anderson,2026-07,en,3,It took 12 weeks to get the referral processed.
C1494,R104734,Endocrinology,2026-04,en,3,The front desk staff were rude to us. Very quick check-in and short wait.
C1495,R100368,Urgent Care Liberty,2026-02,en,1,The plan changed and no one told us.
C1496,R107738,Primary Care Eastgate,2026-09,es,1,No entendi el plan de tratamiento.
C1497,R111413,Neurology,2026-08,en,4,The front desk staff were rude to us. Online check-in saved us a lot of time.
C1498,R113305,Cardiology,2026-08,en,5,Dr. Gomez explained everything so clearly.
C1499,R114438,Gastroenterology,2026-03,en,3,The signs to the clinic were confusing and we got lost.
C1500,R105429,Neurology,2026-03,en,5,Dr. Gomez explained everything so clearly.
C1501,R105121,Orthopaedics,2026-06,en,3,"Pharmacy line took forever, 60 minutes just to pick up one prescription."
C1502,R115002,Gastroenterology,2026-07,en,5,Very quick check-in and short wait.
C1503,R112213,Behavioral Health,2026-10,en,2,The wait in the lobby was 60 minutes with a sick toddler. I was on hold for 50 minutes trying to schedule.
C1504,R112105,Urgent Care Liberty,2026-10,en,4,The front desk staff were rude to us. They explained the results in a way my son understood.
C1505,R111704,Neurology,2026-09,es,1,Estuve en espera 45 minutos para hacer una cita.
C1506,R112706,Urgent Care Anderson,2026-07,en,5,"The waiting area is clean and bright, and the play area is great."
C1507,R112120,Behavioral Health,2026-09,en,1,The wait in the lobby was 75 minutes with a sick toddler.
C1508,R101454,Urgent Care Anderson,2026-10,en,5,The interpreter was very helpful.
C1509,R113057,Orthopaedics,2026-10,es,3,No entendi el plan de tratamiento.
C1510,R106694,Gastroenterology,2026-10,en,3,The plan changed and no one told us.
C1511,R117302,Neurology,2026-03,en,3,The person at check-in rolled her eyes at my questions. Sat in the exam room for over an hour before anyone came in.
C1512,R118279,Urgent Care Liberty,2026-02,es,5,El personal fue muy carinoso.
C1513,R101725,Urgent Care Anderson,2026-10,en,4,We were seen right on time.
C1514,R114759,Primary Care Eastgate,2026-01,es,3,No habia estacionamiento.
C1515,R109058,Endocrinology,2026-05,en,5,Easy to find the clinic and parking was close.
C1516,R114503,Orthopaedics,2026-06,en,5,Child life made the shot so much easier.
C1517,R119087,Gastroenterology,2026-06,en,5,"Hardly any wait today, in and out in under an hour. Staff were patient and respectful the whole visit."
C1518,R106318,Gastroenterology,2026-08,es,2,Esperamos 75 minutos por un interprete por telefono.
C1519,R108079,Allergy,2026-07,en,1,"Oh good, another 8-week wait for an appointment. Perfect."
C1520,R114544,Behavioral Health,2026-09,en,4,Very quick check-in and short wait.
C1521,R106840,Pulmonary,2026-06,en,5,They explained the results in a way my son understood.
C1522,R109919,Pulmonary,2026-04,en,5,"Loved the fish tank, it kept my kids busy."
C1523,R101861,Gastroenterology,2026-07,en,4,They explained the results in a way my son understood.
C1524,R107195,Primary Care Eastgate,2026-06,en,1,"It was freezing in the exam room. Fantastic, we only waited 90 minutes past our time. Truly a highlight of my week."
C1525,R108967,Urgent Care Liberty,2026-01,en,4,I was on hold for 50 minutes trying to schedule. Nurse Denise was wonderful.
C1526,R118644,Primary Care Eastgate,2026-08,en,1,Sat in the exam room for over an hour before anyone came in.
C1527,R116060,Gastroenterology,2026-01,en,5,Great follow-up call the next day.
C1528,R118129,Urgent Care Liberty,2026-08,es,2,Nos trataron mal en la recepcion.
C1529,R108008,Primary Care Eastgate,2026-07,en,3,It took 12 weeks to get the referral processed. Very quick check-in and short wait.
C1530,R114420,Endocrinology,2026-07,en,1,I was on hold for 45 minutes trying to schedule.
C1531,R110720,Cardiology,2026-06,en,1,The front desk staff were rude to us.
C1532,R110536,Gastroenterology,2026-10,en,4,"The waiting area is clean and bright, and the play area is great. Hardly any wait today, in and out in under an hour."
C1533,R107957,Behavioral Health,2026-07,es,2,Esperamos 60 minutos por un interprete por telefono.
C1534,R115339,Urgent Care Anderson,2026-09,en,3,The doctor rushed and did not answer my questions. The first available appointment was 10 weeks out.
C1535,R100481,Orthopaedics,2026-07,en,4,"Hardly any wait today, in and out in under an hour."
C1536,R101552,Cardiology,2026-10,es,4,La doctora nos explico todo muy bien.
C1537,R100725,Urgent Care Liberty,2026-05,en,1,The doctor rushed and did not answer my questions.
C1538,R102612,Neurology,2026-05,en,5,Scheduling was easy and the reminder call helped.
C1539,R102666,Orthopaedics,2026-09,en,4,Staff were patient and respectful teh whole visit.
C1540,R112980,Urgent Care Liberty,2026-05,es,2,El interprete por video se corto varias veces.
C1541,R104210,Allergy,2026-03,en,5,"Got an appointment the same week, which was great. Very quick check-in and short wait."
C1542,R104419,Dermatology,2026-07,en,5,Text reminders are really helpful.
C1543,R114909,Endocrinology,2026-03,en,5,Staff were patient and respectful the whole visit.
C1544,R117310,Urgent Care Liberty,2026-05,en,2,We never got the test results until I called three times.
C1545,R100157,Cardiology,2026-09,es,2,Los papeles estaban solo en ingles.
C1546,R114468,Behavioral Health,2026-08,es,4,La clinica estaba muy limpia. Fue facil estacionarse.
C1547,R114357,Cardiology,2026-06,en,4,The interpreter was very helpful.
C1548,R115077,Dermatology,2026-04,en,5,We were seen right on time.
C1549,R114828,Urgent Care Liberty,2026-07,es,1,No habia interprete y no entendimos las instrucciones.
C1550,R106015,Neurology,2026-04,en,4,Dr. Okafor explained everything so clearly.
C1551,R105956,Pulmonary,2026-06,en,4,The front desk was friendly and welcoming.
C1552,R118096,Neurology,2026-02,en,5,"Got an appointment the same week, which was great."
C1553,R114039,Primary Care Eastgate,2026-10,en,5,We were seen right on time. The front desk was friendly and welcoming.
C1554,R118251,Gastroenterology,2026-01,es,2,El interprete por video se corto varias veces.
C1555,R117477,Allergy,2026-07,en,5,Valet parking made it so easy. The nurse took time to answer all our questions.
C1556,R117146,Allergy,2026-04,en,2,Insurance was billed wrong and it took months to fix.
C1557,R116456,Allergy,2026-07,es,1,El seguro no pago y nadie nos explico por que.
C1558,R111676,Primary Care Eastgate,2026-01,es,1,El doctor no explico nada y se fue rapido.
C1559,R107533,Pulmonary,2026-07,en,5,"Got an appointment the same week, which was great."
C1560,R112588,Behavioral Health,2026-07,es,2,"Tuve que usar a mi hija de interprete, no deberia ser asi."
C1561,R102983,Primary Care Eastgate,2026-09,en,2,Love paying $480 to park for a 15 minute visit. Brilliant system.
C1562,R111586,Urgent Care Anderson,2026-10,en,4,The financial counselor really helped us with our bill.
C1563,R117880,Pulmonary,2026-02,en,1,The bathroom was out of order.
C1564,R108028,Cardiology,2026-02,en,1,My son was terrified and nobody helped calm him down.
C1565,R102068,Primary Care Eastgate,2026-04,en,3,My son was terrified and nobody helped calm him down. The front desk was friendly and welcoming.
C1566,R112786,Orthopaedics,2026-04,en,2,Our appointment got cancelled twice and we had to start over.
C1567,R113489,Urgent Care Liberty,2026-04,en,4,"Hardly any wait today, in and out in under an hour. Nurse Denise was wonderful."
C1568,R112030,Orthopaedics,2026-07,en,4,"Got an appointment the same week, which was great."
C1569,R113207,Urgent Care Liberty,2026-06,en,2,"Great, only a 4-hour wait. Loved every minute of the lobby."
C1570,R103441,Orthopaedics,2026-03,en,4,Nurse Femi was wonderful.
C1571,R119323,Urgent Care Liberty,2026-05,en,3,The bathroom was out of order.
C1572,R110835,Urgent Care Anderson,2026-06,en,2,The bathroom was out of order.
C1573,R108572,Urgent Care Anderson,2026-07,en,2,The papers were only in English.
C1574,R105277,Allergy,2026-07,en,4,"Got an appointment the same week, which was great."
C1575,R108119,Gastroenterology,2026-01,en,3,We never got the test results until I called three times.
C1576,R114880,Primary Care Eastgate,2026-04,en,5,The financial counselor really helped us with our bill.
C1577,R114123,Endocrinology,2026-06,en,5,The financial counselor really helped us with our bill.
C1578,R111185,Gastroenterology,2026-07,en,4,Staff were patient and respectful the whole visit.
C1579,R119726,Neurology,2026-09,es,3,Nunca nos dieron los resultados.
C1580,R101570,Cardiology,2026-07,en,5,Great follow-up call the next day.
C1581,R106228,Urgent Care Liberty,2026-03,en,5,We were seen right on time.
C1582,R113191,Allergy,2026-10,en,5,Staff were patient and respectful the whole visit.
C1583,R114244,Orthopaedics,2026-04,es,2,Los papeles estaban solo en ingles.
C1584,R108921,Neurology,2026-01,en,3,The front desk staff were rude to us.
C1585,R107083,Neurology,2026-05,es,5,Todos fueron muy amables con mi hijo.
C1586,R110704,Urgent Care Liberty,2026-07,en,3,We waited 4 hours past our appointment time and nobody told us why.
C1587,R100546,Dermatology,2026-03,en,5,"The financial counselor really helped us with our bill. They used a numbing cream and bubbles, my daughter barely cried."
C1588,R111078,Pulmonary,2026-03,es,3,Esperamos 4 horas despues de la hora de la cita.
C1589,R113195,Urgent Care Liberty,2026-01,es,2,Los papeles estaban solo en ingles.
C1590,R112348,Endocrinology,2026-09,en,5,"Got an appointment the same week, which was great."
C1591,R114929,Behavioral Health,2026-06,es,2,Mi hijo lloro mucho y nadie lo calmo.
C1592,R110334,Endocrinology,2026-05,en,5,We were seen right on time.
C1593,R108841,Allergy,2026-03,en,1,"Fantastic, we only waited 45 minutes past our time. Truly a highlight of my week."
C1594,R115693,Urgent Care Liberty,2026-08,en,4,Online check-in saved us a lot of time.
C1595,R116005,Primary Care Eastgate,2026-04,en,5,"Hardly any wait today, in and out in under an hour."
C1596,R114535,Neurology,2026-10,es,5,Nos ayudaron con la factura.
C1597,R103667,Dermatology,2026-06,en,5,Online check-in saved us a lot of time.
C1598,R108537,Dermatology,2026-05,en,5,The nurse took time to answer all our questions.
C1599,R110978,Orthopaedics,2026-02,en,5,Staff were patient and respectful the whole visit.
C1600,R108249,Primary Care Eastgate,2026-10,en,2,I was on hold for 75 minutes trying to schedule.
C1601,R105039,Orthopaedics,2026-01,en,5,They explained the results in a way my son understood.
C1602,R101890,Pulmonary,2026-02,en,3,We were seen right on time. Billing could not explain the charges.
C1603,R107625,Cardiology,2026-05,en,5,"Very quick check-in and short wait. Loved the fish tank, it kept my kids busy."
C1604,R113248,Primary Care Eastgate,2026-06,en,3,Nobody called back to reschedule.
C1605,R111598,Urgent Care Liberty,2026-06,es,2,No habia estacionamiento. Nunca nos dieron los resultados.
C1606,R107913,Behavioral Health,2026-03,es,1,La primera cita disponible era en 6 semanas.
C1607,R116636,Urgent Care Anderson,2026-09,en,4,The front desk was friendly and welcoming.
C1608,R105357,Urgent Care Liberty,2026-02,en,3,We got a surprise bill for $18.
C1609,R112434,Primary Care Eastgate,2026-10,en,4,"Hardly any wait today, in and out in under an hour."
C1610,R104768,Endocrinology,2026-01,en,3,The person at check-in rolled her eyes at my questions. Scheduling was easy and the reminder call helped.
C1611,R116231,Endocrinology,2026-07,es,2,No habia interprete y no entendimos las instrucciones.
C1612,R118590,Urgent Care Liberty,2026-08,es,1,Nunca nos dieron los resultados. Nos llego una factura que no entendemos.
C1613,R107906,Orthopaedics,2026-03,en,2,The bathroom was out of order.
C1614,R102204,Primary Care Eastgate,2026-04,en,4,Child life made the shot so much easier.
C1615,R107568,Urgent Care Anderson,2026-05,en,5,They explained the results in a way my son understood.
C1616,R115429,Primary Care Eastgate,2026-04,en,5,"The front desk was friendly and welcoming. Got an appointment the same week, which was great."
C1617,R116876,Allergy,2026-07,es,2,"Tuve que usar a mi hija de interprete, no deberia ser asi."
C1618,R113531,Pulmonary,2026-08,en,3,Sat in the exam room for over an hour before anyone came in.
C1619,R101120,Urgent Care Liberty,2026-10,en,2,"Fantastic, we only waited 90 minutes past our time. Truly a highlight of my week."
C1620,R112307,Behavioral Health,2026-04,es,4,La doctora nos explico todo muy bien.
C1621,R111103,Pulmonary,2026-10,en,5,Great follow-up call the next day. The financial counselor really helped us with our bill. Please fix this.
C1622,R111631,Behavioral Health,2026-03,es,2,Esperamos mucho tiempo en el cuarto sin que nadie viniera. Estuve en espera 60 minutos para hacer una cita.
C1623,R101924,Urgent Care Anderson,2026-01,es,2,"Tuve que usar a mi hija de interprete, no deberia ser asi."
C1624,R106583,Orthopaedics,2026-10,en,5,The front desk was friendly and welcoming.
C1625,R107177,Pulmonary,2026-03,es,5,El personal fue muy carinoso.
C1626,R111208,Urgent Care Liberty,2026-06,en,5,Great follow-up call the next day. We were seen right on time.
C1627,R109048,Primary Care Eastgate,2026-08,en,2,It was freezing in the exam room.
C1628,R111331,Gastroenterology,2026-05,en,3,Way too long a wait. Our appointment was at 9 and we saw the doctor at noon.
C1629,R114401,Primary Care Eastgate,2026-03,en,4,They explained the results in a way my son understood.
C1630,R107355,Cardiology,2026-05,en,1,We got a surprise bill for $250.
C1631,R100216,Primary Care Eastgate,2026-05,en,4,Dr. Lopez explained everything so clearly.
C1632,R118430,Gastroenterology,2026-09,en,4,Online check-in saved us a lot of time.
C1633,R111392,Urgent Care Liberty,2026-07,en,3,Insurance was billed wrong and it took months to fix.
C1634,R100996,Urgent Care Anderson,2026-08,es,2,La sala de espera estaba sucia.
C1635,R102487,Neurology,2026-10,en,4,"Got an appointment the same week, which was great."
C1636,R101390,Neurology,2026-10,en,4,"The waiting area is clean and bright, and the play area is great. Please fix this."
C1637,R106849,Urgent Care Liberty,2026-08,es,2,Nunca nos dieron los resultados.
C1638,R103642,Neurology,2026-03,es,3,El interprete por video se corto varias veces.
C1639,R118491,Neurology,2026-02,es,1,No entendi el plan de tratamiento.
C1640,R105572,Endocrinology,2026-06,en,5,The front desk was friendly and welcoming!
C1641,R107878,Behavioral Health,2026-07,es,5,Nos atendieron a tiempo.
C1642,R107463,Allergy,2026-08,en,5,"Hardly any wait today, in and out in under an hour."
C1643,R114013,Pulmonary,2026-01,en,1,The wait in the lobby was 75 minutes with a sick toddler.
C1644,R105977,Urgent Care Liberty,2026-02,es,5,El personal fue muy carinoso.
C1645,R117181,Neurology,2026-08,en,1,"Great, only a 3-hour wait. Loved every minute of the lobby. Scheduling was easy and the reminder call helped."
C1646,R104845,Pulmonary,2026-08,en,4,The front desk was friendly and welcoming.
C1647,R103553,Primary Care Eastgate,2026-01,en,4,Easy to find the clinic and parking was close.
C1648,R114510,Pulmonary,2026-02,en,4,Valet parking made it so easy.
C1649,R110778,Endocrinology,2026-02,es,4,La enfermera contesto todas nuestras preguntas.
C1650,R115610,Cardiology,2026-02,en,3,I was on hold for 90 minutes trying to schedule.
C1651,R118794,Gastroenterology,2026-09,en,3,Dr. Lin explained everything so clearly. The lab wait was 45 minutes and my daughter was starving because she had to fast.
C1652,R111906,Neurology,2026-09,en,5,Child life made the shot so much easier. Online check-in saved us a lot of time.
C1653,R108775,Dermatology,2026-10,en,3,Staff seemed annoyed with my child.
C1654,R104332,Urgent Care Liberty,2026-04,en,5,"Got an appointment the same week, which was great."
C1655,R112999,Dermatology,2026-09,en,5,Scheduling was easy and the reminder call helped.
C1656,R113079,Neurology,2026-04,en,1,The doctor rushed and did not answer my questions.
C1657,R107484,Primary Care Eastgate,2026-10,es,1,Mi hijo lloro mucho y nadie lo calmo.
C1658,R106919,Neurology,2026-02,es,4,Conseguimos cita la misma semana.
C1659,R102955,Orthopaedics,2026-10,en,5,We were seen right on time.
C1660,R104013,Endocrinology,2026-06,es,3,Esperamos 60 minutos por un interprete por telefono.
C1661,R101196,Orthopaedics,2026-06,en,5,We were seen right on time.
C1662,R119395,Gastroenterology,2026-08,en,4,"They used a numbing cream and bubbles, my daughter barely cried."
C1663,R106805,Gastroenterology,2026-02,en,5,The financial counselor really helped us with our bill.
C1664,R117331,Allergy,2026-03,en,5,We were seen right on time.
C1665,R117257,Orthopaedics,2026-03,en,1,Love paying $24 to park for a 15 minute visit. Brilliant system.
C1666,R119516,Primary Care Eastgate,2026-01,en,1,Billing could not explain the charges.
C1667,R106773,Primary Care Eastgate,2026-08,es,3,No habia interprete y no entendimos las instrucciones. La primera cita disponible era en 8 semanas.
C1668,R119303,Primary Care Eastgate,2026-01,en,1,Nobody explained what the medicine was for.
C1669,R118973,Pulmonary,2026-04,en,1,Nurse Carlos was wonderful. So nice that nobody returned my calls for 12 weeks. Five stars.
C1670,R114192,Behavioral Health,2026-06,en,3,The waiting room was dirty and crowded. The interpreter was very helpful.
C1671,R101266,Behavioral Health,2026-04,en,4,"Hardly any wait today, in and out in under an hour."
C1672,R114428,Orthopaedics,2026-03,en,5,The front desk was friendly and welcoming. Dr. Kim explained everything so clearly.
C1673,R100910,Behavioral Health,2026-04,en,4,We were seen right on time. Online check-in saved us a lot of time.
C1674,R112540,Neurology,2026-09,en,4,Very quick check-in and short wait.
C1675,R119494,Orthopaedics,2026-08,en,5,The front desk was friendly and welcoming.
C1676,R104508,Pulmonary,2026-09,en,2,It was freezing in the exam room.
C1677,R101456,Urgent Care Liberty,2026-08,en,2,Nobody explained what the medicine was for.
C1678,R115078,Behavioral Health,2026-01,es,4,Fue facil estacionarse.
C1679,R115638,Pulmonary,2026-03,en,4,We were seen right on time.
C1680,R111501,Urgent Care Liberty,2026-07,en,3,We got a surprise bill for $480.
C1681,R110900,Orthopaedics,2026-02,en,4,Very quick check-in and short wait.
C1682,R117666,Behavioral Health,2026-07,en,4,Scheduling was easy and the reminder call helped.
C1683,R112894,Neurology,2026-08,en,1,"Wonderful experience waiting 3 hours with a feverish baby. Really, thanks so much. Scheduling was easy and the reminder call helped."
C1684,R115392,Orthopaedics,2026-05,es,3,Los papeles estaban solo en ingles.
C1685,R107300,Gastroenterology,2026-09,es,5,Conseguimos cita la misma semana.
C1686,R113921,Cardiology,2026-08,en,3,Could not find a parking spot close to the entrance with a stroller. The lab wait was 90 minutes and my daughter was starving because she had to fast.
C1687,R113527,Behavioral Health,2026-08,en,5,Very quick check-in and short wait.
C1688,R102379,Urgent Care Liberty,2026-01,en,2,My son was terrified and nobody helped calm him down.
C1689,R114220,Neurology,2026-03,en,3,The blood draw was rough and it took four tries.
C1690,R106342,Urgent Care Liberty,2026-08,en,4,Nurse Beth was wonderful.
C1691,R117838,Urgent Care Anderson,2026-05,en,5,The financial counselor really helped us with our bill.
C1692,R118530,Gastroenterology,2026-06,en,5,We were seen right on time.
C1693,R107824,Allergy,2026-02,en,5,"The front desk was friendly and welcoming. The waiting area is clean and bright, and the play area is great."
C1694,R116236,Orthopaedics,2026-01,en,1,The wait in the lobby was 50 minutes with a sick toddler.
C1695,R101929,Primary Care Eastgate,2026-08,en,5,Dr. Lopez explained everything so clearly.
C1696,R108748,Pulmonary,2026-07,es,3,La clinica estaba muy limpia. No habia interprete y no entendimos las instrucciones.
C1697,R110232,Gastroenterology,2026-08,en,1,The bathroom was out of order.
C1698,R111172,Neurology,2026-06,en,4,Valet parking made it so easy.
C1699,R112968,Neurology,2026-06,es,5,"Conseguimos cita la misma semana. Nos dieron todo en espanol, gracias."
C1700,R111492,Cardiology,2026-09,en,3,"The lab wait was 75 minutes and my daughter was starving because she had to fast. Got an appointment the same week, which was great."
C1701,R113070,Urgent Care Liberty,2026-10,en,3,Sat in the exam room for over an hour before anyone came in.
C1702,R106258,Cardiology,2026-07,en,4,"We were seen right on time. Got an appointment the same week, which was great."
C1703,R112642,Cardiology,2026-06,en,4,"Got an appointment the same week, which was great."
C1704,R110412,Urgent Care Anderson,2026-08,en,5,Valet parking made it so easy.
C1705,R100206,Neurology,2026-06,en,4,They explained the results in a way my son understood.
C1706,R100840,Urgent Care Liberty,2026-09,en,3,My son was terrified and nobody helped calm him down.
C1707,R107478,Allergy,2026-07,en,5,The interpreter was very helpful.
C1708,R116150,Behavioral Health,2026-09,es,4,Fue facil estacionarse.
C1709,R105536,Dermatology,2026-02,en,4,Dr. Shah explained everything so clearly.
C1710,R106691,Urgent Care Liberty,2026-07,es,3,La espera fue de 75 minutos con un nino enfermo.
C1711,R109833,Pulmonary,2026-02,en,5,We were seen right on time.
C1712,R119265,Behavioral Health,2026-09,en,5,Child life made the shot so much easier.
C1713,R110147,Allergy,2026-04,en,5,Very quick check-in and short wait.
C1714,R106801,Urgent Care Liberty,2026-07,en,3,The signs to the clinic were confusing and we got lost. Online check-in did not work so we had to fill everything out again.
C1715,R110396,Cardiology,2026-04,es,2,"Tuve que usar a mi hija de interprete, no deberia ser asi."
C1716,R115667,Primary Care Eastgate,2026-09,es,5,La clinica estaba muy limpia.
C1717,R104271,Endocrinology,2026-02,en,5,The financial counselor really helped us with our bill.
C1718,R110984,Gastroenterology,2026-01,en,1,The signs to the clinic were confusing and we got lost.
C1719,R104580,Behavioral Health,2026-02,es,3,Esperamos 90 minutos por un interprete por telefono. Conseguimos cita la misma semana.
C1720,R101985,Urgent Care Liberty,2026-01,en,1,Parking costs too much for families who come every week.
C1721,R107682,Orthopaedics,2026-02,en,2,It took 10 weeks to get the referral processed. The lab wait was 60 minutes and my daughter was starving because she had to fast.
C1722,R102131,Dermatology,2026-01,en,3,The nurse took time to answer all our questions. Way too long a wait. Our appointment was at 9 and we saw the doctor at 11:15.
C1723,R108952,Orthopaedics,2026-01,en,3,Nobody explained what the medicine was for.
C1724,R104518,Gastroenterology,2026-01,es,4,Esperamos mucho tiempo en el cuarto sin que nadie viniera. El interprete fue excelente y muy paciente.
C1725,R107182,Pulmonary,2026-07,en,3,Sat in the exam room for over an hour before anyone came in.
C1726,R106402,Urgent Care Anderson,2026-06,en,4,The whole team was warm and caring. Billing could not explain the charges.
C1727,R102084,Cardiology,2026-01,en,5,Very quick check-in and short wait.
C1728,R107087,Urgent Care Anderson,2026-07,es,1,No habia interprete y no entendimos las instrucciones.
C1729,R116694,Urgent Care Liberty,2026-04,en,5,"They used a numbing cream and bubbles, my daughter barely cried."
C1730,R114546,Neurology,2026-05,en,5,"Easy to find the clinic and parking was close. Hardly any wait today, in and out in under an hour."
C1731,R102625,Urgent Care Liberty,2026-02,en,1,It took 10 weeks to get the referral processed.
C1732,R103166,Primary Care Eastgate,2026-09,en,2,We never got the test results until I called three times.
C1733,R118941,Orthopaedics,2026-05,en,5,"Hardly any wait today, in and out in under an hour."
C1734,R107655,Endocrinology,2026-10,en,3,The waiting room was dirty and crowded. Valet parking made it so easy.
C1735,R105487,Cardiology,2026-02,en,5,We were seen right on time. The financial counselor really helped us with our bill.
C1736,R115638,Pulmonary,2026-03,en,4,We were seen right on time.
C1737,R102439,Cardiology,2026-01,en,5,"The whole team was warm and caring. My daughter is Mason Patel (MRN 35465232), call me at 513-555-0175."
C1738,R100949,Neurology,2026-08,en,5,Scheduling was easy and the reminder call helped.
C1739,R103776,Neurology,2026-03,en,2,Nobody explained what the medicine was for.
C1740,R101352,Primary Care Eastgate,2026-03,en,4,Very quick check-in and short wait. Please fix this.
C1741,R112020,Behavioral Health,2026-07,en,2,My son was terrified and nobody helped calm him down.
C1742,R108085,Primary Care Eastgate,2026-09,en,4,The financial counselor really helped us with our bill.
C1743,R116261,Neurology,2026-03,en,4,Nurse Ana was wonderful.
C1744,R115315,Cardiology,2026-08,en,5,"Hardly any wait today, in and out in under an hour."
C1745,R111555,Urgent Care Anderson,2026-05,en,5,"Hardly any wait today, in and out in under an hour."
C1746,R102712,Behavioral Health,2026-07,es,2,"Tuve que usar a mi hija de interprete, no deberia ser asi. El seguro no pago y nadie nos explico por que."
C1747,R106219,Urgent Care Liberty,2026-03,en,5,"the interpreter was very helpful. hardly any wait today, in and out in under an hour."
C1748,R118836,Allergy,2026-06,en,4,Online check-in saved us a lot of time.
C1749,R106010,Urgent Care Liberty,2026-07,en,2,The wait in the lobby was 90 minutes with a sick toddler.
C1750,R105993,Primary Care Eastgate,2026-05,en,3,The person at check-in rolled her eyes at my questions.
C1751,R109774,Cardiology,2026-02,es,5,Conseguimos cita la misma semana.
C1752,R107731,Behavioral Health,2026-06,en,4,We were seen right on time.
C1753,R111037,Allergy,2026-04,en,4,Very quick check-in and short wait.
C1754,R114188,Urgent Care Anderson,2026-09,en,5,Nurse Femi was wonderful.
C1755,R106334,Neurology,2026-09,en,1,It took 12 weeks to get the referral processed. We never got the test results until I called three times.
C1756,R102356,Urgent Care Liberty,2026-07,en,2,The plan changed and no one told us. Nobody called back to reschedule.
C1757,R112278,Allergy,2026-08,en,5,Child life made the shot so much easier.
C1758,R107154,Urgent Care Liberty,2026-02,es,1,No habia estacionamiento.
C1759,R112225,Behavioral Health,2026-10,en,4,"Got an appointment the same week, which was great."
C1760,R118768,Urgent Care Liberty,2026-01,en,4,"The interpreter was very helpful. My daughter is Logan Morales (MRN 31360397), call me at 513-555-0176."
C1761,R112495,Allergy,2026-04,en,5,"The waiting area is clean and bright, and the play area is great. The financial counselor really helped us with our bill."
C1762,R101176,Pulmonary,2026-01,en,3,"Loved the fish tank, it kept my kids busy. The doctor rushed and did not answer my questions."
C1763,R102624,Primary Care Eastgate,2026-10,en,4,We were seen right on time. We never got the test results until I called three times.
C1764,R101518,Primary Care Eastgate,2026-10,es,3,No habia interprete y no entendimos las instrucciones.
C1765,R119581,Orthopaedics,2026-04,en,2,Way too long a wait. Our appointment was at 9 and we saw the doctor at noon.
C1766,R114024,Behavioral Health,2026-06,es,3,Again: Nos atendieron a tiempo. El interprete por video se corto varias veces.
C1767,R116698,Urgent Care Anderson,2026-06,es,2,No habia interprete y no entendimos las instrucciones.
C1768,R104742,Pulmonary,2026-03,en,5,We were seen right on time.
C1769,R116473,Allergy,2026-03,en,5,Great follow-up call the next day.
C1770,R113653,Urgent Care Liberty,2026-05,en,3,I was on hold for 45 minutes trying to schedule.
C1771,R112815,Urgent Care Liberty,2026-03,en,5,The financial counselor really helped us with our bill.
C1772,R103250,Urgent Care Anderson,2026-02,en,4,Scheduling was easy and the reminder call helped. The papers were only in English.
C1773,R101352,Primary Care Eastgate,2026-03,en,4,Very quick check-in and short wait.
C1774,R104252,Neurology,2026-04,en,5,Valet parking made it so easy.
C1775,R112230,Urgent Care Liberty,2026-03,en,1,Parking costs too much for families who come every week.
C1776,R116166,Urgent Care Anderson,2026-09,en,5,"Got an appointment the same week, which was great. Dr. Gomez explained everything so clearly."
C1777,R100919,Neurology,2026-06,en,2,Insurance was billed wrong and it took months to fix.
C1778,R117807,Endocrinology,2026-01,en,5,Child life made the shot so much easier.
C1779,R110323,Orthopaedics,2026-09,en,3,The lab wait was 50 minutes and my daughter was starving because she had to fast.
C1780,R102307,Urgent Care Anderson,2026-08,es,5,La doctora nos explico todo muy bien.
C1781,R107530,Primary Care Eastgate,2026-01,en,2,It took 8 weeks to get the referral processed.
C1782,R115404,Primary Care Eastgate,2026-02,en,4,Great follow-up call the next day.
C1783,R113744,Urgent Care Liberty,2026-09,en,5,"The waiting area is clean and bright, and the play area is great."
C1784,R115993,Neurology,2026-08,en,4,Very quick check-in and short wait.
C1785,R103244,Pulmonary,2026-04,en,2,"Wonderful experience waiting 2 hours with a feverish baby. Really, thanks so much."
C1786,R118319,Behavioral Health,2026-01,en,5,Text reminders are really helpful.
C1787,R117159,Cardiology,2026-09,es,3,Esperamos 2 horas despues de la hora de la cita. El interprete fue excelente y muy paciente.
C1788,R117248,Orthopaedics,2026-09,es,2,Esperamos 45 minutos por un interprete por telefono.
C1789,R106470,Gastroenterology,2026-01,en,5,"Got an appointment the same week, which was great."
C1790,R110821,Orthopaedics,2026-09,es,5,"La enfermera contesto todas nuestras preguntas. Nos dieron todo en espanol, gracias."
C1791,R112506,Gastroenterology,2026-09,en,4,Nurse Ana was wonderful.
C1792,R102523,Pulmonary,2026-10,en,3,The nurse took time to answer all our questions. Staff seemed annoyed with my child.
C1793,R115070,Urgent Care Liberty,2026-02,en,4,"They used a numbing cream and bubbles, my daughter barely cried."
C1794,R104292,Urgent Care Anderson,2026-01,en,5,Very quick check-in and short wait.
C1795,R101404,Cardiology,2026-06,en,5,Very quick check-in and short wait.
C1796,R106438,Urgent Care Liberty,2026-09,en,5,Child life made the shot so much easier.
C1797,R117845,Urgent Care Anderson,2026-03,en,3,Very quick check-in and short wait. The plan changed and no one told us.
C1798,R119204,Orthopaedics,2026-06,en,5,The front desk was friendly and welcoming.
C1799,R115055,Urgent Care Liberty,2026-04,en,5,"Got an appointment the same week, which was great."
C1800,R117690,Neurology,2026-08,en,4,Insurance was billed wrong and it took months to fix. Scheduling was easy and the reminder call helped.
C1801,R106583,Orthopaedics,2026-10,en,5,The front desk was friendly and welcoming.
C1802,R119543,Neurology,2026-01,es,5,El interprete fue excelente y muy paciente.
C1803,R119298,Gastroenterology,2026-01,en,1,"Pharmacy line took forever, 50 minutes just to pick up one prescription."
C1804,R106758,Gastroenterology,2026-08,en,4,Child life made the shot so much easier.
C1805,R103516,Behavioral Health,2026-08,en,2,There was no interpreter and my wife does not speak English well.
C1806,R117583,Primary Care Eastgate,2026-08,es,4,Nos atendieron a tiempo. Esperamos 75 minutos por un interprete por telefono.
C1807,R109603,Orthopaedics,2026-03,en,2,Nobody explained what the medicine was for.
C1808,R110790,Endocrinology,2026-02,en,4,"Online check-in saved us a lot of time. Got an appointment the same week, which was great."
C1809,R116211,Cardiology,2026-01,en,5,The financial counselor really helped us with our bill.
C1810,R104577,Dermatology,2026-02,en,5,Online check-in saved us a lot of time. They explained the results in a way my son understood.
C1811,R116740,Urgent Care Liberty,2026-10,en,2,Could not find a parking spot close to the entrance with a stroller.
C1812,R106371,Urgent Care Liberty,2026-01,en,1,Parking costs too much for families who come every week. Nobody called back to reschedule.
C1813,R111424,Orthopaedics,2026-10,en,1,I felt like the provider did not listen to me.
C1814,R111664,Primary Care Eastgate,2026-01,es,5,"Fue facil estacionarse. Soy la mama de Lucas Bennett, llamenme al 513-555-0188."
C1815,R119668,Pulmonary,2026-01,en,1,The signs to the clinic were confusing and we got lost.
C1816,R102927,Orthopaedics,2026-05,en,4,"Hardly any wait today, in and out in under an hour."
C1817,R116769,Urgent Care Anderson,2026-03,es,4,Conseguimos cita la misma semana.
C1818,R108854,Cardiology,2026-10,es,3,Los papeles estaban solo en ingles.
C1819,R105080,Allergy,2026-10,es,3,La sala de espera estaba sucia. Nos atendieron a tiempo.
C1820,R107095,Primary Care Eastgate,2026-04,en,2,We never got the test results until I called three times.
C1821,R109871,Cardiology,2026-01,en,5,everyone was so kind to my daughter.
C1822,R109616,Primary Care Eastgate,2026-02,en,5,"Hardly any wait today, in and out in under an hour."
C1823,R117574,Orthopaedics,2026-07,en,2,Could not find a parking spot close to the entrance with a stroller.
C1824,R116591,Gastroenterology,2026-08,es,2,No habia interprete y no entendimos las instrucciones.
C1825,R112993,Pulmonary,2026-05,en,1,I was on hold for 90 minutes trying to schedule.
C1826,R113468,Primary Care Eastgate,2026-01,en,5,"Got an appointment the same week, which was great. My daughter is Noah Patel (MRN 38734609), call me at 513-555-0136."
C1827,R109396,Gastroenterology,2026-02,en,5,Nurse Femi was wonderful.
C1828,R113333,Orthopaedics,2026-09,en,4,"Loved the fish tank, it kept my kids busy. We got a surprise bill for $480."
C1829,R109175,Orthopaedics,2026-07,en,5,"Hardly any wait today, in and out in under an hour."
C1830,R104863,Orthopaedics,2026-02,en,2,Billing could not explain the charges.
C1831,R108077,Neurology,2026-05,en,3,Billing could not explain the charges. Everyone was so kind to my daughter.
C1832,R118000,Allergy,2026-07,es,3,No habia interprete y no entendimos las instrucciones.
C1833,R103561,Allergy,2026-03,en,4,"Got an appointment the same week, which was great."
C1834,R110368,Urgent Care Liberty,2026-10,en,4,They explained the results in a way my son understood.
C1835,R110740,Endocrinology,2026-02,en,5,We were seen right on time. Nurse Denise was wonderful.
C1836,R108264,Gastroenterology,2026-05,en,5,The financial counselor really helped us with our bill.
C1837,R107381,Urgent Care Liberty,2026-03,en,4,"The waiting area is clean and bright, and the play area is great. We got a surprise bill for $250."
C1838,R111833,Primary Care Eastgate,2026-07,en,5,"Hardly any wait today, in and out in under an hour."
C1839,R117017,Urgent Care Liberty,2026-07,en,3,The wait in the lobby was 45 minutes with a sick toddler.
C1840,R111083,Cardiology,2026-01,en,3,The wait in the lobby was 75 minutes with a sick toddler.
C1841,R103878,Pulmonary,2026-02,en,4,They explained the results in a way my son understood. Easy to find the clinic and parking was close.
C1842,R101677,Gastroenterology,2026-05,es,5,"Casi no esperamos, muy rapido."
C1843,R107896,Urgent Care Anderson,2026-09,es,1,"Tuve que usar a mi hija de interprete, no deberia ser asi."
C1844,R118160,Urgent Care Anderson,2026-03,en,2,Way too long a wait. Our appointment was at 9 and we saw the doctor at 11:15.
C1845,R104426,Behavioral Health,2026-08,en,2,The front desk staff were rude to us.
C1846,R116035,Gastroenterology,2026-10,en,4,"Hardly any wait today, in and out in under an hour."
C1847,R114887,Primary Care Eastgate,2026-06,es,5,Fue facil estacionarse.
C1848,R104899,Urgent Care Liberty,2026-09,es,2,La sala de espera estaba sucia.
C1849,R106493,Behavioral Health,2026-01,en,4,"They used a numbing cream and bubbles, my daughter barely cried."
C1850,R108448,Urgent Care Liberty,2026-07,en,4,Scheduling was easy and the reminder call helped.
C1851,R115460,Cardiology,2026-09,en,2,Billing could not explain the charges.
C1852,R114546,Neurology,2026-05,en,5,"Easy to find the clinic and parking was close. Hardly any wait today, in and out in under an hour."
C1853,R114118,Urgent Care Anderson,2026-05,en,1,"Wonderful experience waiting 2 hours with a feverish baby. Really, thanks so much. Scheduling was easy and the reminder call helped."
C1854,R111138,Gastroenterology,2026-05,en,3,Insurance was billed wrong and it took months to fix.
C1855,R102231,Gastroenterology,2026-10,en,5,"Hardly any wait today, in and out in under an hour."
C1856,R114456,Behavioral Health,2026-05,en,5,They explained the results in a way my son understood.
C1857,R107804,Cardiology,2026-02,en,5,"Hardly any wait today, in and out in under an hour."
C1858,R105348,Urgent Care Anderson,2026-02,en,1,Insurance was billed wrong and it took months to fix.
C1859,R100642,Urgent Care Liberty,2026-02,en,1,Way too long a wait. Our appointment was at 9 and we saw the doctor at noon. The signs to the clinic were confusing and we got lost.
C1860,R105443,Neurology,2026-10,en,3,The wait in the lobby was 45 minutes with a sick toddler. The financial counselor really helped us with our bill.
C1861,R109009,Primary Care Eastgate,2026-07,en,3,nobody called back to reschedule. the front desk was friendly and welcoming.
C1862,R117543,Urgent Care Liberty,2026-02,en,3,We never got the test results until I called three times.
C1863,R111933,Orthopaedics,2026-09,en,4,They explained the results in a way my son understood.
C1864,R112952,Gastroenterology,2026-05,en,5,Very quick check-in and short wait. Scheduling was easy and the reminder call helped.
C1865,R102465,Orthopaedics,2026-02,en,3,The financial counselor really helped us with our bill. The front desk staff were rude to us.
C1866,R117974,Gastroenterology,2026-05,en,5,"Loved the fish tank, it kept my kids busy."
C1867,R116718,Urgent Care Anderson,2026-10,en,2,My son was terrified and nobody helped calm him down.
C1868,R117113,Urgent Care Liberty,2026-08,en,2,We never got the test results until I called three times.
C1869,R104196,Cardiology,2026-01,en,2,Way too long a wait. Our appointment was at 9 and we saw the doctor at 11:15.
C1870,R100421,Allergy,2026-08,en,4,"Scheduling was easy and the reminder call helped. The waiting area is clean and bright, and the play area is great."
C1871,R109710,Primary Care Eastgate,2026-02,en,4,They explained the results in a way my son understood.
C1872,R109814,Orthopaedics,2026-04,en,5,Staff were patient and respectful the whole visit.
C1873,R109252,Urgent Care Liberty,2026-07,en,2,"Oh good, another 12-week wait for an appointment. Perfect."
C1874,R104970,Dermatology,2026-01,es,3,Todos fueron muy amables con mi hijo. Estuve en espera 75 minutos para hacer una cita.
C1875,R101089,Primary Care Eastgate,2026-05,es,4,Nos atendieron a tiempo.
C1876,R104752,Orthopaedics,2026-03,en,4,Great follow-up call the next day.
C1877,R109962,Behavioral Health,2026-08,en,4,Easy to find the clinic and parking was close.
C1878,R103296,Behavioral Health,2026-08,en,5,The financial counselor really helped us with our bill.
C1879,R101056,Primary Care Eastgate,2026-01,en,5,We were seen right on time.
C1880,R100453,Cardiology,2026-01,en,5,We were seen right on time.
C1881,R115901,Urgent Care Anderson,2026-10,en,2,"Great, only a 4-hour wait. Loved every minute of the lobby."
C1882,R106951,Endocrinology,2026-05,en,5,The financial counselor really helped us with our bill.
C1883,R106925,Urgent Care Anderson,2026-01,en,2,"Wonderful experience waiting 3 hours with a feverish baby. Really, thanks so much."
C1884,R107006,Urgent Care Anderson,2026-09,en,3,Could not find a parking spot close to the entrance with a stroller.
C1885,R117867,Gastroenterology,2026-02,es,3,No habia interprete y no entendimos las instrucciones.
C1886,R113863,Urgent Care Liberty,2026-02,en,2,The wait in the lobby was 75 minutes with a sick toddler.
C1887,R115941,Gastroenterology,2026-10,en,4,"Dr. Okafor explained everything so clearly. Pharmacy line took forever, 90 minutes just to pick up one prescription."
C1888,R114632,Endocrinology,2026-10,en,4,"Hardly any wait today, in and out in under an hour."
C1889,R105908,Urgent Care Liberty,2026-09,en,2,Our appointment got cancelled twice and we had to start over.
C1890,R119080,Gastroenterology,2026-03,en,1,Nobody explained what the medicine was for.
C1891,R117131,Orthopaedics,2026-03,en,2,The person at check-in rolled her eyes at my questions.
C1892,R111521,Urgent Care Liberty,2026-07,en,2,"Pharmacy line took forever, 45 minutes just to pick up one prescription."
C1893,R108899,Cardiology,2026-08,en,5,The front desk was friendly and welcoming.
C1894,R113563,Cardiology,2026-08,en,4,"Hardly any wait today, in and out in under an hour. Nurse Femi was wonderful."
C1895,R109723,Behavioral Health,2026-02,en,3,"Got an appointment the same week, which was great. The blood draw was rough and it took four tries."
C1896,R100409,Urgent Care Anderson,2026-05,en,3,We got a surprise bill for $480. Please fix this.
C1897,R119195,Neurology,2026-10,en,4,Dr. Lin explained everything so clearly.
C1898,R115198,Allergy,2026-06,en,5,Very quick check-in and short wait.
C1899,R119670,Urgent Care Liberty,2026-08,en,3,Everyone was so kind to my daughter. I felt like the provider did not listen to me.
C1900,R112394,Primary Care Eastgate,2026-08,en,2,It took 12 weeks to get the referral processed.
C1901,R118520,Endocrinology,2026-09,en,4,They explained the results in a way my son understood.
C1902,R115592,Pulmonary,2026-09,en,5,Valet parking made it so easy.
C1903,R118326,Behavioral Health,2026-07,en,2,Way too long a wait. Our appointment was at 9 and we saw the doctor at 11:15.
C1904,R104546,Pulmonary,2026-09,en,4,"Dr. Lopez explained everything so clearly. Hardly any wait today, in and out in under an hour."
C1905,R106514,Primary Care Eastgate,2026-01,en,1,I was on hold for 75 minutes trying to schedule.
C1906,R113970,Endocrinology,2026-04,en,4,"Hardly any wait today, in and out in under an hour."
C1907,R116101,Dermatology,2026-02,en,5,"Loved the fish tank, it kept my kids busy."
C1908,R118987,Orthopaedics,2026-09,en,2,"Pharmacy line took forever, 45 minutes just to pick up one prescription."
C1909,R110188,Gastroenterology,2026-06,en,2,The person at check-in rolled her eyes at my questions.
C1910,R100091,Behavioral Health,2026-09,en,5,Dr. Gomez explained everything so clearly.
C1911,R112606,Endocrinology,2026-08,en,5,The front desk was friendly and welcoming.
C1912,R104436,Gastroenterology,2026-02,es,1,Cancelaron la cita dos veces.
C1913,R102505,Neurology,2026-02,en,2,The signs to the clinic were confusing and we got lost.
C1914,R102676,Pulmonary,2026-08,es,5,"Casi no esperamos, muy rapido."
C1915,R103705,Urgent Care Liberty,2026-04,es,5,El interprete fue excelente y muy paciente.
C1916,R102347,Gastroenterology,2026-06,en,2,Way too long a wait. Our appointment was at 9 and we saw the doctor at 10:30. The blood draw was rough and it took four tries.
C1917,R100296,Primary Care Eastgate,2026-01,en,1,Nobody explained what the medicine was for.
C1918,R115019,Urgent Care Anderson,2026-06,en,5,"Got an appointment the same week, which was great. Very quick check-in and short wait."
C1919,R109136,Orthopaedics,2026-04,en,5,Valet parking made it so easy.
C1920,R110569,Primary Care Eastgate,2026-04,en,5,Everyone was so kind to my daughter.
C1921,R106130,Pulmonary,2026-05,es,2,El interprete por video se corto varias veces. Nunca nos dieron los resultados.
C1922,R111101,Gastroenterology,2026-10,es,1,No entendi el plan de tratamiento.
C1923,R114672,Orthopaedics,2026-04,es,4,Fue facil estacionarse.
C1924,R107398,Dermatology,2026-09,en,4,"Hardly any wait today, in and out in under an hour."
C1925,R117711,Urgent Care Anderson,2026-05,en,2,Staff seemed annoyed with my child.
C1926,R108193,Primary Care Eastgate,2026-10,en,2,My son was terrified and nobody helped calm him down.
C1927,R113323,Primary Care Eastgate,2026-09,en,5,Very quick check-in and short wait.
C1928,R108987,Neurology,2026-01,es,5,La enfermera contesto todas nuestras preguntas.
C1929,R107585,Cardiology,2026-07,es,3,Esperamos 50 minutos por un interprete por telefono.
C1930,R112460,Orthopaedics,2026-04,en,3,My son was terrified and nobody helped calm him down.
C1931,R118196,Endocrinology,2026-04,es,2,Nunca nos dieron los resultados.
C1932,R111734,Primary Care Eastgate,2026-05,en,1,The video visit link never worked.
C1933,R113990,Primary Care Eastgate,2026-02,en,5,"Got an appointment the same week, which was great."
C1934,R119557,Primary Care Eastgate,2026-03,en,1,Online check-in did not work so we had to fill everything out again. We never got the test results until I called three times.
C1935,R102382,Pulmonary,2026-06,es,4,Conseguimos cita la misma semana.
C1936,R110699,Allergy,2026-07,en,5,Dr. Kim explained everything so clearly.
C1937,R119717,Endocrinology,2026-07,en,3,We waited 4 hours past our appointment time and nobody told us why.
C1938,R112658,Primary Care Eastgate,2026-08,en,2,"Pharmacy line took forever, 45 minutes just to pick up one prescription."
C1939,R104013,Endocrinology,2026-06,es,3,Esperamos 60 minutos por un interprete por telefono.
C1940,R100889,Gastroenterology,2026-02,en,4,Scheduling was easy and the reminder call helped.
C1941,R102895,Orthopaedics,2026-08,en,5,Easy to find the clinic and parking was close.
C1942,R107056,Gastroenterology,2026-09,en,1,We got a surprise bill for $18.
C1943,R112207,Allergy,2026-02,en,2,We waited 3 hours past our appointment time and nobody told us why.
C1944,R119337,Allergy,2026-06,es,3,"Fue facil estacionarse. Tuve que usar a mi hija de interprete, no deberia ser asi."
C1945,R106441,Cardiology,2026-06,en,2,Could not find a parking spot close to the entrance with a stroller.
C1946,R106659,Behavioral Health,2026-08,es,1,Esperamos 45 minutos por un interprete por telefono.
C1947,R103651,Cardiology,2026-09,en,4,The nurse took time to answer all our questions.
C1948,R114173,Behavioral Health,2026-04,es,5,El interprete fue excelente y muy paciente.
C1949,R118882,Dermatology,2026-08,es,5,Nos atendieron a tiempo.
C1950,R109439,Urgent Care Anderson,2026-04,en,1,Could not find a parking spot close to the entrance with a stroller.
C1951,R114856,Primary Care Eastgate,2026-02,en,2,Nobody explained what the medicine was for.
C1952,R101943,Primary Care Eastgate,2026-04,en,2,Love paying $250 to park for a 15 minute visit. Brilliant system.
C1953,R117955,Urgent Care Liberty,2026-09,en,2,We got a surprise bill for $24.
C1954,R111890,Urgent Care Liberty,2026-03,en,4,The first available appointment was 10 weeks out. The financial counselor really helped us with our bill.
C1955,R118405,Urgent Care Anderson,2026-06,es,5,Nos atendieron a tiempo.
C1956,R119004,Urgent Care Liberty,2026-05,es,2,Mi hijo lloro mucho y nadie lo calmo. Los papeles estaban solo en ingles.
C1957,R111045,Dermatology,2026-06,en,5,Easy to find the clinic and parking was close.
C1958,R119111,Pulmonary,2026-10,es,4,La enfermera contesto todas nuestras preguntas. No habia interprete y no entendimos las instrucciones.
C1959,R107513,Orthopaedics,2026-01,en,2,We waited 3 hours past our appointment time and nobody told us why.
C1960,R108716,Primary Care Eastgate,2026-09,en,5,We were seen right on time.
C1961,R116334,Neurology,2026-03,en,4,"Got an appointment the same week, which was great. Everyone was so kind to my daughter."
C1962,R101282,Pulmonary,2026-05,en,5,Child life made the shot so much easier!
C1963,R100038,Orthopaedics,2026-04,en,1,"Wonderful experience waiting 2 hours with a feverish baby. Really, thanks so much. We never got the test results until I called three times."
C1964,R119624,Urgent Care Liberty,2026-09,en,4,The whole team was warm and caring.
C1965,R117814,Urgent Care Anderson,2026-07,es,1,Nunca nos dieron los resultados.
C1966,R108152,Orthopaedics,2026-10,en,3,Staff seemed annoyed with my child.
C1967,R113175,Pulmonary,2026-10,es,1,"Tuve que usar a mi hija de interprete, no deberia ser asi."
C1968,R103846,Urgent Care Liberty,2026-09,en,3,Could not find a parking spot close to the entrance with a stroller.
C1969,R109624,Primary Care Eastgate,2026-01,en,5,They explained the results in a way my son understood. Please fix this.
C1970,R110716,Gastroenterology,2026-04,en,5,Scheduling was easy and the reminder call helped.
C1971,R113509,Urgent Care Anderson,2026-06,en,4,Online check-in saved us a lot of time. We waited 3 hours past our appointment time and nobody told us why.
C1972,R114252,Behavioral Health,2026-07,es,3,La primera cita disponible era en 12 semanas.
C1973,R106870,Orthopaedics,2026-09,en,5,We were seen right on time.
C1974,R105063,Primary Care Eastgate,2026-10,en,3,Nobody explained what the medicine was for.
C1975,R117634,Allergy,2026-01,en,5,Scheduling was easy and the reminder call helped. The financial counselor really helped us with our bill.
C1976,R102172,Endocrinology,2026-03,en,2,"Wonderful experience waiting 2 hours with a feverish baby. Really, thanks so much."
C1977,R118109,Orthopaedics,2026-07,en,1,Love paying $480 to park for a 15 minute visit. Brilliant system.
C1978,R118082,Allergy,2026-01,en,4,"Hardly any wait today, in and out in under an hour."
C1979,R118216,Orthopaedics,2026-05,es,3,Los papeles estaban solo en ingles.
C1980,R118369,Orthopaedics,2026-10,en,4,"Got an appointment the same week, which was great. Easy to find the clinic and parking was close."
C1981,R101478,Urgent Care Anderson,2026-03,en,5,The financial counselor really helped us with our bill.
C1982,R111529,Pulmonary,2026-05,en,5,Scheduling was easy and the reminder call helped.
C1983,R108980,Cardiology,2026-06,en,5,We were seen right on time.
C1984,R108890,Pulmonary,2026-10,en,5,"Hardly any wait today, in and out in under an hour."
C1985,R105287,Orthopaedics,2026-05,en,5,We were seen right on time.
C1986,R101153,Gastroenterology,2026-05,en,4,They explained the results in a way my son understood.
C1987,R112361,Endocrinology,2026-10,en,5,Very quick check-in and short wait.
C1988,R106795,Cardiology,2026-05,en,3,I was on hold for 90 minutes trying to schedule.
C1989,R116868,Urgent Care Liberty,2026-10,en,2,"Text reminders are really helpful. Great, only a 3-hour wait. Loved every minute of the lobby."
C1990,R110408,Endocrinology,2026-06,en,5,"Hardly any wait today, in and out in under an hour."
C1991,R116046,Pulmonary,2026-04,es,1,La primera cita disponible era en 10 semanas.
C1992,R112621,Primary Care Eastgate,2026-02,en,3,Very quick check-in and short wait. Online check-in did not work so we had to fill everything out again.
C1993,R115363,Gastroenterology,2026-05,en,4,Everyone was so kind to my daughter.
C1994,R110545,Dermatology,2026-03,en,4,Scheduling was easy and the reminder call helped. They explained the results in a way my son understood.
C1995,R100762,Urgent Care Liberty,2026-06,en,4,valet parking made it so easy.
C1996,R101535,Endocrinology,2026-01,en,3,The financial counselor really helped us with our bill. Way too long a wait. Our appointment was at 9 and we saw the doctor at 11:15.
C1997,R103003,Urgent Care Anderson,2026-04,en,2,The bathroom was out of order.
C1998,R101773,Cardiology,2026-07,en,5,Dr. Gomez explained everything so clearly.
C1999,R104541,Endocrinology,2026-08,en,2,Billing could not explain the charges.
C2000,R108172,Endocrinology,2026-05,en,5,Text reminders are really helpful.
C2001,R112320,Cardiology,2026-07,en,5,Valet parking made it so easy.
C2002,R111576,Orthopaedics,2026-08,en,5,The financial counselor really helped us with our bill.
C2003,R110965,Pulmonary,2026-10,es,3,No habia interprete y no entendimos las instrucciones.
C2004,R117996,Primary Care Eastgate,2026-06,es,5,El interprete fue excelente y muy paciente. La clinica estaba muy limpia.
C2005,R107305,Urgent Care Anderson,2026-05,en,4,Staff were patient and respectful the whole visit.
C2006,R100129,Urgent Care Liberty,2026-09,en,5,The nurse took time to answer all our questions.
C2007,R115981,Pulmonary,2026-04,es,5,La enfermera contesto todas nuestras preguntas. Mi hijo Mateo Hughes (MRN 38130190).
C2008,R114781,Orthopaedics,2026-09,es,5,El interprete fue excelente y muy paciente.
C2009,R118175,Cardiology,2026-01,en,5,Scheduling was easy and the reminder call helped.
C2010,R106305,Endocrinology,2026-10,en,4,Everyone was so kind to my daughter.
C2011,R118648,Urgent Care Anderson,2026-05,en,5,"The front desk was friendly and welcoming. My son Mateo Brooks, MRN 31856635."
C2012,R105593,Primary Care Eastgate,2026-05,en,5,We were seen right on time.
C2013,R101309,Urgent Care Liberty,2026-10,en,2,The bathroom was out of order.
C2014,R117347,Dermatology,2026-05,en,4,"Great follow-up call the next day. Got an appointment the same week, which was great."
C2015,R115783,Orthopaedics,2026-09,en,2,"Wonderful experience waiting 3 hours with a feverish baby. Really, thanks so much."
C2016,R100754,Urgent Care Anderson,2026-08,en,1,The front desk staff were rude to us. Please fix this.
C2017,R115132,Endocrinology,2026-06,en,4,"Got an appointment the same week, which was great."
C2018,R105633,Behavioral Health,2026-02,en,5,We were seen right on time.
C2019,R104203,Orthopaedics,2026-10,en,4,Scheduling was easy and the reminder call helped.
C2020,R101825,Dermatology,2026-08,en,4,"They used a numbing cream and bubbles, my daughter barely cried. Got an appointment the same week, which was great."
C2021,R110911,Pulmonary,2026-06,en,5,"Hardly any wait today, in and out in under an hour. The financial counselor really helped us with our bill."
C2022,R102108,Gastroenterology,2026-09,en,5,The financial counselor really helped us with our bill.
C2023,R102996,Behavioral Health,2026-07,en,4,We were seen right on time.
C2024,R114724,Cardiology,2026-06,en,5,We were seen right on time.
C2025,R107558,Behavioral Health,2026-02,en,5,Everyone was so kind to my daughter.
C2026,R100196,Urgent Care Liberty,2026-06,en,2,The front desk staff were rude to us.
C2027,R110491,Primary Care Eastgate,2026-04,es,3,El doctor no explico nada y se fue rapido.
C2028,R116818,Orthopaedics,2026-03,en,1,The first available appointment was 6 weeks out.
C2029,R115183,Primary Care Eastgate,2026-04,es,3,Esperamos 2 horas despues de la hora de la cita.
C2030,R112732,Pulmonary,2026-08,en,5,Scheduling was easy and the reminder call helped.
C2031,R109946,Primary Care Eastgate,2026-06,en,4,Child life made the shot so much easier. The interpreter was very helpful.
C2032,R118152,Endocrinology,2026-02,en,5,Again: Very quick check-in and short wait.
C2033,R112802,Urgent Care Liberty,2026-09,en,3,Parking costs too much for families who come every week.
C2034,R116961,Orthopaedics,2026-03,en,2,We never got the test results until I called three times.
C2035,R116785,Allergy,2026-06,en,3,Sat in the exam room for over an hour before anyone came in.
C2036,R115212,Primary Care Eastgate,2026-01,es,1,Cancelaron la cita dos veces.
C2037,R110969,Orthopaedics,2026-08,en,4,They explained the results in a way my son understood.
C2038,R114624,Neurology,2026-09,en,5,The financial counselor really helped us with our bill.
C2039,R103263,Urgent Care Liberty,2026-02,es,5,Nos ayudaron con la factura.
C2040,R105005,Dermatology,2026-03,en,5,The front desk was friendly and welcoming.
C2041,R113116,Urgent Care Anderson,2026-10,en,4,The nurse took time to answer all our questions.
C2042,R112017,Pulmonary,2026-03,es,4,El personal fue muy carinoso. Nos llego una factura que no entendemos.
C2043,R114479,Allergy,2026-07,en,2,It was freezing in the exam room.
C2044,R108953,Orthopaedics,2026-06,es,5,Fue facil estacionarse.
C2045,R118343,Endocrinology,2026-06,en,4,They explained the results in a way my son understood.
C2046,R105167,Primary Care Eastgate,2026-10,en,5,Scheduling was easy and the reminder call helped.
C2047,R116242,Gastroenterology,2026-09,en,2,Insurance was billed wrong and it took months to fix. Our appointment got cancelled twice and we had to start over.
C2048,R108906,Neurology,2026-08,en,4,Easy to find the clinic and parking was close. It was freezing in the exam room.
C2049,R110446,Urgent Care Liberty,2026-02,en,5,The whole team was warm and caring.
C2050,R108126,Urgent Care Anderson,2026-03,en,4,Easy to find the clinic and parking was close.
C2051,R114446,Endocrinology,2026-04,en,5,"Loved the fish tank, it kept my kids busy."
C2052,R117981,Orthopaedics,2026-03,en,5,Scheduling was easy and the reminder call helped.
C2053,R115156,Urgent Care Liberty,2026-02,es,4,La doctora nos explico todo muy bien.
C2054,R113954,Neurology,2026-03,en,2,"Dr. Shah explained everything so clearly. Great, only a 3-hour wait. Loved every minute of the lobby."
C2055,R101280,Orthopaedics,2026-06,en,5,Valet parking made it so easy.
C2056,R104485,Cardiology,2026-02,en,5,Online check-in saved us a lot of time.
C2057,R100468,Cardiology,2026-03,es,5,Nos ayudaron con la factura.
C2058,R100458,Gastroenterology,2026-08,en,4,Scheduling was easy and the reminder call helped.
C2059,R114206,Orthopaedics,2026-10,es,5,Fue facil estacionarse.
C2060,R105837,Endocrinology,2026-04,en,3,Scheduling was easy and the reminder call helped. We waited 2 hours past our appointment time and nobody told us why.
C2061,R106737,Urgent Care Anderson,2026-06,en,4,Dr. Lin explained everything so clearly.
C2062,R115998,Gastroenterology,2026-02,en,5,"Hardly any wait today, in and out in under an hour. The financial counselor really helped us with our bill."
C2063,R111761,Pulmonary,2026-04,en,1,Parking costs too much for families who come every week.
C2064,R111284,Allergy,2026-01,es,3,La clinica estaba muy limpia. Cancelaron la cita dos veces.
C2065,R100281,Endocrinology,2026-10,en,3,I felt like the provider did not listen to me.
C2066,R101346,Urgent Care Liberty,2026-10,en,1,I felt like the provider did not listen to me.
C2067,R118760,Cardiology,2026-01,en,4,The nurse took time to answer all our questions. The lab wait was 60 minutes and my daughter was starving because she had to fast. Please fix this.
C2068,R113044,Pulmonary,2026-06,en,5,Very quick check-in and short wait.
C2069,R107962,Behavioral Health,2026-06,es,2,Los papeles estaban solo en ingles.
C2070,R106429,Urgent Care Liberty,2026-07,en,2,My son was terrified and nobody helped calm him down.
C2071,R109077,Neurology,2026-08,en,1,Online check-in did not work so we had to fill everything out again.
C2072,R117432,Orthopaedics,2026-05,es,3,El interprete por video se corto varias veces. Conseguimos cita la misma semana.
C2073,R100509,Behavioral Health,2026-06,en,5,"Hardly any wait today, in and out in under an hour."
C2074,R105562,Gastroenterology,2026-06,en,1,"Wonderful experience waiting 2 hours with a feverish baby. Really, thanks so much."
C2075,R114088,Urgent Care Liberty,2026-08,en,4,Way too long a wait. Our appointment was at 9 and we saw the doctor at 10:30. The financial counselor really helped us with our bill.
C2076,R101147,Dermatology,2026-04,es,5,Nos atendieron a tiempo.
C2077,R118311,Primary Care Eastgate,2026-04,en,4,Everyone was so kind to my daughter.
C2078,R117189,Gastroenterology,2026-07,en,5,Everyone was so kind to my daughter.
C2079,R117618,Urgent Care Liberty,2026-09,en,2,"Pharmacy line took forever, 45 minutes just to pick up one prescription."
C2080,R106369,Behavioral Health,2026-04,en,2,I was on hold for 50 minutes trying to schedule. Way too long a wait. Our appointment was at 9 and we saw the doctor at noon.
C2081,R110688,Orthopaedics,2026-04,en,5,"Got an appointment the same week, which was great."
C2082,R116479,Cardiology,2026-02,en,3,I felt like the provider did not listen to me.
C2083,R117821,Primary Care Eastgate,2026-08,es,3,No entendi el plan de tratamiento.
C2084,R103762,Orthopaedics,2026-09,en,4,Scheduling was easy and the reminder call helped.
C2085,R108599,Cardiology,2026-08,en,5,"Very quick check-in and short wait. The waiting area is clean and bright, and the play area is great."
C2086,R117738,Pulmonary,2026-05,en,5,The nurse took time to answer all our questions. Everyone was so kind to my daughter.
C2087,R102742,Urgent Care Liberty,2026-02,en,1,The person at check-in rolled her eyes at my questions.
C2088,R104856,Primary Care Eastgate,2026-09,en,5,"Everyone was so kind to my daughter. My son Ava Thompson, MRN 38071843."
C2089,R106237,Pulmonary,2026-06,en,3,Child life made the shot so much easier. Parking was full and we circled the garage for 75 minutes.
C2090,R103205,Urgent Care Liberty,2026-05,en,2,The bathroom was out of order.
C2091,R104018,Endocrinology,2026-05,es,4,La enfermera contesto todas nuestras preguntas. La clinica estaba muy limpia.
C2092,R107748,Gastroenterology,2026-08,en,4,"Got an appointment the same week, which was great."
C2093,R118946,Primary Care Eastgate,2026-08,es,2,No habia interprete y no entendimos las instrucciones.
C2094,R105627,Urgent Care Liberty,2026-01,en,1,Nobody called back to reschedule.
C2095,R115547,Cardiology,2026-07,en,2,Staff seemed annoyed with my child.
C2096,R103713,Urgent Care Anderson,2026-09,es,5,El interprete fue excelente y muy paciente.
C2097,R113555,Orthopaedics,2026-04,es,4,Nos ayudaron con la factura.
C2098,R106024,Urgent Care Liberty,2026-01,en,3,The lab wait was 60 minutes and my daughter was starving because she had to fast.
C2099,R113856,Orthopaedics,2026-03,en,5,Text reminders are really helpful.
C2100,R109465,Primary Care Eastgate,2026-02,en,3,I felt like the provider did not listen to me.
C2101,R111320,Pulmonary,2026-01,en,5,The front desk was friendly and welcoming.
C2102,R116840,Cardiology,2026-09,en,2,"Pharmacy line took forever, 45 minutes just to pick up one prescription."
C2103,R113091,Dermatology,2026-08,en,5,The whole team was warm and caring.
C2104,R115306,Urgent Care Liberty,2026-06,en,4,"The waiting area is clean and bright, and the play area is great."
C2105,R119369,Primary Care Eastgate,2026-08,en,4,"Hardly any wait today, in and out in under an hour. Insurance was billed wrong and it took months to fix."
C2106,R108313,Neurology,2026-04,en,1,I felt like the provider did not listen to me.
C2107,R109114,Cardiology,2026-07,es,4,Conseguimos cita la misma semana.
C2108,R110862,Cardiology,2026-01,en,1,I was on hold for 90 minutes trying to schedule.
C2109,R108325,Orthopaedics,2026-10,en,3,The lab wait was 45 minutes and my daughter was starving because she had to fast. Valet parking made it so easy.
C2110,R113751,Orthopaedics,2026-06,en,5,"Loved the fish tank, it kept my kids busy."
C2111,R115317,Gastroenterology,2026-06,en,1,"The lab wait was 75 minutes and my daughter was starving because she had to fast. My daughter is Mateo Brooks (MRN 34911821), call me at 513-555-0156."
C2112,R105737,Dermatology,2026-06,es,2,Los papeles estaban solo en ingles.
C2113,R115121,Gastroenterology,2026-01,en,2,The lab wait was 75 minutes and my daughter was starving because she had to fast.
C2114,R113291,Orthopaedics,2026-02,en,4,We were seen right on time.
C2115,R109917,Urgent Care Anderson,2026-02,es,3,Nos atendieron a tiempo. Estuve en espera 90 minutos para hacer una cita.
C2116,R109007,Behavioral Health,2026-10,en,3,I felt like the provider did not listen to me.
C2117,R118363,Pulmonary,2026-03,en,4,Nurse Beth was wonderful. Dr. Lopez explained everything so clearly.
C2118,R101325,Orthopaedics,2026-09,es,3,No entendi el plan de tratamiento. No habia estacionamiento.
C2119,R115255,Neurology,2026-03,en,4,Valet parking made it so easy.
C2120,R118448,Behavioral Health,2026-07,es,4,Conseguimos cita la misma semana.
C2121,R112156,Cardiology,2026-10,en,5,"Got an appointment the same week, which was great."
C2122,R110451,Allergy,2026-02,es,3,Estuve en espera 90 minutos para hacer una cita.
C2123,R102185,Urgent Care Anderson,2026-06,en,2,"Wonderful experience waiting 2 hours with a feverish baby. Really, thanks so much. This is Ava Patel's mom, call me at 513-555-0112."
C2124,R117588,Cardiology,2026-06,en,5,Nurse Ana was wonderful.
C2125,R108994,Orthopaedics,2026-05,en,3,The whole team was warm and caring. I was on hold for 50 minutes trying to schedule.
C2126,R101390,Neurology,2026-10,en,4,"The waiting area is clean and bright, and the play area is great."
C2127,R101282,Pulmonary,2026-05,en,5,Child life made the shot so much easier.
C2128,R102172,Endocrinology,2026-03,en,2,"Wonderful experience waiting 2 hours with a feverish baby. Really, thanks so much."
C2129,R119343,Gastroenterology,2026-05,en,3,The blood draw was rough and it took four tries.
C2130,R109637,Primary Care Eastgate,2026-06,en,5,The financial counselor really helped us with our bill.
C2131,R102718,Pulmonary,2026-05,en,3,"Parking was full and we circled the garage for 90 minutes. They used a numbing cream and bubbles, my daughter barely cried."
C2132,R117629,Urgent Care Liberty,2026-10,en,2,We waited 4 hours past our appointment time and nobody told us why.
C2133,R111470,Urgent Care Liberty,2026-05,en,5,Very quick check-in and short wait.
C2134,R101064,Primary Care Eastgate,2026-01,en,3,"Pharmacy line took forever, 60 minutes just to pick up one prescription."
C2135,R109455,Urgent Care Anderson,2026-07,en,2,Staff seemed annoyed with my child.
C2136,R117125,Primary Care Eastgate,2026-08,en,2,The person at check-in rolled her eyes at my questions.
C2137,R116181,Cardiology,2026-08,en,4,Very quick check-in and short wait.
C2138,R111731,Allergy,2026-06,en,4,Text reminders are really helpful.
C2139,R108242,Endocrinology,2026-08,en,5,Scheduling was easy and the reminder call helped. We were seen right on time.
C2140,R102703,Allergy,2026-04,en,4,They explained the results in a way my son understood. Very quick check-in and short wait.
C2141,R113891,Cardiology,2026-03,en,4,"Nurse Denise was wonderful. Got an appointment the same week, which was great."
C2142,R108663,Urgent Care Anderson,2026-03,en,1,It took 6 weeks to get the referral processed. The person at check-in rolled her eyes at my questions.
C2143,R103367,Allergy,2026-05,en,5,Scheduling was easy and the reminder call helped.
C2144,R103271,Orthopaedics,2026-07,en,4,"They used a numbing cream and bubbles, my daughter barely cried. Valet parking made it so easy."
C2145,R100162,Neurology,2026-05,en,4,The financial counselor really helped us with our bill.
C2146,R101884,Urgent Care Anderson,2026-04,en,2,Staff seemed annoyed with my child.
C2147,R110264,Urgent Care Liberty,2026-05,en,2,"Oh good, another 12-week wait for an appointment. Perfect."
C2148,R110132,Behavioral Health,2026-02,en,5,Nurse Beth was wonderful.
C2149,R101508,Orthopaedics,2026-06,es,2,No habia interprete y no entendimos las instrucciones. Esperamos mucho tiempo en el cuarto sin que nadie viniera.
C2150,R114560,Primary Care Eastgate,2026-07,en,5,Everyone was so kind to my daughter.
C2151,R117097,Pulmonary,2026-02,en,3,Dr. Gomez explained everything so clearly. Staff seemed annoyed with my child.
C2152,R103298,Dermatology,2026-01,en,3,They explained the results in a way my son understood. The lab wait was 60 minutes and my daughter was starving because she had to fast.
C2153,R116553,Primary Care Eastgate,2026-02,en,2,We waited 3 hours past our appointment time and nobody told us why.
C2154,R112569,Primary Care Eastgate,2026-04,en,4,Scheduling was easy and the reminder call helped.
C2155,R101561,Allergy,2026-08,en,5,We were seen right on time.
C2156,R112090,Gastroenterology,2026-03,en,5,Child life made the shot so much easier.
C2157,R107752,Endocrinology,2026-08,es,5,"Nos dieron todo en espanol, gracias."
C2158,R101095,Endocrinology,2026-09,es,5,El interprete fue excelente y muy paciente.
C2159,R117913,Primary Care Eastgate,2026-01,en,3,"Our appointment got cancelled twice and we had to start over. Hardly any wait today, in and out in under an hour."
C2160,R105657,Urgent Care Liberty,2026-09,en,2,It took 8 weeks to get the referral processed.
C2161,R109558,Primary Care Eastgate,2026-03,es,4,La doctora nos explico todo muy bien.
C2162,R107126,Pulmonary,2026-07,en,4,Staff seemed annoyed with my child. Valet parking made it so easy.
C2163,R111939,Behavioral Health,2026-10,en,5,Scheduling was easy and the reminder call helped.
C2164,R114473,Behavioral Health,2026-09,en,5,"Hardly any wait today, in and out in under an hour."
C2165,R114284,Pulmonary,2026-10,es,2,"Tuve que usar a mi hija de interprete, no deberia ser asi. No entendi el plan de tratamiento."
C2166,R114302,Gastroenterology,2026-02,en,3,The waiting room was dirty and crowded.
C2167,R108257,Gastroenterology,2026-10,es,1,La recepcionista fue grosera con nosotros.
C2168,R112714,Orthopaedics,2026-09,en,1,Love paying $24 to park for a 15 minute visit. Brilliant system.
C2169,R106053,Endocrinology,2026-01,en,5,The financial counselor really helped us with our bill.
C2170,R105398,Primary Care Eastgate,2026-01,es,5,El interprete fue excelente y muy paciente. Fue facil estacionarse.
C2171,R111626,Urgent Care Anderson,2026-08,en,3,The interpreter was very helpful. Our appointment got cancelled twice and we had to start over.
C2172,R100532,Gastroenterology,2026-09,en,3,"The waiting area is clean and bright, and the play area is great. Pharmacy line took forever, 75 minutes just to pick up one prescription."
C2173,R104633,Cardiology,2026-01,en,2,Our appointment got cancelled twice and we had to start over.
C2174,R106763,Urgent Care Anderson,2026-07,en,4,Nurse Denise was wonderful.
C2175,R101187,Cardiology,2026-05,en,4,Very quick check-in and short wait.
C2176,R103602,Orthopaedics,2026-07,es,5,Nos atendieron a tiempo.
C2177,R118276,Primary Care Eastgate,2026-03,en,4,They explained the results in a way my son understood. The front desk was friendly and welcoming.
C2178,R113006,Behavioral Health,2026-05,en,3,We waited 2 hours past our appointment time and nobody told us why.
C2179,R116296,Orthopaedics,2026-08,es,1,Esperamos 50 minutos por un interprete por telefono.
C2180,R118514,Urgent Care Anderson,2026-01,en,5,We were seen right on time.
C2181,R102590,Gastroenterology,2026-06,es,3,Ayudaron mucho a mi hija a no tener miedo. Los papeles estaban solo en ingles.
C2182,R100267,Gastroenterology,2026-04,en,2,It was freezing in the exam room.
C2183,R100409,Urgent Care Anderson,2026-05,en,3,We got a surprise bill for $480.
C2184,R100796,Cardiology,2026-09,es,2,El interprete por video se corto varias veces.
C2185,R115530,Orthopaedics,2026-07,en,5,Text reminders are really helpful.
C2186,R111018,Orthopaedics,2026-10,es,2,Los papeles estaban solo en ingles.
C2187,R108137,Endocrinology,2026-04,en,5,Nurse Carlos was wonderful.
C2188,R118247,Pulmonary,2026-03,en,5,Nurse Denise was wonderful. We were seen right on time.
C2189,R110022,Dermatology,2026-03,en,5,The financial counselor really helped us with our bill.
C2190,R107329,Behavioral Health,2026-10,en,2,The portal kept logging me out. So nice that nobody returned my calls for 6 weeks. Five stars.
C2191,R114074,Cardiology,2026-04,es,4,"No habia interprete y no entendimos las instrucciones. Casi no esperamos, muy rapido."
C2192,R101519,Endocrinology,2026-10,es,5,Fue facil estacionarse.
C2193,R103216,Pulmonary,2026-03,en,5,Very quick check-in and short wait.
C2194,R116449,Urgent Care Liberty,2026-10,en,3,I was on hold for 90 minutes trying to schedule.
C2195,R102116,Gastroenterology,2026-01,en,5,The nurse took time to answer all our questions. Everyone was so kind to my daughter.
C2196,R114825,Urgent Care Liberty,2026-06,en,1,The video visit link never worked.
C2197,R111121,Primary Care Eastgate,2026-04,en,2,It took 6 weeks to get the referral processed.
C2198,R112292,Behavioral Health,2026-09,en,4,We were seen right on time.
C2199,R118815,Allergy,2026-05,es,4,Todos fueron muy amables con mi hijo. Los papeles estaban solo en ingles.
C2200,R103059,Behavioral Health,2026-01,en,5,"Loved the fish tank, it kept my kids busy."
C2201,R118102,Urgent Care Anderson,2026-08,en,4,Valet parking made it so easy.
C2202,R102038,Primary Care Eastgate,2026-09,es,3,Nos trataron mal en la recepcion.
C2203,R105198,Dermatology,2026-10,en,3,Nurse Carlos was wonderful. Sat in the exam room for over an hour before anyone came in.
C2204,R108877,Gastroenterology,2026-08,en,5,"They used a numbing cream and bubbles, my daughter barely cried. Scheduling was easy and the reminder call helped."
C2205,R116672,Endocrinology,2026-03,en,5,"Hardly any wait today, in and out in under an hour."
C2206,R101420,Allergy,2026-06,en,5,"Got an appointment the same week, which was great."
C2207,R105824,Primary Care Eastgate,2026-01,en,4,Scheduling was easy and the reminder call helped.
C2208,R107020,Primary Care Eastgate,2026-10,en,2,"The waiting room was dirty and crowded. This is Liam Coleman's mom, call me at 513-555-0107."
C2209,R112676,Urgent Care Anderson,2026-01,en,5,Everyone was so kind to my daughter.
C2210,R100575,Urgent Care Anderson,2026-06,en,2,The first available appointment was 12 weeks out.
C2211,R107852,Behavioral Health,2026-05,en,5,Easy to find the clinic and parking was close.
C2212,R115699,Orthopaedics,2026-02,es,3,Nunca nos dieron los resultados.
C2213,R108338,Behavioral Health,2026-04,es,2,Los papeles estaban solo en ingles.
C2214,R115848,Pulmonary,2026-10,en,5,"Hardly any wait today, in and out in under an hour."
C2215,R116397,Urgent Care Liberty,2026-02,en,3,The whole team was warm and caring. We got a surprise bill for $900.
C2216,R108209,Neurology,2026-10,en,5,Child life made the shot so much easier.
C2217,R100604,Urgent Care Liberty,2026-10,en,5,The interpreter was very helpful.
C2218,R113904,Dermatology,2026-06,en,5,Easy to find the clinic and parking was close.
C2219,R113422,Orthopaedics,2026-03,en,5,Scheduling was easy and the reminder call helped.
C2220,R102313,Primary Care Eastgate,2026-09,en,1,"Wonderful experience waiting 2 hours with a feverish baby. Really, thanks so much."
C2221,R109121,Cardiology,2026-05,en,4,"The waiting area is clean and bright, and the play area is great."
C2222,R118675,Urgent Care Anderson,2026-07,es,5,La enfermera contesto todas nuestras preguntas.
C2223,R101593,Primary Care Eastgate,2026-08,en,3,The bathroom was out of order.
C2224,R115511,Orthopaedics,2026-05,en,2,Staff seemed annoyed with my child.
C2225,R117949,Neurology,2026-01,en,5,Scheduling was easy and the reminder call helped.
C2226,R111421,Orthopaedics,2026-04,en,3,We waited 4 hours past our appointment time and nobody told us why.
C2227,R113365,Urgent Care Liberty,2026-10,en,3,The plan changed and no one told us.
C2228,R109985,Primary Care Eastgate,2026-04,es,2,El doctor no explico nada y se fue rapido.
C2229,R105292,Urgent Care Anderson,2026-08,en,4,We were seen right on time.
C2230,R100148,Behavioral Health,2026-08,en,5,Very quick check-in and short wait.
C2231,R111918,Behavioral Health,2026-05,en,5,We were seen right on time.
C2232,R113983,Allergy,2026-08,en,5,Very quick check-in and short wait.
C2233,R110936,Pulmonary,2026-02,en,2,The waiting room was dirty and crowded.
C2234,R108127,Gastroenterology,2026-02,en,4,Dr. Lopez explained everything so clearly.
C2235,R111755,Gastroenterology,2026-01,en,5,"Hardly any wait today, in and out in under an hour."
C2236,R100373,Primary Care Eastgate,2026-07,en,4,"The waiting area is clean and bright, and the play area is great."
C2237,R109289,Primary Care Eastgate,2026-08,en,5,"Hardly any wait today, in and out in under an hour."
C2238,R113640,Gastroenterology,2026-08,en,1,"Fantastic, we only waited 50 minutes past our time. Truly a highlight of my week. Valet parking made it so easy."
C2239,R119428,Gastroenterology,2026-04,en,1,The doctor rushed and did not answer my questions.
C2240,R108216,Endocrinology,2026-01,en,3,The lab wait was 90 minutes and my daughter was starving because she had to fast.
C2241,R106989,Urgent Care Liberty,2026-03,en,4,Child life made the shot so much easier. The person at check-in rolled her eyes at my questions.
C2242,R102925,Urgent Care Liberty,2026-02,en,5,Staff were patient and respectful the whole visit.
C2243,R114266,Gastroenterology,2026-06,en,1,Parking was full and we circled the garage for 45 minutes.
C2244,R114605,Allergy,2026-05,en,5,"Hardly any wait today, in and out in under an hour. The waiting area is clean and bright, and the play area is great."
C2245,R110734,Orthopaedics,2026-08,en,5,The front desk was friendly and welcoming. Scheduling was easy and the reminder call helped.
C2246,R102803,Primary Care Eastgate,2026-09,en,4,Everyone was so kind to my daughter. The nurse took time to answer all our questions.
C2247,R112760,Cardiology,2026-03,en,5,The front desk was friendly and welcoming.
C2248,R103795,Pulmonary,2026-05,es,5,Ayudaron mucho a mi hija a no tener miedo.
C2249,R112655,Orthopaedics,2026-09,en,3,The person at check-in rolled her eyes at my questions.
C2250,R107284,Gastroenterology,2026-05,en,4,Great follow-up call the next day.
C2251,R116307,Urgent Care Liberty,2026-04,en,5,Scheduling was easy and the reminder call helped.
C2252,R104757,Gastroenterology,2026-09,en,4,Staff were patient and respectful the whole visit.
C2253,R118877,Urgent Care Liberty,2026-04,es,4,La enfermera contesto todas nuestras preguntas.
C2254,R111292,Orthopaedics,2026-05,en,3,The person at check-in rolled her eyes at my questions. Sat in the exam room for over an hour before anyone came in.
C2255,R109513,Orthopaedics,2026-08,es,2,La espera fue de 50 minutos con un nino enfermo.
C2256,R113852,Orthopaedics,2026-04,en,3,The doctor rushed and did not answer my questions.
C2257,R104689,Dermatology,2026-02,en,5,We were seen right on time. Scheduling was easy and the reminder call helped.
C2258,R100630,Behavioral Health,2026-04,en,2,Nobody called back to reschedule.
C2259,R103482,Endocrinology,2026-08,en,4,The lab wait was 45 minutes and my daughter was starving because she had to fast. The financial counselor really helped us with our bill.
C2260,R106706,Endocrinology,2026-09,es,4,Fue facil estacionarse. El interprete fue excelente y muy paciente.
C2261,R100700,Primary Care Eastgate,2026-01,en,3,The person at check-in rolled her eyes at my questions. The bathroom was out of order.
C2262,R110671,Urgent Care Anderson,2026-06,en,4,Scheduling was easy and the reminder call helped.
C2263,R113040,Primary Care Eastgate,2026-03,en,3,Scheduling was easy and the reminder call helped. Billing could not explain the charges.
C2264,R103416,Cardiology,2026-06,en,4,Dr. Gomez explained everything so clearly.
C2265,R105759,Gastroenterology,2026-03,en,3,The bathroom was out of order.
C2266,R107784,Urgent Care Anderson,2026-05,en,2,The doctor rushed and did not answer my questions. Our appointment got cancelled twice and we had to start over.
C2267,R116847,Allergy,2026-01,en,5,The financial counselor really helped us with our bill.
C2268,R105571,Urgent Care Liberty,2026-04,en,5,The financial counselor really helped us with our bill. Scheduling was easy and the reminder call helped.
C2269,R104118,Pulmonary,2026-09,en,5,The front desk was friendly and welcoming.
C2270,R101737,Dermatology,2026-02,en,4,They explained the results in a way my son understood.
C2271,R111877,Gastroenterology,2026-06,es,3,Los papeles estaban solo en ingles. Ayudaron mucho a mi hija a no tener miedo.
C2272,R104793,Cardiology,2026-06,en,5,"Hardly any wait today, in and out in under an hour."
C2273,R114414,Cardiology,2026-03,es,3,Cancelaron la cita dos veces.
C2274,R111699,Urgent Care Liberty,2026-05,en,3,Nobody explained what the medicine was for.
C2275,R104595,Neurology,2026-06,en,3,The lab wait was 50 minutes and my daughter was starving because she had to fast.
C2276,R114024,Behavioral Health,2026-06,es,3,Nos atendieron a tiempo. El interprete por video se corto varias veces.
C2277,R113687,Cardiology,2026-02,en,4,They explained the results in a way my son understood.
C2278,R110917,Urgent Care Anderson,2026-02,en,2,"I felt like the provider did not listen to me. Fantastic, we only waited 50 minutes past our time. Truly a highlight of my week."
C2279,R109162,Orthopaedics,2026-01,en,1,The whole team was warm and caring. So nice that nobody returned my calls for 8 weeks. Five stars.
C2280,R109429,Allergy,2026-02,en,1,My son was terrified and nobody helped calm him down.
C2281,R108470,Endocrinology,2026-07,en,4,Valet parking made it so easy.
C2282,R113065,Neurology,2026-06,en,5,We were seen right on time.
C2283,R112059,Pulmonary,2026-05,en,5,Scheduling was easy and the reminder call helped.
C2284,R106898,Neurology,2026-09,en,2,The bathroom was out of order.
C2285,R107576,Gastroenterology,2026-01,en,3,It was freezing in the exam room.
C2286,R119368,Urgent Care Liberty,2026-01,en,2,The blood draw was rough and it took four tries.
C2287,R108440,Endocrinology,2026-01,en,4,"Got an appointment the same week, which was great."
C2288,R117334,Gastroenterology,2026-05,en,5,"Hardly any wait today, in and out in under an hour."
C2289,R111779,Allergy,2026-09,en,5,We were seen right on time.
C2290,R101706,Urgent Care Liberty,2026-07,en,1,Our appointment got cancelled twice and we had to start over.
C2291,R107985,Urgent Care Liberty,2026-06,en,2,My son was terrified and nobody helped calm him down. It was freezing in the exam room.
C2292,R107771,Orthopaedics,2026-01,es,1,La recepcionista fue grosera con nosotros. No habia interprete y no entendimos las instrucciones.
C2293,R113763,Orthopaedics,2026-06,en,5,The nurse took time to answer all our questions.
C2294,R104030,Urgent Care Liberty,2026-05,en,3,Way too long a wait! Our appointment was at 9 and we saw the doctor at 11:15.
C2295,R114785,Urgent Care Anderson,2026-01,en,5,Staff were patient and respectful the whole visit.
C2296,R103615,Gastroenterology,2026-04,en,3,We waited 4 hours past our appointment time and nobody told us why.
C2297,R111016,Urgent Care Liberty,2026-05,en,5,Staff were patient and respectful the whole visit.
C2298,R118801,Primary Care Eastgate,2026-06,en,3,Nobody explained what the medicine was for.
C2299,R112183,Urgent Care Liberty,2026-09,en,2,The plan changed and no one told us.
C2300,R104452,Pulmonary,2026-10,en,2,The plan changed and no one told us.
C2301,R103032,Urgent Care Liberty,2026-04,es,3,Nos ayudaron con la factura. Esperamos mucho tiempo en el cuarto sin que nadie viniera.
C2302,R105217,Gastroenterology,2026-06,es,4,El interprete fue excelente y muy paciente.
C2303,R110616,Urgent Care Anderson,2026-01,en,4,Billing could not explain the charges. The nurse took time to answer all our questions.
C2304,R114610,Dermatology,2026-10,en,4,The front desk was friendly and welcoming. The lab wait was 45 minutes and my daughter was starving because she had to fast.
C2305,R107606,Urgent Care Anderson,2026-02,en,3,Great follow-up call the next day. It was freezing in the exam room.
C2306,R111838,Allergy,2026-10,en,5,Staff were patient and respectful the whole visit. Child life made the shot so much easier.
C2307,R111536,Orthopaedics,2026-01,en,2,We got a surprise bill for $18.
C2308,R110524,Endocrinology,2026-02,en,3,The person at check-in rolled her eyes at my questions.
C2309,R106609,Urgent Care Anderson,2026-07,es,5,"Nos dieron todo en espanol, gracias."
C2310,R103092,Neurology,2026-08,en,3,Very quick check-in and short wait. Insurance was billed wrong and it took months to fix.
C2311,R110071,Orthopaedics,2026-10,en,5,We were seen right on time.
C2312,R100258,Urgent Care Anderson,2026-05,en,5,"Hardly any wait today, in and out in under an hour."
C2313,R102569,Cardiology,2026-03,en,4,Great follow-up call the next day.
C2314,R102025,Gastroenterology,2026-03,en,3,We were seen right on time. Nobody called back to reschedule.
C2315,R116359,Orthopaedics,2026-08,en,5,"Loved the fish tank, it kept my kids busy."
C2316,R110178,Gastroenterology,2026-07,en,5,The financial counselor really helped us with our bill.
C2317,R100177,Urgent Care Anderson,2026-03,en,3,I felt like the provider did not listen to me. The front desk staff were rude to us.
C2318,R118209,Urgent Care Liberty,2026-02,en,5,Easy to find the clinic and parking was close.
C2319,R102512,Gastroenterology,2026-02,en,2,We never got the test results until I called three times.
C2320,R104948,Allergy,2026-06,en,5,"The waiting area is clean and bright, and the play area is great."
C2321,R108862,Orthopaedics,2026-04,en,3,"Billing could not explain the charges. The waiting area is clean and bright, and the play area is great."
C2322,R105636,Behavioral Health,2026-07,en,3,"Got an appointment the same week, which was great. Pharmacy line took forever, 45 minutes just to pick up one prescription."
C2323,R107101,Primary Care Eastgate,2026-02,en,3,The lab wait was 75 minutes and my daughter was starving because she had to fast. Easy to find the clinic and parking was close.
C2324,R109263,Allergy,2026-05,en,5,The financial counselor really helped us with our bill.
C2325,R111255,Gastroenterology,2026-03,en,5,We were seen right on time.
C2326,R114227,Cardiology,2026-01,en,5,Great follow-up call the next day. Scheduling was easy and the reminder call helped.
C2327,R108805,Allergy,2026-09,en,5,Scheduling was easy and the reminder call helped. Very quick check-in and short wait.
C2328,R107063,Urgent Care Anderson,2026-04,en,3,Could not find a parking spot close to the entrance with a stroller.
C2329,R117312,Behavioral Health,2026-05,en,3,Nobody called back to reschedule.
C2330,R102194,Neurology,2026-10,en,5,Great follow-up call the next day.
C2331,R116657,Orthopaedics,2026-10,en,1,It took 8 weeks to get the referral processed.
C2332,R110346,Pulmonary,2026-02,es,1,Esperamos 3 horas despues de la hora de la cita.
C2333,R112142,Pulmonary,2026-03,es,2,"Tuve que usar a mi hija de interprete, no deberia ser asi. Nos trataron mal en la recepcion."
C2334,R115468,Gastroenterology,2026-04,en,5,The whole team was warm and caring.
C2335,R117574,Orthopaedics,2026-07,en,2,Could not find a parking spot close to the entrance with a stroller.
C2336,R104664,Behavioral Health,2026-06,es,4,El interprete por video se corto varias veces. La enfermera contesto todas nuestras preguntas.
C2337,R100678,Endocrinology,2026-10,en,2,"Oh good, another 6-week wait for an appointment. Perfect. Valet parking made it so easy."
C2338,R115970,Gastroenterology,2026-07,en,4,Scheduling was easy and the reminder call helped. The front desk staff were rude to us.
C2339,R117920,Dermatology,2026-03,en,5,Easy to find the clinic and parking was close.
C2340,R108370,Dermatology,2026-01,en,4,Nobody called back to reschedule. Nurse Carlos was wonderful.
C2341,R113049,Urgent Care Liberty,2026-09,es,2,No entendi el plan de tratamiento.
C2342,R103444,Orthopaedics,2026-06,es,1,La primera cita disponible era en 12 semanas.
C2343,R117515,Orthopaedics,2026-08,en,3,The first available appointment was 6 weeks out.
C2344,R114091,Orthopaedics,2026-05,en,5,Valet parking made it so easy. The interpreter was very helpful.
C2345,R103809,Neurology,2026-07,en,1,Sat in the exam room for over an hour before anyone came in.
C2346,R103610,Orthopaedics,2026-04,en,4,Scheduling was easy and the reminder call helped.
C2347,R117243,Neurology,2026-06,en,5,Easy to find teh clinic and parking was close.
C2348,R110226,Urgent Care Anderson,2026-06,es,4,"Todos fueron muy amables con mi hijo. Tuve que usar a mi hija de interprete, no deberia ser asi."
C2349,R102270,Urgent Care Liberty,2026-04,en,1,I felt like the provider did not listen to me.
C2350,R103322,Behavioral Health,2026-09,en,4,We were seen right on time.
C2351,R112522,Primary Care Eastgate,2026-07,en,5,The financial counselor really helped us with our bill.
C2352,R114894,Endocrinology,2026-01,es,4,La doctora nos explico todo muy bien. Nos atendieron a tiempo.
C2353,R105855,Neurology,2026-03,en,5,They explained the results in a way my son understood.
C2354,R114173,Behavioral Health,2026-04,es,5,El interprete fue excelente y muy paciente.
C2355,R104245,Urgent Care Anderson,2026-05,es,2,Esperamos 2 horas despues de la hora de la cita.
C2356,R111224,Urgent Care Liberty,2026-10,en,3,The lab wait was 75 minutes and my daughter was starving because she had to fast.
C2357,R116073,Pulmonary,2026-09,en,5,"Got an appointment the same week, which was great. Dr. Kim explained everything so clearly. My daughter is Amelia Nguyen (MRN 35119840), call me at 513-555-0123."
C2358,R116028,Orthopaedics,2026-02,en,2,"Fantastic, we only waited 75 minutes past our time. Truly a highlight of my week. I felt like the provider did not listen to me."
C2359,R112577,Urgent Care Liberty,2026-02,en,2,The waiting room was dirty and crowded.
C2360,R114660,Cardiology,2026-02,es,5,La enfermera contesto todas nuestras preguntas.
C2361,R112513,Allergy,2026-03,en,4,"Got an appointment the same week, which was great."
C2362,R113588,Urgent Care Anderson,2026-07,en,1,There was no interpreter and my wife does not speak English well.
C2363,R106704,Endocrinology,2026-03,es,3,"Esperamos 3 horas despues de la hora de la cita. Nos dieron todo en espanol, gracias. Mi hijo Noah Morales (MRN 31205021)."
C2364,R101854,Urgent Care Anderson,2026-08,en,1,Could not find a parking spot close to the entrance with a stroller.
C2365,R115648,Allergy,2026-07,en,3,Easy to find the clinic and parking was close. I was on hold for 60 minutes trying to schedule.
C2366,R113777,Pulmonary,2026-04,en,4,Valet parking made it so easy.
C2367,R113337,Allergy,2026-04,en,5,Easy to find the clinic and parking was close.
C2368,R102846,Neurology,2026-04,en,5,"Hardly any wait today, in and out in under an hour."
C2369,R103045,Cardiology,2026-08,en,4,We were seen right on time. The papers were only in English.
C2370,R103853,Urgent Care Anderson,2026-07,en,5,Very quick check-in and short wait.
C2371,R116853,Orthopaedics,2026-09,es,3,La primera cita disponible era en 12 semanas. Mi hijo Logan Bennett (MRN 32614803).
C2372,R109548,Urgent Care Anderson,2026-01,en,1,The papers were only in English.
C2373,R100816,Pulmonary,2026-01,en,2,Online check-in did not work so we had to fill everything out again.
C2374,R112255,Orthopaedics,2026-06,es,2,"Tuve que usar a mi hija de interprete, no deberia ser asi."
C2375,R107238,Endocrinology,2026-02,en,5,Very quick check-in and short wait.
C2376,R110746,Orthopaedics,2026-05,en,5,The front desk was friendly and welcoming.
C2377,R115799,Behavioral Health,2026-08,es,2,La primera cita disponible era en 10 semanas.
C2378,R111284,Allergy,2026-01,es,3,La clinica estaba muy limpia. Cancelaron la cita dos veces.
C2379,R110646,Pulmonary,2026-03,en,4,We were seen right on time.
C2380,R117137,Endocrinology,2026-09,en,4,Very quick check-in and short wait. Great follow-up call the next day.
C2381,R109128,Cardiology,2026-03,es,1,No entendi el plan de tratamiento.
C2382,R115905,Cardiology,2026-04,en,3,Way too long a wait. Our appointment was at 9 and we saw the doctor at 10:30.
C2383,R112216,Allergy,2026-09,en,3,"The whole team was warm and caring. Pharmacy line took forever, 45 minutes just to pick up one prescription."
C2384,R110664,Dermatology,2026-02,en,5,They explained the results in a way my son understood. Very quick check-in and short wait.
C2385,R114049,Urgent Care Anderson,2026-05,en,1,Billing could not explain the charges.
C2386,R110432,Urgent Care Liberty,2026-05,es,4,Todos fueron muy amables con mi hijo. Estuve en espera 75 minutos para hacer una cita.
C2387,R112536,Urgent Care Liberty,2026-09,en,4,The wait in the lobby was 75 minutes with a sick toddler. Scheduling was easy and the reminder call helped.
C2388,R106481,Neurology,2026-02,en,5,The whole team was warm and caring.
C2389,R115196,Cardiology,2026-02,en,5,We were seen right on time.
C2390,R109662,Endocrinology,2026-04,es,5,Fue facil estacionarse.
C2391,R107161,Orthopaedics,2026-05,en,2,There was no interpreter and my wife does not speak English well.
C2392,R116201,Endocrinology,2026-06,en,2,The bathroom was out of order.
C2393,R100774,Orthopaedics,2026-01,en,5,"The waiting area is clean and bright, and the play area is great."
C2394,R103630,Cardiology,2026-07,es,5,La doctora nos explico todo muy bien.
C2395,R114794,Gastroenterology,2026-02,en,3,The plan changed and no one told us. Scheduling was easy and the reminder call helped.
C2396,R101825,Dermatology,2026-08,en,4,"They used a numbing cream and bubbles, my daughter barely cried. Got an appointment the same week, which was great."
C2397,R100783,Pulmonary,2026-09,es,1,Nos llego una factura que no entendemos. Mi hijo Lucas Hughes (MRN 38379003).
C2398,R116437,Gastroenterology,2026-03,es,3,Esperamos 90 minutos por un interprete por telefono. Mi hijo Logan Hughes (MRN 32651135).
C2399,R108494,Pulmonary,2026-01,es,5,Conseguimos cita la misma semana.
C2400,R100567,Orthopaedics,2026-06,es,3,Los papeles estaban solo en ingles.
C2401,R105468,Cardiology,2026-01,en,3,Could not find a parking spot close to the entrance with a stroller.
C2402,R112083,Allergy,2026-02,en,5,Dr. Lopez explained everything so clearly. We were seen right on time.
C2403,R101937,Primary Care Eastgate,2026-02,en,3,The bathroom was out of order.
C2404,R102683,Neurology,2026-01,es,3,Nunca nos dieron los resultados. Nos atendieron a tiempo.
C2405,R115236,Orthopaedics,2026-05,es,1,El interprete por video se corto varias veces.
C2406,R102597,Pulmonary,2026-05,en,2,Parking was full and we circled the garage for 90 minutes.
C2407,R110342,Dermatology,2026-02,en,2,Insurance was billed wrong and it took months to fix. The doctor rushed and did not answer my questions.
C2408,R109498,Primary Care Eastgate,2026-03,en,4,Very quick check-in and short wait. Dr. Gomez explained everything so clearly.
C2409,R110202,Urgent Care Liberty,2026-02,en,5,They explained the results in a way my son understood.
C2410,R117537,Allergy,2026-06,en,5,Very quick check-in and short wait.
C2411,R109477,Urgent Care Liberty,2026-09,en,2,"Oh good, another 6-week wait for an appointment. Perfect."
C2412,R105991,Urgent Care Liberty,2026-04,en,5,"Hardly any wait today, in and out in under an hour."
C2413,R111187,Urgent Care Liberty,2026-10,en,5,They explained the results in a way my son understood.
C2414,R103977,Primary Care Eastgate,2026-09,en,4,The financial counselor really helped us with our bill.
C2415,R119587,Allergy,2026-04,es,5,Nos atendieron a tiempo.
C2416,R111001,Pulmonary,2026-04,en,5,"Hardly any wait today, in and out in under an hour."
C2417,R109846,Orthopaedics,2026-03,es,1,La primera cita disponible era en 8 semanas.
C2418,R108504,Primary Care Eastgate,2026-02,en,4,"Hardly any wait today, in and out in under an hour. Got an appointment the same week, which was great."
C2419,R117428,Neurology,2026-03,en,5,very quick check-in and short wait.
C2420,R112096,Behavioral Health,2026-02,en,3,Nobody called back to reschedule.
C2421,R112608,Gastroenterology,2026-10,en,2,The signs to the clinic were confusing and we got lost. The bathroom was out of order.
C2422,R113145,Urgent Care Liberty,2026-01,en,5,"Got an appointment the same week, which was great. Easy to find the clinic and parking was close."
C2423,R112260,Urgent Care Liberty,2026-08,en,3,"Our appointment got cancelled twice and we had to start over. Hardly any wait today, in and out in under an hour."
C2424,R108289,Orthopaedics,2026-02,es,2,Esperamos mucho tiempo en el cuarto sin que nadie viniera. La sala de espera estaba sucia.
C2425,R111270,Neurology,2026-06,en,4,The whole team was warm and caring.
C2426,R102728,Primary Care Eastgate,2026-01,en,2,Billing could not explain the charges.
C2427,R110883,Cardiology,2026-09,es,5,La clinica estaba muy limpia.
C2428,R117093,Allergy,2026-06,en,5,"Got an appointment the same week, which was great."
C2429,R104083,Gastroenterology,2026-01,en,4,Scheduling was easy and the reminder call helped.
C2430,R108810,Dermatology,2026-10,en,5,Child life made the shot so much easier.
C2431,R111336,Cardiology,2026-07,en,5,We were seen right on time.
C2432,R117312,Behavioral Health,2026-05,en,3,Nobody called back to reschedule.
C2433,R103871,Cardiology,2026-07,en,3,"Loved the fish tank, it kept my kids busy. Insurance was billed wrong and it took months to fix."
C2434,R109101,Gastroenterology,2026-04,en,4,Very quick check-in and short wait. Valet parking made it so easy.
C2435,R102666,Orthopaedics,2026-09,en,4,Staff were patient and respectful the whole visit.
C2436,R104175,Neurology,2026-01,en,4,The papers were only in English. We were seen right on time.
C2437,R104714,Neurology,2026-10,es,5,Nos ayudaron con la factura.
C2438,R108829,Orthopaedics,2026-04,es,3,El personal fue muy carinoso. Esperamos mucho tiempo en el cuarto sin que nadie viniera.
C2439,R114154,Behavioral Health,2026-05,en,4,"They used a numbing cream and bubbles, my daughter barely cried."
C2440,R107260,Orthopaedics,2026-07,en,5,Everyone was so kind to my daughter.
C2441,R112743,Allergy,2026-09,en,5,Easy to find the clinic and parking was close. The financial counselor really helped us with our bill.
C2442,R119642,Neurology,2026-03,en,4,Dr. Lin explained everything so clearly.
C2443,R110173,Orthopaedics,2026-04,en,5,"Hardly any wait today, in and out in under an hour."
C2444,R103364,Dermatology,2026-07,en,5,The front desk was friendly and welcoming.
C2445,R113520,Gastroenterology,2026-06,en,5,Scheduling was easy and the reminder call helped.
C2446,R110601,Behavioral Health,2026-07,en,4,Dr. Shah explained everything so clearly.
C2447,R118663,Neurology,2026-04,en,5,The financial counselor really helped us with our bill.
C2448,R115665,Orthopaedics,2026-04,en,5,Dr. Lin explained everything so clearly.
C2449,R119179,Pulmonary,2026-09,en,4,Valet parking made it so easy.
C2450,R116905,Urgent Care Liberty,2026-01,en,2,The lab wait was 45 minutes and my daughter was starving because she had to fast.
C2451,R106577,Orthopaedics,2026-06,en,5,The front desk was friendly and welcoming. Easy to find the clinic and parking was close.
C2452,R117799,Pulmonary,2026-08,en,4,"Hardly any wait today, in and out in under an hour."
C2453,R109584,Pulmonary,2026-08,en,4,Easy to find the clinic and parking was close.
C2454,R105206,Pulmonary,2026-01,en,4,"Got an appointment the same week, which was great."
C2455,R115848,Pulmonary,2026-10,en,5,"Again: Hardly any wait today, in and out in under an hour."
C2456,R114296,Urgent Care Anderson,2026-10,es,1,Esperamos 3 horas despues de la hora de la cita.
C2457,R118381,Neurology,2026-10,es,2,Esperamos 60 minutos por un interprete por telefono.
C2458,R104393,Urgent Care Anderson,2026-04,en,5,"Loved the fish tank, it kept my kids busy."
C2459,R118149,Urgent Care Anderson,2026-02,en,4,Easy to find the clinic and parking was close. The financial counselor really helped us with our bill.
C2460,R112163,Endocrinology,2026-05,es,2,Esperamos 90 minutos por un interprete por telefono.
C2461,R102104,Pulmonary,2026-05,en,2,I was on hold for 50 minutes trying to schedule.
C2462,R119073,Orthopaedics,2026-05,en,4,We were seen right on time.
C2463,R102044,Allergy,2026-01,en,4,The front desk was friendly and welcoming.
C2464,R113148,Orthopaedics,2026-09,es,2,Esperamos 60 minutos por un interprete por telefono. La espera fue de 75 minutos con un nino enfermo.
C2465,R101444,Urgent Care Liberty,2026-10,es,5,El interprete fue excelente y muy paciente.
C2466,R104161,Urgent Care Anderson,2026-03,es,2,Los papeles estaban solo en ingles.
C2467,R107432,Urgent Care Liberty,2026-02,en,1,The first available appointment was 12 weeks out. The doctor rushed and did not answer my questions.
C2468,R118486,Neurology,2026-05,en,1,Parking was full and we circled the garage for 50 minutes.
C2469,R113295,Orthopaedics,2026-05,es,2,No entendi el plan de tratamiento.
C2470,R106093,Cardiology,2026-08,en,3,The first available appointment was 10 weeks out.
C2471,R107050,Cardiology,2026-09,en,1,It was freezing in the exam room.
C2472,R103106,Gastroenterology,2026-02,en,4,Dr. Kim explained everything so clearly.
C2473,R109882,Urgent Care Liberty,2026-03,en,4,Dr. Shah explained everything so clearly.
C2474,R103803,Neurology,2026-08,en,2,Sat in the exam room for over an hour before anyone came in.
C2475,R110286,Urgent Care Liberty,2026-03,en,1,Sat in the exam room for over an hour before anyone came in.
C2476,R101318,Pulmonary,2026-10,en,1,So nice that nobody returned my calls for 12 weeks. Five stars.
C2477,R110552,Endocrinology,2026-09,es,4,Nos atendieron a tiempo. Mi hijo lloro mucho y nadie lo calmo.
C2478,R111796,Neurology,2026-10,en,4,Great follow-up call the next day.
C2479,R108306,Allergy,2026-02,en,5,Child life made the shot so much easier.
C2480,R112403,Urgent Care Liberty,2026-02,en,1,So nice that nobody returned my calls for 10 weeks. Five stars.
C2481,R108622,Cardiology,2026-01,en,5,Scheduling was easy and the reminder call helped.
C2482,R107347,Orthopaedics,2026-04,en,1,We waited 2 hours past our appointment time and nobody told us why.
C2483,R107420,Urgent Care Liberty,2026-08,en,5,Child life made the shot so much easier.
C2484,R106214,Cardiology,2026-10,en,2,It was freezing in the exam room.
C2485,R101734,Allergy,2026-01,en,5,The whole team was warm and caring.
C2486,R109150,Pulmonary,2026-07,en,4,The front desk was friendly and welcoming.
C2487,R102287,Urgent Care Liberty,2026-08,en,5,"Got an appointment the same week, which was great."
C2488,R108450,Cardiology,2026-06,en,4,Scheduling was easy and the reminder call helped.
C2489,R105546,Gastroenterology,2026-09,en,3,"Pharmacy line took forever, 60 minutes just to pick up one prescription. They used a numbing cream and bubbles, my daughter barely cried."
C2490,R105915,Gastroenterology,2026-04,en,5,Great follow-up call the next day.
C2491,R108002,Urgent Care Liberty,2026-09,en,1,Staff seemed annoyed with my child.
C2492,R116567,Urgent Care Anderson,2026-08,es,4,El personal fue muy carinoso.
C2493,R116611,Urgent Care Liberty,2026-09,en,3,We got a surprise bill for $250.
C2494,R102563,Endocrinology,2026-03,en,5,"Easy to find the clinic and parking was close. Got an appointment the same week, which was great."
C2495,R106219,Urgent Care Liberty,2026-03,en,5,"The interpreter was very helpful. Hardly any wait today, in and out in under an hour."
C2496,R108543,Pulmonary,2026-09,en,2,"So nice that nobody returned my calls for 6 weeks. Five stars. Hardly any wait today, in and out in under an hour."
C2497,R115812,Neurology,2026-01,en,3,Staff seemed annoyed with my child.
C2498,R115045,Cardiology,2026-05,en,2,The first available appointment was 8 weeks out.
C2499,R103962,Gastroenterology,2026-05,en,5,Scheduling was easy and the reminder call helped.
C2500,R113268,Behavioral Health,2026-06,es,1,No entendi el plan de tratamiento.
C2501,R117723,Primary Care Eastgate,2026-01,es,5,Fue facil estacionarse.
C2502,R119702,Orthopaedics,2026-08,en,5,"The interpreter was very helpful. The waiting area is clean and bright, and the play area is great."
C2503,R102658,Dermatology,2026-08,en,5,We were seen right on time.
C2504,R111050,Endocrinology,2026-10,en,3,Parking was full and we circled the garage for 50 minutes.
C2505,R112550,Primary Care Eastgate,2026-06,en,5,The interpreter was very helpful.
C2506,R111405,Urgent Care Liberty,2026-04,en,4,Easy to find the clinic and parking was close.
C2507,R112268,Primary Care Eastgate,2026-09,es,2,Estuve en espera 45 minutos para hacer una cita.
C2508,R110084,Orthopaedics,2026-01,es,1,El seguro no pago y nadie nos explico por que. Mi hijo Mason Nguyen (MRN 39818405).
C2509,R114414,Cardiology,2026-03,es,3,Cancelaron la cita dos veces.
C2510,R104615,Urgent Care Liberty,2026-03,en,1,It took 8 weeks to get the referral processed.
C2511,R104826,Dermatology,2026-02,en,5,The financial counselor really helped us with our bill.
C2512,R107254,Allergy,2026-04,en,5,They explained teh results in a way my son understood.
C2513,R107921,Primary Care Eastgate,2026-07,en,1,The first available appointment was 8 weeks out.
C2514,R100021,Orthopaedics,2026-09,en,5,The front desk was friendly and welcoming.
C2515,R115927,Urgent Care Liberty,2026-04,en,5,Valet parking made it so easy.
C2516,R107713,Cardiology,2026-10,en,5,The nurse took time to answer all our questions.
C2517,R107118,Pulmonary,2026-09,en,4,"Got an appointment the same week, which was great."
C2518,R112976,Gastroenterology,2026-08,en,5,Scheduling was easy and the reminder call helped.
C2519,R111304,Gastroenterology,2026-07,en,3,The blood draw was rough and it took four tries.
C2520,R112562,Pulmonary,2026-08,en,3,It took 12 weeks to get the referral processed. Valet parking made it so easy.
C2521,R115790,Dermatology,2026-07,en,2,We never got the test results until I called three times.
C2522,R104930,Endocrinology,2026-06,es,2,Esperamos mucho tiempo en el cuarto sin que nadie viniera.
C2523,R110057,Primary Care Eastgate,2026-06,en,2,"The front desk staff were rude to us. Wonderful experience waiting 2 hours with a feverish baby. Really, thanks so much."
C2524,R102257,Orthopaedics,2026-10,en,5,Very quick check-in and short wait.
C2525,R114345,Pulmonary,2026-09,en,4,Very quick check-in and short wait.
C2526,R115652,Orthopaedics,2026-05,en,5,"Got an appointment the same week, which was great."
C2527,R105322,Allergy,2026-03,en,4,Dr. Lin explained everything so clearly. We were seen right on time.
C2528,R114707,Pulmonary,2026-05,en,1,Dr. Lopez explained everything so clearly. Amazing how the portal logs me out every single time. Great job.
C2529,R111110,Urgent Care Anderson,2026-03,en,5,"The whole team was warm and caring. My son Isabella Carter, MRN 30552249."
C2530,R116577,Primary Care Eastgate,2026-04,es,4,Todos fueron muy amables con mi hijo.
C2531,R115498,Endocrinology,2026-01,en,5,They explained the results in a way my son understood.
C2532,R104461,Urgent Care Anderson,2026-09,en,2,The doctor rushed and did not answer my questions.
C2533,R111857,Neurology,2026-06,en,5,Everyone was so kind to my daughter.
C2534,R107933,Urgent Care Liberty,2026-07,en,3,"It was freezing in the exam room. Got an appointment the same week, which was great."
C2535,R103829,Cardiology,2026-05,en,3,"The doctor rushed and did not answer my questions. Very quick check-in and short wait. This is Amelia Reyes's mom, call me at 513-555-0136."
C2536,R100972,Primary Care Eastgate,2026-02,en,2,Parking was full and we circled the garage for 90 minutes.
C2537,R119059,Behavioral Health,2026-02,en,2,It took 8 weeks to get the referral processed.
C2538,R103525,Orthopaedics,2026-06,en,5,Scheduling was easy and the reminder call helped.
C2539,R110942,Cardiology,2026-01,en,5,"The waiting area is clean and bright, and the play area is great. We were seen right on time."
C2540,R114453,Primary Care Eastgate,2026-10,en,5,Scheduling was easy and the reminder call helped.
C2541,R107813,Primary Care Eastgate,2026-10,en,5,"Got an appointment the same week, which was great."
C2542,R102218,Pulmonary,2026-07,en,4,We were seen right on time.
C2543,R111950,Orthopaedics,2026-02,en,5,"Got an appointment the same week, which was great."
C2544,R112958,Pulmonary,2026-09,en,5,We were seen right on time.
C2545,R106283,Allergy,2026-08,en,5,Child life made the shot so much easier.
C2546,R106880,Gastroenterology,2026-09,en,5,The nurse took time to answer all our questions.
C2547,R106835,Pulmonary,2026-07,en,2,I felt like the provider did not listen to me.
C2548,R114517,Urgent Care Anderson,2026-09,en,4,The financial counselor really helped us with our bill.
C2549,R117966,Orthopaedics,2026-05,es,2,Esperamos 60 minutos por un interprete por telefono.
C2550,R106823,Primary Care Eastgate,2026-09,en,3,"The waiting area is clean and bright, and the play area is great. My son was terrified and nobody helped calm him down."
C2551,R112248,Gastroenterology,2026-05,en,5,Valet parking made it so easy. Staff were patient and respectful the whole visit.
C2552,R101866,Cardiology,2026-06,en,4,They explained the results in a way my son understood. We were seen right on time.
C2553,R103935,Urgent Care Anderson,2026-03,es,3,"Tuve que usar a mi hija de interprete, no deberia ser asi. Todos fueron muy amables con mi hijo."
C2554,R116052,Cardiology,2026-08,es,3,Cancelaron la cita dos veces.
C2555,R114848,Allergy,2026-08,en,5,"They used a numbing cream and bubbles, my daughter barely cried."
C2556,R108234,Endocrinology,2026-10,en,5,Scheduling was easy and the reminder call helped. Very quick check-in and short wait.
C2557,R102890,Dermatology,2026-03,en,5,Scheduling was easy and the reminder call helped. The financial counselor really helped us with our bill.
C2558,R117468,Endocrinology,2026-04,es,4,Conseguimos cita la misma semana. Esperamos 4 horas despues de la hora de la cita.
C2559,R109163,Gastroenterology,2026-03,en,5,"Online check-in saved us a lot of time. This is Amelia Brooks's mom, call me at 513-555-0109."
C2560,R106015,Neurology,2026-04,en,4,Dr. Okafor explained everything so clearly.
C2561,R103379,Behavioral Health,2026-07,en,1,Staff seemed annoyed with my child.
C2562,R119042,Gastroenterology,2026-08,en,3,The bathroom was out of order.
C2563,R113973,Gastroenterology,2026-08,en,1,So nice that nobody returned my calls for 12 weeks. Five stars. Online check-in saved us a lot of time.
C2564,R116146,Orthopaedics,2026-08,en,5,Nurse Ana was wonderful. Child life made the shot so much easier.
C2565,R105572,Endocrinology,2026-06,en,5,The front desk was friendly and welcoming.
C2566,R105049,Primary Care Eastgate,2026-07,en,3,"Pharmacy line took forever, 90 minutes just to pick up one prescription. It was freezing in the exam room."
C2567,R108787,Behavioral Health,2026-10,en,1,Sat in the exam room for over an hour before anyone came in.
C2568,R117081,Behavioral Health,2026-02,es,3,Fue facil estacionarse. El interprete por video se corto varias veces.
C2569,R117217,Dermatology,2026-08,en,3,Sat in the exam room for over an hour before anyone came in.
C2570,R113800,Orthopaedics,2026-09,en,3,Very quick check-in and short wait. Parking costs too much for families who come every week.
C2571,R109146,Behavioral Health,2026-04,en,3,The plan changed and no one told us.
C2572,R100381,Pulmonary,2026-04,en,2,Online check-in did not work so we had to fill everything out again.
C2573,R112271,Behavioral Health,2026-04,en,5,Valet parking made it so easy.
C2574,R106534,Allergy,2026-09,en,5,We were seen right on time.
C2575,R114641,Pulmonary,2026-07,en,2,It took 12 weeks to get the referral processed.
C2576,R108818,Pulmonary,2026-03,en,5,The whole team was warm and caring.
C2577,R102492,Urgent Care Liberty,2026-04,en,1,It was freezing in the exam room.
C2578,R114066,Neurology,2026-06,en,3,The signs to the clinic were confusing and we got lost. Nurse Carlos was wonderful.
C2579,R101336,Urgent Care Liberty,2026-02,en,2,The wait in the lobby was 75 minutes with a sick toddler.
C2580,R100324,Allergy,2026-09,en,5,The nurse took time to answer all our questions. Text reminders are really helpful.
C2581,R108558,Cardiology,2026-10,es,3,El doctor no explico nada y se fue rapido.
C2582,R109849,Endocrinology,2026-03,es,5,El interprete fue excelente y muy paciente.
C2583,R114688,Behavioral Health,2026-10,en,3,Staff seemed annoyed with my child.
C2584,R104643,Gastroenterology,2026-01,en,5,Easy to find the clinic and parking was close.
C2585,R111999,Gastroenterology,2026-04,en,5,"Got an appointment the same week, which was great."
C2586,R101009,Cardiology,2026-05,en,5,"Got an appointment the same week, which was great."
C2587,R106341,Neurology,2026-01,en,2,The blood draw was rough and it took four tries.
C2588,R108754,Urgent Care Anderson,2026-04,es,5,La enfermera contesto todas nuestras preguntas.
C2589,R111231,Orthopaedics,2026-04,en,3,I felt like the provider did not listen to me. Nurse Ana was wonderful.
C2590,R119247,Orthopaedics,2026-05,es,2,Esperamos 90 minutos por un interprete por telefono.
C2591,R110048,Behavioral Health,2026-10,es,3,Nos perdimos buscando la clinica.
C2592,R110569,Primary Care Eastgate,2026-04,en,5,Everyone was so kind to my daughter.
C2593,R102579,Primary Care Eastgate,2026-04,es,1,Nos perdimos buscando la clinica.
C2594,R112415,Dermatology,2026-09,en,5,"Hardly any wait today, in and out in under an hour."
C2595,R102462,Urgent Care Anderson,2026-10,en,3,It took 10 weeks to get the referral processed.
C2596,R117947,Orthopaedics,2026-07,en,3,The plan changed and no one told us. Nurse Ana was wonderful.
C2597,R114651,Orthopaedics,2026-08,en,2,The first available appointment was 8 weeks out.
C2598,R102968,Gastroenterology,2026-06,en,3,The wait in the lobby was 90 minutes with a sick toddler. Child life made the shot so much easier.
C2599,R116280,Dermatology,2026-02,en,4,Text reminders are really helpful.
C2600,R104150,Primary Care Eastgate,2026-02,en,3,"Pharmacy line took forever, 45 minutes just to pick up one prescription. Staff were patient and respectful the whole visit."
C2601,R105045,Dermatology,2026-08,es,5,"Nos dieron todo en espanol, gracias."
C2602,R108106,Gastroenterology,2026-08,en,3,I felt like the provider did not listen to me.
C2603,R111134,Urgent Care Anderson,2026-10,en,2,The signs to the clinic were confusing and we got lost.
C2604,R101818,Behavioral Health,2026-08,en,4,We were seen right on time.
C2605,R106318,Gastroenterology,2026-08,es,2,Esperamos 75 minutos por un interprete por telefono.
C2606,R112051,Endocrinology,2026-10,es,3,El interprete por video se corto varias veces. Nos perdimos buscando la clinica.
C2607,R101747,Endocrinology,2026-01,es,1,La espera fue de 45 minutos con un nino enfermo. Nunca nos dieron los resultados. Mi hijo Mateo Ramirez (MRN 35442763).
C2608,R114030,Gastroenterology,2026-07,en,3,The wait in the lobby was 50 minutes with a sick toddler. They explained the results in a way my son understood.
C2609,R119720,Orthopaedics,2026-05,en,2,The first available appointment was 12 weeks out.
C2610,R108735,Behavioral Health,2026-05,en,5,The front desk was friendly and welcoming.
C2611,R104534,Neurology,2026-07,en,5,Very quick check-in and short wait.
C2612,R104154,Endocrinology,2026-08,en,2,The waiting room was dirty and crowded.
C2613,R117288,Urgent Care Anderson,2026-05,en,2,We got a surprise bill for $900.
C2614,R101752,Endocrinology,2026-02,en,5,We were seen right on time.
C2615,R107220,Behavioral Health,2026-03,en,5,"Got an appointment the same week, which was great."
C2616,R107291,Gastroenterology,2026-09,en,1,We waited 4 hours past our appointment time and nobody told us why.
C2617,R102472,Primary Care Eastgate,2026-03,en,4,Staff were patient and respectful the whole visit.
C2618,R109204,Pulmonary,2026-06,en,5,We were seen right on time.
C2619,R111257,Dermatology,2026-03,en,5,Very quick check-in and short wait.
C2620,R107523,Primary Care Eastgate,2026-09,en,4,The financial counselor really helped us with our bill.
C2621,R103179,Primary Care Eastgate,2026-05,en,4,Child life made the shot so much easier. Staff seemed annoyed with my child.
C2622,R116968,Endocrinology,2026-02,en,5,Staff were patient and respectful the whole visit.
C2623,R106353,Urgent Care Liberty,2026-06,en,2,Parking was full and we circled the garage for 60 minutes.
C2624,R101659,Orthopaedics,2026-01,en,1,It took 6 weeks to get the referral processed.
C2625,R113057,Orthopaedics,2026-10,es,3,No entendi el plan de tratamiento.
C2626,R101240,Cardiology,2026-06,en,1,"Loved the fish tank, it kept my kids busy. Great, only a 2-hour wait. Loved every minute of the lobby."
C2627,R116979,Pulmonary,2026-07,en,5,The front desk was friendly and welcoming.
C2628,R110002,Primary Care Eastgate,2026-07,es,2,El interprete por video se corto varias veces.
C2629,R118257,Orthopaedics,2026-06,en,4,"Got an appointment the same week, which was great."
C2630,R111172,Neurology,2026-06,en,4,Valet parking made it so easy.
C2631,R106904,Primary Care Eastgate,2026-04,es,3,Nos trataron mal en la recepcion.
C2632,R113256,Primary Care Eastgate,2026-07,en,5,The financial counselor really helped us with our bill.
C2633,R106413,Gastroenterology,2026-03,en,5,They explained the results in a way my son understood.
C2634,R114968,Gastroenterology,2026-04,en,3,Could not find a parking spot close to the entrance with a stroller.
C2635,R104838,Primary Care Eastgate,2026-03,en,5,Nurse Femi was wonderful.
C2636,R101781,Dermatology,2026-05,en,4,We were seen right on time.
C2637,R111238,Urgent Care Liberty,2026-06,en,2,I was on hold for 60 minutes trying to schedule.
C2638,R109180,Behavioral Health,2026-02,en,5,Scheduling was easy and the reminder call helped.
C2639,R103188,Primary Care Eastgate,2026-06,en,4,The front desk was friendly and welcoming.
C2640,R105134,Orthopaedics,2026-05,es,1,No habia interprete y no entendimos las instrucciones.
C2641,R117318,Dermatology,2026-06,en,5,Easy to find the clinic and parking was close.
C2642,R119034,Cardiology,2026-02,en,5,Nurse Ana was wonderful.
C2643,R103407,Urgent Care Liberty,2026-02,en,2,The wait in the lobby was 75 minutes with a sick toddler.
C2644,R110360,Primary Care Eastgate,2026-01,en,2,The papers were only in English.
C2645,R117702,Allergy,2026-05,en,4,The financial counselor really helped us with our bill.
C2646,R101720,Allergy,2026-04,en,5,Very quick check-in and short wait.
C2647,R109039,Orthopaedics,2026-09,en,5,Great follow-up call the next day.
C2648,R106674,Urgent Care Liberty,2026-07,en,2,Our appointment got cancelled twice and we had to start over.
C2649,R103736,Urgent Care Anderson,2026-03,en,3,Nobody explained what the medicine was for.
C2650,R118625,Urgent Care Anderson,2026-04,en,5,"Hardly any wait today, in and out in under an hour. My son Ava Morales, MRN 31725393."
C2651,R100959,Orthopaedics,2026-10,en,4,Great follow-up call the next day.
C2652,R117643,Neurology,2026-04,en,3,The lab wait was 75 minutes and my daughter was starving because she had to fast.
C2653,R118182,Primary Care Eastgate,2026-05,es,3,Nos atendieron a tiempo. Los papeles estaban solo en ingles.
C2654,R103927,Urgent Care Liberty,2026-04,en,4,It took 6 weeks to get the referral processed. The financial counselor really helped us with our bill.
C2655,R118609,Urgent Care Liberty,2026-09,en,2,The person at check-in rolled her eyes at my questions.
C2656,R109278,Urgent Care Liberty,2026-06,es,2,Esperamos 3 horas despues de la hora de la cita.
C2657,R114519,Dermatology,2026-10,es,5,"Casi no esperamos, muy rapido."
C2658,R116575,Pulmonary,2026-07,en,2,Sat in the exam room for over an hour before anyone came in.
C2659,R110107,Neurology,2026-05,en,3,Nobody explained what the medicine was for.
C2660,R108759,Orthopaedics,2026-09,es,3,La primera cita disponible era en 12 semanas.
C2661,R107724,Urgent Care Liberty,2026-04,en,5,Staff were patient and respectful the whole visit.
C2662,R110158,Primary Care Eastgate,2026-04,en,5,The front desk was friendly and welcoming.
C2663,R118891,Cardiology,2026-10,en,5,Dr. Kim explained everything so clearly. Easy to find the clinic and parking was close.
C2664,R104902,Cardiology,2026-09,en,4,Scheduling was easy and the reminder call helped.
C2665,R107642,Urgent Care Liberty,2026-06,es,2,Nunca nos dieron los resultados.
C2666,R117483,Orthopaedics,2026-03,en,3,Very quick check-in and short wait. Our appointment got cancelled twice and we had to start over.
C2667,R117513,Orthopaedics,2026-05,es,2,Nunca nos dieron los resultados.
C2668,R101811,Gastroenterology,2026-08,en,4,Very quick check-in and short wait.
C2669,R118348,Urgent Care Liberty,2026-02,en,5,"Hardly any wait today, in and out in under an hour."
C2670,R104066,Primary Care Eastgate,2026-03,en,5,We were seen right on time. Text reminders are really helpful.
C2671,R118135,Pulmonary,2026-05,en,5,"Hardly any wait today, in and out in under an hour."
C2672,R109895,Endocrinology,2026-02,en,2,Love paying $250 to park for a 15 minute visit. Brilliant system.
C2673,R105876,Gastroenterology,2026-03,en,2,The signs to the clinic were confusing and we got lost.
C2674,R105586,Orthopaedics,2026-03,en,3,Easy to find the clinic and parking was close. The first available appointment was 12 weeks out.
C2675,R103027,Behavioral Health,2026-06,en,1,"Fantastic, we only waited 90 minutes past our time. Truly a highlight of my week."
C2676,R118597,Cardiology,2026-02,en,4,Scheduling was easy and the reminder call helped.
C2677,R112387,Allergy,2026-04,en,5,Scheduling was easy and the reminder call helped. Easy to find the clinic and parking was close.
C2678,R105308,Cardiology,2026-09,en,5,The financial counselor really helped us with our bill.
C2679,R112704,Primary Care Eastgate,2026-06,en,2,We waited 4 hours past our appointment time and nobody told us why.
C2680,R108218,Gastroenterology,2026-07,en,4,The whole team was warm and caring.
C2681,R115377,Allergy,2026-10,en,2,Nobody called back to reschedule.
C2682,R112178,Dermatology,2026-05,en,4,The financial counselor really helped us with our bill. Great follow-up call the next day.
C2683,R113347,Gastroenterology,2026-07,en,3,It was freezing in the exam room.
C2684,R113020,Dermatology,2026-06,en,4,The nurse took time to answer all our questions.
C2685,R114734,Urgent Care Anderson,2026-04,en,2,We got a surprise bill for $900.
C2686,R114863,Cardiology,2026-05,en,5,The financial counselor really helped us with our bill.
C2687,R119736,Primary Care Eastgate,2026-07,en,5,"Got an appointment the same week, which was great."
C2688,R102853,Orthopaedics,2026-04,en,5,"The waiting area is clean and bright, and the play area is great."
C2689,R111923,Orthopaedics,2026-06,en,4,Nurse Ana was wonderful. Scheduling was easy and the reminder call helped.
C2690,R115087,Pulmonary,2026-08,en,3,Could not find a parking spot close to the entrance with a stroller.
C2691,R107146,Allergy,2026-01,en,5,"Got an appointment the same week, which was great. Great follow-up call the next day."
C2692,R100823,Orthopaedics,2026-10,en,5,Very quick check-in and short wait.
C2693,R118760,Cardiology,2026-01,en,4,The nurse took time to answer all our questions. The lab wait was 60 minutes and my daughter was starving because she had to fast.
C2694,R103823,Urgent Care Anderson,2026-09,es,2,El doctor no explico nada y se fue rapido. La espera fue de 50 minutos con un nino enfermo.
C2695,R117009,Urgent Care Liberty,2026-05,en,2,"Pharmacy line took forever, 45 minutes just to pick up one prescription."
C2696,R108836,Orthopaedics,2026-10,en,3,"Pharmacy line took forever, 50 minutes just to pick up one prescription."
C2697,R113810,Pulmonary,2026-09,en,4,"Hardly any wait today, in and out in under an hour."
C2698,R103766,Dermatology,2026-06,es,2,Mi hijo lloro mucho y nadie lo calmo.
C2699,R104494,Neurology,2026-02,en,2,"Pharmacy line took forever, 90 minutes just to pick up one prescription. Love paying $480 to park for a 15 minute visit. Brilliant system."
C2700,R100019,Primary Care Eastgate,2026-01,es,4,El interprete fue excelente y muy paciente. Estuve en espera 90 minutos para hacer una cita.
C2701,R111822,Neurology,2026-02,en,1,We waited 3 hours past our appointment time and nobody told us why.
C2702,R116460,Behavioral Health,2026-02,en,1,The bathroom was out of order.
C2703,R100896,Primary Care Eastgate,2026-02,en,1,It took 12 weeks to get the referral processed.
C2704,R106180,Urgent Care Liberty,2026-03,es,3,"Tuve que usar a mi hija de interprete, no deberia ser asi."
C2705,R113433,Allergy,2026-02,es,5,"Nos dieron todo en espanol, gracias. Conseguimos cita la misma semana."
C2706,R112072,Orthopaedics,2026-07,en,5,Valet parking made it so easy.
C2707,R100004,Urgent Care Liberty,2026-04,en,5,Scheduling was easy and the reminder call helped.
C2708,R117227,Urgent Care Liberty,2026-02,en,3,We were seen right on time. The waiting room was dirty and crowded.
C2709,R100648,Cardiology,2026-07,en,3,Staff seemed annoyed with my child.
C2710,R104671,Allergy,2026-08,en,5,Scheduling was easy and the reminder call helped.
C2711,R104867,Urgent Care Liberty,2026-03,es,1,"Tuve que usar a mi hija de interprete, no deberia ser asi. Nunca nos dieron los resultados."
C2712,R116801,Primary Care Eastgate,2026-08,en,2,Sat in the exam room for over an hour before anyone came in.
C2713,R101596,Cardiology,2026-10,en,5,Scheduling was easy and the reminder call helped.
C2714,R103146,Orthopaedics,2026-10,en,3,The lab wait was 60 minutes and my daughter was starving because she had to fast.
C2715,R109833,Pulmonary,2026-02,en,5,We were seen right on time.
C2716,R105343,Urgent Care Anderson,2026-03,en,5,"They used a numbing cream and bubbles, my daughter barely cried."
C2717,R107539,Urgent Care Liberty,2026-01,en,2,"Pharmacy line took forever, 60 minutes just to pick up one prescription."
C2718,R105603,Endocrinology,2026-04,en,5,Child life made the shot so much easier.
C2719,R100509,Behavioral Health,2026-06,en,5,"Hardly any wait today, in and out in under an hour."
C2720,R115384,Primary Care Eastgate,2026-09,en,1,"Wonderful experience waiting 4 hours with a feverish baby. Really, thanks so much."
C2721,R114763,Cardiology,2026-02,es,1,El doctor no explico nada y se fue rapido.
C2722,R105647,Cardiology,2026-10,es,2,Mi hijo lloro mucho y nadie lo calmo.
C2723,R114798,Urgent Care Anderson,2026-04,en,3,Parking costs too much for families who come every week. The nurse took time to answer all our questions.
C2724,R105436,Neurology,2026-06,es,1,Esperamos 75 minutos por un interprete por telefono.
C2725,R103820,Cardiology,2026-05,en,5,Very quick check-in and short wait.
C2726,R118383,Behavioral Health,2026-10,es,2,No entendi el plan de tratamiento.
C2727,R115027,Urgent Care Liberty,2026-03,en,2,Insurance was billed wrong and it took months to fix.
C2728,R114746,Primary Care Eastgate,2026-02,es,4,Ayudaron mucho a mi hija a no tener miedo.
C2729,R109220,Cardiology,2026-02,en,5,"Hardly any wait today, in and out in under an hour."
C2730,R110729,Urgent Care Anderson,2026-09,es,2,Los papeles estaban solo en ingles.
C2731,R109334,Gastroenterology,2026-05,en,5,"They used a numbing cream and bubbles, my daughter barely cried."
C2732,R118503,Behavioral Health,2026-04,en,5,Scheduling was easy and the reminder call helped. Nurse Beth was wonderful.
C2733,R105553,Neurology,2026-06,en,5,Everyone was so kind to my daughter.
C2734,R109813,Gastroenterology,2026-03,en,4,Dr. Gomez explained everything so clearly. Insurance was billed wrong and it took months to fix.
C2735,R109079,Urgent Care Liberty,2026-05,en,2,Parking was full and we circled the garage for 90 minutes.
C2736,R113629,Behavioral Health,2026-01,es,2,La espera fue de 90 minutos con un nino enfermo.
C2737,R108671,Urgent Care Anderson,2026-07,en,2,The bathroom was out of order.
C2738,R117243,Neurology,2026-06,en,5,Easy to find the clinic and parking was close.
C2739,R114383,Urgent Care Liberty,2026-03,en,2,Could not find a parking spot close to the entrance with a stroller.
C2740,R116662,Neurology,2026-06,en,2,Sat in the exam room for over an hour before anyone came in. We never got the test results until I called three times.
C2741,R115932,Primary Care Eastgate,2026-09,en,1,"I felt like the provider did not listen to me. Oh good, another 12-week wait for an appointment. Perfect."
C2742,R114005,Behavioral Health,2026-07,en,5,The financial counselor really helped us with our bill.
C2743,R105414,Orthopaedics,2026-05,en,5,The financial counselor really helped us with our bill.
C2744,R116343,Neurology,2026-08,en,3,We were seen right on time. The first available appointment was 8 weeks out.
C2745,R116381,Pulmonary,2026-07,en,3,It was freezing in the exam room. We were seen right on time.
C2746,R102387,Pulmonary,2026-07,en,4,The blood draw was rough and it took four tries. Scheduling was easy and the reminder call helped.
C2747,R115098,Pulmonary,2026-02,en,2,It took 10 weeks to get the referral processed.
C2748,R114670,Gastroenterology,2026-05,en,5,The front desk was friendly and welcoming.
C2749,R111720,Primary Care Eastgate,2026-01,en,5,Scheduling was easy and the reminder call helped.
C2750,R119172,Primary Care Eastgate,2026-01,es,5,El interprete fue excelente y muy paciente. Nos ayudaron con la factura.
C2751,R101634,Primary Care Eastgate,2026-05,en,4,The papers were only in English. Child life made the shot so much easier.
C2752,R104963,Urgent Care Liberty,2026-09,en,5,Valet parking made it so easy. We were seen right on time.
C2753,R101946,Pulmonary,2026-01,en,4,Everyone was so kind to my daughter. The first available appointment was 10 weeks out.
C2754,R118399,Primary Care Eastgate,2026-04,es,5,La doctora nos explico todo muy bien.
C2755,R104525,Neurology,2026-08,es,4,"Conseguimos cita la misma semana. Casi no esperamos, muy rapido."
C2756,R102405,Cardiology,2026-09,es,3,"Tuve que usar a mi hija de interprete, no deberia ser asi."
C2757,R108043,Orthopaedics,2026-01,en,5,The front desk was friendly and welcoming.
C2758,R118459,Primary Care Eastgate,2026-04,en,2,The wait in the lobby was 50 minutes with a sick toddler.
C2759,R110756,Urgent Care Anderson,2026-09,en,2,Our appointment got cancelled twice and we had to start over.
C2760,R109787,Endocrinology,2026-01,en,4,Nurse Denise was wonderful.
C2761,R106618,Allergy,2026-03,en,5,Everyone was so kind to my daughter.
C2762,R106972,Pulmonary,2026-07,es,5,La enfermera contesto todas nuestras preguntas.
C2763,R109707,Allergy,2026-08,en,1,The blood draw was rough and it took four tries.
C2764,R107646,Cardiology,2026-09,en,5,We were seen right on time.
C2765,R116756,Pulmonary,2026-05,es,2,El seguro no pago y nadie nos explico por que. El doctor no explico nada y se fue rapido.
C2766,R104878,Orthopaedics,2026-08,en,1,The wait in the lobby was 50 minutes with a sick toddler.
C2767,R119419,Cardiology,2026-03,en,5,"Got an appointment the same week, which was great."
C2768,R109780,Neurology,2026-04,en,5,They explained the results in a way my son understood.
C2769,R115330,Neurology,2026-01,en,4,Staff were patient and respectful the whole visit.
C2770,R109417,Behavioral Health,2026-08,en,1,Insurance was billed wrong and it took months to fix.
C2771,R112142,Pulmonary,2026-03,es,2,"Tuve que usar a mi hija de interprete, no deberia ser asi. Nos trataron mal en la recepcion."
C2772,R116532,Gastroenterology,2026-03,en,4,Child life made the shot so much easier. We were seen right on time.
C2773,R119469,Cardiology,2026-01,en,2,My son was terrified and nobody helped calm him down.
C2774,R112335,Orthopaedics,2026-01,en,5,"Hardly any wait today, in and out in under an hour."
C2775,R104352,Behavioral Health,2026-06,en,2,The doctor rushed and did not answer my questions.
C2776,R115777,Neurology,2026-09,en,5,Valet parking made it so easy. Nurse Carlos was wonderful.
C2777,R115034,Urgent Care Anderson,2026-02,en,2,The lab wait was 60 minutes and my daughter was starving because she had to fast.
C2778,R107493,Cardiology,2026-08,en,3,Very quick check-in and short wait. The front desk staff were rude to us.
C2779,R107886,Dermatology,2026-01,en,5,"They used a numbing cream and bubbles, my daughter barely cried."
C2780,R113683,Urgent Care Anderson,2026-07,en,1,The lab wait was 50 minutes and my daughter was starving because she had to fast.
C2781,R101498,Cardiology,2026-08,en,2,The front desk staff were rude to us.
C2782,R105695,Gastroenterology,2026-06,en,2,Our appointment got cancelled twice and we had to start over.
C2783,R108463,Cardiology,2026-10,en,5,Child life made the shot so much easier. We were seen right on time.
C2784,R107767,Behavioral Health,2026-09,en,5,Valet parking made it so easy.
C2785,R109903,Urgent Care Anderson,2026-10,en,5,"Hardly any wait today, in and out in under an hour."
C2786,R115488,Primary Care Eastgate,2026-08,es,3,Los papeles estaban solo en ingles.
C2787,R106451,Neurology,2026-10,en,5,Easy to find the clinic and parking was close.
C2788,R110620,Pulmonary,2026-01,en,3,"The front desk was friendly and welcoming. Pharmacy line took forever, 50 minutes just to pick up one prescription."
C2789,R108641,Gastroenterology,2026-02,en,1,Nobody explained what the medicine was for.
C2790,R107826,Urgent Care Liberty,2026-10,en,5,Staff were patient and respectful the whole visit.
C2791,R105072,Pulmonary,2026-06,es,5,Nos atendieron a tiempo.
C2792,R103341,Orthopaedics,2026-04,en,5,"The waiting area is clean and bright, and the play area is great. Staff were patient and respectful the whole visit. This is Mateo Ramirez's mom, call me at 513-555-0126."
C2793,R119162,Gastroenterology,2026-04,es,2,La primera cita disponible era en 8 semanas.
C2794,R102868,Endocrinology,2026-06,en,5,Very quick check-in and short wait.
C2795,R108424,Behavioral Health,2026-07,en,3,"Hardly any wait today, in and out in under an hour. The bathroom was out of order."
C2796,R106268,Cardiology,2026-10,en,4,"The waiting area is clean and bright, and the play area is great."
C2797,R105906,Allergy,2026-08,es,4,Conseguimos cita la misma semana.
C2798,R109407,Urgent Care Anderson,2026-10,en,2,Our appointment got cancelled twice and we had to start over.
C2799,R114372,Urgent Care Anderson,2026-09,es,2,No habia interprete y no entendimos las instrucciones.
C2800,R112405,Gastroenterology,2026-09,en,5,The front desk was friendly and welcoming.
C2801,R104091,Primary Care Eastgate,2026-02,en,4,Everyone was so kind to my daughter.
C2802,R100072,Primary Care Eastgate,2026-02,en,2,So nice that nobody returned my calls for 6 weeks. Five stars.
C2803,R118966,Pulmonary,2026-05,en,5,"Got an appointment the same week, which was great."
C2804,R114975,Urgent Care Anderson,2026-07,en,1,"Pharmacy line took forever, 90 minutes just to pick up one prescription."
C2805,R109861,Orthopaedics,2026-10,en,5,"Hardly any wait today, in and out in under an hour."
C2806,R110378,Gastroenterology,2026-08,en,5,Staff were patient and respectful the whole visit.
C2807,R107417,Allergy,2026-08,en,5,We were seen right on time.
C2808,R109312,Cardiology,2026-06,en,5,Very quick check-in and short wait.
C2809,R115275,Primary Care Eastgate,2026-04,en,1,Sat in the exam room for over an hour before anyone came in.
C2810,R115114,Urgent Care Liberty,2026-05,en,1,The first available appointment was 10 weeks out.
C2811,R104436,Gastroenterology,2026-02,es,1,Again: Cancelaron la cita dos veces.
C2812,R100260,Urgent Care Liberty,2026-07,es,2,Estuve en espera 75 minutos para hacer una cita.
C2813,R106150,Urgent Care Liberty,2026-04,en,1,The wait in the lobby was 75 minutes with a sick toddler.
C2814,R114996,Cardiology,2026-08,en,3,The portal kept logging me out.
C2815,R110584,Orthopaedics,2026-02,en,2,"Pharmacy line took forever, 75 minutes just to pick up one prescription."
C2816,R115248,Pulmonary,2026-10,en,4,The whole team was warm and caring.
C2817,R116705,Urgent Care Anderson,2026-02,en,2,Parking was full and we circled the garage for 75 minutes.
C2818,R119618,Orthopaedics,2026-06,en,1,The portal kept logging me out.
C2819,R118129,Urgent Care Liberty,2026-08,es,2,Nos trataron mal en la recepcion.
C2820,R115895,Endocrinology,2026-06,en,1,The wait in the lobby was 60 minutes with a sick toddler.
C2821,R104911,Allergy,2026-02,en,4,The front desk was friendly and welcoming.
C2822,R107249,Urgent Care Liberty,2026-09,es,3,No habia interprete y no entendimos las instrucciones.
C2823,R109353,Urgent Care Anderson,2026-06,en,3,The person at check-in rolled her eyes at my questions.
C2824,R104113,Cardiology,2026-10,en,5,Text reminders are really helpful. The nurse took time to answer all our questions.
C2825,R104219,Primary Care Eastgate,2026-09,en,1,I was on hold for 75 minutes trying to schedule. It was freezing in the exam room.
C2826,R112132,Urgent Care Anderson,2026-04,en,3,There was no interpreter and my wife does not speak English well. The whole team was warm and caring.
C2827,R109376,Gastroenterology,2026-06,en,5,Very quick check-in and short wait.
C2828,R114808,Gastroenterology,2026-02,en,1,"Great, only a 3-hour wait. Loved every minute of the lobby. Easy to find the clinic and parking was close."
C2829,R103222,Cardiology,2026-01,en,5,Valet parking made it so easy. The financial counselor really helped us with our bill.
C2830,R103066,Dermatology,2026-10,en,5,Great follow-up call the next day.
C2831,R104691,Urgent Care Anderson,2026-01,en,4,Everyone was so kind to my daughter.
C2832,R107704,Pulmonary,2026-07,en,4,Scheduling was easy and the reminder call helped.
C2833,R110954,Pulmonary,2026-10,en,1,"Wonderful experience waiting 3 hours with a feverish baby. Really, thanks so much."
C2834,R113932,Urgent Care Liberty,2026-06,es,5,La doctora nos explico todo muy bien.
C2835,R111871,Primary Care Eastgate,2026-03,en,5,Staff were patient and respectful the whole visit.
C2836,R107224,Behavioral Health,2026-08,es,3,Ayudaron mucho a mi hija a no tener miedo. No entendi el plan de tratamiento.
C2837,R101796,Urgent Care Anderson,2026-06,en,2,"Everyone was so kind to my daughter. Oh good, another 12-week wait for an appointment. Perfect."
C2838,R113648,Cardiology,2026-02,en,1,The bathroom was out of order.
C2839,R109871,Cardiology,2026-01,en,5,Everyone was so kind to my daughter.
C2840,R109889,Allergy,2026-09,en,4,We were seen right on time.
C2841,R107437,Pulmonary,2026-04,en,4,We were seen right on time.
C2842,R112066,Gastroenterology,2026-02,en,4,The whole team was warm and caring.
C2843,R104834,Urgent Care Anderson,2026-05,es,1,El interprete por video se corto varias veces. La primera cita disponible era en 12 semanas.
C2844,R118041,Urgent Care Anderson,2026-09,en,2,Way too long a wait. Our appointment was at 9 and we saw the doctor at noon.
C2845,R105871,Gastroenterology,2026-10,en,1,Insurance was billed wrong and it took months to fix.
C2846,R119574,Cardiology,2026-07,en,1,The lab wait was 90 minutes and my daughter was starving because she had to fast. The waiting room was dirty and crowded.
C2847,R100357,Cardiology,2026-09,es,3,"Esperamos 45 minutos por un interprete por telefono. Soy la mama de Ava Carter, llamenme al 513-555-0165."
C2848,R111664,Primary Care Eastgate,2026-01,es,5,"Fue facil estacionarse. Soy la mama de Lucas Bennett, llamenme al 513-555-0188."
C2849,R100469,Neurology,2026-10,en,5,Scheduling was easy and the reminder call helped.
C2850,R115740,Endocrinology,2026-03,en,3,Way too long a wait. Our appointment was at 9 and we saw the doctor at 10:30.
C2851,R105109,Primary Care Eastgate,2026-02,en,2,It took 6 weeks to get the referral processed.
C2852,R115287,Neurology,2026-02,en,5,Valet parking made it so easy.
C2853,R112156,Cardiology,2026-10,en,5,"Got an appointment the same week, which was great."
C2854,R104411,Gastroenterology,2026-07,en,5,"Hardly any wait today, in and out in under an hour."
C2855,R110426,Gastroenterology,2026-03,es,3,La sala de espera estaba sucia.
C2856,R115140,Primary Care Eastgate,2026-04,en,2,We never got the test results until I called three times.
C2857,R115914,Urgent Care Liberty,2026-06,en,4,Easy to find the clinic and parking was close.
C2858,R112616,Pulmonary,2026-10,en,3,Way too long a wait. Our appointment was at 9 and we saw the doctor at 10:30.
C2859,R118851,Endocrinology,2026-09,en,1,"Oh good, another 10-week wait for an appointment. Perfect. Way too long a wait. Our appointment was at 9 and we saw the doctor at 11:15."
C2860,R101845,Urgent Care Liberty,2026-07,en,5,Staff were patient and respectful the whole visit.
C2861,R109755,Urgent Care Liberty,2026-01,es,2,La espera fue de 60 minutos con un nino enfermo. El doctor no explico nada y se fue rapido.
C2862,R107110,Pulmonary,2026-05,es,3,Esperamos 3 horas despues de la hora de la cita. El personal fue muy carinoso.
C2863,R115176,Cardiology,2026-02,en,5,Nurse Ana was wonderful.
C2864,R117747,Pulmonary,2026-08,en,4,Scheduling was easy and the reminder call helped.
C2865,R107325,Pulmonary,2026-07,en,5,Nurse Carlos was wonderful. Very quick check-in and short wait.
C2866,R111508,Orthopaedics,2026-09,es,1,Esperamos mucho tiempo en el cuarto sin que nadie viniera.
C2867,R110258,Gastroenterology,2026-10,en,3,Billing could not explain the charges!
C2868,R106647,Dermatology,2026-10,en,4,The nurse took time to answer all our questions.
C2869,R117553,Behavioral Health,2026-02,en,2,The plan changed and no one told us.
C2870,R112882,Orthopaedics,2026-06,es,1,El doctor no explico nada y se fue rapido.
C2871,R106045,Gastroenterology,2026-10,en,3,My son was terrified and nobody helped calm him down. Very quick check-in and short wait.
C2872,R109328,Allergy,2026-08,es,5,La enfermera contesto todas nuestras preguntas.
C2873,R118494,Behavioral Health,2026-06,es,1,Esperamos 60 minutos por un interprete por telefono.
C2874,R116904,Cardiology,2026-06,en,4,Very quick check-in and short wait. Billing could not explain the charges.
C2875,R103841,Dermatology,2026-03,en,2,The front desk staff were rude to us.
C2876,R116108,Pulmonary,2026-03,en,1,"Pharmacy line took forever, 60 minutes just to pick up one prescription."
C2877,R107034,Orthopaedics,2026-08,en,5,The financial counselor really helped us with our bill.
C2878,R115410,Endocrinology,2026-08,en,1,Nobody called back to reschedule.
C2879,R114838,Cardiology,2026-09,en,5,"Loved the fish tank, it kept my kids busy."
C2880,R107133,Primary Care Eastgate,2026-08,es,2,Esperamos 45 minutos por un interprete por telefono.
C2881,R104448,Orthopaedics,2026-08,es,5,La enfermera contesto todas nuestras preguntas.
C2882,R106602,Orthopaedics,2026-07,en,5,Child life made the shot so much easier.
C2883,R111068,Pulmonary,2026-07,es,2,El interprete por video se corto varias veces.
C2884,R106168,Neurology,2026-08,en,5,The financial counselor really helped us with our bill. The whole team was warm and caring.
C2885,R111885,Pulmonary,2026-10,en,1,The waiting room was dirty and crowded.
C2886,R114840,Pulmonary,2026-09,en,2,We waited 4 hours past our appointment time and nobody told us why.
C2887,R108709,Primary Care Eastgate,2026-07,es,5,El personal fue muy carinoso.
C2888,R107664,Urgent Care Anderson,2026-03,en,5,Great follow-up call the next day. Nurse Beth was wonderful.
C2889,R109256,Urgent Care Liberty,2026-02,en,3,Could not find a parking spot close to the entrance with a stroller.
C2890,R107209,Neurology,2026-08,es,4,La enfermera contesto todas nuestras preguntas.
C2891,R113569,Behavioral Health,2026-01,es,3,No entendi el plan de tratamiento.
C2892,R119527,Neurology,2026-05,en,2,Way too long a wait. Our appointment was at 9 and we saw the doctor at noon.
C2893,R114598,Allergy,2026-04,en,5,The whole team was warm and caring. They explained the results in a way my son understood.
C2894,R105453,Dermatology,2026-04,es,3,El doctor no explico nada y se fue rapido.
C2895,R113262,Endocrinology,2026-01,en,1,"Wonderful experience waiting 2 hours with a feverish baby. Really, thanks so much. There was no interpreter and my wife does not speak English well."
C2896,R110581,Pulmonary,2026-04,es,3,Esperamos mucho tiempo en el cuarto sin que nadie viniera.
C2897,R119456,Primary Care Eastgate,2026-06,en,2,Nobody called back to reschedule.
C2898,R111859,Urgent Care Liberty,2026-10,es,5,Todos fueron muy amables con mi hijo.
C2899,R112778,Urgent Care Anderson,2026-10,en,5,We were seen right on time.
C2900,R117275,Gastroenterology,2026-01,en,5,"Got an appointment the same week, which was great."
C2901,R109098,Urgent Care Liberty,2026-02,es,4,Ayudaron mucho a mi hija a no tener miedo.
C2902,R115262,Urgent Care Liberty,2026-10,en,5,Online check-in saved us a lot of time.
C2903,R100345,Urgent Care Anderson,2026-05,en,3,Nurse Ana was wonderful. Way too long a wait. Our appointment was at 9 and we saw the doctor at noon.
C2904,R106274,Urgent Care Anderson,2026-09,en,3,"Hardly any wait today, in and out in under an hour. The portal kept logging me out."
C2905,R115831,Gastroenterology,2026-09,en,1,Parking costs too much for families who come every week. So nice that nobody returned my calls for 10 weeks. Five stars.
C2906,R119095,Cardiology,2026-05,en,3,"Pharmacy line took forever, 90 minutes just to pick up one prescription. Scheduling was easy and the reminder call helped."
C2907,R108095,Endocrinology,2026-08,en,5,Staff were patient and respectful the whole visit.
C2908,R116995,Endocrinology,2026-03,en,5,Very quick check-in and short wait.
C2909,R105348,Urgent Care Anderson,2026-02,en,1,Insurance was billed wrong and it took months to fix.
C2910,R103953,Pulmonary,2026-03,en,2,The signs to the clinic were confusing and we got lost.
C2911,R115273,Gastroenterology,2026-06,en,2,My son was terrified and nobody helped calm him down.
C2912,R116252,Orthopaedics,2026-03,en,5,Dr. Okafor explained everything so clearly.
C2913,R104656,Allergy,2026-04,en,4,Scheduling was easy and the reminder call helped.
C2914,R101681,Endocrinology,2026-03,en,5,Everyone was so kind to my daughter.
C2915,R106386,Gastroenterology,2026-10,en,5,"Loved the fish tank, it kept my kids busy."
C2916,R114231,Gastroenterology,2026-02,es,3,"Nos atendieron a tiempo. Tuve que usar a mi hija de interprete, no deberia ser asi."
C2917,R118013,Dermatology,2026-06,en,5,The whole team was warm and caring.
C2918,R106325,Gastroenterology,2026-05,en,2,The person at check-in rolled her eyes at my questions.
C2919,R112919,Urgent Care Liberty,2026-03,en,1,Parking was full and we circled the garage for 50 minutes.
C2920,R106721,Cardiology,2026-06,es,3,"Tuve que usar a mi hija de interprete, no deberia ser asi."
C2921,R106097,Urgent Care Liberty,2026-10,en,2,The blood draw was rough and it took four tries.
C2922,R104800,Behavioral Health,2026-01,en,4,The financial counselor really helped us with our bill.
C2923,R101875,Pulmonary,2026-06,en,5,Everyone was so kind to my daughter.
C2924,R111560,Cardiology,2026-04,es,3,Estuve en espera 50 minutos para hacer una cita. Todos fueron muy amables con mi hijo.
C2925,R118561,Urgent Care Liberty,2026-03,en,3,It took 6 weeks to get the referral processed.
C2926,R105506,Dermatology,2026-10,es,4,Los papeles estaban solo en ingles. Nos ayudaron con la factura.
C2927,R109670,Urgent Care Liberty,2026-03,es,3,Mi hijo lloro mucho y nadie lo calmo.
C2928,R113162,Urgent Care Liberty,2026-05,en,5,"Hardly any wait today, in and out in under an hour."
C2929,R118930,Cardiology,2026-07,en,1,I was on hold for 50 minutes trying to schedule.
C2930,R100404,Neurology,2026-04,en,3,"Got an appointment the same week, which was great. Way too long a wait. Our appointment was at 9 and we saw the doctor at 11:15."
C2931,R110137,Endocrinology,2026-02,en,4,We were seen right on time. The financial counselor really helped us with our bill.
C2932,R116260,Urgent Care Anderson,2026-04,es,2,Esperamos 75 minutos por un interprete por telefono.
C2933,R102604,Urgent Care Anderson,2026-09,en,3,They explained the results in a way my son understood. The wait in the lobby was 45 minutes with a sick toddler.
C2934,R110512,Pulmonary,2026-08,en,3,The wait in the lobby was 50 minutes with a sick toddler.
C2935,R113308,Dermatology,2026-09,en,3,The plan changed and no one told us.
C2936,R112844,Urgent Care Liberty,2026-05,en,5,We were seen right on time.
C2937,R103073,Pulmonary,2026-07,en,5,Valet parking made it so easy.
C2938,R102444,Urgent Care Liberty,2026-05,en,2,We never got the test results until I called three times.
C2939,R115518,Urgent Care Anderson,2026-03,en,5,The financial counselor really helped us with our bill.
C2940,R118819,Neurology,2026-01,en,2,"Pharmacy line took forever, 45 minutes just to pick up one prescription."
C2941,R112425,Neurology,2026-03,en,1,"Great, only a 2-hour wait. Loved every minute of the lobby."
C2942,R110660,Dermatology,2026-02,es,4,La doctora nos explico todo muy bien.
C2943,R100864,Dermatology,2026-07,en,4,The nurse took time to answer all our questions.
C2944,R106198,Neurology,2026-02,en,2,We got a surprise bill for $18.
C2945,R111089,Orthopaedics,2026-06,es,4,Nos ayudaron con la factura.
C2946,R105653,Urgent Care Liberty,2026-04,en,3,Parking costs too much for families who come every week.
C2947,R109579,Gastroenterology,2026-01,en,3,We never got the test results until I called three times.
C2948,R101879,Neurology,2026-09,es,2,Nos trataron mal en la recepcion.
C2949,R114544,Behavioral Health,2026-09,en,4,Very quick check-in and short wait. Please fix this.
C2950,R110079,Urgent Care Anderson,2026-02,es,2,El interprete por video se corto varias veces.
C2951,R115981,Pulmonary,2026-04,es,5,La enfermera contesto todas nuestras preguntas. Mi hijo Mateo Hughes (MRN 38130190).
C2952,R119213,Orthopaedics,2026-04,es,3,Esperamos 4 horas despues de la hora de la cita.
C2953,R100738,Urgent Care Liberty,2026-06,es,4,"La recepcionista fue grosera con nosotros. Nos dieron todo en espanol, gracias."
C2954,R110925,Primary Care Eastgate,2026-04,en,2,Way too long a wait. Our appointment was at 9 and we saw the doctor at 11:15.
C2955,R116810,Dermatology,2026-06,en,4,"Loved the fish tank, it kept my kids busy."
C2956,R104987,Primary Care Eastgate,2026-04,en,2,The lab wait was 45 minutes and my daughter was starving because she had to fast.
C2957,R103719,Pulmonary,2026-03,en,5,"Got an appointment the same week, which was great."
C2958,R118709,Primary Care Eastgate,2026-09,en,5,The financial counselor really helped us with our bill.
C2959,R118959,Orthopaedics,2026-06,en,4,Very quick check-in and short wait.
C2960,R112454,Orthopaedics,2026-05,en,4,"Loved the fish tank, it kept my kids busy."
C2961,R111436,Urgent Care Anderson,2026-02,en,5,We were seen right on time.
C2962,R117121,Urgent Care Liberty,2026-03,en,3,"The first available appointment was 6 weeks out. We were seen right on time. My daughter is Harper Coleman (MRN 31381159), call me at 513-555-0116."
C2963,R116090,Behavioral Health,2026-09,en,1,The signs to the clinic were confusing and we got lost. My son was terrified and nobody helped calm him down.
C2964,R109563,Gastroenterology,2026-08,en,3,Billing could not explain the charges.
C2965,R101456,Urgent Care Liberty,2026-08,en,2,Nobody explained what the medicine was for!
C2966,R108517,Urgent Care Anderson,2026-02,en,2,Billing could not explain the charges.
C2967,R103125,Neurology,2026-08,en,5,Very quick check-in and short wait.
C2968,R116418,Endocrinology,2026-10,es,2,No habia interprete y no entendimos las instrucciones.
C2969,R102861,Primary Care Eastgate,2026-08,es,4,La enfermera contesto todas nuestras preguntas. Conseguimos cita la misma semana.
C2970,R111277,Urgent Care Anderson,2026-06,en,5,"Got an appointment the same week, which was great."
C2971,R102835,Urgent Care Liberty,2026-10,en,4,Dr. Lopez explained everything so clearly. Very quick check-in and short wait.
C2972,R110502,Cardiology,2026-03,en,3,Sat in the exam room for over an hour before anyone came in.
C2973,R116687,Gastroenterology,2026-04,es,1,Nunca nos dieron los resultados.
C2974,R115417,Behavioral Health,2026-01,en,4,Great follow-up call the next day.
C2975,R114931,Urgent Care Anderson,2026-05,en,2,My son was terrified and nobody helped calm him down. It took 12 weeks to get the referral processed.
C2976,R106501,Gastroenterology,2026-07,en,3,We never got the test results until I called three times.
C2977,R101606,Primary Care Eastgate,2026-07,es,4,El personal fue muy carinoso.
C2978,R118166,Endocrinology,2026-10,en,3,The front desk staff were rude to us. Easy to find the clinic and parking was close.
C2979,R104637,Orthopaedics,2026-05,en,4,Sat in the exam room for over an hour before anyone came in. Easy to find the clinic and parking was close.
C2980,R100099,Endocrinology,2026-05,en,5,Nurse Ana was wonderful. Dr. Lopez explained everything so clearly.
C2981,R113838,Allergy,2026-06,en,5,"Hardly any wait today, in and out in under an hour."
C2982,R103472,Urgent Care Liberty,2026-07,en,2,There was no interpreter and my wife does not speak English well.
C2983,R102150,Allergy,2026-05,en,2,Nobody explained what the medicine was for.
C2984,R105147,Neurology,2026-10,en,5,Very quick check-in and short wait.
C2985,R102646,Urgent Care Liberty,2026-08,en,5,The front desk was friendly and welcoming.
C2986,R103581,Cardiology,2026-10,en,5,"Hardly any wait today, in and out in under an hour."
C2987,R104046,Orthopaedics,2026-01,en,5,"The waiting area is clean and bright, and the play area is great."
C2988,R117928,Behavioral Health,2026-06,es,1,El interprete por video se corto varias veces.
C2989,R109835,Orthopaedics,2026-08,es,4,Conseguimos cita la misma semana.
C2990,R108765,Orthopaedics,2026-01,en,1,The bathroom was out of order.
C2991,R119290,Orthopaedics,2026-05,en,5,Valet parking made it so easy.
C2992,R115153,Neurology,2026-02,es,2,Cancelaron la cita dos veces. No entendi el plan de tratamiento.
C2993,R103257,Neurology,2026-01,es,3,El interprete por video se corto varias veces.
C2994,R118537,Primary Care Eastgate,2026-10,en,5,Easy to find the clinic and parking was close.
C2995,R107035,Urgent Care Liberty,2026-05,en,2,It took 12 weeks to get the referral processed. We got a surprise bill for $480. Please fix this.
C2996,R103325,Neurology,2026-07,en,4,"The waiting area is clean and bright, and the play area is great."
C2997,R107942,Behavioral Health,2026-06,en,4,The interpreter was very helpful.
C2998,R103699,Cardiology,2026-03,en,2,The portal kept logging me out. Way too long a wait. Our appointment was at 9 and we saw the doctor at 10:30.
C2999,R118390,Pulmonary,2026-04,en,5,Everyone was so kind to my daughter. We were seen right on time.
C3000,R100800,Orthopaedics,2026-08,en,2,Parking costs too much for families who come every week.
=== END OF FILE: survey_comments.csv ===

