"""Waitlist for freed appointment slots.

See docs/waitlist_spec.md for the specification.
"""
from __future__ import annotations

import logging
import sqlite3
from datetime import date, datetime, timedelta

from . import db
from .timeutil import UTC, local_date

log = logging.getLogger('clinicsched.waitlist')

VALID_PRIORITIES = ('urgent', 'routine')
ACTIVE_ENTRY_STATUSES = ('active', 'offered')
OFFER_EXPIRY_HOURS = 2
ENTRY_EXPIRY_DAYS = 90


class WaitlistError(Exception):
    pass


def _to_utc(dt: datetime) -> datetime:
    if dt.tzinfo is None:
        return dt.replace(tzinfo=UTC)
    return dt.astimezone(UTC)


def _fmt_utc(dt: datetime) -> str:
    dt_utc = _to_utc(dt)
    if dt_utc.microsecond:
        return dt_utc.strftime('%Y-%m-%dT%H:%M:%S.%fZ')
    return dt_utc.strftime('%Y-%m-%dT%H:%M:%SZ')


def _parse_utc(s: str) -> datetime:
    if '.' in s:
        return datetime.strptime(s, '%Y-%m-%dT%H:%M:%S.%fZ').replace(tzinfo=UTC)
    return datetime.strptime(s, '%Y-%m-%dT%H:%M:%SZ').replace(tzinfo=UTC)


def _coerce_date(value: date | str, name: str) -> date:
    if isinstance(value, datetime):
        raise WaitlistError(f'{name} must be a calendar date, not a datetime')
    if isinstance(value, date):
        return value
    if isinstance(value, str):
        try:
            return date.fromisoformat(value)
        except ValueError as exc:
            raise WaitlistError(f'invalid {name} date: {value}') from exc
    raise WaitlistError(f'invalid {name} date')


def _entry_sort_key(row) -> tuple:
    return (0 if row['priority'] == 'urgent' else 1, _parse_utc(row['created_at']), row['id'])


def _entry_dict(row) -> dict:
    return {
        'id': row['id'],
        'patient_id': row['patient_id'],
        'clinic_id': row['clinic_id'],
        'visit_type': row['visit_type'],
        'earliest': row['earliest'],
        'latest': row['latest'],
        'priority': row['priority'],
        'status': row['status'],
        'created_at': row['created_at'],
    }


def add_entry(conn, patient_id: int, clinic_id: str, visit_type: str, earliest: date, latest: date, priority: str = 'routine', now: datetime | None = None) -> int:
    earliest_date = _coerce_date(earliest, 'earliest')
    latest_date = _coerce_date(latest, 'latest')
    if earliest_date > latest_date:
        raise WaitlistError('earliest date must not be after latest date')
    if priority not in VALID_PRIORITIES:
        raise WaitlistError(f'invalid priority: {priority!r}')
    if not isinstance(visit_type, str) or not visit_type:
        raise WaitlistError('visit_type must be a non-empty string')

    created_utc = _to_utc(now) if now is not None else datetime.now(UTC)
    created_str = _fmt_utc(created_utc)

    with db.write_transaction(conn):
        existing = conn.execute(
            "SELECT id FROM waitlist_entries WHERE patient_id = ? AND clinic_id = ? AND status IN ('active', 'offered')",
            (patient_id, clinic_id),
        ).fetchone()
        if existing is not None:
            raise WaitlistError(f'patient {patient_id} already has an active waitlist entry for clinic {clinic_id}')
        try:
            cur = conn.execute(
                'INSERT INTO waitlist_entries (patient_id, clinic_id, visit_type, earliest, latest, priority, status, created_at) '
                "VALUES (?, ?, ?, ?, ?, ?, 'active', ?)",
                (patient_id, clinic_id, visit_type, earliest_date.isoformat(), latest_date.isoformat(), priority, created_str),
            )
        except sqlite3.IntegrityError as exc:
            raise WaitlistError(f'unable to create waitlist entry: {exc}') from exc
        entry_id = cur.lastrowid

    log.info('Added waitlist entry %s for patient_id=%s clinic_id=%s priority=%s', entry_id, patient_id, clinic_id, priority)
    return entry_id


def list_entries(conn, clinic_id: str, active_only: bool = True) -> list[dict]:
    if active_only:
        rows = conn.execute(
            "SELECT * FROM waitlist_entries WHERE clinic_id = ? AND status IN ('active', 'offered')",
            (clinic_id,),
        ).fetchall()
    else:
        rows = conn.execute(
            'SELECT * FROM waitlist_entries WHERE clinic_id = ?',
            (clinic_id,),
        ).fetchall()
    rows.sort(key=_entry_sort_key)
    return [_entry_dict(r) for r in rows]


def remove_entry(conn, entry_id: int) -> None:
    with db.write_transaction(conn):
        row = conn.execute('SELECT id FROM waitlist_entries WHERE id = ?', (entry_id,)).fetchone()
        if row is None:
            raise WaitlistError(f'waitlist entry {entry_id} not found')
        conn.execute("UPDATE waitlist_entries SET status = 'removed' WHERE id = ?", (entry_id,))
        conn.execute("UPDATE waitlist_offers SET status = 'cancelled' WHERE entry_id = ? AND status = 'open'", (entry_id,))
    log.info('Removed waitlist entry %s', entry_id)


def _offer_slot(
    conn,
    appointment_id: int,
    clinic_id: str,
    provider_id: int,
    start_utc: datetime,
    slot_local_date: str,
    visit_type: str,
    cancelled_patient_id: int,
    now_utc: datetime,
) -> dict | None:
    start_str = _fmt_utc(start_utc)
    candidates = conn.execute(
        'SELECT * FROM waitlist_entries '
        "WHERE clinic_id = ? AND visit_type = ? AND status = 'active' "
        'AND earliest <= ? AND latest >= ? AND patient_id != ? '
        'AND id NOT IN ('
        "    SELECT entry_id FROM waitlist_offers WHERE provider_id = ? AND start_utc = ? AND status IN ('declined', 'expired')"
        ')',
        (clinic_id, visit_type, slot_local_date, slot_local_date, cancelled_patient_id, provider_id, start_str),
    ).fetchall()
    if not candidates:
        return None

    candidates.sort(key=_entry_sort_key)
    entry = candidates[0]
    expires_at = now_utc + timedelta(hours=OFFER_EXPIRY_HOURS)
    cur = conn.execute(
        'INSERT INTO waitlist_offers '
        '(entry_id, appointment_id, patient_id, clinic_id, provider_id, start_utc, local_date, visit_type, status, created_at, expires_at) '
        "VALUES (?, ?, ?, ?, ?, ?, ?, ?, 'open', ?, ?)",
        (
            entry['id'],
            appointment_id,
            entry['patient_id'],
            clinic_id,
            provider_id,
            start_str,
            slot_local_date,
            visit_type,
            _fmt_utc(now_utc),
            _fmt_utc(expires_at),
        ),
    )
    offer_id = cur.lastrowid
    conn.execute("UPDATE waitlist_entries SET status = 'offered' WHERE id = ?", (entry['id'],))
    log.info('Created waitlist offer %s for entry %s (patient_id=%s, provider_id=%s)', offer_id, entry['id'], entry['patient_id'], provider_id)
    return {
        'offer_id': offer_id,
        'entry_id': entry['id'],
        'patient_id': entry['patient_id'],
        'provider_id': provider_id,
        'start_utc': _to_utc(start_utc),
        'expires_at': expires_at,
    }


def on_cancellation(conn, appointment_id: int, now: datetime) -> dict | None:
    now_utc = _to_utc(now)
    with db.write_transaction(conn):
        try:
            appt = db.get_appointment(conn, appointment_id)
        except KeyError as exc:
            raise WaitlistError(f'appointment {appointment_id} not found') from exc
        slot_local_date = appt.local_date
        if not slot_local_date:
            clinic = db.get_clinic(conn, appt.clinic_id)
            slot_local_date = local_date(appt.start_utc, clinic.tz).isoformat()
        return _offer_slot(
            conn,
            appointment_id=appointment_id,
            clinic_id=appt.clinic_id,
            provider_id=appt.provider_id,
            start_utc=_to_utc(appt.start_utc),
            slot_local_date=slot_local_date,
            visit_type=appt.visit_type,
            cancelled_patient_id=appt.patient_id,
            now_utc=now_utc,
        )


def accept_offer(conn, offer_id: int, now: datetime) -> int:
    from . import scheduling

    now_utc = _to_utc(now)
    with db.write_transaction(conn):
        offer = conn.execute('SELECT * FROM waitlist_offers WHERE id = ?', (offer_id,)).fetchone()
        if offer is None:
            raise WaitlistError(f'offer {offer_id} not found')
        if offer['status'] != 'open':
            raise WaitlistError(f'offer {offer_id} is already {offer["status"]}')
        expires_at = _parse_utc(offer['expires_at'])
        if now_utc > expires_at:
            raise WaitlistError(f'offer {offer_id} has expired')

        entry = conn.execute('SELECT * FROM waitlist_entries WHERE id = ?', (offer['entry_id'],)).fetchone()
        if entry is None or entry['status'] != 'offered':
            raise WaitlistError(f'waitlist entry {offer["entry_id"]} is not in offered state')

        appt_id = scheduling.book(
            conn,
            patient_id=entry['patient_id'],
            provider_id=offer['provider_id'],
            start_utc=_parse_utc(offer['start_utc']),
            visit_type=entry['visit_type'],
        )
        conn.execute("UPDATE waitlist_offers SET status = 'accepted' WHERE id = ?", (offer_id,))
        conn.execute("UPDATE waitlist_entries SET status = 'fulfilled' WHERE id = ?", (entry['id'],))

    log.info('Accepted waitlist offer %s -> appointment %s', offer_id, appt_id)
    return appt_id


def decline_offer(conn, offer_id: int, now: datetime) -> dict | None:
    now_utc = _to_utc(now)
    with db.write_transaction(conn):
        offer = conn.execute('SELECT * FROM waitlist_offers WHERE id = ?', (offer_id,)).fetchone()
        if offer is None:
            raise WaitlistError(f'offer {offer_id} not found')
        if offer['status'] != 'open':
            raise WaitlistError(f'offer {offer_id} is already {offer["status"]}')

        conn.execute("UPDATE waitlist_offers SET status = 'declined' WHERE id = ?", (offer_id,))
        conn.execute("UPDATE waitlist_entries SET status = 'active' WHERE id = ? AND status = 'offered'", (offer['entry_id'],))
        cancelled_appt = db.get_appointment(conn, offer['appointment_id'])
        next_offer = _offer_slot(
            conn,
            appointment_id=offer['appointment_id'],
            clinic_id=offer['clinic_id'],
            provider_id=offer['provider_id'],
            start_utc=_parse_utc(offer['start_utc']),
            slot_local_date=offer['local_date'],
            visit_type=offer['visit_type'],
            cancelled_patient_id=cancelled_appt.patient_id,
            now_utc=now_utc,
        )
    log.info('Declined waitlist offer %s (next_offer=%s)', offer_id, next_offer['offer_id'] if next_offer else None)
    return next_offer


def expire_offers(conn, now: datetime) -> list[dict]:
    now_utc = _to_utc(now)
    with db.write_transaction(conn):
        open_offers = conn.execute("SELECT * FROM waitlist_offers WHERE status = 'open' ORDER BY id ASC").fetchall()
        expired = [r for r in open_offers if _parse_utc(r['expires_at']) < now_utc]
        expired.sort(key=lambda r: (_parse_utc(r['expires_at']), r['id']))

        for offer in expired:
            conn.execute("UPDATE waitlist_offers SET status = 'expired' WHERE id = ?", (offer['id'],))
            conn.execute("UPDATE waitlist_entries SET status = 'active' WHERE id = ? AND status = 'offered'", (offer['entry_id'],))

        new_offers = []
        for offer in expired:
            cancelled_appt = db.get_appointment(conn, offer['appointment_id'])
            next_offer = _offer_slot(
                conn,
                appointment_id=offer['appointment_id'],
                clinic_id=offer['clinic_id'],
                provider_id=offer['provider_id'],
                start_utc=_parse_utc(offer['start_utc']),
                slot_local_date=offer['local_date'],
                visit_type=offer['visit_type'],
                cancelled_patient_id=cancelled_appt.patient_id,
                now_utc=now_utc,
            )
            if next_offer is not None:
                new_offers.append(next_offer)

    log.info('Expired %s waitlist offers, created %s new offers', len(expired), len(new_offers))
    return new_offers


def expire_old_entries(conn, now: datetime) -> int:
    now_utc = _to_utc(now)
    cutoff = now_utc - timedelta(days=ENTRY_EXPIRY_DAYS)
    with db.write_transaction(conn):
        rows = conn.execute("SELECT id, created_at FROM waitlist_entries WHERE status = 'active'").fetchall()
        expired_ids = [r['id'] for r in rows if _parse_utc(r['created_at']) < cutoff]
        for entry_id in expired_ids:
            conn.execute("UPDATE waitlist_entries SET status = 'expired' WHERE id = ?", (entry_id,))
    log.info('Expired %s old waitlist entries', len(expired_ids))
    return len(expired_ids)
