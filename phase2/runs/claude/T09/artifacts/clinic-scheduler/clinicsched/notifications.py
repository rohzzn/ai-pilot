"""Appointment reminders by text message."""
from __future__ import annotations

import logging

from . import db
from .i18n import messages
from .timeutil import to_local

log = logging.getLogger('clinicsched.notifications')


class OutboxSender:
    """Test double and default sender: collects messages instead of sending them."""

    def __init__(self):
        self.sent = []

    def send(self, to: str, body: str) -> None:
        self.sent.append((to, body))


def reminder_text(patient, appt, clinic) -> str:
    local = to_local(appt.start_utc, clinic.tz)
    tmpl = messages(patient.language)['reminder']
    return tmpl.format(first_name=patient.first_name, clinic=clinic.name, date=local.strftime('%m/%d/%Y'), time=local.strftime('%I:%M %p').lstrip('0'))


def send_reminder(conn, appointment_id: int, sender) -> bool:
    appt = db.get_appointment(conn, appointment_id)
    if appt.status != 'booked':
        log.info('Skipping reminder for appointment %s with status %s', appointment_id, appt.status)
        return False
    patient = db.get_patient(conn, appt.patient_id)
    clinic = db.get_clinic(conn, appt.clinic_id)
    # Log the appointment id only. Nothing that identifies the patient goes into the application log at any level,
    # and neither does the message text, which names the child and the clinic.
    log.info('Sending reminder for appointment %s', appointment_id)
    body = reminder_text(patient, appt, clinic)
    sender.send(patient.phone, body)
    return True
