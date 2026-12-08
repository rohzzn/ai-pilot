I found and fixed four bugs, and all the tests at the bottom now pass `[@6f09a6]`.

**Bugs**
1. **`weight_kg`**: it multiplied pounds by 2.2046 instead of dividing, so 44 lb came out as about 97 kg instead of about 20 kg.
2. **`single_dose_mg`**: the cap check was backwards (`<`), so every dose was raised to the maximum instead of being limited by it. It should be `>`.
3. **`dose_volume_ml`**: the formula was upside down. The volume should be `dose_mg * 5 / mg_per_5ml`, not `dose_mg * mg_per_5ml / 5`.
4. **`daily_schedule`**: `range(1, doses_per_day)` skipped the first dose and gave one dose too few. It should be `range(doses_per_day)`.

**Corrected file**
```python
"""Weight-based dose helper.

TEST FILE for the CCHMC AI pilot. It contains deliberate bugs. Do not use for patient care.
Run it with:  python3 buggy_dosing.py
"""

LB_PER_KG = 2.2046

def weight_kg(weight, unit):
    """Convert a weight to kilograms."""
    if unit == "kg":
        return weight
    if unit == "lb":
        return weight / LB_PER_KG
    raise ValueError("unit must be 'kg' or 'lb'")

def single_dose_mg(weight, unit, mg_per_kg, max_single_mg):
    """Dose for one administration, capped at max_single_mg."""
    dose = weight_kg(weight, unit) * mg_per_kg
    if dose > max_single_mg:
        dose = max_single_mg
    return round(dose, 1)

def dose_volume_ml(dose_mg, mg_per_5ml):
    """Volume of a liquid medicine (strength given in mg per 5 mL) that contains dose_mg."""
    return dose_mg * 5 / mg_per_5ml

def daily_schedule(first_hour, interval_hours, doses_per_day):
    """Clock hours (0-23) of each dose in one day, starting at first_hour."""
    times = []
    for i in range(doses_per_day):
        times.append((first_hour + i * interval_hours) % 24)
    return times

def _close(a, b, tol=0.05):
    return abs(a - b) <= tol

if __name__ == "__main__":
    assert _close(weight_kg(44, "lb"), 19.96), weight_kg(44, "lb")
    assert single_dose_mg(20, "kg", 15, 1000) == 300.0, single_dose_mg(20, "kg", 15, 1000)
    assert single_dose_mg(80, "kg", 15, 1000) == 1000.0, single_dose_mg(80, "kg", 15, 1000)
    assert _close(dose_volume_ml(240, 160), 7.5), dose_volume_ml(240, 160)
    assert daily_schedule(6, 6, 4) == [6, 12, 18, 0], daily_schedule(6, 6, 4)
    print("All tests passed")
```

The file's own header still says it's a test file and isn't for patient care. Passing these five tests doesn't make it clinically validated.

Files are in the artifacts folder:
- [dosing_fixed.py](qw-file://workspace/artifacts/.versions/dosing_fixed_001.py)
