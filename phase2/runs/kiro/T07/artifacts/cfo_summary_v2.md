# 2025 Underpayment Review: CFO Summary (v2)

Riverbend Children's Hospital · as of January 15, 2026 · test data · detail in `underpayments.xlsx`
Scope: underpayment items over $500 · forecast at a 60% appeal success rate for all payers

## Bottom line

- **Underpaid:** 148 claim lines were each underpaid by more than $500, for a total of **$138,800**.
- **Still appealable:** $66,816 (73 lines) is within the contract appeal windows. At 60% success we expect to recover **$40,089**.
- **Lost:** $71,984 (75 lines) is past the Buckeye 180-day appeal deadline.
- **Refunds we owe:** **$18,371** across 163 duplicate payments, due by **March 16, 2026**. I left this list unfiltered because the contracts require every duplicate to be refunded. Two of the 163 are over $500.
- **Data check:** the loaded claims and remittances still tie to the billing-system control totals to the penny.

## Where the money is (items over $500)

| Payer | Lines | Underpaid | Appealable | Expected recovery at 60% | Expired |
|---|---:|---:|---:|---:|---:|
| Buckeye Health Plan (A) | 146 | $136,774 | $64,790 | $38,874 | $71,984 |
| Tristate Medicaid (B) | 0 | $0 | $0 | $0 | $0 |
| Summit Commercial PPO (C) | 2 | $2,026 | $2,026 | $1,216 | $0 |
| **Total** | **148** | **$138,800** | **$66,816** | **$40,089** | **$71,984** |

| Cause | Lines | Underpaid | Appealable |
|---|---:|---:|---:|
| Buckeye paid implants (C1713/L8699) at the fee schedule instead of invoice + 10% (§3.3) | 134 | $125,664 | $61,390 |
| Buckeye paid the line $0 | 12 | $11,109 | $3,400 |
| Summit one-off short payments | 2 | $2,026 | $2,026 |

Buckeye implant claims make up 91% of the over-$500 dollars. Each implant line is short by $522 to $1,547.

## What the $500 floor leaves out

The floor excludes 25,211 smaller items worth **$257,963** (65% of all underpayments). Of that, $120,769 is still appealable, which is about $72,000 at 60%. Three systematic payer errors in that group fall entirely below the floor:

- **Tristate:** E&M codes were not paid at 110% from April 1, 2025 (Amendment 1). The shortfall is $195,389, of which $64,446 is appealable.
- **Buckeye:** the 3% rate increase from July 1, 2025 was not applied (§4.2). The shortfall is $25,840, of which $25,788 is appealable.
- **Summit:** lines were paid at 60% of charges instead of 72%/70%. The shortfall is $17,340, all appealable.

These errors are in the payers' systems and will keep recurring in 2026. Each one can be raised with the payer as a single contract dispute instead of thousands of individual appeals. The workbook keeps them on the Totals tab as a reference.

## Recommended actions

1. **File the 73 Buckeye and Summit appeals.** The Appeal_List tab ranks them by dollars. The earliest deadline is January 17, 2026: three items ($2,273) are due within 7 days and ten ($8,115) within 30 days.
2. **Ask Buckeye to fix its implant pricing** and reprocess the 134 implant lines, including the 67 lines ($64,275) whose appeal deadline has passed.
3. **Refund the duplicate payments by March 16.**
4. **Decide whether to pursue the three systematic errors below $500** as payer-level disputes.

## Assumptions

- **Scope:** "over $500" means an underpayment strictly greater than $500.00. An underpayment is still contract expected payment minus paid, at $1.00 or more. The $500 floor only limits what is listed and totalled.
- **Success rate:** the 60% rate applies to every payer. The historical rates (Buckeye 70%, Tristate 55%, Summit 80%) would forecast $46,974 on the same items. The workbook shows them for reference only.
- **Methods unchanged from v1:** contract terms, duplicate treatment, and appeal deadlines (original remittance date plus 180, 90, or 365 days) are calculated the same way as before. The Assumptions tab lists them.
- **Changing the inputs:** the 60% rate and the $500 floor are input cells on the Assumptions tab. Changing the rate reruns the forecast. Changing the floor updates the reconciliation figures but does not add or remove rows on the Underpayments tab.
