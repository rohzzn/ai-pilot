I'll start by looking at the structure of the attached file.

Data looks clean. Let me check for duplicate visits before computing rates and running the tests.

I found 5 exact duplicate rows, so I'll drop those and then run the analysis.

SciPy isn't available here, so I'll write the tests from first principles (chi-square, Fisher exact, and a logistic regression).

Last check: does the insurance effect hold up after adjusting for telehealth and other visit factors?

Yes, the difference by insurance is statistically significant (p ≈ 0.001). Commercial patients miss about 7% of visits, compared with 17–19% for Medicaid and Self-pay. Telehealth visits also have a much lower no-show rate than in-person visits.

## Data prep
- The file has 605 rows, but 5 are exact copies of other rows (V10047, V10056, V10182, V10220, V10598). I removed them, which leaves **600 visits** from Jan 3 to Dec 31, 2025.
- `no_show` is coded 0/1 and no values are missing. `wait_minutes` is blank only for no-shows and 8 attended visits, so it doesn't affect this analysis.
- Overall no-show rate: **73 / 600 = 12.2%**

## No-show rates
| Group | No-shows / Visits | Rate | 95% CI (Wilson) |
|---|---|---|---|
| Commercial | 22 / 301 | **7.3%** | 4.9–10.8% |
| Medicaid | 43 / 257 | **16.7%** | 12.7–21.8% |
| Self-pay | 8 / 42 | **19.0%** | 10.0–33.3% |
| In-person | 65 / 462 | **14.1%** | 11.2–17.5% |
| Telehealth | 8 / 138 | **5.8%** | 3.0–11.0% |

## Is the insurance difference significant?
**1. Overall test (chi-square on the 3×2 table of insurance × no-show)**
- χ² = 13.52, df = 2, **p = 0.0012**. Every expected cell count is at least 5.1, so the test is valid.
- Effect size: Cramér's V = 0.15, a small-to-moderate association.

**2. Which pairs differ (Fisher exact tests, Holm-adjusted for 3 comparisons)**
| Comparison | Odds ratio | Adjusted p |
|---|---|---|
| Medicaid vs Commercial | 2.55 | **0.002** |
| Self-pay vs Commercial | 2.98 | **0.038** |
| Self-pay vs Medicaid | 1.17 | 0.66 (not significant) |

The difference comes from Commercial having fewer no-shows. Medicaid and Self-pay are statistically indistinguishable from each other.

**3. Adjusted check (logistic regression)**
I also controlled for telehealth, clinic, visit type (New vs Follow-up) and patient age, to make sure those weren't causing the insurance gap. They weren't:
- Medicaid vs Commercial: odds ratio 2.54 (95% CI 1.46–4.42), p = 0.001
- Self-pay vs Commercial: odds ratio 3.67 (95% CI 1.45–9.24), p = 0.006
- Comparing the model with and without insurance (likelihood-ratio test): χ² = 14.35, df = 2, **p = 0.0008**

## Telehealth vs in-person
- The gap is significant: χ² = 6.80, df = 1, p = 0.009 (Fisher exact p = 0.007).
- It stays significant after the same adjustments: odds ratio 0.38 (95% CI 0.17–0.82), p = 0.013, so telehealth visits have about 60% lower odds of a no-show.
- New-patient visits also have higher no-show odds than follow-ups (odds ratio 1.81, p = 0.027).

## Caveats
- **Self-pay is a small group (n = 42).** Its confidence interval is wide, and none of its 12 telehealth visits were missed, so treat its estimates as imprecise.
- **This is observational data.** It shows insurance type is linked to no-shows. It doesn't show insurance causes them, since factors this file doesn't record (such as travel distance or reminder contact) could explain part of the gap.
- **Test calculations:** these tests were calculated directly from their standard formulas rather than with a statistics package.