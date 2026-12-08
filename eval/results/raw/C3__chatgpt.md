I ran the script on your uploaded bundle. It uses **only Python’s standard library**, filters records to the bundle’s patient, and selects the latest finalized weight and height by their measurement timestamps—not their order in the file. The bundle identifies the patient as Demetra94 Jaskolski867. synthetic_patient_fhir

**“Active” means marked active in the bundle**, not confirmed current today. The medications below are active `MedicationRequest` records—prescriptions, not proof that the patient is taking them.

fhir_summary.py[Download the Python script](sandbox:/mnt/data/fhir_summary.py) · fhir_summary_output.txt[Download the actual output](sandbox:/mnt/data/fhir_summary_output.txt)

Run it with Python 3.9 or newer:

```bash
python3 fhir_summary.py synthetic_patient_fhir.json
```

```python
#!/usr/bin/env python3
"""Summarize a single-patient FHIR JSON Bundle. Python 3.9+, stdlib only."""
import argparse
import json
from datetime import datetime, timezone


def codes(concept):
    if isinstance(concept, str):
        return {concept}
    return {c.get("code") for c in (concept or {}).get("coding", [])}


def label(concept):
    concept = concept or {}
    return concept.get("text") or next(
        (c.get("display") or c.get("code")
         for c in concept.get("coding", [])
         if c.get("display") or c.get("code")),
        "Unknown",
    )


def valid(resource):
    return not codes(resource.get("verificationStatus")) & {
        "entered-in-error", "refuted"
    }


def section(title, lines):
    print(f"\n{title}:")
    for line in lines or ["None recorded in this bundle."]:
        print(f"  - {line}")


def observation_date(obs):
    period = obs.get("effectivePeriod", {})
    return (obs.get("effectiveDateTime")
            or period.get("end") or period.get("start"))


def timestamp(value):
    # Normalize offsets before comparing; assume UTC for date-only values.
    dt = datetime.fromisoformat(value.replace("Z", "+00:00"))
    return dt.replace(tzinfo=timezone.utc) if dt.tzinfo is None else dt


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("bundle", help="Path to a FHIR JSON Bundle")
    args = parser.parse_args()
    with open(args.bundle, encoding="utf-8") as handle:
        bundle = json.load(handle)
    if bundle.get("resourceType") != "Bundle":
        parser.error("Expected a FHIR Bundle.")

    entries = [e for e in bundle.get("entry", []) if e.get("resource")]
    resources = [e["resource"] for e in entries]
    patients = [r for r in resources if r.get("resourceType") == "Patient"]
    if len(patients) != 1:
        parser.error("Expected exactly one Patient in this bundle.")
    patient = patients[0]

    # Resolve both transaction-bundle URNs and relative resource references.
    index = {}
    for entry in entries:
        r = entry["resource"]
        if entry.get("fullUrl"):
            index[entry["fullUrl"]] = r
        if r.get("id"):
            index[f'{r["resourceType"]}/{r["id"]}'] = r

    def belongs(r):
        ref = (r.get("subject") or r.get("patient") or {}).get("reference")
        return index.get(ref) is patient

    clinical = [r for r in resources if belongs(r)]
    name = next((n for n in patient.get("name", [])
                 if n.get("use") == "official"),
                next(iter(patient.get("name", [])), {}))
    full_name = name.get("text") or " ".join(
        name.get("given", []) + [name.get("family", "")]
    ).strip()
    print(f"Patient: {full_name or patient.get('id', 'Unknown')}")
    print("Active = status recorded in the bundle, not verified today.")

    section("Active conditions", sorted(
        label(r.get("code"))
        for r in clinical
        if r["resourceType"] == "Condition" and valid(r)
        and "active" in codes(r.get("clinicalStatus"))
    ))

    medications = []
    for r in clinical:
        if (r["resourceType"] not in {"MedicationRequest", "MedicationStatement"}
                or r.get("status") != "active"):
            continue
        ref = r.get("medicationReference", {})
        med = index.get(ref.get("reference"), {})
        drug = (label(r["medicationCodeableConcept"])
                if r.get("medicationCodeableConcept") else
                label(med["code"]) if med.get("code") else
                ref.get("display") or ref.get("reference") or "Unknown")
        medications.append(f'{drug} [{r["resourceType"]}]')
    section("Active medications", sorted(set(medications)))

    section("Allergies", sorted(
        f'{label(r.get("code"))} '
        f'[{", ".join(sorted(codes(r.get("clinicalStatus")))) or "unknown"}]'
        for r in clinical
        if r["resourceType"] == "AllergyIntolerance" and valid(r)
    ))

    print("\nMost recent measurements:")
    for title, loinc in (("Weight", "29463-7"), ("Height", "8302-2")):
        candidates = []
        for r in clinical:
            if (r["resourceType"] != "Observation"
                    or r.get("status") not in {"final", "amended", "corrected"}
                    or r.get("valueQuantity", {}).get("value") is None
                    or not observation_date(r)):
                continue
            if any(c.get("system") == "http://loinc.org"
                   and c.get("code") == loinc
                   for c in r.get("code", {}).get("coding", [])):
                candidates.append(r)
        if not candidates:
            print(f"  {title}: No dated, finalized measurement recorded.")
            continue
        latest = max(candidates, key=lambda r: timestamp(observation_date(r)))
        q = latest["valueQuantity"]
        unit = q.get("unit") or q.get("code") or "(unit not recorded)"
        print(f'  {title}: {q["value"]} {unit} on {observation_date(latest)}')


if __name__ == "__main__":
    main()
```

**Actual output:**

```text
Patient: Demetra94 Jaskolski867
Active = status recorded in the bundle, not verified today.

Active conditions:
  - Atopic dermatitis

Active medications:
  - Fexofenadine hydrochloride 30 MG Oral Tablet [MedicationRequest]
  - NDA020800 0.3 ML Epinephrine 1 MG/ML Auto-Injector [MedicationRequest]

Allergies:
  - Animal dander (substance) [active]
  - Cow's milk (substance) [active]
  - Grass pollen (substance) [active]
  - House dust mite (organism) [active]
  - Latex (substance) [active]
  - Mold (organism) [active]
  - Tree pollen (substance) [active]
  - Wheat (substance) [active]

Most recent measurements:
  Weight: 15.2 kg on 2021-01-12T15:16:13-05:00
  Height: 101.1 cm on 2021-01-12T15:16:13-05:00
```

I also verified that reversing the bundle entries produces identical output and that stopped medications and resolved conditions are excluded.

Which addition would help most: JSON output, allergy reactions, or unit tests?