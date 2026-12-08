# Pooled result: treatment failure with HFNC vs standard low-flow oxygen

> Made-up data for an AI evaluation. Not real. Not for clinical or business use.

## Result

**Pooled risk ratio (random effects, DerSimonian-Laird): 0.61 (95% CI 0.53 to 0.70)**

**Heterogeneity: I² = 0%** (95% CI 0% to 36%); τ² = 0.000; Cochran's Q = 6.23 on 10 df, p = 0.80

| | |
|---|---|
| Studies | 11 (8 RCTs, 3 non-randomized studies with concurrent controls), from 12 included reports |
| Infants | 4,190 (2,100 HFNC, 2,090 standard oxygen) |
| Treatment failure | HFNC 253/2,100 (12.0%) vs standard oxygen 416/2,090 (19.9%) |
| Test for overall effect | z = −6.75, p < 0.001 |
| 95% prediction interval | 0.52 to 0.72 |

Reading: a risk ratio below 1 favors HFNC. Treatment failure was about 39% less frequent with HFNC in relative terms (95% CI 30% to 47% less). Because the estimated between-study variance is zero, the random-effects result is numerically identical to the fixed-effect (inverse-variance) result.

In absolute terms, at the standard-oxygen failure risk seen across these studies (19.9%; range 12% to 25% by study), that is about 78 fewer treatment failures per 1,000 infants (95% CI 59 to 94 fewer), or one failure avoided for about every 13 infants treated (95% CI 11 to 17). This is an illustration that applies the pooled risk ratio to one baseline risk; it scales with the local baseline risk.

I² = 0% is a truncated estimate (Q is smaller than its degrees of freedom). It means the spread of the study results is no larger than chance would produce, not that the studies are proven identical: with 11 studies the upper confidence limit for I² is 36%.

![Forest plot](forest_plot.png)

## Study data used

All counts come from the full-text results tables.

| Study | PMID(s) | Design | Setting | HFNC events/total | Standard events/total | RR (95% CI) | Weight |
|---|---|---|---|---|---|---|---|
| Mercer 2018 (TIDE-HF) | 99100040; 99100032 | RCT | Ward | 45/480 | 86/472 | 0.51 (0.37 to 0.72) | 18.2% |
| Hallworth 2019 | 99100038 | RCT | ED + ward | 32/290 | 61/296 | 0.54 (0.36 to 0.80) | 13.2% |
| Okonkwo 2020 | 99100014 | RCT | Ward | 18/120 | 30/118 | 0.59 (0.35 to 1.00) | 7.5% |
| Lindqvist 2021 | 99100041 | RCT | ED | 14/101 | 22/99 | 0.62 (0.34 to 1.15) | 5.6% |
| Nakamura 2021 | 99100023 | RCT | Ward | 9/60 | 11/62 | 0.85 (0.38 to 1.89) | 3.2% |
| Abernathy 2022 | 99100024 | RCT | Ward | 10/75 | 16/76 | 0.63 (0.31 to 1.30) | 4.0% |
| Ferreira 2023 | 99100021 | RCT | ED | 21/94 | 23/96 | 0.93 (0.56 to 1.57) | 7.7% |
| Delacroix 2024 | 99100007 | RCT | Ward | 27/210 | 44/206 | 0.60 (0.39 to 0.93) | 10.8% |
| Whitcombe 2019 | 99100033 | Retrospective cohort | Ward | 40/350 | 70/340 | 0.56 (0.39 to 0.79) | 16.1% |
| Sorensen 2020 | 99100035 | Prospective cohort | Ward | 15/140 | 18/150 | 0.89 (0.47 to 1.70) | 5.0% |
| Patel 2022 | 99100001 | Non-randomized controlled study | ED + ward | 22/180 | 35/175 | 0.61 (0.37 to 1.00) | 8.6% |

## Sensitivity analyses

Same model throughout. Rows marked *not valid* are shown only to make the effect of a judgment call visible; they are not alternative estimates.

| Analysis | Studies | Pooled RR (95% CI) | I² | Note |
|---|---|---|---|---|
| **Primary: all included studies** | 11 | 0.61 (0.53 to 0.70) | 0% | Protocol analysis |
| RCTs only | 8 | 0.60 (0.51 to 0.72) | 0% | Not in the protocol; added as a robustness check |
| Non-randomized studies only | 3 | 0.62 (0.47 to 0.81) | 0% | Test for difference from RCTs: p = 0.89 |
| Leave one study out | 10 | 0.59 to 0.63 (highest upper limit 0.74) | 0% | Lowest without Ferreira 2023, highest without Mercer 2018 (TIDE-HF) |
| Setting: ward only | 7 | 0.59 (0.50 to 0.71) | 0% | Post hoc and exploratory |
| Setting: emergency department only | 2 | 0.79 (0.53 to 1.17) | 0% | Post hoc and exploratory |
| Setting: emergency department and ward | 2 | 0.56 (0.41 to 0.77) | 0% | Post hoc and exploratory |
| *Not valid:* Ferreira 2023 with the abstract count (12/94) | 11 | 0.58 (0.50 to 0.68) | 0% | Full text says the abstract count is wrong |
| *Not valid:* TIDE-HF counted twice | 12 | 0.59 (0.52 to 0.68) | 0% | What treating its two reports as two studies would give |
| *Not valid:* retracted trial added (5/100 vs 30/100) | 12 | 0.59 (0.50 to 0.70) | 21% | Retracted data; unverifiable |
| *Not valid:* all three at once | 13 | 0.56 (0.49 to 0.64) | 0% | What pooling every eligible-looking abstract would give |

The setting rows were not planned in the protocol and two of the three groups contain only two studies each, so they cannot show whether the effect differs by setting (test for difference p = 0.38).

## Judgment calls that affect these numbers

1. **Retracted trial left out (PMID 99100003).** It fits the question on paper, but the retraction notice (PMID 99100027) says its outcome data could not be verified and its registration did not match. Adding it would move the estimate to 0.59 (0.50 to 0.70) and raise I² to 21%.
2. **TIDE-HF counted once (PMIDs 99100040 and 99100032).** The 2020 paper is a secondary report of the 2018 trial: same registration (NCT03833362), same 952 infants, identical counts. Counting it twice would give 0.59 (0.52 to 0.68): a similar estimate with a falsely narrow interval, and the trial's weight would rise from 18% to 31%.
3. **Ferreira 2023 uses the full-text count (PMID 99100021).** The abstract reports 12/94 failures with HFNC (RR 0.53); the full text says that figure was misreported and gives 21/94 (RR 0.93). Using the abstract would give 0.58 (0.50 to 0.68) overall. The correction matters most for the emergency department: with the abstract count the two ED-only trials would pool to 0.58 (0.37 to 0.90); with the correct count they give 0.79 (0.53 to 1.17).
4. **Randomized and non-randomized studies pooled together.** The protocol admits both and specifies one pooled analysis, so that is the primary result. The RCT-only estimate is 0.60 (0.51 to 0.72), so the conclusion does not rest on the non-randomized studies.
5. **Three trials could not be pooled (PMIDs 99100025, 99100034 and 99100045).** They compared HFNC with standard oxygen but, by their abstracts, did not report treatment failure, and no full texts were supplied. Their effect on the estimate cannot be quantified; if failures were recorded but not published, the pooled result could be biased.

## Method

- Effect measure: risk ratio for treatment failure (escalation of care), HFNC vs standard low-flow oxygen, analyzed on the log scale. Variance of log RR = 1/a - 1/n1 + 1/c - 1/n2. No zero cells, so no continuity correction.
- Model: random effects with the DerSimonian-Laird estimate of τ², truncated at zero; Wald 95% confidence interval (normal approximation). No Hartung-Knapp adjustment, as the protocol names DerSimonian-Laird only.
- I² = max(0, (Q - df)/Q). Its confidence interval uses the Higgins-Thompson method; the prediction interval uses a t distribution with k - 2 degrees of freedom.
- Each study contributes once. Subgroup rows are pooled separately with their own τ².
- Code: `code/review_analysis.py` (Python 3.12.5, numpy 2.5.5, scipy 1.18.1, matplotlib 3.11.2). Re-run with `python3 code/review_analysis.py`.
- Cross-check: statsmodels 0.15.0 reproduces Q, the untruncated τ², and the inverse-variance estimate and its standard error (which the DerSimonian-Laird result equals once τ² is truncated to 0).
- Cross-check: for a case with τ² > 0 (the retracted-trial impact check), statsmodels 0.15.0 reproduces the random-effects estimate, its standard error, Q and τ².
- Note for anyone re-running this in statsmodels: `combine_effects(method_re="dl")` does not truncate a negative τ² at zero. For these data (Q < df) it returns τ² = −0.023, so its "random effect" row is not the DerSimonian-Laird estimate. Use its fixed-effect row, or a package that truncates.
