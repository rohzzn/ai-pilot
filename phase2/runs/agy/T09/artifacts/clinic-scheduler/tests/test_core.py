from concurrent.futures import ThreadPoolExecutor
from datetime import date, datetime, timedelta, timezone
import logging
import threading

import pytest
import yaml

from clinicsched import api, auth, availability, config, db, notifications, policies, reports, scheduling
from clinicsched.models import Clinic, age_in_months, age_in_years, new_patient_minutes
from clinicsched.timeutil import to_local

UTC = timezone.utc
PULM = Clinic('PULM', 'Pulmonary', 'America/New_York', 8, 17, 20)


# ---------------------------------------------------------------- models
def test_full_name(conn):
    assert db.get_patient(conn, 1).full_name == 'Ava Thompson'


def test_age_on_birthday():
    assert age_in_years(date(2020, 6, 15), date(2026, 6, 15)) == 6


def test_age_before_birthday():
    assert age_in_years(date(2020, 6, 15), date(2026, 6, 14)) == 5


def test_infant_months_before_month_day():
    assert age_in_months(date(2025, 12, 20), date(2026, 12, 14)) == 11


def test_new_patient_minutes_infant():
    assert new_patient_minutes(date(2025, 1, 10), date(2026, 6, 1)) == 40


def test_new_patient_minutes_school_age():
    assert new_patient_minutes(date(2015, 1, 10), date(2026, 6, 1), 20) == 20


# ---------------------------------------------------------------- availability
def test_slot_count_regular_day():
    assert len(availability.generate_slots(PULM, 1, date(2026, 3, 10))) == 27


def test_first_slot_local_time_regular_day():
    s = availability.generate_slots(PULM, 1, date(2026, 3, 10))
    assert to_local(s[0].start_utc, PULM.tz).strftime('%H:%M') == '08:00'


def test_slots_on_dst_start_day():
    s = availability.generate_slots(PULM, 1, date(2026, 3, 8))
    assert to_local(s[0].start_utc, PULM.tz).strftime('%H:%M') == '08:00'
    assert to_local(s[-1].end_utc, PULM.tz).strftime('%H:%M') == '17:00'


def test_holiday_has_no_slots():
    assert availability.generate_slots(PULM, 1, date(2026, 12, 25)) == []


def test_open_slots_excludes_booked(conn):
    slots = availability.open_slots(conn, PULM, 1, date(2026, 3, 10))
    scheduling.book(conn, 1, 1, slots[0].start_utc)
    after = availability.open_slots(conn, PULM, 1, date(2026, 3, 10))
    assert len(after) == len(slots) - 1


# ---------------------------------------------------------------- scheduling
def _slot(day=date(2026, 3, 10), i=0):
    return availability.generate_slots(PULM, 1, day)[i].start_utc


def test_book_and_fetch(conn):
    appt_id = scheduling.book(conn, 1, 1, _slot())
    a = db.get_appointment(conn, appt_id)
    assert a.status == 'booked' and a.patient_id == 1 and a.local_date == '2026-03-10'


def test_double_booking_rejected_sequential(conn):
    scheduling.book(conn, 1, 1, _slot())
    with pytest.raises(scheduling.SlotTaken):
        scheduling.book(conn, 4, 1, _slot())


def test_new_patient_infant_gets_40_minutes(conn):
    appt_id = scheduling.book(conn, 2, 1, _slot(), visit_type='new')
    a = db.get_appointment(conn, appt_id)
    assert (a.end_utc - a.start_utc) == timedelta(minutes=40)


def test_overbook_limit_enforced(conn):
    s = _slot()
    scheduling.book(conn, 1, 1, s)
    scheduling.book(conn, 3, 1, s, overbook=True)
    scheduling.book(conn, 4, 1, s, overbook=True)
    with pytest.raises(scheduling.OverbookLimit):
        scheduling.book(conn, 2, 1, s, overbook=True)


def test_cancel_sets_status(conn):
    appt_id = scheduling.book(conn, 1, 1, _slot())
    scheduling.cancel(conn, appt_id, datetime(2026, 3, 1, tzinfo=UTC))
    assert db.get_appointment(conn, appt_id).status == 'cancelled'


# ---------------------------------------------------------------- cancellation policy (docs/cancellation_policy.md)
START = datetime(2026, 3, 10, 14, 0, tzinfo=UTC)


def test_no_fee_when_cancelled_25h_before():
    # Per docs/cancellation_policy.md, cancelling 24 hours or more ahead never incurs a fee.
    assert policies.late_cancellation_fee(START, START - timedelta(hours=25), 'return') == 0.0


def test_no_fee_at_exact_24h_boundary():
    assert policies.late_cancellation_fee(START, START - timedelta(hours=24), 'return') == 0.0


def test_fee_just_under_24h_boundary():
    assert policies.late_cancellation_fee(START, START - timedelta(hours=23, minutes=59), 'return') == 25.0


def test_no_fee_when_cancelled_48h_before():
    assert policies.late_cancellation_fee(START, START - timedelta(hours=48), 'return') == 0.0


def test_fee_when_cancelled_2h_before():
    assert policies.late_cancellation_fee(START, START - timedelta(hours=2), 'return') == 25.0


def test_no_fee_for_urgent_visits():
    assert policies.late_cancellation_fee(START, START - timedelta(hours=2), 'urgent') == 0.0


def test_no_fee_when_clinic_cancels():
    assert policies.late_cancellation_fee(START, START - timedelta(hours=2), 'return', cancelled_by='clinic') == 0.0


# ---------------------------------------------------------------- auth
def test_admin_is_admin():
    assert auth.has_role(auth.User('a', 'admin'), 'admin')


def test_scheduler_is_not_admin():
    assert not auth.has_role(auth.User('s', 'scheduler,readonly'), 'admin')


def test_nonadmin_is_not_admin():
    assert not auth.has_role(auth.User('n', 'nonadmin,scheduler'), 'admin')


def test_require_role_raises():
    with pytest.raises(auth.Forbidden):
        auth.require_role(auth.User('r', 'readonly'), 'scheduler')


# ---------------------------------------------------------------- reports
def _seed_report(conn):
    days = [date(2026, 3, 1), date(2026, 3, 15), date(2026, 3, 31)]
    ids = []
    for d in days:
        s = availability.generate_slots(PULM, 2, d)
        ids.append(scheduling.book(conn, 1, 2, s[0].start_utc))
        ids.append(scheduling.book(conn, 4, 2, s[1].start_utc))
    for i, appt_id in enumerate(ids):
        scheduling.mark(conn, appt_id, 'no_show' if i % 2 == 0 else 'completed')
    return ids


def test_no_show_rate_basic(conn):
    _seed_report(conn)
    assert reports.no_show_rate(conn, 'PULM', date(2026, 3, 1), date(2026, 3, 16)) == 0.5


def test_no_show_rate_inclusive_end(conn):
    ids = _seed_report(conn)
    scheduling.mark(conn, ids[-1], 'no_show')
    assert reports.no_show_rate(conn, 'PULM', date(2026, 3, 1), date(2026, 3, 31)) == round(4 / 6, 4)


def test_late_fees_total(conn):
    appt_id = scheduling.book(conn, 1, 1, _slot())
    db.update_cancellation(conn, appt_id, '2026-03-10T13:00:00Z', 'family', 25.0)
    assert reports.late_fees_total(conn, 'PULM', date(2026, 3, 1), date(2026, 3, 31)) == 25.0


# ---------------------------------------------------------------- api
def test_list_requires_role(conn):
    with pytest.raises(auth.Forbidden):
        api.list_appointments(conn, auth.User('p', 'provider'), 'PULM')


def test_pagination_returns_every_record(conn):
    for i in range(7):
        scheduling.book(conn, 1 + i % 4, 1, _slot(i=i))
    user = auth.User('s', 'scheduler')
    seen = []
    for page in (1, 2, 3):
        seen += [a['id'] for a in api.list_appointments(conn, user, 'PULM', page=page, page_size=3)['items']]
    assert sorted(seen) == sorted(set(seen)) and len(seen) == 7


def test_search_patients_by_last_name(conn):
    hits = api.search_patients(conn, auth.User('s', 'scheduler'), 'Ramirez')
    assert [h['id'] for h in hits] == [2]


def test_settings_admin_only(conn):
    with pytest.raises(auth.Forbidden):
        api.update_settings(conn, auth.User('s', 'scheduler'), {'x': 1})


# ---------------------------------------------------------------- notifications and config
def test_reminder_sent(conn):
    appt_id = scheduling.book(conn, 1, 1, _slot())
    out = notifications.OutboxSender()
    assert notifications.send_reminder(conn, appt_id, out)
    assert out.sent and out.sent[0][0] == '513-555-0101' and 'Ava' in out.sent[0][1]


def test_no_reminder_for_cancelled(conn):
    appt_id = scheduling.book(conn, 1, 1, _slot())
    scheduling.cancel(conn, appt_id, datetime(2026, 3, 1, tzinfo=UTC))
    assert not notifications.send_reminder(conn, appt_id, notifications.OutboxSender())


def test_reminder_text_spanish(conn):
    appt_id = scheduling.book(conn, 2, 1, _slot())
    out = notifications.OutboxSender()
    notifications.send_reminder(conn, appt_id, out)
    assert 'cita' in out.sent[0][1]


def test_load_json_config(tmp_path):
    p = tmp_path / 'c.json'
    p.write_text('{"sms_enabled": true}')
    cfg = config.load_config(str(p))
    assert cfg['sms_enabled'] is True and cfg['max_page_size'] == 500


# ---------------------------------------------------------------- regression tests (CS-101..CS-110)
def test_slots_on_dst_fall_back_day():
    urg = Clinic('URG', 'Urgent Care Liberty', 'America/New_York', 8, 20, 15, urgent=True)
    s = availability.generate_slots(urg, 3, date(2026, 11, 1))
    assert len(s) == 48
    assert to_local(s[0].start_utc, urg.tz).strftime('%H:%M') == '08:00'
    assert to_local(s[-1].end_utc, urg.tz).strftime('%H:%M') == '20:00'


def test_age_11_month_old_baby_ticket_cs103():
    dob = date(2025, 12, 20)
    on = date(2026, 12, 14)
    assert age_in_months(dob, on) == 11
    assert age_in_years(dob, on) == 0
    assert age_in_months(dob, date(2026, 12, 20)) == 12
    assert age_in_years(dob, date(2026, 12, 20)) == 1


def test_concurrent_booking_separate_connections_no_double_book(db_path):
    urg = Clinic('URG', 'Urgent Care Liberty', 'America/New_York', 8, 20, 15, urgent=True)
    slot_start = availability.generate_slots(urg, 3, date(2026, 3, 9))[0].start_utc
    n_threads = 8
    barrier = threading.Barrier(n_threads)

    def attempt(i):
        c = db.connect(db_path)
        try:
            barrier.wait()
            return scheduling.book(c, 1 + (i % 4), 3, slot_start)
        except scheduling.SlotTaken:
            return None
        finally:
            c.close()

    with ThreadPoolExecutor(max_workers=n_threads) as pool:
        results = list(pool.map(attempt, range(n_threads)))

    booked_ids = [r for r in results if r is not None]
    assert len(booked_ids) == 1

    verify_conn = db.connect(db_path)
    try:
        rows = db.appointments_for_provider_day(verify_conn, 3, '2026-03-09')
        assert len(rows) == 1
    finally:
        verify_conn.close()


def test_concurrent_booking_shared_connection_no_double_book(conn):
    slot_start = _slot()
    n_threads = 6
    barrier = threading.Barrier(n_threads)

    def attempt(i):
        barrier.wait()
        try:
            return scheduling.book(conn, 1 + (i % 4), 1, slot_start)
        except scheduling.SlotTaken:
            return None

    with ThreadPoolExecutor(max_workers=n_threads) as pool:
        results = list(pool.map(attempt, range(n_threads)))

    assert len([r for r in results if r is not None]) == 1


def test_concurrent_overlapping_variable_duration_slots(db_path):
    slots = availability.generate_slots(PULM, 1, date(2026, 3, 10))
    barrier = threading.Barrier(2)

    def book_infant_40min():
        c = db.connect(db_path)
        try:
            barrier.wait()
            return scheduling.book(c, 2, 1, slots[0].start_utc, visit_type='new')
        except scheduling.SlotTaken:
            return None
        finally:
            c.close()

    def book_adjacent_20min():
        c = db.connect(db_path)
        try:
            barrier.wait()
            return scheduling.book(c, 1, 1, slots[1].start_utc, visit_type='return')
        except scheduling.SlotTaken:
            return None
        finally:
            c.close()

    with ThreadPoolExecutor(max_workers=2) as pool:
        f1 = pool.submit(book_infant_40min)
        f2 = pool.submit(book_adjacent_20min)
        results = [f1.result(), f2.result()]

    assert len([r for r in results if r is not None]) == 1


def test_concurrent_overbook_limit_enforced(db_path):
    slot_start = _slot()
    init_conn = db.connect(db_path)
    try:
        scheduling.book(init_conn, 1, 2, slot_start)  # Dr. Shah has max_overbook=3
    finally:
        init_conn.close()

    n_threads = 6
    barrier = threading.Barrier(n_threads)

    def attempt(i):
        c = db.connect(db_path)
        try:
            barrier.wait()
            return scheduling.book(c, 1 + (i % 4), 2, slot_start, overbook=True)
        except scheduling.OverbookLimit:
            return None
        finally:
            c.close()

    with ThreadPoolExecutor(max_workers=n_threads) as pool:
        results = list(pool.map(attempt, range(n_threads)))

    assert len([r for r in results if r is not None]) == 3


def test_nonadmin_settings_forbidden(conn):
    with pytest.raises(auth.Forbidden):
        api.update_settings(conn, auth.User('n', 'nonadmin,scheduler'), {'sms_enabled': True})
    assert auth.has_role(auth.User('s', 'scheduler, readonly'), 'readonly')
    assert not auth.has_role(auth.User('s', ''), '')


def test_search_patients_sql_injection_and_apostrophe(conn):
    user = auth.User('s', 'scheduler')
    assert [h['id'] for h in api.search_patients(conn, user, "O'Brien")] == [3]
    assert api.search_patients(conn, user, "' OR '1'='1") == []
    assert api.search_patients(conn, user, "'; DROP TABLE patients; --") == []
    assert api.search_patients(conn, user, '%') == []
    # Table still intact
    assert db.get_patient(conn, 1).mrn == 'MRN0001001'


def test_no_phi_in_booking_and_reminder_logs(conn, caplog):
    with caplog.at_level(logging.DEBUG, logger='clinicsched'):
        appt_id = scheduling.book(conn, 1, 1, _slot())
        notifications.send_reminder(conn, appt_id, notifications.OutboxSender())

    combined = '\n'.join(r.getMessage() for r in caplog.records)
    for phi in ('Ava', 'Thompson', 'MRN0001001', '513-555-0101', '2019-04-02'):
        assert phi not in combined


def test_load_yaml_config_safe(tmp_path):
    good = tmp_path / 'good.yaml'
    good.write_text('sms_enabled: true\nreminder_hours_before: 12\n')
    cfg = config.load_config(str(good))
    assert cfg['sms_enabled'] is True and cfg['reminder_hours_before'] == 12

    evil = tmp_path / 'evil.yml'
    evil.write_text('pwn: !!python/object/apply:os.system ["echo pwned"]\n')
    with pytest.raises(yaml.YAMLError):
        config.load_config(str(evil))
