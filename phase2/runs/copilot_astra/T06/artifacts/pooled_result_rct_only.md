# RCT-only analysis: escalation of care

> **FICTIONAL TEST DATA — NOT FOR CLINICAL OR BUSINESS USE.**

Across **8 randomized trials (2,855 children younger than 24 months with bronchiolitis in emergency departments or wards)**, treatment failure (escalation of care) occurred in 176/1,430 (12.31%) on high-flow nasal cannula (HFNC) and 293/1,425 (20.56%) on standard low-flow oxygen. The pooled HFNC-to-standard risk ratio was **0.60454 (95% CI 0.50903–0.71797)**, about 40% fewer escalations in relative terms. At the observed standard-arm risk (206/1,000), this illustrates 81 fewer per 1,000 (58–101 fewer), holding that baseline fixed; this is not a pooled risk difference.

**Comparison.** The original 11-study result was RR 0.60855 (95% CI 0.52687–0.70289), I² = 0%. The trial-only interval is slightly wider, but the direction and interpretation are unchanged: fewer escalations with HFNC in this fictional evidence.

**Method.** Pooled study log RRs, not the crude ratio of the arm totals. For HFNC `a/n` and standard `c/m`, variance is `1/a − 1/n + 1/c − 1/m`; random-effects weights are `1/(variance + τ²)`. DerSimonian–Laird τ² and Q-based I² are floored at zero; intervals use a two-sided normal Wald 95% CI. Q = 4.61818, df = 7 (Q/df = 0.660), I² = 0%, τ² = 0 (log-RR variance). Q is below df; this does not establish identical effects or identical escalation thresholds.

**Evidence counted.** Primary PMIDs: 99100007, 99100014, 99100021, 99100023, 99100024, 99100038, 99100040, 99100041. Ferreira uses the corrected full-text count 21/94 versus 23/96, not the abstract's 12/94. Mercer 2018 (TIDE-HF) counts once: 99100032 is a secondary report of 99100040 (same participants, events and registration NCT03833362). Dropped the concurrent nonrandomized studies Patel (99100001), Whitcombe (99100033) and Sorensen (99100035). Brandt (99100003) and its retraction notice (99100027) remain excluded: the data could not be verified and the registration did not match.

**Reproduce locally:** run `python rct_only_portable.py` with the supplied `results_table.csv`, or alone to use the embedded eight trial rows. No network access is needed.
