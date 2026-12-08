"""Waitlist feature (docs/waitlist_spec.md)."""
from datetime import date, datetime, timedelta, timezone

import pytest

from clinicsched import availability, db, scheduling, waitlist
from clinicsched.models import Clinic
from clinicsched.waitlist import WaitlistError

UTC = timezone.utc
PULM = Clinic('PULM', 'Pulmonary', 'America/New_York', 8, 17, 20)
DAY = date(2026, 3, 10)
T0 = datetime(2026, 3, 1, 12, 0, tzinfo=UTC)
CANCEL_AT = datetime(2026, 3, 5, 12, 0, tzinfo=UTC)


def _slot(i=0, day=DAY, provider=1):
    return availability.generate_slots(PULM, provider, day)[i].start_utc


def _add(conn, patient, earliest=date(2026, 3, 1), latest=date(2026, 3, 31), priority='routine', visit_type='return', minutes=0, clinic='PULM'):
    return waitlist.add_entry(conn, patient, clinic, visit_type, earliest, latest, priority, now=T0 + timedelta(minutes=minutes))


def _status(conn, entry_id):
    return conn.execute('SELECT status FROM waitlist_entries WHERE id = ?', (entry_id,)).fetchone()[0]


def _offer_status(conn, offer_id):
    return conn.execute('SELECT status FROM waitlist_offers WHERE id = ?', (offer_id,)).fetchone()[0]


def _book_and_cancel(conn, patient=1, i=0, visit_type='return', at=CANCEL_AT):
    appt_id = scheduling.book(conn, patient, 1, _slot(i), visit_type=visit_type)
    return appt_id, scheduling.cancel(conn, appt_id, at)


# ---------------------------------------------------------------- entries
def test_add_and_list_entry(conn):
    eid = _add(conn, 2)
    [e] = waitlist.list_entries(conn, 'PULM')
    assert e == {'id': eid, 'patient_id': 2, 'clinic_id': 'PULM', 'visit_type': 'return', 'earliest': '2026-03-01',
                 'latest': '2026-03-31', 'priority': 'routine', 'status': 'active', 'created_at': '2026-03-01T12:00:00Z'}


def test_add_entry_defaults_now_to_current_utc(conn):
    before = datetime.now(UTC).replace(microsecond=0)
    waitlist.add_entry(conn, 2, 'PULM', 'return', date(2026, 3, 1), date(2026, 3, 31))
    created = datetime.strptime(waitlist.list_entries(conn, 'PULM')[0]['created_at'], '%Y-%m-%dT%H:%M:%SZ').replace(tzinfo=UTC)
    assert before <= created <= datetime.now(UTC)


def test_same_day_window_allowed(conn):
    _add(conn, 2, DAY, DAY)
    assert len(waitlist.list_entries(conn, 'PULM')) == 1


@pytest.mark.parametrize('kwargs', [
    {'earliest': date(2026, 3, 20), 'latest': date(2026, 3, 19)},
    {'priority': 'stat'},
    {'priority': 'URGENT'},
    {'earliest': datetime(2026, 3, 1, 9, 0)},
    {'latest': '2026-03-31'},
    {'visit_type': ''},
    {'clinic': 'NOPE'},
])
def test_add_entry_rejects_bad_input(conn, kwargs):
    with pytest.raises(WaitlistError):
        _add(conn, 2, **kwargs)
    assert waitlist.list_entries(conn, 'PULM', active_only=False) == []


def test_add_entry_unknown_patient(conn):
    with pytest.raises(WaitlistError):
        _add(conn, 999)


def test_one_active_entry_per_patient_and_clinic(conn):
    _add(conn, 2)
    with pytest.raises(WaitlistError):
        _add(conn, 2, visit_type='new')


def test_offered_entry_still_blocks_new_entry(conn):
    _add(conn, 2)
    _book_and_cancel(conn, patient=1)
    with pytest.raises(WaitlistError):
        _add(conn, 2)


def test_patient_may_wait_at_two_clinics(conn):
    _add(conn, 2)
    _add(conn, 2, clinic='URG')
    assert len(waitlist.list_entries(conn, 'URG')) == 1


def test_removed_entry_no_longer_blocks(conn):
    eid = _add(conn, 2)
    waitlist.remove_entry(conn, eid)
    assert _status(conn, eid) == 'removed'
    _add(conn, 2)
    assert [e['status'] for e in waitlist.list_entries(conn, 'PULM', active_only=False)] == ['removed', 'active']


def test_remove_unknown_entry(conn):
    with pytest.raises(WaitlistError):
        waitlist.remove_entry(conn, 12345)


def test_list_order_priority_then_age_then_id(conn):
    r_old = _add(conn, 1, minutes=0)
    u_new = _add(conn, 2, priority='urgent', minutes=30)
    r_new = _add(conn, 3, minutes=10)
    u_old = _add(conn, 4, priority='urgent', minutes=5)
    assert [e['id'] for e in waitlist.list_entries(conn, 'PULM')] == [u_old, u_new, r_old, r_new]


def test_list_tie_on_created_at_broken_by_id(conn):
    a, b = _add(conn, 3), _add(conn, 1)
    assert [e['id'] for e in waitlist.list_entries(conn, 'PULM')] == [a, b]


def test_list_active_only(conn):
    keep, gone = _add(conn, 1), _add(conn, 2)
    waitlist.remove_entry(conn, gone)
    assert [e['id'] for e in waitlist.list_entries(conn, 'PULM')] == [keep]
    assert len(waitlist.list_entries(conn, 'PULM', active_only=False)) == 2


# ---------------------------------------------------------------- offers on cancellation
def test_cancel_offers_slot_to_waitlist(conn):
    eid = _add(conn, 2)
    appt_id, result = _book_and_cancel(conn, patient=1)
    offer = result['offer']
    assert offer['entry_id'] == eid and offer['patient_id'] == 2 and offer['provider_id'] == 1
    assert offer['start_utc'] == _slot() and offer['start_utc'].tzinfo is not None
    assert offer['expires_at'] == CANCEL_AT + timedelta(hours=2) and offer['expires_at'].utcoffset() == timedelta(0)
    assert set(offer) == {'offer_id', 'entry_id', 'patient_id', 'provider_id', 'start_utc', 'expires_at'}
    assert _status(conn, eid) == 'offered'
    assert [e['status'] for e in waitlist.list_entries(conn, 'PULM')] == ['offered']


def test_cancel_without_match_returns_none(conn):
    _, result = _book_and_cancel(conn)
    assert result['offer'] is None and result['late_fee'] == 0.0


def test_urgent_entry_wins_over_older_routine(conn):
    _add(conn, 3, minutes=0)
    urgent = _add(conn, 2, priority='urgent', minutes=60)
    _, result = _book_and_cancel(conn, patient=1)
    assert result['offer']['entry_id'] == urgent


@pytest.mark.parametrize('entry_kwargs', [
    {'visit_type': 'new'},                                          # different visit type
    {'clinic': 'URG'},                                              # different clinic
    {'earliest': date(2026, 3, 11), 'latest': date(2026, 3, 31)},   # window starts after the slot
    {'earliest': date(2026, 3, 1), 'latest': date(2026, 3, 9)},     # window ends before the slot
])
def test_non_matching_entries_skipped(conn, entry_kwargs):
    _add(conn, 2, **entry_kwargs)
    assert _book_and_cancel(conn, patient=1)[1]['offer'] is None


def test_window_bounds_are_inclusive(conn):
    _add(conn, 2, DAY, DAY)
    assert _book_and_cancel(conn, patient=1)[1]['offer'] is not None


def test_window_uses_local_date(conn):
    # 8:45 PM local on March 10 is 00:45 UTC on March 11; the window is compared with the local date.
    _add(conn, 2, DAY, DAY, clinic='URG')
    start = availability.generate_slots(Clinic('URG', 'Urgent', 'America/New_York', 8, 21, 15), 3, DAY)[-1].start_utc
    assert start.date() == date(2026, 3, 11)
    appt_id = scheduling.book(conn, 1, 3, start)
    assert scheduling.cancel(conn, appt_id, CANCEL_AT)['offer'] is not None


def test_cancelling_patient_is_not_offered_own_slot(conn):
    own = _add(conn, 1, minutes=0)
    other = _add(conn, 2, minutes=10)
    offer = _book_and_cancel(conn, patient=1)[1]['offer']
    assert offer['entry_id'] == other and _status(conn, own) == 'active'


def test_entry_holding_offer_is_skipped(conn):
    first = _add(conn, 2, minutes=0)
    second = _add(conn, 3, minutes=10)
    o1 = _book_and_cancel(conn, patient=1, i=0)[1]['offer']
    o2 = _book_and_cancel(conn, patient=4, i=1)[1]['offer']
    assert o1['entry_id'] == first and o2['entry_id'] == second


def test_removed_and_fulfilled_entries_not_offered(conn):
    removed = _add(conn, 2)
    waitlist.remove_entry(conn, removed)
    assert _book_and_cancel(conn, patient=1)[1]['offer'] is None


def test_on_cancellation_requires_cancelled_appointment(conn):
    appt_id = scheduling.book(conn, 1, 1, _slot())
    with pytest.raises(WaitlistError):
        waitlist.on_cancellation(conn, appt_id, CANCEL_AT)


def test_cancelling_an_overbook_offers_nothing(conn):
    _add(conn, 2)
    scheduling.book(conn, 1, 1, _slot())
    over = scheduling.book(conn, 3, 1, _slot(), overbook=True)
    assert scheduling.cancel(conn, over, CANCEL_AT)['offer'] is None


def test_slot_in_the_past_offers_nothing(conn):
    _add(conn, 2)
    appt_id = scheduling.book(conn, 1, 1, _slot())
    assert scheduling.cancel(conn, appt_id, _slot() + timedelta(minutes=5))['offer'] is None


# ---------------------------------------------------------------- accept
def test_accept_books_slot(conn):
    eid = _add(conn, 2)
    cancelled_id, result = _book_and_cancel(conn, patient=1)
    offer = result['offer']
    new_id = waitlist.accept_offer(conn, offer['offer_id'], CANCEL_AT + timedelta(minutes=30))
    a = db.get_appointment(conn, new_id)
    assert new_id != cancelled_id
    assert (a.patient_id, a.provider_id, a.start_utc, a.visit_type, a.status) == (2, 1, _slot(), 'return', 'booked')
    assert _offer_status(conn, offer['offer_id']) == 'accepted' and _status(conn, eid) == 'fulfilled'
    assert waitlist.list_entries(conn, 'PULM') == []
    _add(conn, 2)  # a fulfilled entry does not block a new one


def test_accept_at_exact_expiry_is_allowed(conn):
    _add(conn, 2)
    offer = _book_and_cancel(conn, patient=1)[1]['offer']
    assert waitlist.accept_offer(conn, offer['offer_id'], offer['expires_at'])


def test_accept_after_expiry_rejected(conn):
    eid = _add(conn, 2)
    offer = _book_and_cancel(conn, patient=1)[1]['offer']
    with pytest.raises(WaitlistError):
        waitlist.accept_offer(conn, offer['offer_id'], offer['expires_at'] + timedelta(seconds=1))
    assert _status(conn, eid) == 'offered'
    assert db.appointments_for_provider_day(conn, 1, DAY.isoformat()) == []


def test_accept_twice_rejected(conn):
    _add(conn, 2)
    offer = _book_and_cancel(conn, patient=1)[1]['offer']
    waitlist.accept_offer(conn, offer['offer_id'], CANCEL_AT)
    with pytest.raises(WaitlistError):
        waitlist.accept_offer(conn, offer['offer_id'], CANCEL_AT)
    assert len(db.appointments_for_provider_day(conn, 1, DAY.isoformat())) == 1


def test_accept_declined_rejected(conn):
    _add(conn, 2)
    offer = _book_and_cancel(conn, patient=1)[1]['offer']
    waitlist.decline_offer(conn, offer['offer_id'], CANCEL_AT)
    with pytest.raises(WaitlistError):
        waitlist.accept_offer(conn, offer['offer_id'], CANCEL_AT)


def test_accept_unknown_offer(conn):
    with pytest.raises(WaitlistError):
        waitlist.accept_offer(conn, 999, CANCEL_AT)


def test_accept_when_slot_was_rebooked_elsewhere(conn):
    eid = _add(conn, 2)
    offer = _book_and_cancel(conn, patient=1)[1]['offer']
    scheduling.book(conn, 4, 1, _slot())  # front desk books the freed slot directly
    with pytest.raises(WaitlistError):
        waitlist.accept_offer(conn, offer['offer_id'], CANCEL_AT)
    assert _offer_status(conn, offer['offer_id']) == 'unavailable' and _status(conn, eid) == 'active'
    assert not conn.in_transaction


def test_accepted_slot_cancelled_again_goes_to_next_family(conn):
    _add(conn, 2, minutes=0)
    third = _add(conn, 3, minutes=10)
    offer = _book_and_cancel(conn, patient=1)[1]['offer']
    new_id = waitlist.accept_offer(conn, offer['offer_id'], CANCEL_AT)
    again = scheduling.cancel(conn, new_id, CANCEL_AT + timedelta(hours=1))['offer']
    assert again['entry_id'] == third


# ---------------------------------------------------------------- decline
def test_decline_offers_to_next(conn):
    first = _add(conn, 2, minutes=0)
    second = _add(conn, 3, minutes=10)
    offer = _book_and_cancel(conn, patient=1)[1]['offer']
    later = CANCEL_AT + timedelta(minutes=15)
    nxt = waitlist.decline_offer(conn, offer['offer_id'], later)
    assert _offer_status(conn, offer['offer_id']) == 'declined'
    assert _status(conn, first) == 'active'
    assert nxt['entry_id'] == second and nxt['expires_at'] == later + timedelta(hours=2) and nxt['start_utc'] == _slot()
    assert _status(conn, second) == 'offered'


def test_decline_last_match_returns_none_and_is_not_reoffered(conn):
    eid = _add(conn, 2)
    offer = _book_and_cancel(conn, patient=1)[1]['offer']
    assert waitlist.decline_offer(conn, offer['offer_id'], CANCEL_AT) is None
    assert _status(conn, eid) == 'active'


def test_declined_entry_can_get_a_different_slot(conn):
    eid = _add(conn, 2)
    o1 = _book_and_cancel(conn, patient=1, i=0)[1]['offer']
    waitlist.decline_offer(conn, o1['offer_id'], CANCEL_AT)
    o2 = _book_and_cancel(conn, patient=4, i=1)[1]['offer']
    assert o2['entry_id'] == eid and o2['start_utc'] == _slot(1)


def test_decline_twice_rejected(conn):
    _add(conn, 2)
    offer = _book_and_cancel(conn, patient=1)[1]['offer']
    waitlist.decline_offer(conn, offer['offer_id'], CANCEL_AT)
    with pytest.raises(WaitlistError):
        waitlist.decline_offer(conn, offer['offer_id'], CANCEL_AT)


def test_remove_entry_holding_offer_passes_slot_on(conn):
    # remove_entry has no `now` argument and uses the real clock, so use a slot far in the future.
    future = date(2099, 3, 10)
    first = _add(conn, 2, future, future, minutes=0)
    second = _add(conn, 3, future, future, minutes=10)
    appt_id = scheduling.book(conn, 1, 1, _slot(day=future))
    offer = scheduling.cancel(conn, appt_id, datetime.now(UTC))['offer']
    assert offer['entry_id'] == first
    waitlist.remove_entry(conn, first)
    assert _offer_status(conn, offer['offer_id']) == 'declined'
    with pytest.raises(WaitlistError):
        waitlist.accept_offer(conn, offer['offer_id'], datetime.now(UTC))
    assert _status(conn, second) == 'offered'


# ---------------------------------------------------------------- expiry
def test_expire_offers_moves_to_next(conn):
    first = _add(conn, 2, minutes=0)
    second = _add(conn, 3, minutes=10)
    offer = _book_and_cancel(conn, patient=1)[1]['offer']
    assert waitlist.expire_offers(conn, offer['expires_at']) == []  # not yet: expiry needs now after expires_at
    later = offer['expires_at'] + timedelta(minutes=1)
    new = waitlist.expire_offers(conn, later)
    assert [o['entry_id'] for o in new] == [second]
    assert new[0]['expires_at'] == later + timedelta(hours=2)
    assert _offer_status(conn, offer['offer_id']) == 'expired' and _status(conn, first) == 'active'
    with pytest.raises(WaitlistError):
        waitlist.accept_offer(conn, offer['offer_id'], later)


def test_expired_entry_not_offered_same_slot_again(conn):
    first = _add(conn, 2)
    offer = _book_and_cancel(conn, patient=1)[1]['offer']
    assert waitlist.expire_offers(conn, offer['expires_at'] + timedelta(minutes=1)) == []
    assert _status(conn, first) == 'active'


def test_chain_of_decline_then_expire_excludes_both(conn):
    a = _add(conn, 2, minutes=0)
    b = _add(conn, 3, minutes=10)
    c = _add(conn, 4, minutes=20)
    o1 = _book_and_cancel(conn, patient=1)[1]['offer']
    o2 = waitlist.decline_offer(conn, o1['offer_id'], CANCEL_AT)
    o3 = waitlist.expire_offers(conn, o2['expires_at'] + timedelta(seconds=1))
    assert (o1['entry_id'], o2['entry_id'], [o['entry_id'] for o in o3]) == (a, b, [c])


def test_expire_offers_multiple_slots(conn):
    _add(conn, 2, minutes=0)
    _add(conn, 3, minutes=10)
    _book_and_cancel(conn, patient=1, i=0)
    _book_and_cancel(conn, patient=4, i=1)
    # Each expired entry becomes active again and may be offered the other freed slot.
    new = waitlist.expire_offers(conn, CANCEL_AT + timedelta(hours=3))
    assert sorted((o['patient_id'], o['start_utc']) for o in new) == sorted([(3, _slot(0)), (2, _slot(1))])


def test_expire_old_entries(conn):
    old = _add(conn, 1, minutes=0)
    offered = _add(conn, 2, minutes=0)
    fresh = _add(conn, 3, minutes=0)
    removed = _add(conn, 4, minutes=0)
    waitlist.remove_entry(conn, removed)
    conn.execute("UPDATE waitlist_entries SET status = 'offered' WHERE id = ?", (offered,))
    conn.execute("UPDATE waitlist_entries SET created_at = '2026-06-10T12:00:00Z' WHERE id = ?", (fresh,))
    now = T0 + timedelta(days=90, seconds=1)
    assert waitlist.expire_old_entries(conn, now) == 1
    assert [_status(conn, e) for e in (old, offered, fresh, removed)] == ['expired', 'offered', 'active', 'removed']
    assert waitlist.expire_old_entries(conn, now) == 0


def test_entry_exactly_90_days_old_is_kept(conn):
    eid = _add(conn, 1)
    assert waitlist.expire_old_entries(conn, T0 + timedelta(days=90)) == 0
    assert _status(conn, eid) == 'active'


def test_cancel_rolls_back_if_waitlist_fails(conn, monkeypatch):
    appt_id = scheduling.book(conn, 1, 1, _slot())

    def boom(*a, **k):
        raise RuntimeError('waitlist down')
    monkeypatch.setattr(waitlist, 'on_cancellation', boom)
    with pytest.raises(RuntimeError):
        scheduling.cancel(conn, appt_id, CANCEL_AT)
    assert db.get_appointment(conn, appt_id).status == 'booked'
