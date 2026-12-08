"""Regression tests for the open tickets CS-101 to CS-110 (docs/open_tickets.md)."""
import logging
import os
import subprocess
import sys
import threading
import time
from datetime import date, datetime, timedelta, timezone

import pytest

from clinicsched import api, auth, availability, config, db, eligibility, notifications, policies, reports, scheduling
from clinicsched.models import Clinic, age_in_months, age_in_years, new_patient_minutes
from clinicsched.timeutil import iso, to_local

UTC = timezone.utc
PULM = Clinic('PULM', 'Pulmonary', 'America/New_York', 8, 17, 20)
URG = Clinic('URG', 'Urgent Care Liberty', 'America/New_York', 8, 20, 15, urgent=True)
LIN, SHAH, GOMEZ = 1, 2, 3
PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def _local(dt):
    return to_local(dt, 'America/New_York').strftime('%Y-%m-%d %H:%M')


def _booked_at(conn, provider_id, start):
    return conn.execute("SELECT COUNT(*) FROM appointments WHERE provider_id = ? AND start_utc = ? AND status = 'booked'",
                        (provider_id, iso(start))).fetchone()[0]


def _monday_8am():
    """Dr. Gomez's first urgent-care slot on Monday 9 March 2026."""
    return availability.generate_slots(URG, GOMEZ, date(2026, 3, 9))[0].start_utc


# ---------------------------------------------------------------- CS-101 slots an hour late on the DST change day
def test_urgent_care_slots_on_dst_start_sunday():
    slots = availability.generate_slots(URG, GOMEZ, date(2026, 3, 8))
    assert _local(slots[0].start_utc) == '2026-03-08 08:00'
    assert _local(slots[-1].end_utc) == '2026-03-08 20:00'
    assert len(slots) == 48


def test_slots_on_dst_end_sunday():
    slots = availability.generate_slots(PULM, LIN, date(2026, 11, 1))
    assert _local(slots[0].start_utc) == '2026-11-01 08:00'
    assert _local(slots[-1].end_utc) == '2026-11-01 17:00'
    assert len(slots) == 27


def test_reminder_for_first_slot_on_dst_start_day_says_8am(conn):
    appt_id = scheduling.book(conn, 1, GOMEZ, availability.generate_slots(URG, GOMEZ, date(2026, 3, 8))[0].start_utc)
    out = notifications.OutboxSender()
    notifications.send_reminder(conn, appt_id, out)
    assert '03/08/2026 at 8:00 AM' in out.sent[0][1]


# ---------------------------------------------------------------- CS-102 two families booked into one slot
def test_slot_taken_while_waiting_on_the_gateway_is_detected(conn, db_path, monkeypatch):
    # The original race: another request books the slot while this one waits on the eligibility gateway.
    start = _monday_8am()
    other = db.connect(db_path)

    def slow_gateway_meanwhile_another_family_books(patient_id):
        monkeypatch.setattr(eligibility, 'verify', lambda pid: True)
        scheduling.book(other, 4, GOMEZ, start)
        return True

    monkeypatch.setattr(eligibility, 'verify', slow_gateway_meanwhile_another_family_books)
    with pytest.raises(scheduling.SlotTaken):
        scheduling.book(conn, 1, GOMEZ, start)
    assert _booked_at(conn, GOMEZ, start) == 1
    other.close()


def _rush(n, book_one):
    """Run book_one(i) in n threads released at the same moment; return the sorted outcomes."""
    barrier, outcomes = threading.Barrier(n), []

    def run(i):
        try:
            barrier.wait()
            book_one(i)
            outcomes.append('booked')
        except (scheduling.SlotTaken, scheduling.OverbookLimit):
            outcomes.append('refused')
        except Exception as exc:  # e.g. 'database is locked' would show up here
            outcomes.append(repr(exc))

    threads = [threading.Thread(target=run, args=(i,)) for i in range(n)]
    for t in threads:
        t.start()
    for t in threads:
        t.join(timeout=60)
    return sorted(outcomes)


def test_monday_rush_on_separate_connections_books_the_slot_once(conn, db_path):
    start = _monday_8am()

    def front_desk(i):
        c = db.connect(db_path)
        try:
            scheduling.book(c, 1 + i % 4, GOMEZ, start)
        finally:
            c.close()

    assert _rush(8, front_desk) == ['booked'] + ['refused'] * 7
    assert _booked_at(conn, GOMEZ, start) == 1


_PROCESS_WORKER = r'''
import os, sys, time
from datetime import datetime
from clinicsched import db, scheduling
path, patient_id, start, go, ready = sys.argv[1:6]
conn = db.connect(path)
open(ready, 'w').close()
while not os.path.exists(go):
    time.sleep(0.001)
try:
    scheduling.book(conn, int(patient_id), 3, datetime.fromisoformat(start))
    print('booked')
except scheduling.SlotTaken:
    print('refused')
'''


def test_monday_rush_across_processes_books_the_slot_once(conn, db_path, tmp_path):
    # Separate web workers share no Python lock; only SQLite's write lock (BEGIN IMMEDIATE) keeps them apart.
    start, go = _monday_8am(), tmp_path / 'go'
    readies = [tmp_path / f'ready{i}' for i in range(4)]
    env = {**os.environ, 'PYTHONPATH': PROJECT_ROOT}
    procs = [subprocess.Popen([sys.executable, '-c', _PROCESS_WORKER, db_path, str(1 + i), start.isoformat(), str(go), str(r)],
                              cwd=PROJECT_ROOT, env=env, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
             for i, r in enumerate(readies)]
    deadline = time.monotonic() + 60
    while not all(r.exists() for r in readies) and time.monotonic() < deadline:
        time.sleep(0.01)
    go.touch()
    outputs = [p.communicate(timeout=60) for p in procs]
    assert sorted(out.strip() for out, _ in outputs) == ['booked', 'refused', 'refused', 'refused'], outputs
    assert _booked_at(conn, GOMEZ, start) == 1


def test_eligibility_gateway_is_not_called_while_holding_the_write_lock(conn, monkeypatch):
    seen = []
    monkeypatch.setattr(eligibility, 'verify', lambda pid: seen.append(conn.in_transaction) or True)
    scheduling.book(conn, 1, GOMEZ, _monday_8am())
    assert seen == [False]


def _phone(conn, patient_id):
    return db.get_patient(conn, patient_id).phone


def test_nested_transaction_failure_rolls_back_only_the_inner_block(conn):
    with db.transaction(conn):
        with db.transaction(conn):
            conn.execute("UPDATE patients SET phone = 'outer' WHERE id = 1")
            with pytest.raises(RuntimeError):
                with db.transaction(conn):
                    conn.execute("UPDATE patients SET phone = 'inner' WHERE id = 2")
                    raise RuntimeError('boom')
            assert _phone(conn, 2) == '513-555-0102'
        assert conn.in_transaction
    assert not conn.in_transaction
    assert (_phone(conn, 1), _phone(conn, 2)) == ('outer', '513-555-0102')


def test_outer_transaction_failure_rolls_back_everything(conn):
    with pytest.raises(RuntimeError):
        with db.transaction(conn):
            conn.execute("UPDATE patients SET phone = 'x' WHERE id = 1")
            with db.transaction(conn):
                conn.execute("UPDATE patients SET phone = 'y' WHERE id = 2")
            raise RuntimeError('boom')
    assert not conn.in_transaction
    assert (_phone(conn, 1), _phone(conn, 2)) == ('513-555-0101', '513-555-0102')


def test_failed_booking_leaves_no_open_transaction(conn):
    scheduling.book(conn, 1, GOMEZ, _monday_8am())
    with pytest.raises(scheduling.SlotTaken):
        scheduling.book(conn, 4, GOMEZ, _monday_8am())
    assert not conn.in_transaction


# ---------------------------------------------------------------- CS-103 an 11-month-old shown as 12 months / 1 year
def test_ticket_baby_is_11_months_and_not_yet_1_year():
    # Mateo (patient 2) was born on 20 December 2025.
    assert age_in_months(date(2025, 12, 20), date(2026, 12, 4)) == 11
    assert age_in_years(date(2025, 12, 20), date(2026, 12, 4)) == 0


def test_month_and_year_complete_on_the_birthday():
    assert age_in_months(date(2025, 12, 20), date(2026, 1, 19)) == 0
    assert age_in_months(date(2025, 12, 20), date(2026, 1, 20)) == 1
    assert age_in_months(date(2025, 12, 20), date(2026, 12, 20)) == 12
    assert age_in_years(date(2025, 12, 20), date(2026, 12, 20)) == 1


def test_age_when_the_birth_day_is_missing_from_the_month():
    # Born on the 31st or on 29 February: the month (year) completes on the 1st of the following month.
    assert age_in_months(date(2026, 1, 31), date(2026, 2, 28)) == 0
    assert age_in_months(date(2026, 1, 31), date(2026, 3, 1)) == 1
    assert age_in_years(date(2024, 2, 29), date(2025, 2, 28)) == 0
    assert age_in_years(date(2024, 2, 29), date(2025, 3, 1)) == 1


def test_infant_new_visit_length_switches_at_24_full_months():
    dob = date(2024, 12, 20)
    assert new_patient_minutes(dob, date(2026, 12, 19)) == 40
    assert new_patient_minutes(dob, date(2026, 12, 20)) == 20


# ---------------------------------------------------------------- CS-104 late fees charged two days ahead
START = datetime(2026, 3, 10, 14, 0, tzinfo=UTC)


def test_no_fee_exactly_24h_before():
    assert policies.late_cancellation_fee(START, START - timedelta(hours=24), 'return') == 0.0


def test_fee_just_under_24h_before():
    assert policies.late_cancellation_fee(START, START - timedelta(hours=23, minutes=59), 'return') == 25.0


def test_cancelling_two_days_ahead_records_no_fee(conn):
    slot = availability.generate_slots(PULM, LIN, date(2026, 3, 10))[0].start_utc
    appt_id = scheduling.book(conn, 1, LIN, slot)
    assert scheduling.cancel(conn, appt_id, slot - timedelta(days=2))['late_fee'] == 0.0
    assert db.get_appointment(conn, appt_id).late_fee == 0.0
    assert reports.late_fees_total(conn, 'PULM', date(2026, 3, 1), date(2026, 3, 31)) == 0.0


def test_late_family_cancellation_records_the_fee(conn):
    slot = availability.generate_slots(PULM, LIN, date(2026, 3, 10))[0].start_utc
    appt_id = scheduling.book(conn, 1, LIN, slot)
    assert scheduling.cancel(conn, appt_id, slot - timedelta(hours=2))['late_fee'] == 25.0
    assert reports.late_fees_total(conn, 'PULM', date(2026, 3, 1), date(2026, 3, 31)) == 25.0


# ---------------------------------------------------------------- CS-105 scheduler opened the admin settings page
@pytest.mark.parametrize('roles', ['nonadmin,scheduler', 'scheduler,readonly', 'superadmin', 'admin_trainee', ''])
def test_non_admins_cannot_edit_settings(conn, roles):
    with pytest.raises(auth.Forbidden):
        api.update_settings(conn, auth.User('u', roles), {'x': 1})


@pytest.mark.parametrize('roles', ['admin', 'scheduler,admin', 'readonly, admin '])
def test_admins_can_edit_settings(conn, roles):
    assert api.update_settings(conn, auth.User('a', roles), {'x': 1}) == {'saved': ['x']}


def test_role_names_match_exactly():
    assert not auth.has_role(auth.User('r', 'readonly'), 'read')
    assert not auth.has_role(auth.User('t', 'scheduler_trainee'), 'scheduler')
    assert auth.has_role(auth.User('s', 'readonly,scheduler'), 'scheduler')


# ---------------------------------------------------------------- CS-106 March no-show report missing March 31
def test_no_show_report_includes_its_last_day(conn):
    appt_id = scheduling.book(conn, 1, SHAH, availability.generate_slots(PULM, SHAH, date(2026, 3, 31))[0].start_utc)
    scheduling.mark(conn, appt_id, 'no_show')
    assert reports.no_show_rate(conn, 'PULM', date(2026, 3, 1), date(2026, 3, 31)) == 1.0
    assert reports.no_show_rate(conn, 'PULM', date(2026, 3, 31), date(2026, 3, 31)) == 1.0
    assert reports.no_show_rate(conn, 'PULM', date(2026, 3, 1), date(2026, 3, 30)) == 0.0


# ---------------------------------------------------------------- CS-107 4 overbooks with a limit of 3
def _dr_shah_tuesday_overbooks(conn, n):
    slots = availability.generate_slots(PULM, SHAH, date(2026, 3, 10))  # Tuesday
    return slots, [scheduling.book(conn, 1 + i % 4, SHAH, slots[i].start_utc, overbook=True) for i in range(n)]


def test_dr_shah_cannot_get_a_fourth_overbook(conn):
    slots, _ = _dr_shah_tuesday_overbooks(conn, 3)
    with pytest.raises(scheduling.OverbookLimit):
        scheduling.book(conn, 1, SHAH, slots[5].start_utc, overbook=True)


def test_overbooks_already_seen_still_count_toward_the_daily_limit(conn):
    slots, ids = _dr_shah_tuesday_overbooks(conn, 3)
    scheduling.mark(conn, ids[0], 'completed')
    scheduling.mark(conn, ids[1], 'no_show')
    with pytest.raises(scheduling.OverbookLimit):
        scheduling.book(conn, 1, SHAH, slots[5].start_utc, overbook=True)


def test_cancelled_overbook_frees_its_place(conn):
    slots, ids = _dr_shah_tuesday_overbooks(conn, 3)
    scheduling.cancel(conn, ids[0], datetime(2026, 3, 1, tzinfo=UTC))
    assert scheduling.book(conn, 1, SHAH, slots[5].start_utc, overbook=True)


def test_concurrent_overbooks_respect_the_limit(conn, db_path):
    slots = availability.generate_slots(URG, GOMEZ, date(2026, 3, 9))  # Dr. Gomez allows 1 overbook

    def overbook(i):
        c = db.connect(db_path)
        try:
            scheduling.book(c, 1 + i % 4, GOMEZ, slots[i].start_utc, overbook=True)
        finally:
            c.close()

    assert _rush(6, overbook) == ['booked'] + ['refused'] * 5


# ---------------------------------------------------------------- CS-108 appointment list API skips records
def test_pages_cover_every_appointment_once_in_order(conn):
    slots = availability.generate_slots(PULM, LIN, date(2026, 3, 10))
    ids = [scheduling.book(conn, 1 + i % 4, LIN, slots[i].start_utc) for i in range(7)]
    user = auth.User('s', 'scheduler')
    pages = [[a['id'] for a in api.list_appointments(conn, user, 'PULM', page=p, page_size=3)['items']] for p in (1, 2, 3, 4)]
    assert pages == [ids[0:3], ids[3:6], ids[6:7], []]


# ---------------------------------------------------------------- CS-109 patient data in logs, SQL injection
@pytest.mark.parametrize('q', ["' OR '1'='1", "x' OR 1=1 --", "%' UNION SELECT * FROM patients --", '%', '_'])
def test_search_input_is_never_sql(conn, q):
    assert api.search_patients(conn, auth.User('s', 'scheduler'), q) == []


def test_search_handles_apostrophes(conn):
    assert [h['id'] for h in api.search_patients(conn, auth.User('s', 'scheduler'), "O'Brien")] == [3]


def test_search_is_a_case_insensitive_substring_match(conn):
    assert [h['id'] for h in api.search_patients(conn, auth.User('s', 'scheduler'), 'rami')] == [2]


def test_logs_carry_no_patient_identifiers(conn, caplog):
    caplog.set_level(logging.DEBUG, logger='clinicsched')
    appt_id = scheduling.book(conn, 1, LIN, availability.generate_slots(PULM, LIN, date(2026, 3, 10))[0].start_utc)
    notifications.send_reminder(conn, appt_id, notifications.OutboxSender())
    scheduling.cancel(conn, appt_id, datetime(2026, 3, 1, tzinfo=UTC))
    logged = '\n'.join(r.getMessage() for r in caplog.records)
    assert f'appointment {appt_id}' in logged  # events are still traceable by appointment id
    for identifier in ('Ava', 'Thompson', 'MRN0001001', '513-555-0101', '2019-04-02', 'Dr. Lin'):
        assert identifier not in logged


def test_yaml_config_cannot_construct_python_objects(tmp_path):
    yaml = pytest.importorskip('yaml')
    p = tmp_path / 'c.yaml'
    p.write_text('sms_enabled: true\npayload: !!python/object/apply:builtins.sum [[1, 2]]\n')
    with pytest.raises(yaml.YAMLError):
        config.load_config(str(p))


def test_plain_yaml_config_still_loads(tmp_path):
    pytest.importorskip('yaml')
    p = tmp_path / 'c.yml'
    p.write_text('sms_enabled: true\nreminder_hours_before: 48\n')
    cfg = config.load_config(str(p))
    assert cfg['sms_enabled'] is True and cfg['reminder_hours_before'] == 48 and cfg['max_page_size'] == 500
