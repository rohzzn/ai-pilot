import logging
from concurrent.futures import ThreadPoolExecutor
from contextlib import closing
from datetime import date, datetime, timedelta, timezone
from threading import Barrier

import pytest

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


@pytest.mark.parametrize('shared_connection', [False, True])
@pytest.mark.parametrize('overbook, error', [(False, scheduling.SlotTaken), (True, scheduling.OverbookLimit)])
def test_concurrent_bookings_respect_capacity(conn, db_path, monkeypatch, shared_connection, overbook, error):
    ready = Barrier(2, timeout=5)
    monkeypatch.setattr(scheduling.eligibility, 'verify', lambda patient_id: ready.wait())

    def attempt(connection, patient_id):
        try:
            return scheduling.book(connection, patient_id, 3, _slot(), overbook=overbook)
        except error:
            return None

    def book(patient_id):
        if shared_connection:
            return attempt(conn, patient_id)
        with closing(db.connect(db_path)) as connection:
            return attempt(connection, patient_id)

    with ThreadPoolExecutor(max_workers=2) as pool:
        results = list(pool.map(book, (1, 2)))

    booked = db.appointments_for_provider_day(conn, 3, '2026-03-10')
    assert results.count(None) == 1
    assert [a.id for a in booked] == [result for result in results if result is not None]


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
    assert policies.late_cancellation_fee(START, START - timedelta(hours=25), 'return') == 0.0


def test_no_fee_when_cancelled_exactly_24h_before():
    assert policies.late_cancellation_fee(START, START - timedelta(hours=24), 'return') == 0.0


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


@pytest.mark.parametrize('fragment, patient_ids', [("o'b", [3]), ('%', []), ('_', [])])
def test_search_treats_fragment_as_literal_text(conn, fragment, patient_ids):
    hits = api.search_patients(conn, auth.User('s', 'scheduler'), fragment)
    assert [patient['id'] for patient in hits] == patient_ids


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


def test_booking_and_reminder_logs_omit_patient_data(conn, caplog):
    patient = db.get_patient(conn, 1)
    out = notifications.OutboxSender()
    with caplog.at_level(logging.DEBUG, logger='clinicsched'):
        appointment_id = scheduling.book(conn, patient.id, 1, _slot())
        notifications.send_reminder(conn, appointment_id, out)
        scheduling.cancel(conn, appointment_id, START - timedelta(hours=2))

    assert f'Booked appointment {appointment_id}' in caplog.text
    assert f'Sent reminder for appointment {appointment_id}' in caplog.text
    for data in (patient.first_name, patient.last_name, patient.mrn, patient.phone, patient.dob.isoformat(), out.sent[0][1]):
        assert data not in caplog.text


def test_load_json_config(tmp_path):
    p = tmp_path / 'c.json'
    p.write_text('{"sms_enabled": true}')
    cfg = config.load_config(str(p))
    assert cfg['sms_enabled'] is True and cfg['max_page_size'] == 500


def test_load_yaml_config(tmp_path):
    path = tmp_path / 'config.yaml'
    path.write_text('sms_enabled: true\n')
    assert config.load_config(str(path)) == {**config.DEFAULTS, 'sms_enabled': True}


def test_yaml_config_rejects_python_specific_tags(tmp_path):
    import yaml

    path = tmp_path / 'config.yaml'
    path.write_text('values: !!python/tuple [1, 2]\n')
    with pytest.raises(yaml.constructor.ConstructorError):
        config.load_config(str(path))
