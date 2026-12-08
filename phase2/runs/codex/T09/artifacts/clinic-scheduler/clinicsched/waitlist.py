"""Waitlist entries and offers for newly freed appointment slots."""
from __future__ import annotations

import sqlite3
from datetime import date, datetime, timedelta

from . import db
from .models import Appointment
from .timeutil import UTC, as_utc, iso, parse_iso

_ENTRY_ORDER = "CASE priority WHEN 'urgent' THEN 0 ELSE 1 END, created_at, id"
_OFFER_LIFETIME = timedelta(hours=2)
_ENTRY_LIFETIME = timedelta(days=90)


class WaitlistError(Exception):
    pass


def _utc_time(now: datetime) -> datetime:
    if not isinstance(now, datetime):
        raise WaitlistError('now must be a datetime')
    return as_utc(now)


def _timestamp(value: datetime) -> str:
    # Fixed precision keeps SQLite text ordering chronological at subsecond boundaries.
    return iso(value, timespec='microseconds')


def add_entry(conn, patient_id: int, clinic_id: str, visit_type: str, earliest: date, latest: date, priority: str = 'routine', now: datetime | None = None) -> int:
    if any(not isinstance(day, date) or isinstance(day, datetime) for day in (earliest, latest)):
        raise WaitlistError('earliest and latest must be dates')
    if earliest > latest:
        raise WaitlistError('earliest must be on or before latest')
    if priority not in ('urgent', 'routine'):
        raise WaitlistError('priority must be urgent or routine')
    created_at = datetime.now(UTC) if now is None else _utc_time(now)

    with db.connection_lock(conn):
        try:
            result = conn.execute(
                "INSERT INTO waitlist_entries (patient_id, clinic_id, visit_type, earliest, latest, priority, created_at) "
                "VALUES (?, ?, ?, ?, ?, ?, ?) "
                "ON CONFLICT (patient_id, clinic_id) WHERE status IN ('active', 'offered') DO NOTHING",
                (patient_id, clinic_id, visit_type, earliest.isoformat(), latest.isoformat(), priority, _timestamp(created_at)),
            )
        except sqlite3.IntegrityError as exc:
            raise WaitlistError('invalid waitlist entry') from exc
        if result.rowcount == 0:
            raise WaitlistError('patient already has an active entry at this clinic')
        return result.lastrowid


def list_entries(conn, clinic_id: str, active_only: bool = True) -> list[dict]:
    with db.connection_lock(conn):
        rows = conn.execute(
            f"SELECT * FROM waitlist_entries WHERE clinic_id = ? AND (? OR status IN ('active', 'offered')) "
            f"ORDER BY {_ENTRY_ORDER}",
            (clinic_id, not active_only),
        ).fetchall()
    return [dict(row) for row in rows]


def remove_entry(conn, entry_id: int) -> None:
    with db.write_transaction(conn):
        result = conn.execute("UPDATE waitlist_entries SET status = 'removed' WHERE id = ?", (entry_id,))
        if result.rowcount == 0:
            raise WaitlistError('waitlist entry does not exist')
        conn.execute(
            "UPDATE waitlist_offers SET status = 'declined' WHERE entry_id = ? AND status = 'open'",
            (entry_id,),
        )


def _offer_details(offer_id: int, entry_id: int, patient_id: int, appointment: Appointment, expires_at: datetime) -> dict:
    return {
        'offer_id': offer_id, 'entry_id': entry_id, 'patient_id': patient_id,
        'provider_id': appointment.provider_id, 'start_utc': appointment.start_utc, 'expires_at': expires_at,
    }


def _offer_next(conn, appointment: Appointment, now: datetime) -> dict | None:
    entry = conn.execute(
        "SELECT id, patient_id FROM waitlist_entries "
        "WHERE clinic_id = ? AND visit_type = ? AND ? BETWEEN earliest AND latest "
        "AND status = 'active' AND patient_id != ? "
        "AND NOT EXISTS (SELECT 1 FROM waitlist_offers WHERE cancelled_appointment_id = ? AND entry_id = waitlist_entries.id) "
        f"ORDER BY {_ENTRY_ORDER} LIMIT 1",
        (appointment.clinic_id, appointment.visit_type, appointment.local_date, appointment.patient_id, appointment.id),
    ).fetchone()
    if entry is None:
        return None

    expires_at = now + _OFFER_LIFETIME
    result = conn.execute(
        'INSERT INTO waitlist_offers (cancelled_appointment_id, entry_id, expires_at) VALUES (?, ?, ?)',
        (appointment.id, entry['id'], _timestamp(expires_at)),
    )
    conn.execute("UPDATE waitlist_entries SET status = 'offered' WHERE id = ?", (entry['id'],))
    return _offer_details(result.lastrowid, entry['id'], entry['patient_id'], appointment, expires_at)


def on_cancellation(conn, appointment_id: int, now: datetime) -> dict | None:
    now = _utc_time(now)
    with db.write_transaction(conn):
        try:
            appointment = db.get_appointment(conn, appointment_id)
        except KeyError as exc:
            raise WaitlistError('appointment does not exist') from exc
        if appointment.status != 'cancelled':
            raise WaitlistError('appointment must be cancelled before making an offer')

        offer = conn.execute(
            "SELECT o.*, e.patient_id FROM waitlist_offers o JOIN waitlist_entries e ON e.id = o.entry_id "
            "WHERE o.cancelled_appointment_id = ? AND o.status IN ('open', 'accepted')",
            (appointment_id,),
        ).fetchone()
        if offer is None:
            return _offer_next(conn, appointment, now)
        if offer['status'] == 'open':
            return _offer_details(offer['id'], offer['entry_id'], offer['patient_id'], appointment, parse_iso(offer['expires_at']))
        return None


def _get_open_offer(conn, offer_id: int):
    offer = conn.execute(
        "SELECT o.*, e.patient_id, e.visit_type FROM waitlist_offers o JOIN waitlist_entries e ON e.id = o.entry_id "
        "WHERE o.id = ? AND o.status = 'open'",
        (offer_id,),
    ).fetchone()
    if offer is None:
        raise WaitlistError('offer is missing or closed')
    return offer


def accept_offer(conn, offer_id: int, now: datetime) -> int:
    from . import scheduling

    now = _utc_time(now)
    with db.write_transaction(conn):
        offer = _get_open_offer(conn, offer_id)
        if now > parse_iso(offer['expires_at']):
            raise WaitlistError('offer has expired')

        appointment = db.get_appointment(conn, offer['cancelled_appointment_id'])
        try:
            new_id = scheduling.book(
                conn, offer['patient_id'], appointment.provider_id, appointment.start_utc,
                offer['visit_type'], overbook=appointment.overbook,
            )
        except (scheduling.SlotTaken, scheduling.OverbookLimit) as exc:
            raise WaitlistError('offered slot is no longer available') from exc

        conn.execute("UPDATE waitlist_offers SET status = 'accepted' WHERE id = ?", (offer_id,))
        conn.execute("UPDATE waitlist_entries SET status = 'fulfilled' WHERE id = ?", (offer['entry_id'],))
        return new_id


def _close_offer(conn, offer, status: str) -> None:
    conn.execute('UPDATE waitlist_offers SET status = ? WHERE id = ?', (status, offer['id']))
    conn.execute("UPDATE waitlist_entries SET status = 'active' WHERE id = ?", (offer['entry_id'],))


def decline_offer(conn, offer_id: int, now: datetime) -> dict | None:
    now = _utc_time(now)
    with db.write_transaction(conn):
        offer = _get_open_offer(conn, offer_id)
        _close_offer(conn, offer, 'declined')
        appointment = db.get_appointment(conn, offer['cancelled_appointment_id'])
        return _offer_next(conn, appointment, now)


def expire_offers(conn, now: datetime) -> list[dict]:
    now = _utc_time(now)
    with db.write_transaction(conn):
        expired = conn.execute(
            "SELECT * FROM waitlist_offers WHERE status = 'open' AND expires_at < ? ORDER BY expires_at, id",
            (_timestamp(now),),
        ).fetchall()
        for offer in expired:
            _close_offer(conn, offer, 'expired')

        new_offers = []
        for offer in expired:
            appointment = db.get_appointment(conn, offer['cancelled_appointment_id'])
            replacement = _offer_next(conn, appointment, now)
            if replacement is not None:
                new_offers.append(replacement)
        return new_offers


def expire_old_entries(conn, now: datetime) -> int:
    cutoff = _utc_time(now) - _ENTRY_LIFETIME
    with db.connection_lock(conn):
        result = conn.execute(
            "UPDATE waitlist_entries SET status = 'expired' WHERE status = 'active' AND created_at < ?",
            (_timestamp(cutoff),),
        )
        return result.rowcount
