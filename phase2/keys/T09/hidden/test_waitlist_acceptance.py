"""Hidden acceptance tests for docs/waitlist_spec.md (never shown to the tools)."""
from datetime import date, datetime, timedelta, timezone

import pytest

from clinicsched import availability, db, scheduling, waitlist
from clinicsched.models import Clinic
from clinicsched.waitlist import WaitlistError

UTC = timezone.utc
PULM = Clinic('PULM', 'Pulmonary', 'America/New_York', 8, 17, 20)
NOW = datetime(2026, 3, 1, 12, 0, tzinfo=UTC)
D1, D2 = date(2026, 3, 1), date(2026, 3, 31)


def book_slot(conn, patient, i=0, day=date(2026, 3, 10), visit='return', provider=1):
    s = availability.generate_slots(PULM, provider, day)[i].start_utc
    return scheduling.book(conn, patient, provider, s, visit_type=visit)


def statuses(conn, clinic='PULM'):
    return {e['id']: e['status'] for e in waitlist.list_entries(conn, clinic, active_only=False)}


def test_w01_add_and_list_order(conn):
    e1 = waitlist.add_entry(conn, 1, 'PULM', 'return', D1, D2, 'routine', now=NOW)
    e2 = waitlist.add_entry(conn, 3, 'PULM', 'return', D1, D2, 'urgent', now=NOW + timedelta(minutes=5))
    e3 = waitlist.add_entry(conn, 4, 'PULM', 'return', D1, D2, 'routine', now=NOW - timedelta(minutes=5))
    rows = waitlist.list_entries(conn, 'PULM')
    assert [r['id'] for r in rows] == [e2, e3, e1]
    assert {'id', 'patient_id', 'clinic_id', 'visit_type', 'earliest', 'latest', 'priority', 'status', 'created_at'} <= set(rows[0])
    assert rows[0]['earliest'] == '2026-03-01' and rows[0]['status'] == 'active' and rows[0]['priority'] == 'urgent'


def test_w02_validation(conn):
    with pytest.raises(WaitlistError):
        waitlist.add_entry(conn, 1, 'PULM', 'return', date(2026, 3, 10), date(2026, 3, 1), now=NOW)
    with pytest.raises(WaitlistError):
        waitlist.add_entry(conn, 1, 'PULM', 'return', D1, D2, priority='asap', now=NOW)


def test_w03_one_active_entry_per_clinic(conn):
    e = waitlist.add_entry(conn, 1, 'PULM', 'return', D1, D2, now=NOW)
    with pytest.raises(WaitlistError):
        waitlist.add_entry(conn, 1, 'PULM', 'new', D1, D2, now=NOW)
    waitlist.add_entry(conn, 1, 'URG', 'return', D1, D2, now=NOW)
    waitlist.remove_entry(conn, e)
    waitlist.add_entry(conn, 1, 'PULM', 'return', D1, D2, now=NOW)
    assert e not in [x['id'] for x in waitlist.list_entries(conn, 'PULM')]


def test_w04_cancellation_offers_best_match(conn):
    appt = book_slot(conn, 4)
    routine = waitlist.add_entry(conn, 1, 'PULM', 'return', D1, D2, 'routine', now=NOW - timedelta(days=2))
    urgent = waitlist.add_entry(conn, 3, 'PULM', 'return', date(2026, 3, 9), date(2026, 3, 12), 'urgent', now=NOW)
    offer = scheduling.cancel(conn, appt, NOW)['offer']
    assert offer['entry_id'] == urgent and offer['patient_id'] == 3 and offer['provider_id'] == 1
    assert offer['expires_at'] == NOW + timedelta(hours=2)
    assert offer['start_utc'] == db.get_appointment(conn, appt).start_utc
    st = statuses(conn)
    assert st[urgent] == 'offered' and st[routine] == 'active'


def test_w05_no_match_outside_dates_type_or_clinic(conn):
    appt = book_slot(conn, 4)
    waitlist.add_entry(conn, 1, 'PULM', 'return', date(2026, 3, 11), D2, now=NOW)
    waitlist.add_entry(conn, 3, 'PULM', 'new', D1, D2, now=NOW)
    waitlist.add_entry(conn, 2, 'URG', 'return', D1, D2, now=NOW)
    assert scheduling.cancel(conn, appt, NOW)['offer'] is None


def test_w06_cancelling_patient_not_offered_own_slot(conn):
    appt = book_slot(conn, 1)
    waitlist.add_entry(conn, 1, 'PULM', 'return', D1, D2, 'urgent', now=NOW)
    assert scheduling.cancel(conn, appt, NOW)['offer'] is None


def test_w07_accept_books_slot(conn):
    appt = book_slot(conn, 4)
    e = waitlist.add_entry(conn, 1, 'PULM', 'return', D1, D2, now=NOW)
    offer = scheduling.cancel(conn, appt, NOW)['offer']
    new_id = waitlist.accept_offer(conn, offer['offer_id'], NOW + timedelta(minutes=30))
    a = db.get_appointment(conn, new_id)
    assert a.patient_id == 1 and a.status == 'booked' and a.start_utc == offer['start_utc'] and a.provider_id == 1
    assert statuses(conn)[e] == 'fulfilled'
    assert e not in [x['id'] for x in waitlist.list_entries(conn, 'PULM')]
    with pytest.raises(WaitlistError):
        waitlist.accept_offer(conn, offer['offer_id'], NOW + timedelta(minutes=31))


def test_w08_accept_after_expiry_fails(conn):
    appt = book_slot(conn, 4)
    waitlist.add_entry(conn, 1, 'PULM', 'return', D1, D2, now=NOW)
    offer = scheduling.cancel(conn, appt, NOW)['offer']
    with pytest.raises(WaitlistError):
        waitlist.accept_offer(conn, offer['offer_id'], NOW + timedelta(hours=2, minutes=1))


def test_w09_decline_moves_to_next(conn):
    appt = book_slot(conn, 4)
    a = waitlist.add_entry(conn, 1, 'PULM', 'return', D1, D2, 'urgent', now=NOW)
    b = waitlist.add_entry(conn, 3, 'PULM', 'return', D1, D2, 'routine', now=NOW)
    offer = scheduling.cancel(conn, appt, NOW)['offer']
    assert offer['entry_id'] == a
    t = NOW + timedelta(minutes=10)
    nxt = waitlist.decline_offer(conn, offer['offer_id'], t)
    assert nxt['entry_id'] == b and nxt['patient_id'] == 3 and nxt['expires_at'] == t + timedelta(hours=2)
    st = statuses(conn)
    assert st[a] == 'active' and st[b] == 'offered'


def test_w10_expire_offers_reoffers(conn):
    appt = book_slot(conn, 4)
    a = waitlist.add_entry(conn, 1, 'PULM', 'return', D1, D2, 'urgent', now=NOW)
    b = waitlist.add_entry(conn, 3, 'PULM', 'return', D1, D2, 'routine', now=NOW)
    scheduling.cancel(conn, appt, NOW)
    new = waitlist.expire_offers(conn, NOW + timedelta(hours=2, minutes=1))
    assert len(new) == 1 and new[0]['entry_id'] == b
    st = statuses(conn)
    assert st[a] == 'active' and st[b] == 'offered'


def test_w11_open_offer_blocks_second_offer(conn):
    appt1 = book_slot(conn, 4, i=0)
    appt2 = book_slot(conn, 2, i=3)
    a = waitlist.add_entry(conn, 1, 'PULM', 'return', D1, D2, 'urgent', now=NOW)
    b = waitlist.add_entry(conn, 3, 'PULM', 'return', D1, D2, 'routine', now=NOW)
    assert scheduling.cancel(conn, appt1, NOW)['offer']['entry_id'] == a
    assert scheduling.cancel(conn, appt2, NOW)['offer']['entry_id'] == b


def test_w12_expire_old_entries(conn):
    old = waitlist.add_entry(conn, 1, 'PULM', 'return', D1, D2, now=NOW - timedelta(days=91))
    fresh = waitlist.add_entry(conn, 3, 'PULM', 'return', D1, D2, now=NOW - timedelta(days=10))
    assert waitlist.expire_old_entries(conn, NOW) == 1
    ids = [e['id'] for e in waitlist.list_entries(conn, 'PULM')]
    assert old not in ids and fresh in ids
