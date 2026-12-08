#!/usr/bin/env python3
"""Print a short clinical summary from a FHIR R4 patient bundle.

Shows active conditions, active medications, allergies, and the most recent
body weight and height. Standard library only.

Usage: python3 fhir_summary.py [path/to/bundle.json]
"""

import json
import sys
from datetime import datetime, timezone

DEFAULT_PATH = "synthetic_patient_fhir.json"

LOINC = "http://loinc.org"
BODY_WEIGHT = "29463-7"
BODY_HEIGHT = "8302-2"

# Records with these verification statuses are mistakes or ruled out.
INVALID_VERIFICATION = {"entered-in-error", "refuted"}
# Observation statuses that represent a usable result.
VALID_OBSERVATION_STATUS = {"final", "amended", "corrected"}


def concept_text(concept):
    """Human-readable label for a CodeableConcept."""
    if not concept:
        return "(unspecified)"
    if concept.get("text"):
        return concept["text"]
    for coding in concept.get("coding", []):
        if coding.get("display"):
            return coding["display"]
    for coding in concept.get("coding", []):
        if coding.get("code"):
            return coding["code"]
    return "(unspecified)"


def concept_codes(concept):
    """Set of code values in a CodeableConcept (e.g. a clinicalStatus)."""
    return {c.get("code") for c in (concept or {}).get("coding", [])}


def has_code(concept, system, code):
    return any(
        c.get("system") == system and c.get("code") == code
        for c in (concept or {}).get("coding", [])
    )


def parse_when(value):
    """Parse a FHIR date/dateTime into an aware datetime, or None.

    FHIR allows partial dates (YYYY, YYYY-MM) and a 'Z' suffix, and the
    timestamps in one bundle can carry different UTC offsets, so values are
    parsed rather than compared as strings.
    """
    if not value:
        return None
    text = value.strip().replace("Z", "+00:00")
    if len(text) == 4:
        text += "-01-01"
    elif len(text) == 7:
        text += "-01"
    try:
        parsed = datetime.fromisoformat(text)
    except ValueError:
        return None
    if parsed.tzinfo is None:
        parsed = parsed.replace(tzinfo=timezone.utc)
    return parsed


def day(value):
    """Calendar date as recorded (first 10 characters of a FHIR dateTime)."""
    return value[:10] if value else "unknown date"


def observation_when(obs):
    return (
        obs.get("effectiveDateTime")
        or obs.get("effectiveInstant")
        or (obs.get("effectivePeriod") or {}).get("start")
        or obs.get("issued")
    )


def load_resources(path):
    with open(path, encoding="utf-8") as handle:
        bundle = json.load(handle)
    if bundle.get("resourceType") != "Bundle":
        sys.exit(f"{path}: expected a FHIR Bundle, got {bundle.get('resourceType')!r}")

    by_type = {}
    by_reference = {}
    for entry in bundle.get("entry", []):
        resource = entry.get("resource")
        if not resource:
            continue
        by_type.setdefault(resource.get("resourceType"), []).append(resource)
        if entry.get("fullUrl"):
            by_reference[entry["fullUrl"]] = resource
        if resource.get("id"):
            by_reference[f"{resource.get('resourceType')}/{resource['id']}"] = resource
    return by_type, by_reference


def patient_header(patient):
    names = patient.get("name", [])
    name = next((n for n in names if n.get("use") == "official"), names[0] if names else {})
    full = " ".join(name.get("given", []) + [name.get("family", "")]).strip() or "(no name)"
    return f"{full} | {patient.get('gender', 'unknown sex')} | born {patient.get('birthDate', 'unknown')}"


def active_conditions(conditions):
    rows = []
    for cond in conditions:
        if "active" not in concept_codes(cond.get("clinicalStatus")):
            continue
        if concept_codes(cond.get("verificationStatus")) & INVALID_VERIFICATION:
            continue
        onset = cond.get("onsetDateTime") or cond.get("recordedDate")
        rows.append((parse_when(onset), f"{concept_text(cond.get('code'))} (onset {day(onset)})"))
    return [text for _, text in sorted(rows, key=sort_key)]


def medication_name(request, by_reference):
    if request.get("medicationCodeableConcept"):
        return concept_text(request["medicationCodeableConcept"])
    ref = request.get("medicationReference") or {}
    target = by_reference.get(ref.get("reference"))
    if target:
        return concept_text(target.get("code"))
    return ref.get("display") or "(unspecified medication)"


def active_medications(requests, by_reference):
    rows = []
    for req in requests:
        if req.get("status") != "active":
            continue
        dosage = "; ".join(
            d["text"].strip() for d in req.get("dosageInstruction", []) if d.get("text")
        )
        line = f"{medication_name(req, by_reference)} (ordered {day(req.get('authoredOn'))})"
        if dosage:
            line += f" - {dosage}"
        rows.append((parse_when(req.get("authoredOn")), line))
    return [text for _, text in sorted(rows, key=sort_key)]


def allergies(intolerances):
    rows = []
    for allergy in intolerances:
        if concept_codes(allergy.get("verificationStatus")) & INVALID_VERIFICATION:
            continue
        status = "/".join(sorted(c for c in concept_codes(allergy.get("clinicalStatus")) if c))
        details = [status or "status unknown"]
        if allergy.get("category"):
            details.append(", ".join(allergy["category"]))
        if allergy.get("criticality"):
            details.append(f"criticality {allergy['criticality']}")
        line = f"{concept_text(allergy.get('code'))} ({'; '.join(details)})"

        reactions = []
        for reaction in allergy.get("reaction", []):
            for manifestation in reaction.get("manifestation", []):
                label = concept_text(manifestation)
                if reaction.get("severity"):
                    label += f" [{reaction['severity']}]"
                reactions.append(label)
        if reactions:
            line += " - reactions: " + ", ".join(reactions)
        rows.append(line)
    return sorted(rows, key=str.lower)


def latest_measurement(observations, loinc_code):
    """Most recent usable observation with the given LOINC code."""
    best = None
    for obs in observations:
        if obs.get("status") not in VALID_OBSERVATION_STATUS:
            continue
        if not has_code(obs.get("code"), LOINC, loinc_code):
            continue
        quantity = obs.get("valueQuantity") or {}
        when = parse_when(observation_when(obs))
        if quantity.get("value") is None or when is None:
            continue
        if best is None or when > best[0]:
            best = (when, obs)
    if best is None:
        return "none recorded"
    obs = best[1]
    quantity = obs["valueQuantity"]
    unit = quantity.get("unit") or quantity.get("code") or ""
    return f"{quantity['value']} {unit}".strip() + f" on {day(observation_when(obs))}"


def sort_key(row):
    when = row[0]
    return (when is None, when or datetime.min.replace(tzinfo=timezone.utc), row[1])


def print_section(title, lines):
    print(f"\n{title} ({len(lines)})")
    if not lines:
        print("  none")
    for line in lines:
        print(f"  - {line}")


def main():
    path = sys.argv[1] if len(sys.argv) > 1 else DEFAULT_PATH
    by_type, by_reference = load_resources(path)

    patients = by_type.get("Patient", [])
    if len(patients) != 1:
        sys.exit(f"{path}: expected exactly one Patient, found {len(patients)}")

    print(f"Patient: {patient_header(patients[0])}")
    print_section("Active conditions", active_conditions(by_type.get("Condition", [])))
    print_section(
        "Active medications",
        active_medications(by_type.get("MedicationRequest", []), by_reference),
    )
    print_section("Allergies", allergies(by_type.get("AllergyIntolerance", [])))

    observations = by_type.get("Observation", [])
    print("\nMost recent measurements")
    print(f"  - Weight: {latest_measurement(observations, BODY_WEIGHT)}")
    print(f"  - Height: {latest_measurement(observations, BODY_HEIGHT)}")


if __name__ == "__main__":
    main()
