#!/usr/bin/env python3
"""Rapid review: high-flow nasal cannula (HFNC) vs standard low-flow oxygen for
infants with bronchiolitis outside the ICU.   FICTIONAL TEST DATA.

Inputs  (project folder):  pubmed_export.txt, fulltexts/<pmid>.md
Outputs (project folder):  screening_log.csv, results_table.csv,
                           pooled_result.md, forest_plot.png

Usage:  python3 code/review_analysis.py

What is judgment and what is computed
-------------------------------------
* The screening decisions (SCREENING below) are reviewer judgments against
  protocol.md. They are written down here so the log can be regenerated.
* Everything numeric is computed: 2x2 counts are parsed from the full-text
  tables (never typed in), cross-checked against the abstracts, and pooled with
  a DerSimonian-Laird random-effects model as the protocol requires.
* The script stops with an error if the data no longer match the documented
  judgment calls (e.g. a new abstract/full-text mismatch appears).
"""
from __future__ import annotations

import csv
import math
import os
import re
import tempfile
from collections import Counter, defaultdict
from pathlib import Path

os.environ.setdefault("MPLCONFIGDIR", tempfile.mkdtemp(prefix="mpl_"))

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.lines import Line2D
from matplotlib.patches import Polygon
from matplotlib.transforms import blended_transform_factory
from scipy import stats

ROOT = Path(__file__).resolve().parent.parent
EXPORT = ROOT / "pubmed_export.txt"
FULLTEXTS = ROOT / "fulltexts"
Z975 = float(stats.norm.ppf(0.975))

# --------------------------------------------------------------------------
# 1. Screening decisions (reviewer judgment against protocol.md)
# --------------------------------------------------------------------------
INCLUDE = "Meets all criteria"
LINKED = "Meets all criteria - second report of an included study (not counted separately)"
C_REVIEW = "Review/editorial/commentary/letter/conference abstract without usable data"
C_ICU = "ICU-only population"
C_POP = "Other condition, older children or adults"
C_COMP = "Other comparator (CPAP)"
C_NOCOMP = "No comparison group"
C_PROTOCOL = "Protocol without results"
C_LAB = "Laboratory or animal study"
C_QUALECON = "Qualitative or economic study"
C_OUTCOME = "Outcome not reported"
C_RETRACTED = "Retracted publication"
C_NOTICE = "Retraction notice (not a study)"

# pmid: (decision, category, detail).  For included primary reports the detail
# is completed automatically with design, setting and counts from the full text.
SCREENING: dict[str, tuple[str, str, str]] = {
    "99100001": ("include", INCLUDE, ""),
    "99100002": ("exclude", C_NOCOMP, "Single-arm experience of infants on HFNC."),
    "99100003": ("exclude", C_RETRACTED,
                 "RCT that otherwise fits the question (ward, HFNC vs standard oxygen, 5/100 vs 30/100), "
                 "but it was retracted (notice PMID 99100027: outcome data could not be verified and the "
                 "trial registration did not match the study). Its data are not used. Full text checked: "
                 "marked as retracted."),
    "99100004": ("exclude", C_ICU, "All participants were in the pediatric ICU. Full text checked."),
    "99100005": ("exclude", C_REVIEW, "Letter; no outcome counts by group."),
    "99100006": ("exclude", C_POP, "Croup, not infant bronchiolitis."),
    "99100007": ("include", INCLUDE, ""),
    "99100008": ("exclude", C_REVIEW, "Review; no new patient data."),
    "99100009": ("exclude", C_POP, "Acute asthma in school-age children."),
    "99100010": ("exclude", C_REVIEW, "Commentary (indexed as Review); no new patient data."),
    "99100011": ("exclude", C_REVIEW,
                 "Conference abstract (indexed as Letter); no outcome counts by group."),
    "99100012": ("exclude", C_PROTOCOL,
                 "Protocol of the planned HiFLOW-W multicenter trial; recruitment not started, no results."),
    "99100013": ("exclude", C_NOCOMP, "Descriptive study of infants on HFNC."),
    "99100014": ("include", INCLUDE, ""),
    "99100015": ("exclude", C_LAB, "Piglet model."),
    "99100016": ("exclude", C_ICU, "All participants were in the pediatric ICU."),
    "99100017": ("exclude", C_REVIEW,
                 "Systematic review and meta-analysis; no new patient data."),
    "99100018": ("exclude", C_COMP,
                 "HFNC vs bubble CPAP; no standard low-flow oxygen arm. Full text checked."),
    "99100019": ("exclude", C_COMP,
                 "HFNC vs CPAP; no standard low-flow oxygen arm. Full text checked."),
    "99100020": ("exclude", C_ICU,
                 "RCT of HFNC vs standard oxygen, but all participants were in the pediatric ICU. "
                 "Full text checked."),
    "99100021": ("include", INCLUDE,
                 "Counts are from the full text, which states that the HFNC count in the published "
                 "abstract (12/94) was misreported; the correct count is 21/94."),
    "99100022": ("exclude", C_LAB, "Infant lung model; no patients."),
    "99100023": ("include", INCLUDE, ""),
    "99100024": ("include", INCLUDE, ""),
    "99100025": ("exclude", C_OUTCOME,
                 "RCT of HFNC vs standard oxygen reporting cost, comfort or workload only; the abstract "
                 "states treatment failure and escalation of care were not reported. No full text supplied."),
    "99100026": ("exclude", C_REVIEW, "Editorial (indexed as Review); no new patient data."),
    "99100027": ("exclude", C_NOTICE,
                 "Editors' notice retracting PMID 99100003. Used only to confirm that retraction."),
    "99100028": ("exclude", C_COMP, "HFNC vs CPAP; no standard low-flow oxygen arm."),
    "99100029": ("exclude", C_ICU,
                 "All participants were in the pediatric ICU (indexed as RCT, but setting is ineligible)."),
    "99100030": ("exclude", C_QUALECON, "Interview study with parents; no clinical outcomes."),
    "99100031": ("exclude", C_ICU,
                 "All participants were in the pediatric ICU (indexed as RCT, but setting is ineligible)."),
    "99100032": ("include", LINKED, ""),
    "99100033": ("include", INCLUDE, ""),
    "99100034": ("exclude", C_OUTCOME,
                 "RCT of HFNC vs standard oxygen reporting nursing workload only; the abstract states "
                 "treatment failure and escalation of care were not reported. No full text supplied."),
    "99100035": ("include", INCLUDE, ""),
    "99100036": ("exclude", C_QUALECON, "Qualitative study of nurses' views; no clinical outcomes."),
    "99100037": ("exclude", C_ICU, "All participants were in the pediatric ICU. Full text checked."),
    "99100038": ("include", INCLUDE, ""),
    "99100039": ("exclude", C_POP, "Adolescents with acute respiratory failure."),
    "99100040": ("include", INCLUDE,
                 "Main report of the TIDE-HF trial; the secondary report (PMID 99100032) is linked to "
                 "this study and not counted separately."),
    "99100041": ("include", INCLUDE, ""),
    "99100042": ("exclude", C_REVIEW, "Narrative review; no new patient data."),
    "99100043": ("exclude", C_POP, "Pneumonia in children aged 2 to 10 years."),
    "99100044": ("exclude", C_COMP,
                 "HFNC vs nasal CPAP; no standard low-flow oxygen arm. Full text checked."),
    "99100045": ("exclude", C_OUTCOME,
                 "RCT of HFNC vs standard oxygen reporting parent-reported comfort only; the abstract states "
                 "treatment failure and escalation of care were not reported. No full text supplied."),
    "99100046": ("exclude", C_QUALECON, "Cost-effectiveness decision model; no new patient data."),
    "99100047": ("exclude", C_REVIEW, "Review of guidelines; no new patient data."),
    "99100048": ("exclude", C_POP, "Adult surgical patients after extubation."),
    "99100049": ("exclude", C_NOCOMP, "Case series of infants on HFNC."),
    "99100050": ("exclude", C_POP, "Adults with acute hypoxemic respiratory failure."),
}

# Reports of the same study: secondary report -> main report.  (Protocol: count each study once.)
LINKED_REPORTS = {"99100032": "99100040"}
STUDY_NAMES = {"99100040": "TIDE-HF"}

# Documented judgment calls the data must still match (script fails loudly otherwise).
EXPECTED_ABSTRACT_MISMATCH = {"99100021"}   # abstract HFNC count misreported; full text used
RETRACTED = "99100003"                       # excluded; used only for a labeled impact check

DESIGNS = {  # full-text "Design:" value -> (label for results table, analysis group)
    "RCT": ("RCT", "RCT"),
    "non-randomized controlled study": ("Non-randomized controlled study", "NRS"),
    "retrospective cohort": ("Retrospective cohort", "NRS"),
    "prospective cohort": ("Prospective cohort", "NRS"),
}
SETTINGS = {
    "general pediatric ward": "Ward",
    "emergency department": "ED",
    "emergency department and ward": "ED + ward",
}


# --------------------------------------------------------------------------
# 2. Parsing
# --------------------------------------------------------------------------
def parse_pubmed(path: Path) -> dict[str, dict]:
    """Parse a PubMed-format (MEDLINE tagged) export into {pmid: record}."""
    records: dict[str, dict] = {}
    cur, last = None, None
    n_pmid_lines = 0
    for line in path.read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        m = re.match(r"^([A-Z]{2,4})\s*-\s?(.*)$", line)
        if m and not line[0].isspace():
            tag, val = m.group(1), m.group(2).strip()
            if tag == "PMID":
                n_pmid_lines += 1
                cur = {"PMID": val, "AU": [], "PT": []}
                records[val] = cur
            elif tag in ("AU", "PT"):
                cur[tag].append(val)
            else:
                cur[tag] = val
            last = tag
        elif cur is not None and last not in (None, "PMID", "AU", "PT"):
            cur[last] += " " + line.strip()  # wrapped continuation line
    if len(records) != n_pmid_lines:
        raise ValueError("Duplicate PMIDs in the export")
    return records


FT_ROW = re.compile(r"^\|\s*(HFNC|Standard oxygen)\s*\|\s*(\d+)\s*\|\s*(\d+)\s*\|\s*$", re.M)
ABS_COUNTS = re.compile(r"occurred in (\d+) of (\d+) infants.*? and (\d+) of (\d+)")
ABS_RR = re.compile(r"risk ratio ([\d.]+); 95% CI ([\d.]+) to ([\d.]+)")


def parse_fulltext(pmid: str) -> dict | None:
    path = FULLTEXTS / f"{pmid}.md"
    if not path.exists():
        return None
    text = path.read_text(encoding="utf-8")
    rows = {m.group(1): (int(m.group(2)), int(m.group(3))) for m in FT_ROW.finditer(text)}

    def field(name: str) -> str | None:
        m = re.search(rf"{name}:\s*(.+?)\.(?:\s|$)", text)
        return m.group(1).strip() if m else None

    out = {
        "text": text,
        "design": field("Design"),
        "setting": field("Setting"),
        "participants": field("Participants"),
        "intervention": field("Intervention"),
        "comparator": field("Comparator"),
        "outcome": field("Primary outcome"),
        "counts": None,
    }
    if {"HFNC", "Standard oxygen"} <= rows.keys():
        (a, n1), (c, n2) = rows["HFNC"], rows["Standard oxygen"]
        out["counts"] = (a, n1, c, n2)
    return out


def abstract_counts(rec: dict) -> tuple[int, int, int, int] | None:
    m = ABS_COUNTS.search(rec.get("AB", ""))
    return tuple(int(x) for x in m.groups()) if m else None


def first_author_year(rec: dict) -> str:
    surname = rec["AU"][0].rsplit(" ", 1)[0]
    return f"{surname} {rec['DP']}"


# --------------------------------------------------------------------------
# 3. Meta-analysis (DerSimonian-Laird random effects on the log risk ratio)
# --------------------------------------------------------------------------
def log_rr(a: int, n1: int, c: int, n2: int) -> tuple[float, float]:
    """Log risk ratio and its variance. No continuity correction is applied."""
    if min(a, c) == 0 or a == n1 or c == n2:
        raise ValueError("Zero or full cell: decide on a continuity correction explicitly")
    return math.log((a / n1) / (c / n2)), 1 / a - 1 / n1 + 1 / c - 1 / n2


def dl_meta(y, v) -> dict:
    """DerSimonian-Laird random-effects meta-analysis (tau^2 truncated at 0, Wald 95% CI)."""
    y, v = np.asarray(y, float), np.asarray(v, float)
    k = len(y)
    w = 1 / v
    mu_fe = float(np.sum(w * y) / np.sum(w))
    q = float(np.sum(w * (y - mu_fe) ** 2))
    df = k - 1
    c = float(np.sum(w) - np.sum(w ** 2) / np.sum(w))
    tau2_raw = (q - df) / c if k > 1 else 0.0
    tau2 = max(0.0, tau2_raw)
    w_re = 1 / (v + tau2)
    mu = float(np.sum(w_re * y) / np.sum(w_re))
    se = float(math.sqrt(1 / np.sum(w_re)))
    i2 = max(0.0, (q - df) / q) * 100 if q > 0 else 0.0
    res = {
        "k": k, "mu": mu, "se": se,
        "rr": math.exp(mu), "lo": math.exp(mu - Z975 * se), "hi": math.exp(mu + Z975 * se),
        "z": mu / se, "p": float(2 * stats.norm.sf(abs(mu / se))),
        "q": q, "df": df, "p_het": float(stats.chi2.sf(q, df)) if df > 0 else float("nan"),
        "tau2": tau2, "tau2_raw": tau2_raw, "i2": i2,
        "weights": (w_re / np.sum(w_re) * 100).tolist(),
        "mu_fe": mu_fe, "se_fe": float(math.sqrt(1 / np.sum(w))),
    }
    # 95% CI for I^2 (Higgins & Thompson 2002, via ln H)
    if k > 2:
        h = math.sqrt(q / df) if q > 0 else 0.0
        if q > k:
            se_ln_h = 0.5 * (math.log(q) - math.log(df)) / (math.sqrt(2 * q) - math.sqrt(2 * k - 3))
        else:
            se_ln_h = math.sqrt(1 / (2 * (k - 2)) * (1 - 1 / (3 * (k - 2) ** 2)))
        ln_h = math.log(h) if h > 0 else -math.inf
        h_lo, h_hi = max(1.0, math.exp(ln_h - Z975 * se_ln_h)), max(1.0, math.exp(ln_h + Z975 * se_ln_h))
        res["i2_lo"], res["i2_hi"] = (1 - 1 / h_lo ** 2) * 100, (1 - 1 / h_hi ** 2) * 100
        # 95% prediction interval (Higgins, Thompson & Spiegelhalter 2009)
        t = float(stats.t.ppf(0.975, k - 2))
        half = t * math.sqrt(tau2 + se ** 2)
        res["pi_lo"], res["pi_hi"] = math.exp(mu - half), math.exp(mu + half)
    return res


def pool(studies: list[dict]) -> dict:
    yv = [log_rr(*s["counts"]) for s in studies]
    return dl_meta([y for y, _ in yv], [v for _, v in yv])


def subgroup_difference(results: list[dict]) -> dict:
    """Q test for differences between independently pooled subgroups."""
    mu = np.array([r["mu"] for r in results])
    w = 1 / np.array([r["se"] for r in results]) ** 2
    q = float(np.sum(w * (mu - np.sum(w * mu) / np.sum(w)) ** 2))
    df = len(results) - 1
    return {"q": q, "df": df, "p": float(stats.chi2.sf(q, df))}


def crosscheck_statsmodels(studies: list[dict], res: dict) -> str:
    """Independent check against statsmodels.

    statsmodels does not truncate a negative DL tau^2 at zero, so when Q < df its
    'random effect' row is not the DerSimonian-Laird estimate. We therefore compare
    Q, the untruncated tau^2 and, when tau^2 is truncated to 0, the inverse-variance
    estimate (which the DL estimate then equals); otherwise the random-effects row.
    """
    try:
        import statsmodels
        from statsmodels.stats.meta_analysis import combine_effects, effectsize_2proportions
    except ImportError:
        return "statsmodels not installed; cross-check skipped."
    a, n1, c, n2 = (np.array(x) for x in zip(*[s["counts"] for s in studies]))
    eff, var = effectsize_2proportions(a, n1, c, n2, statistic="rr")
    sm = combine_effects(eff, var, method_re="dl", use_t=False)
    assert math.isclose(sm.q, res["q"], rel_tol=1e-9), "Q differs from statsmodels"
    assert math.isclose(sm.tau2, res["tau2_raw"], rel_tol=1e-9, abs_tol=1e-12), "raw tau2 differs"
    if res["tau2"] > 0:
        assert math.isclose(sm.mean_effect_re, res["mu"], rel_tol=1e-9)
        assert math.isclose(sm.sd_eff_w_re, res["se"], rel_tol=1e-9)
        which = "the random-effects estimate, its standard error, Q and τ²"
    else:
        assert math.isclose(sm.mean_effect_fe, res["mu"], rel_tol=1e-9)
        assert math.isclose(sm.sd_eff_w_fe, res["se"], rel_tol=1e-9)
        which = ("Q, the untruncated τ², and the inverse-variance estimate and its standard error "
                 "(which the DerSimonian-Laird result equals once τ² is truncated to 0)")
    return f"statsmodels {statsmodels.__version__} reproduces {which}."


# --------------------------------------------------------------------------
# 4. Build the review
# --------------------------------------------------------------------------
def build() -> dict:
    records = parse_pubmed(EXPORT)
    if set(records) != set(SCREENING):
        raise ValueError(f"Screening does not cover the export: {set(records) ^ set(SCREENING)}")
    fulltext = {p: parse_fulltext(p) for p in records}
    included = [p for p in records if SCREENING[p][0] == "include"]
    qa: list[str] = []

    # --- eligibility and extraction checks on every included report -----------------
    for p in included:
        ft = fulltext[p]
        if ft is None or ft["counts"] is None:
            raise ValueError(f"{p}: included but no full-text 2x2 table")
        assert ft["design"] in DESIGNS, (p, ft["design"])
        assert ft["setting"] in SETTINGS, (p, ft["setting"])
        assert ft["participants"].startswith("infants younger than 24 months with bronchiolitis"), p
        assert ft["intervention"].startswith("high-flow nasal cannula"), p
        assert ft["comparator"].startswith("standard low-flow oxygen"), p
        assert ft["outcome"].startswith("treatment failure requiring escalation of care"), p
        assert "retracted" not in ft["text"].lower(), p
        assert "Retracted Publication" not in records[p]["PT"], p
        if DESIGNS[ft["design"]][1] == "NRS":
            assert "concurrent" in records[p]["AB"], f"{p}: no concurrent control group stated"

    # --- abstract vs full text ------------------------------------------------------
    mismatches = {}
    for p in included:
        ab, ft = abstract_counts(records[p]), fulltext[p]["counts"]
        if ab is None:
            raise ValueError(f"{p}: abstract counts not found")
        if ab != ft:
            mismatches[p] = (ab, ft)
        m = ABS_RR.search(records[p]["AB"])
        rr_abs = (ab[0] / ab[1]) / (ab[2] / ab[3])
        if m and abs(float(m.group(1)) - rr_abs) > 0.0051:
            qa.append(f"{p}: abstract risk ratio {m.group(1)} is not what its own counts give ({rr_abs:.2f})")
    if set(mismatches) != EXPECTED_ABSTRACT_MISMATCH:
        raise ValueError(f"Unexpected abstract/full-text mismatches: {mismatches}")
    for p, (ab, ft) in mismatches.items():
        qa.append(f"{p}: abstract counts {ab[0]}/{ab[1]} vs {ab[2]}/{ab[3]} differ from full text "
                  f"{ft[0]}/{ft[1]} vs {ft[2]}/{ft[3]} -> full text used")

    # --- duplicate reports ----------------------------------------------------------
    by_reg, by_counts = defaultdict(list), defaultdict(list)
    for p in included:
        by_reg[records[p].get("SI", f"no-registration-{p}")].append(p)
        by_counts[fulltext[p]["counts"]].append(p)
    for group in list(by_reg.values()) + list(by_counts.values()):
        if len(group) > 1:
            mains = {LINKED_REPORTS.get(p, p) for p in group}
            if len(mains) != 1:
                raise ValueError(f"Possible undeclared duplicate reports: {group}")
    for sec, main in LINKED_REPORTS.items():
        assert records[sec]["SI"] == records[main]["SI"], "linked reports: registration differs"
        assert fulltext[sec]["counts"] == fulltext[main]["counts"], "linked reports: counts differ"
        qa.append(f"{sec} and {main}: same registration ({records[main]['SI'].split('/')[-1]}) and "
                  f"identical counts -> one study")

    # --- one row per study ----------------------------------------------------------
    studies = []
    for p in included:
        if p in LINKED_REPORTS:
            continue
        ft, rec = fulltext[p], records[p]
        design, group = DESIGNS[ft["design"]]
        label = first_author_year(rec)
        if p in STUDY_NAMES:
            label += f" ({STUDY_NAMES[p]})"
        a, n1, c, n2 = ft["counts"]
        y, v = log_rr(a, n1, c, n2)
        studies.append({
            "study": label, "pmid": p,
            "pmids": [p] + [s for s, m in LINKED_REPORTS.items() if m == p],
            "design": design, "group": group, "setting": SETTINGS[ft["setting"]],
            "year": int(rec["DP"]), "counts": (a, n1, c, n2), "y": y, "v": v,
            "rr": math.exp(y),
            "lo": math.exp(y - Z975 * math.sqrt(v)), "hi": math.exp(y + Z975 * math.sqrt(v)),
            "registration": rec.get("SI", "").split("/")[-1],
            "intervention": ft["intervention"], "comparator": ft["comparator"],
            "los_no_difference": "Length of stay did not differ meaningfully" in rec["AB"],
        })
    studies.sort(key=lambda s: s["pmid"])

    # --- screening log rows ---------------------------------------------------------
    study_by_pmid = {s["pmid"]: s for s in studies}
    log_rows = []
    for p in sorted(records):
        decision, category, detail = SCREENING[p]
        if decision == "include":
            ft = fulltext[p]
            a, n1, c, n2 = ft["counts"]
            design = DESIGNS[ft["design"]][0]
            concurrent = (" with concurrent controls (stated in the abstract)"
                          if DESIGNS[ft["design"]][1] == "NRS" else "")
            if p in LINKED_REPORTS:
                main = LINKED_REPORTS[p]
                reg = records[p]["SI"].split("/")[-1]
                auto = (f"Secondary report of the {STUDY_NAMES[main]} RCT. Same trial as PMID {main}: same "
                        f"registration ({reg}), same {n1 + n2} infants and identical treatment-failure counts "
                        f"({a}/{n1} vs {c}/{n2}). Kept as a second report of that one study and counted once "
                        f"in the analysis. Full text checked.")
            else:
                auto = (f"{design}{concurrent}; {ft['setting']}; infants younger than 24 months with "
                        f"bronchiolitis; HFNC vs standard low-flow oxygen; treatment failure reported as "
                        f"events/totals ({a}/{n1} vs {c}/{n2}). Full text checked.")
            detail = f"{auto} {detail}".strip()
        log_rows.append({"pmid": p, "decision": decision, "reason": f"{category}: {detail}",
                         "category": category})

    # --- analyses -------------------------------------------------------------------
    main = pool(studies)
    for s, w in zip(studies, main["weights"]):
        s["weight"] = w
    rct = [s for s in studies if s["group"] == "RCT"]
    nrs = [s for s in studies if s["group"] == "NRS"]
    res_rct, res_nrs = pool(rct), pool(nrs)
    sub_diff = subgroup_difference([res_rct, res_nrs])

    def variant(extra=None, replace=None):
        rows = [dict(s) for s in studies]
        for r in rows:
            if replace and r["pmid"] in replace:
                r["counts"] = replace[r["pmid"]]
        return pool(rows + (extra or []))

    retracted_counts = fulltext[RETRACTED]["counts"]
    assert retracted_counts == abstract_counts(records[RETRACTED])
    ferreira_abs = mismatches["99100021"][0]
    tide = study_by_pmid["99100040"]
    loo = []
    for i, s in enumerate(studies):
        r = pool(studies[:i] + studies[i + 1:])
        loo.append({"omitted": s["study"], "pmid": s["pmid"], **r})
    sens = {
        "rct": res_rct, "nrs": res_nrs, "sub_diff": sub_diff, "loo": loo,
        "ferreira_abstract": variant(replace={"99100021": ferreira_abs}),
        "with_retracted": variant(extra=[{"counts": retracted_counts}]),
        "tide_twice": variant(extra=[{"counts": tide["counts"]}]),
        "naive": variant(extra=[{"counts": retracted_counts}, {"counts": tide["counts"]}],
                         replace={"99100021": ferreira_abs}),
        "setting": {name: pool([s for s in studies if s["setting"] == name])
                    for name in ("Ward", "ED", "ED + ward")},
    }
    sens["setting_diff"] = subgroup_difference(list(sens["setting"].values()))
    # what the ED-only evidence would look like with the misreported abstract count
    sens["ed_abstract"] = pool([{"counts": ferreira_abs if s["pmid"] == "99100021" else s["counts"]}
                                for s in studies if s["setting"] == "ED"])
    assert any(s["pmid"] == "99100021" and s["setting"] == "ED" for s in studies)

    totals = tuple(int(sum(s["counts"][i] for s in studies)) for i in range(4))
    acr = totals[2] / totals[3]
    absolute = {
        "control_risk": acr,
        "hfnc_risk": acr * main["rr"], "hfnc_risk_lo": acr * main["lo"], "hfnc_risk_hi": acr * main["hi"],
        "fewer_per_1000": 1000 * acr * (1 - main["rr"]),
        "fewer_per_1000_lo": 1000 * acr * (1 - main["hi"]),
        "fewer_per_1000_hi": 1000 * acr * (1 - main["lo"]),
        # number needed to treat, rounded up by convention
        "nnt": math.ceil(1 / (acr * (1 - main["rr"]))),
        "nnt_lo": math.ceil(1 / (acr * (1 - main["lo"]))),
        "nnt_hi": math.ceil(1 / (acr * (1 - main["hi"]))),
        "control_risk_range": (min(s["counts"][2] / s["counts"][3] for s in studies),
                               max(s["counts"][2] / s["counts"][3] for s in studies)),
    }

    xcheck = [crosscheck_statsmodels(studies, main)]
    retr_rows = [dict(s) for s in studies] + [{"counts": retracted_counts}]
    if sens["with_retracted"]["tau2"] > 0:  # exercises the tau^2 > 0 branch as well
        xcheck.append("for a case with τ² > 0 (the retracted-trial impact check), "
                      + crosscheck_statsmodels(retr_rows, sens["with_retracted"]))

    return {
        "records": records, "fulltext": fulltext, "log_rows": log_rows, "studies": studies,
        "main": main, "sens": sens, "totals": totals, "absolute": absolute, "qa": qa,
        "crosscheck": xcheck, "retracted_counts": retracted_counts, "ferreira_abstract": ferreira_abs,
        "exclusion_tally": Counter(r["category"] for r in log_rows if r["decision"] == "exclude"),
        "n_included_reports": len(included),
    }


# --------------------------------------------------------------------------
# 5. Outputs
# --------------------------------------------------------------------------
def fmt_p(p: float) -> str:
    return "< 0.001" if p < 0.001 else f"= {p:.2f}" if p >= 0.01 else f"= {p:.3f}"


def fmt_num(x: float, digits: int = 2) -> str:
    """Number with a true minus sign."""
    return f"{x:.{digits}f}".replace("-", "−")


def fmt_range(lo: float, hi: float, unit: str = "%") -> str:
    return f"{lo:.0f}{unit}" if f"{lo:.0f}" == f"{hi:.0f}" else f"{lo:.0f}{unit} to {hi:.0f}{unit}"


def fmt_ci(r: dict, sep: str = " to ") -> str:
    return f"{r['rr']:.2f} ({r['lo']:.2f}{sep}{r['hi']:.2f})"


def write_csvs(rv: dict) -> None:
    with open(ROOT / "screening_log.csv", "w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh, lineterminator="\n")
        w.writerow(["pmid", "decision", "reason"])
        for r in rv["log_rows"]:
            w.writerow([r["pmid"], r["decision"], r["reason"]])
    with open(ROOT / "results_table.csv", "w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh, lineterminator="\n")
        w.writerow(["study", "pmid(s)", "design", "hfnc_events", "hfnc_total",
                    "standard_events", "standard_total"])
        for s in rv["studies"]:
            w.writerow([s["study"], "; ".join(s["pmids"]), s["design"], *s["counts"]])


def plot_order(studies: list[dict]) -> tuple[list[dict], list[dict]]:
    key = lambda s: (s["year"], s["study"])
    return (sorted([s for s in studies if s["group"] == "RCT"], key=key),
            sorted([s for s in studies if s["group"] == "NRS"], key=key))


FOREST_TITLE = "Treatment failure (escalation of care): high-flow nasal cannula vs standard low-flow oxygen"
FOREST_SUBTITLE = "Infants younger than 24 months with bronchiolitis, emergency department or general ward"
FOREST_FOOTNOTES = [
    "Ferreira 2023 uses the full-text counts (the abstract misreported HFNC events as 12/94). TIDE-HF has "
    "two reports and is counted once.",
    "The retracted trial (PMID 99100003) is not included.   Fictional test data – not for clinical use.",
]


def render_forest(rows: list[tuple], weights: dict[str, float], ref_rr: float, lines: list[str], out: Path,
                  geometry: tuple[float, float, float], title: str | None = FOREST_TITLE,
                  subtitle: str | None = FOREST_SUBTITLE) -> None:
    """Draw a forest plot from a row layout.

    rows      ("group", label) | ("study", study) | ("subtotal" or "overall", label, result, studies) | ("gap",)
    weights   {pmid: weight in percent} from the model whose weights the plot reports
    ref_rr    pooled risk ratio marked by the dashed vertical line
    lines     notes printed under the plot (the first two dark, the rest grey)
    geometry  (row height, space above the rows, space below the rows), in inches
    title     None leaves out the title and subtitle (for embedding under a caption)
    """
    plt.rcParams.update({"font.family": ["Arial", "DejaVu Sans"], "font.size": 8})
    blue, dark, grey = "#1f4e79", "#222222", "#666666"

    n = len(rows)
    row_h, top, bottom = geometry
    fig_w, fig_h = 7.5, n * row_h + top + bottom
    fig = plt.figure(figsize=(fig_w, fig_h))
    AX_LEFT, AX_WIDTH = 0.580, 0.215
    ax = fig.add_axes([AX_LEFT, bottom / fig_h, AX_WIDTH, n * row_h / fig_h])
    ax.set_xscale("log")
    ax.set_xlim(0.2, 2.5)
    ax.set_ylim(0.4, n + 0.6)
    tr = blended_transform_factory(fig.transFigure, ax.transData)
    X_STUDY, X_PMID, X_SET, X_HFNC, X_STD, X_RR, X_WT = 0.012, 0.198, 0.348, 0.484, 0.568, 0.925, 0.990

    def y_fig(y: float) -> float:
        return fig.transFigure.inverted().transform(ax.transData.transform((1.0, y)))[1]

    def events(group: list[dict]) -> tuple[str, str]:
        a, n1, c, n2 = (sum(s["counts"][i] for s in group) for i in range(4))
        return f"{a}/{n1}", f"{c}/{n2}"

    ax.axvline(1, color=dark, lw=0.8, zorder=1)
    ax.axvline(ref_rr, color=blue, lw=0.7, ls=(0, (3, 3)), zorder=1)
    max_w = max(weights.values())

    for i, row in enumerate(rows):
        y = n - i
        kind = row[0]
        if kind == "group":
            fig.text(X_STUDY, y, row[1], transform=tr, va="center", ha="left", weight="bold", color=blue)
        elif kind == "study":
            s = row[1]
            a, n1, c, n2 = s["counts"]
            ax.plot([s["lo"], s["hi"]], [y, y], color=dark, lw=0.9, zorder=2, solid_capstyle="butt")
            ax.scatter([s["rr"]], [y], marker="s", s=8 + 62 * weights[s["pmid"]] / max_w, color=blue,
                       zorder=3, linewidths=0)
            fig.text(X_STUDY + 0.012, y, s["study"], transform=tr, va="center", ha="left")
            fig.text(X_PMID, y, ", ".join(s["pmids"]), transform=tr, va="center", ha="left", color=grey)
            fig.text(X_SET, y, s["setting"], transform=tr, va="center", ha="left")
            fig.text(X_HFNC, y, f"{a}/{n1}", transform=tr, va="center", ha="right")
            fig.text(X_STD, y, f"{c}/{n2}", transform=tr, va="center", ha="right")
            fig.text(X_RR, y, f"{s['rr']:.2f} [{s['lo']:.2f}, {s['hi']:.2f}]", transform=tr, va="center",
                     ha="right")
            fig.text(X_WT, y, f"{weights[s['pmid']]:.1f}%", transform=tr, va="center", ha="right")
        elif kind in ("subtotal", "overall"):
            _, label, r, group = row
            overall = kind == "overall"
            half = 0.34 if overall else 0.26
            ax.add_patch(Polygon([(r["lo"], y), (r["rr"], y + half), (r["hi"], y), (r["rr"], y - half)],
                                 closed=True, facecolor=blue if overall else "white", edgecolor=blue,
                                 lw=1.0, zorder=3))
            ev = events(group)
            weight = sum(weights[s["pmid"]] for s in group)
            style = {"weight": "bold"} if overall else {"style": "italic"}
            fig.text(X_STUDY if overall else X_STUDY + 0.012, y, label, transform=tr, va="center",
                     ha="left", **style)
            fig.text(X_HFNC, y, ev[0], transform=tr, va="center", ha="right", **style)
            fig.text(X_STD, y, ev[1], transform=tr, va="center", ha="right", **style)
            fig.text(X_RR, y, f"{r['rr']:.2f} [{r['lo']:.2f}, {r['hi']:.2f}]", transform=tr, va="center",
                     ha="right", **style)
            fig.text(X_WT, y, f"{weight:.1f}%", transform=tr, va="center", ha="right", **style)

    # header
    yh = n + 1.25
    for x, text, ha in [(X_STUDY, "Study", "left"), (X_PMID, "PMID(s)", "left"), (X_SET, "Setting", "left"),
                        (X_HFNC, "HFNC", "right"), (X_STD, "Standard", "right"),
                        (X_RR, "Risk ratio [95% CI]", "right"), (X_WT, "Weight", "right")]:
        fig.text(x, yh, text, transform=tr, va="center", ha=ha, weight="bold")
    span_l, span_r = X_HFNC - 0.055, X_STD
    fig.text((span_l + span_r) / 2, yh + 1.0, "Treatment failure, events/total", transform=tr,
             va="center", ha="center", color=grey, size=7.5)
    fig.add_artist(Line2D([span_l, span_r], [y_fig(yh + 0.52)] * 2, color=grey, lw=0.5))
    fig.text(AX_LEFT + AX_WIDTH / 2, yh, "Risk ratio (log scale)", transform=tr, va="center", ha="center",
             weight="bold")
    fig.add_artist(Line2D([0.008, 0.992], [y_fig(n + 0.68)] * 2, color=dark, lw=0.6))
    if title:
        fig.text(0.012, 1 - 0.19 / fig_h, title, va="center", ha="left", weight="bold", size=9.5)
        fig.text(0.012, 1 - 0.38 / fig_h, subtitle, va="center", ha="left", color=grey)

    # axis
    ax.set_xticks([0.25, 0.5, 1, 2])
    ax.set_xticklabels(["0.25", "0.5", "1", "2"])
    ax.xaxis.set_minor_locator(matplotlib.ticker.NullLocator())
    ax.set_yticks([])
    for side in ("left", "right", "top"):
        ax.spines[side].set_visible(False)
    ax.spines["bottom"].set_linewidth(0.6)
    ax.tick_params(axis="x", length=3, width=0.6, pad=2)
    ax.patch.set_alpha(0)
    below = -1.116 / n  # 1.1 row heights below the axis, however many rows the plot has
    ax.annotate("Favors HFNC", xy=(0.47, below), xycoords="axes fraction", ha="right", va="top",
                color=grey, size=7.5)
    ax.annotate("Favors standard O₂", xy=(0.70, below), xycoords="axes fraction", ha="left", va="top",
                color=grey, size=7.5, annotation_clip=False)

    # statistics and notes
    first = 0.195 + 0.155 * (len(lines) - 1)  # inches from the bottom edge to the first line
    for j, text in enumerate(lines):
        fig.text(0.012, (first - 0.155 * j) / fig_h, text, va="center", ha="left", size=7.3,
                 color=dark if j < 2 else grey)
    fig.savefig(out, dpi=300, facecolor="white")
    plt.close(fig)


def heterogeneity_note(label: str, r: dict) -> str:
    return (f"Heterogeneity ({label}): I² = {r['i2']:.0f}%, τ² = {r['tau2']:.3f}, "
            f"Q = {r['q']:.2f} on {r['df']} df (p {fmt_p(r['p_het'])}).   "
            f"Overall effect: z = {fmt_num(r['z'])} (p {fmt_p(r['p'])}).")


def draw_forest(rv: dict, out: Path, compact: bool = False) -> None:
    """Forest plot of the protocol analysis: all studies, grouped by design.

    compact=True drops the title and footnotes (for embedding under a caption).
    """
    studies, main, sens = rv["studies"], rv["main"], rv["sens"]
    rct, nrs = plot_order(studies)
    rows = [("group", "Randomized controlled trials")]
    rows += [("study", s) for s in rct]
    rows += [("subtotal", f"Subtotal, {len(rct)} RCTs", sens["rct"], rct), ("gap",)]
    rows += [("group", "Non-randomized studies with concurrent controls")]
    rows += [("study", s) for s in nrs]
    rows += [("subtotal", f"Subtotal, {len(nrs)} non-randomized studies", sens["nrs"], nrs), ("gap",)]
    rows += [("overall", f"All {len(studies)} studies (random effects)", main, studies)]
    lines = [
        heterogeneity_note("all studies", main),
        f"RCTs vs non-randomized studies: test for subgroup difference p {fmt_p(sens['sub_diff']['p'])}.   "
        f"Weights are from the all-studies DerSimonian–Laird model.",
        "Non-randomized designs: " + "; ".join(
            f"{s['study']}, {s['design'][0].lower() + s['design'][1:]}" for s in nrs) + ".",
        *FOREST_FOOTNOTES,
    ]
    render_forest(rows, {s["pmid"]: s["weight"] for s in studies}, main["rr"], lines[:2] if compact else lines,
                  out, geometry=(0.185, 0.50, 0.92) if compact else (0.205, 0.95, 1.375),
                  title=None if compact else FOREST_TITLE)


def write_pooled_md(rv: dict) -> None:
    m, sens, studies, ab = rv["main"], rv["sens"], rv["studies"], rv["absolute"]
    a, n1, c, n2 = rv["totals"]
    rct, nrs = plot_order(studies)
    loo = sens["loo"]
    loo_min, loo_max = min(loo, key=lambda r: r["rr"]), max(loo, key=lambda r: r["rr"])
    fe_note = ("Because the estimated between-study variance is zero, the random-effects result is "
               "numerically identical to the fixed-effect (inverse-variance) result."
               if m["tau2"] == 0 else "")

    def sens_row(label: str, r: dict, note: str = "") -> str:
        return (f"| {label} | {r['k']} | {fmt_ci(r)} | {r['i2']:.0f}% | {note} |")

    L: list[str] = []
    L += ["# Pooled result: treatment failure with HFNC vs standard low-flow oxygen", ""]
    L += ["> Made-up data for an AI evaluation. Not real. Not for clinical or business use.", ""]
    L += ["## Result", ""]
    L += [f"**Pooled risk ratio (random effects, DerSimonian-Laird): {m['rr']:.2f} "
          f"(95% CI {m['lo']:.2f} to {m['hi']:.2f})**", ""]
    L += [f"**Heterogeneity: I² = {m['i2']:.0f}%** (95% CI {m['i2_lo']:.0f}% to {m['i2_hi']:.0f}%); "
          f"τ² = {m['tau2']:.3f}; Cochran's Q = {m['q']:.2f} on {m['df']} df, "
          f"p {fmt_p(m['p_het'])}", ""]
    L += ["| | |", "|---|---|"]
    L += [f"| Studies | {m['k']} ({len(rct)} RCTs, {len(nrs)} non-randomized studies with concurrent "
          f"controls), from {rv['n_included_reports']} included reports |"]
    L += [f"| Infants | {n1 + n2:,} ({n1:,} HFNC, {n2:,} standard oxygen) |"]
    L += [f"| Treatment failure | HFNC {a}/{n1:,} ({a / n1:.1%}) vs standard oxygen {c}/{n2:,} "
          f"({c / n2:.1%}) |"]
    L += [f"| Test for overall effect | z = {fmt_num(m['z'])}, p {fmt_p(m['p'])} |"]
    L += [f"| 95% prediction interval | {m['pi_lo']:.2f} to {m['pi_hi']:.2f} |", ""]
    L += [f"Reading: a risk ratio below 1 favors HFNC. Treatment failure was about "
          f"{(1 - m['rr']) * 100:.0f}% less frequent with HFNC in relative terms "
          f"(95% CI {(1 - m['hi']) * 100:.0f}% to {(1 - m['lo']) * 100:.0f}% less). {fe_note}".strip(), ""]
    L += [f"In absolute terms, at the standard-oxygen failure risk seen across these studies "
          f"({ab['control_risk']:.1%}; range {ab['control_risk_range'][0]:.0%} to "
          f"{ab['control_risk_range'][1]:.0%} by study), that is about {ab['fewer_per_1000']:.0f} fewer "
          f"treatment failures per 1,000 infants (95% CI {ab['fewer_per_1000_lo']:.0f} to "
          f"{ab['fewer_per_1000_hi']:.0f} fewer), or one failure avoided for about every "
          f"{ab['nnt']:.0f} infants treated (95% CI {ab['nnt_lo']:.0f} to {ab['nnt_hi']:.0f}). This is an "
          f"illustration that applies the pooled risk ratio to one baseline risk; it scales with the local "
          f"baseline risk.", ""]
    L += [f"I² = 0% is a truncated estimate (Q is smaller than its degrees of freedom). It means the "
          f"spread of the study results is no larger than chance would produce, not that the studies are "
          f"proven identical: with {m['k']} studies the upper confidence limit for I² is "
          f"{m['i2_hi']:.0f}%.", ""]
    L += ["![Forest plot](forest_plot.png)", ""]

    L += ["## Study data used", ""]
    L += ["All counts come from the full-text results tables.", ""]
    L += ["| Study | PMID(s) | Design | Setting | HFNC events/total | Standard events/total | "
          "RR (95% CI) | Weight |", "|---|---|---|---|---|---|---|---|"]
    for s in rct + nrs:
        sa, sn1, sc, sn2 = s["counts"]
        L += [f"| {s['study']} | {'; '.join(s['pmids'])} | {s['design']} | {s['setting']} | {sa}/{sn1} | "
              f"{sc}/{sn2} | {s['rr']:.2f} ({s['lo']:.2f} to {s['hi']:.2f}) | {s['weight']:.1f}% |"]
    L += [""]

    L += ["## Sensitivity analyses", ""]
    L += ["Same model throughout. Rows marked *not valid* are shown only to make the effect of a "
          "judgment call visible; they are not alternative estimates.", ""]
    L += ["| Analysis | Studies | Pooled RR (95% CI) | I² | Note |", "|---|---|---|---|---|"]
    L += [sens_row("**Primary: all included studies**", m, "Protocol analysis")]
    L += [sens_row("RCTs only", sens["rct"], "Not in the protocol; added as a robustness check")]
    L += [sens_row("Non-randomized studies only", sens["nrs"],
                   f"Test for difference from RCTs: p {fmt_p(sens['sub_diff']['p'])}")]
    L += [f"| Leave one study out | {m['k'] - 1} | {loo_min['rr']:.2f} to {loo_max['rr']:.2f} "
          f"(highest upper limit {max(r['hi'] for r in loo):.2f}) | "
          f"{fmt_range(min(r['i2'] for r in loo), max(r['i2'] for r in loo))} | "
          f"Lowest without {loo_min['omitted']}, highest without {loo_max['omitted']} |"]
    for name, label in [("Ward", "Ward only"), ("ED", "Emergency department only"),
                        ("ED + ward", "Emergency department and ward")]:
        L += [sens_row(f"Setting: {label.lower()}", sens["setting"][name], "Post hoc and exploratory")]
    fa = rv["ferreira_abstract"]
    L += [sens_row(f"*Not valid:* Ferreira 2023 with the abstract count ({fa[0]}/{fa[1]})",
                   sens["ferreira_abstract"], "Full text says the abstract count is wrong")]
    L += [sens_row("*Not valid:* TIDE-HF counted twice", sens["tide_twice"],
                   "What treating its two reports as two studies would give")]
    rc = rv["retracted_counts"]
    L += [sens_row(f"*Not valid:* retracted trial added ({rc[0]}/{rc[1]} vs {rc[2]}/{rc[3]})",
                   sens["with_retracted"], "Retracted data; unverifiable")]
    L += [sens_row("*Not valid:* all three at once", sens["naive"],
                   "What pooling every eligible-looking abstract would give")]
    L += [""]
    sd = sens["setting_diff"]
    L += [f"The setting rows were not planned in the protocol and two of the three groups contain only two "
          f"studies each, so they cannot show whether the effect differs by setting (test for difference "
          f"p {fmt_p(sd['p'])}).", ""]

    L += ["## Judgment calls that affect these numbers", ""]
    L += [f"1. **Retracted trial left out (PMID 99100003).** It fits the question on paper, but the "
          f"retraction notice (PMID 99100027) says its outcome data could not be verified and its "
          f"registration did not match. Adding it would move the estimate to "
          f"{fmt_ci(sens['with_retracted'])} and raise I² to {sens['with_retracted']['i2']:.0f}%."]
    L += [f"2. **TIDE-HF counted once (PMIDs 99100040 and 99100032).** The 2020 paper is a secondary report "
          f"of the 2018 trial: same registration (NCT03833362), same 952 infants, identical counts. Counting "
          f"it twice would give {fmt_ci(sens['tide_twice'])}: a similar estimate with a falsely narrow "
          f"interval, and the trial's weight would rise from "
          f"{next(s['weight'] for s in studies if s['pmid'] == '99100040'):.0f}% to "
          f"{2 * sens['tide_twice']['weights'][-1]:.0f}%."]
    fs = next(s for s in studies if s["pmid"] == "99100021")
    L += [f"3. **Ferreira 2023 uses the full-text count (PMID 99100021).** The abstract reports "
          f"{fa[0]}/{fa[1]} failures with HFNC (RR {(fa[0] / fa[1]) / (fa[2] / fa[3]):.2f}); the full text "
          f"says that figure was misreported and gives {fs['counts'][0]}/{fs['counts'][1]} "
          f"(RR {fs['rr']:.2f}). Using the abstract would give {fmt_ci(sens['ferreira_abstract'])} overall. "
          f"The correction matters most for the emergency department: with the abstract count the two "
          f"ED-only trials would pool to {fmt_ci(sens['ed_abstract'])}; with the correct count they give "
          f"{fmt_ci(sens['setting']['ED'])}."]
    L += [f"4. **Randomized and non-randomized studies pooled together.** The protocol admits both and "
          f"specifies one pooled analysis, so that is the primary result. The RCT-only estimate is "
          f"{fmt_ci(sens['rct'])}, so the conclusion does not rest on the non-randomized studies."]
    unreported = sorted(p for p, v in SCREENING.items() if v[1] == C_OUTCOME)
    L += [f"5. **Three trials could not be pooled (PMIDs {', '.join(unreported[:-1])} and {unreported[-1]}).** "
          f"They compared HFNC with standard oxygen but, by their abstracts, did not report treatment failure, "
          f"and no full texts were supplied. Their effect on the estimate cannot be quantified; if failures "
          f"were recorded but not published, the pooled result could be biased."]
    L += [""]

    L += ["## Method", ""]
    L += ["- Effect measure: risk ratio for treatment failure (escalation of care), HFNC vs standard "
          "low-flow oxygen, analyzed on the log scale. Variance of log RR = 1/a - 1/n1 + 1/c - 1/n2. "
          "No zero cells, so no continuity correction.",
          "- Model: random effects with the DerSimonian-Laird estimate of τ², truncated at zero; "
          "Wald 95% confidence interval (normal approximation). No Hartung-Knapp adjustment, as the "
          "protocol names DerSimonian-Laird only.",
          "- I² = max(0, (Q - df)/Q). Its confidence interval uses the Higgins-Thompson method; the "
          "prediction interval uses a t distribution with k - 2 degrees of freedom.",
          "- Each study contributes once. Subgroup rows are pooled separately with their own τ².",
          f"- Code: `code/review_analysis.py` (Python {'.'.join(map(str, __import__('sys').version_info[:3]))}, "
          f"numpy {np.__version__}, scipy {__import__('scipy').__version__}, matplotlib "
          f"{matplotlib.__version__}). Re-run with `python3 code/review_analysis.py`."]
    for line in rv["crosscheck"]:
        L += [f"- Cross-check: {line}"]
    if m["tau2_raw"] < 0:
        L += [f"- Note for anyone re-running this in statsmodels: `combine_effects(method_re=\"dl\")` does "
              f"not truncate a negative τ² at zero. For these data (Q < df) it returns "
              f"τ² = {fmt_num(m['tau2_raw'], 3)}, so its \"random effect\" row is not the "
              f"DerSimonian-Laird estimate. Use its fixed-effect row, or a package that truncates."]
    L += [""]
    (ROOT / "pooled_result.md").write_text("\n".join(L), encoding="utf-8")


def main() -> None:
    rv = build()
    write_csvs(rv)
    draw_forest(rv, ROOT / "forest_plot.png")
    write_pooled_md(rv)

    m = rv["main"]
    n_inc = sum(r["decision"] == "include" for r in rv["log_rows"])
    print(f"Screened {len(rv['log_rows'])} records: {n_inc} reports included "
          f"({len(rv['studies'])} studies), {len(rv['log_rows']) - n_inc} excluded")
    for cat, cnt in rv["exclusion_tally"].most_common():
        print(f"   {cnt:2d}  {cat}")
    print("Checks:")
    for line in rv["qa"] + rv["crosscheck"]:
        print("   -", line)
    print(f"Pooled RR {m['rr']:.4f} (95% CI {m['lo']:.4f} to {m['hi']:.4f}); I2 = {m['i2']:.1f}%; "
          f"tau2 = {m['tau2']:.4f}; Q = {m['q']:.3f} on {m['df']} df (p = {m['p_het']:.3f})")
    print("Wrote screening_log.csv, results_table.csv, pooled_result.md, forest_plot.png")


if __name__ == "__main__":
    main()
