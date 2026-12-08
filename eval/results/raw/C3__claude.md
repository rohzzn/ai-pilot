I'll read the bundle, then write and run the script.

The script is in `fhir_summary.py` and runs cleanly on your bundle with `python3 fhir_summary.py <bundle.json>`. This is its output:

```
Patient: Demetra94 Jaskolski867  |  female  |  born 2017-02-07

Active conditions (1)
  - Atopic dermatitis (onset 2018-01-08)

Active medications (2)
  - Fexofenadine hydrochloride 30 MG Oral Tablet (prescribed 2018-01-28) - Take as needed.
  - NDA020800 0.3 ML Epinephrine 1 MG/ML Auto-Injector (prescribed 2018-01-28) - Take as needed.

Allergies (8)
  - Latex (substance) (active, environment, criticality low, recorded 2018-01-28)
      reactions: Wheal (finding) [mild]
  - Mold (organism) (active, environment, criticality low, recorded 2018-01-28)
  - House dust mite (organism) (active, environment, criticality low, recorded 2018-01-28)
  - Animal dander (substance) (active, environment, criticality low, recorded 2018-01-28)
      reactions: Rhinoconjunctivitis (disorder) [moderate]; Cough (finding) [moderate]
  - Grass pollen (substance) (active, environment, criticality low, recorded 2018-01-28)
  - Tree pollen (substance) (active, environment, criticality low, recorded 2018-01-28)
  - Cow's milk (substance) (active, food, criticality low, recorded 2018-01-28)
      reactions: Allergic angioedema (disorder) [moderate]; Wheal (finding) [mild]
  - Wheat (substance) (active, food, criticality low, recorded 2018-01-28)

Most recent measurements
  Weight: 15.2 kg on 2021-01-12
  Height: 101.1 cm on 2021-01-12
```

How it decides what to print:
- **Active conditions:** a condition counts if its clinical status is `active`, `recurrence` or `relapse`. The four resolved conditions (sinusitis, rib fracture, otitis media) are left out.
- **Active medications:** only medication requests with status `active`. The three stopped ones (acetaminophen twice, amoxicillin) are left out.
- **Allergies:** all allergy records are listed with their status shown, rather than filtered. All eight here are active.
- **Weight and height:** the latest observation by effective date for LOINC 29463-7 (weight) and 8302-2 (height).

**Script file attached by Claude (fhir_summary.py):**

```python
#!/usr/bin/env python3
"""Summarise a FHIR R4 patient bundle using only the standard library.

Prints active conditions, active medications, allergies, and the most
recent body weight and height (with dates).

Usage: python3 fhir_summary.py path/to/bundle.json
"""
import json
import sys
from datetime import datetime, timezone

LOINC = "http://loinc.org"
WEIGHT = "29463-7"  # Body weight
HEIGHT = "8302-2"   # Body height
ACTIVE_CONDITION = {"active", "recurrence", "relapse"}


def concept_text(concept):
    """Human-readable label for a CodeableConcept."""
    if not concept:
        return "(unknown)"
    if concept.get("text"):
        return concept["text"]
    for coding in concept.get("coding", []):
        if coding.get("display"):
            return coding["display"]
    for coding in concept.get("coding", []):
        if coding.get("code"):
            return coding["code"]
    return "(unknown)"


def first_code(concept):
    """First code in a CodeableConcept (used for the status fields)."""
    for coding in (concept or {}).get("coding", []):
        if coding.get("code"):
            return coding["code"]
    return None


def has_code(concept, system, code):
    return any(
        c.get("system") == system and c.get("code") == code
        for c in (concept or {}).get("coding", [])
    )


def parse_dt(value):
    """Parse a FHIR date/dateTime into an aware datetime, or None."""
    if not value:
        return None
    text = value.replace("Z", "+00:00")
    for candidate in (text, text + "-01", text + "-01-01"):  # YYYY-MM, YYYY
        try:
            dt = datetime.fromisoformat(candidate)
            break
        except ValueError:
            continue
    else:
        return None
    return dt if dt.tzinfo else dt.replace(tzinfo=timezone.utc)


def day(value):
    """Date part of a FHIR dateTime, as recorded."""
    return value[:10] if value else "date unknown"


def effective(obs):
    return obs.get("effectiveDateTime") or obs.get("effectivePeriod", {}).get("start")


def medication_name(req, index):
    if "medicationCodeableConcept" in req:
        return concept_text(req["medicationCodeableConcept"])
    ref = req.get("medicationReference", {})
    target = index.get(ref.get("reference"))
    if target:
        return concept_text(target.get("code"))
    return ref.get("display") or "(unknown medication)"


def latest_observation(observations, code):
    best = None
    for obs in observations:
        if obs.get("status") in ("entered-in-error", "cancelled"):
            continue
        if not has_code(obs.get("code"), LOINC, code) or "valueQuantity" not in obs:
            continue
        when = parse_dt(effective(obs))
        if when and (best is None or when > best[0]):
            best = (when, obs)
    return best[1] if best else None


def section(title, lines):
    print(f"\n{title} ({len(lines)})" if lines else f"\n{title}")
    for line in lines or ["  (none)"]:
        print(line)


def main(path):
    with open(path, encoding="utf-8") as fh:
        bundle = json.load(fh)

    by_type, index = {}, {}
    for entry in bundle.get("entry", []):
        res = entry.get("resource") or {}
        by_type.setdefault(res.get("resourceType"), []).append(res)
        if entry.get("fullUrl"):
            index[entry["fullUrl"]] = res
        if res.get("id"):
            index[f"{res.get('resourceType')}/{res['id']}"] = res

    for patient in by_type.get("Patient", []):
        name = (patient.get("name") or [{}])[0]
        full = " ".join(name.get("given", []) + [name.get("family", "")]).strip()
        print(f"Patient: {full or '(no name)'}  |  {patient.get('gender', '?')}"
              f"  |  born {patient.get('birthDate', '?')}")

    conditions = sorted(
        (c for c in by_type.get("Condition", [])
         if first_code(c.get("clinicalStatus")) in ACTIVE_CONDITION),
        key=lambda c: c.get("onsetDateTime") or c.get("recordedDate") or "",
    )
    section("Active conditions", [
        f"  - {concept_text(c.get('code'))}"
        f" (onset {day(c.get('onsetDateTime') or c.get('recordedDate'))})"
        for c in conditions
    ])

    meds = sorted(
        (m for m in by_type.get("MedicationRequest", []) if m.get("status") == "active"),
        key=lambda m: m.get("authoredOn") or "",
    )
    med_lines = []
    for m in meds:
        dose = ((m.get("dosageInstruction") or [{}])[0].get("text") or "").strip()
        line = f"  - {medication_name(m, index)} (prescribed {day(m.get('authoredOn'))})"
        med_lines.append(f"{line} - {dose}" if dose else line)
    section("Active medications", med_lines)

    allergy_lines = []
    for a in by_type.get("AllergyIntolerance", []):
        details = [
            first_code(a.get("clinicalStatus")) or "status unknown",
            "/".join(a.get("category", [])) or None,
            f"criticality {a['criticality']}" if a.get("criticality") else None,
            f"recorded {day(a.get('recordedDate'))}",
        ]
        line = f"  - {concept_text(a.get('code'))} ({', '.join(d for d in details if d)})"
        reactions = [
            f"{concept_text(m)}" + (f" [{r['severity']}]" if r.get("severity") else "")
            for r in a.get("reaction", []) for m in r.get("manifestation", [])
        ]
        if reactions:
            line += f"\n      reactions: {'; '.join(reactions)}"
        allergy_lines.append(line)
    section("Allergies", allergy_lines)

    print("\nMost recent measurements")
    for label, code in (("Weight", WEIGHT), ("Height", HEIGHT)):
        obs = latest_observation(by_type.get("Observation", []), code)
        if obs:
            q = obs["valueQuantity"]
            print(f"  {label}: {q.get('value')} {q.get('unit') or q.get('code', '')}"
                  f" on {day(effective(obs))}")
        else:
            print(f"  {label}: not recorded")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(f"usage: {sys.argv[0]} BUNDLE.json")
    main(sys.argv[1])
```
