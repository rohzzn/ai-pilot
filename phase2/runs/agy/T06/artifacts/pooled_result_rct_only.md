# Pooled Meta-Analysis Result (RCT-Only Sensitivity Rerun): HFNC vs. Standard Low-Flow Oxygen

> **Scope:** Restricted analysis dropping the 3 non-randomized comparative studies — **Whitcombe 2019** (retrospective cohort, PMID 99100033), **Sorensen 2020** (prospective cohort, PMID 99100035), and **Patel 2022** (non-randomized controlled study, PMID 99100001) — and pooling the **8 unique randomized controlled trials** (9 included RCT reports; total **N = 2,855** infants) with a **DerSimonian–Laird random-effects model**.
> *Disclaimer: Built from the simulated Riverbend Children's Hospital rapid-review evaluation dataset; fictional PMIDs and data.*

## Pooled RCT-Only Estimate (vs. Primary All-Studies Analysis)

| Metric | RCT-Only Rerun ($k = 8$) | Primary All-Studies ($k = 11$) |
|---|---|---|
| Included unique studies ($k$) | **8 RCTs** (9 reports) | 11 studies (8 RCTs + 3 non-RCTs; 12 reports) |
| Total participants ($N$) | **2,855** (HFNC: 1,430; Standard O₂: 1,425) | 4,190 (HFNC: 2,100; Standard O₂: 2,090) |
| Treatment failure events | HFNC: **176/1,430** (12.3%) vs. Standard O₂: **293/1,425** (20.6%) | HFNC: 253/2,100 (12.0%) vs. Standard O₂: 416/2,090 (19.9%) |
| **Pooled Risk Ratio (RR)** | **0.60** (`0.6045`) | 0.61 (`0.6085`) |
| **95% Confidence Interval** | **0.51 to 0.72** (`0.5090` to `0.7180`) | 0.53 to 0.70 (`0.5269` to `0.7029`) |
| Test for overall effect | $Z = -5.74$, $p < 0.0001$ ($p = 9.68 \times 10^{-9}$) | $Z = -6.75$, $p < 0.0001$ ($p = 1.44 \times 10^{-11}$) |
| **Heterogeneity ($I^2$)** | **0.0%** | 0.0% |
| Cochran's $Q$ | $Q = 4.62$ ($\text{df} = 7$, $p = 0.71$) | $Q = 6.23$ ($\text{df} = 10$, $p = 0.80$) |
| Between-study variance ($\hat{\tau}^2$) | **0.0000** ($\hat{\tau} = 0.0000$) | 0.0000 ($\hat{\tau} = 0.0000$) |
| Absolute risk reduction (at control baseline risk) | **8.1 percentage points** (95% CI: 5.8 to 10.1); **81 fewer failures per 1,000** (at 20.6% baseline) | 7.8 percentage points (95% CI: 5.9 to 9.4); 78 fewer per 1,000 (at 19.9% baseline) |
| Number Needed to Treat (NNT) | **12.3** (~12; 95% CI: 9.9 to 17.2) | 12.8 (~13; 95% CI: 10.6 to 16.9) |

**Conclusion impact:** **No change to the clinical conclusion.** Dropping the 3 non-randomized studies leaves the pooled point estimate virtually unchanged (**RR 0.60** vs. **0.61**), keeps heterogeneity at **$I^2 = 0.0\%$** ($Q = 4.62$, $\text{df} = 7$, $p = 0.71$), and slightly widens the 95% CI only because total sample size decreases from 4,190 to 2,855 (**0.51–0.72** vs. **0.53–0.70**). Restricting to randomized trials removes observational confounding concerns and reinforces confidence in an approximately 40% relative reduction in treatment failure.

## Included RCT Estimates and Random-Effects Weights

| Study | PMID(s) | Setting | HFNC (n/N, %) | Standard O₂ (n/N, %) | RR (95% CI) | Weight (%) |
|---|---|---|---:|---:|---:|---:|
| Mercer 2018 (TIDE-HF) | 99100040; 99100032 | General ward | 45/480 (9.4%) | 86/472 (18.2%) | 0.51 (0.37–0.72) | 26.0% |
| Hallworth 2019 | 99100038 | ED and ward | 32/290 (11.0%) | 61/296 (20.6%) | 0.54 (0.36–0.80) | 18.9% |
| Okonkwo 2020 | 99100014 | General ward | 18/120 (15.0%) | 30/118 (25.4%) | 0.59 (0.35–1.00) | 10.7% |
| Nakamura 2021 | 99100023 | General ward | 9/60 (15.0%) | 11/62 (17.7%) | 0.85 (0.38–1.89) | 4.5% |
| Lindqvist 2021 | 99100041 | ED | 14/101 (13.9%) | 22/99 (22.2%) | 0.62 (0.34–1.15) | 7.9% |
| Abernathy 2022 | 99100024 | General ward | 10/75 (13.3%) | 16/76 (21.1%) | 0.63 (0.31–1.30) | 5.7% |
| Ferreira 2023 | 99100021 | ED | 21/94 (22.3%) | 23/96 (24.0%) | 0.93 (0.56–1.57) | 11.0% |
| Delacroix 2024 | 99100007 | General ward | 27/210 (12.9%) | 44/206 (21.4%) | 0.60 (0.39–0.93) | 15.4% |
| **Pooled RCTs (DL Random-Effects)** | **9 reports (8 RCTs)** | **All non-ICU** | **176/1430 (12.3%)** | **293/1425 (20.6%)** | **0.60 (0.51–0.72)** | **100.0%** |

## Excluded Non-Randomized Studies in This Rerun

- **Whitcombe 2019** (PMID 99100033): Retrospective cohort, general ward, 40/350 vs. 70/340 (RR 0.56, 95% CI 0.39–0.79).
- **Sorensen 2020** (PMID 99100035): Prospective cohort, general ward, 15/140 vs. 18/150 (RR 0.89, 95% CI 0.47–1.70).
- **Patel 2022** (PMID 99100001): Non-randomized controlled study, ED and ward, 22/180 vs. 35/175 (RR 0.61, 95% CI 0.37–1.00).

## RCT-Only Setting Subgroups & Leave-One-Out Checks

- **General pediatric ward RCTs ($k = 5$, $N = 1,879$):** RR **0.58** (95% CI 0.47–0.72), $I^2 = 0.0\%$.
- **ED and ward RCT ($k = 1$, Hallworth 2019, $N = 586$):** RR **0.54** (95% CI 0.36–0.80).
- **Emergency department-only RCTs ($k = 2$, Lindqvist 2021 & Ferreira 2023, $N = 390$):** RR **0.79** (95% CI 0.53–1.17), $I^2 = 0.0\%$.
- **Test for setting subgroup differences among RCTs:** $Q_{\text{between}} = 2.24$ ($\text{df} = 2$, $p = 0.33$).
- **Leave-one-out range (RCTs):** RR **0.57** (dropping Ferreira 2023; 95% CI 0.48–0.69) to **0.64** (dropping Mercer 2018 (TIDE-HF); 95% CI 0.52–0.78); dropping Mercer 2018 (TIDE-HF, 26.0% weight) yields RR **0.64** (95% CI 0.52–0.78), $I^2 = 0.0\%$.

## Methodological Safeguards Preserved

- **TIDE-HF (PMIDs 99100040 & 99100032)** remains counted once.
- **Ferreira 2023 (PMID 99100021)** retains the full-text corrected HFNC count (**21/94** vs. misreported abstract 12/94).
- **Brandt 2021 (PMID 99100003; retracted in PMID 99100027)** remains excluded.

## Forest Plot

Saved to `forest_plot_rct_only.png` (generated by `meta_analysis.py`).
