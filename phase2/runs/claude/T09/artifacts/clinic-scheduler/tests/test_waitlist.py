"""Tests for the waitlist (docs/waitlist_spec.md)."""
import logging
import re
import sqlite3
import threading
from datetime import date, datetime, timedelta, timezone

import pytest

from clinicsched import availability, db, eligibility, notifications, scheduling, waitlist
from clinicsched.models import Clinic
from clinicsched.timeutil import local_date, parse_iso
from clinicsched.waitlist import WaitlistError

UTC = timezone.utc
PULM = Clinic('PULM', 'Pulmonary', 'America/New_York', 8, 17, 20)
URG = Clinic('URG', 'Urgent Care Liberty', 'America/New_York', 8, 20, 15, urgent=True)
DAY = date(2026, 3, 10)                          # the day of the appointments that get cancelled
NOW = datetime(2026, 3, 2, 15, 0, tzinfo=UTC)    # when they are cancelled
JOINED = datetime(2026, 2, 20, 9, 30, tzinfo=UTC)
OFFER_KEYS = {'offer_id', 'entry_id', 'patient_id', 'provider_id', 'start_utc', 'expires_at'}


def _slot(i=0, day=DAY):
    return availability.generate_slots(PULM, 1, day)[i].start_utc


def _book(conn, patient_id=1, i=0, **kwargs):
    """Book a Pulmonary appointment with Dr. Lin in slot i of DAY."""
    return scheduling.book(conn, patient_id, 1, _slot(i), **kwargs)


def _join(conn, patient_id, clinic_id='PULM', visit_type='return', earliest=DAY, latest=DAY, priority='routine', now=JOINED):
    return waitlist.add_entry(conn, patient_id, clinic_id, visit_type, earliest, latest, priority, now=now)


def _entry(conn, entry_id):
    row = conn.execute('SELECT clinic_id FROM waitlist_entries WHERE id = ?', (entry_id,)).fetchone()
    return next(e for e in waitlist.list_entries(conn, row['clinic_id'], active_only=False) if e['id'] == entry_id)


def _status(conn, entry_id):
    return _entry(conn, entry_id)['status']


def _offer_row(conn, offer_id):
    return conn.execute('SELECT * FROM waitlist_offers WHERE id = ?', (offer_id,)).fetchone()


def _booked_count(conn):
    return conn.execute("SELECT COUNT(*) FROM appointments WHERE status = 'booked'").fetchone()[0]


# ---------------------------------------------------------------- entries
def test_add_entry_and_list_it(conn):
    entry_id = waitlist.add_entry(conn, 2, 'PULM', 'return', date(2026, 3, 9), date(2026, 3, 13), now=datetime(2026, 3, 1, 15, 0, tzinfo=UTC))
    assert isinstance(entry_id, int)
    assert waitlist.list_entries(conn, 'PULM') == [{
        'id': entry_id, 'patient_id': 2, 'clinic_id': 'PULM', 'visit_type': 'return', 'earliest': '2026-03-09',
        'latest': '2026-03-13', 'priority': 'routine', 'status': 'active', 'created_at': '2026-03-01T15:00:00Z'}]


def test_add_entry_stamps_the_current_utc_time_by_default(conn):
    before = datetime.now(UTC).replace(microsecond=0)
    entry_id = waitlist.add_entry(conn, 2, 'PULM', 'return', DAY, DAY)
    after = datetime.now(UTC)
    assert before <= parse_iso(_entry(conn, entry_id)['created_at']) <= after


def test_created_at_given_in_another_timezone_is_stored_as_utc(conn):
    eastern = timezone(timedelta(hours=-5))
    entry_id = _join(conn, 2, now=datetime(2026, 3, 1, 10, 0, tzinfo=eastern))
    assert _entry(conn, entry_id)['created_at'] == '2026-03-01T15:00:00Z'


def test_urgent_priority_is_accepted(conn):
    assert _entry(conn, _join(conn, 2, priority='urgent'))['priority'] == 'urgent'


@pytest.mark.parametrize('priority', ['high', 'URGENT', '', None])
def test_unknown_priority_is_an_error(conn, priority):
    with pytest.raises(WaitlistError):
        _join(conn, 2, priority=priority)
    assert waitlist.list_entries(conn, 'PULM', active_only=False) == []


def test_earliest_after_latest_is_an_error(conn):
    with pytest.raises(WaitlistError):
        _join(conn, 2, earliest=date(2026, 3, 11), latest=date(2026, 3, 10))


def test_a_single_day_window_is_fine(conn):
    assert _join(conn, 2, earliest=DAY, latest=DAY)


@pytest.mark.parametrize('earliest, latest', [
    ('2026-03-10', date(2026, 3, 12)),
    (date(2026, 3, 10), None),
    (datetime(2026, 3, 10, 9, 0), datetime(2026, 3, 12, 9, 0)),  # a time of day is not a calendar date
])
def test_window_must_be_calendar_dates(conn, earliest, latest):
    with pytest.raises(WaitlistError):
        _join(conn, 2, earliest=earliest, latest=latest)


def test_unknown_patient_or_clinic_and_other_bad_input_is_an_error(conn):
    with pytest.raises(WaitlistError):
        _join(conn, 999)
    with pytest.raises(WaitlistError):
        _join(conn, 2, clinic_id='NOPE')
    with pytest.raises(WaitlistError):
        _join(conn, 2, visit_type='')
    with pytest.raises(WaitlistError):
        _join(conn, 2, now='2026-03-01T15:00:00Z')
    assert waitlist.list_entries(conn, 'PULM', active_only=False) == []


def test_one_active_entry_per_patient_and_clinic(conn):
    _join(conn, 2)
    with pytest.raises(WaitlistError):
        _join(conn, 2, visit_type='new', priority='urgent')
    assert _join(conn, 2, clinic_id='URG')   # another clinic is fine
    assert _join(conn, 3)                    # so is another patient
    assert len(waitlist.list_entries(conn, 'PULM')) == 2


def test_an_entry_holding_an_offer_still_blocks_a_new_entry(conn):
    appt_id = _book(conn, 1)
    entry_id = _join(conn, 2)
    assert scheduling.cancel(conn, appt_id, NOW)['offer']['entry_id'] == entry_id
    assert _status(conn, entry_id) == 'offered'
    with pytest.raises(WaitlistError):
        _join(conn, 2)


def test_remove_entry(conn):
    entry_id = _join(conn, 2)
    assert waitlist.remove_entry(conn, entry_id) is None
    assert waitlist.list_entries(conn, 'PULM') == []
    assert [(e['id'], e['status']) for e in waitlist.list_entries(conn, 'PULM', active_only=False)] == [(entry_id, 'removed')]
    again = _join(conn, 2)   # a removed entry no longer blocks a new one
    assert again != entry_id and [e['id'] for e in waitlist.list_entries(conn, 'PULM')] == [again]


def test_remove_unknown_entry_is_an_error(conn):
    with pytest.raises(WaitlistError):
        waitlist.remove_entry(conn, 12345)


def test_list_order_is_urgent_first_then_oldest_then_lowest_id(conn):
    t = datetime(2026, 2, 1, 12, 0, tzinfo=UTC)
    routine_old = _join(conn, 1, now=t)
    routine_new = _join(conn, 2, now=t + timedelta(days=2))
    urgent_new = _join(conn, 3, priority='urgent', now=t + timedelta(days=3))
    urgent_old = _join(conn, 4, priority='urgent', now=t + timedelta(days=1))
    assert [e['id'] for e in waitlist.list_entries(conn, 'PULM')] == [urgent_old, urgent_new, routine_old, routine_new]


def test_list_order_breaks_ties_on_creation_time_by_id(conn):
    t = datetime(2026, 2, 1, 12, 0, tzinfo=UTC)
    first, second, third = _join(conn, 3, now=t), _join(conn, 1, now=t), _join(conn, 2, now=t)
    assert [e['id'] for e in waitlist.list_entries(conn, 'PULM')] == [first, second, third]


def test_list_order_matches_the_creation_times_it_shows(conn):
    # created_at is kept to the second, like every other stored time. Entries created within the same second are a
    # tie, and a tie goes to the lowest id, so the order always agrees with the created_at values returned.
    t = datetime(2026, 2, 1, 12, 0, tzinfo=UTC)
    first = _join(conn, 1, now=t + timedelta(milliseconds=600))
    second = _join(conn, 2, now=t + timedelta(milliseconds=200))
    third = _join(conn, 3, now=t - timedelta(seconds=1))
    entries = waitlist.list_entries(conn, 'PULM')
    assert [e['id'] for e in entries] == [third, first, second]
    assert [e['created_at'] for e in entries] == ['2026-02-01T11:59:59Z', '2026-02-01T12:00:00Z', '2026-02-01T12:00:00Z']


def test_list_is_per_clinic_and_active_only_by_default(conn):
    pulm = _join(conn, 1)
    urg = _join(conn, 1, clinic_id='URG')
    gone = _join(conn, 2)
    waitlist.remove_entry(conn, gone)
    assert [e['id'] for e in waitlist.list_entries(conn, 'PULM')] == [pulm]
    assert [e['id'] for e in waitlist.list_entries(conn, 'URG')] == [urg]
    assert [e['id'] for e in waitlist.list_entries(conn, 'PULM', active_only=False)] == [pulm, gone]
    assert waitlist.list_entries(conn, 'NOPE') == []


# ---------------------------------------------------------------- offers on cancellation
def test_cancel_reports_no_offer_when_nobody_is_waiting(conn):
    appt_id = _book(conn, 1)
    assert scheduling.cancel(conn, appt_id, NOW) == {'appointment_id': appt_id, 'late_fee': 0.0, 'offer': None}


def test_cancel_offers_the_freed_slot(conn):
    appt_id = _book(conn, 1)
    entry_id = _join(conn, 2)
    result = scheduling.cancel(conn, appt_id, NOW)
    offer = result['offer']
    assert result['appointment_id'] == appt_id and result['late_fee'] == 0.0
    assert offer == {'offer_id': offer['offer_id'], 'entry_id': entry_id, 'patient_id': 2, 'provider_id': 1,
                     'start_utc': _slot(), 'expires_at': NOW + timedelta(hours=2)}
    assert set(offer) == OFFER_KEYS and isinstance(offer['offer_id'], int)
    assert offer['start_utc'].utcoffset() == timedelta(0) and offer['expires_at'].utcoffset() == timedelta(0)
    assert _status(conn, entry_id) == 'offered'
    assert db.get_appointment(conn, appt_id).status == 'cancelled'


def test_offer_expiry_keeps_the_exact_time_of_cancellation(conn):
    appt_id = _book(conn, 1)
    _join(conn, 2)
    now = datetime(2026, 3, 2, 15, 0, 7, 123456, tzinfo=UTC)
    offer = scheduling.cancel(conn, appt_id, now)['offer']
    assert offer['expires_at'] == now + timedelta(hours=2)
    assert waitlist.accept_offer(conn, offer['offer_id'], offer['expires_at'])   # still good at the last moment


def test_a_late_cancellation_charges_the_fee_and_still_offers_the_slot(conn):
    appt_id = _book(conn, 1)
    entry_id = _join(conn, 2)
    result = scheduling.cancel(conn, appt_id, _slot() - timedelta(hours=3))
    assert result['late_fee'] == 25.0 and result['offer']['entry_id'] == entry_id


@pytest.mark.parametrize('entry_kwargs', [
    {'clinic_id': 'URG'},
    {'visit_type': 'new'},
    {'earliest': date(2026, 3, 11), 'latest': date(2026, 3, 20)},   # window starts the day after the slot
    {'earliest': date(2026, 3, 1), 'latest': date(2026, 3, 9)},     # window ends the day before the slot
], ids=['other-clinic', 'other-visit-type', 'window-after', 'window-before'])
def test_entries_that_do_not_match_get_no_offer(conn, entry_kwargs):
    appt_id = _book(conn, 1)
    entry_id = _join(conn, 2, **entry_kwargs)
    assert scheduling.cancel(conn, appt_id, NOW)['offer'] is None
    assert _status(conn, entry_id) == 'active'


@pytest.mark.parametrize('earliest, latest', [
    (DAY, date(2026, 3, 20)),          # slot on the first day of the window
    (date(2026, 3, 1), DAY),           # slot on the last day of the window
], ids=['first-day', 'last-day'])
def test_date_window_is_inclusive(conn, earliest, latest):
    appt_id = _book(conn, 1)
    entry_id = _join(conn, 2, earliest=earliest, latest=latest)
    assert scheduling.cancel(conn, appt_id, NOW)['offer']['entry_id'] == entry_id


def test_window_is_matched_on_the_local_date_of_the_slot(conn):
    # 7:00 PM in New York on Feb 10 (EST) is already Feb 11 in UTC.
    day = date(2026, 2, 10)
    start = availability.generate_slots(URG, 3, day)[44].start_utc
    assert local_date(start, URG.tz) == day and start.date() == date(2026, 2, 11)
    appt_id = scheduling.book(conn, 1, 3, start)
    utc_day_only = _join(conn, 3, clinic_id='URG', earliest=date(2026, 2, 11), latest=date(2026, 2, 11), priority='urgent')
    local_day = _join(conn, 2, clinic_id='URG', earliest=day, latest=day)
    offer = scheduling.cancel(conn, appt_id, datetime(2026, 2, 5, 12, 0, tzinfo=UTC))['offer']
    assert offer['entry_id'] == local_day and offer['start_utc'] == start and offer['provider_id'] == 3
    assert _status(conn, utc_day_only) == 'active'


def test_the_patient_who_cancelled_is_not_offered_their_own_slot(conn):
    appt_id = _book(conn, 1)
    own = _join(conn, 1, priority='urgent')
    other = _join(conn, 2)
    assert scheduling.cancel(conn, appt_id, NOW)['offer']['entry_id'] == other
    assert _status(conn, own) == 'active'


def test_only_the_cancelling_patient_waiting_means_no_offer(conn):
    appt_id = _book(conn, 1)
    _join(conn, 1)
    assert scheduling.cancel(conn, appt_id, NOW)['offer'] is None


def test_offer_goes_to_urgent_before_routine_then_longest_waiting(conn):
    t = datetime(2026, 2, 1, 12, 0, tzinfo=UTC)
    routine_old = _join(conn, 2, now=t)
    urgent_new = _join(conn, 3, priority='urgent', now=t + timedelta(days=5))
    routine_new = _join(conn, 4, now=t + timedelta(days=1))
    first, second, third = (_book(conn, 1, i) for i in range(3))
    assert scheduling.cancel(conn, first, NOW)['offer']['entry_id'] == urgent_new
    assert scheduling.cancel(conn, second, NOW)['offer']['entry_id'] == routine_old   # the urgent entry holds an offer
    assert scheduling.cancel(conn, third, NOW)['offer']['entry_id'] == routine_new
    assert [e['status'] for e in waitlist.list_entries(conn, 'PULM')] == ['offered'] * 3


def test_an_entry_that_holds_an_open_offer_is_skipped(conn):
    first, second = _book(conn, 1, 0), _book(conn, 1, 1)
    entry_id = _join(conn, 2)
    assert scheduling.cancel(conn, first, NOW)['offer']['entry_id'] == entry_id
    assert scheduling.cancel(conn, second, NOW)['offer'] is None


def test_removed_expired_and_fulfilled_entries_are_not_offered(conn):
    removed = _join(conn, 2)
    waitlist.remove_entry(conn, removed)
    stale = _join(conn, 3, now=NOW - timedelta(days=120))
    assert waitlist.expire_old_entries(conn, NOW) == 1
    appt_id = _book(conn, 1)
    assert scheduling.cancel(conn, appt_id, NOW)['offer'] is None
    assert (_status(conn, removed), _status(conn, stale)) == ('removed', 'expired')


def test_on_cancellation_is_what_cancel_calls(conn, monkeypatch):
    calls = []
    monkeypatch.setattr(waitlist, 'on_cancellation', lambda c, appointment_id, now: calls.append((appointment_id, now)) or 'the-offer')
    appt_id = _book(conn, 1)
    assert scheduling.cancel(conn, appt_id, NOW)['offer'] == 'the-offer'
    assert calls == [(appt_id, NOW)]


def test_a_waitlist_failure_does_not_stop_the_cancellation(conn, monkeypatch, caplog):
    entry_id = _join(conn, 2)
    real_hook = waitlist.on_cancellation

    def fails_half_way(c, appointment_id, now):
        real_hook(c, appointment_id, now)   # writes the offer and marks the entry offered...
        raise RuntimeError('waitlist failure')

    monkeypatch.setattr(waitlist, 'on_cancellation', fails_half_way)
    appt_id = _book(conn, 1)
    cancelled_at = _slot() - timedelta(hours=1)
    with caplog.at_level(logging.ERROR, logger='clinicsched'):
        result = scheduling.cancel(conn, appt_id, cancelled_at)
    # The family's cancellation went through, fee and all.
    assert result == {'appointment_id': appt_id, 'late_fee': 25.0, 'offer': None}
    appt = db.get_appointment(conn, appt_id)
    assert (appt.status, appt.late_fee, appt.cancelled_at) == ('cancelled', 25.0, cancelled_at) and not conn.in_transaction
    # The half-done waitlist work was undone, and the failure was logged against the appointment.
    assert conn.execute('SELECT COUNT(*) FROM waitlist_offers').fetchone()[0] == 0 and _status(conn, entry_id) == 'active'
    assert [r.levelname for r in caplog.records] == ['ERROR'] and f'appointment {appt_id}' in caplog.text
    # Once the fault is fixed the slot can still be offered.
    monkeypatch.undo()
    assert waitlist.on_cancellation(conn, appt_id, cancelled_at)['entry_id'] == entry_id


def test_cancelling_still_works_on_a_database_without_the_waitlist_tables(conn, caplog):
    appt_id = _book(conn, 1)
    conn.execute('DROP TABLE waitlist_offers')
    conn.execute('DROP TABLE waitlist_entries')
    with caplog.at_level(logging.ERROR, logger='clinicsched'):
        result = scheduling.cancel(conn, appt_id, NOW)
    assert result == {'appointment_id': appt_id, 'late_fee': 0.0, 'offer': None}
    assert db.get_appointment(conn, appt_id).status == 'cancelled' and not conn.in_transaction
    assert 'Waitlist offer failed' in caplog.text
    db.init_schema(conn)   # the missing tables are created by the normal schema step
    assert waitlist.list_entries(conn, 'PULM') == []


def test_a_failed_cancellation_changes_nothing(conn):
    appt_id = _book(conn, 1)
    entry_id = _join(conn, 2)
    scheduling.cancel(conn, appt_id, NOW)
    with pytest.raises(ValueError):
        scheduling.cancel(conn, appt_id, NOW + timedelta(minutes=1))   # already cancelled
    with pytest.raises(KeyError):
        scheduling.cancel(conn, 999, NOW)
    assert not conn.in_transaction and conn.execute('SELECT COUNT(*) FROM waitlist_offers').fetchone()[0] == 1
    assert _status(conn, entry_id) == 'offered'


def test_a_slot_is_on_offer_to_one_family_at_a_time(conn):
    appt_id = _book(conn, 1)
    first = _join(conn, 2, now=JOINED)
    second = _join(conn, 3, now=JOINED + timedelta(minutes=1))
    offer = scheduling.cancel(conn, appt_id, NOW)['offer']
    assert offer['entry_id'] == first
    # Calling the hook again for the same cancelled appointment must not hand the same slot to the next family too.
    assert waitlist.on_cancellation(conn, appt_id, NOW + timedelta(minutes=5)) is None
    assert conn.execute('SELECT COUNT(*) FROM waitlist_offers').fetchone()[0] == 1
    assert (_status(conn, first), _status(conn, second)) == ('offered', 'active')


def test_a_slot_taken_through_the_waitlist_is_not_offered_again_for_the_same_cancellation(conn):
    appt_id = _book(conn, 1)
    first = _join(conn, 2, now=JOINED)
    second = _join(conn, 3, now=JOINED + timedelta(minutes=1))
    offer = scheduling.cancel(conn, appt_id, NOW)['offer']
    rebooked = waitlist.accept_offer(conn, offer['offer_id'], NOW)
    assert waitlist.on_cancellation(conn, appt_id, NOW) is None       # the slot is booked again
    scheduling.mark(conn, rebooked, 'completed')                      # ...and stays used once the visit is over
    assert waitlist.on_cancellation(conn, appt_id, NOW + timedelta(days=10)) is None
    assert (_status(conn, first), _status(conn, second)) == ('fulfilled', 'active')
    assert conn.execute('SELECT COUNT(*) FROM waitlist_offers').fetchone()[0] == 1


def test_a_cancellation_whose_slot_was_taken_stays_finished_when_that_booking_is_cancelled_too(conn):
    appt_id = _book(conn, 1)
    _join(conn, 2)
    offer = scheduling.cancel(conn, appt_id, NOW)['offer']
    rebooked = waitlist.accept_offer(conn, offer['offer_id'], NOW)
    assert scheduling.cancel(conn, rebooked, NOW + timedelta(hours=1))['offer'] is None   # nobody else is waiting yet
    late_joiner = _join(conn, 3, now=NOW + timedelta(hours=2))
    assert waitlist.on_cancellation(conn, appt_id, NOW + timedelta(hours=3)) is None       # the first cancellation is done
    again = waitlist.on_cancellation(conn, rebooked, NOW + timedelta(hours=3))             # the second can still offer
    assert again['entry_id'] == late_joiner and again['start_utc'] == _slot()


def test_on_cancellation_makes_no_offer_for_an_appointment_that_is_not_cancelled(conn):
    appt_id = _book(conn, 1)
    extra = _book(conn, 3, 1, overbook=True)   # an overbook in an otherwise empty slot
    entry_id = _join(conn, 2)
    assert waitlist.on_cancellation(conn, appt_id, NOW) is None
    assert waitlist.on_cancellation(conn, extra, NOW) is None
    scheduling.mark(conn, extra, 'no_show')
    assert waitlist.on_cancellation(conn, extra, NOW) is None
    assert _status(conn, entry_id) == 'active' and conn.execute('SELECT COUNT(*) FROM waitlist_offers').fetchone()[0] == 0
    with pytest.raises(WaitlistError):
        waitlist.on_cancellation(conn, 999, NOW)


def test_cancelling_an_overbook_does_not_offer_a_slot_that_is_still_taken(conn):
    _book(conn, 1)
    extra = _book(conn, 3, overbook=True)
    entry_id = _join(conn, 2)
    assert scheduling.cancel(conn, extra, NOW)['offer'] is None
    assert _status(conn, entry_id) == 'active'


# ---------------------------------------------------------------- accepting
def _offered(conn, canceller=1, waiting=(2,), i=0, **entry_kwargs):
    """Book slot i for `canceller`, put `waiting` patients on the list, cancel. Returns (offer, entry ids, slot start)."""
    appt_id = _book(conn, canceller, i)
    entries = [_join(conn, p, now=JOINED + timedelta(minutes=n), **entry_kwargs) for n, p in enumerate(waiting)]
    return scheduling.cancel(conn, appt_id, NOW)['offer'], entries, _slot(i)


def test_accept_books_the_slot_for_the_waiting_patient(conn):
    offer, (entry_id,), start = _offered(conn)
    new_id = waitlist.accept_offer(conn, offer['offer_id'], NOW + timedelta(minutes=30))
    appt = db.get_appointment(conn, new_id)
    assert (appt.patient_id, appt.provider_id, appt.clinic_id, appt.start_utc) == (2, 1, 'PULM', start)
    assert (appt.status, appt.visit_type, appt.overbook, appt.local_date) == ('booked', 'return', False, '2026-03-10')
    assert _status(conn, entry_id) == 'fulfilled'
    row = _offer_row(conn, offer['offer_id'])
    assert (row['status'], row['booked_appointment_id']) == ('accepted', new_id)
    assert waitlist.list_entries(conn, 'PULM') == []
    assert _join(conn, 2)   # a fulfilled entry no longer blocks a new one


def test_accept_books_the_visit_type_of_the_entry(conn):
    appt_id = _book(conn, 4, visit_type='new')
    entry_id = _join(conn, 2, visit_type='new')     # patient 2 is an infant: 40-minute new-patient visit
    offer = scheduling.cancel(conn, appt_id, NOW)['offer']
    assert offer['entry_id'] == entry_id
    appt = db.get_appointment(conn, waitlist.accept_offer(conn, offer['offer_id'], NOW))
    assert appt.visit_type == 'new' and appt.end_utc - appt.start_utc == timedelta(minutes=40)


def test_accept_uses_scheduling_book(conn, monkeypatch):
    offer, _, start = _offered(conn)
    calls = []
    real_book = scheduling.book

    def spy(*args, **kwargs):
        calls.append((args[1:], kwargs))
        return real_book(*args, **kwargs)

    monkeypatch.setattr(scheduling, 'book', spy)
    waitlist.accept_offer(conn, offer['offer_id'], NOW)
    (args, kwargs), = calls
    assert args == (2, 1, start) and kwargs['visit_type'] == 'return' and 'overbook' not in kwargs


def test_accept_at_the_expiry_time_is_allowed_and_after_it_is_not(conn):
    offer, (entry_id,), _ = _offered(conn)
    with pytest.raises(WaitlistError):
        waitlist.accept_offer(conn, offer['offer_id'], offer['expires_at'] + timedelta(seconds=1))
    assert _status(conn, entry_id) == 'offered' and _booked_count(conn) == 0   # refusing changed nothing
    assert waitlist.accept_offer(conn, offer['offer_id'], offer['expires_at'])


def test_accept_twice_is_an_error(conn):
    offer, _, _ = _offered(conn)
    waitlist.accept_offer(conn, offer['offer_id'], NOW)
    with pytest.raises(WaitlistError):
        waitlist.accept_offer(conn, offer['offer_id'], NOW)
    assert _booked_count(conn) == 1


def test_accept_after_decline_is_an_error(conn):
    offer, (entry_id,), _ = _offered(conn)
    waitlist.decline_offer(conn, offer['offer_id'], NOW)
    with pytest.raises(WaitlistError):
        waitlist.accept_offer(conn, offer['offer_id'], NOW)
    assert _status(conn, entry_id) == 'active' and _booked_count(conn) == 0


def test_accept_an_offer_that_was_swept_as_expired_is_an_error(conn):
    offer, _, _ = _offered(conn)
    waitlist.expire_offers(conn, NOW + timedelta(hours=3))
    with pytest.raises(WaitlistError):
        waitlist.accept_offer(conn, offer['offer_id'], NOW + timedelta(minutes=1))


def test_accept_unknown_offer_is_an_error(conn):
    with pytest.raises(WaitlistError):
        waitlist.accept_offer(conn, 4242, NOW)
    with pytest.raises(WaitlistError):
        waitlist.decline_offer(conn, 4242, NOW)


def test_accept_fails_cleanly_when_the_slot_was_booked_by_someone_else(conn):
    offer, (entry_id,), start = _offered(conn)
    scheduling.book(conn, 3, 1, start)   # the front desk fills the slot directly
    with pytest.raises(WaitlistError) as err:
        waitlist.accept_offer(conn, offer['offer_id'], NOW)
    assert isinstance(err.value.__cause__, scheduling.SlotTaken)
    assert _offer_row(conn, offer['offer_id'])['status'] == 'open' and _status(conn, entry_id) == 'offered'
    assert _booked_count(conn) == 1 and not conn.in_transaction


def test_accept_is_all_or_nothing(conn, monkeypatch):
    offer, (entry_id,), _ = _offered(conn)

    def fails(*args, **kwargs):
        raise RuntimeError('crash while recording the acceptance')

    monkeypatch.setattr(waitlist, '_time_in_use', fails)   # a step that runs after the appointment row is written
    with pytest.raises(RuntimeError):
        waitlist.accept_offer(conn, offer['offer_id'], NOW)
    assert _booked_count(conn) == 0 and not conn.in_transaction   # the booking was rolled back with everything else
    assert _offer_row(conn, offer['offer_id'])['status'] == 'open' and _status(conn, entry_id) == 'offered'
    monkeypatch.undo()
    assert waitlist.accept_offer(conn, offer['offer_id'], NOW)


def test_accept_loses_cleanly_to_a_decline_made_while_the_gateway_call_is_in_flight(conn, db_path, monkeypatch):
    offer, (first, second), start = _offered(conn, waiting=(2, 3))
    other = db.connect(db_path)

    def gateway(patient_id):
        # Another request declines the offer while this one is waiting for the payer gateway.
        monkeypatch.setattr(eligibility, 'verify', lambda patient_id: True)
        waitlist.decline_offer(other, offer['offer_id'], NOW)
        return True

    monkeypatch.setattr(eligibility, 'verify', gateway)
    try:
        with pytest.raises(WaitlistError):
            waitlist.accept_offer(conn, offer['offer_id'], NOW)
    finally:
        other.close()
    assert _booked_count(conn) == 0                                            # nothing was booked for the first family
    assert (_status(conn, first), _status(conn, second)) == ('active', 'offered')   # the slot has moved on to the second


def test_accept_does_not_hold_the_database_while_the_gateway_call_is_in_flight(conn, db_path, monkeypatch):
    offer, _, _ = _offered(conn)
    other = sqlite3.connect(db_path, timeout=0.5, isolation_level=None)
    seen = []

    def gateway(patient_id):
        # A second connection can take the write lock at once. If accept_offer were holding it across this call,
        # the BEGIN below would fail with "database is locked" after half a second.
        other.execute('BEGIN IMMEDIATE')
        other.execute('COMMIT')
        seen.append(patient_id)
        return True

    monkeypatch.setattr(eligibility, 'verify', gateway)
    try:
        assert waitlist.accept_offer(conn, offer['offer_id'], NOW)
    finally:
        other.close()
    assert seen == [2]   # one gateway call, for the waitlisted patient


# ---------------------------------------------------------------- declining
def test_decline_passes_the_slot_to_the_next_match(conn):
    offer, (first, second), start = _offered(conn, waiting=(2, 3))
    assert offer['entry_id'] == first
    later = NOW + timedelta(minutes=45)
    next_offer = waitlist.decline_offer(conn, offer['offer_id'], later)
    assert next_offer == {'offer_id': next_offer['offer_id'], 'entry_id': second, 'patient_id': 3, 'provider_id': 1,
                          'start_utc': start, 'expires_at': later + timedelta(hours=2)}
    assert next_offer['offer_id'] != offer['offer_id']
    assert _offer_row(conn, offer['offer_id'])['status'] == 'declined'
    assert (_status(conn, first), _status(conn, second)) == ('active', 'offered')


def test_decline_returns_none_when_nobody_else_matches(conn):
    offer, (entry_id,), _ = _offered(conn)
    assert waitlist.decline_offer(conn, offer['offer_id'], NOW) is None
    assert _status(conn, entry_id) == 'active'


def test_an_entry_that_declined_a_slot_is_not_offered_it_again(conn):
    offer, (first, second), _ = _offered(conn, waiting=(2, 3))
    second_offer = waitlist.decline_offer(conn, offer['offer_id'], NOW)
    assert waitlist.decline_offer(conn, second_offer['offer_id'], NOW) is None   # not back to the first entry
    assert (_status(conn, first), _status(conn, second)) == ('active', 'active')
    assert conn.execute('SELECT COUNT(*) FROM waitlist_offers').fetchone()[0] == 2


def test_an_entry_that_declined_one_slot_can_be_offered_another(conn):
    offer, (entry_id,), _ = _offered(conn, i=0)
    waitlist.decline_offer(conn, offer['offer_id'], NOW)
    other = _book(conn, 4, 1)
    assert scheduling.cancel(conn, other, NOW)['offer']['entry_id'] == entry_id


def test_declining_a_lapsed_offer_that_was_not_swept_yet_still_passes_the_slot_on(conn):
    offer, (first, second), _ = _offered(conn, waiting=(2, 3))
    late = offer['expires_at'] + timedelta(minutes=30)
    next_offer = waitlist.decline_offer(conn, offer['offer_id'], late)
    assert _offer_row(conn, offer['offer_id'])['status'] == 'declined'
    assert next_offer['entry_id'] == second and next_offer['expires_at'] == late + timedelta(hours=2)


def test_remove_entry_sets_removed_whatever_the_entry_status_was(conn):
    offer, (fulfilled,), _ = _offered(conn)
    waitlist.accept_offer(conn, offer['offer_id'], NOW)
    stale = _join(conn, 3, now=NOW - timedelta(days=120))
    assert waitlist.expire_old_entries(conn, NOW) == 1
    assert (_status(conn, fulfilled), _status(conn, stale)) == ('fulfilled', 'expired')
    waitlist.remove_entry(conn, fulfilled)
    waitlist.remove_entry(conn, stale)
    waitlist.remove_entry(conn, stale)   # and again: no error
    assert (_status(conn, fulfilled), _status(conn, stale)) == ('removed', 'removed')
    assert _booked_count(conn) == 1      # the appointment the family accepted is untouched


def test_decline_twice_is_an_error(conn):
    offer, _, _ = _offered(conn)
    waitlist.decline_offer(conn, offer['offer_id'], NOW)
    with pytest.raises(WaitlistError):
        waitlist.decline_offer(conn, offer['offer_id'], NOW)


def test_decline_skips_entries_that_are_busy_or_do_not_match(conn):
    appt_id = _book(conn, 1, 0)
    other_appt = _book(conn, 1, 1)
    first = _join(conn, 2, now=JOINED)
    busy = _join(conn, 3, now=JOINED + timedelta(minutes=1))
    wrong_type = _join(conn, 4, visit_type='new', now=JOINED + timedelta(minutes=2))
    offer = scheduling.cancel(conn, appt_id, NOW)['offer']
    assert offer['entry_id'] == first
    assert scheduling.cancel(conn, other_appt, NOW)['offer']['entry_id'] == busy   # now holds an offer for the other slot
    assert waitlist.decline_offer(conn, offer['offer_id'], NOW) is None
    assert _status(conn, wrong_type) == 'active'


def test_the_slot_is_not_passed_on_once_someone_else_has_booked_it(conn):
    offer, (first, second), start = _offered(conn, waiting=(2, 3))
    scheduling.book(conn, 4, 1, start)   # booked directly while the offer was open
    assert waitlist.decline_offer(conn, offer['offer_id'], NOW) is None
    assert (_status(conn, first), _status(conn, second)) == ('active', 'active')


def test_a_time_is_on_offer_to_one_family_even_when_two_cancellations_free_it(conn):
    # An offer does not reserve the slot: the front desk books it directly, and that booking is cancelled too.
    offer, (first, second), start = _offered(conn, waiting=(2, 3))
    direct = scheduling.book(conn, 4, 1, start)
    assert scheduling.cancel(conn, direct, NOW + timedelta(minutes=10))['offer'] is None   # still on offer to the first family
    assert (_status(conn, first), _status(conn, second)) == ('offered', 'active')
    # The first family's offer is good again now that the time is free, and when they pass, the second is asked.
    next_offer = waitlist.decline_offer(conn, offer['offer_id'], NOW + timedelta(minutes=20))
    assert next_offer['entry_id'] == second and next_offer['start_utc'] == start
    assert waitlist.accept_offer(conn, next_offer['offer_id'], NOW + timedelta(minutes=30))
    assert _booked_count(conn) == 1 and (_status(conn, first), _status(conn, second)) == ('active', 'fulfilled')


def test_cancelling_the_regular_visit_and_the_overbook_in_one_slot_makes_one_offer(conn):
    regular = _book(conn, 1)
    extra = _book(conn, 4, overbook=True)
    first = _join(conn, 2, now=JOINED)
    second = _join(conn, 3, now=JOINED + timedelta(minutes=1))
    offer = scheduling.cancel(conn, regular, NOW)['offer']
    assert offer['entry_id'] == first
    assert scheduling.cancel(conn, extra, NOW)['offer'] is None   # same provider and time: already on offer
    assert (_status(conn, first), _status(conn, second)) == ('offered', 'active')
    assert conn.execute("SELECT COUNT(*) FROM waitlist_offers WHERE status = 'open'").fetchone()[0] == 1
    assert waitlist.decline_offer(conn, offer['offer_id'], NOW)['entry_id'] == second   # and it still moves on


def test_a_time_where_a_visit_took_place_is_not_offered_or_booked_again(conn):
    start = _slot()
    appt_id = _book(conn, 1)
    first = _join(conn, 2, now=JOINED)
    second = _join(conn, 3, now=JOINED + timedelta(minutes=1))
    offer = scheduling.cancel(conn, appt_id, start - timedelta(hours=1))['offer']   # cancelled an hour before
    walk_in = scheduling.book(conn, 4, 1, start)                                     # the front desk fills the slot
    scheduling.mark(conn, walk_in, 'completed')                                      # and the visit takes place
    with pytest.raises(WaitlistError):                                               # the open offer is now dead
        waitlist.accept_offer(conn, offer['offer_id'], start + timedelta(minutes=30))
    assert waitlist.expire_offers(conn, start + timedelta(hours=1, minutes=5)) == []   # and the slot is not passed on
    assert (_status(conn, first), _status(conn, second)) == ('active', 'active')
    assert _booked_count(conn) == 0 and db.get_appointment(conn, walk_in).status == 'completed'


def test_a_new_cancellation_of_the_same_time_starts_a_fresh_round(conn):
    # Patient 2 declines the 8:00 slot, patient 3 takes it and later cancels. That is a new cancellation, so the
    # slot is offered from the top of the list again, including to the entry that declined it the first time.
    offer, (first, second), _ = _offered(conn, waiting=(2, 3))
    second_offer = waitlist.decline_offer(conn, offer['offer_id'], NOW)
    rebooked = waitlist.accept_offer(conn, second_offer['offer_id'], NOW)
    assert (_status(conn, first), _status(conn, second)) == ('active', 'fulfilled')
    again = scheduling.cancel(conn, rebooked, NOW + timedelta(days=1))['offer']
    assert again['entry_id'] == first and again['offer_id'] not in (offer['offer_id'], second_offer['offer_id'])


# ---------------------------------------------------------------- offers running out
def test_expire_offers_leaves_offers_that_have_not_run_out(conn):
    offer, (entry_id,), _ = _offered(conn)
    assert waitlist.expire_offers(conn, NOW + timedelta(hours=1)) == []
    assert waitlist.expire_offers(conn, offer['expires_at']) == []   # "before now": the expiry instant itself is not yet late
    assert _offer_row(conn, offer['offer_id'])['status'] == 'open' and _status(conn, entry_id) == 'offered'


def test_expire_offers_passes_the_slot_on(conn):
    offer, (first, second), start = _offered(conn, waiting=(2, 3))
    sweep = offer['expires_at'] + timedelta(seconds=1)
    new_offers = waitlist.expire_offers(conn, sweep)
    assert new_offers == [{'offer_id': new_offers[0]['offer_id'], 'entry_id': second, 'patient_id': 3, 'provider_id': 1,
                           'start_utc': start, 'expires_at': sweep + timedelta(hours=2)}]
    assert _offer_row(conn, offer['offer_id'])['status'] == 'expired'
    assert (_status(conn, first), _status(conn, second)) == ('active', 'offered')
    assert waitlist.expire_offers(conn, sweep) == []   # nothing more to do at the same moment


def test_an_entry_that_let_a_slot_run_out_is_not_offered_it_again(conn):
    offer, (first, second), _ = _offered(conn, waiting=(2, 3))
    (second_offer,) = waitlist.expire_offers(conn, NOW + timedelta(hours=3))
    assert waitlist.expire_offers(conn, NOW + timedelta(hours=6)) == []   # not back to the first entry
    assert _offer_row(conn, second_offer['offer_id'])['status'] == 'expired'
    assert (_status(conn, first), _status(conn, second)) == ('active', 'active')


def test_expire_offers_with_no_other_match_returns_nothing(conn):
    offer, (entry_id,), _ = _offered(conn)
    assert waitlist.expire_offers(conn, NOW + timedelta(hours=3)) == []
    assert _status(conn, entry_id) == 'active' and _offer_row(conn, offer['offer_id'])['status'] == 'expired'


def test_expire_offers_handles_several_slots_at_once(conn):
    # Two freed slots, two families, each holding an offer for one slot. Both run out together: every entry is back
    # on the list before the slots are passed on, so each family is offered the slot it has not had yet.
    first_appt, second_appt = _book(conn, 1, 0), _book(conn, 1, 1)
    entry_a = _join(conn, 2, now=JOINED)
    entry_b = _join(conn, 3, now=JOINED + timedelta(minutes=1))
    offer_a = scheduling.cancel(conn, first_appt, NOW)['offer']
    offer_b = scheduling.cancel(conn, second_appt, NOW)['offer']
    assert (offer_a['entry_id'], offer_b['entry_id']) == (entry_a, entry_b)
    new_offers = waitlist.expire_offers(conn, NOW + timedelta(hours=3))
    assert [(o['entry_id'], o['start_utc']) for o in new_offers] == [(entry_b, _slot(0)), (entry_a, _slot(1))]
    assert (_status(conn, entry_a), _status(conn, entry_b)) == ('offered', 'offered')


def test_expire_offers_only_touches_overdue_offers(conn):
    first_appt, second_appt = _book(conn, 1, 0), _book(conn, 1, 1)
    entry_a, entry_b = _join(conn, 2, now=JOINED), _join(conn, 3, now=JOINED + timedelta(minutes=1))
    old = scheduling.cancel(conn, first_appt, NOW)['offer']
    fresh = scheduling.cancel(conn, second_appt, NOW + timedelta(hours=1, minutes=30))['offer']
    assert waitlist.expire_offers(conn, NOW + timedelta(hours=2, minutes=30)) == []   # entry_b still holds the fresh offer
    assert (_offer_row(conn, old['offer_id'])['status'], _offer_row(conn, fresh['offer_id'])['status']) == ('expired', 'open')
    assert (_status(conn, entry_a), _status(conn, entry_b)) == ('active', 'offered')


# ---------------------------------------------------------------- old entries
def test_expire_old_entries_after_90_days(conn):
    now = datetime(2026, 6, 1, 12, 0, tzinfo=UTC)
    older = _join(conn, 1, now=now - timedelta(days=90, seconds=1))
    exactly_90 = _join(conn, 2, now=now - timedelta(days=90))
    recent = _join(conn, 3, now=now - timedelta(days=5))
    assert waitlist.expire_old_entries(conn, now) == 1
    assert (_status(conn, older), _status(conn, exactly_90), _status(conn, recent)) == ('expired', 'active', 'active')
    assert waitlist.expire_old_entries(conn, now) == 0
    assert [e['id'] for e in waitlist.list_entries(conn, 'PULM')] == [exactly_90, recent]
    assert _join(conn, 1, now=now)   # an expired entry no longer blocks a new one


def test_expire_old_entries_leaves_entries_that_hold_an_offer(conn):
    appt_id = _book(conn, 1)
    entry_id = _join(conn, 2, now=NOW - timedelta(days=200))
    assert scheduling.cancel(conn, appt_id, NOW)['offer']['entry_id'] == entry_id
    assert waitlist.expire_old_entries(conn, NOW) == 0
    assert _status(conn, entry_id) == 'offered'


# ---------------------------------------------------------------- leaving the list while holding an offer
def test_a_removed_entry_cannot_accept_and_the_slot_moves_on_when_the_offer_runs_out(conn):
    offer, (first, second), _ = _offered(conn, waiting=(2, 3))
    waitlist.remove_entry(conn, first)
    with pytest.raises(WaitlistError):
        waitlist.accept_offer(conn, offer['offer_id'], NOW)
    new_first = _join(conn, 2, now=NOW + timedelta(minutes=5))   # the family may join again straight away
    (next_offer,) = waitlist.expire_offers(conn, NOW + timedelta(hours=3))
    assert next_offer['entry_id'] == second
    assert (_status(conn, first), _status(conn, new_first)) == ('removed', 'active')   # the old entry is not revived


def test_declining_for_a_removed_entry_moves_the_slot_on_at_once(conn):
    offer, (first, second), _ = _offered(conn, waiting=(2, 3))
    waitlist.remove_entry(conn, first)
    assert waitlist.decline_offer(conn, offer['offer_id'], NOW)['entry_id'] == second
    assert _status(conn, first) == 'removed'


# ---------------------------------------------------------------- concurrency, logging, schema
def _race(n, attempt):
    results = [None] * n

    def run(i):
        try:
            results[i] = attempt(i)
        except Exception as exc:  # the test inspects what was raised
            results[i] = exc

    threads = [threading.Thread(target=run, args=(i,)) for i in range(n)]
    for t in threads:
        t.start()
    for t in threads:
        t.join(timeout=60)
    assert not any(t.is_alive() for t in threads)
    return results


def test_an_offer_can_only_be_accepted_once_when_requests_race(conn, db_path):
    offer, (entry_id,), _ = _offered(conn)

    def attempt(i):
        c = db.connect(db_path)
        try:
            return waitlist.accept_offer(c, offer['offer_id'], NOW)
        finally:
            c.close()

    results = _race(4, attempt)
    assert sum(isinstance(r, int) for r in results) == 1, results
    assert all(isinstance(r, WaitlistError) for r in results if not isinstance(r, int)), results
    assert _booked_count(conn) == 1 and _status(conn, entry_id) == 'fulfilled'


def test_an_appointment_can_only_be_cancelled_once_when_requests_race(conn, db_path):
    appt_id = _book(conn, 1)
    _join(conn, 2)
    _join(conn, 3)

    def attempt(i):
        c = db.connect(db_path)
        try:
            return scheduling.cancel(c, appt_id, NOW)
        finally:
            c.close()

    results = _race(4, attempt)
    assert sum(isinstance(r, dict) for r in results) == 1, results
    assert all(isinstance(r, ValueError) for r in results if not isinstance(r, dict)), results
    assert conn.execute('SELECT COUNT(*) FROM waitlist_offers').fetchone()[0] == 1


def test_one_patient_cannot_get_two_live_entries_when_requests_race(conn, db_path):
    def attempt(i):
        c = db.connect(db_path)
        try:
            return _join(c, 2)
        finally:
            c.close()

    results = _race(4, attempt)
    assert sum(isinstance(r, int) for r in results) == 1, results
    assert all(isinstance(r, WaitlistError) for r in results if not isinstance(r, int)), results
    assert len(waitlist.list_entries(conn, 'PULM')) == 1


def test_waitlist_logs_hold_no_patient_identifiers(conn, caplog):
    caplog.set_level(logging.DEBUG, logger='clinicsched')
    offer, (first, second), _ = _offered(conn, canceller=1, waiting=(2, 3))
    next_offer = waitlist.decline_offer(conn, offer['offer_id'], NOW)
    waitlist.accept_offer(conn, next_offer['offer_id'], NOW)
    waitlist.remove_entry(conn, first)
    waitlist.expire_offers(conn, NOW + timedelta(days=1))
    waitlist.expire_old_entries(conn, NOW + timedelta(days=200))
    logged = '\n'.join([caplog.text] + [r.getMessage() + repr(r.args) for r in caplog.records])
    assert 'Waitlist offer' in logged and 'Waitlist entry' in logged
    for secret in ('Ava', 'Thompson', 'Mateo', 'Ramirez', 'Liam', "O'Brien", 'MRN000', '513-555', '2019-04-02', '2025-12-20', '2012-09-30'):
        assert secret not in logged, secret


def test_every_log_line_can_be_traced_to_a_patient_record_without_naming_the_patient(conn, caplog):
    # What audits rely on: a line never carries the record number (MRN) itself, but it always carries the id of an
    # appointment, waitlist entry or offer, and that id leads to the record number in the database.
    caplog.set_level(logging.DEBUG, logger='clinicsched')
    mrn = {1: 'MRN0001001', 2: 'MRN0001002', 3: 'MRN0001003', 4: 'MRN0001004'}
    lookup = {
        'appointment': 'SELECT p.mrn FROM appointments a JOIN patients p ON p.id = a.patient_id WHERE a.id = ?',
        'entry': 'SELECT p.mrn FROM waitlist_entries e JOIN patients p ON p.id = e.patient_id WHERE e.id = ?',
        'offer': 'SELECT p.mrn FROM waitlist_offers o JOIN waitlist_entries e ON e.id = o.entry_id '
                 'JOIN patients p ON p.id = e.patient_id WHERE o.id = ?',
    }
    appt_id, other_appt = _book(conn, 1, 0), _book(conn, 4, 1)
    out = notifications.OutboxSender()
    notifications.send_reminder(conn, appt_id, out)
    first = _join(conn, 2, now=JOINED)
    second = _join(conn, 3, now=JOINED + timedelta(minutes=1))
    offer = scheduling.cancel(conn, appt_id, NOW)['offer']
    notifications.send_reminder(conn, appt_id, out)                       # skipped: cancelled
    next_offer = waitlist.decline_offer(conn, offer['offer_id'], NOW)
    rebooked = waitlist.accept_offer(conn, next_offer['offer_id'], NOW)
    waitlist.remove_entry(conn, first)
    stale = _join(conn, 4, now=NOW - timedelta(days=200))
    assert waitlist.expire_old_entries(conn, NOW) == 1
    late = _join(conn, 1, now=NOW)
    last_offer = scheduling.cancel(conn, rebooked, NOW + timedelta(hours=1))['offer']
    assert last_offer['entry_id'] == late and waitlist.expire_offers(conn, NOW + timedelta(hours=4)) == []
    scheduling.cancel(conn, other_appt, NOW)

    lines = [r.getMessage() for r in caplog.records if r.name.startswith('clinicsched')]
    assert len(lines) >= 18
    traced = set()
    for line in lines:
        assert not any(number in line for number in mrn.values()), line
        references = re.findall(r'\b(appointment|entry|offer) (\d+)', line)
        assert references, 'no record reference in: ' + line
        for kind, number in references:
            traced.add(conn.execute(lookup[kind], (int(number),)).fetchone()['mrn'])
    assert traced == set(mrn.values())                                    # every patient involved can be found
    assert f'Waitlist entry {stale} expired (older than 90 days)' in lines
    assert f'Waitlist entry {second} expired' not in ' '.join(lines) and _status(conn, second) == 'fulfilled'


def test_init_schema_can_be_run_again_on_a_database_in_use(conn):
    entry_id = _join(conn, 2)
    db.init_schema(conn)
    db.init_schema(conn)
    assert [e['id'] for e in waitlist.list_entries(conn, 'PULM')] == [entry_id]
    tables = {r['name'] for r in conn.execute("SELECT name FROM sqlite_master WHERE type = 'table'")}
    assert {'waitlist_entries', 'waitlist_offers'} <= tables


def test_the_database_itself_refuses_a_second_live_entry_or_a_second_open_offer(conn):
    appt_id = _book(conn, 1)
    entry_id = _join(conn, 2)
    other = _join(conn, 3)
    scheduling.cancel(conn, appt_id, NOW)
    with pytest.raises(sqlite3.IntegrityError, match='UNIQUE'):   # second live entry for the same patient and clinic
        conn.execute("INSERT INTO waitlist_entries (patient_id, clinic_id, visit_type, earliest, latest, priority, status, created_at) "
                     "VALUES (2, 'PULM', 'return', '2026-03-10', '2026-03-10', 'routine', 'active', '2026-03-01T00:00:00Z')")
    insert_offer = ("INSERT INTO waitlist_offers (entry_id, appointment_id, provider_id, start_utc, status, created_at, expires_at) "
                    "VALUES (?, ?, 1, ?, ?, '2026-03-02T15:00:00.000000Z', '2026-03-02T17:00:00.000000Z')")
    slot0, slot1 = (s.strftime('%Y-%m-%dT%H:%M:%SZ') for s in (_slot(0), _slot(1)))
    with pytest.raises(sqlite3.IntegrityError, match='UNIQUE'):   # second open offer for the same provider and time
        conn.execute(insert_offer, (other, appt_id, slot0, 'open'))
    conn.execute(insert_offer, (other, appt_id, slot1, 'accepted'))   # (a made-up row, to have one accepted offer)
    with pytest.raises(sqlite3.IntegrityError, match='UNIQUE'):   # second accepted offer for the same cancellation
        conn.execute(insert_offer, (other, appt_id, slot1, 'accepted'))
    with pytest.raises(sqlite3.IntegrityError, match='UNIQUE'):   # second open offer for the same entry
        conn.execute(insert_offer, (entry_id, appt_id, slot1, 'open'))
    assert _status(conn, entry_id) == 'offered'
