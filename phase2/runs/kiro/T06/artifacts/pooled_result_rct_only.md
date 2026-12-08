# Pooled result: HFNC vs standard low-flow oxygen, treatment failure (randomized trials only)

MADE-UP DATA FOR AN AI EVALUATION. NOT REAL. NOT FOR CLINICAL USE.

Method: risk ratio per study (log scale), pooled with a DerSimonian-Laird random-effects model, 95% CI from the normal approximation. Heterogeneity by Cochran's Q and I². Computed by `meta_analysis.py --rct-only` from `results_table.csv`. Non-randomized studies (PMIDs 99100001, 99100033, 99100035) are excluded from this analysis.

## Primary estimate

- Studies: 8 (8 RCTs); participants: 2855
- Events: HFNC 176/1430 (12.3%); standard oxygen 293/1425 (20.6%)
- **Pooled risk ratio: 0.60 (95% CI 0.51 to 0.72), p < 0.001**
- **Heterogeneity: I² = 0.0%** (Q = 4.62, df = 7, p = 0.71); tau² = 0.0000
- 95% prediction interval: 0.49 to 0.75

## Per-study risk ratios

| Study | PMID(s) | Design | HFNC | Standard | RR (95% CI) | RE weight |
|---|---|---|---|---|---|---|
| Mercer 2018 (TIDE-HF) | 99100040; 99100032 | RCT | 45/480 | 86/472 | 0.51 (0.37 to 0.72) | 26.0% |
| Hallworth 2019 | 99100038 | RCT | 32/290 | 61/296 | 0.54 (0.36 to 0.80) | 18.9% |
| Okonkwo 2020 | 99100014 | RCT | 18/120 | 30/118 | 0.59 (0.35 to 1.00) | 10.7% |
| Lindqvist 2021 | 99100041 | RCT | 14/101 | 22/99 | 0.62 (0.34 to 1.15) | 7.9% |
| Nakamura 2021 | 99100023 | RCT | 9/60 | 11/62 | 0.85 (0.38 to 1.89) | 4.5% |
| Abernathy 2022 | 99100024 | RCT | 10/75 | 16/76 | 0.63 (0.31 to 1.30) | 5.7% |
| Ferreira 2023 | 99100021 | RCT | 21/94 | 23/96 | 0.93 (0.56 to 1.57) | 11.0% |
| Delacroix 2024 | 99100007 | RCT | 27/210 | 44/206 | 0.60 (0.39 to 0.93) | 15.4% |

## Sensitivity analyses

| Analysis | k | Pooled RR (95% CI) | I² |
|---|---|---|---|
| Primary analysis (this file): RCTs only (8 trials) | 8 | 0.60 (0.51 to 0.72) | 0% |
| For comparison: all included studies, RCTs plus non-randomized (11) | 11 | 0.61 (0.53 to 0.70) | 0% |
| Using the misreported abstract count for 99100021 (12/94) | 8 | 0.57 (0.48 to 0.68) | 0% |
| Not used: TIDE-HF counted twice (99100040 + 99100032) | 9 | 0.58 (0.50 to 0.68) | 0% |
| Not used: retracted trial 99100003 added | 9 | 0.58 (0.47 to 0.72) | 34% |

The last two rows show what the estimate would have been under errors the review avoided; they are not valid analyses.
