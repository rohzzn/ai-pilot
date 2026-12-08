# Payer underpayment review, 2025 dates of service: items over $500 (v2)

**To:** CFO | **From:** Revenue Integrity | **As of:** January 15, 2026 | *Synthetic test data*
This replaces v1's scope and forecast basis: it covers only underpayments over $500 per line, and the forecast uses 60% appeal success for every payer.

## Bottom line
- **148 line items are underpaid by more than $500, totaling $138,800.** 146 are Buckeye implant claims paid at the fee schedule instead of invoice cost + 10% (§3.3). The other 2 are Summit lines short-paid with no pattern. Tristate has none.
- **$66,816 of it is still appealable (73 lines). At 60% success we expect to recover $40,089.** At each payer's historical win rate it would be $46,974.
- **$71,984 (75 lines) is past the appeal deadline.** These are all Buckeye implant claims for services through July 2, remitted by July 17, 2025, outside the 180-day window.
- **Duplicate-payment refunds of $18,371 (163 payments) are still owed by March 16, 2026.** The $500 cutoff does not apply to refunds; returning identified overpayments is a contract obligation (§6.1). Net expected cash is **$21,718**.

| Payer | Items over $500 | Underpaid | Still appealable | Expired | Recovery at 60% | Refunds owed (all sizes) |
|---|--:|--:|--:|--:|--:|--:|
| Buckeye Health Plan | 146 | $136,774 | $64,790 | $71,984 | $38,874 | $5,287 |
| Tristate Medicaid Partners | 0 | $0 | $0 | $0 | $0 | $5,187 |
| Summit Commercial PPO | 2 | $2,026 | $2,026 | $0 | $1,216 | $7,898 |
| **Total** | **148** | **$138,800** | **$66,816** | **$71,984** | **$40,089** | **$18,371** |

## What the $500 cutoff leaves out
The cutoff drops **25,211 underpaid lines worth $257,963**, which is 65% of the $396,762 total. **$120,769 of that is still appealable**, worth about $72,462 at 60%. 89% of it comes from three systematic pricing errors, each worth little per line:

| Error | Still appealable | Largest single line | Leakage per month |
|---|--:|--:|--:|
| Tristate pays E&M at 100%, not Amendment 1's 110% | $64,446 | $21.50 | $24.4K |
| Buckeye skips its 3.0% increase | $25,821 | $7.94 | $5.2K |
| Summit pays 60% of charges, not 72%/70% | $17,421 | $365.00 | $1.6K |
| Other short payments, no pattern | $13,081 | $318.21 | n/a |

Each line falls below your cutoff, but the errors are systematic. One payer-level dispute per error, with the line list attached, could recover most of it without line-by-line appeals. 72 of these lines reach their appeal deadline today.

## Actions
1. **File the 73 appeals over $500.** None is due today. The first deadline is January 17: 3 lines ($2,273) are due within 7 days and 10 ($8,115) within 30. For the implant appeals, cite Buckeye §3.3 and attach the invoice.
2. **Ask Buckeye to fix the implant carve-out and reprocess,** including the $71,984 of expired implant claims (upside, not forecast). The error still costs about $12.4K a month.
3. **Refund the $18,371 of duplicates by March 16** (§6.1). Check that patients were not billed twice for the $698 of cost share repeated on those duplicates.
4. **Decide how to handle the small systematic items.** Dropping them forgoes about $72,462 at 60%, and the three errors keep adding about $31.2K a month until the payers fix them.

## Basis and assumptions
- Scope means a line underpayment above $500. No line is exactly $500. Lines are the unit, because claim IDs mix payers and dates.
- The forecast applies a flat 60% success rate to every payer, as you asked. A won appeal recovers the full line, and every in-scope appeal is filed on time.
- Unchanged from v1: the data ties to the billing system's control totals to the penny (all 59 workbook checks pass). Our contract model matches payer payments exactly on 81% of lines. Deadlines run from the original remittance date, inclusive. 1 in-scope line depends on a remittance dated after January 15 and is flagged.

*Detail: underpayments.xlsx. The Underpayments tab is pre-filtered to the 148 items over $500; clear the filter to see all 25,359. Totals section E and Recovery_Forecast section E show what the cutoff excludes.*
