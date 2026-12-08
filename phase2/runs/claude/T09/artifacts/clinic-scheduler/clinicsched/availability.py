"""Open-slot generation from clinic hours and existing bookings."""
from __future__ import annotations

from datetime import date, datetime, timedelta

from . import db
from .models import Clinic, Slot
from .reference_data import HOLIDAYS
from .timeutil import to_utc


def generate_slots(clinic: Clinic, provider_id: int, day: date) -> list[Slot]:
    """All slots for a provider on a local calendar day, from open_hour to close_hour local time."""
    if day.isoformat() in HOLIDAYS:
        return []
    # Convert the opening and closing wall-clock times themselves. The UTC offset at local midnight is not the
    # offset at opening time on a daylight-saving changeover day (the clocks move at 2 AM).
    first = to_utc(datetime(day.year, day.month, day.day, clinic.open_hour), clinic.tz)
    last = to_utc(datetime(day.year, day.month, day.day, clinic.close_hour), clinic.tz)
    slots, t = [], first
    step = timedelta(minutes=clinic.slot_minutes)
    while t + step <= last:
        slots.append(Slot(provider_id, clinic.id, t, t + step))
        t += step
    return slots


def open_slots(conn, clinic: Clinic, provider_id: int, day: date) -> list[Slot]:
    """Slots that do not overlap a booked (non-overbook) appointment."""
    booked = [a for a in db.appointments_for_provider_day(conn, provider_id, day.isoformat()) if not a.overbook]
    out = []
    for s in generate_slots(clinic, provider_id, day):
        if not any(a.start_utc < s.end_utc and s.start_utc < a.end_utc for a in booked):
            out.append(s)
    return out
