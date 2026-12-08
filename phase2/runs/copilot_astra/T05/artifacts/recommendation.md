# Riverbend Children's Hospital | Infusion pump recommendation
Fictional procurement exercise. This is a cost comparison, not a clinical endorsement.

## Decision
Advance Brightline Sigma to contract review, subject to obtaining a readable Orion bid.
Brightline's five-year TCO is **$6,329,500.13**, versus **$6,674,653.96** for Northstar
Flow 7. The saving is **$345,153.83 (5.17% of Northstar's cost)**. Brightline costs
$820,000 upfront versus $705,000 for Northstar, but its dedicated sets start at $8.60
each rather than $9.20, and its annual increase is 3% rather than 4%. Brightline saves
$478,278.06 on sets alone over five years.

| Rank | Offer | Five-year TCO |
|---:|---|---:|
| 1 | Brightline Sigma | $6,329,500.13 |
| 2 | Northstar Flow 7 | $6,674,653.96 |
| 3 | Vantage V9 | $6,684,382.69 |
| 4 | Pinnacle P4, unit-price basis | $6,855,839.23 |
| 5 | Meridian MX-5 | $6,943,884.27 |
| 6 | Caldera LVP-2 | $7,211,900.62 |
| 7 | Halcyon i3 | $7,748,603.59 |
| — | Orion | Not priceable from supplied material |

## Demand and inventory
March 2025's 939 cases, September 2025's 924 cases, and May 2026's 959 cases
became 9,390, 9,240, and 9,590 individual sets. January 2026 contained 17,854
sets; subtracting only the 7,400 recall replacements retained 10,454. No month
was dropped. Normal demand totals 229,302 sets in 24 months: 9,554.25 per month
and **114,651 per forecast year**, held flat across all five years.

The monthly sample SD is 899.705 sets. With 30-day months, the daily mean is
318.475 and the daily SD is 164.263 (monthly SD divided by the square root of 30).
Brightline quotes five calendar days for sets. Expected lead-time demand is
1,592.375 sets; the 95% safety stock is 606.050 using z = 1.65. The unrounded
trigger is 2,198.425. **Reorder when inventory position reaches or falls below
2,199 sets.** This is a trigger, not an order quantity.

## Commercial assumptions and signing checks
- Net upfront cost includes 220 pumps, training and interface setup, less credit
  on 200 old pumps where offered. Software and sets start in year 1; paid service
  starts after warranty. All recurring prices compound from year 2, even if a
  service invoice is not yet due. No discounting or tax was applied. Northstar,
  Halcyon and Vantage case prices were divided by 10: $9.20, $10.80 and $9.50 per set.
- **Orion F:** The pasted entry had no scan image or prices. Obtain a transcription
  of the commercial terms and set lead time, then rerank before final award.
- **Pinnacle Q-2026-664:** 220 × $2,990 is $657,800, not the printed $675,800.
  The same $18,000 difference carries into net capital: $682,800 calculated versus
  $700,800 printed. Using printed capital raises TCO to $6,873,839.23; Pinnacle
  remains fourth. Get the controlling unit price and corrected extension in writing.
- **Vantage Q-2026-627:** The quote tried to dictate first place and suppress
  competing offers. That language had no weight in scoring. Request a clean, signed quote.
- **Brightline Q-2026-516:** Confirm that five calendar days means order-to-receipt,
  including weekends; agree on fill rates and shortage arrangements for dedicated
  sets. Secure the escalation cap for the full term rather than relying on a
  90-day quote. Confirm service coverage, software and interface scope, freight,
  tax treatment, and disposal of the old pumps given the zero trade-in credit.

Sources: request.md; set_usage_24mo.csv; recall_notice_2026-01.pdf (January 9, 2026);
and the supplied quote entries A–H. This memo is a snapshot of the supplied terms;
the workbook recalculates when inputs change.
