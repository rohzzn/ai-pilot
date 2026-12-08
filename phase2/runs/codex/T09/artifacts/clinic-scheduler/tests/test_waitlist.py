from contextlib import closing
from datetime import date, datetime, timedelta, timezone

import pytest

from clinicsched import db, scheduling, waitlist
from clinicsched.timeutil import UTC, parse_iso

DAY = date(2026, 3, 10)
START = datetime(2026, 3, 10, 12, tzinfo=UTC)
NOW = datetime(2026, 3, 5, 14, tzinfo=UTC)
MICROSECOND = timedelta(microseconds=1)


def _add(conn, patient_id, *, clinic='PULM', visit_type='return', earliest=DAY, latest=DAY, priority='routine', now=NOW):
    return waitlist.add_entry(conn, patient_id, clinic, visit_type, earliest, latest, priority=priority, now=now)


def _statuses(conn, *, active_only=True):
    return {entry['id']: entry['status'] for entry in waitlist.list_entries(conn, 'PULM', active_only)}


@pytest.mark.parametrize('earliest, latest, priority', [
    (DAY + timedelta(days=1), DAY, 'routine'),
    (DAY, DAY, 'high'),
    (START, DAY, 'routine'),
])
def test_add_entry_rejects_invalid_dates_and_priority(conn, earliest, latest, priority):
    with pytest.raises(waitlist.WaitlistError):
        _add(conn, 1, earliest=earliest, latest=latest, priority=priority)
    assert waitlist.list_entries(conn, 'PULM') == []


def test_only_one_active_entry_per_patient_and_clinic(conn):
    original = _add(conn, 2)
    with pytest.raises(waitlist.WaitlistError):
        _add(conn, 2, visit_type='new')
    _add(conn, 2, clinic='URG')

    waitlist.remove_entry(conn, original)
    replacement = _add(conn, 2)
    assert _statuses(conn) == {replacement: 'active'}
    assert _statuses(conn, active_only=False) == {original: 'removed', replacement: 'active'}


def test_entries_persist_and_sort_by_priority_time_and_id(conn, db_path):
    routine = _add(conn, 1, now=NOW - timedelta(days=1))
    newer = _add(conn, 2, priority='urgent', now=NOW + MICROSECOND)
    first = _add(conn, 3, priority='urgent')
    second = _add(conn, 4, priority='urgent', now=NOW.astimezone(timezone(timedelta(hours=-5))))

    with closing(db.connect(db_path)) as reopened:
        entries = waitlist.list_entries(reopened, 'PULM')
        assert [entry['id'] for entry in entries] == [first, second, newer, routine]
        assert parse_iso(entries[1]['created_at']) == NOW
        assert parse_iso(entries[2]['created_at']) == NOW + MICROSECOND
        assert entries[0] == {
            'id': first, 'patient_id': 3, 'clinic_id': 'PULM', 'visit_type': 'return',
            'earliest': DAY.isoformat(), 'latest': DAY.isoformat(), 'priority': 'urgent',
            'status': 'active', 'created_at': entries[1]['created_at'],
        }


def test_cancellation_matches_clinic_visit_type_and_inclusive_local_dates(conn):
    start = datetime(2026, 1, 11, 0, 15, tzinfo=UTC)
    local_day = date(2026, 1, 10)
    now = start - timedelta(days=1)
    for patient_id, clinic, visit_type, day in [
        (1, 'URG', 'urgent', local_day),
        (2, 'URG', 'return', local_day),
        (3, 'URG', 'urgent', start.date()),
        (4, 'PULM', 'urgent', local_day),
    ]:
        _add(conn, patient_id, clinic=clinic, visit_type=visit_type, earliest=day, latest=day, priority='urgent', now=now)
    match = _add(conn, 4, clinic='URG', visit_type='urgent', earliest=local_day, latest=local_day, now=now)
    appointment_id = scheduling.book(conn, 1, 3, start, visit_type='urgent')

    result = scheduling.cancel(conn, appointment_id, now)
    offer = result['offer']
    assert result['appointment_id'] == appointment_id and result['late_fee'] == 0.0
    assert offer == {
        'offer_id': offer['offer_id'], 'entry_id': match, 'patient_id': 4, 'provider_id': 3,
        'start_utc': start, 'expires_at': now + timedelta(hours=2),
    }
    assert offer['start_utc'].tzinfo == offer['expires_at'].tzinfo == UTC
    assert waitlist.on_cancellation(conn, appointment_id, now + timedelta(minutes=1)) == offer


def test_cancel_without_matching_entries_still_returns_fee_and_offer_key(conn):
    appointment_id = scheduling.book(conn, 1, 1, START)
    assert scheduling.cancel(conn, appointment_id, START - timedelta(hours=2)) == {
        'appointment_id': appointment_id, 'late_fee': 25.0, 'offer': None,
    }


def test_accept_at_deadline_books_slot_and_fulfills_entry(conn):
    entry = _add(conn, 2, visit_type='new')
    original_id = scheduling.book(conn, 1, 1, START, visit_type='new')
    offer = scheduling.cancel(conn, original_id, NOW)['offer']
    assert _statuses(conn) == {entry: 'offered'}

    new_id = waitlist.accept_offer(conn, offer['offer_id'], offer['expires_at'])
    appointment = db.get_appointment(conn, new_id)
    assert appointment.patient_id == 2 and appointment.provider_id == 1
    assert appointment.start_utc == START and appointment.visit_type == 'new'
    assert appointment.end_utc - START == timedelta(minutes=40)
    assert _statuses(conn) == {}
    assert _statuses(conn, active_only=False) == {entry: 'fulfilled'}
    with pytest.raises(waitlist.WaitlistError):
        waitlist.accept_offer(conn, offer['offer_id'], offer['expires_at'])
    _add(conn, 2, visit_type='new')
    assert waitlist.on_cancellation(conn, original_id, NOW) is None


def test_accept_can_fill_a_cancelled_overbook(conn):
    scheduling.book(conn, 1, 1, START)
    original_id = scheduling.book(conn, 3, 1, START, overbook=True)
    _add(conn, 2)
    offer = scheduling.cancel(conn, original_id, NOW)['offer']

    appointment = db.get_appointment(conn, waitlist.accept_offer(conn, offer['offer_id'], NOW))
    assert appointment.overbook and appointment.patient_id == 2 and appointment.start_utc == START


def test_expired_and_declined_offers_pass_to_next_entry_once(conn):
    first = _add(conn, 2, priority='urgent')
    second = _add(conn, 3)
    third = _add(conn, 4)
    original_id = scheduling.book(conn, 1, 1, START)
    offer = scheduling.cancel(conn, original_id, NOW + MICROSECOND)['offer']
    assert offer['entry_id'] == first
    assert waitlist.expire_offers(conn, offer['expires_at']) == []

    now = offer['expires_at'] + MICROSECOND
    with pytest.raises(waitlist.WaitlistError):
        waitlist.accept_offer(conn, offer['offer_id'], now)
    next_offer, = waitlist.expire_offers(conn, now)
    assert next_offer['entry_id'] == second and next_offer['expires_at'] == now + timedelta(hours=2)
    assert next_offer['start_utc'] == START and next_offer['provider_id'] == 1
    assert _statuses(conn) == {first: 'active', second: 'offered', third: 'active'}

    last_offer = waitlist.decline_offer(conn, next_offer['offer_id'], now)
    assert last_offer['entry_id'] == third
    with pytest.raises(waitlist.WaitlistError):
        waitlist.accept_offer(conn, next_offer['offer_id'], now)
    assert waitlist.decline_offer(conn, last_offer['offer_id'], now) is None
    assert _statuses(conn) == {first: 'active', second: 'active', third: 'active'}


def test_offered_entries_are_skipped_until_all_due_offers_expire(conn):
    first = _add(conn, 2, priority='urgent')
    second = _add(conn, 3)
    first_slot = scheduling.book(conn, 1, 1, START)
    second_slot = scheduling.book(conn, 4, 2, START)

    first_offer = scheduling.cancel(conn, first_slot, NOW)['offer']
    second_offer = scheduling.cancel(conn, second_slot, NOW)['offer']
    assert [first_offer['entry_id'], second_offer['entry_id']] == [first, second]

    replacements = waitlist.expire_offers(conn, NOW + timedelta(hours=3))
    assert [(offer['provider_id'], offer['entry_id']) for offer in replacements] == [(1, second), (2, first)]


def test_old_entry_expiration_only_applies_to_active_entries_older_than_90_days(conn):
    cutoff = NOW - timedelta(days=90)
    offered = _add(conn, 2, now=cutoff - MICROSECOND, priority='urgent')
    older = _add(conn, 3, now=cutoff - MICROSECOND)
    boundary = _add(conn, 4, now=cutoff)
    original_id = scheduling.book(conn, 1, 1, START)
    assert scheduling.cancel(conn, original_id, NOW)['offer']['entry_id'] == offered

    assert waitlist.expire_old_entries(conn, NOW) == 1
    assert _statuses(conn) == {offered: 'offered', boundary: 'active'}
    assert waitlist.expire_old_entries(conn, NOW + MICROSECOND) == 1
    assert _statuses(conn, active_only=False) == {offered: 'offered', older: 'expired', boundary: 'expired'}
    _add(conn, 3)


def test_removing_an_offered_entry_closes_its_offer(conn):
    entry = _add(conn, 2)
    original_id = scheduling.book(conn, 1, 1, START)
    offer = scheduling.cancel(conn, original_id, NOW)['offer']
    with pytest.raises(waitlist.WaitlistError):
        _add(conn, 2)

    waitlist.remove_entry(conn, entry)
    with pytest.raises(waitlist.WaitlistError):
        waitlist.accept_offer(conn, offer['offer_id'], NOW)
    replacement = _add(conn, 2)
    assert waitlist.expire_offers(conn, NOW + timedelta(hours=3)) == []
    assert _statuses(conn, active_only=False) == {entry: 'removed', replacement: 'active'}


def test_acceptance_can_be_retried_if_slot_is_taken(conn):
    entry = _add(conn, 2)
    original_id = scheduling.book(conn, 1, 1, START)
    offer = scheduling.cancel(conn, original_id, NOW)['offer']
    other_id = scheduling.book(conn, 3, 1, START)

    with pytest.raises(waitlist.WaitlistError):
        waitlist.accept_offer(conn, offer['offer_id'], NOW)
    assert _statuses(conn) == {entry: 'offered'}

    scheduling.cancel(conn, other_id, NOW + timedelta(minutes=1))
    new_id = waitlist.accept_offer(conn, offer['offer_id'], NOW + timedelta(minutes=2))
    assert db.get_appointment(conn, new_id).patient_id == 2


def test_waitlist_acceptance_and_booking_roll_back_together(conn):
    entry = _add(conn, 2)
    original_id = scheduling.book(conn, 1, 1, START)
    offer = scheduling.cancel(conn, original_id, NOW)['offer']

    with pytest.raises(RuntimeError, match='rollback'):
        with db.write_transaction(conn):
            waitlist.accept_offer(conn, offer['offer_id'], NOW)
            raise RuntimeError('rollback')

    assert db.appointments_for_provider_day(conn, 1, DAY.isoformat()) == []
    assert _statuses(conn) == {entry: 'offered'}
    assert waitlist.accept_offer(conn, offer['offer_id'], NOW)
