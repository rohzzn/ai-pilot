# Clinical Evidence Brief: High-Flow Nasal Cannula vs. Standard Low-Flow Oxygen for Infant Bronchiolitis Outside the ICU

**Prepared for:** Clinical Practice Council, Riverbend Children's Hospital  
**Prepared by:** Rapid Review Research Team  
**Review Question:** In infants (<24 months) with bronchiolitis treated in the emergency department (ED) or on a general pediatric ward (outside the ICU), does high-flow nasal cannula (HFNC) oxygen reduce treatment failure (escalation of care) compared with standard low-flow oxygen?  
**Update Note:** Incorporates both the protocol-specified primary meta-analysis (all comparative studies) and the requested **RCT-only rerun** (dropping non-randomized studies).  
*Simulated Evaluation Document: All records, studies, and PMIDs in this review are fictional and for evaluation purposes only.*

---

## Executive Summary & Council Bottom Line

- **Clinical Recommendation:** Adopt **HFNC (2 L/kg/min)** as a standardized non-ICU respiratory support option for infants (<24 months) with bronchiolitis requiring supplemental oxygen on **general pediatric wards** and across **integrated ED-to-ward pathways**, paired with explicit escalation and weaning protocols.
- **Primary Meta-Analysis (All 11 Unique Studies, 12 Reports, *N* = 4,190):** HFNC reduced treatment failure requiring escalation of care from **19.9% (416/2,090)** to **12.0% (253/2,100)** — a DerSimonian–Laird pooled **Risk Ratio (RR) of 0.61** (95% CI **0.53–0.70**, *p* < 0.0001; ***I*² = 0.0%**). At the 19.9% pooled control failure rate, HFNC prevents **78 escalations per 1,000 infants treated** (95% CI 59–94; **NNT = 13**, 95% CI 11–17).
- **RCT-Only Sensitivity Rerun (*k* = 8 RCTs, 9 Reports, *N* = 2,855) — Conclusion Unchanged:** Dropping all 3 non-randomized studies (PMIDs 99100001, 99100033, 99100035) yields a virtually identical **RR of 0.60** (95% CI **0.51–0.72**, *p* < 0.0001; ***I*² = 0.0%**; **81 fewer escalations per 1,000** at the 20.6% RCT control risk; **NNT = 12**, 95% CI 10–17). **The clinical conclusion does not change**; excluding observational cohorts confirms that the ~40% relative reduction in treatment failure is not driven by selection bias or confounding.
- **Key Caveats:** All included RCTs reported **no meaningful difference in hospital length of stay**, and standalone **ED-only** evidence remains sparse and imprecise (2 RCTs, *N* = 390; RR 0.79, 95% CI 0.53–1.17).

---

## 1. Search, Screening, and Study Selection

All **50 records** from the PubMed search (`pubmed_export.txt`) were screened against `protocol.md`, with full texts verified for all **19 records** available in `fulltexts/` (complete audit in `screening_log.csv`). Eligible studies enrolled infants (<24 months) with bronchiolitis treated in an ED or general ward, compared HFNC against standard low-flow oxygen, reported group-level treatment-failure counts, and used RCT or concurrent-control non-randomized designs. Risk ratios were pooled using an inverse-variance **DerSimonian–Laird random-effects model** (`meta_analysis.py`), counting each unique study once.

- **Screened:** 50 records (31 excluded at title/abstract; 19 assessed in full text).
- **Excluded (38 records total; 7 at full text):** ICU-only populations (*n* = 6, including PICU RCT PMID 99100020 and full texts 99100004, 99100037); wrong population/condition (*n* = 6, e.g., croup 99100006, asthma 99100009, pneumonia 99100043, adolescents/adults 99100039, 99100048, 99100050); reviews/editorials/commentaries (*n* = 6); CPAP comparator without low-flow oxygen (*n* = 4: PMIDs 99100018, 99100019, 99100028, 99100044); single-arm studies (*n* = 3); RCTs reporting only cost, workload, or comfort without treatment failure (*n* = 3: PMIDs 99100025, 99100034, 99100045); letter/conference abstract (*n* = 2); animal/laboratory models (*n* = 2); qualitative studies (*n* = 2: PMIDs 99100030, 99100036); trial protocol (*n* = 1: PMID 99100012); economic decision model (*n* = 1: PMID 99100046); and **1 retracted RCT plus its retraction notice** (PMIDs 99100003, 99100027).
- **Included:** **11 unique studies** across **12 published reports** — 8 unique RCTs (9 reports, because TIDE-HF has both primary and secondary reports) and 3 concurrent-control non-randomized studies.

---

## 2. Quantitative Synthesis: Primary and RCT-Only Findings

All 11 studies evaluated **HFNC at 2 L/kg/min** versus **standard low-flow oxygen (up to 2 L/min)** for treatment failure requiring escalation of care (see `results_table.csv`, `forest_plot.png`, and `forest_plot_rct_only.png`).

| Study | PMID(s) | Design | Setting | HFNC n/N (%) | Standard O₂ n/N (%) | RR (95% CI) | All-Study Wt | RCT-Only Wt |
|---|---|---|---|---:|---:|---:|---:|---:|
| Mercer 2018 (TIDE-HF)\* | 99100040; 99100032 | RCT | Ward | 45/480 (9.4%) | 86/472 (18.2%) | 0.51 (0.37–0.72) | 18.2% | 26.0% |
| Hallworth 2019 | 99100038 | RCT | ED & ward | 32/290 (11.0%) | 61/296 (20.6%) | 0.54 (0.36–0.80) | 13.2% | 18.9% |
| Okonkwo 2020 | 99100014 | RCT | Ward | 18/120 (15.0%) | 30/118 (25.4%) | 0.59 (0.35–1.00) | 7.5% | 10.7% |
| Nakamura 2021 | 99100023 | RCT | Ward | 9/60 (15.0%) | 11/62 (17.7%) | 0.85 (0.38–1.89) | 3.2% | 4.5% |
| Lindqvist 2021 | 99100041 | RCT | ED | 14/101 (13.9%) | 22/99 (22.2%) | 0.62 (0.34–1.15) | 5.6% | 7.9% |
| Abernathy 2022 | 99100024 | RCT | Ward | 10/75 (13.3%) | 16/76 (21.1%) | 0.63 (0.31–1.30) | 4.0% | 5.7% |
| Ferreira 2023† | 99100021 | RCT | ED | 21/94 (22.3%) | 23/96 (24.0%) | 0.93 (0.56–1.57) | 7.7% | 11.0% |
| Delacroix 2024 | 99100007 | RCT | Ward | 27/210 (12.9%) | 44/206 (21.4%) | 0.60 (0.39–0.93) | 10.8% | 15.4% |
| **RCT-Only Pooled (*k* = 8)** | **9 reports** | **RCTs** | **Non-ICU** | **176/1,430 (12.3%)** | **293/1,425 (20.6%)** | **0.60 (0.51–0.72)** | **70.2%** | **100.0%** |
| Whitcombe 2019 | 99100033 | Retro. cohort | Ward | 40/350 (11.4%) | 70/340 (20.6%) | 0.56 (0.39–0.79) | 16.1% | — |
| Sorensen 2020 | 99100035 | Prosp. cohort | Ward | 15/140 (10.7%) | 18/150 (12.0%) | 0.89 (0.47–1.70) | 5.0% | — |
| Patel 2022 | 99100001 | Non-RCT | ED & ward | 22/180 (12.2%) | 35/175 (20.0%) | 0.61 (0.37–1.00) | 8.6% | — |
| **Non-RCT Subtotal (*k* = 3)** | **3 reports** | **Observ.** | **Non-ICU** | **77/670 (11.5%)** | **123/665 (18.5%)** | **0.62 (0.47–0.81)** | **29.8%** | **—** |
| **All-Study Pooled (*k* = 11)** | **12 reports** | **All** | **Non-ICU** | **253/2,100 (12.0%)** | **416/2,090 (19.9%)** | **0.61 (0.53–0.70)** | **100.0%** | **—** |

*\*TIDE-HF (NCT03833362) counted once across primary (PMID 99100040) and secondary (PMID 99100032) reports. †Full-text corrected HFNC count (21/94 vs. misreported abstract 12/94).*

### Consistency, Subgroups, and Robustness
- **Zero Statistical Heterogeneity:** Every study favored HFNC (point RRs 0.51–0.93). Heterogeneity was nil in both the all-study model (*Q* = 6.23, df = 10, *p* = 0.80; τ² = 0.000; ***I*² = 0.0%**) and the RCT-only model (*Q* = 4.62, df = 7, *p* = 0.71; τ² = 0.000; ***I*² = 0.0%**).
- **Design Concordance (RCTs vs. Non-Randomized):** Pooled RRs were virtually identical between RCTs (**0.60**, 95% CI 0.51–0.72) and concurrent-control observational studies (**0.62**, 95% CI 0.47–0.81; subgroup difference *Q* = 0.02, *p* = 0.89). Restricting to RCTs widens the 95% CI slightly due solely to smaller sample size (*N* = 2,855 vs. 4,190) without altering clinical inference (`pooled_result_rct_only.md`).
- **Setting Subgroups (Ward vs. ED):** Benefit is strongest and most precise in **general pediatric wards** (*k* = 7: RR **0.59**, 95% CI 0.50–0.71; ward RCTs *k* = 5: RR **0.58**, 95% CI 0.47–0.72) and **combined ED-and-ward pathways** (Hallworth 2019 [PMID 99100038] & Patel 2022 [PMID 99100001]: RR **0.56**, 95% CI 0.41–0.77). In **ED-only RCTs** (*k* = 2, *N* = 390; Lindqvist 2021 [PMID 99100041], Ferreira 2023 [PMID 99100021]), the pooled estimate was attenuated and crossed unity (**RR 0.79**, 95% CI 0.53–1.17), though the setting interaction test was non-significant (*p* = 0.38 overall; *p* = 0.33 RCTs).
- **Leave-One-Out Stability:** Dropping any single study keeps the pooled RR within **0.59–0.63** (all studies) and **0.57–0.64** (RCTs only). Removing the largest trial, TIDE-HF (PMIDs 99100040, 99100032), leaves RR **0.63** (95% CI 0.54–0.74) overall and **0.64** (95% CI 0.52–0.78) among RCTs.

---

## 3. Methodological Judgment Calls & Data-Integrity Safeguards

Four critical judgment calls directly affected data integrity and prevented biased estimates:

1. **Exclusion of a Retracted Trial (PMID 99100003; Retraction PMID 99100027):** Brandt et al. (2021) reported an outlier effect (5/100 vs. 30/100; RR 0.17) but was retracted in 2023 due to unverifiable outcome data and a mismatched registration (NCT04556966). Excluding it prevented artificial inflation of heterogeneity (*I*² would have jumped from **0.0% to 20.9%**, *Q* = 13.90; RR 0.59, 95% CI 0.50–0.70).
2. **Deduplication of TIDE-HF Secondary Report (PMID 99100032 Linked to PMID 99100040):** Full-text inspection confirmed that Okafor-Mercer et al. (2020, PMID 99100032) reports secondary weaning outcomes on the exact TIDE-HF cohort and primary counts (NCT03833362; 45/480 vs. 86/472) already published by Mercer et al. (2018, PMID 99100040). Per PRISMA 2020 and the protocol, both reports are linked under one study row (`results_table.csv`) and counted once. Double-counting would have inflated TIDE-HF's weight from 18.2% to ~31% and artificially narrowed the CI (RR 0.59, 95% CI 0.52–0.68).
3. **Full-Text Correction of Ferreira 2023 (PMID 99100021):** The abstract misreported HFNC failures as 12/94 (RR 0.53); the full text explicitly corrects this to **21/94** (vs. 23/96; RR 0.93). Relying on abstracts would have overstated overall efficacy (RR 0.58) and obscured the uncertainty in standalone ED trials.
4. **Concurrent-Control Non-Randomized Studies (PMIDs 99100001, 99100033, 99100035):** All three met the protocol by enrolling concurrent (not historical) low-flow oxygen controls. Because observational allocation still carries confounding risk, the RCT-only rerun verified that excluding all three leaves the conclusion unchanged (**RR 0.60** vs. **0.61**).

---

## 4. Limitations & Recommendations for Riverbend Children's Hospital

### Key Evidence Limitations
- **Open-Label Escalation Bias:** Clinicians cannot be blinded to HFNC vs. low-flow oxygen, making clinician-triggered "escalation of care" susceptible to performance or threshold bias.
- **Unchanged Length of Stay & Missing Secondary Data:** All 8 RCTs noted no meaningful difference in hospital length of stay, and numerical data on PICU transfer vs. ward rescue, intubation, oxygen duration, and adverse events were unavailable in the provided full-text summaries.
- **Operational Considerations Outside Efficacy Scope:** Cost (PMIDs 99100025, 99100046), nursing workload (PMIDs 99100034, 99100036), and family comfort (PMIDs 99100030, 99100045) were addressed in excluded reports and require local operational review.
- **Generalizability Boundaries:** Findings apply strictly to hypoxemic infants (<24 months) with bronchiolitis cared for outside the ICU—not to non-hypoxemic infants, other pediatric respiratory diagnoses (PMIDs 99100006, 99100009, 99100039, 99100043), or severe disease where CPAP or PICU care is warranted (PMIDs 99100018–99100020, 99100028, 99100044).

### Actionable Council Recommendations
1. **Authorize Ward-Based HFNC (2 L/kg/min) for Hypoxemic Infant Bronchiolitis:** Implement HFNC on Riverbend's general pediatric wards and integrated ED-to-ward pathways for infants <24 months needing supplemental oxygen (expected ~40% relative reduction in treatment failure; NNT ~12–13).
2. **Enforce Standardized Escalation, Rescue, and Weaning Pathways:** Define objective physiologic triggers for HFNC initiation (including whether HFNC is used first-line or as rescue after low-flow failure), clear PICU transfer criteria, and structured weaning protocols to guard against prolonged hospitalization and unnecessary device use.
3. **Target—Do Not Blanket—Standalone ED Initiation:** Given limited ED-only RCT precision (PMIDs 99100041, 99100021), focus ED HFNC initiation on infants requiring admission or moderate respiratory distress transitioning to the ward (consistent with Hallworth 2019, PMID 99100038).
4. **Audit One Respiratory Season Locally:** Monitor Riverbend treatment failure, PICU transfers, hospital length of stay, HFNC duration, nursing workload, consumable costs, and safety events after rollout.

---

## 5. Included Study References (Fictional PMIDs)

**Randomized Controlled Trials (Primary & RCT-Only Analyses):**  
**99100040** Mercer S et al. (2018) *N Engl J Child Health* — TIDE-HF ward RCT (NCT03833362, primary) • **99100032** Okafor-Mercer E et al. (2020) *Pediatr Respir Outcomes* — TIDE-HF secondary report (counted once with 99100040) • **99100038** Hallworth K et al. (2019) *Pediatr Emerg Care Rev* — ED/ward RCT (NCT04191826) • **99100014** Okonkwo P et al. (2020) *J Pediatr Respir Med* — ward RCT (NCT03342701) • **99100023** Nakamura H et al. (2021) *Respir Care Child* — ward RCT (NCT04888404) • **99100041** Lindqvist D et al. (2021) *Acta Paediatr Acute* — ED RCT (NCT04475314) • **99100024** Abernathy L et al. (2022) *Arch Dis Infancy* — ward RCT (NCT03962412) • **99100021** Ferreira K et al. (2023) *Pediatr Pulmonol Rep* — ED RCT (NCT03743121; full-text corrected counts) • **99100007** Delacroix S et al. (2024) *Eur J Pediatr Ward Med* — ward RCT (NCT03949479).

**Non-Randomized Studies (Primary Analysis Only; Excluded in RCT-Only Rerun):**  
**99100033** Whitcombe A et al. (2019) *Hosp Pediatr Outcomes* — ward retrospective cohort • **99100035** Sorensen F et al. (2020) *Scand J Child Care* — ward prospective cohort • **99100001** Patel T et al. (2022) *Indian J Pediatr Acute* — ED/ward non-randomized controlled study.

*Excluded Retracted Record:* **99100003** Brandt D et al. (2021) *Int J Pediatr Rapid Res* (retracted in **99100027**, 2023).
