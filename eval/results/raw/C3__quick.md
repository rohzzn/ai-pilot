I'll take a look at the FHIR bundle structure first.

Synthea bundle, single patient. Next I'll look at the resources that matter, field by field.

Data is clean and consistent. I'll write the script, then run it against your file.

The sandbox won't start subprocesses, so I'll run the script in-process with the file path passed as its argument instead.

I wrote the script and ran it on your bundle. It only uses `json`, `sys` and `datetime`, and you run it with `python fhir_patient_summary.py synthetic_patient_fhir.json`. My sandbox won't start a separate Python process, so I ran the same file directly inside the session instead. The output below is exactly what it printed.

```
Patient: Demetra94 Jaskolski867  |  DOB 2017-02-07  |  female  |  id a19e5a5b-084c-13c5-fcd6-c5fb27e80b14

ACTIVE CONDITIONS (1)
  - Atopic dermatitis  (onset 2018-01-08)

ACTIVE MEDICATIONS (2)
  - Fexofenadine hydrochloride 30 MG Oral Tablet  (ordered 2018-01-28) — Take as needed.
  - NDA020800 0.3 ML Epinephrine 1 MG/ML Auto-Injector  (ordered 2018-01-28) — Take as needed.

ALLERGIES (8)
  - Animal dander (substance)  [active, environment, criticality low]  (recorded 2018-01-28) — reaction: Cough (finding), Rhinoconjunctivitis (disorder)
  - Grass pollen (substance)  [active, environment, criticality low]  (recorded 2018-01-28)
  - House dust mite (organism)  [active, environment, criticality low]  (recorded 2018-01-28)
  - Latex (substance)  [active, environment, criticality low]  (recorded 2018-01-28) — reaction: Wheal (finding)
  - Mold (organism)  [active, environment, criticality low]  (recorded 2018-01-28)
  - Tree pollen (substance)  [active, environment, criticality low]  (recorded 2018-01-28)
  - Cow's milk (substance)  [active, food, criticality low]  (recorded 2018-01-28) — reaction: Allergic angioedema (disorder), Wheal (finding)
  - Wheat (substance)  [active, food, criticality low]  (recorded 2018-01-28)

MOST RECENT MEASUREMENTS
  Weight: 15.2 kg  (on 2021-01-12)
  Height: 101.1 cm  (on 2021-01-12)
```

**How it decides what to include:**
- **Conditions:** it keeps those whose clinical status is active, recurrence or relapse, and drops any marked entered-in-error or refuted. That left out three resolved ones: sinusitis, a rib fracture and otitis media.
- **Medications:** it keeps a medication order (MedicationRequest or MedicationStatement) only if its status is `active`. That left out two stopped orders: acetaminophen (twice) and amoxicillin. If an order points to a separate Medication resource elsewhere in the bundle, it looks up the name there.
- **Allergies:** it lists all of them, active first, with each one's status. All 8 here are active.
- **Weight and height:** it uses the standard lab codes for weight and height and picks the latest by actual date and time. It compares dates properly rather than as text, because this file mixes time zones (-04:00 and -05:00).

**"Active" only means active as of the last record:** the last visit in the bundle was 2021-01-12. So everything listed is what was current then, not now. The patient would be about 9 today.

Files are in [fhir_patient_summary.py](qw-file://workspace/artifacts/fhir_patient_summary.py).

---
**The script file Quick saved (fhir_patient_summary.py):**

```python
#!/usr/bin/env python3
"""
Summarize a FHIR R4 Bundle for one patient: active conditions, active
medications, allergies, and most recent weight/height.

Standard library only.  Usage:
    python fhir_patient_summary.py synthetic_patient_fhir.json
"""
import json
import sys
from datetime import datetime, timezone

# LOINC codes
WEIGHT_CODES = {"29463-7", "3141-9"}           # Body weight / Body weight measured
HEIGHT_CODES = {"8302-2", "8306-3", "8308-9"}  # Body height / lying / standing

ACTIVE_CONDITION_STATUSES = {"active", "recurrence", "relapse"}
ACTIVE_MED_STATUSES = {"active"}
USABLE_OBS_STATUSES = {"final", "amended", "corrected", "preliminary"}
EXCLUDED_VERIFICATION = {"entered-in-error", "refuted"}


# ---------- helpers ----------------------------------------------------------
def codeable_text(cc):
    """Readable label from a CodeableConcept."""
    if not cc:
        return "(unknown)"
    if cc.get("text"):
        return cc["text"]
    for c in cc.get("coding", []):
        if c.get("display"):
            return c["display"]
    for c in cc.get("coding", []):
        if c.get("code"):
            return c["code"]
    return "(unknown)"


def status_code(cc):
    """First coding.code of a status CodeableConcept (e.g. clinicalStatus)."""
    for c in (cc or {}).get("coding", []):
        if c.get("code"):
            return c["code"]
    return None


def codes_of(cc):
    return {c.get("code") for c in (cc or {}).get("coding", [])}


def parse_dt(value):
    """Parse a FHIR date/dateTime into an aware datetime (for sorting)."""
    if not value:
        return None
    v = value.replace("Z", "+00:00")
    # Partial dates: YYYY or YYYY-MM
    if len(v) == 4:
        v += "-01-01"
    elif len(v) == 7:
        v += "-01"
    try:
        dt = datetime.fromisoformat(v)
    except ValueError:
        return None
    if dt.tzinfo is None:
        dt = dt.replace(tzinfo=timezone.utc)
    return dt


def fmt_date(value):
    dt = parse_dt(value)
    return dt.date().isoformat() if dt else "date unknown"


def obs_time(obs):
    return (obs.get("effectiveDateTime")
            or (obs.get("effectivePeriod") or {}).get("start")
            or obs.get("effectiveInstant")
            or obs.get("issued"))


# ---------- core -------------------------------------------------------------
def load_resources(path):
    with open(path, encoding="utf-8") as f:
        bundle = json.load(f)
    if bundle.get("resourceType") != "Bundle":
        sys.exit("Input is not a FHIR Bundle")
    resources, by_ref = [], {}
    for entry in bundle.get("entry", []):
        res = entry.get("resource")
        if not res:
            continue
        resources.append(res)
        if entry.get("fullUrl"):
            by_ref[entry["fullUrl"]] = res
        if res.get("id"):
            by_ref[f"{res['resourceType']}/{res['id']}"] = res
    return resources, by_ref


def medication_name(res, by_ref):
    if "medicationCodeableConcept" in res:
        return codeable_text(res["medicationCodeableConcept"])
    ref = (res.get("medicationReference") or {}).get("reference")
    med = by_ref.get(ref)
    if med:
        return codeable_text(med.get("code"))
    return (res.get("medicationReference") or {}).get("display") or ref or "(unknown)"


def summarize(path):
    resources, by_ref = load_resources(path)
    by_type = {}
    for r in resources:
        by_type.setdefault(r["resourceType"], []).append(r)

    # Patient header
    patients = by_type.get("Patient", [])
    if patients:
        p = patients[0]
        n = (p.get("name") or [{}])[0]
        name = " ".join(n.get("given", []) + [n.get("family", "")]).strip()
        print(f"Patient: {name or '(no name)'}  |  DOB {p.get('birthDate', '?')}"
              f"  |  {p.get('gender', '?')}  |  id {p.get('id')}")
        if len(patients) > 1:
            print(f"  (warning: bundle has {len(patients)} Patient resources; showing all data)")
    print()

    # Active conditions
    conds = []
    for c in by_type.get("Condition", []):
        if status_code(c.get("clinicalStatus")) not in ACTIVE_CONDITION_STATUSES:
            continue
        if status_code(c.get("verificationStatus")) in EXCLUDED_VERIFICATION:
            continue
        onset = c.get("onsetDateTime") or (c.get("onsetPeriod") or {}).get("start") or c.get("recordedDate")
        conds.append((parse_dt(onset), codeable_text(c.get("code")), onset))
    conds.sort(key=lambda x: x[0] or datetime.min.replace(tzinfo=timezone.utc))
    print(f"ACTIVE CONDITIONS ({len(conds)})")
    for _, name, onset in conds:
        print(f"  - {name}  (onset {fmt_date(onset)})")
    if not conds:
        print("  none recorded")
    print()

    # Active medications (MedicationRequest + MedicationStatement)
    meds = []
    for m in by_type.get("MedicationRequest", []) + by_type.get("MedicationStatement", []):
        if m.get("status") not in ACTIVE_MED_STATUSES:
            continue
        when = m.get("authoredOn") or m.get("dateAsserted") or m.get("effectiveDateTime")
        dosage = "; ".join(d.get("text", "").strip() for d in m.get("dosageInstruction", m.get("dosage", []))
                           if d.get("text"))
        meds.append((parse_dt(when), medication_name(m, by_ref), when, dosage))
    meds.sort(key=lambda x: x[0] or datetime.min.replace(tzinfo=timezone.utc))
    print(f"ACTIVE MEDICATIONS ({len(meds)})")
    for _, name, when, dosage in meds:
        extra = f" — {dosage}" if dosage else ""
        print(f"  - {name}  (ordered {fmt_date(when)}){extra}")
    if not meds:
        print("  none recorded")
    print()

    # Allergies
    allergies = []
    for a in by_type.get("AllergyIntolerance", []):
        if status_code(a.get("verificationStatus")) in EXCLUDED_VERIFICATION:
            continue
        reactions = sorted({codeable_text(mf)
                            for rx in a.get("reaction", [])
                            for mf in rx.get("manifestation", [])})
        allergies.append({
            "name": codeable_text(a.get("code")),
            "status": status_code(a.get("clinicalStatus")) or "unknown",
            "category": ", ".join(a.get("category", [])) or "-",
            "criticality": a.get("criticality", "-"),
            "recorded": a.get("recordedDate") or a.get("onsetDateTime"),
            "reactions": reactions,
        })
    allergies.sort(key=lambda a: (a["status"] != "active", a["category"], a["name"].lower()))
    print(f"ALLERGIES ({len(allergies)})")
    for a in allergies:
        rx = f" — reaction: {', '.join(a['reactions'])}" if a["reactions"] else ""
        print(f"  - {a['name']}  [{a['status']}, {a['category']}, criticality {a['criticality']}]"
              f"  (recorded {fmt_date(a['recorded'])}){rx}")
    if not allergies:
        print("  none recorded")
    print()

    # Most recent weight & height
    def latest(codes):
        best = None
        for o in by_type.get("Observation", []):
            if o.get("status") not in USABLE_OBS_STATUSES:
                continue
            if not (codes_of(o.get("code")) & codes):
                continue
            vq = o.get("valueQuantity")
            if not vq or vq.get("value") is None:
                continue
            t = parse_dt(obs_time(o))
            if t and (best is None or t > best[0]):
                best = (t, vq, obs_time(o))
        return best

    print("MOST RECENT MEASUREMENTS")
    for label, codes in (("Weight", WEIGHT_CODES), ("Height", HEIGHT_CODES)):
        hit = latest(codes)
        if hit:
            _, vq, when = hit
            unit = vq.get("unit") or vq.get("code") or ""
            print(f"  {label}: {vq['value']} {unit}  (on {fmt_date(when)})")
        else:
            print(f"  {label}: not recorded")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(f"usage: {sys.argv[0]} <fhir_bundle.json>")
    summarize(sys.argv[1])

```
