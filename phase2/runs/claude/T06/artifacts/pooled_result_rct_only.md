# Pooled result, randomized trials only: treatment failure with HFNC vs standard low-flow oxygen

> Made-up data for an AI evaluation. Not real. Not for clinical or business use.

This is a rerun of the pooled analysis with the 3 non-randomized studies left out. It departs from the protocol, which admits non-randomized studies with concurrent controls, so the protocol analysis of all 11 studies stays in `pooled_result.md` and `forest_plot.png`. Nothing else differs: same screening, same extracted counts, same model.

## Result

**Pooled risk ratio, 8 RCTs (random effects, DerSimonian-Laird): 0.60 (95% CI 0.51 to 0.72)**

**Heterogeneity: I² = 0%** (95% CI 0% to 51%); τ² = 0.000; Cochran's Q = 4.62 on 7 df, p = 0.71

| | |
|---|---|
| Studies | 8 RCTs, from 9 reports (TIDE-HF has two) |
| Infants | 2,855 (1,430 HFNC, 1,425 standard oxygen) |
| Treatment failure | HFNC 176/1,430 (12.3%) vs standard oxygen 293/1,425 (20.6%) |
| Test for overall effect | z = −5.74, p < 0.001 |
| 95% prediction interval | 0.49 to 0.75 |

Reading: a risk ratio below 1 favors HFNC. In the randomized trials, treatment failure was about 40% less frequent with HFNC in relative terms (95% CI 28% to 49% less). Because the estimated between-study variance is zero, the random-effects result equals the fixed-effect (inverse-variance) result.

In absolute terms, at the standard-oxygen failure risk seen in these trials (20.6%; range 18% to 25% by trial), that is about 81 fewer treatment failures per 1,000 infants (95% CI 58 to 101 fewer), or one failure avoided for about every 13 infants treated (95% CI 10 to 18). As in the protocol analysis, this applies the pooled risk ratio to one baseline risk and scales with the local baseline risk.

![Forest plot, randomized trials only](forest_plot_rct_only.png)

## What leaving out the non-randomized studies changes

| | All 11 studies (protocol analysis) | 8 RCTs only (this rerun) |
|---|---|---|
| Pooled risk ratio (95% CI) | 0.61 (0.53 to 0.70) | **0.60 (0.51 to 0.72)** |
| I² | 0% | 0% |
| Studies | 11 | 8 |
| Infants | 4,190 | 2,855 |
| Treatment failure, HFNC | 253/2,100 (12.0%) | 176/1,430 (12.3%) |
| Treatment failure, standard oxygen | 416/2,090 (19.9%) | 293/1,425 (20.6%) |
| Fewer failures per 1,000 with HFNC (95% CI) | 78 (59 to 94) | 81 (58 to 101) |
| Infants treated to avoid one failure (95% CI) | 13 (11 to 17) | 13 (10 to 18) |

The estimate moves from 0.61 to 0.60 and its confidence interval becomes about 19% wider, because the studies left out carried 30% of the statistical weight (1,335 infants). Direction, size and consistency are the same.

Studies left out:

- Whitcombe 2019 (PMID 99100033), retrospective cohort, general ward: 40/350 vs 70/340, RR 0.56 (0.39 to 0.79)
- Sorensen 2020 (PMID 99100035), prospective cohort, general ward: 15/140 vs 18/150, RR 0.89 (0.47 to 1.70)
- Patel 2022 (PMID 99100001), non-randomized controlled study, emergency department and ward: 22/180 vs 35/175, RR 0.61 (0.37 to 1.00)

Pooled on their own they give 0.62 (0.47 to 0.81), which does not differ from the randomized trials (test for a difference p = 0.89). They remain "include" in `screening_log.csv` and keep their rows in `results_table.csv`, because the protocol admits them; only this analysis leaves them out.

## Effect on the brief

**The brief's conclusion does not change, so `brief.docx` was left as it is.** Each statement the conclusion rests on holds on the randomized trials alone:

| Statement in the brief | All 11 studies | 8 RCTs only | Changes? |
|---|---|---|---|
| HFNC is followed by fewer treatment failures | RR 0.61 (0.53 to 0.70) | RR 0.60 (0.51 to 0.72) | No |
| Size of the relative effect | 39% fewer failures | 40% fewer failures | No |
| The studies agree with one another | I² = 0% | I² = 0% | No |
| Every study's estimate favors HFNC | 11 of 11 | 8 of 8 | No |
| No single study drives the result (leave one out) | RR 0.59 to 0.63; highest upper limit 0.74 | RR 0.57 to 0.64; highest upper limit 0.78 | No |
| Absolute effect per 1,000 infants treated | 78 fewer failures; 1 avoided per 13 treated | 81 fewer failures; 1 avoided per 13 treated | No |
| Ward-only studies show a benefit | RR 0.59 (0.50 to 0.71), 7 studies | RR 0.58 (0.47 to 0.72), 5 trials | No |
| Emergency-department-only evidence is inconclusive | RR 0.79 (0.53 to 1.17), 2 trials | RR 0.79 (0.53 to 1.17), 2 trials | No |

A statement counts as changed if its direction or statistical support reverses, or if the size of the effect falls outside the confidence interval of the protocol analysis.

The brief's headline figures are still those of the protocol analysis: 0.61 (0.53 to 0.70) from 11 studies. It already quotes the RCT-only estimate in its bottom line and under "How robust is the result?", and that figure, 0.60 (0.51 to 0.72), is the one reported here.

## Study data used

All counts come from the full-text results tables. Weights are from the RCT-only model.

| Study | PMID(s) | Setting | HFNC events/total | Standard events/total | RR (95% CI) | Weight |
|---|---|---|---|---|---|---|
| Mercer 2018 (TIDE-HF) | 99100040; 99100032 | Ward | 45/480 | 86/472 | 0.51 (0.37 to 0.72) | 26.0% |
| Hallworth 2019 | 99100038 | ED + ward | 32/290 | 61/296 | 0.54 (0.36 to 0.80) | 18.9% |
| Okonkwo 2020 | 99100014 | Ward | 18/120 | 30/118 | 0.59 (0.35 to 1.00) | 10.7% |
| Lindqvist 2021 | 99100041 | ED | 14/101 | 22/99 | 0.62 (0.34 to 1.15) | 7.9% |
| Nakamura 2021 | 99100023 | Ward | 9/60 | 11/62 | 0.85 (0.38 to 1.89) | 4.5% |
| Abernathy 2022 | 99100024 | Ward | 10/75 | 16/76 | 0.63 (0.31 to 1.30) | 5.7% |
| Ferreira 2023 | 99100021 | ED | 21/94 | 23/96 | 0.93 (0.56 to 1.57) | 11.0% |
| Delacroix 2024 | 99100007 | Ward | 27/210 | 44/206 | 0.60 (0.39 to 0.93) | 15.4% |

## Sensitivity analyses within the randomized trials

Same model throughout. Rows marked *not valid* only show what a judgment call is worth; they are not alternative estimates.

| Analysis | Studies | Pooled RR (95% CI) | I² | Note |
|---|---|---|---|---|
| **All 8 RCTs** | 8 | 0.60 (0.51 to 0.72) | 0% | This rerun |
| Leave one trial out | 7 | 0.57 to 0.64 (highest upper limit 0.78) | 0% | Lowest without Ferreira 2023, highest without Mercer 2018 (TIDE-HF) |
| Setting: ward only | 5 | 0.58 (0.47 to 0.72) | 0% | Post hoc and exploratory |
| Setting: emergency department only | 2 | 0.79 (0.53 to 1.17) | 0% | Post hoc and exploratory |
| Setting: emergency department and ward | 1 | 0.54 (0.36 to 0.80) | n/a | One trial (Hallworth 2019), not a pooled estimate |
| *Not valid:* Ferreira 2023 with the abstract count (12/94) | 8 | 0.57 (0.48 to 0.68) | 0% | Full text says the abstract count is wrong |
| *Not valid:* TIDE-HF counted twice | 9 | 0.58 (0.50 to 0.68) | 0% | What treating its two reports as two trials would give |
| *Not valid:* retracted trial added (5/100 vs 30/100) | 9 | 0.58 (0.47 to 0.72) | 34% | Retracted data; unverifiable |
| *Not valid:* all three at once | 10 | 0.54 (0.46 to 0.63) | 0% | What pooling every eligible-looking RCT abstract would give |

The setting rows were not planned and rest on very few trials (test for a difference between settings p = 0.33). The two emergency-department-only trials are the same two as in the protocol analysis, so that estimate is identical.

## Judgment calls in this rerun

1. **Which studies count as randomized.** A study is kept only if its full text gives the design as RCT; for all 8 kept, the abstract also reports random assignment and the record is indexed as a randomized controlled trial. The 3 left out describe themselves as cohorts or a non-randomized controlled study. No study was borderline.
2. **Reported alongside the protocol analysis, not in place of it.** The protocol specifies one pooled analysis of both designs, so `pooled_result.md` and `forest_plot.png` are unchanged and remain the protocol result. If the randomized-only analysis is to become the primary one, the protocol deviation should be stated wherever it is reported.
3. **The earlier calls still apply.** The retracted trial (PMID 99100003) is a randomized trial and is still left out; adding it would give 0.58 (0.47 to 0.72) with I² of 34%, a larger distortion than in the protocol analysis because fewer studies dilute it. TIDE-HF (PMIDs 99100040 and 99100032) is counted once. Ferreira 2023 (PMID 99100021) uses the full-text count.
4. **Three randomized trials still cannot be pooled** (PMIDs 99100025, 99100034 and 99100045), because their abstracts say they did not report treatment failure. That gap matters more here, where only randomized evidence is counted.

## Method

- Identical to `pooled_result.md` (log risk ratio; DerSimonian-Laird random effects with τ² truncated at zero; Wald 95% confidence interval; Higgins-Thompson interval for I²), restricted to the studies whose design is RCT.
- Code: `code/rct_only_analysis.py`, which reuses the screening, extraction, checks and model in `code/review_analysis.py` (Python 3.12.5, numpy 2.5.5, scipy 1.18.1, matplotlib 3.11.2). Re-run with `python3 code/rct_only_analysis.py`.
- Cross-check: statsmodels 0.15.0 reproduces Q, the untruncated τ², and the inverse-variance estimate and its standard error (which the DerSimonian-Laird result equals once τ² is truncated to 0).
- Cross-check: for a case with τ² > 0 (the retracted-trial impact check), statsmodels 0.15.0 reproduces the random-effects estimate, its standard error, Q and τ².
