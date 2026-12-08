from datetime import date, datetime, timedelta, timezone
import logging

import pytest

from clinicsched import availability, db, scheduling, waitlist
from clinicsched.models import Clinic, Patient
from clinicsched.timeutil import to_utc

UTC = timezone.utc
PULM = Clinic('PULM', 'Pulmonary', 'America/New_York', 8, 17, 20)
URG = Clinic('URG', 'Urgent Care Liberty', 'America/New_York', 8, 20, 15, urgent=True)


def _slot(clinic=PULM, provider_id=1, day=date(2026, 3, 10), i=0):
    return availability.generate_slots(clinic, provider_id, day)[i].start_utc


# ---------------------------------------------------------------- entries
def test_add_and_list_entries_ordering_and_schema(conn):
    t1 = datetime(2026, 3, 1, 10, 0, tzinfo=UTC)
    t2 = datetime(2026, 3, 1, 10, 5, tzinfo=UTC)
    t3 = datetime(2026, 3, 1, 10, 0, tzinfo=UTC)

    e_routine_old = waitlist.add_entry(conn, 1, 'PULM', 'return', date(2026, 3, 5), date(2026, 3, 20), priority='routine', now=t1)
    e_urgent_new = waitlist.add_entry(conn, 2, 'PULM', 'return', date(2026, 3, 5), date(2026, 3, 20), priority='urgent', now=t2)
    e_urgent_old_a = waitlist.add_entry(conn, 3, 'PULM', 'return', date(2026, 3, 5), date(2026, 3, 20), priority='urgent', now=t3)
    e_urgent_old_b = waitlist.add_entry(conn, 4, 'PULM', 'return', date(2026, 3, 5), date(2026, 3, 20), priority='urgent', now=t3)

    # Also add an entry in another clinic to verify clinic filtering
    waitlist.add_entry(conn, 1, 'URG', 'urgent', date(2026, 3, 5), date(2026, 3, 20), priority='urgent', now=t1)

    entries = waitlist.list_entries(conn, 'PULM')
    assert [e['id'] for e in entries] == [e_urgent_old_a, e_urgent_old_b, e_urgent_new, e_routine_old]

    first = entries[0]
    assert set(first.keys()) == {
        'id', 'patient_id', 'clinic_id', 'visit_type',
        'earliest', 'latest', 'priority', 'status', 'created_at',
    }
    assert first['earliest'] == '2026-03-05'
    assert first['latest'] == '2026-03-20'
    assert first['priority'] == 'urgent'
    assert first['status'] == 'active'
    assert first['created_at'] == '2026-03-01T10:00:00Z'


def test_add_entry_default_now_and_same_day_bounds(conn):
    before = datetime.now(UTC) - timedelta(seconds=2)
    entry_id = waitlist.add_entry(conn, 1, 'PULM', 'return', date(2026, 3, 10), date(2026, 3, 10))
    after = datetime.now(UTC) + timedelta(seconds=2)

    entries = waitlist.list_entries(conn, 'PULM')
    assert len(entries) == 1 and entries[0]['id'] == entry_id
    created = datetime.fromisoformat(entries[0]['created_at'].replace('Z', '+00:00'))
    assert before <= created <= after


def test_add_entry_validation_errors(conn):
    t = datetime(2026, 3, 1, 10, 0, tzinfo=UTC)
    # earliest after latest
    with pytest.raises(waitlist.WaitlistError):
        waitlist.add_entry(conn, 1, 'PULM', 'return', date(2026, 3, 15), date(2026, 3, 10), now=t)
    # invalid priority
    with pytest.raises(waitlist.WaitlistError):
        waitlist.add_entry(conn, 1, 'PULM', 'return', date(2026, 3, 10), date(2026, 3, 15), priority='high', now=t)
    # unknown patient or clinic
    with pytest.raises(waitlist.WaitlistError):
        waitlist.add_entry(conn, 9999, 'PULM', 'return', date(2026, 3, 10), date(2026, 3, 15), now=t)
    with pytest.raises(waitlist.WaitlistError):
        waitlist.add_entry(conn, 1, 'NOPE', 'return', date(2026, 3, 10), date(2026, 3, 15), now=t)


def test_one_active_entry_per_patient_per_clinic(conn):
    t = datetime(2026, 3, 1, 10, 0, tzinfo=UTC)
    entry_id = waitlist.add_entry(conn, 1, 'PULM', 'return', date(2026, 3, 10), date(2026, 3, 20), now=t)

    # Duplicate active entry in same clinic rejected
    with pytest.raises(waitlist.WaitlistError):
        waitlist.add_entry(conn, 1, 'PULM', 'new', date(2026, 3, 10), date(2026, 3, 20), now=t)

    # Different clinic allowed
    urg_entry_id = waitlist.add_entry(conn, 1, 'URG', 'urgent', date(2026, 3, 10), date(2026, 3, 20), now=t)
    assert urg_entry_id != entry_id

    # Removing unblocks adding a new entry for PULM
    waitlist.remove_entry(conn, entry_id)
    assert waitlist.list_entries(conn, 'PULM', active_only=True) == []
    all_entries = waitlist.list_entries(conn, 'PULM', active_only=False)
    assert len(all_entries) == 1 and all_entries[0]['status'] == 'removed'

    new_entry_id = waitlist.add_entry(conn, 1, 'PULM', 'return', date(2026, 3, 10), date(2026, 3, 20), now=t)
    assert new_entry_id != entry_id


def test_offered_entry_still_blocks_duplicate_entry(conn):
    t = datetime(2026, 3, 1, 10, 0, tzinfo=UTC)
    appt_id = scheduling.book(conn, 1, 1, _slot())
    waitlist.add_entry(conn, 2, 'PULM', 'return', date(2026, 3, 1), date(2026, 3, 31), now=t)

    res = scheduling.cancel(conn, appt_id, t)
    assert res['offer'] is not None

    with pytest.raises(waitlist.WaitlistError):
        waitlist.add_entry(conn, 2, 'PULM', 'return', date(2026, 3, 1), date(2026, 3, 31), now=t)

    # Offered entries appear in active_only=True
    active = waitlist.list_entries(conn, 'PULM', active_only=True)
    assert len(active) == 1 and active[0]['status'] == 'offered'


def test_remove_offered_entry_cancels_offer_and_does_not_resurrect(conn):
    t = datetime(2026, 3, 1, 10, 0, tzinfo=UTC)
    appt_id = scheduling.book(conn, 1, 1, _slot())
    e2 = waitlist.add_entry(conn, 2, 'PULM', 'return', date(2026, 3, 1), date(2026, 3, 31), now=t)
    offer = scheduling.cancel(conn, appt_id, t)['offer']
    assert offer['entry_id'] == e2

    waitlist.remove_entry(conn, e2)
    with pytest.raises(waitlist.WaitlistError):
        waitlist.accept_offer(conn, offer['offer_id'], t + timedelta(minutes=30))

    # Expiring offers later must not turn removed entry back to active
    waitlist.expire_offers(conn, t + timedelta(hours=3))
    entries = waitlist.list_entries(conn, 'PULM', active_only=False)
    assert entries[0]['status'] == 'removed'

    with pytest.raises(waitlist.WaitlistError):
        waitlist.remove_entry(conn, 99999)


# ---------------------------------------------------------------- matching & cancellation
def test_cancel_returns_none_when_no_match(conn):
    t = datetime(2026, 3, 1, 10, 0, tzinfo=UTC)
    appt_id = scheduling.book(conn, 1, 1, _slot(day=date(2026, 3, 10)), visit_type='return')

    # Wrong clinic
    waitlist.add_entry(conn, 2, 'URG', 'return', date(2026, 3, 1), date(2026, 3, 31), now=t)
    # Wrong visit type
    waitlist.add_entry(conn, 3, 'PULM', 'new', date(2026, 3, 1), date(2026, 3, 31), now=t)
    # Date window excludes 2026-03-10
    waitlist.add_entry(conn, 4, 'PULM', 'return', date(2026, 3, 11), date(2026, 3, 20), now=t)
    # Cancelling patient themselves
    waitlist.add_entry(conn, 1, 'PULM', 'return', date(2026, 3, 1), date(2026, 3, 31), priority='urgent', now=t)

    res = scheduling.cancel(conn, appt_id, t)
    assert res['appointment_id'] == appt_id
    assert res['late_fee'] == 0.0
    assert res['offer'] is None


def test_matching_uses_local_date_not_utc_date(conn):
    t = datetime(2026, 3, 1, 10, 0, tzinfo=UTC)
    # 2026-03-10 20:00 EDT == 2026-03-11T00:00:00Z (local date 2026-03-10, UTC date 2026-03-11)
    late_evening_utc = to_utc(datetime(2026, 3, 10, 20, 0), 'America/New_York')
    assert late_evening_utc.date() == date(2026, 3, 11)

    appt_id = scheduling.book(conn, 1, 3, late_evening_utc, visit_type='urgent')
    e2 = waitlist.add_entry(conn, 2, 'URG', 'urgent', date(2026, 3, 10), date(2026, 3, 10), now=t)
    waitlist.add_entry(conn, 3, 'URG', 'urgent', date(2026, 3, 11), date(2026, 3, 11), now=t)

    res = scheduling.cancel(conn, appt_id, t)
    assert res['offer'] is not None
    assert res['offer']['entry_id'] == e2
    assert res['offer']['patient_id'] == 2


def test_entry_with_open_offer_is_skipped_for_second_cancellation(conn):
    t = datetime(2026, 3, 1, 10, 0, tzinfo=UTC)
    appt1 = scheduling.book(conn, 1, 1, _slot(i=0))
    appt2 = scheduling.book(conn, 1, 1, _slot(i=1))

    e2 = waitlist.add_entry(conn, 2, 'PULM', 'return', date(2026, 3, 10), date(2026, 3, 10), priority='urgent', now=t)
    e3 = waitlist.add_entry(conn, 3, 'PULM', 'return', date(2026, 3, 10), date(2026, 3, 10), priority='routine', now=t)

    offer1 = scheduling.cancel(conn, appt1, t)['offer']
    assert offer1['entry_id'] == e2
    assert offer1['start_utc'].tzinfo == UTC
    assert offer1['expires_at'] == t + timedelta(hours=2)
    assert offer1['expires_at'].tzinfo == UTC

    offer2 = scheduling.cancel(conn, appt2, t)['offer']
    assert offer2['entry_id'] == e3
    assert offer2['patient_id'] == 3


# ---------------------------------------------------------------- accept, decline, expire
def test_accept_offer_books_slot_and_fulfills_entry(conn):
    t = datetime(2026, 3, 1, 10, 0, tzinfo=UTC)
    slot_start = _slot()
    appt_id = scheduling.book(conn, 1, 1, slot_start, visit_type='new')
    e2 = waitlist.add_entry(conn, 2, 'PULM', 'new', date(2026, 3, 10), date(2026, 3, 10), now=t)

    offer = scheduling.cancel(conn, appt_id, t)['offer']
    assert offer['patient_id'] == 2
    assert offer['provider_id'] == 1
    assert offer['start_utc'] == slot_start

    # Accepting exactly at expires_at is allowed ("after expires_at" is expired)
    new_appt_id = waitlist.accept_offer(conn, offer['offer_id'], offer['expires_at'])
    new_appt = db.get_appointment(conn, new_appt_id)
    assert new_appt.patient_id == 2
    assert new_appt.provider_id == 1
    assert new_appt.start_utc == slot_start
    assert new_appt.visit_type == 'new'
    assert new_appt.status == 'booked'
    # Infant patient 2 gets 40-minute new-patient visit via scheduling.book()
    assert (new_appt.end_utc - new_appt.start_utc) == timedelta(minutes=40)

    # Entry is fulfilled and no longer active
    assert waitlist.list_entries(conn, 'PULM', active_only=True) == []
    all_entries = waitlist.list_entries(conn, 'PULM', active_only=False)
    assert all_entries[0]['id'] == e2 and all_entries[0]['status'] == 'fulfilled'

    # Accepting again fails
    with pytest.raises(waitlist.WaitlistError):
        waitlist.accept_offer(conn, offer['offer_id'], t + timedelta(minutes=5))

    # Patient can now rejoin waitlist for same clinic
    rejoined = waitlist.add_entry(conn, 2, 'PULM', 'return', date(2026, 3, 15), date(2026, 3, 25), now=t)
    assert rejoined != e2


def test_accept_expired_or_declined_offer_raises(conn):
    t = datetime(2026, 3, 1, 10, 0, tzinfo=UTC)
    appt_id = scheduling.book(conn, 1, 1, _slot())
    waitlist.add_entry(conn, 2, 'PULM', 'return', date(2026, 3, 10), date(2026, 3, 10), now=t)
    offer = scheduling.cancel(conn, appt_id, t)['offer']

    # 1 second past expires_at -> WaitlistError
    with pytest.raises(waitlist.WaitlistError):
        waitlist.accept_offer(conn, offer['offer_id'], offer['expires_at'] + timedelta(seconds=1))

    # Decline, then try to accept -> WaitlistError
    assert waitlist.decline_offer(conn, offer['offer_id'], t + timedelta(minutes=10)) is None
    with pytest.raises(waitlist.WaitlistError):
        waitlist.accept_offer(conn, offer['offer_id'], t + timedelta(minutes=20))
    # Declining again -> WaitlistError
    with pytest.raises(waitlist.WaitlistError):
        waitlist.decline_offer(conn, offer['offer_id'], t + timedelta(minutes=20))


def test_decline_offer_cascades_and_excludes_prior_decliners(conn):
    t = datetime(2026, 3, 1, 10, 0, tzinfo=UTC)
    appt_id = scheduling.book(conn, 1, 1, _slot())
    e2 = waitlist.add_entry(conn, 2, 'PULM', 'return', date(2026, 3, 10), date(2026, 3, 10), priority='urgent', now=t)
    e3 = waitlist.add_entry(conn, 3, 'PULM', 'return', date(2026, 3, 10), date(2026, 3, 10), priority='routine', now=t)
    e4 = waitlist.add_entry(conn, 4, 'PULM', 'return', date(2026, 3, 10), date(2026, 3, 10), priority='routine', now=t + timedelta(minutes=1))

    offer1 = scheduling.cancel(conn, appt_id, t)['offer']
    assert offer1['entry_id'] == e2

    # e2 declines -> returns to active, e3 gets offer2 (not e2 despite urgent priority)
    t_dec1 = t + timedelta(minutes=15)
    offer2 = waitlist.decline_offer(conn, offer1['offer_id'], t_dec1)
    assert offer2 is not None
    assert offer2['entry_id'] == e3
    assert offer2['expires_at'] == t_dec1 + timedelta(hours=2)

    by_id = {e['id']: e for e in waitlist.list_entries(conn, 'PULM')}
    assert by_id[e2]['status'] == 'active'
    assert by_id[e3]['status'] == 'offered'
    assert by_id[e4]['status'] == 'active'

    # e3 declines -> e4 gets offer3
    t_dec2 = t + timedelta(minutes=30)
    offer3 = waitlist.decline_offer(conn, offer2['offer_id'], t_dec2)
    assert offer3 is not None and offer3['entry_id'] == e4

    # e4 declines -> nobody left -> None; all 3 back to active
    assert waitlist.decline_offer(conn, offer3['offer_id'], t + timedelta(minutes=45)) is None
    by_id = {e['id']: e for e in waitlist.list_entries(conn, 'PULM')}
    assert all(by_id[eid]['status'] == 'active' for eid in (e2, e3, e4))


def test_expire_offers_cascades_and_respects_boundary(conn):
    t = datetime(2026, 3, 1, 10, 0, tzinfo=UTC)
    appt_id = scheduling.book(conn, 1, 1, _slot())
    e2 = waitlist.add_entry(conn, 2, 'PULM', 'return', date(2026, 3, 10), date(2026, 3, 10), priority='urgent', now=t)
    e3 = waitlist.add_entry(conn, 3, 'PULM', 'return', date(2026, 3, 10), date(2026, 3, 10), priority='routine', now=t)
    e4 = waitlist.add_entry(conn, 4, 'PULM', 'return', date(2026, 3, 10), date(2026, 3, 10), priority='routine', now=t + timedelta(minutes=1))

    offer1 = scheduling.cancel(conn, appt_id, t)['offer']
    assert offer1['entry_id'] == e2

    # At exact expires_at: NOT expired ("before now" is strict)
    assert waitlist.expire_offers(conn, offer1['expires_at']) == []

    # After expires_at: offer1 expires, e2 returns to active, e3 receives offer2
    t_exp1 = offer1['expires_at'] + timedelta(seconds=1)
    new_offers = waitlist.expire_offers(conn, t_exp1)
    assert len(new_offers) == 1
    offer2 = new_offers[0]
    assert offer2['entry_id'] == e3
    assert offer2['expires_at'] == t_exp1 + timedelta(hours=2)

    # Old expired offer cannot be accepted
    with pytest.raises(waitlist.WaitlistError):
        waitlist.accept_offer(conn, offer1['offer_id'], t_exp1)

    # e3 declines -> e4 gets offer3 (neither e2 who expired nor e3 who declined gets it)
    offer3 = waitlist.decline_offer(conn, offer2['offer_id'], t_exp1 + timedelta(minutes=5))
    assert offer3 is not None and offer3['entry_id'] == e4

    # offer3 expires -> nobody left -> returns empty list
    assert waitlist.expire_offers(conn, offer3['expires_at'] + timedelta(seconds=1)) == []


def test_expire_offers_multiple_slots_simultaneously(conn):
    t = datetime(2026, 3, 1, 10, 0, tzinfo=UTC)
    appt_a = scheduling.book(conn, 1, 1, _slot(i=0))
    appt_b = scheduling.book(conn, 4, 1, _slot(i=1))

    e2 = waitlist.add_entry(conn, 2, 'PULM', 'return', date(2026, 3, 10), date(2026, 3, 10), priority='urgent', now=t)
    e3 = waitlist.add_entry(conn, 3, 'PULM', 'return', date(2026, 3, 10), date(2026, 3, 10), priority='routine', now=t)

    offer_a = scheduling.cancel(conn, appt_a, t)['offer']
    offer_b = scheduling.cancel(conn, appt_b, t)['offer']
    assert offer_a['entry_id'] == e2
    assert offer_b['entry_id'] == e3

    # Both expire together: e2 can receive Slot B and e3 can receive Slot A
    new_offers = waitlist.expire_offers(conn, t + timedelta(hours=3))
    assert len(new_offers) == 2
    by_slot = {o['start_utc']: o['entry_id'] for o in new_offers}
    assert by_slot[_slot(i=0)] == e3
    assert by_slot[_slot(i=1)] == e2


def test_expire_old_entries(conn):
    base = datetime(2026, 1, 1, 12, 0, tzinfo=UTC)
    db.add_patient(conn, Patient(5, 'MRN0001005', 'Noah', 'Patel', date(2018, 5, 1), '513-555-0105', 'en'))

    # Created > 90 days before check_now -> should expire
    e_old = waitlist.add_entry(conn, 1, 'PULM', 'return', date(2026, 3, 1), date(2026, 6, 1), now=base - timedelta(seconds=1))
    # Created exactly 90 days before check_now -> should NOT expire
    e_exact = waitlist.add_entry(conn, 2, 'PULM', 'return', date(2026, 3, 1), date(2026, 6, 1), now=base)
    # Created > 90 days ago, but currently in 'offered' status -> should NOT expire
    e_offered = waitlist.add_entry(conn, 3, 'PULM', 'return', date(2026, 3, 1), date(2026, 6, 1), priority='urgent', now=base - timedelta(days=5))
    # Created > 90 days ago, already removed -> should NOT count
    e_removed = waitlist.add_entry(conn, 4, 'PULM', 'return', date(2026, 3, 1), date(2026, 6, 1), now=base - timedelta(days=10))
    waitlist.remove_entry(conn, e_removed)

    appt_id = scheduling.book(conn, 5, 1, _slot(day=date(2026, 3, 10)))
    offer = scheduling.cancel(conn, appt_id, base + timedelta(days=10))['offer']
    assert offer['entry_id'] == e_offered

    check_now = base + timedelta(days=90)
    count = waitlist.expire_old_entries(conn, check_now)
    assert count == 1

    by_id = {e['id']: e for e in waitlist.list_entries(conn, 'PULM', active_only=False)}
    assert by_id[e_old]['status'] == 'expired'
    assert by_id[e_exact]['status'] == 'active'
    assert by_id[e_offered]['status'] == 'offered'
    assert by_id[e_removed]['status'] == 'removed'

    # Expired entry no longer blocks patient 1 from adding a new entry
    new_id = waitlist.add_entry(conn, 1, 'PULM', 'return', date(2026, 4, 1), date(2026, 5, 1), now=check_now)
    assert new_id != e_old


def test_waitlist_logs_contain_no_phi(conn, caplog):
    t = datetime(2026, 3, 1, 10, 0, tzinfo=UTC)
    with caplog.at_level(logging.DEBUG, logger='clinicsched'):
        appt_id = scheduling.book(conn, 1, 1, _slot())
        waitlist.add_entry(conn, 2, 'PULM', 'return', date(2026, 3, 10), date(2026, 3, 10), now=t)
        offer = scheduling.cancel(conn, appt_id, t)['offer']
        waitlist.accept_offer(conn, offer['offer_id'], t + timedelta(minutes=5))

    combined = '\n'.join(r.getMessage() for r in caplog.records)
    for phi in ('Ava', 'Thompson', 'Mateo', 'Ramirez', 'MRN0001001', 'MRN0001002', '513-555-0101', '513-555-0102'):
        assert phi not in combined
