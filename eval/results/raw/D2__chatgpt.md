## Results

**No-show rates differed significantly by insurance type** (Pearson χ² = 13.52, df = 2, **p = 0.00116**). Telehealth visits also had a lower observed no-show rate than in-person visits: **5.8% versus 14.1%**.

The file contained 605 rows, including **5 exact duplicate records with repeated visit IDs**. I removed those duplicate copies, leaving **600 unique visits and 73 no-shows**, for an overall rate of **12.2%**. No values were missing for insurance, telehealth, or no-show status.

### No-show rate by insurance

| Insurance | No-shows / visits | No-show rate | 95% confidence interval |
|---|---:|---:|---:|
| Commercial | 22 / 301 | **7.3%** | 4.9%–10.8% |
| Medicaid | 43 / 257 | **16.7%** | 12.7%–21.8% |
| Self-pay | 8 / 42 | **19.0%** | 10.0%–33.3% |

Compared with Commercial insurance, the observed rate was **9.4 percentage points higher for Medicaid** and **11.7 percentage points higher for Self-pay**. The Self-pay estimate is less precise because that group has only 42 visits.

### No-show rate by visit modality

I interpreted `telehealth = 1` as telehealth and `telehealth = 0` as in-person.

| Visit modality | No-shows / visits | No-show rate | 95% confidence interval |
|---|---:|---:|---:|
| Telehealth | 8 / 138 | **5.8%** | 3.0%–11.0% |
| In-person | 65 / 462 | **14.1%** | 11.2%–17.5% |

Telehealth’s observed rate was **8.3 percentage points lower**. This unadjusted modality difference was also statistically significant: Pearson χ² = 6.80, df = 1, **p = 0.00909**.

## Method and statistical significance

**Rate calculation.** For each group, I calculated:

\[
\text{No-show rate}=\frac{\text{visits with no\_show = 1}}{\text{all unique visits in the group}}\times100\%.
\]

The confidence intervals above are **95% Wilson binomial intervals**. Missing `wait_minutes` values did not affect this analysis; wait time was not required.

**Overall insurance test.** I tested the null hypothesis that all three insurance groups have the same no-show probability, using a **3 × 2 contingency table**: insurance type × no-show status. The observed counts were Commercial **22 no-shows / 279 non-no-shows**, Medicaid **43 / 214**, and Self-pay **8 / 34**.

Expected counts were calculated as \(E=(\text{row total}\times\text{column total})/600\), followed by:

\[
\chi^2=\sum\frac{(O-E)^2}{E}=13.5188,\qquad df=(3-1)(2-1)=2.
\]

The smallest expected count was **5.11**, meeting the usual expected-count criterion for this test. At a significance threshold of **0.05**, p = 0.00116 provides evidence that **at least one insurance group differs**.

**Which insurance groups differ?** I followed the overall test with two-sided Fisher’s exact tests, using a **Holm correction across all three pairwise comparisons**.

| Insurance comparison | Holm-adjusted p-value | Significant at 0.05? |
|---|---:|---|
| Medicaid vs Commercial | **0.00247** | Yes |
| Self-pay vs Commercial | **0.03835** | Yes |
| Self-pay vs Medicaid | **0.66352** | No |

Thus, both Medicaid and Self-pay had significantly higher observed no-show rates than Commercial insurance. There was insufficient evidence of a difference between Medicaid and Self-pay.

**Interpretation limits.** These are unadjusted, visit-level associations—not evidence that insurance or modality causes no-shows. The tests assume independent visits; the file has no patient identifier to account for repeat visits by the same patient. The denominator includes all recorded unique visits, since the file does not separately identify cancellations. Keeping the five duplicate rows produced the same insurance significance conclusion (p = 0.00114).

no_show_analysis.py[Download the reproducible Python analysis](sandbox:/mnt/data/no_show_analysis.py), including data checks, confidence intervals, tests, and duplicate sensitivity analysis.

Which follow-up would be more useful: an **adjusted model** or an **insurance-by-modality breakdown**?