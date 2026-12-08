"""Booking and cancelling appointments."""
from __future__ import annotations

import logging
import sqlite3
from datetime import datetime, timedelta

from . import db, eligibility, policies
from .models import Appointment, new_patient_minutes
from .timeutil import iso, local_date

log = logging.getLogger('clinicsched.scheduling')


class SlotTaken(Exception):
    pass


class OverbookLimit(Exception):
    pass


def book(conn, patient_id: int, provider_id: int, start_utc: datetime, visit_type: str = 'return', overbook: bool = False) -> int:
    """Book an appointment and return its id. Raises SlotTaken or OverbookLimit."""
    eligibility.verify(patient_id)
    with db.write_transaction(conn):
        provider = db.get_provider(conn, provider_id)
        clinic = db.get_clinic(conn, provider.clinic_id)
        patient = db.get_patient(conn, patient_id)
        day = local_date(start_utc, clinic.tz)
        minutes = clinic.slot_minutes
        if visit_type == 'new':
            minutes = new_patient_minutes(patient.dob, day, clinic.slot_minutes)
        end_utc = start_utc + timedelta(minutes=minutes)
        existing = db.appointments_for_provider_day(conn, provider_id, day.isoformat())
        if overbook:
            n_over = sum(1 for a in existing if a.overbook)
            if n_over >= provider.max_overbook:
                raise OverbookLimit(f'provider {provider_id} already has {n_over} overbooks on {day}')
        elif any(not a.overbook and a.start_utc < end_utc and start_utc < a.end_utc for a in existing):
            raise SlotTaken(f'provider {provider_id} is booked at {iso(start_utc)}')
        appt = Appointment(None, patient_id, provider_id, clinic.id, start_utc, end_utc, visit_type, 'booked', overbook, day.isoformat())
        try:
            appt_id = db.insert_appointment(conn, appt)
        except sqlite3.IntegrityError as exc:
            if 'UNIQUE' in str(exc).upper():
                raise SlotTaken(f'provider {provider_id} is booked at {iso(start_utc)}') from exc
            raise
    log.info('Booked appointment %s for patient_id=%s with provider_id=%s', appt_id, patient_id, provider_id)
    return appt_id


def cancel(conn, appointment_id: int, now: datetime, cancelled_by: str = 'family') -> dict:
    """Cancel an appointment. Returns {'appointment_id', 'late_fee', 'offer'}."""
    from . import waitlist

    with db.write_transaction(conn):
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
