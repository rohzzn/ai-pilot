## Weekly capacity

- Each pediatrician sees (22 × 4) + 15 = **103 patients/week**
- With 3 pediatricians: 3 × 103 = **309 slots/week**

## Scenario 1: Booking exactly to capacity

- Booked: **309**
- Expected no-shows: 309 × 0.08 ≈ 24.7
- **Patients seen: 309 × 0.92 ≈ 284 per week**

## Scenario 2: Overbooking by 8%

- Booked: 309 × 1.08 = 333.72, so **about 334 patients**
- **Expected to be seen: 333.72 × 0.92 ≈ 307 per week** (334 × 0.92 = 307.3)

That is about 23 more patients seen each week, which puts the clinic at about 99.4% of capacity.

**Why overbooking by 8% doesn't quite reach 309:** The 8% no-show rate applies to the larger booked number, so 1.08 × 0.92 = 0.9936. To expect exactly 309 patients seen, you'd need to book 309 ÷ 0.92 ≈ **336**, which is about 8.7% overbooking.

**Note on day-by-day booking:** If you round each day separately (71 for each Monday–Thursday and 49 for Friday), you book 333 a week and can expect about 306 patients seen. Because no-shows vary, some days will still have more arrivals than slots.