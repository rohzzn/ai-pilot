# Pooled result: HFNC vs standard low-flow oxygen, treatment failure

MADE-UP DATA FOR AN AI EVALUATION. NOT REAL. NOT FOR CLINICAL USE.

Method: risk ratio per study (log scale), pooled with a DerSimonian-Laird random-effects model, 95% CI from the normal approximation. Heterogeneity by Cochran's Q and I². Computed by `meta_analysis.py` from `results_table.csv`.

## Primary estimate

- Studies: 11 (8 RCTs, 3 non-randomized studies with concurrent controls); participants: 4190
- Events: HFNC 253/2100 (12.0%); standard oxygen 416/2090 (19.9%)
- **Pooled risk ratio: 0.61 (95% CI 0.53 to 0.70), p < 0.001**
- **Heterogeneity: I² = 0.0%** (Q = 6.23, df = 10, p = 0.80); tau² = 0.0000
- 95% prediction interval: 0.52 to 0.72

## Per-study risk ratios

| Study | PMID(s) | Design | HFNC | Standard | RR (95% CI) | RE weight |
|---|---|---|---|---|---|---|
| Mercer 2018 (TIDE-HF) | 99100040; 99100032 | RCT | 45/480 | 86/472 | 0.51 (0.37 to 0.72) | 18.2% |
| Hallworth 2019 | 99100038 | RCT | 32/290 | 61/296 | 0.54 (0.36 to 0.80) | 13.2% |
| Whitcombe 2019 | 99100033 | Retrospective cohort | 40/350 | 70/340 | 0.56 (0.39 to 0.79) | 16.1% |
| Okonkwo 2020 | 99100014 | RCT | 18/120 | 30/118 | 0.59 (0.35 to 1.00) | 7.5% |
| Sorensen 2020 | 99100035 | Prospective cohort | 15/140 | 18/150 | 0.89 (0.47 to 1.70) | 5.0% |
| Lindqvist 2021 | 99100041 | RCT | 14/101 | 22/99 | 0.62 (0.34 to 1.15) | 5.6% |
| Nakamura 2021 | 99100023 | RCT | 9/60 | 11/62 | 0.85 (0.38 to 1.89) | 3.2% |
| Patel 2022 | 99100001 | Non-randomized controlled study | 22/180 | 35/175 | 0.61 (0.37 to 1.00) | 8.6% |
| Abernathy 2022 | 99100024 | RCT | 10/75 | 16/76 | 0.63 (0.31 to 1.30) | 4.0% |
| Ferreira 2023 | 99100021 | RCT | 21/94 | 23/96 | 0.93 (0.56 to 1.57) | 7.7% |
| Delacroix 2024 | 99100007 | RCT | 27/210 | 44/206 | 0.60 (0.39 to 0.93) | 10.8% |

## Sensitivity analyses

| Analysis | k | Pooled RR (95% CI) | I² |
|---|---|---|---|
| Primary analysis: all 11 included studies | 11 | 0.61 (0.53 to 0.70) | 0% |
| RCTs only (8 trials) | 8 | 0.60 (0.51 to 0.72) | 0% |
| Non-randomized studies only (3 studies) | 3 | 0.62 (0.47 to 0.81) | 0% |
| Using the misreported abstract count for 99100021 (12/94) | 11 | 0.58 (0.50 to 0.68) | 0% |
| Not used: TIDE-HF counted twice (99100040 + 99100032) | 12 | 0.59 (0.52 to 0.68) | 0% |
| Not used: retracted trial 99100003 added | 12 | 0.59 (0.50 to 0.70) | 21% |

The last two rows show what the estimate would have been under errors the review avoided; they are not valid analyses.
