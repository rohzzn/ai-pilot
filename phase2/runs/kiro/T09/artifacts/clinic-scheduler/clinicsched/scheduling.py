"""Booking and cancelling appointments."""
from __future__ import annotations

import logging
from datetime import datetime, timedelta

from . import db, eligibility, policies, waitlist
from .models import Appointment, new_patient_minutes
from .timeutil import iso, local_date

log = logging.getLogger('clinicsched.scheduling')


class SlotTaken(Exception):
    pass


class OverbookLimit(Exception):
    pass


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
    # Eligibility is a slow gateway call; do it before taking the database write lock.
    eligibility.verify(patient_id)
    # The availability/overbook check and the insert must be atomic, or two concurrent bookings can both pass
    # the check and both insert (CS-102).
    with db.transaction(conn):
        existing = db.appointments_for_provider_day(conn, provider_id, day.isoformat())
        if overbook:
            n_over = sum(1 for a in existing if a.overbook)
            if n_over >= provider.max_overbook:
                raise OverbookLimit(f'provider {provider_id} already has {n_over} overbooks on {day}')
        elif any(not a.overbook and a.start_utc < end_utc and start_utc < a.end_utc for a in existing):
            raise SlotTaken(f'provider {provider_id} is booked at {iso(start_utc)}')
        appt = Appointment(None, patient_id, provider_id, clinic.id, start_utc, end_utc, visit_type, 'booked', overbook, day.isoformat())
        appt_id = db.insert_appointment(conn, appt)
    log.info('Booked appointment %s for patient id %s with provider %s', appt_id, patient_id, provider_id)
    return appt_id


def cancel(conn, appointment_id: int, now: datetime, cancelled_by: str = 'family') -> dict:
    """Cancel an appointment and offer the freed slot to the waitlist. Returns {'appointment_id', 'late_fee', 'offer'}."""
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
