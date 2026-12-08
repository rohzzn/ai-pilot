Below is a self-contained Python script using only the standard library (json, sys, datetime, pathlib) to parse the FHIR bundle and print the patient's active conditions, active medications, allergies, and most recent weight and height with dates.

import json
import sys
from datetime import datetime
from pathlib import Path


def parse_fhir_datetime(dt_str):
    if not dt_str:
        return datetime.min
    return datetime.fromisoformat(dt_str.replace("Z", "+00:00"))


def get_code_display(codeable_concept):
    if not codeable_concept:
        return "Unknown"
    if codeable_concept.get("text"):
        return codeable_concept["text"]
    codings = codeable_concept.get("coding", [])
    if codings:
        return codings[0].get("display") or codings[0].get("code", "Unknown")
    return "Unknown"


def has_coding(codeable_concept, code, system=None):
    for coding in codeable_concept.get("coding", []):
        if coding.get("code") == code:
            if system is None or coding.get("system") == system:
                return True
    return False


def summarize_fhir_bundle(filepath):
    with open(filepath, "r", encoding="utf-8") as f:
        bundle = json.load(f)

    entries = bundle.get("entry", [])

    patient_name = "Unknown"
    patient_dob = "Unknown"
    active_conditions = []
    active_medications = []
    allergies = []
    weights = []
    heights = []

    for entry in entries:
        resource = entry.get("resource", {})
        rtype = resource.get("resourceType")

        if rtype == "Patient":
            names = resource.get("name", [])
            if names:
                given = " ".join(names[0].get("given", []))
                family = names[0].get("family", "")
                patient_name = f"{given} {family}".strip()
            patient_dob = resource.get("birthDate", "Unknown")

        elif rtype == "Condition":
            clinical_status = resource.get("clinicalStatus", {})
            if has_coding(clinical_status, "active"):
                condition_name = get_code_display(resource.get("code", {}))
                onset = resource.get("onsetDateTime") or resource.get("recordedDate", "")
                active_conditions.append((condition_name, onset))

        elif rtype == "MedicationRequest":
            if resource.get("status") == "active":
                med_name = get_code_display(resource.get("medicationCodeableConcept", {}))
                authored = resource.get("authoredOn", "")
                active_medications.append((med_name, authored))

        elif rtype == "AllergyIntolerance":
            clinical_status = resource.get("clinicalStatus", {})
            status_code = (
                clinical_status.get("coding", [{}])[0].get("code", "unknown")
                if clinical_status.get("coding")
                else "unknown"
            )
            substance = get_code_display(resource.get("code", {}))
            categories = ", ".join(resource.get("category", []))
            criticality = resource.get("criticality", "unknown")
            allergies.append((substance, status_code, categories, criticality))

        elif rtype == "Observation":
            code = resource.get("code", {})
            dt_str = resource.get("effectiveDateTime") or resource.get("issued")
            val_qty = resource.get("valueQuantity", {})
            if not dt_str or "value" not in val_qty:
                continue

            # LOINC 29463-7 = Body Weight
            if has_coding(code, "29463-7", "http://loinc.org"):
                weights.append((parse_fhir_datetime(dt_str), dt_str, val_qty["value"], val_qty.get("unit", "")))
            # LOINC 8302-2 = Body Height
            elif has_coding(code, "8302-2", "http://loinc.org"):
                heights.append((parse_fhir_datetime(dt_str), dt_str, val_qty["value"], val_qty.get("unit", "")))

    print(f"Patient: {patient_name} (DOB: {patient_dob})")
    print("-" * 50)

    print("\nActive Conditions:")
    if active_conditions:
        for name, onset in active_conditions:
            date_part = onset[:10] if onset else "Unknown date"
            print(f"  - {name} (onset: {date_part})")
    else:
        print("  None")

    print("\nActive Medications:")
    if active_medications:
        for name, authored in active_medications:
            date_part = authored[:10] if authored else "Unknown date"
            print(f"  - {name} (authored: {date_part})")
    else:
        print("  None")

    print("\nAllergies:")
    if allergies:
        for substance, status, categories, criticality in allergies:
            cat_str = f", category: {categories}" if categories else ""
            print(f"  - {substance} (status: {status}{cat_str}, criticality: {criticality})")
    else:
        print("  None")

    print("\nMost Recent Vitals:")
    if weights:
        latest_w = max(weights, key=lambda x: x[0])
        print(f"  - Weight: {latest_w[2]} {latest_w[3]} (date: {latest_w[1][:10]})")
    else:
        print("  - Weight: None recorded")

    if heights:
        latest_h = max(heights, key=lambda x: x[0])
        print(f"  - Height: {latest_h[2]} {latest_h[3]} (date: {latest_h[1][:10]})")
    else:
        print("  - Height: None recorded")


if __name__ == "__main__":
    file_path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("synthetic_patient_fhir.json")
    summarize_fhir_bundle(file_path)

Script Output (Executed on synthetic_patient_fhir.json)

Patient: Demetra94 Jaskolski867 (DOB: 2017-02-07)
--------------------------------------------------

Active Conditions:
  - Atopic dermatitis (onset: 2018-01-08)

Active Medications:
  - Fexofenadine hydrochloride 30 MG Oral Tablet (authored: 2018-01-28)
  - NDA020800 0.3 ML Epinephrine 1 MG/ML Auto-Injector (authored: 2018-01-28)

Allergies:
  - Latex (substance) (status: active, category: environment, criticality: low)
  - Mold (organism) (status: active, category: environment, criticality: low)
  - House dust mite (organism) (status: active, category: environment, criticality: low)
  - Animal dander (substance) (status: active, category: environment, criticality: low)
  - Grass pollen (substance) (status: active, category: environment, criticality: low)
  - Tree pollen (substance) (status: active, category: environment, criticality: low)
  - Cow's milk (substance) (status: active, category: food, criticality: low)
  - Wheat (substance) (status: active, category: food, criticality: low)

Most Recent Vitals:
  - Weight: 15.2 kg (date: 2021-01-12)
  - Height: 101.1 cm (date: 2021-01-12)

Would you like to expand the script to include additional FHIR resources (such as immunizations, lab results, or allergy reactions) or export the summary to a CSV or JSON file?