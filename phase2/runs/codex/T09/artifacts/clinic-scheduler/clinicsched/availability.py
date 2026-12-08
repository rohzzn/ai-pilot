"""Open-slot generation from clinic hours and existing bookings."""
from __future__ import annotations

from datetime import date, datetime, time, timedelta

from . import db
from .models import Clinic, Slot
from .reference_data import HOLIDAYS
from .timeutil import to_utc


def generate_slots(clinic: Clinic, provider_id: int, day: date) -> list[Slot]:
    """All slots for a provider on a local calendar day, from open_hour to close_hour local time."""
    if day.isoformat() in HOLIDAYS:
        return []
    start = to_utc(datetime.combine(day, time(clinic.open_hour)), clinic.tz)
    close = to_utc(datetime.combine(day, time(clinic.close_hour)), clinic.tz)
    slots = []
    step = timedelta(minutes=clinic.slot_minutes)
    while start + step <= close:
        slots.append(Slot(provider_id, clinic.id, start, start + step))
        start += step
    return slots


def open_slots(conn, clinic: Clinic, provider_id: int, day: date) -> list[Slot]:
    """Slots that do not overlap a booked (non-overbook) appointment."""
    booked = [a for a in db.appointments_for_provider_day(conn, provider_id, day.isoformat()) if not a.overbook]
    out = []
    for s in generate_slots(clinic, provider_id, day):
        if not any(a.start_utc < s.end_utc and s.start_utc < a.end_utc for a in booked):
            out.append(s)
    return out
