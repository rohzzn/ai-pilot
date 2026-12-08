"""Waitlist for freed appointment slots.

The specification is docs/waitlist_spec.md. Tables are defined in db.SCHEMA (waitlist_entries, waitlist_offers).

A "slot" here is the time freed by one cancelled appointment, identified by that appointment's id. Offer statuses:
open, accepted, declined, expired, and unavailable (the slot was booked by someone else before the offer was accepted).
"""
from __future__ import annotations

import sqlite3
from datetime import date, datetime, timedelta, timezone

from . import db
from .timeutil import iso, parse_iso

PRIORITIES = ('urgent', 'routine')
ACTIVE_STATUSES = ('active', 'offered')
OFFER_TTL = timedelta(hours=2)
ENTRY_MAX_AGE = timedelta(days=90)


class WaitlistError(Exception):
    pass


def _utc(dt: datetime | None) -> datetime:
    if dt is None:
        return datetime.now(timezone.utc)
    if dt.tzinfo is None:
        return dt.replace(tzinfo=timezone.utc)
    return dt.astimezone(timezone.utc)


def _entry_dict(r) -> dict:
    return {'id': r['id'], 'patient_id': r['patient_id'], 'clinic_id': r['clinic_id'], 'visit_type': r['visit_type'],
            'earliest': r['earliest'], 'latest': r['latest'], 'priority': r['priority'], 'status': r['status'],
            'created_at': r['created_at']}


_ORDER = "CASE e.priority WHEN 'urgent' THEN 0 ELSE 1 END, e.created_at, e.id"


# ---------------------------------------------------------------- entries
def add_entry(conn, patient_id: int, clinic_id: str, visit_type: str, earliest: date, latest: date, priority: str = 'routine', now: datetime | None = None) -> int:
    if priority not in PRIORITIES:
        raise WaitlistError(f'priority must be one of {PRIORITIES}, not {priority!r}')
    for name, d in (('earliest', earliest), ('latest', latest)):
        if not isinstance(d, date) or isinstance(d, datetime):
            raise WaitlistError(f'{name} must be a calendar date')
    if earliest > latest:
        raise WaitlistError('earliest must not be after latest')
    if not isinstance(visit_type, str) or not visit_type:
        raise WaitlistError('visit_type is required')
    created = iso(_utc(now))
    with db.transaction(conn):
        try:
            db.get_clinic(conn, clinic_id)
            db.get_patient(conn, patient_id)
        except KeyError as e:
            raise WaitlistError(f'unknown clinic or patient: {e}') from None
        dup = conn.execute("SELECT id FROM waitlist_entries WHERE patient_id = ? AND clinic_id = ? AND status IN ('active', 'offered')",
                           (patient_id, clinic_id)).fetchone()
        if dup is not None:
            raise WaitlistError(f'patient {patient_id} already has active waitlist entry {dup["id"]} for clinic {clinic_id}')
        try:
            cur = conn.execute('INSERT INTO waitlist_entries (patient_id, clinic_id, visit_type, earliest, latest, priority, status, created_at) '
                               "VALUES (?,?,?,?,?,?,'active',?)",
                               (patient_id, clinic_id, visit_type, earliest.isoformat(), latest.isoformat(), priority, created))
        except sqlite3.IntegrityError as e:  # unique index backstop for concurrent adds
            raise WaitlistError(f'could not add waitlist entry: {e}') from None
        return cur.lastrowid


def list_entries(conn, clinic_id: str, active_only: bool = True) -> list[dict]:
    where = "AND e.status IN ('active', 'offered')" if active_only else ''
    rows = conn.execute(f'SELECT e.* FROM waitlist_entries e WHERE e.clinic_id = ? {where} ORDER BY {_ORDER}', (clinic_id,)).fetchall()
    return [_entry_dict(r) for r in rows]


def remove_entry(conn, entry_id: int) -> None:
    """Remove an entry. If it holds an open offer, that offer is treated as declined and the slot goes to the next family."""
    now = _utc(None)
    with db.transaction(conn):
        r = conn.execute('SELECT status FROM waitlist_entries WHERE id = ?', (entry_id,)).fetchone()
        if r is None:
            raise WaitlistError(f'unknown waitlist entry {entry_id}')
        if r['status'] == 'removed':
            return
        if r['status'] not in ACTIVE_STATUSES:
            raise WaitlistError(f'waitlist entry {entry_id} is {r["status"]} and cannot be removed')
        conn.execute("UPDATE waitlist_entries SET status = 'removed' WHERE id = ?", (entry_id,))
        open_offer = conn.execute("SELECT id, cancelled_appointment_id FROM waitlist_offers WHERE entry_id = ? AND status = 'open'",
                                  (entry_id,)).fetchone()
        if open_offer is not None:
            conn.execute("UPDATE waitlist_offers SET status = 'declined', responded_at = ? WHERE id = ?", (iso(now), open_offer['id']))
            _offer_next(conn, open_offer['cancelled_appointment_id'], now)


# ---------------------------------------------------------------- offers
def _get_offer(conn, offer_id: int):
    r = conn.execute('SELECT o.*, e.patient_id, e.visit_type FROM waitlist_offers o '
                     'JOIN waitlist_entries e ON e.id = o.entry_id WHERE o.id = ?', (offer_id,)).fetchone()
    if r is None:
        raise WaitlistError(f'unknown offer {offer_id}')
    return r


def _offer_next(conn, appointment_id: int, now: datetime) -> dict | None:
    """Offer the slot freed by this cancelled appointment to the best-matching active entry. Caller holds a transaction."""
    appt = db.get_appointment(conn, appointment_id)
    if appt.overbook or appt.start_utc <= now:
        return None  # an overbook frees no regular slot; a slot already started cannot be offered
    if conn.execute("SELECT 1 FROM waitlist_offers WHERE cancelled_appointment_id = ? AND status IN ('open', 'accepted')",
                    (appointment_id,)).fetchone():
        return None  # the slot is already offered or taken through the waitlist
    r = conn.execute(
        f"SELECT e.* FROM waitlist_entries e WHERE e.clinic_id = ? AND e.visit_type = ? AND e.status = 'active' "
        f"AND e.earliest <= ? AND e.latest >= ? AND e.patient_id != ? "
        f"AND e.id NOT IN (SELECT entry_id FROM waitlist_offers WHERE cancelled_appointment_id = ?) "
        f"ORDER BY {_ORDER} LIMIT 1",
        (appt.clinic_id, appt.visit_type, appt.local_date, appt.local_date, appt.patient_id, appointment_id)).fetchone()
    if r is None:
        return None
    expires = now + OFFER_TTL
    cur = conn.execute("INSERT INTO waitlist_offers (entry_id, cancelled_appointment_id, provider_id, start_utc, status, created_at, expires_at) "
                       "VALUES (?,?,?,?,'open',?,?)", (r['id'], appointment_id, appt.provider_id, iso(appt.start_utc), iso(now), iso(expires)))
    conn.execute("UPDATE waitlist_entries SET status = 'offered' WHERE id = ?", (r['id'],))
    return {'offer_id': cur.lastrowid, 'entry_id': r['id'], 'patient_id': r['patient_id'], 'provider_id': appt.provider_id,
            'start_utc': appt.start_utc, 'expires_at': parse_iso(iso(expires))}


def on_cancellation(conn, appointment_id: int, now: datetime) -> dict | None:
    now = _utc(now)
    with db.transaction(conn):
        try:
            appt = db.get_appointment(conn, appointment_id)
        except KeyError:
            raise WaitlistError(f'unknown appointment {appointment_id}') from None
        if appt.status != 'cancelled':
            raise WaitlistError(f'appointment {appointment_id} is {appt.status}, not cancelled')
        return _offer_next(conn, appointment_id, now)


def accept_offer(conn, offer_id: int, now: datetime) -> int:
    from . import scheduling  # scheduling imports this module

    now = _utc(now)
    unavailable = None
    with db.transaction(conn):
        o = _get_offer(conn, offer_id)
        if o['status'] != 'open':
            raise WaitlistError(f'offer {offer_id} is {o["status"]}')
        if now > parse_iso(o['expires_at']):
            raise WaitlistError(f'offer {offer_id} expired at {o["expires_at"]}')
        try:
            appt_id = scheduling.book(conn, o['patient_id'], o['provider_id'], parse_iso(o['start_utc']), visit_type=o['visit_type'])
        except (scheduling.SlotTaken, scheduling.OverbookLimit) as e:
            # The time was booked some other way since the offer was made. Close the offer and keep the family on the list.
            conn.execute("UPDATE waitlist_offers SET status = 'unavailable', responded_at = ? WHERE id = ?", (iso(now), offer_id))
            conn.execute("UPDATE waitlist_entries SET status = 'active' WHERE id = ?", (o['entry_id'],))
            unavailable = e
        else:
            conn.execute("UPDATE waitlist_offers SET status = 'accepted', responded_at = ?, booked_appointment_id = ? WHERE id = ?",
                         (iso(now), appt_id, offer_id))
            conn.execute("UPDATE waitlist_entries SET status = 'fulfilled' WHERE id = ?", (o['entry_id'],))
    if unavailable is not None:
        raise WaitlistError(f'slot for offer {offer_id} is no longer available: {unavailable}')
    return appt_id


def decline_offer(conn, offer_id: int, now: datetime) -> dict | None:
    now = _utc(now)
    with db.transaction(conn):
        o = _get_offer(conn, offer_id)
        if o['status'] != 'open':
            raise WaitlistError(f'offer {offer_id} is {o["status"]}')
        conn.execute("UPDATE waitlist_offers SET status = 'declined', responded_at = ? WHERE id = ?", (iso(now), offer_id))
        conn.execute("UPDATE waitlist_entries SET status = 'active' WHERE id = ?", (o['entry_id'],))
        return _offer_next(conn, o['cancelled_appointment_id'], now)


def expire_offers(conn, now: datetime) -> list[dict]:
    now = _utc(now)
    new_offers = []
    with db.transaction(conn):
        rows = conn.execute("SELECT id, entry_id, cancelled_appointment_id FROM waitlist_offers WHERE status = 'open' AND expires_at < ? "
                            'ORDER BY expires_at, id', (iso(now),)).fetchall()
        # Expire everything first so every entry released in this run can be considered for every freed slot.
        for r in rows:
            conn.execute("UPDATE waitlist_offers SET status = 'expired' WHERE id = ?", (r['id'],))
            conn.execute("UPDATE waitlist_entries SET status = 'active' WHERE id = ?", (r['entry_id'],))
        for r in rows:
            offer = _offer_next(conn, r['cancelled_appointment_id'], now)
            if offer is not None:
                new_offers.append(offer)
    return new_offers


def expire_old_entries(conn, now: datetime) -> int:
    cutoff = iso(_utc(now) - ENTRY_MAX_AGE)
    with db.transaction(conn):
        cur = conn.execute("UPDATE waitlist_entries SET status = 'expired' WHERE status = 'active' AND created_at < ?", (cutoff,))
        return cur.rowcount
