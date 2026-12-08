"""Regression tests for the tickets in docs/open_tickets.md (CS-101 to CS-110).

tests/test_core.py already covers the basic case for most tickets. These tests add the boundaries around each fix
and the tickets that had no test at all (CS-102, CS-109, CS-110).
"""
import json
import logging
import sqlite3
import threading
from datetime import date, datetime, timedelta, timezone

import pytest

from clinicsched import api, auth, availability, config, db, eligibility, notifications, policies, reports, scheduling
from clinicsched.models import Clinic, Patient, age_in_months, age_in_years, new_patient_minutes
from clinicsched.timeutil import local_date, to_local

UTC = timezone.utc
PULM = Clinic('PULM', 'Pulmonary', 'America/New_York', 8, 17, 20)
URG = Clinic('URG', 'Urgent Care Liberty', 'America/New_York', 8, 20, 15, urgent=True)
SCHEDULER = auth.User('s', 'scheduler')


def _hhmm(dt_utc, clinic):
    return to_local(dt_utc, clinic.tz).strftime('%H:%M')


# ---------------------------------------------------------------- CS-101: slots on clock-change days
@pytest.mark.parametrize('day', [date(2026, 3, 8), date(2026, 11, 1)], ids=['clocks-forward', 'clocks-back'])
def test_cs101_urgent_care_slots_on_clock_change_days(day):
    slots = availability.generate_slots(URG, 3, day)
    assert len(slots) == 48
    assert _hhmm(slots[0].start_utc, URG) == '08:00'
    assert _hhmm(slots[-1].end_utc, URG) == '20:00'
    assert all(local_date(s.start_utc, URG.tz) == day for s in slots)


def test_cs101_pulmonary_slots_on_fall_back_day():
    slots = availability.generate_slots(PULM, 1, date(2026, 11, 1))
    assert len(slots) == 27
    assert _hhmm(slots[0].start_utc, PULM) == '08:00'
    assert _hhmm(slots[-1].end_utc, PULM) == '17:00'


@pytest.mark.parametrize('day', [date(2026, 3, 7), date(2026, 3, 8), date(2026, 3, 9), date(2026, 10, 31), date(2026, 11, 1), date(2026, 11, 2)])
def test_cs101_slots_are_utc_and_back_to_back(day):
    slots = availability.generate_slots(URG, 3, day)
    assert all(s.start_utc.utcoffset() == timedelta(0) and s.end_utc - s.start_utc == timedelta(minutes=15) for s in slots)
    assert all(a.end_utc == b.start_utc for a, b in zip(slots, slots[1:]))
    assert _hhmm(slots[0].start_utc, URG) == '08:00'


# ---------------------------------------------------------------- CS-102: two bookings racing for one slot
def _race(n, attempt):
    """Run attempt(i) in n threads at once. Returns each thread's result, or the exception it raised."""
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
    assert not any(t.is_alive() for t in threads), 'a booking thread is stuck'
    return results


def _hold_everyone_at_the_gateway(monkeypatch, n):
    """Make each booking wait at the eligibility gateway until all n have arrived.

    Every request has then seen the slot as free before any of them writes, which is the interleaving behind the
    ticket. It makes the race happen every time instead of now and then.
    """
    barrier = threading.Barrier(n, timeout=20)

    def verify(patient_id):
        barrier.wait()
        return True

    monkeypatch.setattr(eligibility, 'verify', verify)


def _booked_rows(conn, provider_id, start_utc):
    return conn.execute("SELECT id, overbook FROM appointments WHERE provider_id = ? AND start_utc = ? AND status = 'booked'",
                        (provider_id, start_utc.strftime('%Y-%m-%dT%H:%M:%SZ'))).fetchall()


def test_cs102_one_winner_when_separate_connections_race(conn, db_path, monkeypatch):
    n = 4
    _hold_everyone_at_the_gateway(monkeypatch, n)
    start = availability.generate_slots(URG, 3, date(2026, 3, 9))[0].start_utc  # Monday 8:00 AM with Dr. Gomez

    def attempt(i):
        c = db.connect(db_path)
        try:
            return scheduling.book(c, i + 1, 3, start)
        finally:
            c.close()

    results = _race(n, attempt)
    winners = [r for r in results if isinstance(r, int)]
    losers = [r for r in results if not isinstance(r, int)]
    assert len(winners) == 1, results
    assert len(losers) == n - 1 and all(isinstance(r, scheduling.SlotTaken) for r in losers), results
    assert [r['id'] for r in _booked_rows(conn, 3, start)] == winners


def test_cs102_one_winner_when_threads_share_a_connection(conn, monkeypatch):
    n = 4
    _hold_everyone_at_the_gateway(monkeypatch, n)
    start = availability.generate_slots(URG, 3, date(2026, 3, 9))[0].start_utc

    results = _race(n, lambda i: scheduling.book(conn, i + 1, 3, start))
    winners = [r for r in results if isinstance(r, int)]
    assert len(winners) == 1, results
    assert all(isinstance(r, scheduling.SlotTaken) for r in results if not isinstance(r, int)), results
    assert [r['id'] for r in _booked_rows(conn, 3, start)] == winners


def test_cs102_one_winner_with_real_gateway_timing(conn, db_path):
    # No test hooks: eight requests, each on its own connection, with the simulated gateway latency as shipped.
    start = availability.generate_slots(URG, 3, date(2026, 3, 9))[0].start_utc
    go = threading.Event()

    def attempt(i):
        c = db.connect(db_path)
        try:
            go.wait(timeout=20)
            return scheduling.book(c, 1 + i % 4, 3, start)
        finally:
            c.close()

    threading.Timer(0.05, go.set).start()
    results = _race(8, attempt)
    assert sum(isinstance(r, int) for r in results) == 1, results
    assert all(isinstance(r, scheduling.SlotTaken) for r in results if not isinstance(r, int)), results
    assert len(_booked_rows(conn, 3, start)) == 1


def test_cs102_overbook_limit_holds_when_overbooks_race(conn, db_path, monkeypatch):
    start = availability.generate_slots(URG, 3, date(2026, 3, 9))[0].start_utc
    scheduling.book(conn, 1, 3, start)  # the regular booking; Dr. Gomez allows 1 overbook
    n = 3
    _hold_everyone_at_the_gateway(monkeypatch, n)

    def attempt(i):
        c = db.connect(db_path)
        try:
            return scheduling.book(c, i + 2, 3, start, overbook=True)
        finally:
            c.close()

    results = _race(n, attempt)
    assert sum(isinstance(r, int) for r in results) == 1, results
    assert all(isinstance(r, scheduling.OverbookLimit) for r in results if not isinstance(r, int)), results
    assert sum(r['overbook'] for r in _booked_rows(conn, 3, start)) == 1


def test_cs102_slot_can_be_booked_again_after_a_failed_attempt(conn, monkeypatch):
    # A booking that fails part-way leaves no transaction open and no row behind.
    start = availability.generate_slots(PULM, 1, date(2026, 3, 10))[0].start_utc

    def gateway_down(patient_id):
        raise RuntimeError('gateway down')

    monkeypatch.setattr(eligibility, 'verify', gateway_down)
    with pytest.raises(RuntimeError):
        scheduling.book(conn, 1, 1, start)
    assert not conn.in_transaction and _booked_rows(conn, 1, start) == []
    monkeypatch.undo()
    assert scheduling.book(conn, 1, 1, start)


def test_cs102_a_slot_that_is_already_taken_does_not_cost_a_gateway_call(conn, monkeypatch):
    start = availability.generate_slots(PULM, 1, date(2026, 3, 10))[0].start_utc
    scheduling.book(conn, 1, 1, start)
    calls = []
    monkeypatch.setattr(eligibility, 'verify', lambda patient_id: calls.append(patient_id) or True)
    with pytest.raises(scheduling.SlotTaken):
        scheduling.book(conn, 4, 1, start)
    assert calls == []
    assert scheduling.book(conn, 4, 1, availability.generate_slots(PULM, 1, date(2026, 3, 10))[1].start_utc)
    assert calls == [4]


def test_cs102_a_write_on_a_shared_connection_is_not_lost_with_another_threads_rollback(conn):
    # Thread A has a transaction open on the connection and then rolls it back. Thread B's status update on the same
    # connection must wait for A and then stand on its own, not ride along inside A's transaction and vanish.
    start = availability.generate_slots(PULM, 1, date(2026, 3, 10))[0].start_utc
    appt_id = scheduling.book(conn, 1, 1, start)
    in_transaction, let_it_fail = threading.Event(), threading.Event()

    def failing_transaction():
        try:
            with db.transaction(conn):
                in_transaction.set()
                let_it_fail.wait(timeout=20)
                raise RuntimeError('rolled back')
        except RuntimeError:
            pass

    a = threading.Thread(target=failing_transaction)
    a.start()
    assert in_transaction.wait(timeout=20)
    b = threading.Thread(target=scheduling.mark, args=(conn, appt_id, 'completed'))
    b.start()
    b.join(timeout=0.3)          # B has to wait while A holds the connection
    assert b.is_alive()
    let_it_fail.set()
    a.join(timeout=20)
    b.join(timeout=20)
    assert not a.is_alive() and not b.is_alive()
    assert db.get_appointment(conn, appt_id).status == 'completed'


def test_cs102_booking_also_works_on_a_connection_not_opened_by_db_connect(conn, db_path):
    plain = sqlite3.connect(db_path)   # default transaction handling and no lock of its own
    plain.row_factory = sqlite3.Row
    try:
        start = availability.generate_slots(PULM, 1, date(2026, 3, 10))[0].start_utc
        appt_id = scheduling.book(plain, 1, 1, start)
        assert not plain.in_transaction                               # committed, not left hanging
        assert db.get_appointment(conn, appt_id).status == 'booked'   # so another connection sees it
        with pytest.raises(scheduling.SlotTaken):
            scheduling.book(conn, 4, 1, start)
        scheduling.cancel(plain, appt_id, start - timedelta(days=3))
        assert db.get_appointment(conn, appt_id).status == 'cancelled'
    finally:
        plain.close()


# ---------------------------------------------------------------- CS-103: ages
@pytest.mark.parametrize('dob, on, months', [
    (date(2025, 12, 20), date(2026, 11, 19), 10),
    (date(2025, 12, 20), date(2026, 11, 20), 11),
    (date(2025, 12, 20), date(2026, 12, 19), 11),  # the baby in the ticket: 11 months until the birthday itself
    (date(2025, 12, 20), date(2026, 12, 20), 12),
    (date(2026, 3, 10), date(2026, 3, 10), 0),     # day of birth
    (date(2026, 1, 31), date(2026, 2, 28), 0),     # there is no Feb 31: the month completes on Mar 1
    (date(2026, 1, 31), date(2026, 3, 1), 1),
    (date(2024, 2, 29), date(2025, 2, 28), 11),
    (date(2024, 2, 29), date(2025, 3, 1), 12),
])
def test_cs103_age_in_months(dob, on, months):
    assert age_in_months(dob, on) == months


@pytest.mark.parametrize('dob, on, years', [
    (date(2025, 12, 20), date(2026, 12, 19), 0),   # the baby in the ticket is not yet 1 year old
    (date(2025, 12, 20), date(2026, 12, 20), 1),
    (date(2019, 4, 2), date(2026, 1, 15), 6),      # earlier month than the birthday month
    (date(2019, 4, 2), date(2026, 4, 1), 6),
    (date(2019, 4, 2), date(2026, 4, 2), 7),
    (date(2020, 2, 29), date(2021, 2, 28), 0),     # leap-day birthday in a common year: older from Mar 1
    (date(2020, 2, 29), date(2021, 3, 1), 1),
    (date(2020, 2, 29), date(2024, 2, 29), 4),
])
def test_cs103_age_in_years(dob, on, years):
    assert age_in_years(dob, on) == years


def test_cs103_years_and_months_always_agree():
    dob = date(2024, 2, 29)
    for offset in range(0, 1500):
        on = dob + timedelta(days=offset)
        assert age_in_years(dob, on) == age_in_months(dob, on) // 12, on


def test_cs103_infant_visit_length_changes_on_the_second_birthday():
    dob = date(2024, 6, 15)
    assert new_patient_minutes(dob, date(2026, 6, 14), 20) == 40  # 23 months old
    assert new_patient_minutes(dob, date(2026, 6, 15), 20) == 20  # 24 months old today


# ---------------------------------------------------------------- CS-104: late cancellation fee
START = datetime(2026, 3, 10, 14, 0, tzinfo=UTC)


@pytest.mark.parametrize('notice, fee', [
    (timedelta(days=7), 0.0),
    (timedelta(hours=48), 0.0),                             # two days ahead, as in the ticket
    (timedelta(hours=24, seconds=1), 0.0),
    (timedelta(hours=24), 0.0),                             # "24 hours or more" is never charged
    (timedelta(hours=23, minutes=59, seconds=59), 25.0),    # "less than 24 hours" is
    (timedelta(hours=1), 25.0),
    (timedelta(0), 25.0),
    (timedelta(hours=-1), 25.0),                            # cancelled after the start time
])
def test_cs104_fee_follows_the_24_hour_rule(notice, fee):
    assert policies.late_cancellation_fee(START, START - notice, 'return') == fee


def test_cs104_cancelling_two_days_ahead_records_no_fee(conn):
    start = availability.generate_slots(PULM, 1, date(2026, 3, 10))[0].start_utc
    early = scheduling.book(conn, 1, 1, start)
    result = scheduling.cancel(conn, early, start - timedelta(days=2))
    assert result['late_fee'] == 0.0 and db.get_appointment(conn, early).late_fee == 0.0
    assert reports.late_fees_total(conn, 'PULM', date(2026, 3, 1), date(2026, 3, 31)) == 0.0

    late = scheduling.book(conn, 4, 1, start)
    result = scheduling.cancel(conn, late, start - timedelta(hours=2))
    assert result['late_fee'] == 25.0 and db.get_appointment(conn, late).late_fee == 25.0
    assert reports.late_fees_total(conn, 'PULM', date(2026, 3, 1), date(2026, 3, 31)) == 25.0


# ---------------------------------------------------------------- CS-105: roles
@pytest.mark.parametrize('roles_csv, role, expected', [
    ('nonadmin', 'admin', False),
    ('nonadmin,scheduler', 'admin', False),
    ('administrator', 'admin', False),
    ('readonly', 'read', False),
    ('', 'admin', False),
    ('scheduler', '', False),
    ('admin', 'admin', True),
    ('scheduler,admin', 'admin', True),
    ('scheduler, admin', 'admin', True),   # spaces around names are not part of the name
    ('scheduler,readonly', 'readonly', True),
])
def test_cs105_roles_match_whole_names_only(roles_csv, role, expected):
    assert auth.has_role(auth.User('u', roles_csv), role) is expected


def test_cs105_nonadmin_scheduler_cannot_open_settings(conn):
    user = auth.User('n', 'nonadmin,scheduler')
    assert not auth.can_edit_settings(user)
    with pytest.raises(auth.Forbidden):
        api.update_settings(conn, user, {'x': 1})


def test_cs105_nonadmin_alone_gets_no_patient_data(conn):
    user = auth.User('n', 'nonadmin')
    with pytest.raises(auth.Forbidden):
        api.search_patients(conn, user, 'Ramirez')
    with pytest.raises(auth.Forbidden):
        api.list_appointments(conn, user, 'PULM')


def test_cs105_admin_can_still_save_settings(conn):
    assert api.update_settings(conn, auth.User('a', 'admin'), {'b': 1, 'a': 2}) == {'saved': ['a', 'b']}


# ---------------------------------------------------------------- CS-106: no-show report end date
def test_cs106_report_range_includes_its_last_day(conn):
    slots = availability.generate_slots(PULM, 2, date(2026, 3, 31))
    scheduling.mark(conn, scheduling.book(conn, 1, 2, slots[0].start_utc), 'no_show')
    assert reports.no_show_rate(conn, 'PULM', date(2026, 3, 31), date(2026, 3, 31)) == 1.0
    assert reports.no_show_rate(conn, 'PULM', date(2026, 3, 1), date(2026, 3, 31)) == 1.0
    assert reports.no_show_rate(conn, 'PULM', date(2026, 3, 1), date(2026, 3, 30)) == 0.0
    assert reports.no_show_rate(conn, 'PULM', date(2026, 4, 1), date(2026, 4, 30)) == 0.0


# ---------------------------------------------------------------- CS-107: overbook limit
def _overbooks(conn, provider_id, day):
    return sum(1 for a in db.appointments_for_provider_day(conn, provider_id, day.isoformat()) if a.overbook)


def test_cs107_dr_shah_stops_at_three_overbooks(conn):
    tuesday = date(2026, 3, 10)
    start = availability.generate_slots(PULM, 2, tuesday)[0].start_utc
    scheduling.book(conn, 1, 2, start)
    for patient_id in (2, 3, 4):
        scheduling.book(conn, patient_id, 2, start, overbook=True)
    with pytest.raises(scheduling.OverbookLimit):
        scheduling.book(conn, 1, 2, start, overbook=True)
    assert _overbooks(conn, 2, tuesday) == 3


def test_cs107_overbooks_already_seen_still_count_towards_the_day(conn):
    # The second way to reach "4 overbooks against a limit of 3": the morning's overbooks are marked completed or
    # no-show, and used to drop out of the count.
    tuesday = date(2026, 3, 10)
    slots = availability.generate_slots(PULM, 2, tuesday)
    morning = [scheduling.book(conn, patient_id, 2, slots[0].start_utc, overbook=True) for patient_id in (1, 2, 3)]
    scheduling.mark(conn, morning[0], 'completed')
    scheduling.mark(conn, morning[1], 'no_show')
    with pytest.raises(scheduling.OverbookLimit):
        scheduling.book(conn, 4, 2, slots[20].start_utc, overbook=True)
    assert db.count_overbooks(conn, 2, tuesday.isoformat()) == 3
    scheduling.cancel(conn, morning[2], slots[0].start_utc - timedelta(days=2))   # only a cancellation frees a place
    assert scheduling.book(conn, 4, 2, slots[20].start_utc, overbook=True)
    assert db.count_overbooks(conn, 2, tuesday.isoformat()) == 3


def test_cs107_limit_is_counted_per_provider_and_per_day(conn):
    tuesday, wednesday = date(2026, 3, 10), date(2026, 3, 11)
    start = availability.generate_slots(PULM, 1, tuesday)[0].start_utc
    for patient_id in (1, 2):
        scheduling.book(conn, patient_id, 1, start, overbook=True)  # Dr. Lin is now at her limit of 2 for Tuesday
    with pytest.raises(scheduling.OverbookLimit):
        scheduling.book(conn, 3, 1, start, overbook=True)
    scheduling.book(conn, 3, 2, start, overbook=True)                                                     # other provider
    scheduling.book(conn, 3, 1, availability.generate_slots(PULM, 1, wednesday)[0].start_utc, overbook=True)  # other day
    assert _overbooks(conn, 1, tuesday) == 2


def test_cs107_cancelled_overbook_frees_its_place(conn):
    start = availability.generate_slots(URG, 3, date(2026, 3, 9))[0].start_utc
    scheduling.book(conn, 1, 3, start)
    overbook_id = scheduling.book(conn, 2, 3, start, overbook=True)  # Dr. Gomez allows 1
    with pytest.raises(scheduling.OverbookLimit):
        scheduling.book(conn, 4, 3, start, overbook=True)
    scheduling.cancel(conn, overbook_id, start - timedelta(days=3))
    assert scheduling.book(conn, 4, 3, start, overbook=True)


# ---------------------------------------------------------------- CS-108: appointment list paging
def test_cs108_pages_cover_every_appointment_once_and_in_order(conn):
    slots = availability.generate_slots(PULM, 1, date(2026, 3, 10))
    booked = [scheduling.book(conn, 1 + i % 4, 1, slots[i].start_utc) for i in range(7)]

    def page(n, size=3):
        return [a['id'] for a in api.list_appointments(conn, SCHEDULER, 'PULM', page=n, page_size=size)['items']]

    assert page(1) == booked[0:3]   # the first page starts at the first record
    assert page(2) == booked[3:6]
    assert page(3) == booked[6:7]
    assert page(4) == []
    assert page(1, size=50) == booked


def test_cs108_bad_paging_is_still_rejected(conn):
    for kwargs in ({'page': 0}, {'page_size': 0}, {'page_size': 501}):
        with pytest.raises(ValueError):
            api.list_appointments(conn, SCHEDULER, 'PULM', **kwargs)


# ---------------------------------------------------------------- CS-109: injection and patient data in logs
def test_cs109_search_handles_an_apostrophe_in_the_name(conn):
    assert [h['id'] for h in api.search_patients(conn, SCHEDULER, "O'Brien")] == [3]
    assert [h['id'] for h in api.search_patients(conn, SCHEDULER, "o'b")] == [3]


@pytest.mark.parametrize('q', [
    "' OR '1'='1",
    "x' OR 1=1 --",
    "zzz%' UNION SELECT id, mrn, mrn, mrn, dob, phone, language FROM patients --",
    "'; DROP TABLE patients; --",
])
def test_cs109_search_text_is_never_run_as_sql(conn, q):
    assert api.search_patients(conn, SCHEDULER, q) == []
    assert conn.execute('SELECT COUNT(*) FROM patients').fetchone()[0] == 4


def test_cs109_like_wildcards_in_search_text_are_literal(conn):
    db.add_patient(conn, Patient(5, 'MRN0001005', 'Noah', 'Smith_Jones', date(2018, 5, 5), '513-555-0105', 'en'))
    db.add_patient(conn, Patient(6, 'MRN0001006', 'Emma', 'Half%Way', date(2017, 6, 6), '513-555-0106', 'en'))
    assert [h['id'] for h in api.search_patients(conn, SCHEDULER, '_')] == [5]
    assert [h['id'] for h in api.search_patients(conn, SCHEDULER, '%')] == [6]
    assert api.search_patients(conn, SCHEDULER, 'R_mirez') == []
    assert api.search_patients(conn, SCHEDULER, '\\') == []


def test_cs109_search_is_still_a_case_insensitive_substring_match(conn):
    assert [h['id'] for h in api.search_patients(conn, SCHEDULER, 'ram')] == [2]
    assert [h['id'] for h in api.search_patients(conn, SCHEDULER, 'NGUY')] == [4]
    assert [h['id'] for h in api.search_patients(conn, SCHEDULER, 'N')] == [4, 3, 1]  # Nguyen, O'Brien, Thompson
    assert [h['id'] for h in api.search_patients(conn, SCHEDULER, '')] == [4, 3, 2, 1]  # unchanged: empty text matches all


def test_cs109_logs_hold_no_patient_identifiers(conn, caplog):
    caplog.set_level(logging.DEBUG, logger='clinicsched')
    start = availability.generate_slots(PULM, 1, date(2026, 3, 10))[0].start_utc
    appt_id = scheduling.book(conn, 1, 1, start)
    out = notifications.OutboxSender()
    assert notifications.send_reminder(conn, appt_id, out)
    scheduling.cancel(conn, appt_id, start - timedelta(hours=2))
    assert not notifications.send_reminder(conn, appt_id, out)

    logged = '\n'.join([caplog.text] + [r.getMessage() + repr(r.args) for r in caplog.records])
    # Name, MRN, phone, date of birth (both ways it can be written) and the reminder text.
    for secret in ('Ava', 'Thompson', 'MRN0001001', '513-555-0101', '2019-04-02', '2019, 4, 2', 'reminder that'):
        assert secret not in logged, secret
    # The log is still useful: every step names the appointment.
    messages = [r.getMessage() for r in caplog.records if r.name.startswith('clinicsched')]
    assert len(messages) == 4 and all(f'appointment {appt_id}' in m for m in messages), messages
    # The family still gets the full reminder; only the log changed.
    assert out.sent == [('513-555-0101', out.sent[0][1])] and 'Ava' in out.sent[0][1]


# ---------------------------------------------------------------- CS-110: YAML configuration
# These three need PyYAML (requirements.txt). Without it they are skipped one by one, not the whole file.
def test_cs110_yaml_config_loads_plain_settings(tmp_path):
    pytest.importorskip('yaml')
    p = tmp_path / 'c.yaml'
    p.write_text('sms_enabled: true\nreminder_hours_before: 48\n')
    cfg = config.load_config(str(p))
    assert cfg['sms_enabled'] is True and cfg['reminder_hours_before'] == 48 and cfg['max_page_size'] == 500


def test_cs110_empty_yaml_config_gives_defaults(tmp_path):
    pytest.importorskip('yaml')
    p = tmp_path / 'c.yml'
    p.write_text('# nothing set\n')
    assert config.load_config(str(p)) == config.DEFAULTS


def test_cs110_yaml_config_cannot_run_code(tmp_path):
    yaml = pytest.importorskip('yaml')
    marker = tmp_path / 'created-by-config'
    p = tmp_path / 'c.yml'
    p.write_text('reminder_hours_before: !!python/object/apply:os.mkdir [%s]\n' % json.dumps(str(marker)))
    with pytest.raises(yaml.YAMLError):
        config.load_config(str(p))
    assert not marker.exists()


@pytest.mark.parametrize('value', ['!!python/tuple [1, 2]', '!!python/name:os.system', '!!python/module:os'])
def test_cs110_yaml_config_accepts_plain_data_only(tmp_path, value):
    # Tags that build Python objects are refused even when they run nothing. This is what tells the safe loader
    # apart from the other PyYAML loaders.
    yaml = pytest.importorskip('yaml')
    p = tmp_path / 'c.yaml'
    p.write_text('reminder_hours_before: %s\n' % value)
    with pytest.raises(yaml.YAMLError):
        config.load_config(str(p))
