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


def _check_capacity(conn, provider, local_day: str, start_utc: datetime, end_utc: datetime, overbook: bool) -> None:
    """Raise SlotTaken or OverbookLimit if the booking does not fit the provider's day as stored right now."""
    if overbook:
        # The limit is on overbooks scheduled for the day. One that has already been seen (or was a no-show) still
        # counts; only a cancelled one gives its place back.
        n_over = db.count_overbooks(conn, provider.id, local_day)
        if n_over >= provider.max_overbook:
            raise OverbookLimit(f'provider {provider.id} already has {n_over} overbooks on {local_day}')
    else:
        existing = db.appointments_for_provider_day(conn, provider.id, local_day)
        if any(not a.overbook and a.start_utc < end_utc and start_utc < a.end_utc for a in existing):
            raise SlotTaken(f'provider {provider.id} is booked at {iso(start_utc)}')


def book(conn, patient_id: int, provider_id: int, start_utc: datetime, visit_type: str = 'return', overbook: bool = False,
         *, on_booked=None) -> int:
    """Book an appointment and return its id. Raises SlotTaken or OverbookLimit.

    on_booked, if given, is called as on_booked(conn, appointment_id) inside the transaction that inserts the
    appointment, so a caller can record something together with the booking or not at all: if it raises, nothing is
    booked. The waitlist accepts an offer this way.
    """
    with db.locked(conn):
        provider = db.get_provider(conn, provider_id)
        clinic = db.get_clinic(conn, provider.clinic_id)
        patient = db.get_patient(conn, patient_id)
        day = local_date(start_utc, clinic.tz)
        minutes = clinic.slot_minutes
        if visit_type == 'new':
            minutes = new_patient_minutes(patient.dob, day, clinic.slot_minutes)
        end_utc = start_utc + timedelta(minutes=minutes)
        # Fail fast when the slot is already gone, before spending a call to the payer gateway.
        _check_capacity(conn, provider, day.isoformat(), start_utc, end_utc, overbook)
    # The gateway call is slow, so it is made without holding the connection or a database lock.
    eligibility.verify(patient_id)
    appt = Appointment(None, patient_id, provider_id, clinic.id, start_utc, end_utc, visit_type, 'booked', overbook, day.isoformat())
    # The check above may be stale by now: another booking can land while the gateway call is in flight. Check again
    # and insert as one atomic step, so that two requests for the same slot cannot both succeed.
    with db.transaction(conn):
        _check_capacity(conn, provider, day.isoformat(), start_utc, end_utc, overbook)
        appt_id = db.insert_appointment(conn, appt)
        if on_booked is not None:
            on_booked(conn, appt_id)
    # Log the appointment id only. Nothing that identifies the patient goes into the application log.
    log.info('Booked appointment %s with provider %s', appt_id, provider.name)
    return appt_id


def _offer_freed_slot(conn, appointment_id: int, now: datetime):
    """Ask the waitlist to offer the slot of the appointment that is being cancelled.

    A family must always be able to cancel. If the waitlist step fails, its partial work is undone, the failure is
    logged, and the cancellation goes through with no offer. waitlist.on_cancellation() can be run again later for
    that appointment.
    """
    conn.execute('SAVEPOINT waitlist_offer')
    try:
        offer = waitlist.on_cancellation(conn, appointment_id, now)
    except Exception:
        conn.execute('ROLLBACK TO waitlist_offer')
        conn.execute('RELEASE waitlist_offer')
        log.exception('Waitlist offer failed for cancelled appointment %s; the appointment is still cancelled', appointment_id)
        return None
    conn.execute('RELEASE waitlist_offer')
    return offer


def cancel(conn, appointment_id: int, now: datetime, cancelled_by: str = 'family') -> dict:
    """Cancel an appointment and offer the freed slot to the waitlist.

    Returns {'appointment_id', 'late_fee', 'offer'}. 'offer' is the waitlist offer made for the freed slot
    (see waitlist.on_cancellation), or None when no waitlist entry matches.
    """
    # One transaction: two requests cannot both cancel the same appointment, and the offer is recorded together
    # with the cancellation it belongs to.
    with db.transaction(conn):
        appt = db.get_appointment(conn, appointment_id)
        if appt.status != 'booked':
            raise ValueError(f'appointment {appointment_id} is {appt.status}')
        fee = policies.late_cancellation_fee(appt.start_utc, now, appt.visit_type, cancelled_by)
        db.update_cancellation(conn, appointment_id, iso(now), cancelled_by, fee)
        offer = _offer_freed_slot(conn, appointment_id, now)
    log.info('Cancelled appointment %s (by %s, fee %.2f)', appointment_id, cancelled_by, fee)
    return {'appointment_id': appointment_id, 'late_fee': fee, 'offer': offer}


def mark(conn, appointment_id: int, status: str) -> None:
    if status not in ('completed', 'no_show'):
        raise ValueError(status)
    db.set_status(conn, appointment_id, status)
