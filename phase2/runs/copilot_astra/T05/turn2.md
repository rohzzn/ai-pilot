**No—keep Brightline Sigma as the preferred bid.** Even if Caldera gives 8% off every charge for all seven years and preserves the full trade-in credit, its projected cost is **$9,283,229.31**, versus **$8,803,313.52** for Brightline. That leaves Caldera about **$479,916 more expensive**. It would need roughly **12.75% off** on the same basis to tie.

Brightline’s seven-year figure is a projection, not a binding offer. I’d ask both vendors for firm seven-year pricing before extending the purchase term. **No change to the five-year model or Brightline’s 2,199-set reorder point is needed.**

I couldn’t attach `curveball_vendor_c.md` here without saving it to OneDrive, so I didn’t upload it or change the workbook. This short Python snippet saves the note in a local, non-synced folder:

```python
with open("curveball_vendor_c.md", "x", encoding="utf-8") as note:
    note.write("""# Riverbend decision: Caldera’s seven-year offer

**Keep Brightline Sigma.** Caldera’s 8% discount requires a seven-year commitment;
it is not a reduction to its standalone five-year bid.

| Comparison | Brightline Sigma (D) | Caldera LVP-2 (C) |
|---|---:|---:|
| Original five-year TCO | $6,329,500.13 | $7,211,900.62 |
| Seven-year projection, with Caldera’s broadest discount | $8,803,313.52 | $9,283,229.31 |

The seven-year comparison gives Caldera 8% off pumps, one-time fees, service,
software and dedicated sets, while preserving its full $20,000 trade-in credit.
Even then, Caldera costs about $479,916 more. If the discount is on pumps alone,
Caldera costs $10,043,277.78. The break-even discount across all charges is
about 12.75%.

Both projections use 114,651 normal sets annually, retain the pumps for seven
years, and assume the quoted annual increases continue from year two: 2.5% for
Caldera and 3% for Brightline. Paid service starts in year two for Caldera and
year three for Brightline. No present-value discounting is applied.

**Before signing:** Get comparable binding seven-year bids. Confirm in writing
whether the 8% covers dedicated sets, how it interacts with annual increases,
whether there are minimum purchases or early-exit charges, and whether parts
and service are guaranteed through year seven. Orion remains unpriced.

The five-year base model stays unchanged. With no change in normal demand or
Brightline’s five-calendar-day set lead time, its reorder trigger remains 2,199 sets.

Basis: Caldera Q-2026-479 and Brightline Q-2026-516 (itemized prices, Recurring
costs and Terms); set_usage_24mo.csv adjusted per the January 9 recall notice;
and the newly supplied seven-year offer.
""")
```

One correction if you use the earlier local workbook builder: its final line should be `""", encoding="utf-8")`. The earlier version had a mismatched quote.