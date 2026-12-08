import pytest

from clinicsched import rules

IDS = sorted(rules.CLINIC_MODULES)


@pytest.mark.parametrize('cid', IDS)
def test_rules_load(cid):
    m = rules.load(cid)
    assert m.CLINIC_ID == cid and m.VISIT_TYPES


@pytest.mark.parametrize('cid', IDS)
def test_durations_positive(cid):
    m = rules.load(cid)
    for vt in m.VISIT_TYPES:
        for age in (1, 18, 60, 200):
            assert m.duration_for(vt, age) >= m.VISIT_TYPES[vt]['minutes']


@pytest.mark.parametrize('cid', IDS)
def test_unknown_visit_type_not_allowed(cid):
    assert not rules.load(cid).allowed('no_such_visit', 24)


@pytest.mark.parametrize('cid', IDS)
def test_intake_question_ids_unique(cid):
    ids = [q['id'] for q in rules.load(cid).INTAKE_QUESTIONS]
    assert len(ids) == len(set(ids))
