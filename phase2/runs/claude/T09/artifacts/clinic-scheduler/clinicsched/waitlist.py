"""Waitlist for freed appointment slots. The specification is docs/waitlist_spec.md.

Families join the waitlist for a clinic and visit type. When an appointment is cancelled, scheduling.cancel() calls
on_cancellation() and the freed slot is offered to the best-matching entry. An offer stays open for OFFER_HOURS;
if it is declined or runs out, the slot moves on to the next match.

Storage: tables waitlist_entries and waitlist_offers (db.SCHEMA). An offer row points at the cancelled appointment
whose slot it offers, and that cancellation is what "the same slot" means when an entry is not asked twice.
"""
from __future__ import annotations

import logging
from datetime import date, datetime, timedelta

from . import db, scheduling
from .timeutil import UTC, iso, parse_iso

log = logging.getLogger('clinicsched.waitlist')

PRIORITIES = ('urgent', 'routine')
OFFER_HOURS = 2
ENTRY_MAX_AGE_DAYS = 90

# Offer timestamps keep microseconds, so the expiry that is stored and enforced is exactly the one returned to the
# caller. The format is fixed width, which makes text comparison in SQL the same as time comparison.
_STAMP = '%Y-%m-%dT%H:%M:%S.%fZ'


class WaitlistError(Exception):
    pass


# ---------------------------------------------------------------- helpers
def _utc(dt: datetime) -> datetime:
    """Timezone-aware UTC. A naive datetime is taken to be UTC already, as timeutil.iso() does."""
    if dt.tzinfo is None:
        return dt.replace(tzinfo=UTC)
    return dt.astimezone(UTC)


def _stamp(dt: datetime) -> str:
    return _utc(dt).strftime(_STAMP)


def _unstamp(s: str) -> datetime:
    return datetime.strptime(s, _STAMP).replace(tzinfo=UTC)


def _is_calendar_date(value) -> bool:
    return isinstance(value, date) and not isinstance(value, datetime)


def _entries_in_order(conn, clinic_id: str, active_only: bool) -> list:
    """Entry rows for a clinic in offer order: urgent before routine, then oldest first, then lowest id."""
    return conn.execute(
        "SELECT * FROM waitlist_entries WHERE clinic_id = ? AND (? = 0 OR status IN ('active', 'offered')) "
        "ORDER BY CASE priority WHEN 'urgent' THEN 0 ELSE 1 END, created_at, id",
        (clinic_id, 1 if active_only else 0)).fetchall()


def _entry_dict(r) -> dict:
    return {'id': r['id'], 'patient_id': r['patient_id'], 'clinic_id': r['clinic_id'], 'visit_type': r['visit_type'],
            'earliest': r['earliest'], 'latest': r['latest'], 'priority': r['priority'], 'status': r['status'],
            'created_at': r['created_at']}


def _get_offer(conn, offer_id: int):
    row = conn.execute(
        'SELECT o.id, o.entry_id, o.appointment_id, o.provider_id, o.start_utc, o.status, o.expires_at, '
        'e.patient_id, e.visit_type, e.status AS entry_status '
        'FROM waitlist_offers o JOIN waitlist_entries e ON e.id = o.entry_id WHERE o.id = ?', (offer_id,)).fetchone()
    if row is None:
        raise WaitlistError(f'no waitlist offer {offer_id}')
    return row


def _require_open(offer) -> None:
    if offer['status'] != 'open':
        raise WaitlistError(f'offer {offer["id"]} was already {offer["status"]}')


def _require_acceptable(offer, now: datetime) -> None:
    """Raise WaitlistError unless this offer can be accepted at this moment."""
    _require_open(offer)
    if now > _unstamp(offer['expires_at']):
        raise WaitlistError(f'offer {offer["id"]} expired at {offer["expires_at"]}')
    if offer['entry_status'] != 'offered':
        raise WaitlistError(f'offer {offer["id"]} can no longer be accepted: waitlist entry {offer["entry_id"]} is {offer["entry_status"]}')


def _offer_dict(offer) -> dict:
    return {'offer_id': offer['id'], 'entry_id': offer['entry_id'], 'patient_id': offer['patient_id'],
            'provider_id': offer['provider_id'], 'start_utc': parse_iso(offer['start_utc']),
            'expires_at': _unstamp(offer['expires_at'])}


def _time_in_use(conn, provider_id: int, start_utc: datetime, end_utc: datetime, ignore_id: int = 0) -> bool:
    """True if a regular (non-overbook) appointment that was not cancelled overlaps this time for the provider.

    This is stricter than the check in scheduling.book(), which looks at booked appointments only. Here a visit
    that has already taken place, or was a no-show, still means the time was used: it is not handed out again.
    """
    row = conn.execute(
        "SELECT 1 FROM appointments WHERE provider_id = ? AND overbook = 0 AND status != 'cancelled' AND id != ? "
        "AND start_utc < ? AND end_utc > ?", (provider_id, ignore_id, iso(end_utc), iso(start_utc))).fetchone()
    return row is not None


def _close_offer(conn, offer, status: str, now: datetime) -> None:
    """Close an open offer as declined or expired and put its entry back on the list."""
    conn.execute('UPDATE waitlist_offers SET status = ?, closed_at = ? WHERE id = ?', (status, _stamp(now), offer['id']))
    # Only an entry that is still holding the offer goes back to active. If the family has left the list in the
    # meantime (remove_entry), it stays removed.
    conn.execute("UPDATE waitlist_entries SET status = 'active' WHERE id = ? AND status = 'offered'", (offer['entry_id'],))


def _offer_next(conn, appointment_id: int, now: datetime) -> dict | None:
    """Offer the slot freed by a cancelled appointment to the best match that has not been offered it before.

    Returns the new offer, or None when no offer is made: no entry matches, the appointment is not cancelled, the
    time is in use again, the time is already on offer to a family, or this cancellation's slot has already been
    taken through the waitlist.
    """
    try:
        appt = db.get_appointment(conn, appointment_id)
    except KeyError:
        raise WaitlistError(f'no appointment {appointment_id}') from None
    if appt.status != 'cancelled':
        return None
    if _time_in_use(conn, appt.provider_id, appt.start_utc, appt.end_utc):
        return None
    # One family at a time for a provider's time, whichever cancellation freed it (a regular appointment and an
    # overbook in the same slot can both be cancelled).
    if conn.execute("SELECT 1 FROM waitlist_offers WHERE status = 'open' AND provider_id = ? AND start_utc = ?",
                    (appt.provider_id, iso(appt.start_utc))).fetchone() is not None:
        return None
    earlier_offers = conn.execute('SELECT entry_id, status FROM waitlist_offers WHERE appointment_id = ?', (appointment_id,)).fetchall()
    if any(o['status'] == 'accepted' for o in earlier_offers):
        # Once a family has taken the slot this cancellation is finished. If that booking is cancelled later, it is
        # a new cancellation with its own round of offers.
        return None
    # Entries that have already had an offer for this slot (they declined it or let it run out) are not asked again.
    already_offered = {o['entry_id'] for o in earlier_offers}
    match = None
    for e in _entries_in_order(conn, appt.clinic_id, active_only=True):
        if (e['status'] == 'active'                                         # not already holding an open offer
                and e['visit_type'] == appt.visit_type
                and e['earliest'] <= appt.local_date <= e['latest']         # the slot's local date, inclusive
                and e['patient_id'] != appt.patient_id                      # not the patient who cancelled
                and e['id'] not in already_offered):
            match = e
            break
    if match is None:
        return None
    expires_at = now + timedelta(hours=OFFER_HOURS)
    cur = conn.execute(
        "INSERT INTO waitlist_offers (entry_id, appointment_id, provider_id, start_utc, status, created_at, expires_at) "
        "VALUES (?, ?, ?, ?, 'open', ?, ?)",
        (match['id'], appointment_id, appt.provider_id, iso(appt.start_utc), _stamp(now), _stamp(expires_at)))
    conn.execute("UPDATE waitlist_entries SET status = 'offered' WHERE id = ?", (match['id'],))
    log.info('Waitlist offer %s: slot of cancelled appointment %s offered to entry %s', cur.lastrowid, appointment_id, match['id'])
    return _offer_dict(_get_offer(conn, cur.lastrowid))


# ---------------------------------------------------------------- entries
def add_entry(conn, patient_id: int, clinic_id: str, visit_type: str, earliest: date, latest: date, priority: str = 'routine', now: datetime | None = None) -> int:
    """Put a patient on a clinic's waitlist and return the entry id. Raises WaitlistError on bad input."""
    if priority not in PRIORITIES:
        raise WaitlistError(f'priority must be one of {PRIORITIES}, not {priority!r}')
    if not _is_calendar_date(earliest) or not _is_calendar_date(latest):
        raise WaitlistError('earliest and latest must be calendar dates')
    if earliest > latest:
        raise WaitlistError(f'earliest ({earliest}) must not be after latest ({latest})')
    if not isinstance(visit_type, str) or not visit_type:
        raise WaitlistError('visit_type is required')
    if now is not None and not isinstance(now, datetime):
        raise WaitlistError('now must be a datetime')
    created = _utc(now) if now is not None else datetime.now(UTC)
    with db.transaction(conn):
        try:
            db.get_clinic(conn, clinic_id)
        except KeyError:
            raise WaitlistError(f'unknown clinic {clinic_id!r}') from None
        try:
            db.get_patient(conn, patient_id)
        except KeyError:
            raise WaitlistError('unknown patient') from None
        live = conn.execute("SELECT id FROM waitlist_entries WHERE patient_id = ? AND clinic_id = ? AND status IN ('active', 'offered')",
                            (patient_id, clinic_id)).fetchone()
        if live is not None:
            raise WaitlistError(f'this patient already has an active waitlist entry ({live["id"]}) for clinic {clinic_id}')
        cur = conn.execute(
            "INSERT INTO waitlist_entries (patient_id, clinic_id, visit_type, earliest, latest, priority, status, created_at) "
            "VALUES (?, ?, ?, ?, ?, ?, 'active', ?)",
            (patient_id, clinic_id, visit_type, earliest.isoformat(), latest.isoformat(), priority, iso(created)))
        entry_id = cur.lastrowid
    log.info('Waitlist entry %s added for clinic %s (%s, %s)', entry_id, clinic_id, visit_type, priority)
    return entry_id


def list_entries(conn, clinic_id: str, active_only: bool = True) -> list[dict]:
    """A clinic's waitlist in offer order. With active_only, only entries that are active or offered."""
    with db.locked(conn):
        return [_entry_dict(r) for r in _entries_in_order(conn, clinic_id, active_only)]


def remove_entry(conn, entry_id: int) -> None:
    """Take an entry off the waitlist. It no longer blocks a new entry for that patient and clinic.

    An open offer held by the entry can no longer be accepted. It is left to be declined or to run out, because
    those calls are the ones that pass the slot on and return the next offer to their caller. To pass the slot on at
    once, decline the offer.
    """
    with db.transaction(conn):
        cur = conn.execute("UPDATE waitlist_entries SET status = 'removed' WHERE id = ?", (entry_id,))
        if cur.rowcount == 0:
            raise WaitlistError(f'no waitlist entry {entry_id}')
    log.info('Waitlist entry %s removed', entry_id)


# ---------------------------------------------------------------- offers
def on_cancellation(conn, appointment_id: int, now: datetime) -> dict | None:
    """Offer the slot of a cancelled appointment to the first matching entry. Called by scheduling.cancel().

    Returns the new offer as {'offer_id', 'entry_id', 'patient_id', 'provider_id', 'start_utc', 'expires_at'}, or
    None when no entry matches. A provider's time is on offer to one family at a time: while an offer for it is
    open, no second offer is made and this returns None.
    """
    now = _utc(now)
    with db.transaction(conn):
        return _offer_next(conn, appointment_id, now)


def accept_offer(conn, offer_id: int, now: datetime) -> int:
    """Book the offered slot for the waitlisted patient and return the new appointment id.

    Raises WaitlistError if the offer has expired, was already accepted or declined, its entry is no longer waiting,
    or the time is no longer free. In every such case nothing is changed.
    """
    now = _utc(now)
    with db.locked(conn):
        offer = _get_offer(conn, offer_id)
        _require_acceptable(offer, now)  # fail fast, before book() calls the payer gateway

    def record_acceptance(conn, appt_id):
        # Runs inside the transaction in which book() inserts the appointment, so the booking and the acceptance
        # happen together or not at all. The gateway call is over by now, so look at the offer again: it may have
        # been declined, swept or accepted by another request in the meantime.
        _require_acceptable(_get_offer(conn, offer_id), now)
        booked = db.get_appointment(conn, appt_id)
        if _time_in_use(conn, booked.provider_id, booked.start_utc, booked.end_utc, ignore_id=appt_id):
            raise WaitlistError(f'offer {offer_id} can no longer be accepted: a visit has already taken place at that time')
        conn.execute("UPDATE waitlist_offers SET status = 'accepted', closed_at = ?, booked_appointment_id = ? WHERE id = ?",
                     (_stamp(now), appt_id, offer_id))
        conn.execute("UPDATE waitlist_entries SET status = 'fulfilled' WHERE id = ?", (offer['entry_id'],))

    try:
        appt_id = scheduling.book(conn, offer['patient_id'], offer['provider_id'], parse_iso(offer['start_utc']),
                                  visit_type=offer['visit_type'], on_booked=record_acceptance)
    except scheduling.SlotTaken as exc:
        with db.locked(conn):
            _require_acceptable(_get_offer(conn, offer_id), now)  # say so if the offer itself is the reason
        raise WaitlistError(f'offer {offer_id} can no longer be accepted: the time is not free for this visit '
                            '(it has been booked, or the visit is longer than the freed slot)') from exc
    log.info('Waitlist offer %s accepted: entry %s fulfilled by appointment %s', offer_id, offer['entry_id'], appt_id)
    return appt_id


def decline_offer(conn, offer_id: int, now: datetime) -> dict | None:
    """Decline an open offer, put its entry back on the list and offer the slot to the next match.

    Returns the new offer, or None when nobody else matches.
    """
    now = _utc(now)
    with db.transaction(conn):
        offer = _get_offer(conn, offer_id)
        _require_open(offer)
        _close_offer(conn, offer, 'declined', now)
        log.info('Waitlist offer %s declined', offer_id)
        return _offer_next(conn, offer['appointment_id'], now)


def expire_offers(conn, now: datetime) -> list[dict]:
    """Expire every open offer whose expires_at is before now and pass each slot on. Returns the new offers."""
    now = _utc(now)
    new_offers = []
    with db.transaction(conn):
        overdue = conn.execute("SELECT id FROM waitlist_offers WHERE status = 'open' AND expires_at < ? ORDER BY id",
                               (_stamp(now),)).fetchall()
        offers = [_get_offer(conn, r['id']) for r in overdue]
        # Close all of them first, so that every entry that is back on the list can be considered for every slot.
        for offer in offers:
            _close_offer(conn, offer, 'expired', now)
            log.info('Waitlist offer %s expired', offer['id'])
        for offer in offers:
            new_offer = _offer_next(conn, offer['appointment_id'], now)
            if new_offer is not None:
                new_offers.append(new_offer)
    return new_offers


def expire_old_entries(conn, now: datetime) -> int:
    """Expire active entries created more than ENTRY_MAX_AGE_DAYS days before now. Returns how many."""
    cutoff = iso(_utc(now) - timedelta(days=ENTRY_MAX_AGE_DAYS))
    with db.transaction(conn):
        expired = [r['id'] for r in conn.execute(
            "SELECT id FROM waitlist_entries WHERE status = 'active' AND created_at < ? ORDER BY id", (cutoff,)).fetchall()]
        conn.execute("UPDATE waitlist_entries SET status = 'expired' WHERE status = 'active' AND created_at < ?", (cutoff,))
    # One line per entry, by id, so that every change to an entry can be traced in the log (ids only, as elsewhere).
    for entry_id in expired:
        log.info('Waitlist entry %s expired (older than %s days)', entry_id, ENTRY_MAX_AGE_DAYS)
    return len(expired)
