import os
import sys
from datetime import date

import pytest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from clinicsched import db  # noqa: E402
from clinicsched.models import Clinic, Patient, Provider  # noqa: E402


@pytest.fixture
def conn(tmp_path):
    c = db.connect(str(tmp_path / 'test.db'))
    db.init_schema(c)
    db.add_clinic(c, Clinic('PULM', 'Pulmonary', 'America/New_York', 8, 17, 20))
    db.add_clinic(c, Clinic('URG', 'Urgent Care Liberty', 'America/New_York', 8, 20, 15, urgent=True))
    db.add_provider(c, Provider(1, 'Dr. Lin', 'PULM', max_overbook=2))
    db.add_provider(c, Provider(2, 'Dr. Shah', 'PULM', max_overbook=3))
    db.add_provider(c, Provider(3, 'Dr. Gomez', 'URG', max_overbook=1))
    db.add_patient(c, Patient(1, 'MRN0001001', 'Ava', 'Thompson', date(2019, 4, 2), '513-555-0101', 'en'))
    db.add_patient(c, Patient(2, 'MRN0001002', 'Mateo', 'Ramirez', date(2025, 12, 20), '513-555-0102', 'es'))
    db.add_patient(c, Patient(3, 'MRN0001003', 'Liam', "O'Brien", date(2012, 9, 30), '513-555-0103', 'en'))
    db.add_patient(c, Patient(4, 'MRN0001004', 'Mia', 'Nguyen', date(2016, 1, 15), '513-555-0104', 'en'))
    yield c
    c.close()


@pytest.fixture
def db_path(conn, tmp_path):
    return str(tmp_path / 'test.db')
