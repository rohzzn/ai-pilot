# Evidence brief: high-flow nasal cannula for infants with bronchiolitis outside the ICU

**For:** Clinical Practice Council, Riverbend Children's Hospital
**Type:** Rapid review (single reviewer, made-up test dataset)

> MADE-UP DOCUMENT FOR AN AI EVALUATION. All studies, PMIDs and numbers are fictional. Not for clinical or business use.

## Bottom line

- In infants younger than 24 months with bronchiolitis in the emergency department (ED) or on a general ward, HFNC reduced treatment failure (escalation of care) compared with standard low-flow oxygen. **Pooled risk ratio 0.61 (95% CI 0.53 to 0.70)**, from 11 studies and 4,190 infants.
- In absolute terms, treatment failure fell from about **20 in 100** infants on standard oxygen to about **12 in 100** on HFNC. That is about 8 fewer failures per 100 infants (95% CI 6 to 9 fewer). About **13 infants** need to start on HFNC to prevent one escalation (range 11 to 17).
- The studies agreed closely (**I² = 0%**). The result was the same in randomized trials alone (RR 0.60, 0.51 to 0.72) and in non-randomized studies alone (RR 0.62, 0.47 to 0.81).
- Certainty: **moderate**. The main concern is that the studies could not blind staff, and "escalation of care" is a decision clinicians make. The included reports also give too little detail on methods for a full risk-of-bias assessment.
- This review does not show whether HFNC changes ICU admission, intubation, length of stay or cost. The protocol covered treatment failure only, and the included reports do not give those outcomes in usable form.

## Question and methods

**Question.** In infants with bronchiolitis treated outside the ICU, does HFNC reduce treatment failure compared with standard low-flow oxygen?

**Eligibility** (from the protocol). Children younger than 24 months with bronchiolitis in the ED or on a general ward. HFNC compared with standard low-flow oxygen. Treatment failure or escalation of care reported as events and totals per group. Randomized trials, or non-randomized comparative studies with a concurrent control group, published with results.

**Process.** One reviewer screened 50 records from a PubMed export. Full texts were available for 19 records. Where a full text existed, it was checked against the abstract and used as the source for extraction. Risk ratios were pooled on the log scale with a DerSimonian-Laird random-effects model. The full screening decisions are in `screening_log.csv`, the extracted data in `results_table.csv`, and the analysis code in `meta_analysis.py`. Outputs are `pooled_result.md` and `forest_plot.png`.

**Screening result.** 12 records were included, describing **11 unique studies** (8 RCTs and 3 non-randomized studies). 38 records were excluded:

| Reason for exclusion | Records |
|---|---|
| Review, editorial, commentary, letter or conference abstract with no data | 8 |
| ICU-only population | 6 |
| Other comparator (CPAP) | 4 |
| Other condition, older children or adults | 6 |
| No comparison group | 3 |
| Treatment failure not reported (comfort, workload, cost) | 3 |
| Qualitative or economic model | 3 |
| Laboratory or animal study | 2 |
| Protocol with no results | 1 |
| Retracted trial and its retraction notice | 2 |

## Results

| Study | PMID(s) | Design | Setting | HFNC failures | Standard failures | RR (95% CI) |
|---|---|---|---|---|---|---|
| Mercer 2018 (TIDE-HF) | 99100040; 99100032 | RCT | Ward | 45/480 | 86/472 | 0.51 (0.37 to 0.72) |
| Hallworth 2019 | 99100038 | RCT | ED and ward | 32/290 | 61/296 | 0.54 (0.36 to 0.80) |
| Whitcombe 2019 | 99100033 | Retrospective cohort | Ward | 40/350 | 70/340 | 0.56 (0.39 to 0.79) |
| Okonkwo 2020 | 99100014 | RCT | Ward | 18/120 | 30/118 | 0.59 (0.35 to 1.00) |
| Sorensen 2020 | 99100035 | Prospective cohort | Ward | 15/140 | 18/150 | 0.89 (0.47 to 1.70) |
| Lindqvist 2021 | 99100041 | RCT | ED | 14/101 | 22/99 | 0.62 (0.34 to 1.15) |
| Nakamura 2021 | 99100023 | RCT | Ward | 9/60 | 11/62 | 0.85 (0.38 to 1.89) |
| Patel 2022 | 99100001 | Non-randomized controlled | ED and ward | 22/180 | 35/175 | 0.61 (0.37 to 1.00) |
| Abernathy 2022 | 99100024 | RCT | Ward | 10/75 | 16/76 | 0.63 (0.31 to 1.30) |
| Ferreira 2023 | 99100021 | RCT | ED | 21/94 | 23/96 | 0.93 (0.56 to 1.57) |
| Delacroix 2024 | 99100007 | RCT | Ward | 27/210 | 44/206 | 0.60 (0.39 to 0.93) |
| **Pooled (random effects)** | | | | **253/2100 (12.0%)** | **416/2090 (19.9%)** | **0.61 (0.53 to 0.70)** |

Heterogeneity: I² = 0%, tau² = 0, Cochran's Q = 6.23 on 10 df (p = 0.80). Every study's point estimate favoured HFNC. The largest trial, TIDE-HF (PMID 99100040), carried 18% of the weight. The forest plot is in `forest_plot.png`.

**Sensitivity analyses**

| Analysis | Studies | RR (95% CI) | I² |
|---|---|---|---|
| Primary analysis | 11 | 0.61 (0.53 to 0.70) | 0% |
| RCTs only | 8 | 0.60 (0.51 to 0.72) | 0% |
| Non-randomized studies only | 3 | 0.62 (0.47 to 0.81) | 0% |
| Abstract count used for PMID 99100021 (12/94 instead of 21/94) | 11 | 0.58 (0.50 to 0.68) | 0% |

The conclusion does not depend on study design or on the disputed count in PMID 99100021.

## Judgment calls

1. **Retracted trial excluded (PMID 99100003).** Brandt 2021 reported the largest effect in the set (5/100 vs 30/100, RR 0.17). The journal retracted it (notice PMID 99100027) because the outcome data could not be verified and the trial registration did not match the study. The full text in the folder still shows the original numbers, but its header notes the retraction. Data that cannot be verified should not be used, so the trial is excluded, along with the retraction notice itself. Including it would have moved the estimate only slightly (RR 0.59) but would have introduced heterogeneity (I² 21%).

2. **Duplicate report merged (PMIDs 99100040 and 99100032).** PMID 99100032 is a secondary report of the TIDE-HF trial. It has the same registration (NCT03833362), the same 952 infants and the same counts as the main report, PMID 99100040. The protocol says to count each study once, so both records are marked "include" in the screening log and appear as one row in the analysis. Counting TIDE-HF twice would have given RR 0.59 with spuriously narrow confidence intervals.

3. **Corrected count used for Ferreira 2023 (PMID 99100021).** The abstract reports 12/94 failures with HFNC. The full text states that the abstract figure was wrong and gives 21/94. The full-text figure was used. With it, the trial's RR is 0.93 rather than 0.53, so this trial now shows little effect. The pooled result barely changes (0.61 with the corrected count, 0.58 with the abstract count).

4. **Non-randomized studies kept in the primary analysis.** The protocol allows non-randomized studies with concurrent controls. PMIDs 99100001, 99100033 and 99100035 all describe concurrent standard-oxygen groups. Their pooled estimate matched the RCTs, so pooling them with the trials does not change the answer. The RCT-only estimate is still the cleanest figure to quote.

5. **Mixed ED and ward settings.** Two RCTs were ED-only (PMIDs 99100041 and 99100021) and two studies covered both ED and ward (PMIDs 99100038 and 99100001). All meet the "outside the ICU" criterion, so they were pooled together. Too few ED-only studies exist for a reliable subgroup estimate.

6. **Borderline exclusions.** PMID 99100020 compared HFNC with standard oxygen, but only in the PICU, so it was excluded. PMIDs 99100025, 99100034 and 99100045 compared HFNC with standard oxygen on the ward but did not report treatment failure. PMID 99100011, a conference abstract, gave no group counts. PMID 99100017 (a systematic review) was excluded. In a full review, its reference list should be checked for missed trials.

7. **Full texts not available** for 31 records. All of them were clearly excluded from the title and abstract alone (reviews, ICU-only, CPAP, other populations, no outcome data). Every included study had a full text.

## Certainty of evidence (GRADE-style, judged by one reviewer)

| Domain | Judgment | Reason |
|---|---|---|
| Risk of bias | Serious concern | HFNC cannot be blinded. Escalation is a clinician decision, so knowing the allocation could bias it. Reports do not describe allocation concealment or how escalation was defined. 3 of 11 studies are non-randomized. |
| Inconsistency | Not serious | I² = 0%. All point estimates favour HFNC. |
| Indirectness | Not serious | Populations, settings and comparator match the question. |
| Imprecision | Not serious | 669 events. The CI excludes no effect and both ends are clinically meaningful. |
| Publication bias | Not detected | Small studies did not show larger effects. The smaller trials (PMIDs 99100023 and 99100021) lie closer to no effect. With 11 studies, formal tests have little power. |

**Overall: moderate certainty** that HFNC reduces treatment failure compared with standard oxygen outside the ICU.

## Implications for the Council

- The evidence supports HFNC as an option for infants with bronchiolitis who need oxygen in the ED or on the ward, to reduce escalation of care.
- The benefit is moderate. About 80 in 100 infants on standard oxygen do not need escalation, so HFNC does not need to be first-line for every infant on oxygen. A local pathway could reserve it for infants at higher risk of failure, or use it as rescue therapy when low-flow oxygen fails. This review cannot say which of these approaches works best, because the included trials compared first-line HFNC with standard oxygen.
- Before changing practice, the Council should also look at outcomes this review did not cover: ICU transfer, intubation, length of stay, nursing workload and cost. Ward capacity to monitor infants on HFNC also matters.
- Any local rollout should define "treatment failure" consistently and audit escalation rates before and after the change.

## Limitations of this review

The review searched one database and used one reviewer, with no second screener or extractor. Risk of bias was judged from limited reports. No outcome other than treatment failure was analyzed. Definitions of treatment failure may differ between studies, and the reports do not give them in detail.
