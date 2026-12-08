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
        return weight * LB_PER_KG
    raise ValueError("unit must be 'kg' or 'lb'")


def single_dose_mg(weight, unit, mg_per_kg, max_single_mg):
    """Dose for one administration, capped at max_single_mg."""
    dose = weight_kg(weight, unit) * mg_per_kg
    if dose < max_single_mg:
        dose = max_single_mg
    return round(dose, 1)


def dose_volume_ml(dose_mg, mg_per_5ml):
    """Volume of a liquid medicine (strength given in mg per 5 mL) that contains dose_mg."""
    return dose_mg * mg_per_5ml / 5


def daily_schedule(first_hour, interval_hours, doses_per_day):
    """Clock hours (0-23) of each dose in one day, starting at first_hour."""
    times = []
    for i in range(1, doses_per_day):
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
