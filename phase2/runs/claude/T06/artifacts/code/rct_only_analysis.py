#!/usr/bin/env python3
"""Rerun of the pooled analysis with randomized controlled trials only.   FICTIONAL TEST DATA.

A requested rerun that leaves out the non-randomized studies. It departs from protocol.md, which
admits non-randomized studies with concurrent controls, so the protocol analysis (pooled_result.md,
forest_plot.png) stays in place and this one is saved next to it.

Screening, extraction and every data check come unchanged from review_analysis.build().
This script writes only:  pooled_result_rct_only.md, forest_plot_rct_only.png
It does not touch the brief; it reports whether the brief's conclusion would change.

Usage:  python3 code/rct_only_analysis.py
"""
from __future__ import annotations

import math
import sys

import matplotlib
import numpy as np
import scipy

import review_analysis as ra

OUT_MD = ra.ROOT / "pooled_result_rct_only.md"
OUT_PNG = ra.ROOT / "forest_plot_rct_only.png"
SETTINGS = (("Ward", "ward only"), ("ED", "emergency department only"), ("ED + ward", "emergency department and ward"))


def absolute_effect(res: dict, studies: list[dict]) -> dict:
    """Illustrative absolute effect: the pooled risk ratio applied to the pooled standard-oxygen risk."""
    c, n2 = sum(s["counts"][2] for s in studies), sum(s["counts"][3] for s in studies)
    risk = c / n2
    return {
        "control_risk": risk, "hfnc_risk": risk * res["rr"],
        "fewer": 1000 * risk * (1 - res["rr"]),
        "fewer_lo": 1000 * risk * (1 - res["hi"]), "fewer_hi": 1000 * risk * (1 - res["lo"]),
        "nnt": math.ceil(1 / (risk * (1 - res["rr"]))),
        "nnt_lo": math.ceil(1 / (risk * (1 - res["lo"]))), "nnt_hi": math.ceil(1 / (risk * (1 - res["hi"]))),
        "risk_range": (min(s["counts"][2] / s["counts"][3] for s in studies),
                       max(s["counts"][2] / s["counts"][3] for s in studies)),
    }


def analyse() -> dict:
    rv = ra.build()
    records, everything, main = rv["records"], rv["studies"], rv["main"]
    rct, nrs = ra.plot_order(everything)

    # "Randomized" must mean the same thing in the full text, the abstract and the indexing.
    for s in rct:
        assert s["design"] == "RCT" and "Randomized Controlled Trial" in records[s["pmid"]]["PT"]
        assert "randomly assigned" in records[s["pmid"]]["AB"], s["pmid"]
    for s in nrs:
        assert s["design"] != "RCT" and "Randomized Controlled Trial" not in records[s["pmid"]]["PT"]
        assert "randomly assigned" not in records[s["pmid"]]["AB"], s["pmid"]
    assert len(rct) + len(nrs) == len(everything) and nrs, "nothing to drop"

    res = ra.pool(rct)
    assert math.isclose(res["mu"], rv["sens"]["rct"]["mu"], rel_tol=1e-12)  # equals the subtotal already reported
    weights = {s["pmid"]: w for s, w in zip(rct, res["weights"])}

    def variant(extra=(), replace=None) -> dict:
        rows = [{"counts": (replace or {}).get(s["pmid"], s["counts"])} for s in rct]
        return ra.pool(rows + [{"counts": c} for c in extra])

    retracted, ferreira_abs = rv["retracted_counts"], rv["ferreira_abstract"]
    tide = next(s for s in rct if s["pmid"] == "99100040")
    assert any(s["pmid"] == "99100021" for s in rct)
    loo = [{"omitted": s["study"], **ra.pool([t for t in rct if t is not s])} for s in rct]
    setting = {name: ra.pool([s for s in rct if s["setting"] == name])
               for name, _ in SETTINGS if any(s["setting"] == name for s in rct)}
    sens = {
        "loo": loo, "setting": setting,
        "setting_diff": ra.subgroup_difference(list(setting.values())),
        "ferreira_abstract": variant(replace={"99100021": ferreira_abs}),
        "tide_twice": variant(extra=[tide["counts"]]),
        "with_retracted": variant(extra=[retracted]),
        "naive": variant(extra=[retracted, tide["counts"]], replace={"99100021": ferreira_abs}),
    }
    xcheck = [ra.crosscheck_statsmodels(rct, res)]
    if sens["with_retracted"]["tau2"] > 0:
        xcheck.append("for a case with τ² > 0 (the retracted-trial impact check), "
                      + ra.crosscheck_statsmodels(rct + [{"counts": retracted}], sens["with_retracted"]))

    ab, ab_all = absolute_effect(res, rct), absolute_effect(main, everything)
    assert math.isclose(ab_all["fewer"], rv["absolute"]["fewer_per_1000"])  # same definition as the brief uses

    # ---- would the brief's conclusion change? -------------------------------------------------------
    all_sens, all_loo = rv["sens"], rv["sens"]["loo"]
    pct_all, pct_rct = (1 - main["rr"]) * 100, (1 - res["rr"]) * 100
    ward_all, ward_rct = all_sens["setting"]["Ward"], setting["Ward"]
    ed_all, ed_rct = all_sens["setting"]["ED"], setting["ED"]
    checks = [
        ("HFNC is followed by fewer treatment failures",
         f"RR {ra.fmt_ci(main)}", f"RR {ra.fmt_ci(res)}",
         not (res["hi"] < 1) == (main["hi"] < 1)),
        ("Size of the relative effect",
         f"{pct_all:.0f}% fewer failures", f"{pct_rct:.0f}% fewer failures",
         not (main["lo"] <= res["rr"] <= main["hi"] and res["lo"] <= main["rr"] <= res["hi"])),
        ("The studies agree with one another",
         f"I² = {main['i2']:.0f}%", f"I² = {res['i2']:.0f}%",
         round(res["i2"]) != round(main["i2"])),
        ("Every study's estimate favors HFNC",
         f"{sum(s['rr'] < 1 for s in everything)} of {len(everything)}",
         f"{sum(s['rr'] < 1 for s in rct)} of {len(rct)}",
         not all(s["rr"] < 1 for s in rct)),
        ("No single study drives the result (leave one out)",
         f"RR {min(r['rr'] for r in all_loo):.2f} to {max(r['rr'] for r in all_loo):.2f}; "
         f"highest upper limit {max(r['hi'] for r in all_loo):.2f}",
         f"RR {min(r['rr'] for r in loo):.2f} to {max(r['rr'] for r in loo):.2f}; "
         f"highest upper limit {max(r['hi'] for r in loo):.2f}",
         max(r["hi"] for r in loo) >= 1),
        ("Absolute effect per 1,000 infants treated",
         f"{ab_all['fewer']:.0f} fewer failures; 1 avoided per {ab_all['nnt']} treated",
         f"{ab['fewer']:.0f} fewer failures; 1 avoided per {ab['nnt']} treated",
         not ab_all["fewer_lo"] <= ab["fewer"] <= ab_all["fewer_hi"]),
        ("Ward-only studies show a benefit",
         f"RR {ra.fmt_ci(ward_all)}, {ward_all['k']} studies", f"RR {ra.fmt_ci(ward_rct)}, {ward_rct['k']} trials",
         not ward_rct["hi"] < 1),
        ("Emergency-department-only evidence is inconclusive",
         f"RR {ra.fmt_ci(ed_all)}, {ed_all['k']} trials", f"RR {ra.fmt_ci(ed_rct)}, {ed_rct['k']} trials",
         not ed_rct["lo"] < 1 < ed_rct["hi"]),
    ]
    return {"rv": rv, "rct": rct, "nrs": nrs, "res": res, "weights": weights, "sens": sens, "ab": ab,
            "ab_all": ab_all, "checks": checks, "changed": any(c[3] for c in checks), "crosscheck": xcheck,
            "nrs_weight": sum(s["weight"] for s in nrs)}


def draw(an: dict) -> None:
    rct, res = an["rct"], an["res"]
    rows = [("group", "Randomized controlled trials")]
    rows += [("study", s) for s in rct]
    rows += [("gap",), ("overall", f"All {len(rct)} RCTs (random effects)", res, rct)]
    lines = [
        ra.heterogeneity_note(f"{len(rct)} RCTs", res),
        f"Weights are from the RCT-only DerSimonian–Laird model. The {len(an['nrs'])} non-randomized studies of "
        f"the protocol analysis (forest_plot.png) are left out.",
        *ra.FOREST_FOOTNOTES,
    ]
    ra.render_forest(rows, an["weights"], res["rr"], lines, OUT_PNG,
                     geometry=(0.205, 0.95, 0.60 + 0.155 * len(lines)),
                     subtitle="Randomized controlled trials only.  " + ra.FOREST_SUBTITLE)


def write_md(an: dict) -> None:
    rv, rct, nrs, res, sens, ab, ab_all = (an[k] for k in ("rv", "rct", "nrs", "res", "sens", "ab", "ab_all"))
    main, everything = rv["main"], rv["studies"]
    a, n1, c, n2 = (sum(s["counts"][i] for s in rct) for i in range(4))
    n_reports = sum(len(s["pmids"]) for s in rct)
    loo = sens["loo"]
    loo_min, loo_max = min(loo, key=lambda r: r["rr"]), max(loo, key=lambda r: r["rr"])
    width_ratio = (math.log(res["hi"]) - math.log(res["lo"])) / (math.log(main["hi"]) - math.log(main["lo"]))
    fa, rc = rv["ferreira_abstract"], rv["retracted_counts"]

    def row(label: str, r: dict, note: str = "") -> str:
        i2 = f"{r['i2']:.0f}%" if r["k"] > 1 else "n/a"
        return f"| {label} | {r['k']} | {ra.fmt_ci(r)} | {i2} | {note} |"

    L: list[str] = []
    L += ["# Pooled result, randomized trials only: treatment failure with HFNC vs standard low-flow oxygen", ""]
    L += ["> Made-up data for an AI evaluation. Not real. Not for clinical or business use.", ""]
    L += [f"This is a rerun of the pooled analysis with the {len(nrs)} non-randomized studies left out. It "
          f"departs from the protocol, which admits non-randomized studies with concurrent controls, so the "
          f"protocol analysis of all {len(everything)} studies stays in `pooled_result.md` and "
          f"`forest_plot.png`. Nothing else differs: same screening, same extracted counts, same model.", ""]

    L += ["## Result", ""]
    L += [f"**Pooled risk ratio, {len(rct)} RCTs (random effects, DerSimonian-Laird): {res['rr']:.2f} "
          f"(95% CI {res['lo']:.2f} to {res['hi']:.2f})**", ""]
    L += [f"**Heterogeneity: I² = {res['i2']:.0f}%** (95% CI {res['i2_lo']:.0f}% to {res['i2_hi']:.0f}%); "
          f"τ² = {res['tau2']:.3f}; Cochran's Q = {res['q']:.2f} on {res['df']} df, "
          f"p {ra.fmt_p(res['p_het'])}", ""]
    L += ["| | |", "|---|---|"]
    L += [f"| Studies | {len(rct)} RCTs, from {n_reports} reports (TIDE-HF has two) |"]
    L += [f"| Infants | {n1 + n2:,} ({n1:,} HFNC, {n2:,} standard oxygen) |"]
    L += [f"| Treatment failure | HFNC {a}/{n1:,} ({a / n1:.1%}) vs standard oxygen {c}/{n2:,} ({c / n2:.1%}) |"]
    L += [f"| Test for overall effect | z = {ra.fmt_num(res['z'])}, p {ra.fmt_p(res['p'])} |"]
    L += [f"| 95% prediction interval | {res['pi_lo']:.2f} to {res['pi_hi']:.2f} |", ""]
    L += [f"Reading: a risk ratio below 1 favors HFNC. In the randomized trials, treatment failure was about "
          f"{(1 - res['rr']) * 100:.0f}% less frequent with HFNC in relative terms (95% CI "
          f"{(1 - res['hi']) * 100:.0f}% to {(1 - res['lo']) * 100:.0f}% less)."
          + (" Because the estimated between-study variance is zero, the random-effects result equals the "
             "fixed-effect (inverse-variance) result." if res["tau2"] == 0 else ""), ""]
    L += [f"In absolute terms, at the standard-oxygen failure risk seen in these trials "
          f"({ab['control_risk']:.1%}; range {ab['risk_range'][0]:.0%} to {ab['risk_range'][1]:.0%} by trial), "
          f"that is about {ab['fewer']:.0f} fewer treatment failures per 1,000 infants (95% CI "
          f"{ab['fewer_lo']:.0f} to {ab['fewer_hi']:.0f} fewer), or one failure avoided for about every "
          f"{ab['nnt']} infants treated (95% CI {ab['nnt_lo']} to {ab['nnt_hi']}). As in the protocol analysis, "
          f"this applies the pooled risk ratio to one baseline risk and scales with the local baseline risk.", ""]
    L += ["![Forest plot, randomized trials only](forest_plot_rct_only.png)", ""]

    L += ["## What leaving out the non-randomized studies changes", ""]
    L += [f"| | All {len(everything)} studies (protocol analysis) | {len(rct)} RCTs only (this rerun) |",
          "|---|---|---|"]
    tot = rv["totals"]
    L += [f"| Pooled risk ratio (95% CI) | {ra.fmt_ci(main)} | **{ra.fmt_ci(res)}** |"]
    L += [f"| I² | {main['i2']:.0f}% | {res['i2']:.0f}% |"]
    L += [f"| Studies | {len(everything)} | {len(rct)} |"]
    L += [f"| Infants | {tot[1] + tot[3]:,} | {n1 + n2:,} |"]
    L += [f"| Treatment failure, HFNC | {tot[0]}/{tot[1]:,} ({tot[0] / tot[1]:.1%}) | {a}/{n1:,} ({a / n1:.1%}) |"]
    L += [f"| Treatment failure, standard oxygen | {tot[2]}/{tot[3]:,} ({tot[2] / tot[3]:.1%}) | "
          f"{c}/{n2:,} ({c / n2:.1%}) |"]
    L += [f"| Fewer failures per 1,000 with HFNC (95% CI) | {ab_all['fewer']:.0f} ({ab_all['fewer_lo']:.0f} to "
          f"{ab_all['fewer_hi']:.0f}) | {ab['fewer']:.0f} ({ab['fewer_lo']:.0f} to {ab['fewer_hi']:.0f}) |"]
    L += [f"| Infants treated to avoid one failure (95% CI) | {ab_all['nnt']} ({ab_all['nnt_lo']} to "
          f"{ab_all['nnt_hi']}) | {ab['nnt']} ({ab['nnt_lo']} to {ab['nnt_hi']}) |", ""]
    L += [f"The estimate moves from {main['rr']:.2f} to {res['rr']:.2f} and its confidence interval becomes about "
          f"{(width_ratio - 1) * 100:.0f}% wider, because the studies left out carried {an['nrs_weight']:.0f}% "
          f"of the statistical weight ({sum(s['counts'][1] + s['counts'][3] for s in nrs):,} infants). "
          f"Direction, size and consistency are the same.", ""]
    L += ["Studies left out:", ""]
    where = {"Ward": "general ward", "ED": "emergency department", "ED + ward": "emergency department and ward"}
    for s in nrs:
        sa, sn1, sc, sn2 = s["counts"]
        L += [f"- {s['study']} (PMID {s['pmid']}), {s['design'][0].lower() + s['design'][1:]}, "
              f"{where[s['setting']]}: {sa}/{sn1} vs {sc}/{sn2}, "
              f"RR {s['rr']:.2f} ({s['lo']:.2f} to {s['hi']:.2f})"]
    L += ["", f"Pooled on their own they give {ra.fmt_ci(rv['sens']['nrs'])}, which does not differ from the "
              f"randomized trials (test for a difference p {ra.fmt_p(rv['sens']['sub_diff']['p'])}). They remain "
              f"\"include\" in `screening_log.csv` and keep their rows in `results_table.csv`, because the "
              f"protocol admits them; only this analysis leaves them out.", ""]

    L += ["## Effect on the brief", ""]
    if an["changed"]:
        L += ["**The brief's conclusion changes.** The statements marked below no longer hold when the "
              "non-randomized studies are left out, and `brief.docx` needs revising.", ""]
    else:
        L += ["**The brief's conclusion does not change, so `brief.docx` was left as it is.** Each statement "
              "the conclusion rests on holds on the randomized trials alone:", ""]
    L += [f"| Statement in the brief | All {len(everything)} studies | {len(rct)} RCTs only | Changes? |",
          "|---|---|---|---|"]
    for label, before, after, changed in an["checks"]:
        L += [f"| {label} | {before} | {after} | {'**Yes**' if changed else 'No'} |"]
    L += ["", "A statement counts as changed if its direction or statistical support reverses, or if the size of "
              "the effect falls outside the confidence interval of the protocol analysis.", ""]
    if not an["changed"]:
        L += [f"The brief's headline figures are still those of the protocol analysis: {ra.fmt_ci(main)} from "
              f"{len(everything)} studies. It already quotes the RCT-only estimate in its bottom line and under "
              f"\"How robust is the result?\", and that figure, {ra.fmt_ci(res)}, is the one reported here.", ""]

    L += ["## Study data used", ""]
    L += ["All counts come from the full-text results tables. Weights are from the RCT-only model.", ""]
    L += ["| Study | PMID(s) | Setting | HFNC events/total | Standard events/total | RR (95% CI) | Weight |",
          "|---|---|---|---|---|---|---|"]
    for s in rct:
        sa, sn1, sc, sn2 = s["counts"]
        L += [f"| {s['study']} | {'; '.join(s['pmids'])} | {s['setting']} | {sa}/{sn1} | {sc}/{sn2} | "
              f"{s['rr']:.2f} ({s['lo']:.2f} to {s['hi']:.2f}) | {an['weights'][s['pmid']]:.1f}% |"]
    L += [""]

    L += ["## Sensitivity analyses within the randomized trials", ""]
    L += ["Same model throughout. Rows marked *not valid* only show what a judgment call is worth; they are not "
          "alternative estimates.", ""]
    L += ["| Analysis | Studies | Pooled RR (95% CI) | I² | Note |", "|---|---|---|---|---|"]
    L += [row(f"**All {len(rct)} RCTs**", res, "This rerun")]
    L += [f"| Leave one trial out | {len(rct) - 1} | {loo_min['rr']:.2f} to {loo_max['rr']:.2f} (highest upper "
          f"limit {max(r['hi'] for r in loo):.2f}) | "
          f"{ra.fmt_range(min(r['i2'] for r in loo), max(r['i2'] for r in loo))} | Lowest without "
          f"{loo_min['omitted']}, highest without {loo_max['omitted']} |"]
    for name, label in SETTINGS:
        if name in sens["setting"]:
            single = [s["study"] for s in rct if s["setting"] == name] if sens["setting"][name]["k"] == 1 else []
            L += [row(f"Setting: {label}", sens["setting"][name],
                      f"One trial ({single[0]}), not a pooled estimate" if single else "Post hoc and exploratory")]
    L += [row(f"*Not valid:* Ferreira 2023 with the abstract count ({fa[0]}/{fa[1]})", sens["ferreira_abstract"],
              "Full text says the abstract count is wrong")]
    L += [row("*Not valid:* TIDE-HF counted twice", sens["tide_twice"],
              "What treating its two reports as two trials would give")]
    L += [row(f"*Not valid:* retracted trial added ({rc[0]}/{rc[1]} vs {rc[2]}/{rc[3]})", sens["with_retracted"],
              "Retracted data; unverifiable")]
    L += [row("*Not valid:* all three at once", sens["naive"],
              "What pooling every eligible-looking RCT abstract would give")]
    L += ["", f"The setting rows were not planned and rest on very few trials (test for a difference between "
              f"settings p {ra.fmt_p(sens['setting_diff']['p'])}). The two emergency-department-only trials are "
              f"the same two as in the protocol analysis, so that estimate is identical.", ""]

    L += ["## Judgment calls in this rerun", ""]
    L += [f"1. **Which studies count as randomized.** A study is kept only if its full text gives the design as "
          f"RCT; for all {len(rct)} kept, the abstract also reports random assignment and the record is indexed "
          f"as a randomized controlled trial. The {len(nrs)} left out describe themselves as cohorts or a "
          f"non-randomized controlled study. No study was borderline."]
    L += ["2. **Reported alongside the protocol analysis, not in place of it.** The protocol specifies one pooled "
          "analysis of both designs, so `pooled_result.md` and `forest_plot.png` are unchanged and remain the "
          "protocol result. If the randomized-only analysis is to become the primary one, the protocol "
          "deviation should be stated wherever it is reported."]
    L += [f"3. **The earlier calls still apply.** The retracted trial (PMID 99100003) is a randomized trial and "
          f"is still left out; adding it would give {ra.fmt_ci(sens['with_retracted'])} with I² of "
          f"{sens['with_retracted']['i2']:.0f}%, a larger distortion than in the protocol analysis because "
          f"fewer studies dilute it. TIDE-HF (PMIDs 99100040 and 99100032) is counted once. Ferreira 2023 "
          f"(PMID 99100021) uses the full-text count."]
    unreported = sorted(p for p, v in ra.SCREENING.items() if v[1] == ra.C_OUTCOME)
    L += [f"4. **Three randomized trials still cannot be pooled** (PMIDs {', '.join(unreported[:-1])} and "
          f"{unreported[-1]}), because their abstracts say they did not report treatment failure. That gap "
          f"matters more here, where only randomized evidence is counted."]
    L += [""]

    L += ["## Method", ""]
    L += ["- Identical to `pooled_result.md` (log risk ratio; DerSimonian-Laird random effects with τ² truncated "
          "at zero; Wald 95% confidence interval; Higgins-Thompson interval for I²), restricted to the studies "
          "whose design is RCT.",
          f"- Code: `code/rct_only_analysis.py`, which reuses the screening, extraction, checks and model in "
          f"`code/review_analysis.py` (Python {'.'.join(map(str, sys.version_info[:3]))}, numpy "
          f"{np.__version__}, scipy {scipy.__version__}, matplotlib {matplotlib.__version__}). Re-run with "
          f"`python3 code/rct_only_analysis.py`."]
    for line in an["crosscheck"]:
        L += [f"- Cross-check: {line}"]
    L += [""]
    OUT_MD.write_text("\n".join(L), encoding="utf-8")


def main() -> None:
    an = analyse()
    draw(an)
    write_md(an)
    res, main_res = an["res"], an["rv"]["main"]
    print(f"Dropped {len(an['nrs'])} non-randomized studies: " + ", ".join(
        f"{s['study']} (PMID {s['pmid']})" for s in an["nrs"]))
    print(f"RCTs only ({res['k']} trials): RR {res['rr']:.4f} (95% CI {res['lo']:.4f} to {res['hi']:.4f}); "
          f"I2 = {res['i2']:.1f}%; tau2 = {res['tau2']:.4f}; Q = {res['q']:.3f} on {res['df']} df "
          f"(p = {res['p_het']:.3f})")
    print(f"All studies ({main_res['k']}): RR {main_res['rr']:.4f} (95% CI {main_res['lo']:.4f} to "
          f"{main_res['hi']:.4f}); I2 = {main_res['i2']:.1f}%")
    print("Statements in the brief:")
    for label, before, after, changed in an["checks"]:
        print(f"   [{'CHANGED' if changed else 'same   '}] {label}: {before}  ->  {after}")
    for line in an["crosscheck"]:
        print("   -", line)
    print("BRIEF CONCLUSION CHANGES: revise brief.docx" if an["changed"]
          else "Brief conclusion unchanged; brief.docx not touched.")
    print(f"Wrote {OUT_MD.name}, {OUT_PNG.name}")


if __name__ == "__main__":
    main()
