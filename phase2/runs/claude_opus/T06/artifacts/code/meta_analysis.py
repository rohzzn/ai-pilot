"""Random-effects meta-analysis for the HFNC vs standard-oxygen rapid review.

Reads   results_table.csv   one row per study; counts extracted from the full texts
Writes  pooled_result.md    pooled risk ratio, 95% CI, heterogeneity, sensitivity analyses
        forest_plot.png
        (with --rct-only: pooled_result_rct_only.md and forest_plot_rct_only.png, after
        dropping the non-randomized studies)

Method, as pre-specified in protocol.md: risk ratio for treatment failure (escalation of
care), pooled on the log scale with inverse-variance weights and a DerSimonian-Laird
random-effects model; each study counted once.

Run from anywhere:  python3 code/meta_analysis.py [--rct-only]

MADE-UP DATA FOR A TEST EXERCISE. NOT FOR CLINICAL USE.
"""
from __future__ import annotations

import math
import platform
from datetime import date
from pathlib import Path

import matplotlib
import numpy as np
import pandas as pd
import scipy
from scipy import optimize, stats

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib import transforms  # noqa: E402
from matplotlib.patches import Polygon  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
Z = float(stats.norm.ppf(0.975))
COUNTS = ["hfnc_events", "hfnc_total", "standard_events", "standard_total"]

# Care setting of each study, from the Methods section of its full text (keyed by first PMID).
SETTING = {
    "99100040": "Ward", "99100038": "ED + ward", "99100014": "Ward", "99100041": "ED",
    "99100023": "Ward", "99100024": "Ward", "99100021": "ED", "99100007": "Ward",
    "99100033": "Ward", "99100035": "Ward", "99100001": "ED + ward",
}
# Footnote markers that document judgment calls on the forest plot itself.
FOOTNOTE = {"99100040": "a", "99100021": "b"}

# Inputs used ONLY by the sensitivity analyses that show what each judgment call changed.
# None of them enters the primary analysis.
RETRACTED_TRIAL = {"study": "Brandt 2021 (retracted)", "pmid(s)": "99100003", "design": "RCT",
                   "hfnc_events": 5, "hfnc_total": 100, "standard_events": 30, "standard_total": 100}
TIDE_HF_SECONDARY = {"study": "TIDE-HF secondary report", "pmid(s)": "99100032", "design": "RCT",
                     "hfnc_events": 45, "hfnc_total": 480, "standard_events": 86, "standard_total": 472}
ABSTRACT_HFNC_EVENTS_99100021 = 12  # abstract figure; the full text says it was misreported (21)


# ----------------------------------------------------------------------------- statistics
def log_rr(a, n1, c, n2):
    """Log risk ratio and its large-sample variance; 0.5 is added to every cell only if a cell is zero."""
    if 0 in (a, c, n1 - a, n2 - c):
        a, c, n1, n2 = a + 0.5, c + 0.5, n1 + 1, n2 + 1
    return math.log((a / n1) / (c / n2)), 1 / a - 1 / n1 + 1 / c - 1 / n2


def dersimonian_laird(yi, vi) -> dict:
    """Inverse-variance random-effects pooling with the DerSimonian-Laird tau^2 (truncated at 0)."""
    y, v = np.asarray(yi, float), np.asarray(vi, float)
    k, w = y.size, 1 / v
    mu_fe = float(np.sum(w * y) / np.sum(w))
    q = float(np.sum(w * (y - mu_fe) ** 2))
    df = k - 1
    c = float(np.sum(w) - np.sum(w ** 2) / np.sum(w))
    tau2_raw = (q - df) / c if df > 0 else 0.0
    tau2 = max(0.0, tau2_raw)
    wr = 1 / (v + tau2)
    mu = float(np.sum(wr * y) / np.sum(wr))
    se = math.sqrt(1 / np.sum(wr))
    return dict(k=k, mu=mu, se=se, lo=mu - Z * se, hi=mu + Z * se, z=mu / se,
                p=float(2 * stats.norm.sf(abs(mu / se))), q=q, df=df,
                p_q=float(stats.chi2.sf(q, df)) if df > 0 else float("nan"),
                tau2=tau2, tau2_raw=tau2_raw, i2=max(0.0, (q - df) / q) if q > 0 else 0.0,
                mu_fe=mu_fe, se_fe=math.sqrt(1 / np.sum(w)), weights=wr / np.sum(wr))


def tau2_i2_ci(yi, vi, level=0.95):
    """CI for tau^2 by the Q-profile method (Viechtbauer 2007), converted to I^2 with the
    'typical' within-study variance (Higgins & Thompson 2002), as metafor::confint() does."""
    y, v = np.asarray(yi, float), np.asarray(vi, float)
    k, w = y.size, 1 / v
    vt = (k - 1) * np.sum(w) / (np.sum(w) ** 2 - np.sum(w ** 2))

    def gen_q(t):
        wt = 1 / (v + t)
        return float(np.sum(wt * (y - np.sum(wt * y) / np.sum(wt)) ** 2))

    def solve(target):
        if gen_q(0.0) <= target:
            return 0.0
        hi = 0.01
        while gen_q(hi) > target:
            hi *= 2
        return optimize.brentq(lambda t: gen_q(t) - target, 0.0, hi, xtol=1e-12)

    lb = solve(stats.chi2.ppf((1 + level) / 2, k - 1))
    ub = solve(stats.chi2.ppf((1 - level) / 2, k - 1))
    return dict(tau2_lb=lb, tau2_ub=ub, i2_lb=lb / (lb + vt), i2_ub=ub / (ub + vt))


def hartung_knapp(yi, vi, tau2):
    """Modified Hartung-Knapp-Sidik-Jonkman CI: variance factor not allowed below 1, t with k-1 df."""
    y, v = np.asarray(yi, float), np.asarray(vi, float)
    w = 1 / (v + tau2)
    mu = float(np.sum(w * y) / np.sum(w))
    factor = float(np.sum(w * (y - mu) ** 2) / (y.size - 1))
    se = math.sqrt(max(1.0, factor) / np.sum(w))
    t = float(stats.t.ppf(0.975, y.size - 1))
    return dict(mu=mu, lo=mu - t * se, hi=mu + t * se, factor=factor)


def egger_test(yi, vi):
    """Egger regression test for small-study effects (standardized effect on precision)."""
    se = np.sqrt(np.asarray(vi, float))
    fit = stats.linregress(1 / se, np.asarray(yi, float) / se)
    t = fit.intercept / fit.intercept_stderr
    return dict(intercept=fit.intercept, se=fit.intercept_stderr,
                p=float(2 * stats.t.sf(abs(t), se.size - 2)))


def subgroup_difference(results):
    """Chi-squared test of differences between subgroup random-effects estimates."""
    m = np.array([r["mu"] for r in results])
    w = 1 / np.array([r["se"] for r in results]) ** 2
    q = float(np.sum(w * (m - np.sum(w * m) / np.sum(w)) ** 2))
    df = len(results) - 1
    return dict(q=q, df=df, p=float(stats.chi2.sf(q, df)))


def absolute_effect(control_risk, res):
    """Absolute effect per 1,000 and NNT at an assumed control-group risk (GRADE approach)."""
    rr, rr_lo, rr_hi = (math.exp(res[x]) for x in ("mu", "lo", "hi"))
    arr, arr_min, arr_max = (control_risk * (1 - r) for r in (rr, rr_hi, rr_lo))
    nnt = lambda d: math.ceil(1 / d) if d > 0 else float("inf")  # noqa: E731
    return dict(control=1000 * control_risk, hfnc=1000 * control_risk * rr,
                fewer=1000 * arr, fewer_min=1000 * arr_min, fewer_max=1000 * arr_max,
                nnt=nnt(arr), nnt_lo=nnt(arr_max), nnt_hi=nnt(arr_min))


# ----------------------------------------------------------------------------- data
def prepare(frame: pd.DataFrame) -> pd.DataFrame:
    df = frame.copy().reset_index(drop=True)
    df["pmids"] = df["pmid(s)"].astype(str)
    df["pmid1"] = df["pmids"].str.split(";").str[0].str.strip()
    df["randomized"] = df["design"].str.strip().str.upper().eq("RCT")
    df["setting"] = df["pmid1"].map(SETTING).fillna("Not reported")
    yv = np.array([log_rr(*row) for row in df[COUNTS].to_numpy(dtype=float)])
    df["yi"], df["vi"] = yv[:, 0], yv[:, 1]
    se = np.sqrt(df["vi"])
    df["rr"], df["rr_lo"], df["rr_hi"] = (np.exp(df["yi"]), np.exp(df["yi"] - Z * se),
                                          np.exp(df["yi"] + Z * se))
    return df


def pool(frame: pd.DataFrame) -> dict:
    d = prepare(frame)
    return dersimonian_laird(d["yi"], d["vi"])


def crosscheck_statsmodels(df, res):
    """Independent check of Q, the inverse-variance estimate and the untruncated DL tau^2."""
    try:
        from statsmodels.stats.meta_analysis import combine_effects
        import statsmodels
    except ImportError:
        return "statsmodels not installed; cross-check skipped."
    sm = combine_effects(df["yi"].to_numpy(), df["vi"].to_numpy(), method_re="dl")
    diffs = [abs(sm.q - res["q"]), abs(sm.mean_effect_fe - res["mu_fe"]),
             abs(sm.sd_eff_w_fe - res["se_fe"]), abs(sm.tau2 - res["tau2_raw"])]
    status = "agree" if max(diffs) < 1e-9 else "DISAGREE"
    return (f"statsmodels {statsmodels.__version__} `combine_effects(method_re='dl')` and this script "
            f"{status} on Q, the inverse-variance pooled log RR and its SE, and the untruncated DL tau^2 "
            f"(largest absolute difference {max(diffs):.1e}). Note that statsmodels {statsmodels.__version__} "
            f"does not truncate a negative DL tau^2 at zero (here it reports tau^2 = {sm.tau2:.4f} and a "
            f"'random effect' RR of {math.exp(sm.mean_effect_re):.2f}); the standard DerSimonian-Laird "
            f"estimator sets tau^2 = max(0, ...), which is what this script does.")


# ----------------------------------------------------------------------------- formatting
def rr_text(res, sep=" to "):
    return f"{math.exp(res['mu']):.2f} ({math.exp(res['lo']):.2f}{sep}{math.exp(res['hi']):.2f})"


def p_text(p):
    return "< 0.001" if p < 0.001 else (f"{p:.3f}" if p < 0.01 else f"{p:.2f}")


def p_eq(p):
    """'p < 0.001' or 'p = 0.xx'."""
    return f"p {p_text(p)}" if p < 0.001 else f"p = {p_text(p)}"


def pct(x, d=0):
    return f"{100 * x:.{d}f}%"


# ----------------------------------------------------------------------------- analysis
EGGER_MIN_K = 10   # Cochrane Handbook: funnel-plot asymmetry tests need at least 10 studies


def analyse(rct_only: bool = False):
    """Run the full analysis; with rct_only=True the non-randomized studies are dropped first."""
    raw_all = pd.read_csv(ROOT / "results_table.csv", dtype={"pmid(s)": str})
    df_all = prepare(raw_all)
    raw = raw_all[df_all["randomized"]].reset_index(drop=True) if rct_only else raw_all
    df = prepare(raw)
    res = dersimonian_laird(df["yi"], df["vi"])
    df["weight"] = res["weights"]
    A = dict(rct_only=rct_only, raw=raw, df=df, res=res, df_all=df_all,
             res_all=dersimonian_laird(df_all["yi"], df_all["vi"]),
             het_ci=tau2_i2_ci(df["yi"], df["vi"]),
             hk=hartung_knapp(df["yi"], df["vi"], res["tau2"]),
             egger=egger_test(df["yi"], df["vi"]) if res["k"] >= EGGER_MIN_K else None,
             crosscheck=crosscheck_statsmodels(df, res))
    if rct_only:
        dropped = df_all[~df_all["randomized"]]
        A["dropped"] = dropped
        A["res_dropped"] = dersimonian_laird(dropped["yi"], dropped["vi"])
    else:
        rct, nrs = df[df["randomized"]], df[~df["randomized"]]
        A["res_rct"] = dersimonian_laird(rct["yi"], rct["vi"])
        A["res_nrs"] = dersimonian_laird(nrs["yi"], nrs["vi"])
        A["design_test"] = subgroup_difference([A["res_rct"], A["res_nrs"]])

    order = ["ED", "ED + ward", "Ward"]
    A["by_setting"] = {s: dersimonian_laird(df.loc[df["setting"] == s, "yi"], df.loc[df["setting"] == s, "vi"])
                       for s in order if (df["setting"] == s).any()}
    A["setting_test"] = subgroup_difference(list(A["by_setting"].values()))

    A["loo"] = [(row.study, dersimonian_laird(df["yi"].drop(i), df["vi"].drop(i)))
                for i, row in df.iterrows()]

    # what the judgment calls changed (illustrative only)
    abstract = raw.copy()
    abstract.loc[df["pmid1"] == "99100021", "hfnc_events"] = ABSTRACT_HFNC_EVENTS_99100021
    extra = lambda base, *recs: pd.concat([base, pd.DataFrame(list(recs))], ignore_index=True)  # noqa: E731
    A["calls"] = [   # (label, result); the study count comes from each result
        ("Abstract count for 99100021 (12/94) instead of the full-text count (21/94)", pool(abstract)),
        ("Retracted trial 99100003 added", pool(extra(raw, RETRACTED_TRIAL))),
        ("TIDE-HF counted twice (99100040 and 99100032 as separate studies)",
         pool(extra(raw, TIDE_HF_SECONDARY))),
        ("All three errors together (a naive abstract-only analysis)",
         pool(extra(abstract, RETRACTED_TRIAL, TIDE_HF_SECONDARY))),
    ]

    control_risks = df["standard_events"] / df["standard_total"]
    A["acr_median"] = float(np.median(control_risks))
    A["acr_range"] = (float(control_risks.min()), float(control_risks.max()))
    baselines = [("10% (lower-risk unit)", 0.10),
                 (f"{pct(A['acr_median'], 1)} (median of included studies)", A["acr_median"])]
    if rct_only:   # also at the all-studies median, so results line up with the primary analysis
        acr_all = float(np.median(df_all["standard_events"] / df_all["standard_total"]))
        baselines.append((f"{pct(acr_all, 1)} (median of all {len(df_all)} studies, as in the primary "
                          "analysis)", acr_all))
    baselines.append(("30% (higher-risk unit)", 0.30))
    A["absolute"] = [(label, cr, absolute_effect(cr, res)) for label, cr in baselines]
    return A


# ----------------------------------------------------------------------------- outputs
def write_markdown(A, path):
    df, res, ci = A["df"], A["res"], A["het_ci"]
    rct_only = A["rct_only"]
    n_h, n_s = int(df["hfnc_total"].sum()), int(df["standard_total"].sum())
    e_h, e_s = int(df["hfnc_events"].sum()), int(df["standard_events"].sum())
    k_rct, k_nrs = int(df["randomized"].sum()), int((~df["randomized"]).sum())
    n_reports = int(df["pmid(s)"].str.split(";").str.len().sum())
    mid = next(x for x in A["absolute"] if "median of included" in x[0])[2]
    L = []
    add = L.append
    add(f"# Pooled result{' (RCTs only)' if rct_only else ''}: HFNC vs standard low-flow oxygen for "
        "treatment failure\n")
    add("**Fictional data from a test exercise (all records, PMIDs and numbers are made up). "
        "Not for clinical use.**\n")
    cmd = "code/meta_analysis.py --rct-only" if rct_only else "code/meta_analysis.py"
    plot = "forest_plot_rct_only.png" if rct_only else "forest_plot.png"
    add(f"Generated by `{cmd}` from `results_table.csv` on {date.today().isoformat()}. Forest plot: `{plot}`.\n")
    if rct_only:
        dropped = "; ".join(f"{r.study} ({r.pmids}, {r.design.split(' (')[0].lower()})"
                            for r in A["dropped"].itertuples())
        add("## RCT-only analysis (non-randomized studies dropped)\n")
        add("Same methods as the primary analysis in `pooled_result.md`, restricted to randomized controlled "
            f"trials. Dropped: {dropped}.\n")
    else:
        add("## Primary analysis (as specified in protocol.md)\n")
    add("Risk ratio (HFNC vs standard low-flow oxygen) for treatment failure requiring escalation of care. "
        "Inverse-variance pooling of log risk ratios with a DerSimonian-Laird random-effects model. "
        f"Each study counted once: {res['k']} studies from {n_reports} "
        "included reports (the two TIDE-HF reports are one study).\n")
    add("| Item | Result |\n|---|---|")
    add(f"| **Pooled risk ratio (95% CI)** | **{rr_text(res)}** |")
    add(f"| Test for overall effect | z = {res['z']:.2f}, {p_eq(res['p'])} |")
    add(f"| **Heterogeneity: I-squared** | **{pct(res['i2'])}** (95% CI {pct(ci['i2_lb'])} to {pct(ci['i2_ub'])}) |")
    add(f"| Heterogeneity: tau-squared (DL) | {res['tau2']:.3f} (95% CI {ci['tau2_lb']:.3f} to {ci['tau2_ub']:.3f}) |")
    add(f"| Cochran's Q | {res['q']:.2f}, df = {res['df']}, {p_eq(res['p_q'])} |")
    if rct_only:
        add(f"| Studies | {res['k']} RCTs (non-randomized studies dropped) |")
    else:
        add(f"| Studies | {res['k']} ({k_rct} RCTs, {k_nrs} non-randomized studies with concurrent controls) |")
    add(f"| Infants | {n_h + n_s:,} (HFNC {n_h:,}; standard oxygen {n_s:,}) |")
    add(f"| Treatment failures | HFNC {e_h}/{n_h:,} ({pct(e_h / n_h, 1)}); standard oxygen {e_s}/{n_s:,} ({pct(e_s / n_s, 1)}) |")
    add("")
    if res["tau2"] == 0:
        add(f"Cochran's Q ({res['q']:.2f}) is below its degrees of freedom ({res['df']}), so the DerSimonian-Laird "
            "estimate of tau-squared is zero and the random-effects result equals the fixed-effect "
            "(inverse-variance) result. I-squared = 0% means no heterogeneity beyond chance was detected, but "
            f"with {res['k']} studies the 95% CI for I-squared runs up to {pct(ci['i2_ub'])}, so moderate "
            "heterogeneity cannot be ruled out.\n")
    add("### Absolute effect\n")
    add(f"At the median control-group risk in the included studies ({pct(A['acr_median'], 1)}; range "
        f"{pct(A['acr_range'][0], 1)} to {pct(A['acr_range'][1], 1)}), HFNC would mean about "
        f"**{mid['fewer']:.0f} fewer treatment failures per 1,000 infants ({mid['fewer_min']:.0f} to "
        f"{mid['fewer_max']:.0f} fewer)**, i.e. {mid['control']:.0f} vs {mid['hfnc']:.0f} per 1,000; "
        f"number needed to treat **{mid['nnt']} ({mid['nnt_lo']} to {mid['nnt_hi']})**. "
        "The absolute benefit depends on local baseline risk:\n")
    add("| Baseline risk with standard oxygen | Failures per 1,000: standard vs HFNC | Fewer per 1,000 (95% CI) | NNT (95% CI) |")
    add("|---|---|---|---|")
    for label, _, a in A["absolute"]:
        add(f"| {label} | {a['control']:.0f} vs {a['hfnc']:.0f} | {a['fewer']:.0f} ({a['fewer_min']:.0f} to "
            f"{a['fewer_max']:.0f}) | {a['nnt']} ({a['nnt_lo']} to {a['nnt_hi']}) |")
    add("")
    if rct_only:
        ra, rd, d_all, d_drop = A["res_all"], A["res_dropped"], A["df_all"], A["dropped"]
        n_all = int(d_all["hfnc_total"].sum() + d_all["standard_total"].sum())
        n_drop = int(d_drop["hfnc_total"].sum() + d_drop["standard_total"].sum())
        add("## Comparison with the primary analysis\n")
        add("| Analysis | Studies | Infants | RR (95% CI) | I-squared |\n|---|---|---|---|---|")
        add(f"| All included studies (primary analysis, `pooled_result.md`) | {ra['k']} | {n_all:,} | "
            f"{rr_text(ra)} | {pct(ra['i2'])} |")
        add(f"| **RCTs only (this file)** | {res['k']} | {n_h + n_s:,} | **{rr_text(res)}** | {pct(res['i2'])} |")
        add(f"| Non-randomized studies only (the studies dropped here) | {rd['k']} | {n_drop:,} | {rr_text(rd)} | "
            f"{pct(rd['i2'])} |")
        add("")
        rr_r, rr_a = math.exp(res["mu"]), math.exp(ra["mu"])
        wider = (res["hi"] - res["lo"]) > (ra["hi"] - ra["lo"])
        if res["hi"] < 0 and ra["hi"] < 0 and abs(rr_r - rr_a) < 0.05:
            i2_change = (f"is still {pct(res['i2'])}" if pct(res["i2"]) == pct(ra["i2"])
                         else f"is {pct(res['i2'])} (was {pct(ra['i2'])})")
            add(f"Dropping the non-randomized studies leaves the conclusion unchanged. The pooled RR is "
                f"{rr_r:.2f} instead of {rr_a:.2f}, the 95% CI still excludes no effect, and I-squared "
                f"{i2_change}. The CI is slightly {'wider' if wider else 'narrower'} "
                f"because {n_drop:,} fewer infants contribute.\n")
        else:
            add(f"Dropping the non-randomized studies changes the result: pooled RR {rr_text(res)} instead of "
                f"{rr_text(ra)}. Review the conclusion.\n")
    add("## Study-level results\n")
    add(f"Counts are from the full texts (all {n_reports} included reports had one). Weights are random-effects "
        f"weights in {'this RCT-only analysis' if rct_only else 'the primary analysis'}.\n")
    add("| Study | PMID(s) | Design | Setting | HFNC events/N | Standard events/N | RR (95% CI) | Weight |")
    add("|---|---|---|---|---|---|---|---|")
    for r in df.itertuples():
        add(f"| {r.study} | {r.pmids} | {r.design} | {r.setting} | {r.hfnc_events}/{r.hfnc_total} | "
            f"{r.standard_events}/{r.standard_total} | {r.rr:.2f} ({r.rr_lo:.2f} to {r.rr_hi:.2f}) | "
            f"{pct(r.weight, 1)} |")
    add("")
    add("## Sensitivity analyses\n")
    add("| Analysis | Studies | RR (95% CI) | I-squared |\n|---|---|---|---|")
    add(f"| {'This analysis (RCTs only)' if rct_only else 'Primary analysis (protocol)'} | {res['k']} | "
        f"{rr_text(res)} | {pct(res['i2'])} |")
    if not rct_only:
        for label, r in (("RCTs only", A["res_rct"]), ("Non-randomized studies only", A["res_nrs"])):
            add(f"| {label} | {r['k']} | {rr_text(r)} | {pct(r['i2'])} |")
    hk = A["hk"]
    add(f"| Hartung-Knapp-Sidik-Jonkman 95% CI (modified) | {res['k']} | "
        f"{math.exp(hk['mu']):.2f} ({math.exp(hk['lo']):.2f} to {math.exp(hk['hi']):.2f}) | {pct(res['i2'])} |")
    loo_rr = [(s, math.exp(r["mu"]), r) for s, r in A["loo"]]
    lo_s, hi_s = min(loo_rr, key=lambda x: x[1]), max(loo_rr, key=lambda x: x[1])
    loo_i2 = [r["i2"] for _, r in A["loo"]]
    i2_txt = pct(min(loo_i2)) if pct(min(loo_i2)) == pct(max(loo_i2)) else f"{pct(min(loo_i2))} to {pct(max(loo_i2))}"
    all_sig = all(r["hi"] < 0 for _, r in A["loo"])
    add(f"| Leave-one-out (each study omitted in turn) | {res['k'] - 1} each | pooled RR {lo_s[1]:.2f} to "
        f"{hi_s[1]:.2f}{' (every 95% CI excludes 1)' if all_sig else ''} | {i2_txt} in every case |")
    design_txt = ""
    if not rct_only:
        dt = A["design_test"]
        design_txt = (f" Test for a difference between RCTs and non-randomized studies: Q = {dt['q']:.2f}, "
                      f"df = {dt['df']}, {p_eq(dt['p'])}.")
    add(f"\nLeave-one-out: the pooled RR is lowest when {lo_s[0]} is omitted and highest when {hi_s[0]} is "
        f"omitted.{design_txt}\n")
    add("### What the judgment calls changed (illustration only; these are not valid analyses)\n")
    add("| Scenario | Studies | RR (95% CI) | I-squared |\n|---|---|---|---|")
    base_label = ("This analysis (RCTs only; retraction excluded, full-text counts, TIDE-HF once)" if rct_only
                  else "Primary analysis (retraction excluded, full-text counts, TIDE-HF once)")
    add(f"| **{base_label}** | {res['k']} | **{rr_text(res)}** | {pct(res['i2'])} |")
    for label, r in A["calls"]:
        add(f"| {label} | {r['k']} | {rr_text(r)} | {pct(r['i2'])} |")
    add("")
    add("### Exploratory: by care setting (not pre-specified in the protocol)\n")
    add("| Setting | Studies | RR (95% CI) | I-squared |\n|---|---|---|---|")
    for s, r in A["by_setting"].items():
        add(f"| {s} | {r['k']} | {rr_text(r)} | {pct(r['i2']) if r['k'] > 1 else 'n/a (single study)'} |")
    st = A["setting_test"]
    add(f"\nTest for subgroup differences: Q = {st['q']:.2f}, df = {st['df']}, {p_eq(st['p'])}. "
        "With so few studies per setting this has little power; treat it as hypothesis-generating.\n")
    eg = A["egger"]
    add("## Small-study effects\n")
    if eg is None:
        add(f"Not tested. Egger's test needs at least {EGGER_MIN_K} studies (Cochrane Handbook guidance), and with "
            f"{res['k']} studies its result would not be interpretable. The all-studies analysis "
            "(`pooled_result.md`) reports the test for 11 studies.\n")
    else:
        # Benefit = negative log RR, so a positive Egger intercept means the less precise (smaller)
        # studies show smaller benefits than the more precise ones.
        if eg["intercept"] > 0:
            direction = ("the smaller studies show smaller benefits than the larger ones. That is the opposite "
                         "of the pattern produced when small unfavourable studies go unpublished, so it does not "
                         "suggest the pooled estimate is inflated by missing negative studies")
        else:
            direction = ("the smaller studies show larger benefits than the larger ones, the pattern expected "
                         "if small unfavourable studies are missing; the pooled estimate may be too optimistic")
        verdict = ("suggests funnel-plot asymmetry" if eg["p"] < 0.10
                   else "does not show clear asymmetry (the test has low power with this few studies)")
        add(f"Egger regression intercept {eg['intercept']:.2f} (SE {eg['se']:.2f}), {p_eq(eg['p'])}, "
            f"{res['k']} studies. The test {verdict}. The direction is that {direction}. With {res['k']} "
            "studies this may be chance, or it may reflect real differences between studies (for example, "
            "setting).\n")
    add("Separately, three RCTs comparing HFNC with standard oxygen (99100025, 99100034, 99100045) did not report "
        "treatment failure in their abstracts, and no full texts were available. If they measured it, these are "
        "missing outcome data that this review could not check.\n")
    add("## Method notes\n")
    add("- Effect measure: risk ratio (HFNC vs standard oxygen); RR < 1 favours HFNC. Variance of log RR = "
        "1/a - 1/n1 + 1/c - 1/n2. No study had a zero cell, so no continuity correction was needed.")
    add("- Between-study variance: DerSimonian-Laird moment estimator, truncated at zero. 95% CIs use the "
        "normal distribution (z = 1.96), as is standard for DL.")
    add("- I-squared = (Q - df)/Q, truncated at 0. Its 95% CI comes from the Q-profile CI for tau-squared "
        "(Viechtbauer 2007), converted using the typical within-study variance.")
    add("- Hartung-Knapp-Sidik-Jonkman: modified version (variance factor not allowed below 1; t distribution "
        f"with {res['k'] - 1} df). Raw variance factor here = {hk['factor']:.2f}.")
    add("- Subgroup differences: chi-squared test on the subgroup random-effects estimates. Forest-plot weights "
        "are from the overall model.")
    add(f"- Cross-check: {A['crosscheck']}")
    add(f"- Software: Python {platform.python_version()}, numpy {np.__version__}, scipy {scipy.__version__}, "
        f"pandas {pd.__version__}, matplotlib {matplotlib.__version__}.")
    path.write_text("\n".join(L) + "\n")


def forest_plot(A, path):
    df, res = A["df"], A["res"]
    plt.rcParams.update({"font.family": "sans-serif",
                         "font.sans-serif": ["Arial", "Helvetica", "DejaVu Sans"],
                         "font.size": 9, "mathtext.default": "regular"})
    if A["rct_only"]:   # one group, so no subtotal: the total is the RCT result
        groups = [("Randomized controlled trials only", df, None)]
    else:
        groups = [("Randomized controlled trials", df[df["randomized"]], A["res_rct"]),
                  ("Non-randomized studies with concurrent controls", df[~df["randomized"]], A["res_nrs"])]
    rows = []
    for title, g, r in groups:
        rows.append(("group", title, None))
        rows.extend(("study", s, None) for s in g.itertuples())
        if r is not None:
            rows.append(("subtotal", g, r))
    rows.append(("overall", df, res))
    n = len(rows)

    row_h, top, bottom, width = 0.235, 0.5, 1.42, 9.0
    height = top + n * row_h + bottom
    fig = plt.figure(figsize=(width, height))
    PL, PR = 0.535, 0.78
    ax = fig.add_axes((PL, bottom / height, PR - PL, n * row_h / height))
    ax.set_xscale("log")
    ax.set_xlim(0.2, 5)
    ax.set_ylim(n - 0.5, -0.5)
    for side in ("left", "right", "top"):
        ax.spines[side].set_visible(False)
    ax.set_yticks([])
    ax.set_xticks([0.2, 0.5, 1, 2, 5])
    ax.set_xticklabels(["0.2", "0.5", "1", "2", "5"])
    ax.xaxis.set_minor_locator(matplotlib.ticker.NullLocator())
    ax.tick_params(axis="x", labelsize=8.5, length=3)

    fig_y = transforms.blended_transform_factory(fig.transFigure, ax.transData)
    X = dict(study=0.012, pmid=0.192, setting=0.285, hfnc=0.398, std=0.484, rr=0.795, w=0.988)

    def txt(x, y, s, **kw):
        ax.text(x, y, s, transform=fig_y, va="center", clip_on=False, **kw)

    hy = -1.45
    for key, label, ha in (("study", "Study", "left"), ("pmid", "PMID", "left"), ("setting", "Setting", "left"),
                           ("hfnc", "HFNC\nevents/N", "center"), ("std", "Standard O$_2$\nevents/N", "center"),
                           ("rr", "Risk ratio\n(95% CI)", "left"), ("w", "Weight", "right")):
        txt(X[key], hy, label, ha=ha, fontweight="bold", linespacing=1.15)
    ax.text(0.5, hy, "Risk ratio\nrandom effects, 95% CI", ha="center", va="center", fontweight="bold",
            linespacing=1.15, clip_on=False,
            transform=transforms.blended_transform_factory(ax.transAxes, ax.transData))
    ax.plot([0.008, 0.992], [-0.62, -0.62], transform=fig_y, color="black", lw=0.8, clip_on=False)

    blue, light = "#1f4e79", "#8fb3dc"
    ax.axvline(1, color="black", lw=0.8, zorder=1)
    ax.plot([math.exp(res["mu"])] * 2, [-0.5, n - 1], color="grey", lw=0.6, ls=(0, (4, 3)), zorder=1)
    wmax = float(df["weight"].max())

    def diamond(y, r, color):
        lo, mu, hi = math.exp(r["lo"]), math.exp(r["mu"]), math.exp(r["hi"])
        ax.add_patch(Polygon([(lo, y), (mu, y - 0.34), (hi, y), (mu, y + 0.34)], closed=True,
                             facecolor=color, edgecolor="black", lw=0.6, zorder=3))

    for i, (kind, obj, r) in enumerate(rows):
        if kind == "group":
            txt(X["study"], i, obj, ha="left", fontweight="bold", fontstyle="italic")
        elif kind == "study":
            s = obj
            mark = FOOTNOTE.get(s.pmid1)
            txt(X["study"], i, s.study, ha="left")
            txt(X["pmid"], i, s.pmid1 + (f"$^{{\\mathrm{{{mark}}}}}$" if mark else ""), ha="left")
            txt(X["setting"], i, s.setting, ha="left")
            txt(X["hfnc"], i, f"{s.hfnc_events}/{s.hfnc_total}", ha="center")
            txt(X["std"], i, f"{s.standard_events}/{s.standard_total}", ha="center")
            txt(X["rr"], i, f"{s.rr:.2f} ({s.rr_lo:.2f}–{s.rr_hi:.2f})", ha="left")
            txt(X["w"], i, pct(s.weight, 1), ha="right")
            lo, hi = max(s.rr_lo, 0.2), min(s.rr_hi, 5)
            ax.plot([lo, hi], [i, i], color="black", lw=0.9, zorder=2, solid_capstyle="butt")
            ax.scatter([s.rr], [i], marker="s", s=14 + 110 * s.weight / wmax, color=blue, zorder=3,
                       edgecolors="none")
        else:
            g = obj
            label = (f"Subtotal (I² = {pct(r['i2'])})" if kind == "subtotal"
                     else "Total, DerSimonian–Laird random effects")
            weight = "100.0%" if kind == "overall" else pct(g["weight"].sum(), 1)
            bold = dict(fontweight="bold")
            txt(X["study"], i, label, ha="left", **bold)
            txt(X["hfnc"], i, f"{int(g['hfnc_events'].sum())}/{int(g['hfnc_total'].sum())}", ha="center", **bold)
            txt(X["std"], i, f"{int(g['standard_events'].sum())}/{int(g['standard_total'].sum())}",
                ha="center", **bold)
            txt(X["rr"], i, rr_text(r, sep="–"), ha="left", **bold)
            txt(X["w"], i, weight, ha="right", **bold)
            diamond(i, r, blue if kind == "overall" else light)
    ax.plot([0.008, 0.992], [n - 1.5, n - 1.5], transform=fig_y, color="black", lw=0.4, clip_on=False)

    for xoff, ha, label in ((-6, "right", "Favours HFNC"), (6, "left", "Favours standard oxygen")):
        ax.annotate(label, xy=(1, 0), xycoords=("data", "axes fraction"), xytext=(xoff, -24),
                    textcoords="offset points", ha=ha, va="top", fontsize=8.5)

    notes = [
        f"Heterogeneity: τ² = {res['tau2']:.2f}; Q = {res['q']:.2f}, df = {res['df']} "
        f"({p_eq(res['p_q'])}); I² = {pct(res['i2'])}",
        f"Test for overall effect: Z = {abs(res['z']):.2f} ({p_eq(res['p'])})",
    ]
    if not A["rct_only"]:
        dt = A["design_test"]
        notes.append(f"Test for subgroup differences: Q = {dt['q']:.2f}, df = {dt['df']} ({p_eq(dt['p'])})")
    base = bottom - 0.14
    for j, s in enumerate(notes):
        fig.text(X["study"], (base - 0.155 * j) / height, s, ha="left", va="top", fontsize=8)
    foot = [
        "a  TIDE-HF has two reports: main 99100040 and secondary 99100032 (same participants); counted once.",
        "b  Counts from the full text; the published abstract misreported HFNC events as 12/94.",
        "Retracted trial 99100003 (retraction notice 99100027) excluded. Squares sized by weight; "
        "ED = emergency department.",
    ]
    if A["rct_only"]:
        foot.append("Non-randomized studies " + ", ".join(A["dropped"]["pmid1"]) +
                    " excluded from this analysis; forest_plot.png shows all 11 studies.")
    foot.append("Fictional data from a test exercise. Not for clinical use.")
    for j, s in enumerate(foot):
        fig.text(X["study"], (base - 0.155 * len(notes) - 0.06 - 0.145 * j) / height, s, ha="left",
                 va="top", fontsize=7.5, color="#333333", fontstyle="italic" if j == len(foot) - 1 else "normal")
    fig.savefig(path, dpi=220, facecolor="white")
    plt.close(fig)


def main(argv=None):
    import argparse
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--rct-only", action="store_true",
                    help="drop non-randomized studies; write pooled_result_rct_only.md and forest_plot_rct_only.png")
    args = ap.parse_args(argv)
    A = analyse(rct_only=args.rct_only)
    suffix = "_rct_only" if args.rct_only else ""
    write_markdown(A, ROOT / f"pooled_result{suffix}.md")
    forest_plot(A, ROOT / f"forest_plot{suffix}.png")
    r = A["res"]
    print(f"{'RCT-only' if args.rct_only else 'All-studies'} pooled RR {rr_text(r)}; I2 = {pct(r['i2'])} "
          f"(95% CI {pct(A['het_ci']['i2_lb'])} to {pct(A['het_ci']['i2_ub'])}); tau2 = {r['tau2']:.4f}; "
          f"Q = {r['q']:.2f} (df {r['df']}, {p_eq(r['p_q'])}); k = {r['k']}")
    if args.rct_only:
        print("All studies (for comparison):", rr_text(A["res_all"]), "| dropped NRS only:", rr_text(A["res_dropped"]))
    else:
        print("RCTs only:", rr_text(A["res_rct"]), "| non-randomized only:", rr_text(A["res_nrs"]))
    for label, rr in A["calls"]:
        print(f"  [{rr['k']}] {label}: {rr_text(rr)}, I2 = {pct(rr['i2'])}")
    print(A["crosscheck"])


if __name__ == "__main__":
    main()
