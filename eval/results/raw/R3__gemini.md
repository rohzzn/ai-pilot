Great research question—here is a structured search plan ready to paste into PubMed, along with clear screening boundaries.

📌 Key Takeaway: Build your PubMed search around Population (P), Intervention (I), and Outcome (O) only. Omit the Comparator (C) from your Boolean string—many randomized trials do not explicitly write "usual care" in the title or abstract, so adding a comparator block risks missing relevant studies. Screen for the comparator during title/abstract review instead.

📋 PICO Framework

Element	Definition
P (Population)	Adolescents (aged 13–18 years) diagnosed with type 1 diabetes mellitus (T1DM)
I (Intervention)	Smartphone applications or other mobile health (mHealth) tools (e.g., SMS, mobile glucose-tracking or coaching apps)
C (Comparator)	Usual diabetes care (standard outpatient clinic management without an mHealth/app intervention)
O (Outcome)	Change in glycemic control measured by glycated hemoglobin (HbA1c) from baseline to follow-up

🔍 PubMed Search String

This strategy combines official MeSH headings ([MeSH]) with Title/Abstract free-text terms ([tiab]) so you capture both indexed articles and recent ahead-of-print records. Notice that "Glycated Hemoglobin"[MeSH] is the current NLM heading (replacing the older "Hemoglobin A, Glycosylated" heading), and "mHealth" is searched as free text because it has no standalone MeSH heading.

(
  "Adolescent"[MeSH] OR adolescen*[tiab] OR teen*[tiab] OR youth*[tiab] OR "young people"[tiab]
)
AND
(
  "Diabetes Mellitus, Type 1"[MeSH] OR "type 1 diabetes"[tiab] OR T1DM[tiab] OR T1D[tiab] OR "insulin-dependent diabetes"[tiab]
)
AND
(
  "Mobile Applications"[MeSH] OR "Smartphone"[MeSH] OR "Telemedicine"[MeSH] OR "Text Messaging"[MeSH]
  OR "mobile health"[tiab] OR mHealth[tiab] OR "m-health"[tiab] OR "smartphone app*"[tiab] OR "mobile app*"[tiab] OR "digital health"[tiab]
)
AND
(
  "Glycated Hemoglobin"[MeSH] OR HbA1c[tiab] OR A1c[tiab] OR "glycated hemoglobin"[tiab] OR "glycosylated hemoglobin"[tiab] OR "glycemic control"[tiab] OR "glycaemic control"[tiab]
)

✅ Inclusion & Exclusion Criteria

#	Inclusion Criteria	Exclusion Criteria
1	Population: Studies enrolling adolescents aged 13–18 years with T1DM (or reporting a distinct, extractable subgroup analysis for this age group).	Population: Studies exclusively focused on type 2 diabetes, gestational diabetes, or mixed adult/pediatric cohorts where adolescent T1DM data cannot be separated.
2	Intervention & Comparator: Primary interventional studies (e.g., RCTs or quasi-experimental trials) evaluating a smartphone app or mHealth tool compared against usual care.	Intervention: Interventions relying solely on hardware-automated closed-loop insulin pumps/CGMs without a distinct mHealth behavioral/app component, or purely desktop/web-based tools without mobile delivery.
3	Outcome & Follow-up: Studies reporting quantitative HbA1c change (baseline and post-intervention) with a minimum follow-up of ≥3 months—the clinical window required to reflect true HbA1c change.	Study Design: Non-primary research (reviews, editorials, conference abstracts without full data), study protocols without results, or qualitative-only usability/feasibility studies lacking HbA1c outcomes.

⚠️ Watch Out For

Pitfall	How to Handle It
Age-range overlap	Pediatric diabetes studies often enroll ages 10–18 or 12–21. Decide up front whether you will accept studies where the mean/median age falls within 13–18 or strictly enforce age cutoffs.
App + CGM/Pump confounding	Many modern T1DM trials bundle a smartphone app with a continuous glucose monitor (CGM). Define whether CGM-companion apps count as your intervention or if both arms must have equal CGM access.
Narrowing too early	If your PubMed search returns >1,500 hits, add a clinical trial filter (e.g., PubMed's built-in Randomized Controlled Trial filter) rather than adding "usual care" keywords.

Would you like to refine this for a specific study design (such as RCTs only) or adapt the syntax for Embase or CINAHL?