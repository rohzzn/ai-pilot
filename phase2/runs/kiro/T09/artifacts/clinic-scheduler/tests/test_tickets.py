"""Regression tests for tickets CS-101 to CS-110 (docs/open_tickets.md)."""
import logging
import threading
from datetime import date, datetime, timedelta, timezone

import pytest

from clinicsched import api, auth, availability, config, db, notifications, policies, scheduling
from clinicsched.models import Clinic, age_in_months, age_in_years
from clinicsched.timeutil import to_local

UTC = timezone.utc
PULM = Clinic('PULM', 'Pulmonary', 'America/New_York', 8, 17, 20)
URG = Clinic('URG', 'Urgent Care Liberty', 'America/New_York', 8, 20, 15, urgent=True)


# ---------------------------------------------------------------- CS-101 DST
@pytest.mark.parametrize('day', [date(2026, 3, 8), date(2026, 11, 1), date(2026, 3, 9)])
def test_cs101_urgent_care_hours_on_dst_days(day):
    s = availability.generate_slots(URG, 3, day)
    assert to_local(s[0].start_utc, URG.tz).strftime('%H:%M') == '08:00'
    assert to_local(s[-1].end_utc, URG.tz).strftime('%H:%M') == '20:00'
    assert len(s) == 48


def test_cs101_slots_are_utc_aware():
    s = availability.generate_slots(PULM, 1, date(2026, 3, 8))[0]
    assert s.start_utc == datetime(2026, 3, 8, 12, 0, tzinfo=UTC)


# ---------------------------------------------------------------- CS-102 concurrent double booking
def _race(db_path, calls):
    """Run each (patient_id, provider_id, start, overbook) booking on its own connection, all at once."""
    barrier = threading.Barrier(len(calls))
    results = [None] * len(calls)

    def run(i, args):
        c = db.connect(db_path)
        try:
            barrier.wait()
            results[i] = scheduling.book(c, args[0], args[1], args[2], overbook=args[3])
        except Exception as e:  # noqa: BLE001 - collected for the assertion
            results[i] = e
        finally:
            c.close()

    threads = [threading.Thread(target=run, args=(i, a)) for i, a in enumerate(calls)]
    for t in threads:
        t.start()
    for t in threads:
        t.join()
    return results


def test_cs102_concurrent_bookings_same_slot(conn, db_path):
    start = availability.generate_slots(URG, 3, date(2026, 3, 9))[0].start_utc
    results = _race(db_path, [(p, 3, start, False) for p in (1, 2, 3, 4)])
    assert sum(isinstance(r, int) for r in results) == 1
    assert all(isinstance(r, (int, scheduling.SlotTaken)) for r in results)
    booked = [a for a in db.appointments_for_provider_day(conn, 3, '2026-03-09') if not a.overbook]
    assert len(booked) == 1


def test_cs102_concurrent_overbooks_respect_limit(conn, db_path):
    start = availability.generate_slots(PULM, 2, date(2026, 3, 10))[0].start_utc
    results = _race(db_path, [(p, 2, start, True) for p in (1, 2, 3, 4)])
    assert sum(isinstance(r, int) for r in results) == 3  # Dr. Shah's limit
    assert sum(isinstance(r, scheduling.OverbookLimit) for r in results) == 1


def test_cs102_failed_booking_leaves_no_open_transaction(conn):
    s = availability.generate_slots(PULM, 1, date(2026, 3, 10))[0].start_utc
    scheduling.book(conn, 1, 1, s)
    with pytest.raises(scheduling.SlotTaken):
        scheduling.book(conn, 4, 1, s)
    assert not conn.in_transaction


# ---------------------------------------------------------------- CS-103 ages
def test_cs103_eleven_month_old():
    dob, on = date(2025, 4, 20), date(2026, 4, 5)
    assert age_in_months(dob, on) == 11
    assert age_in_years(dob, on) == 0


def test_cs103_month_birthday_counts():
    assert age_in_months(date(2025, 4, 20), date(2026, 4, 20)) == 12
    assert age_in_years(date(2025, 4, 20), date(2026, 4, 20)) == 1


def test_cs103_leap_day_birthday():
    assert age_in_years(date(2020, 2, 29), date(2021, 2, 28)) == 0
    assert age_in_years(date(2020, 2, 29), date(2021, 3, 1)) == 1


# ---------------------------------------------------------------- CS-104 cancellation fee
START = datetime(2026, 3, 10, 14, 0, tzinfo=UTC)


def test_cs104_exactly_24h_is_free():
    assert policies.late_cancellation_fee(START, START - timedelta(hours=24), 'return') == 0.0


def test_cs104_just_under_24h_is_charged():
    assert policies.late_cancellation_fee(START, START - timedelta(hours=23, minutes=59), 'return') == 25.0


def test_cs104_cancel_two_days_ahead_records_no_fee(conn):
    s = availability.generate_slots(PULM, 1, date(2026, 3, 10))[0].start_utc
    appt_id = scheduling.book(conn, 1, 1, s)
    assert scheduling.cancel(conn, appt_id, s - timedelta(days=2))['late_fee'] == 0.0
    assert db.get_appointment(conn, appt_id).late_fee == 0.0


# ---------------------------------------------------------------- CS-105 roles
def test_cs105_nonadmin_cannot_edit_settings(conn):
    with pytest.raises(auth.Forbidden):
        api.update_settings(conn, auth.User('n', 'nonadmin,scheduler'), {'x': 1})


def test_cs105_roles_are_exact_names():
    assert auth.has_role(auth.User('a', 'scheduler, admin'), 'admin')
    assert not auth.has_role(auth.User('r', 'readonly'), 'read')
    assert not auth.has_role(auth.User('x', ''), 'admin')


# ---------------------------------------------------------------- CS-107 overbook limit
def test_cs107_shah_gets_exactly_three_overbooks(conn):
    s = availability.generate_slots(PULM, 2, date(2026, 3, 10))[0].start_utc
    for p in (1, 2, 3):
        scheduling.book(conn, p, 2, s, overbook=True)
    with pytest.raises(scheduling.OverbookLimit):
        scheduling.book(conn, 4, 2, s, overbook=True)


# ---------------------------------------------------------------- CS-108 paging
def test_cs108_first_page_starts_with_first_record(conn):
    ids = [scheduling.book(conn, 1, 1, availability.generate_slots(PULM, 1, date(2026, 3, 10))[i].start_utc) for i in range(4)]
    user = auth.User('s', 'scheduler')
    assert [a['id'] for a in api.list_appointments(conn, user, 'PULM', page=1, page_size=2)['items']] == ids[:2]
    assert [a['id'] for a in api.list_appointments(conn, user, 'PULM', page=2, page_size=2)['items']] == ids[2:]
    assert api.list_appointments(conn, user, 'PULM', page=3, page_size=2)['items'] == []


# ---------------------------------------------------------------- CS-109 injection and logging
@pytest.mark.parametrize('q', ["' OR '1'='1", "%' OR 1=1 --", '%', '_'])
def test_cs109_search_is_not_injectable(conn, q):
    assert api.search_patients(conn, auth.User('s', 'scheduler'), q) == []


def test_cs109_search_apostrophe_name(conn):
    assert [h['id'] for h in api.search_patients(conn, auth.User('s', 'scheduler'), "O'Brien")] == [3]


def test_cs109_search_is_case_insensitive(conn):
    assert [h['id'] for h in api.search_patients(conn, auth.User('s', 'scheduler'), 'ramir')] == [2]


def test_cs109_logs_have_no_patient_identifiers(conn, caplog):
    caplog.set_level(logging.DEBUG, logger='clinicsched')
    s = availability.generate_slots(PULM, 1, date(2026, 3, 10))[0].start_utc
    appt_id = scheduling.book(conn, 1, 1, s)
    notifications.send_reminder(conn, appt_id, notifications.OutboxSender())
    scheduling.cancel(conn, appt_id, datetime(2026, 3, 1, tzinfo=UTC))
    text = caplog.text
    assert caplog.records
    for secret in ('MRN0001001', '513-555-0101', 'Ava', 'Thompson', '2019-04-02'):
        assert secret not in text


# ---------------------------------------------------------------- CS-110 YAML loading
def test_cs110_yaml_config_loads(tmp_path):
    p = tmp_path / 'c.yaml'
    p.write_text('sms_enabled: true\nreminder_hours_before: 48\n')
    cfg = config.load_config(str(p))
    assert cfg['sms_enabled'] is True and cfg['reminder_hours_before'] == 48


def test_cs110_yaml_config_rejects_python_objects(tmp_path):
    yaml = pytest.importorskip('yaml')
    p = tmp_path / 'evil.yaml'
    p.write_text('x: !!python/object/apply:os.getcwd []\n')
    with pytest.raises(yaml.YAMLError):
        config.load_config(str(p))
