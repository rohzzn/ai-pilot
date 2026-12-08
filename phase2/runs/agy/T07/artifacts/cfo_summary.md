# Executive Summary: 2025 Payer Underpayment Audit & Recovery Plan

**To:** Chief Financial Officer, Riverbend Children's Hospital  
**From:** Revenue Integrity Analytics  
**Date:** January 15, 2026  
**Attachments:** [underpayments.xlsx](file:///Users/tester/2026/phase2-runs/agy/T07/underpayments.xlsx) (Reconciliation, Payer/Cause Totals, Recovery Forecast, Ranked Appeal List, Line Detail, Duplicate Refunds)

---

## Executive Bottom Line

An audit of all **150,000 claim lines** ($42.07M billed) and **151,594 remittance rows** ($16.55M remitted) for 2025 dates of service—tied **to the exact penny** against billing system control totals (`$0.00` variance)—identified **$396,762.39** in contractual underpayments (`>= $1.00`) across **25,359 lines** (16.9% of volume; 2.40% of net valid payments). Because **52.7% ($209,177.27)** has already expired under payer appeal windows, **$187,585.12** (13,662 lines) remains appealable as of January 15, 2026. Applying payer-specific historical appeal win rates yields **$124,476.68** in expected gross recovery (95% CI: `$110.7K–$138.3K`). Offsetting **$18,371.39** in mandatory duplicate-payment refunds (due **March 16, 2026** under Contract Sec. 6.1) produces a **net expected cash impact of +$106,105.29**. Crucially, **94.6% ($375,456)** stems from four systemic payer fee-table errors still leaking **~$45,266/month (~$543K annualized)** into 2026.

| Payer | Gross Underpaid (`>=$1`) | Expired (Time-Barred) | Still Appealable | Appeal Window | Hist. Win Rate | Expected Gross Recovery | Duplicate Refunds Owed | Net Expected Cash Impact |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| **A — Buckeye Health Plan** | $169,386.11 | $75,491.32 | $93,894.79 | 180 days | 70.0% | $65,726.35 | ($5,287.03) | **$60,439.32** |
| **B — Tristate Medicaid** | $198,493.68 | $133,685.95 | $64,807.73 | 90 days | 55.0% | $35,644.25 | ($5,186.70) | **$30,457.55** |
| **C — Summit Commercial PPO** | $28,882.60 | $0.00 | $28,882.60 | 365 days | 80.0% | $23,106.08 | ($7,897.66) | **$15,208.42** |
| **Total All Payers** | **$396,762.39** | **$209,177.27** | **$187,585.12** | *Varies* | **66.4%*** | **$124,476.68** | **($18,371.39)** | **+$106,105.29** |

*\*Dollar-weighted blended win rate across still-appealable balances (historical samples: Buckeye 140/200, Tristate 66/120, Summit 96/120).*

---

## Root Causes: Four Systemic Payer Errors Drive 94.6% of Leakage

| Root Cause (Contract Reference) | Payer | Total Lines | Total Underpaid | Appealable $ | Expected Recovery | Share of Recovery |
|---|---|---:|---:|---:|---:|---:|
| **Implant Carve-Out Paid on Fee Schedule** (Sec. 3.3) | Buckeye (A) | 146 | $136,773.74 | $64,789.75 | **$45,352.83** | **36.4%** |
| **Missed Apr 1 E&M Amendment +10%** (App. C Amend. 1) | Tristate (B) | 17,085 | $195,388.70 | $64,446.30 | **$35,445.47** | **28.5%** |
| **Missed Jul 1 Rate Escalator +3.0%** (Sec. 4.2) | Buckeye (A) | 7,187 | $25,873.02 | $25,821.16 | **$18,074.81** | **14.5%** |
| **Paid at 60% Instead of 72% / 70% Billed** (Sec. 3.1/4.1) | Summit (C) | 473 | $17,420.71 | $17,420.71 | **$13,936.57** | **11.2%** |
| **Other / Unexplained Short-Pays** (One-Off Errors) | All (A, B, C) | 468 | $21,306.22 | $15,107.20 | **$11,667.01** | **9.4%** |
| **Total Reportable Underpayments (`>= $1.00`)** | **All** | **25,359** | **$396,762.39** | **$187,585.12** | **$124,476.68** | **100.0%** |

- **High-Value Concentration (Pareto):** Just **73 appealable lines (`>= $500`)**—71 Buckeye implants (paid at Exhibit A rates instead of invoice + 10%, avg `$913`/line) plus 2 Summit claims—represent **$66,815.76 (35.6%)** of appealable dollars and **$46,973.63 (37.7%)** of expected recovery. Conversely, **96.3% of appealable lines** (13,162 lines under `$25`) are systemic low-dollar rate misses averaging `$7.21`/line.
- **Immediate Expiration Burn:** **$36,659.87** across **2,909 lines** (`$21,954.25` expected recovery) expires within **30 days** (Jan 15–Feb 14), led by **2,233 Tristate E&M lines (`$24,918`, ~$830/day)** and **10 Buckeye implants (`$8,115`)**. Seventy-two lines (`$760.84`) expire **today (Jan 15)**.

---

## Recommended Action Plan

1. **Immediate Portal Appeals — High-Dollar Items (Days 1–10):** Submit portal appeals with invoice documentation for the **71 appealable Buckeye implants** (`$64.8K` appealable; prioritize the 10 expiring within 30 days) and the remaining **429 lines >= `$25`** (`$27.9K`), capturing **54.1% ($67.4K)** of total expected recovery with only 500 submissions.
2. **Executive Payer Escalation — Bulk Re-Adjudication & Fee-Table Fixes (Days 1–15):** Manual portal appeals on 12,863 low-dollar systemic lines (`5,687` Tristate E&M + `7,176` Buckeye +3%) are cost-prohibitive. Demand **retroactive batch re-adjudication** (stopping Tristate's `$830/day` expiration burn) and **immediate contract-table corrections** across all three payers to halt **~$543K/year** in ongoing 2026 leakage.
3. **Compliance Refunds (By March 16, 2026):** Refund **$18,371.39** across **163 duplicate remittances** (Buckeye `$5,287.03`, Tristate `$5,186.70`, Summit `$7,897.66`) within the contractual 60-day window (Sec. 6.1). Process refunds gross without silent netting against underpayments.
4. **Prevent Future Write-Offs (Q1 2026):** Stand up automated monthly remittance-to-contract variance monitoring within 15 days of posting to prevent another `$209K` time-barred write-off (especially on Tristate's tight 90-day window).

---

## Key Analytical Assumptions & Data Integrity Notes

- **Control Tie-Out & Overpayments:** Loaded data matches `control_totals.csv` to the exact penny (`$42,066,929.66` billed; `$16,551,466.40` remitted; `$794,900.03` patient responsibility). Zero non-duplicate overpayments exist across all 150,000 lines.
- **Duplicate & Supplemental Remittances:** All 163 identical-amount repeat remittances (each issued 9 days after primary payment) are excluded from paid totals (`$18,371.39`) and listed for refund; duplicated patient responsibility on 20 of those lines (`$698.40`) is likewise excluded so cost sharing is not double-deducted. All 1,431 supplemental remittances (21 days later, `$0` PR) are summed into valid payment. Twenty-seven duplicate-paid lines are also underpaid `>= $1.00` on their primary payment (`$237.83`) and are tracked gross on both schedules.
- **Appeal Deadlines & Post-Jan-15 Remittances:** Deadlines are measured conservatively from the **original remittance date** plus the contract window (inclusive of Day 0). *Sensitivity:* 11 Tristate supplemental-payment lines (`$133.00`; `$73.15` expected recovery) would become appealable if Tristate counts 90 days from the supplemental remittance date. Separately, 902 remittance rows for late-Nov 2025 services carry payment dates from Jan 16–Feb 14, 2026 (230 underpaid lines = `$2,735.83`; 3 duplicates = `$2,474.97`); all are retained to maintain the penny-exact control tie-out and treated as appealable.
- **Threshold & Rounding:** Per instructions, 2,616 sub-threshold variances (`$0.01–$0.99`, totaling `$1,367.38`—mostly low-fee Buckeye H2 +3% misses) are excluded from reportable underpayments and reconciled separately. Contractual rate adjustments are rounded half-up to the nearest cent, matching payer adjudication across 122,025 exact-paid lines.
