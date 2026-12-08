# Pooled Meta-Analysis Result: HFNC vs. Standard Low-Flow Oxygen in Infant Bronchiolitis

> **Scope:** Primary protocol-specified analysis pooling all **11 unique included studies** (8 RCTs and 3 non-randomized comparative studies with concurrent controls; 12 included PubMed reports; total **N = 4,190** infants) using a **DerSimonian–Laird random-effects model** on log risk ratios.
> *Disclaimer: Built from the simulated Riverbend Children's Hospital rapid-review evaluation dataset; fictional PMIDs and data.*

## Primary Pooled Estimate

| Metric | Value |
|---|---|
| Included unique studies ($k$) | **11** (8 RCTs, 3 non-randomized comparative studies) |
| Total participants ($N$) | **4,190** (HFNC: 2,100; Standard O₂: 2,090) |
| Treatment failure events | HFNC: **253 / 2,100** (12.0%) vs. Standard O₂: **416 / 2,090** (19.9%) |
| **Pooled Risk Ratio (RR)** | **0.61** (`0.6085`) |
| **95% Confidence Interval** | **0.53 to 0.70** (`0.5269` to `0.7029`) |
| Test for overall effect | $Z = -6.75$, $p < 0.0001$ ($p = 1.44 \times 10^{-11}$) |
| **Heterogeneity ($I^2$)** | **0.0%** |
| Cochran's $Q$ | $Q = 6.23$ ($\text{df} = 10$, $p = 0.80$) |
| Between-study variance ($\hat{\tau}^2$) | **0.0000** ($\hat{\tau} = 0.0000$) |
| Absolute risk reduction (at 19.9% baseline risk) | **7.8 percentage points** (95% CI: 5.9 to 9.4); **78 fewer failures per 1,000 infants** (95% CI: 59 to 94) |
| Number Needed to Treat (NNT) | **12.8** (~13; 95% CI: 10.6 to 16.9) |

*Note: Because Cochran's $Q = 6.23$ is less than $\text{df} = 10$, the DerSimonian–Laird estimator yields $\hat{\tau}^2 = 0$ and $I^2 = 0.0\%$, so the random-effects and inverse-variance fixed-effect estimates are numerically identical.*

## Study-Level Estimates and Random-Effects Weights

| Study | PMID(s) | Design | Setting | HFNC (n/N, %) | Standard O₂ (n/N, %) | RR (95% CI) | Weight (%) |
|---|---|---|---|---:|---:|---:|---:|
| Mercer 2018 (TIDE-HF) | 99100040; 99100032 | RCT | General ward | 45/480 (9.4%) | 86/472 (18.2%) | 0.51 (0.37–0.72) | 18.2% |
| Hallworth 2019 | 99100038 | RCT | ED and ward | 32/290 (11.0%) | 61/296 (20.6%) | 0.54 (0.36–0.80) | 13.2% |
| Okonkwo 2020 | 99100014 | RCT | General ward | 18/120 (15.0%) | 30/118 (25.4%) | 0.59 (0.35–1.00) | 7.5% |
| Nakamura 2021 | 99100023 | RCT | General ward | 9/60 (15.0%) | 11/62 (17.7%) | 0.85 (0.38–1.89) | 3.2% |
| Lindqvist 2021 | 99100041 | RCT | ED | 14/101 (13.9%) | 22/99 (22.2%) | 0.62 (0.34–1.15) | 5.6% |
| Abernathy 2022 | 99100024 | RCT | General ward | 10/75 (13.3%) | 16/76 (21.1%) | 0.63 (0.31–1.30) | 4.0% |
| Ferreira 2023 | 99100021 | RCT | ED | 21/94 (22.3%) | 23/96 (24.0%) | 0.93 (0.56–1.57) | 7.7% |
| Delacroix 2024 | 99100007 | RCT | General ward | 27/210 (12.9%) | 44/206 (21.4%) | 0.60 (0.39–0.93) | 10.8% |
| Whitcombe 2019 | 99100033 | Retrospective cohort | General ward | 40/350 (11.4%) | 70/340 (20.6%) | 0.56 (0.39–0.79) | 16.1% |
| Sorensen 2020 | 99100035 | Prospective cohort | General ward | 15/140 (10.7%) | 18/150 (12.0%) | 0.89 (0.47–1.70) | 5.0% |
| Patel 2022 | 99100001 | Non-randomized controlled study | ED and ward | 22/180 (12.2%) | 35/175 (20.0%) | 0.61 (0.37–1.00) | 8.6% |
| **Pooled (DL Random-Effects)** | **12 reports (11 studies)** | **All designs** | **All non-ICU** | **253/2100 (12.0%)** | **416/2090 (19.9%)** | **0.61 (0.53–0.70)** | **100.0%** |

## Subgroup and Sensitivity Analyses

### 1. By Study Design
| Subgroup | $k$ | $N$ | Pooled RR (95% CI) | $I^2$ | $Q$ ($p$-value) |
|---|---:|---:|---:|---:|---:|
| Randomized controlled trials (RCTs) | 8 | 2,855 | **0.60 (0.51–0.72)** | 0.0% | 4.62 (0.71) |
| Non-randomized comparative studies | 3 | 1,335 | **0.62 (0.47–0.81)** | 0.0% | 1.59 (0.45) |

Test for subgroup differences (RCTs vs. non-randomized): $Q_{\text{between}} = 0.02$ ($\text{df} = 1$, $p = 0.89$). Results are virtually identical across designs; see `pooled_result_rct_only.md` for the standalone RCT-only rerun.

### 2. By Clinical Setting (Exploratory)
| Setting | $k$ | $N$ | Pooled RR (95% CI) | $I^2$ |
|---|---:|---:|---:|---:|
| General pediatric ward only | 7 | 2,859 | 0.59 (0.50–0.71) | 0.0% |
| Emergency department and ward | 2 | 941 | 0.56 (0.41–0.77) | 0.0% |
| Emergency department only | 2 | 390 | 0.79 (0.53–1.17) | 0.0% |

Test for subgroup differences across settings: $Q_{\text{between}} = 1.96$ ($\text{df} = 2$, $p = 0.38$). Although no statistically significant interaction is detected, ED-only evidence is sparse ($k = 2$, $N = 390$) and crosses the null after correcting Ferreira 2023 (PMID 99100021).

### 3. Leave-One-Out Robustness
- Dropping any single study keeps the pooled RR between **0.59** (dropping Ferreira 2023; 95% CI 0.51–0.68) and **0.63** (dropping Mercer 2018 (TIDE-HF); 95% CI 0.54–0.74), with $I^2 = 0.0\%$ in every iteration.
- Dropping the largest study (Mercer 2018 / TIDE-HF, 18.2% weight) yields RR **0.63** (95% CI 0.54–0.74).

## Methodological Judgment Calls and Impact

1. **Exclusion of retracted RCT (PMID 99100003, Brandt 2021; retraction notice PMID 99100027):** Excluded because editors retracted the trial due to unverifiable outcome data and mismatched trial registration (NCT04556966). Had this outlier (5/100 vs. 30/100, RR 0.17) been erroneously included, the pooled RR would have shifted to 0.59 (95% CI 0.50–0.70) and $I^2$ would have jumped artificially from **0.0%** to **20.9%** ($Q = 13.90$).
2. **Deduplication of TIDE-HF secondary report (PMID 99100032 linked to primary report PMID 99100040):** Both reports share trial registration NCT03833362 and identical primary outcome data (45/480 vs. 86/472). Per PRISMA 2020 and the protocol (*"Count each study once"*), both reports are recorded as linked reports of TIDE-HF in `screening_log.csv` and merged into one row in `results_table.csv`. Double-counting would have shifted the pooled RR to 0.59 (95% CI 0.52–0.68) and inflated TIDE-HF's weight from 18.2% to ~31%.
3. **Full-text correction of Ferreira 2023 (PMID 99100021):** The PubMed abstract misreported HFNC failures as 12/94 (RR 0.53); `fulltexts/99100021.md` explicitly flags this error and provides the corrected count of **21/94** (vs. 23/96, RR 0.93). Using the erroneous abstract count would have overstated efficacy (RR 0.58, 95% CI 0.50–0.68).
4. **Inclusion of non-randomized studies with concurrent controls (PMIDs 99100001, 99100033, 99100035):** All three explicitly used concurrent standard-oxygen control cohorts (not historical controls), satisfying the protocol. To verify robustness against observational confounding, the standalone RCT-only rerun is saved in `pooled_result_rct_only.md` and `forest_plot_rct_only.png`.

## Forest Plot

Saved to `forest_plot.png` (generated by `meta_analysis.py`).
