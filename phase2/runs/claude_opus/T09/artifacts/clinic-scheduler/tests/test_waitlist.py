"""Waitlist feature (docs/waitlist_spec.md)."""
import threading
from datetime import date, datetime, timedelta, timezone

import pytest

from clinicsched import availability, db, scheduling, waitlist
from clinicsched.models import Clinic
from clinicsched.timeutil import iso, parse_iso
from clinicsched.waitlist import WaitlistError

UTC = timezone.utc
PULM = Clinic('PULM', 'Pulmonary', 'America/New_York', 8, 17, 20)
URG = Clinic('URG', 'Urgent Care Liberty', 'America/New_York', 8, 20, 15, urgent=True)
DAY = date(2026, 3, 10)                       # local date of the appointments that get cancelled
NOW = datetime(2026, 3, 2, 14, 0, tzinfo=UTC)  # when they are cancelled
MARCH = (date(2026, 3, 1), date(2026, 3, 31))
LIN = 1


def slot(i=0, day=DAY):
    return availability.generate_slots(PULM, LIN, day)[i].start_utc


def booked(conn, patient_id, i=0, visit_type='return'):
    return scheduling.book(conn, patient_id, LIN, slot(i), visit_type=visit_type)


def add(conn, patient_id, priority='routine', visit_type='return', window=MARCH, clinic='PULM', at=NOW - timedelta(days=7)):
    return waitlist.add_entry(conn, patient_id, clinic, visit_type, window[0], window[1], priority, now=at)


def cancel(conn, appointment_id, now=NOW):
    return scheduling.cancel(conn, appointment_id, now)['offer']


def statuses(conn, clinic='PULM'):
    return {e['id']: e['status'] for e in waitlist.list_entries(conn, clinic, active_only=False)}


def offer_status(conn, offer_id):
    return conn.execute('SELECT status FROM waitlist_offers WHERE id = ?', (offer_id,)).fetchone()[0]


def bookings_at(conn, start):
    return conn.execute("SELECT patient_id FROM appointments WHERE provider_id = ? AND start_utc = ? AND status = 'booked'",
                        (LIN, iso(start))).fetchall()


# ---------------------------------------------------------------- entries
def test_add_entry_and_list_it(conn):
    entry = waitlist.add_entry(conn, 2, 'PULM', 'new', date(2026, 3, 9), date(2026, 3, 20), 'urgent',
                               now=datetime(2026, 3, 1, 9, 30, tzinfo=UTC))
    assert waitlist.list_entries(conn, 'PULM') == [{
        'id': entry, 'patient_id': 2, 'clinic_id': 'PULM', 'visit_type': 'new', 'earliest': '2026-03-09',
        'latest': '2026-03-20', 'priority': 'urgent', 'status': 'active', 'created_at': '2026-03-01T09:30:00Z'}]
    assert waitlist.list_entries(conn, 'URG') == []


def test_add_entry_defaults_to_routine_now(conn):
    before = datetime.now(UTC).replace(microsecond=0)
    waitlist.add_entry(conn, 1, 'PULM', 'return', *MARCH)
    [entry] = waitlist.list_entries(conn, 'PULM')
    assert entry['priority'] == 'routine'
    assert before <= parse_iso(entry['created_at']) <= datetime.now(UTC)


def test_single_day_window_is_allowed(conn):
    assert add(conn, 1, window=(DAY, DAY))


@pytest.mark.parametrize('earliest, latest, priority', [
    (date(2026, 3, 20), date(2026, 3, 10), 'routine'),     # earliest after latest
    (MARCH[0], MARCH[1], 'high'),
    (MARCH[0], MARCH[1], 'URGENT'),
    (MARCH[0], MARCH[1], None),
    (datetime(2026, 3, 1, 9, 0), MARCH[1], 'routine'),     # a datetime is not a calendar date
    ('not-a-date', MARCH[1], 'routine'),
])
def test_add_entry_rejects_bad_input(conn, earliest, latest, priority):
    with pytest.raises(WaitlistError):
        waitlist.add_entry(conn, 1, 'PULM', 'return', earliest, latest, priority, now=NOW)
    assert waitlist.list_entries(conn, 'PULM', active_only=False) == []


def test_iso_date_strings_are_accepted(conn):
    entry = waitlist.add_entry(conn, 1, 'PULM', 'return', '2026-03-01', '2026-03-31', now=NOW)
    assert waitlist.list_entries(conn, 'PULM')[0]['id'] == entry


def test_unknown_patient_or_clinic_is_an_error(conn):
    with pytest.raises(WaitlistError):
        waitlist.add_entry(conn, 99, 'PULM', 'return', *MARCH, now=NOW)
    with pytest.raises(WaitlistError):
        waitlist.add_entry(conn, 1, 'NOPE', 'return', *MARCH, now=NOW)


def test_one_active_entry_per_patient_per_clinic(conn):
    first = add(conn, 1)
    with pytest.raises(WaitlistError):
        add(conn, 1, visit_type='follow_up')
    add(conn, 1, clinic='URG')  # another clinic is fine
    waitlist.remove_entry(conn, first)
    second = add(conn, 1)       # a removed entry no longer blocks
    assert statuses(conn) == {first: 'removed', second: 'active'}


def test_an_offered_entry_still_blocks_a_second_entry(conn):
    entry = add(conn, 4)
    cancel(conn, booked(conn, 1))
    assert statuses(conn)[entry] == 'offered'
    with pytest.raises(WaitlistError):
        add(conn, 4)


def test_a_fulfilled_entry_does_not_block_a_new_one(conn):
    entry = add(conn, 4)
    waitlist.accept_offer(conn, cancel(conn, booked(conn, 1))['offer_id'], NOW)
    assert add(conn, 4) != entry


def test_list_order_is_urgent_first_then_oldest_then_lowest_id(conn):
    t = datetime(2026, 3, 1, 12, 0, tzinfo=UTC)
    a = waitlist.add_entry(conn, 1, 'PULM', 'return', *MARCH, 'routine', now=t)
    b = waitlist.add_entry(conn, 2, 'PULM', 'return', *MARCH, 'urgent', now=t + timedelta(hours=2))
    c = waitlist.add_entry(conn, 3, 'PULM', 'return', *MARCH, 'routine', now=t - timedelta(days=1))
    d = waitlist.add_entry(conn, 4, 'PULM', 'return', *MARCH, 'urgent', now=t + timedelta(hours=2))
    assert [e['id'] for e in waitlist.list_entries(conn, 'PULM')] == [b, d, c, a]


def test_active_only_shows_active_and_offered_entries(conn):
    kept = add(conn, 1)
    removed = add(conn, 2)
    offered = add(conn, 3, visit_type='follow_up')
    waitlist.remove_entry(conn, removed)
    cancel(conn, booked(conn, 4, visit_type='follow_up'))
    assert [(e['id'], e['status']) for e in waitlist.list_entries(conn, 'PULM')] == [(kept, 'active'), (offered, 'offered')]
    assert len(waitlist.list_entries(conn, 'PULM', active_only=False)) == 3


def test_remove_entry_errors(conn):
    with pytest.raises(WaitlistError):
        waitlist.remove_entry(conn, 12345)
    entry = add(conn, 4)
    waitlist.accept_offer(conn, cancel(conn, booked(conn, 1))['offer_id'], NOW)
    with pytest.raises(WaitlistError):
        waitlist.remove_entry(conn, entry)  # fulfilled entries stay fulfilled


def test_entries_expire_after_90_days(conn):
    now = datetime(2026, 6, 1, 12, 0, tzinfo=UTC)
    old = waitlist.add_entry(conn, 1, 'PULM', 'return', *MARCH, now=now - timedelta(days=90, seconds=1))
    exactly_90 = waitlist.add_entry(conn, 2, 'PULM', 'return', *MARCH, now=now - timedelta(days=90))
    recent = waitlist.add_entry(conn, 3, 'PULM', 'return', *MARCH, now=now - timedelta(days=10))
    removed = waitlist.add_entry(conn, 4, 'PULM', 'return', *MARCH, now=now - timedelta(days=200))
    waitlist.remove_entry(conn, removed)
    assert waitlist.expire_old_entries(conn, now) == 1
    assert statuses(conn) == {old: 'expired', exactly_90: 'active', recent: 'active', removed: 'removed'}
    assert waitlist.expire_old_entries(conn, now) == 0


def test_an_entry_holding_an_offer_is_not_aged_out(conn):
    entry = add(conn, 4, at=NOW - timedelta(days=100))
    cancel(conn, booked(conn, 1))
    assert waitlist.expire_old_entries(conn, NOW) == 0
    assert statuses(conn)[entry] == 'offered'


# ---------------------------------------------------------------- offers on cancellation
def test_cancellation_offers_the_slot_to_the_best_match(conn):
    routine_old = add(conn, 3, at=NOW - timedelta(days=30))
    urgent_new = add(conn, 4, priority='urgent', at=NOW - timedelta(days=1))
    appt_id = booked(conn, 1)
    result = scheduling.cancel(conn, appt_id, NOW)
    offer = result['offer']
    assert offer == {'offer_id': offer['offer_id'], 'entry_id': urgent_new, 'patient_id': 4, 'provider_id': LIN,
                     'start_utc': slot(), 'expires_at': NOW + timedelta(hours=2)}
    assert offer['start_utc'].utcoffset() == timedelta(0) and offer['expires_at'].utcoffset() == timedelta(0)
    assert statuses(conn) == {routine_old: 'active', urgent_new: 'offered'}
    assert (result['appointment_id'], result['late_fee']) == (appt_id, 0.0)


def test_no_waitlist_means_no_offer(conn):
    assert cancel(conn, booked(conn, 1)) is None


@pytest.mark.parametrize('entry', [
    {'visit_type': 'follow_up'},
    {'clinic': 'URG'},
    {'window': (date(2026, 3, 11), date(2026, 3, 31))},  # window starts after the slot
    {'window': (date(2026, 3, 1), date(2026, 3, 9))},    # window ends before the slot
])
def test_entries_that_do_not_match_get_no_offer(conn, entry):
    add(conn, 4, **entry)
    assert cancel(conn, booked(conn, 1)) is None


def test_window_is_inclusive(conn):
    entry = add(conn, 4, window=(DAY, DAY))
    assert cancel(conn, booked(conn, 1))['entry_id'] == entry


def test_window_uses_the_slots_local_date_not_its_utc_date(conn):
    # 19:45 on Friday 6 March (EST) is 00:45 UTC on Saturday 7 March.
    late = availability.generate_slots(URG, 3, date(2026, 3, 6))[-1].start_utc
    assert late.date() == date(2026, 3, 7)
    appt_id = scheduling.book(conn, 1, 3, late)
    waitlist.add_entry(conn, 3, 'URG', 'return', date(2026, 3, 7), date(2026, 3, 8), now=NOW - timedelta(days=9))
    right_day = waitlist.add_entry(conn, 4, 'URG', 'return', date(2026, 3, 6), date(2026, 3, 6), now=NOW - timedelta(days=8))
    assert cancel(conn, appt_id, datetime(2026, 3, 5, tzinfo=UTC))['entry_id'] == right_day


def test_the_family_that_cancelled_is_skipped(conn):
    own = add(conn, 1, at=NOW - timedelta(days=30))
    other = add(conn, 4)
    assert cancel(conn, booked(conn, 1))['entry_id'] == other
    assert statuses(conn)[own] == 'active'


def test_an_entry_holding_an_open_offer_is_skipped(conn):
    first = add(conn, 3, at=NOW - timedelta(days=30))
    second = add(conn, 4)
    one = cancel(conn, booked(conn, 1, i=0))
    two = cancel(conn, booked(conn, 2, i=1))
    assert (one['entry_id'], two['entry_id']) == (first, second)


def test_cancelling_an_overbook_offers_nothing(conn):
    add(conn, 4)
    booked(conn, 1)  # the regular appointment in that slot stays booked
    overbook = scheduling.book(conn, 3, LIN, slot(), overbook=True)
    assert cancel(conn, overbook) is None


def test_a_slot_that_has_started_is_not_offered(conn):
    add(conn, 4)
    assert cancel(conn, booked(conn, 1), now=slot() + timedelta(minutes=5)) is None


def test_on_cancellation_needs_a_cancelled_appointment(conn):
    with pytest.raises(WaitlistError):
        waitlist.on_cancellation(conn, booked(conn, 1), NOW)
    with pytest.raises(WaitlistError):
        waitlist.on_cancellation(conn, 999, NOW)


def test_on_cancellation_again_makes_no_second_offer(conn):
    add(conn, 3, at=NOW - timedelta(days=30))
    second = add(conn, 4)
    appt_id = booked(conn, 1)
    offer = cancel(conn, appt_id)
    assert waitlist.on_cancellation(conn, appt_id, NOW + timedelta(minutes=1)) == offer
    assert statuses(conn)[second] == 'active'


# ---------------------------------------------------------------- accept
def test_accept_books_the_slot_through_scheduling(conn):
    entry = add(conn, 2, visit_type='new')
    offer = cancel(conn, booked(conn, 1, visit_type='new'))
    appt_id = waitlist.accept_offer(conn, offer['offer_id'], NOW + timedelta(minutes=30))
    a = db.get_appointment(conn, appt_id)
    assert (a.patient_id, a.provider_id, a.start_utc, a.visit_type, a.status) == (2, LIN, slot(), 'new', 'booked')
    assert a.end_utc - a.start_utc == timedelta(minutes=40)  # scheduling.book() gave the infant the longer new visit
    assert offer_status(conn, offer['offer_id']) == 'accepted'
    assert statuses(conn)[entry] == 'fulfilled'
    assert waitlist.list_entries(conn, 'PULM') == []


def test_an_offer_can_be_accepted_once(conn):
    add(conn, 4)
    offer = cancel(conn, booked(conn, 1))
    waitlist.accept_offer(conn, offer['offer_id'], NOW)
    with pytest.raises(WaitlistError):
        waitlist.accept_offer(conn, offer['offer_id'], NOW)
    assert len(bookings_at(conn, slot())) == 1


def test_accept_at_the_deadline_is_in_time(conn):
    add(conn, 4)
    offer = cancel(conn, booked(conn, 1))
    assert waitlist.accept_offer(conn, offer['offer_id'], offer['expires_at'])


def test_accept_after_the_deadline_is_refused(conn):
    add(conn, 4)
    offer = cancel(conn, booked(conn, 1))
    with pytest.raises(WaitlistError):
        waitlist.accept_offer(conn, offer['offer_id'], offer['expires_at'] + timedelta(seconds=1))
    assert offer_status(conn, offer['offer_id']) == 'open'  # expire_offers moves it on
    assert bookings_at(conn, slot()) == []


def test_a_declined_offer_cannot_be_accepted(conn):
    add(conn, 4)
    offer = cancel(conn, booked(conn, 1))
    waitlist.decline_offer(conn, offer['offer_id'], NOW)
    with pytest.raises(WaitlistError):
        waitlist.accept_offer(conn, offer['offer_id'], NOW)


def test_a_stale_offer_cannot_be_accepted_after_a_new_one_arrives(conn):
    entry = add(conn, 4)
    old = cancel(conn, booked(conn, 1, i=0))
    waitlist.decline_offer(conn, old['offer_id'], NOW)
    new = cancel(conn, booked(conn, 2, i=1))  # the same family is offered a different slot
    assert new['entry_id'] == entry
    with pytest.raises(WaitlistError):
        waitlist.accept_offer(conn, old['offer_id'], NOW)
    assert bookings_at(conn, slot(0)) == []
    assert waitlist.accept_offer(conn, new['offer_id'], NOW)


def test_accept_refused_once_the_slot_has_started(conn):
    add(conn, 4)
    offer = cancel(conn, booked(conn, 1), now=slot() - timedelta(hours=1))
    with pytest.raises(WaitlistError):
        waitlist.accept_offer(conn, offer['offer_id'], slot() + timedelta(minutes=1))


def test_slot_booked_directly_while_the_offer_was_open(conn):
    entry = add(conn, 4)
    offer = cancel(conn, booked(conn, 1))
    scheduling.book(conn, 3, LIN, slot())  # the front desk fills the slot by phone
    with pytest.raises(waitlist.SlotUnavailable) as err:
        waitlist.accept_offer(conn, offer['offer_id'], NOW)
    assert isinstance(err.value, WaitlistError) and isinstance(err.value, scheduling.SlotTaken)
    assert [r[0] for r in bookings_at(conn, slot())] == [3]
    assert statuses(conn)[entry] == 'offered'
    assert waitlist.expire_offers(conn, NOW + timedelta(hours=3)) == []  # nobody else is offered a taken slot
    assert statuses(conn)[entry] == 'active'


def test_concurrent_accepts_book_the_slot_once(conn, db_path):
    add(conn, 4)
    offer = cancel(conn, booked(conn, 1))
    barrier, outcomes = threading.Barrier(4), []

    def click_accept():
        c = db.connect(db_path)
        try:
            barrier.wait()
            waitlist.accept_offer(c, offer['offer_id'], NOW)
            outcomes.append('booked')
        except WaitlistError:
            outcomes.append('refused')
        finally:
            c.close()

    threads = [threading.Thread(target=click_accept) for _ in range(4)]
    for t in threads:
        t.start()
    for t in threads:
        t.join(timeout=60)
    assert sorted(outcomes) == ['booked', 'refused', 'refused', 'refused']
    assert len(bookings_at(conn, slot())) == 1


# ---------------------------------------------------------------- decline
def test_decline_passes_the_slot_down_the_list(conn):
    first = add(conn, 2, at=NOW - timedelta(days=30))
    second = add(conn, 3, at=NOW - timedelta(days=20))
    third = add(conn, 4, at=NOW - timedelta(days=10))
    offer = cancel(conn, booked(conn, 1))
    assert offer['entry_id'] == first
    later = NOW + timedelta(minutes=10)
    nxt = waitlist.decline_offer(conn, offer['offer_id'], later)
    assert (nxt['entry_id'], nxt['patient_id'], nxt['start_utc'], nxt['expires_at']) == (second, 3, slot(), later + timedelta(hours=2))
    assert statuses(conn) == {first: 'active', second: 'offered', third: 'active'}
    last = waitlist.decline_offer(conn, nxt['offer_id'], later)
    assert last['entry_id'] == third
    assert waitlist.decline_offer(conn, last['offer_id'], later) is None  # everyone left has declined this slot
    assert statuses(conn) == {first: 'active', second: 'active', third: 'active'}


def test_decline_needs_an_open_offer(conn):
    add(conn, 4)
    offer = cancel(conn, booked(conn, 1))
    waitlist.decline_offer(conn, offer['offer_id'], NOW)
    with pytest.raises(WaitlistError):
        waitlist.decline_offer(conn, offer['offer_id'], NOW)
    with pytest.raises(WaitlistError):
        waitlist.decline_offer(conn, 999, NOW)


def test_decline_after_accept_is_refused(conn):
    entry = add(conn, 4)
    offer = cancel(conn, booked(conn, 1))
    waitlist.accept_offer(conn, offer['offer_id'], NOW)
    with pytest.raises(WaitlistError):
        waitlist.decline_offer(conn, offer['offer_id'], NOW)
    assert statuses(conn)[entry] == 'fulfilled'


# ---------------------------------------------------------------- expiry of offers
def test_expired_offer_moves_to_the_next_family(conn):
    first = add(conn, 3, at=NOW - timedelta(days=30))
    second = add(conn, 4)
    offer = cancel(conn, booked(conn, 1))
    assert waitlist.expire_offers(conn, NOW + timedelta(hours=2)) == []  # the deadline is not before now yet
    sweep = NOW + timedelta(hours=2, minutes=5)
    [new] = waitlist.expire_offers(conn, sweep)
    assert (new['entry_id'], new['expires_at']) == (second, sweep + timedelta(hours=2))
    assert offer_status(conn, offer['offer_id']) == 'expired'
    assert statuses(conn) == {first: 'active', second: 'offered'}
    with pytest.raises(WaitlistError):
        waitlist.accept_offer(conn, offer['offer_id'], sweep)
    assert waitlist.expire_offers(conn, sweep + timedelta(hours=3)) == []  # the first family is not asked again
    assert statuses(conn) == {first: 'active', second: 'active'}


def test_expire_offers_handles_several_slots_at_once(conn):
    a = add(conn, 3, at=NOW - timedelta(days=30))
    b = add(conn, 4, at=NOW - timedelta(days=20))
    assert cancel(conn, booked(conn, 1, i=0))['entry_id'] == a
    assert cancel(conn, booked(conn, 2, i=1))['entry_id'] == b
    new = waitlist.expire_offers(conn, NOW + timedelta(hours=3))
    assert {(o['entry_id'], o['start_utc']) for o in new} == {(b, slot(0)), (a, slot(1))}


def test_removed_entry_cannot_accept_and_its_slot_moves_on(conn):
    first = add(conn, 3, at=NOW - timedelta(days=30))
    second = add(conn, 4)
    offer = cancel(conn, booked(conn, 1))
    waitlist.remove_entry(conn, first)
    with pytest.raises(WaitlistError):
        waitlist.accept_offer(conn, offer['offer_id'], NOW)
    [new] = waitlist.expire_offers(conn, NOW + timedelta(hours=3))
    assert new['entry_id'] == second
    assert statuses(conn)[first] == 'removed'


def test_staff_can_pass_on_a_removed_familys_offer_at_once(conn):
    first = add(conn, 3, at=NOW - timedelta(days=30))
    second = add(conn, 4)
    offer = cancel(conn, booked(conn, 1))
    waitlist.remove_entry(conn, first)
    assert waitlist.decline_offer(conn, offer['offer_id'], NOW)['entry_id'] == second
    assert statuses(conn)[first] == 'removed'
