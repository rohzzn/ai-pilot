# HFNC and treatment failure in randomized trials

Fictional evidence for the Riverbend Children's Hospital review exercise.

Across 8 randomized trials (2,855 infants), the pooled risk ratio for treatment failure requiring escalation of care was **0.605 (95% CI 0.509 to 0.718, I² = 0%)** for high-flow nasal cannula (HFNC) versus standard low-flow oxygen.

| Group | Failures / infants | Observed risk |
|---|---:|---:|
| HFNC | 176/1,430 | 12.3% |
| Standard low-flow oxygen | 293/1,425 | 20.6% |

The prespecified DerSimonian–Laird random-effects model pooled study-level log risk ratios with inverse-variance weights and normal-approximation 95% confidence intervals. All arms had events. Cochran’s Q was 4.618 on 7 degrees of freedom, yielding τ² = 0.00000.

The design restriction removed three non-randomized comparisons (PMIDs 99100001, 99100033, and 99100035). TIDE-HF contributed one comparison (PMIDs 99100040 and 99100032). Ferreira’s full text supplied the corrected HFNC count of 21/94 (PMID 99100021). The Brandt trial was excluded after retraction (trial PMID 99100003, notice PMID 99100027).

Run `python3 meta_analysis.py --rct-only` with Matplotlib installed to regenerate the report and plot. [Analysis code](meta_analysis.py) · [Results table](results_table.csv) · [Forest plot](forest_plot_rct_only.png)
