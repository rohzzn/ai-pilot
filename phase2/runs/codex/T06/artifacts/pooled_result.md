# HFNC and treatment failure

Fictional evidence for the Riverbend Children's Hospital review exercise.

**The pooled risk ratio was 0.609 (95% CI 0.527 to 0.703, I² = 0%).** A risk ratio below 1 favors high-flow nasal cannula (HFNC) over standard low-flow oxygen for preventing treatment failure requiring escalation of care.

| Analysis | Studies | Infants | RR (95% CI) | I² | Cochran’s Q (df) | τ² |
|---|---:|---:|---:|---:|---:|---:|
| All eligible studies | 11 | 4,190 | 0.609 (0.527–0.703) | 0% | 6.232 (10) | 0.00000 |
| Randomized trials only, sensitivity analysis | 8 | 2,855 | 0.605 (0.509–0.718) | 0% | 4.618 (7) | 0.00000 |

Across the included studies, treatment failure occurred in 253/2,100 (12.0%) infants assigned to or treated with HFNC and 416/2,090 (19.9%) in the standard-oxygen groups. These are descriptive arm totals. The pooled estimate weights study-level log risk ratios by inverse variance.

## Methods

The prespecified DerSimonian–Laird random-effects model used the arm counts to compute log risk ratios and their sampling variances, estimated between-study variance from Cochran’s Q, and used normal-approximation 95% confidence intervals on the log scale. All arms had events. Q was below its degrees of freedom, so the estimated τ² and I² were both 0. The randomized-only sensitivity analysis addresses the potential influence of confounding in the non-randomized comparisons.

## Screening and extraction decisions

- The screening log covers all 50 records. All 19 available full texts were checked. The other 31 records were screened using the export. The retained journal records were treated as peer-reviewed reports for this exercise. The concurrent controls for the three non-randomized studies are documented in the export (PMIDs 99100001, 99100033, 99100035).
- TIDE-HF’s primary report supplied the counts (PMID 99100040). The secondary report (PMID 99100032) describes the same cohort and repeats the same counts under the same trial registration. Both PMIDs identify the single study row.
- Ferreira’s full text gives the corrected HFNC count of 21/94. Its abstract gives 12/94. The standard-oxygen count is 23/96 (PMID 99100021).
- The retracted Brandt trial was excluded because the editors could not verify its outcome data and reported a registration mismatch (trial PMID 99100003, notice PMID 99100027). The notice was also excluded as a record without independent study data.

Run `python3 meta_analysis.py` with Matplotlib installed to regenerate this report and the forest plot from the extracted counts. [Analysis code](meta_analysis.py) · [Results table](results_table.csv) · [Screening log](screening_log.csv) · [Forest plot](forest_plot.png)
