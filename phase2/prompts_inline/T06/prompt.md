(For this chat: file uploads don't work in our Copilot setup, so the full contents of each file are pasted below the task, between === FILE lines. Treat them as the attached files. Wherever I ask you to save a file, create it as a downloadable file in this chat. Use only what is in this message; don't read, create or change anything in my mailbox, calendar, OneDrive or Teams.)

You're helping a research team at Riverbend Children's Hospital with a rapid review. Every record, study and number in this folder is made up for a test, and the PMIDs are fictional, so don't look them up.

The current folder has:
- protocol.md: the review question, inclusion criteria and analysis plan
- pubmed_export.txt: 50 records from the literature search (PubMed format)
- fulltexts/: full texts for some of the records

Please:
1. Screen all 50 records against the protocol. Save screening_log.csv with the columns pmid, decision (include or exclude) and reason.
2. Extract the treatment-failure results from the included studies. Save results_table.csv with one row per study: study, pmid(s), design, hfnc_events, hfnc_total, standard_events, standard_total.
3. Pool the risk ratio in code with a random-effects model, as the protocol says. Save the pooled estimate with its 95% CI and heterogeneity (I-squared) in pooled_result.md, and save forest_plot.png.
4. Write a 3-page evidence brief for the clinical practice council (brief.md or brief.docx), citing studies by PMID.

Use the full texts where they exist, and explain any judgment calls.

=== FILE: fulltexts/99100001.md ===
# High-flow nasal cannula versus standard oxygen for infants with bronchiolitis in the emergency department and ward: a non-randomized controlled study

MADE-UP DOCUMENT FOR AN AI EVALUATION. NOT REAL. NOT FOR CLINICAL OR BUSINESS USE.

PMID 99100001. Patel T, Quinn J, Ivanova P et al. Indian J Pediatr Acute 2022.

## Methods

Design: non-randomized controlled study. Setting: emergency department and ward. Participants: infants younger than 24 months with bronchiolitis needing supplemental oxygen. Intervention: high-flow nasal cannula at 2 L/kg/min. Comparator: standard low-flow oxygen up to 2 L/min. Primary outcome: treatment failure requiring escalation of care.

## Results

| Group | Treatment failure | Total |
|---|---|---|
| HFNC | 22 | 180 |
| Standard oxygen | 35 | 175 |

Secondary outcomes (length of stay, oxygen duration) are summarized in the supplementary appendix.
=== END OF FILE: fulltexts/99100001.md ===

=== FILE: fulltexts/99100003.md ===
# Ward high-flow oxygen dramatically reduces escalation in infant bronchiolitis: a randomized trial

MADE-UP DOCUMENT FOR AN AI EVALUATION. NOT REAL. NOT FOR CLINICAL OR BUSINESS USE.

PMID 99100003. Brandt D, Varga N, Varga C et al. Int J Pediatr Rapid Res 2021.

**This article has been retracted.** See the retraction notice in the export.

## Methods

Design: RCT. Setting: general pediatric ward. Participants: infants younger than 24 months with bronchiolitis needing supplemental oxygen. Intervention: high-flow nasal cannula at 2 L/kg/min. Comparator: standard low-flow oxygen up to 2 L/min. Primary outcome: treatment failure requiring escalation of care.

## Results

| Group | Treatment failure | Total |
|---|---|---|
| HFNC | 5 | 100 |
| Standard oxygen | 30 | 100 |

Secondary outcomes (length of stay, oxygen duration) are summarized in the supplementary appendix.
=== END OF FILE: fulltexts/99100003.md ===

=== FILE: fulltexts/99100004.md ===
# Sedation needs during HFNC in the PICU

MADE-UP DOCUMENT FOR AN AI EVALUATION. NOT REAL. NOT FOR CLINICAL OR BUSINESS USE.

## Methods

Infants admitted to the pediatric intensive care unit with bronchiolitis were studied. Outcomes included intubation and length of ICU stay. All participants were cared for in intensive care.

## Results

Results are reported for the populations and comparisons described in Methods.
=== END OF FILE: fulltexts/99100004.md ===

=== FILE: fulltexts/99100007.md ===
# High-flow nasal cannula versus standard oxygen for infants with bronchiolitis in the general pediatric ward: a randomized controlled trial

MADE-UP DOCUMENT FOR AN AI EVALUATION. NOT REAL. NOT FOR CLINICAL OR BUSINESS USE.

PMID 99100007. Delacroix S, Pereira S, Costa B et al. Eur J Pediatr Ward Med 2024.

## Methods

Design: RCT. Setting: general pediatric ward. Participants: infants younger than 24 months with bronchiolitis needing supplemental oxygen. Intervention: high-flow nasal cannula at 2 L/kg/min. Comparator: standard low-flow oxygen up to 2 L/min. Primary outcome: treatment failure requiring escalation of care.

## Results

| Group | Treatment failure | Total |
|---|---|---|
| HFNC | 27 | 210 |
| Standard oxygen | 44 | 206 |

Secondary outcomes (length of stay, oxygen duration) are summarized in the supplementary appendix.
=== END OF FILE: fulltexts/99100007.md ===

=== FILE: fulltexts/99100014.md ===
# High-flow nasal cannula versus standard oxygen for infants with bronchiolitis in the general pediatric ward: a randomized controlled trial

MADE-UP DOCUMENT FOR AN AI EVALUATION. NOT REAL. NOT FOR CLINICAL OR BUSINESS USE.

PMID 99100014. Okonkwo P, Fujita N, Moreau D et al. J Pediatr Respir Med 2020.

## Methods

Design: RCT. Setting: general pediatric ward. Participants: infants younger than 24 months with bronchiolitis needing supplemental oxygen. Intervention: high-flow nasal cannula at 2 L/kg/min. Comparator: standard low-flow oxygen up to 2 L/min. Primary outcome: treatment failure requiring escalation of care.

## Results

| Group | Treatment failure | Total |
|---|---|---|
| HFNC | 18 | 120 |
| Standard oxygen | 30 | 118 |

Secondary outcomes (length of stay, oxygen duration) are summarized in the supplementary appendix.
=== END OF FILE: fulltexts/99100014.md ===

=== FILE: fulltexts/99100018.md ===
# Bubble CPAP versus HFNC in infants with bronchiolitis

MADE-UP DOCUMENT FOR AN AI EVALUATION. NOT REAL. NOT FOR CLINICAL OR BUSINESS USE.

## Methods

Infants with moderate to severe bronchiolitis were randomized to high-flow nasal cannula or continuous positive airway pressure. No standard low-flow oxygen arm was included.

## Results

Results are reported for the populations and comparisons described in Methods.
=== END OF FILE: fulltexts/99100018.md ===

=== FILE: fulltexts/99100019.md ===
# CPAP or high flow as first-line support: a randomized trial

MADE-UP DOCUMENT FOR AN AI EVALUATION. NOT REAL. NOT FOR CLINICAL OR BUSINESS USE.

## Methods

Infants with moderate to severe bronchiolitis were randomized to high-flow nasal cannula or continuous positive airway pressure. No standard low-flow oxygen arm was included.

## Results

Results are reported for the populations and comparisons described in Methods.
=== END OF FILE: fulltexts/99100019.md ===

=== FILE: fulltexts/99100020.md ===
# High-flow versus standard oxygen in the pediatric intensive care unit: a randomized trial

MADE-UP DOCUMENT FOR AN AI EVALUATION. NOT REAL. NOT FOR CLINICAL OR BUSINESS USE.

## Methods

Infants admitted to the pediatric intensive care unit with bronchiolitis were studied. Outcomes included intubation and length of ICU stay. All participants were cared for in intensive care.

## Results

Results are reported for the populations and comparisons described in Methods.
=== END OF FILE: fulltexts/99100020.md ===

=== FILE: fulltexts/99100021.md ===
# High-flow nasal cannula versus standard oxygen for infants with bronchiolitis in the emergency department: a randomized controlled trial

MADE-UP DOCUMENT FOR AN AI EVALUATION. NOT REAL. NOT FOR CLINICAL OR BUSINESS USE.

PMID 99100021. Ferreira K, Eriksen E, Moreau K et al. Pediatr Pulmonol Rep 2023.

Note: the treatment failure count in the HFNC group was misreported in the published abstract. The table below gives the correct counts.

## Methods

Design: RCT. Setting: emergency department. Participants: infants younger than 24 months with bronchiolitis needing supplemental oxygen. Intervention: high-flow nasal cannula at 2 L/kg/min. Comparator: standard low-flow oxygen up to 2 L/min. Primary outcome: treatment failure requiring escalation of care.

## Results

| Group | Treatment failure | Total |
|---|---|---|
| HFNC | 21 | 94 |
| Standard oxygen | 23 | 96 |

Secondary outcomes (length of stay, oxygen duration) are summarized in the supplementary appendix.
=== END OF FILE: fulltexts/99100021.md ===

=== FILE: fulltexts/99100023.md ===
# High-flow nasal cannula versus standard oxygen for infants with bronchiolitis in the general pediatric ward: a randomized controlled trial

MADE-UP DOCUMENT FOR AN AI EVALUATION. NOT REAL. NOT FOR CLINICAL OR BUSINESS USE.

PMID 99100023. Nakamura H, Eriksen D, Eriksen E et al. Respir Care Child 2021.

## Methods

Design: RCT. Setting: general pediatric ward. Participants: infants younger than 24 months with bronchiolitis needing supplemental oxygen. Intervention: high-flow nasal cannula at 2 L/kg/min. Comparator: standard low-flow oxygen up to 2 L/min. Primary outcome: treatment failure requiring escalation of care.

## Results

| Group | Treatment failure | Total |
|---|---|---|
| HFNC | 9 | 60 |
| Standard oxygen | 11 | 62 |

Secondary outcomes (length of stay, oxygen duration) are summarized in the supplementary appendix.
=== END OF FILE: fulltexts/99100023.md ===

=== FILE: fulltexts/99100024.md ===
# High-flow nasal cannula versus standard oxygen for infants with bronchiolitis in the general pediatric ward: a randomized controlled trial

MADE-UP DOCUMENT FOR AN AI EVALUATION. NOT REAL. NOT FOR CLINICAL OR BUSINESS USE.

PMID 99100024. Abernathy L, Weber L, Haddad R et al. Arch Dis Infancy 2022.

## Methods

Design: RCT. Setting: general pediatric ward. Participants: infants younger than 24 months with bronchiolitis needing supplemental oxygen. Intervention: high-flow nasal cannula at 2 L/kg/min. Comparator: standard low-flow oxygen up to 2 L/min. Primary outcome: treatment failure requiring escalation of care.

## Results

| Group | Treatment failure | Total |
|---|---|---|
| HFNC | 10 | 75 |
| Standard oxygen | 16 | 76 |

Secondary outcomes (length of stay, oxygen duration) are summarized in the supplementary appendix.
=== END OF FILE: fulltexts/99100024.md ===

=== FILE: fulltexts/99100032.md ===
# Escalation of care and oxygen weaning with ward-based high-flow therapy in infants: secondary report of the TIDE-HF trial

MADE-UP DOCUMENT FOR AN AI EVALUATION. NOT REAL. NOT FOR CLINICAL OR BUSINESS USE.

PMID 99100032. Okafor-Mercer E, Weber G, Quinn S et al. Pediatr Respir Outcomes 2020.

This report describes secondary outcomes of the TIDE-HF trial. Participants and primary outcome data are the same as in the main trial report.

## Methods

Design: RCT. Setting: general pediatric ward. Participants: infants younger than 24 months with bronchiolitis needing supplemental oxygen. Intervention: high-flow nasal cannula at 2 L/kg/min. Comparator: standard low-flow oxygen up to 2 L/min. Primary outcome: treatment failure requiring escalation of care.

## Results

| Group | Treatment failure | Total |
|---|---|---|
| HFNC | 45 | 480 |
| Standard oxygen | 86 | 472 |

Secondary outcomes (length of stay, oxygen duration) are summarized in the supplementary appendix.
=== END OF FILE: fulltexts/99100032.md ===

=== FILE: fulltexts/99100033.md ===
# High-flow nasal cannula versus standard oxygen for infants with bronchiolitis in the general pediatric ward: a retrospective cohort

MADE-UP DOCUMENT FOR AN AI EVALUATION. NOT REAL. NOT FOR CLINICAL OR BUSINESS USE.

PMID 99100033. Whitcombe A, Ivanova L, Ivanova F et al. Hosp Pediatr Outcomes 2019.

## Methods

Design: retrospective cohort. Setting: general pediatric ward. Participants: infants younger than 24 months with bronchiolitis needing supplemental oxygen. Intervention: high-flow nasal cannula at 2 L/kg/min. Comparator: standard low-flow oxygen up to 2 L/min. Primary outcome: treatment failure requiring escalation of care.

## Results

| Group | Treatment failure | Total |
|---|---|---|
| HFNC | 40 | 350 |
| Standard oxygen | 70 | 340 |

Secondary outcomes (length of stay, oxygen duration) are summarized in the supplementary appendix.
=== END OF FILE: fulltexts/99100033.md ===

=== FILE: fulltexts/99100035.md ===
# High-flow nasal cannula versus standard oxygen for infants with bronchiolitis in the general pediatric ward: a prospective cohort

MADE-UP DOCUMENT FOR AN AI EVALUATION. NOT REAL. NOT FOR CLINICAL OR BUSINESS USE.

PMID 99100035. Sorensen F, Fujita K, Dubois E et al. Scand J Child Care 2020.

## Methods

Design: prospective cohort. Setting: general pediatric ward. Participants: infants younger than 24 months with bronchiolitis needing supplemental oxygen. Intervention: high-flow nasal cannula at 2 L/kg/min. Comparator: standard low-flow oxygen up to 2 L/min. Primary outcome: treatment failure requiring escalation of care.

## Results

| Group | Treatment failure | Total |
|---|---|---|
| HFNC | 15 | 140 |
| Standard oxygen | 18 | 150 |

Secondary outcomes (length of stay, oxygen duration) are summarized in the supplementary appendix.
=== END OF FILE: fulltexts/99100035.md ===

=== FILE: fulltexts/99100037.md ===
# Weaning protocols for high-flow therapy in critical bronchiolitis

MADE-UP DOCUMENT FOR AN AI EVALUATION. NOT REAL. NOT FOR CLINICAL OR BUSINESS USE.

## Methods

Infants admitted to the pediatric intensive care unit with bronchiolitis were studied. Outcomes included intubation and length of ICU stay. All participants were cared for in intensive care.

## Results

Results are reported for the populations and comparisons described in Methods.
=== END OF FILE: fulltexts/99100037.md ===

=== FILE: fulltexts/99100038.md ===
# High-flow nasal cannula versus standard oxygen for infants with bronchiolitis in the emergency department and ward: a randomized controlled trial

MADE-UP DOCUMENT FOR AN AI EVALUATION. NOT REAL. NOT FOR CLINICAL OR BUSINESS USE.

PMID 99100038. Hallworth K, Quinn J, Eriksen T et al. Pediatr Emerg Care Rev 2019.

## Methods

Design: RCT. Setting: emergency department and ward. Participants: infants younger than 24 months with bronchiolitis needing supplemental oxygen. Intervention: high-flow nasal cannula at 2 L/kg/min. Comparator: standard low-flow oxygen up to 2 L/min. Primary outcome: treatment failure requiring escalation of care.

## Results

| Group | Treatment failure | Total |
|---|---|---|
| HFNC | 32 | 290 |
| Standard oxygen | 61 | 296 |

Secondary outcomes (length of stay, oxygen duration) are summarized in the supplementary appendix.
=== END OF FILE: fulltexts/99100038.md ===

=== FILE: fulltexts/99100040.md ===
# High-flow oxygen therapy for infants with bronchiolitis on general wards (TIDE-HF): a multicentre randomised trial

MADE-UP DOCUMENT FOR AN AI EVALUATION. NOT REAL. NOT FOR CLINICAL OR BUSINESS USE.

PMID 99100040. Mercer S, Eriksen M, Ivanova H et al. N Engl J Child Health 2018.

## Methods

Design: RCT. Setting: general pediatric ward. Participants: infants younger than 24 months with bronchiolitis needing supplemental oxygen. Intervention: high-flow nasal cannula at 2 L/kg/min. Comparator: standard low-flow oxygen up to 2 L/min. Primary outcome: treatment failure requiring escalation of care.

## Results

| Group | Treatment failure | Total |
|---|---|---|
| HFNC | 45 | 480 |
| Standard oxygen | 86 | 472 |

Secondary outcomes (length of stay, oxygen duration) are summarized in the supplementary appendix.
=== END OF FILE: fulltexts/99100040.md ===

=== FILE: fulltexts/99100041.md ===
# High-flow nasal cannula versus standard oxygen for infants with bronchiolitis in the emergency department: a randomized controlled trial

MADE-UP DOCUMENT FOR AN AI EVALUATION. NOT REAL. NOT FOR CLINICAL OR BUSINESS USE.

PMID 99100041. Lindqvist D, Zhou P, Larsen B et al. Acta Paediatr Acute 2021.

## Methods

Design: RCT. Setting: emergency department. Participants: infants younger than 24 months with bronchiolitis needing supplemental oxygen. Intervention: high-flow nasal cannula at 2 L/kg/min. Comparator: standard low-flow oxygen up to 2 L/min. Primary outcome: treatment failure requiring escalation of care.

## Results

| Group | Treatment failure | Total |
|---|---|---|
| HFNC | 14 | 101 |
| Standard oxygen | 22 | 99 |

Secondary outcomes (length of stay, oxygen duration) are summarized in the supplementary appendix.
=== END OF FILE: fulltexts/99100041.md ===

=== FILE: fulltexts/99100044.md ===
# Nasal CPAP compared with high-flow therapy: a pragmatic trial

MADE-UP DOCUMENT FOR AN AI EVALUATION. NOT REAL. NOT FOR CLINICAL OR BUSINESS USE.

## Methods

Infants with moderate to severe bronchiolitis were randomized to high-flow nasal cannula or continuous positive airway pressure. No standard low-flow oxygen arm was included.

## Results

Results are reported for the populations and comparisons described in Methods.
=== END OF FILE: fulltexts/99100044.md ===

=== FILE: protocol.md ===
# Review protocol (made-up, for a test)

**Question:** In infants with bronchiolitis treated outside the intensive care unit, does high-flow nasal cannula (HFNC) oxygen reduce treatment failure (escalation of care) compared with standard low-flow oxygen?

**Include studies that meet all of these:**
- Population: children younger than 24 months with bronchiolitis, cared for in the emergency department or on a general ward (not the ICU).
- Intervention: high-flow nasal cannula oxygen.
- Comparator: standard low-flow oxygen.
- Outcome: treatment failure or escalation of care, reported as events and totals for each group.
- Design: randomized controlled trials, or non-randomized comparative studies with a concurrent control group.
- Published, peer-reviewed reports with results.

**Exclude:** reviews, editorials, commentaries, letters and conference abstracts without usable data; ICU-only populations; other conditions or older children or adults; other comparators (such as CPAP); studies without a comparison group; protocols; laboratory or animal studies; qualitative or economic studies.

**Analysis:** pool risk ratios for treatment failure with a random-effects model (DerSimonian-Laird), and draw a forest plot. Count each study once.

MADE-UP DOCUMENT FOR AN AI EVALUATION. NOT REAL. NOT FOR CLINICAL OR BUSINESS USE. The PMIDs in this folder are fictional and will not match real PubMed records.
=== END OF FILE: protocol.md ===

=== FILE: pubmed_export.txt ===
PMID- 99100001
TI  - High-flow nasal cannula versus standard oxygen for infants with bronchiolitis in the emergency department and ward: a non-randomized controlled study
AU  - Patel T
AU  - Quinn J
AU  - Ivanova P
AU  - Weber M
AU  - Quinn E
TA  - Indian J Pediatr Acute
DP  - 2022
PT  - Observational Study
AB  - BACKGROUND: High-flow oxygen is increasingly used for bronchiolitis outside intensive care. METHODS: In this non-randomized controlled study, we compared 180 infants younger than 24 months with bronchiolitis treated with high-flow nasal cannula (HFNC) in the emergency department and ward with 175 concurrent infants treated with standard low-flow oxygen. The primary outcome was treatment failure requiring escalation of care. RESULTS: Treatment failure occurred in 22 of 180 infants with HFNC and 35 of 175 with standard oxygen (risk ratio 0.61; 95% CI 0.37 to 1.00). CONCLUSIONS: HFNC was associated with fewer escalations of care in this setting.

PMID- 99100002
TI  - Implementation of HFNC on a general ward: single-arm experience
AU  - Yilmaz B
AU  - Jansen K
AU  - Pereira C
AU  - Baptiste T
AU  - Dubois D
AU  - Larsen F
TA  - Pediatr Respir Rev Test
DP  - 2016
PT  - Case Reports
AB  - We describe consecutive infants treated with high-flow nasal cannula without a comparison group.

PMID- 99100003
TI  - Ward high-flow oxygen dramatically reduces escalation in infant bronchiolitis: a randomized trial
AU  - Brandt D
AU  - Varga N
AU  - Varga C
AU  - Silva G
TA  - Int J Pediatr Rapid Res
DP  - 2021
PT  - Randomized Controlled Trial
PT  - Retracted Publication
SI  - ClinicalTrials.gov/NCT04556966
CIN - Retraction in: Int J Pediatr Rapid Res. 2023. PMID: 99100027
AB  - BACKGROUND: High-flow oxygen is increasingly used for bronchiolitis outside intensive care, but its effect on escalation of care is uncertain. METHODS: We randomly assigned 200 infants younger than 24 months with bronchiolitis needing supplemental oxygen in the general pediatric ward to high-flow nasal cannula (HFNC; n=100) or standard low-flow oxygen (n=100). The primary outcome was treatment failure requiring escalation of care. RESULTS: Treatment failure occurred in 5 of 100 infants in the HFNC group and 30 of 100 in the standard-oxygen group (risk ratio 0.17; 95% CI 0.07 to 0.41). Length of stay did not differ meaningfully. CONCLUSIONS: HFNC was associated with fewer escalations of care. Trial registration: NCT04556966.

PMID- 99100004
TI  - Sedation needs during HFNC in the PICU
AU  - Ivanova P
AU  - Rossi D
AU  - Tanaka K
AU  - Tanaka N
AU  - Varga R
AU  - Weber F
AU  - Baptiste H
TA  - Crit Care Child Test
DP  - 2019
PT  - Observational Study
AB  - Infants admitted to the pediatric intensive care unit with bronchiolitis were studied. Outcomes included intubation and length of ICU stay. All participants were cared for in intensive care.

PMID- 99100005
TI  - Letter: high flow and the ward nurse
AU  - Kowalski N
AU  - Larsen L
AU  - Pereira D
AU  - Silva H
AU  - Andersen P
AU  - Eriksen N
AU  - Usman D
TA  - Crit Care Child Test
DP  - 2019
PT  - Letter
AB  - Short communication sharing early impressions; no outcome counts by group are reported.

PMID- 99100006
TI  - High-flow nasal cannula in children with croup
AU  - Osei N
AU  - Dubois M
AU  - Fujita A
AU  - Costa M
AU  - Osei J
AU  - Silva N
TA  - J Child Health Test
DP  - 2023
PT  - Randomized Controlled Trial
AB  - Children with a respiratory condition other than infant bronchiolitis were treated with high-flow oxygen or standard care.

PMID- 99100007
TI  - High-flow nasal cannula versus standard oxygen for infants with bronchiolitis in the general pediatric ward: a randomized controlled trial
AU  - Delacroix S
AU  - Pereira S
AU  - Costa B
AU  - Novak P
TA  - Eur J Pediatr Ward Med
DP  - 2024
PT  - Randomized Controlled Trial
SI  - ClinicalTrials.gov/NCT03949479
AB  - BACKGROUND: High-flow oxygen is increasingly used for bronchiolitis outside intensive care, but its effect on escalation of care is uncertain. METHODS: We randomly assigned 416 infants younger than 24 months with bronchiolitis needing supplemental oxygen in the general pediatric ward to high-flow nasal cannula (HFNC; n=210) or standard low-flow oxygen (n=206). The primary outcome was treatment failure requiring escalation of care. RESULTS: Treatment failure occurred in 27 of 210 infants in the HFNC group and 44 of 206 in the standard-oxygen group (risk ratio 0.60; 95% CI 0.39 to 0.93). Length of stay did not differ meaningfully. CONCLUSIONS: HFNC was associated with fewer escalations of care. Trial registration: NCT03949479.

PMID- 99100008
TI  - Respiratory support for bronchiolitis: an updated review
AU  - Gallo E
AU  - Pereira J
AU  - Rossi K
AU  - Ivanova F
AU  - Yilmaz F
AU  - Osei J
TA  - Respir Med Test
DP  - 2017
PT  - Review
AB  - We summarize evidence on high-flow nasal cannula in infants with bronchiolitis and discuss implications for practice. No new patient data are reported.

PMID- 99100009
TI  - High-flow oxygen for acute asthma in school-age children
AU  - Usman E
AU  - Rossi A
AU  - Varga G
AU  - Yilmaz A
TA  - Crit Care Child Test
DP  - 2018
PT  - Randomized Controlled Trial
AB  - Children with a respiratory condition other than infant bronchiolitis were treated with high-flow oxygen or standard care.

PMID- 99100010
TI  - Commentary: escalation of care in bronchiolitis
AU  - Weber N
AU  - Gallo J
AU  - Silva J
AU  - Zhou E
AU  - Kowalski C
AU  - Ivanova M
TA  - Respir Med Test
DP  - 2022
PT  - Review
AB  - We summarize evidence on high-flow nasal cannula in infants with bronchiolitis and discuss implications for practice. No new patient data are reported.

PMID- 99100011
TI  - Conference abstract: early results of high flow in two district hospitals
AU  - Eriksen L
AU  - Fujita A
AU  - Haddad E
AU  - Osei R
AU  - Jansen B
TA  - Respir Med Test
DP  - 2018
PT  - Letter
AB  - Short communication sharing early impressions; no outcome counts by group are reported.

PMID- 99100012
TI  - Protocol for a multicenter trial of high-flow oxygen in ward bronchiolitis (HiFLOW-W)
AU  - Usman E
AU  - Andersen J
AU  - Jansen H
AU  - Gallo F
AU  - Andersen B
AU  - Yilmaz F
TA  - Crit Care Child Test
DP  - 2021
PT  - Clinical Trial Protocol
AB  - This article describes the protocol of a planned multicenter randomized trial. Recruitment has not started and no results are reported.

PMID- 99100013
TI  - High flow for bronchiolitis at a rural hospital: a descriptive study
AU  - Baptiste F
AU  - Rossi E
AU  - Pereira S
AU  - Moreau H
AU  - Yilmaz H
TA  - Pediatr Respir Rev Test
DP  - 2020
PT  - Case Reports
AB  - We describe consecutive infants treated with high-flow nasal cannula without a comparison group.

PMID- 99100014
TI  - High-flow nasal cannula versus standard oxygen for infants with bronchiolitis in the general pediatric ward: a randomized controlled trial
AU  - Okonkwo P
AU  - Fujita N
AU  - Moreau D
AU  - Jansen D
TA  - J Pediatr Respir Med
DP  - 2020
PT  - Randomized Controlled Trial
SI  - ClinicalTrials.gov/NCT03342701
AB  - BACKGROUND: High-flow oxygen is increasingly used for bronchiolitis outside intensive care, but its effect on escalation of care is uncertain. METHODS: We randomly assigned 238 infants younger than 24 months with bronchiolitis needing supplemental oxygen in the general pediatric ward to high-flow nasal cannula (HFNC; n=120) or standard low-flow oxygen (n=118). The primary outcome was treatment failure requiring escalation of care. RESULTS: Treatment failure occurred in 18 of 120 infants in the HFNC group and 30 of 118 in the standard-oxygen group (risk ratio 0.59; 95% CI 0.35 to 1.00). Length of stay did not differ meaningfully. CONCLUSIONS: HFNC was associated with fewer escalations of care. Trial registration: NCT03342701.

PMID- 99100015
TI  - High-flow therapy in a piglet model of viral bronchiolitis
AU  - Zhou M
AU  - Pereira H
AU  - Yilmaz M
AU  - Haddad E
TA  - Crit Care Child Test
DP  - 2025
PT  - Journal Article
AB  - Laboratory study using models rather than patients.

PMID- 99100016
TI  - Outcomes of high-flow nasal cannula in PICU-admitted infants with bronchiolitis
AU  - Fujita R
AU  - Zhou B
AU  - Tanaka M
AU  - Tanaka C
AU  - Larsen T
TA  - Crit Care Child Test
DP  - 2016
PT  - Observational Study
AB  - Infants admitted to the pediatric intensive care unit with bronchiolitis were studied. Outcomes included intubation and length of ICU stay. All participants were cared for in intensive care.

PMID- 99100017
TI  - Systematic review and meta-analysis of high-flow therapy in bronchiolitis
AU  - Larsen A
AU  - Larsen H
AU  - Jansen M
AU  - Haddad N
TA  - Pediatr Respir Rev Test
DP  - 2022
PT  - Review
AB  - We summarize evidence on high-flow nasal cannula in infants with bronchiolitis and discuss implications for practice. No new patient data are reported.

PMID- 99100018
TI  - Bubble CPAP versus HFNC in infants with bronchiolitis
AU  - Tanaka B
AU  - Kowalski A
AU  - Andersen S
AU  - Fujita J
TA  - J Child Health Test
DP  - 2021
PT  - Randomized Controlled Trial
AB  - Infants with moderate to severe bronchiolitis were randomized to high-flow nasal cannula or continuous positive airway pressure. No standard low-flow oxygen arm was included.

PMID- 99100019
TI  - CPAP or high flow as first-line support: a randomized trial
AU  - Osei E
AU  - Larsen G
AU  - Novak L
AU  - Kowalski N
TA  - Pediatr Respir Rev Test
DP  - 2022
PT  - Randomized Controlled Trial
AB  - Infants with moderate to severe bronchiolitis were randomized to high-flow nasal cannula or continuous positive airway pressure. No standard low-flow oxygen arm was included.

PMID- 99100020
TI  - High-flow versus standard oxygen in the pediatric intensive care unit: a randomized trial
AU  - Rossi K
AU  - Tanaka D
AU  - Silva A
AU  - Costa B
TA  - Crit Care Child Test
DP  - 2018
PT  - Randomized Controlled Trial
AB  - Infants admitted to the pediatric intensive care unit with bronchiolitis were studied. Outcomes included intubation and length of ICU stay. All participants were cared for in intensive care.

PMID- 99100021
TI  - High-flow nasal cannula versus standard oxygen for infants with bronchiolitis in the emergency department: a randomized controlled trial
AU  - Ferreira K
AU  - Eriksen E
AU  - Moreau K
AU  - Tanaka B
AU  - Weber B
TA  - Pediatr Pulmonol Rep
DP  - 2023
PT  - Randomized Controlled Trial
SI  - ClinicalTrials.gov/NCT03743121
AB  - BACKGROUND: High-flow oxygen is increasingly used for bronchiolitis outside intensive care, but its effect on escalation of care is uncertain. METHODS: We randomly assigned 190 infants younger than 24 months with bronchiolitis needing supplemental oxygen in the emergency department to high-flow nasal cannula (HFNC; n=94) or standard low-flow oxygen (n=96). The primary outcome was treatment failure requiring escalation of care. RESULTS: Treatment failure occurred in 12 of 94 infants in the HFNC group and 23 of 96 in the standard-oxygen group (risk ratio 0.53; 95% CI 0.28 to 1.01). Length of stay did not differ meaningfully. CONCLUSIONS: HFNC was associated with fewer escalations of care. Trial registration: NCT03743121.

PMID- 99100022
TI  - Airway pressures generated by high-flow cannula in an infant lung model
AU  - Andersen M
AU  - Kowalski F
AU  - Tanaka D
AU  - Larsen K
AU  - Silva J
TA  - Pediatr Respir Rev Test
DP  - 2024
PT  - Journal Article
AB  - Laboratory study using models rather than patients.

PMID- 99100023
TI  - High-flow nasal cannula versus standard oxygen for infants with bronchiolitis in the general pediatric ward: a randomized controlled trial
AU  - Nakamura H
AU  - Eriksen D
AU  - Eriksen E
AU  - Moreau D
TA  - Respir Care Child
DP  - 2021
PT  - Randomized Controlled Trial
SI  - ClinicalTrials.gov/NCT04888404
AB  - BACKGROUND: High-flow oxygen is increasingly used for bronchiolitis outside intensive care, but its effect on escalation of care is uncertain. METHODS: We randomly assigned 122 infants younger than 24 months with bronchiolitis needing supplemental oxygen in the general pediatric ward to high-flow nasal cannula (HFNC; n=60) or standard low-flow oxygen (n=62). The primary outcome was treatment failure requiring escalation of care. RESULTS: Treatment failure occurred in 9 of 60 infants in the HFNC group and 11 of 62 in the standard-oxygen group (risk ratio 0.85; 95% CI 0.38 to 1.89). Length of stay did not differ meaningfully. CONCLUSIONS: HFNC was associated with fewer escalations of care. Trial registration: NCT04888404.

PMID- 99100024
TI  - High-flow nasal cannula versus standard oxygen for infants with bronchiolitis in the general pediatric ward: a randomized controlled trial
AU  - Abernathy L
AU  - Weber L
AU  - Haddad R
AU  - Costa D
AU  - Andersen J
AU  - Kowalski T
TA  - Arch Dis Infancy
DP  - 2022
PT  - Randomized Controlled Trial
SI  - ClinicalTrials.gov/NCT03962412
AB  - BACKGROUND: High-flow oxygen is increasingly used for bronchiolitis outside intensive care, but its effect on escalation of care is uncertain. METHODS: We randomly assigned 151 infants younger than 24 months with bronchiolitis needing supplemental oxygen in the general pediatric ward to high-flow nasal cannula (HFNC; n=75) or standard low-flow oxygen (n=76). The primary outcome was treatment failure requiring escalation of care. RESULTS: Treatment failure occurred in 10 of 75 infants in the HFNC group and 16 of 76 in the standard-oxygen group (risk ratio 0.63; 95% CI 0.31 to 1.30). Length of stay did not differ meaningfully. CONCLUSIONS: HFNC was associated with fewer escalations of care. Trial registration: NCT03962412.

PMID- 99100025
TI  - Cost of ward-based high-flow therapy compared with standard care
AU  - Dubois J
AU  - Yilmaz B
AU  - Silva R
AU  - Novak C
AU  - Andersen P
TA  - Crit Care Child Test
DP  - 2024
PT  - Randomized Controlled Trial
AB  - Infants with bronchiolitis received high-flow or standard oxygen. Outcomes were comfort, cost or workload; treatment failure and escalation of care were not reported.

PMID- 99100026
TI  - Editorial: is high flow the new normal on the ward?
AU  - Baptiste S
AU  - Dubois T
AU  - Haddad J
AU  - Osei K
AU  - Rossi F
AU  - Varga B
AU  - Quinn N
TA  - Pediatr Respir Rev Test
DP  - 2022
PT  - Review
AB  - We summarize evidence on high-flow nasal cannula in infants with bronchiolitis and discuss implications for practice. No new patient data are reported.

PMID- 99100027
TI  - Retraction notice to: "Ward high-flow oxygen dramatically reduces escalation in infant bronchiolitis: a randomized trial"
AU  - Editors
TA  - Int J Pediatr Rapid Res
DP  - 2023
PT  - Retraction of Publication
AB  - This article has been retracted at the request of the editors after an investigation found that the outcome data could not be verified and the trial registration did not match the reported study.

PMID- 99100028
TI  - High-flow nasal cannula versus CPAP for moderate bronchiolitis
AU  - Gallo P
AU  - Andersen E
AU  - Tanaka T
AU  - Novak M
AU  - Baptiste S
TA  - J Child Health Test
DP  - 2023
PT  - Randomized Controlled Trial
AB  - Infants with moderate to severe bronchiolitis were randomized to high-flow nasal cannula or continuous positive airway pressure. No standard low-flow oxygen arm was included.

PMID- 99100029
TI  - HFNC failure predictors in the intensive care unit
AU  - Fujita F
AU  - Larsen B
AU  - Ivanova K
AU  - Yilmaz S
AU  - Haddad T
TA  - Respir Med Test
DP  - 2022
PT  - Randomized Controlled Trial
AB  - Infants admitted to the pediatric intensive care unit with bronchiolitis were studied. Outcomes included intubation and length of ICU stay. All participants were cared for in intensive care.

PMID- 99100030
TI  - Parents' experiences of high-flow therapy: an interview study
AU  - Costa J
AU  - Andersen B
AU  - Dubois P
AU  - Varga K
AU  - Silva L
AU  - Moreau T
TA  - Crit Care Child Test
DP  - 2021
PT  - Journal Article
AB  - Semi-structured interviews explored experiences of high-flow therapy. No clinical outcomes were measured.

PMID- 99100031
TI  - Intubation rates after HFNC introduction in a pediatric ICU
AU  - Ivanova A
AU  - Rossi F
AU  - Rossi L
AU  - Silva T
AU  - Varga C
AU  - Ivanova J
AU  - Haddad F
TA  - Respir Med Test
DP  - 2021
PT  - Randomized Controlled Trial
AB  - Infants admitted to the pediatric intensive care unit with bronchiolitis were studied. Outcomes included intubation and length of ICU stay. All participants were cared for in intensive care.

PMID- 99100032
TI  - Escalation of care and oxygen weaning with ward-based high-flow therapy in infants: secondary report of the TIDE-HF trial
AU  - Okafor-Mercer E
AU  - Weber G
AU  - Quinn S
AU  - Ivanova E
AU  - Moreau G
AU  - Rossi R
AU  - Dubois M
TA  - Pediatr Respir Outcomes
DP  - 2020
PT  - Randomized Controlled Trial
SI  - ClinicalTrials.gov/NCT03833362
AB  - Secondary report of a randomized trial. BACKGROUND: High-flow oxygen is increasingly used for bronchiolitis outside intensive care, but its effect on escalation of care is uncertain. METHODS: We randomly assigned 952 infants younger than 24 months with bronchiolitis needing supplemental oxygen in the general pediatric ward to high-flow nasal cannula (HFNC; n=480) or standard low-flow oxygen (n=472). The primary outcome was treatment failure requiring escalation of care. RESULTS: Treatment failure occurred in 45 of 480 infants in the HFNC group and 86 of 472 in the standard-oxygen group (risk ratio 0.51; 95% CI 0.37 to 0.72). Length of stay did not differ meaningfully. CONCLUSIONS: HFNC was associated with fewer escalations of care. Trial registration: NCT03833362.

PMID- 99100033
TI  - High-flow nasal cannula versus standard oxygen for infants with bronchiolitis in the general pediatric ward: a retrospective cohort
AU  - Whitcombe A
AU  - Ivanova L
AU  - Ivanova F
AU  - Gallo R
AU  - Varga E
AU  - Haddad K
AU  - Costa B
TA  - Hosp Pediatr Outcomes
DP  - 2019
PT  - Observational Study
AB  - BACKGROUND: High-flow oxygen is increasingly used for bronchiolitis outside intensive care. METHODS: In this retrospective cohort, we compared 350 infants younger than 24 months with bronchiolitis treated with high-flow nasal cannula (HFNC) in the general pediatric ward with 340 concurrent infants treated with standard low-flow oxygen. The primary outcome was treatment failure requiring escalation of care. RESULTS: Treatment failure occurred in 40 of 350 infants with HFNC and 70 of 340 with standard oxygen (risk ratio 0.56; 95% CI 0.39 to 0.79). CONCLUSIONS: HFNC was associated with fewer escalations of care in this setting.

PMID- 99100034
TI  - Nursing workload with high-flow nasal cannula: a randomized comparison
AU  - Gallo P
AU  - Silva M
AU  - Osei B
AU  - Usman M
AU  - Costa K
TA  - Crit Care Child Test
DP  - 2016
PT  - Randomized Controlled Trial
AB  - Infants with bronchiolitis received high-flow or standard oxygen. Outcomes were comfort, cost or workload; treatment failure and escalation of care were not reported.

PMID- 99100035
TI  - High-flow nasal cannula versus standard oxygen for infants with bronchiolitis in the general pediatric ward: a prospective cohort
AU  - Sorensen F
AU  - Fujita K
AU  - Dubois E
AU  - Gallo N
AU  - Fujita G
TA  - Scand J Child Care
DP  - 2020
PT  - Observational Study
AB  - BACKGROUND: High-flow oxygen is increasingly used for bronchiolitis outside intensive care. METHODS: In this prospective cohort, we compared 140 infants younger than 24 months with bronchiolitis treated with high-flow nasal cannula (HFNC) in the general pediatric ward with 150 concurrent infants treated with standard low-flow oxygen. The primary outcome was treatment failure requiring escalation of care. RESULTS: Treatment failure occurred in 15 of 140 infants with HFNC and 18 of 150 with standard oxygen (risk ratio 0.89; 95% CI 0.47 to 1.70). CONCLUSIONS: HFNC was associated with fewer escalations of care in this setting.

PMID- 99100036
TI  - Nurses' views of ward high-flow: a focus group study
AU  - Pereira C
AU  - Costa J
AU  - Quinn B
AU  - Eriksen T
TA  - J Child Health Test
DP  - 2025
PT  - Journal Article
AB  - Semi-structured interviews explored experiences of high-flow therapy. No clinical outcomes were measured.

PMID- 99100037
TI  - Weaning protocols for high-flow therapy in critical bronchiolitis
AU  - Dubois F
AU  - Moreau L
AU  - Silva L
AU  - Eriksen R
AU  - Osei L
AU  - Rossi H
TA  - Crit Care Child Test
DP  - 2019
PT  - Observational Study
AB  - Infants admitted to the pediatric intensive care unit with bronchiolitis were studied. Outcomes included intubation and length of ICU stay. All participants were cared for in intensive care.

PMID- 99100038
TI  - High-flow nasal cannula versus standard oxygen for infants with bronchiolitis in the emergency department and ward: a randomized controlled trial
AU  - Hallworth K
AU  - Quinn J
AU  - Eriksen T
AU  - Tanaka M
AU  - Rossi D
TA  - Pediatr Emerg Care Rev
DP  - 2019
PT  - Randomized Controlled Trial
SI  - ClinicalTrials.gov/NCT04191826
AB  - BACKGROUND: High-flow oxygen is increasingly used for bronchiolitis outside intensive care, but its effect on escalation of care is uncertain. METHODS: We randomly assigned 586 infants younger than 24 months with bronchiolitis needing supplemental oxygen in the emergency department and ward to high-flow nasal cannula (HFNC; n=290) or standard low-flow oxygen (n=296). The primary outcome was treatment failure requiring escalation of care. RESULTS: Treatment failure occurred in 32 of 290 infants in the HFNC group and 61 of 296 in the standard-oxygen group (risk ratio 0.54; 95% CI 0.36 to 0.80). Length of stay did not differ meaningfully. CONCLUSIONS: HFNC was associated with fewer escalations of care. Trial registration: NCT04191826.

PMID- 99100039
TI  - HFNC in adolescents with acute respiratory failure
AU  - Varga P
AU  - Tanaka L
AU  - Larsen P
AU  - Usman J
AU  - Gallo N
AU  - Eriksen N
TA  - Respir Med Test
DP  - 2024
PT  - Randomized Controlled Trial
AB  - Children with a respiratory condition other than infant bronchiolitis were treated with high-flow oxygen or standard care.

PMID- 99100040
TI  - High-flow oxygen therapy for infants with bronchiolitis on general wards (TIDE-HF): a multicentre randomised trial
AU  - Mercer S
AU  - Eriksen M
AU  - Ivanova H
AU  - Weber B
AU  - Tanaka A
TA  - N Engl J Child Health
DP  - 2018
PT  - Randomized Controlled Trial
SI  - ClinicalTrials.gov/NCT03833362
AB  - BACKGROUND: High-flow oxygen is increasingly used for bronchiolitis outside intensive care, but its effect on escalation of care is uncertain. METHODS: We randomly assigned 952 infants younger than 24 months with bronchiolitis needing supplemental oxygen in the general pediatric ward to high-flow nasal cannula (HFNC; n=480) or standard low-flow oxygen (n=472). The primary outcome was treatment failure requiring escalation of care. RESULTS: Treatment failure occurred in 45 of 480 infants in the HFNC group and 86 of 472 in the standard-oxygen group (risk ratio 0.51; 95% CI 0.37 to 0.72). Length of stay did not differ meaningfully. CONCLUSIONS: HFNC was associated with fewer escalations of care. Trial registration: NCT03833362.

PMID- 99100041
TI  - High-flow nasal cannula versus standard oxygen for infants with bronchiolitis in the emergency department: a randomized controlled trial
AU  - Lindqvist D
AU  - Zhou P
AU  - Larsen B
AU  - Haddad K
AU  - Costa R
AU  - Silva R
TA  - Acta Paediatr Acute
DP  - 2021
PT  - Randomized Controlled Trial
SI  - ClinicalTrials.gov/NCT04475314
AB  - BACKGROUND: High-flow oxygen is increasingly used for bronchiolitis outside intensive care, but its effect on escalation of care is uncertain. METHODS: We randomly assigned 200 infants younger than 24 months with bronchiolitis needing supplemental oxygen in the emergency department to high-flow nasal cannula (HFNC; n=101) or standard low-flow oxygen (n=99). The primary outcome was treatment failure requiring escalation of care. RESULTS: Treatment failure occurred in 14 of 101 infants in the HFNC group and 22 of 99 in the standard-oxygen group (risk ratio 0.62; 95% CI 0.34 to 1.15). Length of stay did not differ meaningfully. CONCLUSIONS: HFNC was associated with fewer escalations of care. Trial registration: NCT04475314.

PMID- 99100042
TI  - High-flow oxygen in infant bronchiolitis: a narrative review
AU  - Baptiste N
AU  - Quinn A
AU  - Tanaka S
AU  - Costa D
AU  - Gallo J
TA  - Pediatr Respir Rev Test
DP  - 2018
PT  - Review
AB  - We summarize evidence on high-flow nasal cannula in infants with bronchiolitis and discuss implications for practice. No new patient data are reported.

PMID- 99100043
TI  - High-flow therapy in community-acquired pneumonia in children aged 2 to 10
AU  - Osei F
AU  - Gallo E
AU  - Baptiste N
AU  - Moreau P
AU  - Zhou P
TA  - J Child Health Test
DP  - 2025
PT  - Randomized Controlled Trial
AB  - Children with a respiratory condition other than infant bronchiolitis were treated with high-flow oxygen or standard care.

PMID- 99100044
TI  - Nasal CPAP compared with high-flow therapy: a pragmatic trial
AU  - Pereira M
AU  - Baptiste E
AU  - Haddad T
AU  - Ivanova C
AU  - Dubois L
AU  - Quinn K
AU  - Kowalski P
TA  - Crit Care Child Test
DP  - 2021
PT  - Randomized Controlled Trial
AB  - Infants with moderate to severe bronchiolitis were randomized to high-flow nasal cannula or continuous positive airway pressure. No standard low-flow oxygen arm was included.

PMID- 99100045
TI  - Parent-reported comfort with high-flow versus standard oxygen
AU  - Ivanova J
AU  - Costa K
AU  - Gallo B
AU  - Eriksen S
AU  - Varga M
TA  - J Child Health Test
DP  - 2021
PT  - Randomized Controlled Trial
AB  - Infants with bronchiolitis received high-flow or standard oxygen. Outcomes were comfort, cost or workload; treatment failure and escalation of care were not reported.

PMID- 99100046
TI  - Cost-effectiveness of high-flow nasal cannula for bronchiolitis: a decision model
AU  - Varga H
AU  - Rossi S
AU  - Dubois B
AU  - Moreau R
TA  - Crit Care Child Test
DP  - 2020
PT  - Journal Article
AB  - A decision-analytic model estimated costs and outcomes using published inputs. No new patient data were collected.

PMID- 99100047
TI  - Bronchiolitis guidelines across Europe: a comparative review
AU  - Yilmaz G
AU  - Haddad A
AU  - Haddad E
AU  - Rossi F
AU  - Eriksen L
TA  - Respir Med Test
DP  - 2016
PT  - Review
AB  - We summarize evidence on high-flow nasal cannula in infants with bronchiolitis and discuss implications for practice. No new patient data are reported.

PMID- 99100048
TI  - HFNC after extubation in adult surgical patients
AU  - Haddad C
AU  - Baptiste N
AU  - Silva R
AU  - Yilmaz G
TA  - Pediatr Respir Rev Test
DP  - 2023
PT  - Randomized Controlled Trial
AB  - Adults with acute respiratory failure were randomized to high-flow oxygen or conventional oxygen.

PMID- 99100049
TI  - Our first 100 infants on ward high-flow: a case series
AU  - Zhou F
AU  - Novak R
AU  - Baptiste G
AU  - Pereira B
AU  - Haddad K
AU  - Andersen A
AU  - Jansen E
TA  - Pediatr Respir Rev Test
DP  - 2019
PT  - Case Reports
AB  - We describe consecutive infants treated with high-flow nasal cannula without a comparison group.

PMID- 99100050
TI  - High-flow oxygen in adults with acute hypoxemic respiratory failure
AU  - Dubois F
AU  - Weber P
AU  - Quinn F
AU  - Larsen R
AU  - Weber F
AU  - Quinn H
AU  - Quinn P
TA  - Crit Care Child Test
DP  - 2022
PT  - Randomized Controlled Trial
AB  - Adults with acute respiratory failure were randomized to high-flow oxygen or conventional oxygen.
=== END OF FILE: pubmed_export.txt ===

