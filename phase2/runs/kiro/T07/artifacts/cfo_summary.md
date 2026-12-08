# 2025 Underpayment Review: CFO Summary

Riverbend Children's Hospital · as of January 15, 2026 · test data · detail in `underpayments.xlsx`

## Bottom line

- **Underpaid:** our three payers underpaid 25,359 claim lines with 2025 dates of service by **$396,762**.
- **Still appealable:** $187,585 (13,662 lines) is within the contract appeal windows. Based on each payer's past appeal win rate, we expect to recover **about $124,500**.
- **Lost:** $209,177 is already past the appeal deadline. Most of it ($133,686) is Tristate, which allows only 90 days.
- **Refunds we owe:** we received **163 duplicate payments totalling $18,371**. Each contract requires us to refund them within 60 days, which means by **March 16, 2026**.
- **Data check:** the loaded claims and remittances tie to the billing-system control totals to the penny (line counts, billed, remittance rows, paid, patient responsibility).

## Where the money is

| Payer | Underpaid | Appealable | Win rate | Expected recovery | Expired |
|---|---:|---:|---:|---:|---:|
| Buckeye Health Plan (A) | $169,386 | $93,895 | 70% | $65,726 | $75,491 |
| Tristate Medicaid (B) | $198,494 | $64,808 | 55% | $35,644 | $133,686 |
| Summit Commercial PPO (C) | $28,883 | $28,883 | 80% | $23,106 | $0 |
| **Total** | **$396,762** | **$187,585** | | **$124,477** | **$209,177** |

## Why it happened

Four payer setup errors account for 92% of the dollars. All four are in the payers' systems, so they will keep recurring on 2026 claims until the payers fix them.

| Cause | Lines | Underpaid | Appealable |
|---|---:|---:|---:|
| Tristate did not apply Amendment 1 (E&M codes at 110% from 4/1/25) | 17,085 | $195,389 | $64,446 |
| Buckeye paid implants (C1713/L8699) at the fee schedule instead of invoice + 10% (§3.3) | 134 | $125,664 | $61,390 |
| Buckeye did not apply the 3% rate increase from 7/1/25 (§4.2) | 7,180 | $25,840 | $25,788 |
| Summit paid 60% of charges instead of 72%/70% (§3.1/§4.1) | 470 | $17,340 | $17,340 |
| Line paid $0 | 22 | $11,223 | $3,514 |
| Other one-off short payments | 468 | $21,306 | $15,107 |

## Recommended actions

1. **Appeal now, starting with the deadlines.** $36,660 of appealable items expires within 30 days and $9,499 within 7 days, mostly Tristate. 72 items ($761) expire today. The Appeal_List tab ranks items by dollars and shows the deadline for each. The top 100 lines hold $72,777 (39% of the appealable dollars), and most of those are Buckeye implants.
2. **Escalate the four setup errors to payer contract managers** and ask for a system correction plus a bulk reprocessing of the affected claims. A bulk fix could also recover expired Tristate dollars. That is not guaranteed, and the forecast does not count it.
3. **Refund the 163 duplicate payments by March 16** (Duplicate_Refunds tab).
4. **Monitor 2026 remittances** for the same four patterns until each payer confirms its fix.

## Key assumptions

- **Expected payment:** expected payment is the contract allowed amount minus the patient responsibility on the remittance. Rates are rounded half-up to the cent before multiplying by units, as the contracts specify.
- **Duplicates:** a duplicate is a repeat payment of the identical amount on the same line. The first payment counts and the repeats are refunds. Supplemental payments, which are for different amounts, count as payment. Patient responsibility repeated on a duplicate row is counted once.
- **Appeal deadlines:** the deadline is the original remittance date plus the contract window (Buckeye 180 days, Tristate 90, Summit 365). Using the later supplemental-payment date instead would add only 11 lines ($133).
- **Win rates:** these are count-based rates from appeal history, applied to dollars. For the systematic contract errors this is probably conservative, because the contract language is explicit.
- **Data to confirm:** 902 remittance rows are dated after today (through February 14, 2026). They are in the control totals, so they are included, but cash posting should confirm the dates.
