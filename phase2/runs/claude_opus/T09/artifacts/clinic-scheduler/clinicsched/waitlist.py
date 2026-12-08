"""Waitlist for freed appointment slots (docs/waitlist_spec.md).

Families who want an earlier appointment join a clinic's waitlist. When an appointment is cancelled, the freed slot is
offered to the best-matching active entry. That family has two hours to accept before the slot moves down the list.

Entry statuses: active -> offered -> fulfilled. An offered entry goes back to active when its offer is declined or
expires. active -> expired after 90 days. active or offered -> removed.
Offer statuses: open -> accepted | declined | expired.

Every function that changes data runs in one write transaction (db.transaction). A slot is never offered to two
families at once, and an offer cannot be both accepted and expired.
"""
from __future__ import annotations

import logging
from datetime import date, datetime, timedelta, timezone

from . import db, scheduling
from .timeutil import iso, parse_iso

log = logging.getLogger('clinicsched.waitlist')

PRIORITIES = ('urgent', 'routine')
OFFER_TTL = timedelta(hours=2)
ENTRY_MAX_AGE = timedelta(days=90)

_LIST_ALL = ("SELECT * FROM waitlist_entries WHERE clinic_id = ? "
             "ORDER BY CASE priority WHEN 'urgent' THEN 0 ELSE 1 END, created_at, id")
_LIST_ACTIVE = ("SELECT * FROM waitlist_entries WHERE clinic_id = ? AND status IN ('active', 'offered') "
                "ORDER BY CASE priority WHEN 'urgent' THEN 0 ELSE 1 END, created_at, id")
# The first entry, in list_entries order, that can take the slot of a cancelled appointment. It must be active, in the
# same clinic with the same visit type, and the slot's local date must fall in its window. It may not belong to the
# family who cancelled, and may not have already declined or let expire an offer of this same slot.
_NEXT_MATCH = ("SELECT * FROM waitlist_entries WHERE clinic_id = ? AND visit_type = ? AND status = 'active' "
               "AND earliest <= ? AND latest >= ? AND patient_id != ? "
               "AND id NOT IN (SELECT entry_id FROM waitlist_offers WHERE cancelled_appointment_id = ? "
               "AND status IN ('declined', 'expired')) "
               "ORDER BY CASE priority WHEN 'urgent' THEN 0 ELSE 1 END, created_at, id LIMIT 1")
_OFFER_WITH_ENTRY = ("SELECT o.*, e.patient_id, e.visit_type, e.status AS entry_status "
                     "FROM waitlist_offers o JOIN waitlist_entries e ON e.id = o.entry_id ")


class WaitlistError(Exception):
    pass


class SlotUnavailable(WaitlistError, scheduling.SlotTaken):
    """The offered slot was booked by someone else before the family accepted it.

    It is a WaitlistError like every other waitlist failure, and also the SlotTaken that scheduling.book() raised.
    """


# ---------------------------------------------------------------- entries
def add_entry(conn, patient_id: int, clinic_id: str, visit_type: str, earliest: date, latest: date, priority: str = 'routine', now: datetime | None = None) -> int:
    """Put a patient on a clinic's waitlist for a visit type between two local dates (inclusive). Returns the entry id."""
    earliest, latest = _as_date(earliest, 'earliest'), _as_date(latest, 'latest')
    if earliest > latest:
        raise WaitlistError(f'earliest ({earliest}) is after latest ({latest})')
    if priority not in PRIORITIES:
        raise WaitlistError(f"priority must be 'urgent' or 'routine', not {priority!r}")
    if not isinstance(visit_type, str) or not visit_type:
        raise WaitlistError('visit_type is required')
    created_at = _utc(now)
    with db.transaction(conn):
        _require(db.get_patient, conn, patient_id, 'patient')
        _require(db.get_clinic, conn, clinic_id, 'clinic')
        if conn.execute("SELECT 1 FROM waitlist_entries WHERE patient_id = ? AND clinic_id = ? AND status IN ('active', 'offered')",
                        (patient_id, clinic_id)).fetchone():
            raise WaitlistError(f'the patient already has an active waitlist entry for clinic {clinic_id}')
        entry_id = conn.execute(
            'INSERT INTO waitlist_entries (patient_id, clinic_id, visit_type, earliest, latest, priority, created_at) '
            'VALUES (?,?,?,?,?,?,?)',
            (patient_id, clinic_id, visit_type, earliest.isoformat(), latest.isoformat(), priority, iso(created_at))).lastrowid
    log.info('Waitlist entry %s added for clinic %s', entry_id, clinic_id)
    return entry_id


def list_entries(conn, clinic_id: str, active_only: bool = True) -> list[dict]:
    """A clinic's entries: urgent before routine, then oldest first. active_only keeps 'active' and 'offered' entries."""
    rows = conn.execute(_LIST_ACTIVE if active_only else _LIST_ALL, (clinic_id,)).fetchall()
    return [{'id': r['id'], 'patient_id': r['patient_id'], 'clinic_id': r['clinic_id'], 'visit_type': r['visit_type'],
             'earliest': r['earliest'], 'latest': r['latest'], 'priority': r['priority'], 'status': r['status'],
             'created_at': r['created_at']} for r in rows]


def remove_entry(conn, entry_id: int) -> None:
    """Take an entry off the waitlist (status 'removed'). The patient may then join this clinic's waitlist again.

    If the entry holds an open offer, the offer can no longer be accepted. The slot passes to the next family when the
    offer expires (expire_offers), or at once if staff decline the offer (decline_offer).
    """
    with db.transaction(conn):
        status = _entry_status(conn, entry_id)
        if status in ('fulfilled', 'expired'):
            raise WaitlistError(f'waitlist entry {entry_id} is already {status}')
        conn.execute("UPDATE waitlist_entries SET status = 'removed' WHERE id = ?", (entry_id,))
    log.info('Waitlist entry %s removed', entry_id)


def expire_old_entries(conn, now: datetime) -> int:
    """Expire active entries created more than 90 days before now. Returns how many were expired."""
    cutoff = iso(_utc(now) - ENTRY_MAX_AGE)
    with db.transaction(conn):
        count = conn.execute("UPDATE waitlist_entries SET status = 'expired' WHERE status = 'active' AND created_at < ?",
                             (cutoff,)).rowcount
    if count:
        log.info('Expired %s waitlist entries created before %s', count, cutoff)
    return count


# ---------------------------------------------------------------- offers
def on_cancellation(conn, appointment_id: int, now: datetime) -> dict | None:
    """Offer the slot freed by a cancelled appointment to the first matching waitlist entry.

    Returns {'offer_id', 'entry_id', 'patient_id', 'provider_id', 'start_utc', 'expires_at'}, or None when no entry
    matches or the slot cannot be offered: it has already started, or it is still taken (for example, the cancelled
    appointment was an overbook). Calling this again for the same appointment does not make a second offer. It returns
    the offer that is still open, if there is one.
    """
    now = _utc(now)
    with db.transaction(conn):
        try:
            appt = db.get_appointment(conn, appointment_id)
        except KeyError:
            raise WaitlistError(f'appointment {appointment_id} not found') from None
        if appt.status != 'cancelled':
            raise WaitlistError(f'appointment {appointment_id} is {appt.status}, not cancelled')
        earlier = conn.execute(_OFFER_WITH_ENTRY + "WHERE o.cancelled_appointment_id = ? AND o.status IN ('open', 'accepted')",
                               (appointment_id,)).fetchone()
        if earlier is not None:
            return _offer_dict(earlier) if earlier['status'] == 'open' else None
        return _offer_next(conn, appt, now)


def accept_offer(conn, offer_id: int, now: datetime) -> int:
    """Book the offered slot for the waitlisted patient with scheduling.book(). Returns the new appointment id.

    Raises WaitlistError if the offer is no longer open (accepted, declined or expired), its deadline has passed, the
    entry was removed, or the slot has already started. Raises SlotUnavailable (a WaitlistError) if someone else has
    booked the slot in the meantime.
    """
    now = _utc(now)
    with db.transaction(conn):
        offer = _offer_row(conn, offer_id)
        if offer['status'] != 'open':
            raise WaitlistError(f'offer {offer_id} was already {offer["status"]}')
        # Times are stored to the second as ISO UTC strings, which sort chronologically. This is the same test
        # expire_offers applies, so an offer cannot be both acceptable and expired.
        if iso(now) > offer['expires_at']:
            raise WaitlistError(f'offer {offer_id} expired at {offer["expires_at"]}')
        if offer['entry_status'] != 'offered':
            raise WaitlistError(f'waitlist entry {offer["entry_id"]} is {offer["entry_status"]}')
        start_utc = parse_iso(offer['start_utc'])
        if now >= start_utc:
            raise WaitlistError(f'offer {offer_id} is for a slot that started at {offer["start_utc"]}')
        try:
            appointment_id = scheduling.book(conn, offer['patient_id'], offer['provider_id'], start_utc, visit_type=offer['visit_type'])
        except scheduling.SlotTaken as exc:
            raise SlotUnavailable(f'the slot in offer {offer_id} has been booked by someone else') from exc
        conn.execute("UPDATE waitlist_offers SET status = 'accepted', responded_at = ?, booked_appointment_id = ? WHERE id = ?",
                     (iso(now), appointment_id, offer_id))
        conn.execute("UPDATE waitlist_entries SET status = 'fulfilled' WHERE id = ?", (offer['entry_id'],))
    log.info('Waitlist offer %s accepted; booked appointment %s', offer_id, appointment_id)
    return appointment_id


def decline_offer(conn, offer_id: int, now: datetime) -> dict | None:
    """The family turned the offer down. Their entry goes back to active and the slot is offered to the next entry.

    Returns the new offer, or None. The entry is not offered this slot again.
    """
    now = _utc(now)
    with db.transaction(conn):
        offer = _offer_row(conn, offer_id)
        if offer['status'] != 'open':
            raise WaitlistError(f'offer {offer_id} was already {offer["status"]}')
        conn.execute("UPDATE waitlist_offers SET status = 'declined', responded_at = ? WHERE id = ?", (iso(now), offer_id))
        _back_to_active(conn, offer['entry_id'])
        new_offer = _offer_next(conn, db.get_appointment(conn, offer['cancelled_appointment_id']), now)
    log.info('Waitlist offer %s declined', offer_id)
    return new_offer


def expire_offers(conn, now: datetime) -> list[dict]:
    """Expire every open offer whose deadline is before now, and offer each of those slots to the next entry.

    Returns the new offers.
    """
    now = _utc(now)
    new_offers = []
    with db.transaction(conn):
        expired = conn.execute("SELECT * FROM waitlist_offers WHERE status = 'open' AND expires_at < ? ORDER BY expires_at, id",
                               (iso(now),)).fetchall()
        # Close all of them first, so that every family whose offer lapsed is back in the queue before any slot moves on.
        for offer in expired:
            conn.execute("UPDATE waitlist_offers SET status = 'expired' WHERE id = ?", (offer['id'],))
            _back_to_active(conn, offer['entry_id'])
        for offer in expired:
            new_offer = _offer_next(conn, db.get_appointment(conn, offer['cancelled_appointment_id']), now)
            if new_offer is not None:
                new_offers.append(new_offer)
    if expired:
        log.info('Expired %s waitlist offers; made %s new offers', len(expired), len(new_offers))
    return new_offers


# ---------------------------------------------------------------- helpers
def _offer_next(conn, appt, now: datetime) -> dict | None:
    """Offer the slot of cancelled appointment `appt` to the next matching entry. Runs in the caller's transaction."""
    if appt.start_utc <= now:
        return None  # the slot has started; there is nothing left to offer
    if not _slot_is_free(conn, appt):
        return None
    entry = conn.execute(_NEXT_MATCH, (appt.clinic_id, appt.visit_type, appt.local_date, appt.local_date, appt.patient_id,
                                       appt.id)).fetchone()
    if entry is None:
        return None
    expires_at = now + OFFER_TTL
    offer_id = conn.execute(
        'INSERT INTO waitlist_offers (entry_id, cancelled_appointment_id, provider_id, start_utc, created_at, expires_at) '
        'VALUES (?,?,?,?,?,?)', (entry['id'], appt.id, appt.provider_id, iso(appt.start_utc), iso(now), iso(expires_at))).lastrowid
    conn.execute("UPDATE waitlist_entries SET status = 'offered' WHERE id = ?", (entry['id'],))
    log.info('Waitlist offer %s: slot freed by appointment %s offered to entry %s', offer_id, appt.id, entry['id'])
    return {'offer_id': offer_id, 'entry_id': entry['id'], 'patient_id': entry['patient_id'], 'provider_id': appt.provider_id,
            'start_utc': appt.start_utc, 'expires_at': expires_at}


def _slot_is_free(conn, appt) -> bool:
    """True when no other booked, non-overbook appointment overlaps the cancelled one (the check scheduling.book makes)."""
    return not any(not a.overbook and a.start_utc < appt.end_utc and appt.start_utc < a.end_utc
                   for a in db.appointments_for_provider_day(conn, appt.provider_id, appt.local_date))


def _back_to_active(conn, entry_id: int) -> None:
    # Only an entry that is waiting on this offer goes back to the queue. A removed entry stays removed.
    conn.execute("UPDATE waitlist_entries SET status = 'active' WHERE id = ? AND status = 'offered'", (entry_id,))


def _offer_row(conn, offer_id: int):
    row = conn.execute(_OFFER_WITH_ENTRY + 'WHERE o.id = ?', (offer_id,)).fetchone()
    if row is None:
        raise WaitlistError(f'waitlist offer {offer_id} not found')
    return row


def _offer_dict(row) -> dict:
    return {'offer_id': row['id'], 'entry_id': row['entry_id'], 'patient_id': row['patient_id'], 'provider_id': row['provider_id'],
            'start_utc': parse_iso(row['start_utc']), 'expires_at': parse_iso(row['expires_at'])}


def _entry_status(conn, entry_id: int) -> str:
    row = conn.execute('SELECT status FROM waitlist_entries WHERE id = ?', (entry_id,)).fetchone()
    if row is None:
        raise WaitlistError(f'waitlist entry {entry_id} not found')
    return row['status']


def _require(lookup, conn, key, what: str) -> None:
    try:
        lookup(conn, key)
    except KeyError:
        raise WaitlistError(f'unknown {what} {key!r}') from None


def _as_date(value, name: str) -> date:
    if isinstance(value, str):
        try:
            value = date.fromisoformat(value)
        except ValueError:
            raise WaitlistError(f'{name} is not an ISO date: {value!r}') from None
    if isinstance(value, datetime) or not isinstance(value, date):
        raise WaitlistError(f'{name} must be a calendar date, not {value!r}')
    return value


def _utc(now: datetime | None) -> datetime:
    """`now` as an aware UTC datetime. Naive values are taken to be UTC, as timeutil.iso does. None means the current time."""
    if now is None:
        return datetime.now(timezone.utc)
    if not isinstance(now, datetime):
        raise WaitlistError(f'now must be a datetime, not {now!r}')
    return now.replace(tzinfo=timezone.utc) if now.tzinfo is None else now.astimezone(timezone.utc)
