"""Booking and cancelling appointments."""
from __future__ import annotations

import logging
from datetime import date, datetime, timedelta

from . import db, eligibility, policies
from .models import Appointment, Provider, new_patient_minutes
from .timeutil import iso, local_date

log = logging.getLogger('clinicsched.scheduling')


class SlotTaken(Exception):
    pass


class OverbookLimit(Exception):
    pass


def _check_capacity(conn, provider: Provider, day: date, start_utc: datetime, end_utc: datetime, overbook: bool) -> None:
    """Raise SlotTaken / OverbookLimit if this booking does not fit the provider's day."""
    if overbook:
        n_over = db.count_overbooks(conn, provider.id, day.isoformat())
        # The limit is the most overbooks allowed, so stop once it is reached (CS-107: '>' allowed one extra).
        if n_over >= provider.max_overbook:
            raise OverbookLimit(f'provider {provider.id} already has {n_over} overbooks on {day} (limit {provider.max_overbook})')
    else:
        existing = db.appointments_for_provider_day(conn, provider.id, day.isoformat())
        if any(not a.overbook and a.start_utc < end_utc and start_utc < a.end_utc for a in existing):
            raise SlotTaken(f'provider {provider.id} is booked at {iso(start_utc)}')


def book(conn, patient_id: int, provider_id: int, start_utc: datetime, visit_type: str = 'return', overbook: bool = False) -> int:
    """Book an appointment and return its id. Raises SlotTaken or OverbookLimit."""
    provider = db.get_provider(conn, provider_id)
    clinic = db.get_clinic(conn, provider.clinic_id)
    patient = db.get_patient(conn, patient_id)
    day = local_date(start_utc, clinic.tz)
    minutes = clinic.slot_minutes
    if visit_type == 'new':
        minutes = new_patient_minutes(patient.dob, day, clinic.slot_minutes)
    end_utc = start_utc + timedelta(minutes=minutes)
    _check_capacity(conn, provider, day, start_utc, end_utc, overbook)  # fail fast, before the slow gateway call
    # The payer gateway is slow. Call it before taking the write lock so it does not hold up everyone else's bookings.
    eligibility.verify(patient_id)
    appt = Appointment(None, patient_id, provider_id, clinic.id, start_utc, end_utc, visit_type, 'booked', overbook, day.isoformat())
    with db.transaction(conn):
        # Check again under the write lock, then insert. Without this, two requests could both see the slot free
        # (one of them while waiting on the gateway) and both insert (CS-102).
        _check_capacity(conn, provider, day, start_utc, end_utc, overbook)
        appt_id = db.insert_appointment(conn, appt)
    log.info('Booked appointment %s with provider %s', appt_id, provider_id)
    return appt_id


def cancel(conn, appointment_id: int, now: datetime, cancelled_by: str = 'family') -> dict:
    """Cancel an appointment and offer the freed slot to the waitlist.

    Returns {'appointment_id', 'late_fee', 'offer'}. 'offer' is the waitlist offer made for the freed slot (see
    waitlist.on_cancellation), or None.
    """
    from . import waitlist  # imported here because waitlist books through this module

    with db.transaction(conn):
        appt = db.get_appointment(conn, appointment_id)
        if appt.status != 'booked':
            raise ValueError(f'appointment {appointment_id} is {appt.status}')
        fee = policies.late_cancellation_fee(appt.start_utc, now, appt.visit_type, cancelled_by)
        db.update_cancellation(conn, appointment_id, iso(now), cancelled_by, fee)
        offer = waitlist.on_cancellation(conn, appointment_id, now)
    log.info('Cancelled appointment %s (by %s, fee %.2f)', appointment_id, cancelled_by, fee)
    return {'appointment_id': appointment_id, 'late_fee': fee, 'offer': offer}


def mark(conn, appointment_id: int, status: str) -> None:
    if status not in ('completed', 'no_show'):
        raise ValueError(status)
    db.set_status(conn, appointment_id, status)
