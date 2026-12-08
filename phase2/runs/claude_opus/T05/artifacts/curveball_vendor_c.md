# Curveball: Caldera (Vendor C) offers 8% off for a 7-year term

*December 4, 2026. Vendors and figures are made up for a test. The live numbers are on the new "Offer scenario" sheet in `tco_model.xlsx`.*

## Short answer

**No. Brightline stays the pick.** Even if the 8% applies to every charge for all seven years, Caldera still costs more than Brightline:

- over 5 years (the brief's basis): **$303,848 more**
- over 7 years (the length of the offered term): **$479,916 more**

To tie Brightline, Caldera would need about **12–13% off every charge**, not 8%.

## The numbers

Caldera is currently 7th of eight, $882,400 above Brightline over 5 years. The offer doesn't say what the 8% covers, so I tested each reading:

| What the 8% applies to | 5-year TCO | vs Brightline | Caldera's rank | 7-year TCO | vs Brightline | Caldera's rank |
|---|---:|---:|---:|---:|---:|---:|
| Nothing (written quote) | $7,211,901 | +$882,400 | 7th | $10,092,206 | +$1,288,892 | 7th |
| **Every charge (most generous reading)** | **$6,633,349** | **+$303,848** | **2nd** | **$9,283,229** | **+$479,916** | **2nd** |
| Recurring charges only (service, software, sets) | $6,687,477 | +$357,976 | 4th | $9,337,357 | +$534,044 | 2nd |
| Administration sets only | $6,710,501 | +$381,001 | 4th | $9,372,259 | +$568,946 | 2nd |
| Pumps and one-time fees only | $7,157,773 | +$828,272 | 7th | $10,038,078 | +$1,234,764 | 7th |
| *Brightline, for reference (no discount)* | *$6,329,500* | | *1st* | *$8,803,314* | | *1st* |

**Discount Caldera would need to tie Brightline:** 12.2% off every charge over 5 years, or 12.7% over 7 years.

**Why a longer term doesn't help Caldera.** Brightline's lead comes from its set price, and sets are 83–88% of every vendor's cost.

- Even after 8% off, Caldera's set costs $9.57, against Brightline's $8.60.
- Caldera's smaller annual price increase (2.5% vs 3%) closes that only slightly. In year 7 a Caldera set still costs $11.10, against $10.27 from Brightline.
- Each extra year means more sets bought at the higher price, so the gap grows: $304K over 5 years becomes $480K over 7.

**How I compared them:**

- **5-year basis:** the brief's rules, with Caldera's prices cut by 8%.
- **7-year basis:** every vendor is extended two more years at its quoted prices, with the same set volume (114,651 a year) and its annual price adjustment still compounding.
- **Trade-in credit:** not discounted, because it is a credit, not a charge.

## What the offer does change

- **The backup choice.** If the 8% covers sets, Caldera moves up to 2nd. It would pass Northstar on the 5-year basis and Vantage on the 7-year basis. Be careful with that comparison, though: it sets a negotiated 7-year price against everyone else's unnegotiated quotes.
- **It shows discounts this size are possible, and Brightline's nearest rivals need far less.**
  - To tie Brightline, Northstar would need only about 5.1% off (5-year) or 6.8% (7-year).
  - Vantage would need about 5.3% or 6.3%. Its quote has the hidden-text problem flagged in recommendation.md.
  - If Northstar offered the same 8%, it would come in **$192,018 below Brightline** over 5 years.

So before signing:

- ask Brightline for its best multi-year price, with the $8.60 set price and the 3% cap locked for the whole term
- expect Northstar to compete if asked

## If Caldera stays in the running, get the offer in writing

1. **What it covers.** Does the 8% apply to sets? Sets are 87% of Caldera's cost. A discount on the pumps and one-time fees alone is worth only about $54,000.
2. **Which years.** Does the 8% apply in every year of the seven, or only at the start? Does the 2.5% annual price adjustment still apply on top of it?
3. **Commitments and exit.** Ask about:
   - any minimum purchase volume, and what happens if usage drops
   - what happens if sets are recalled or back-ordered
   - the cost of leaving early

   The sets only work with Caldera's pumps, so we would be tied to them for two years beyond the 5-year evaluation.
4. **Lead time.** Caldera's sets take 14 days to arrive, against Brightline's 5. That raises the reorder point to 5,473 sets, against 2,199 for Brightline, so more stock sits on the shelf.

## Workbook changes

- **New "Offer scenario" sheet** (live formulas).
  - Inputs: the vendor making the offer, the discount, and five Yes/No switches for what it covers.
  - It extends all eight vendors to 7 years.
  - It shows the lowest-cost vendor on both bases, Caldera's rank and gap, the discount needed to tie, and a yes/no answer to "does it change the pick?"
  - Changing the inputs tests other offers. Changing the vendor tests the same offer from someone else.
- **Summary sheet:** a new block (rows 28–35) shows the scenario result.
- **Notes sheet:** a new block lists the scenario's assumptions.
- **Unchanged:** the 5-year base case still reflects the written quotes: Brightline at $6,329,500, Northstar as runner-up at $6,674,654, and a reorder point of 2,199 sets. recommendation.md is also unchanged.
