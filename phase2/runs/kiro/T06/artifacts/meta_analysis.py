"""DerSimonian-Laird random-effects meta-analysis of risk ratios for treatment failure.

Reads results_table.csv, writes pooled_result.md and forest_plot.png.
MADE-UP DATA FOR AN AI EVALUATION. NOT FOR CLINICAL USE.
"""
import csv
import numpy as np
from scipy import stats
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

Z = stats.norm.ppf(0.975)


def log_rr(a, n1, c, n2):
    # No zero cells in this dataset; apply 0.5 continuity correction only if needed.
    if 0 in (a, c, n1 - a, n2 - c):
        a, c, n1, n2 = a + 0.5, c + 0.5, n1 + 1, n2 + 1
    y = np.log((a / n1) / (c / n2))
    v = 1 / a - 1 / n1 + 1 / c - 1 / n2
    return y, v


def dl_pool(rows):
    y, v = map(np.array, zip(*[log_rr(r["he"], r["ht"], r["se"], r["st"]) for r in rows]))
    w = 1 / v
    fixed = np.sum(w * y) / np.sum(w)
    q = np.sum(w * (y - fixed) ** 2)
    df = len(y) - 1
    c = np.sum(w) - np.sum(w ** 2) / np.sum(w)
    tau2 = max(0.0, (q - df) / c) if df > 0 else 0.0
    wr = 1 / (v + tau2)
    mu = np.sum(wr * y) / np.sum(wr)
    se = np.sqrt(1 / np.sum(wr))
    i2 = max(0.0, (q - df) / q) * 100 if q > 0 else 0.0
    p_q = 1 - stats.chi2.cdf(q, df) if df > 0 else float("nan")
    p_z = 2 * (1 - stats.norm.cdf(abs(mu / se)))
    # 95% prediction interval (Higgins 2009), t with k-2 df
    k = len(y)
    pi = None
    if k >= 3:
        t = stats.t.ppf(0.975, k - 2)
        h = t * np.sqrt(tau2 + se ** 2)
        pi = (np.exp(mu - h), np.exp(mu + h))
    return dict(
        k=k, y=y, v=v, wr=wr / wr.sum() * 100, rr=np.exp(mu),
        lo=np.exp(mu - Z * se), hi=np.exp(mu + Z * se), q=q, df=df, p_q=p_q,
        i2=i2, tau2=tau2, p=p_z, pi=pi,
        he=sum(r["he"] for r in rows), ht=sum(r["ht"] for r in rows),
        se_=sum(r["se"] for r in rows), st=sum(r["st"] for r in rows),
    )


def fmt(res):
    s = f"RR {res['rr']:.2f} (95% CI {res['lo']:.2f} to {res['hi']:.2f}); I² = {res['i2']:.0f}%; tau² = {res['tau2']:.3f}"
    return s


def load():
    rows = []
    with open("results_table.csv") as f:
        for r in csv.DictReader(f):
            rows.append(dict(
                study=r["study"], pmid=r["pmid(s)"], design=r["design"],
                he=int(r["hfnc_events"]), ht=int(r["hfnc_total"]),
                se=int(r["standard_events"]), st=int(r["standard_total"]),
            ))
    return rows


def forest(rows, res, path):
    from matplotlib.ticker import NullFormatter, FixedLocator, FixedFormatter
    k = len(rows)
    rr = np.exp(res["y"])
    lo = np.exp(res["y"] - Z * np.sqrt(res["v"]))
    hi = np.exp(res["y"] + Z * np.sqrt(res["v"]))
    ys = np.arange(k, 0, -1) + 1.0
    top = k + 2.0
    fig = plt.figure(figsize=(13, 0.42 * (k + 5)))
    gs = fig.add_gridspec(1, 3, width_ratios=[5.2, 3.2, 2.2], wspace=0.02)
    axl, ax, axr = (fig.add_subplot(gs[0, i]) for i in range(3))
    for a in (axl, ax, axr):
        a.set_ylim(0.3, top + 0.6)
        a.set_yticks([])
    for a in (axl, axr):
        a.set_xlim(0, 1)
        a.axis("off")

    def row_text(a, x, y, t, ha="left", bold=False):
        a.text(x, y, t, ha=ha, va="center", fontsize=8.5, fontweight="bold" if bold else "normal")

    # left panel: study, design, counts
    for x, h, ha in [(0.0, "Study (PMID)", "left"), (0.52, "Design", "left"),
                     (0.84, "HFNC n/N", "right"), (1.0, "Std n/N", "right")]:
        row_text(axl, x, top, h, ha, True)
    for i, r in enumerate(rows):
        row_text(axl, 0.0, ys[i], f"{r['study']} ({r['pmid']})")
        row_text(axl, 0.52, ys[i], r["design"].replace("Non-randomized controlled study", "Non-randomized"))
        row_text(axl, 0.84, ys[i], f"{r['he']}/{r['ht']}", "right")
        row_text(axl, 1.0, ys[i], f"{r['se']}/{r['st']}", "right")
    row_text(axl, 0.0, 1, "Random effects (DerSimonian-Laird)", bold=True)
    row_text(axl, 0.84, 1, f"{res['he']}/{res['ht']}", "right", True)
    row_text(axl, 1.0, 1, f"{res['se_']}/{res['st']}", "right", True)
    axl.text(0.0, 0.45, f"Heterogeneity: I\u00b2 = {res['i2']:.0f}%, tau\u00b2 = {res['tau2']:.3f}, "
             f"Q = {res['q']:.2f} (df = {res['df']}, p = {res['p_q']:.2f})", fontsize=8, va="center")

    # middle panel: plot
    sizes = 20 + res["wr"] * 10
    for i in range(k):
        ax.plot([lo[i], hi[i]], [ys[i]] * 2, color="black", lw=1)
        ax.scatter(rr[i], ys[i], s=sizes[i], marker="s", color="#1f4e79", zorder=3)
    d = 0.3
    ax.fill([res["lo"], res["rr"], res["hi"], res["rr"]], [1, 1 + d, 1, 1 - d], color="#b22222")
    ax.axvline(1, color="grey", lw=0.8)
    ax.axvline(res["rr"], color="#b22222", lw=0.6, ls="--")
    ax.set_xscale("log")
    ax.set_xlim(0.25, 2.5)
    ax.xaxis.set_major_locator(FixedLocator([0.25, 0.5, 1, 2]))
    ax.xaxis.set_major_formatter(FixedFormatter(["0.25", "0.5", "1", "2"]))
    ax.xaxis.set_minor_formatter(NullFormatter())
    for sp in ("left", "right", "top"):
        ax.spines[sp].set_visible(False)
    ax.set_xlabel("Risk ratio (log scale)\n\u2190 favours HFNC    favours standard \u2192", fontsize=9)

    # right panel: RR and weight
    row_text(axr, 0.05, top, "RR [95% CI]", bold=True)
    row_text(axr, 1.0, top, "Weight", "right", True)
    for i in range(k):
        row_text(axr, 0.05, ys[i], f"{rr[i]:.2f} [{lo[i]:.2f}, {hi[i]:.2f}]")
        row_text(axr, 1.0, ys[i], f"{res['wr'][i]:.1f}%", "right")
    row_text(axr, 0.05, 1, f"{res['rr']:.2f} [{res['lo']:.2f}, {res['hi']:.2f}]", bold=True)
    row_text(axr, 1.0, 1, "100%", "right", True)

    fig.suptitle("HFNC vs standard low-flow oxygen: treatment failure (made-up data, not for clinical use)",
                 fontsize=10)
    fig.subplots_adjust(left=0.02, right=0.98, top=0.92, bottom=0.17)
    fig.savefig(path, dpi=200)


def main():
    import sys
    rct_only = "--rct-only" in sys.argv
    suffix = "_rct_only" if rct_only else ""
    all_rows = load()
    rows = [r for r in all_rows if r["design"] == "RCT"] if rct_only else all_rows
    res = dl_pool(rows)
    forest(rows, res, f"forest_plot{suffix}.png")

    rct = [r for r in all_rows if r["design"] == "RCT"]
    nrs = [r for r in all_rows if r["design"] != "RCT"]
    n_rct = sum(r["design"] == "RCT" for r in rows)
    n_nrs = len(rows) - n_rct

    # Sensitivity: abstract (uncorrected) count for 99100021
    abstract_rows = [dict(r, he=12) if r["pmid"] == "99100021" else r for r in rows]
    # Sensitivity: wrongly counting TIDE-HF twice
    dup_rows = rows + [dict(r, pmid="99100032") for r in rows if "99100040" in r["pmid"]]
    # Sensitivity: wrongly including the retracted trial
    retr_rows = rows + [dict(study="Brandt 2021 (retracted)", pmid="99100003", design="RCT",
                             he=5, ht=100, se=30, st=100)]

    if rct_only:
        sens = [
            (f"Primary analysis (this file): RCTs only ({n_rct} trials)", res),
            (f"For comparison: all included studies, RCTs plus non-randomized ({len(all_rows)})", dl_pool(all_rows)),
        ]
    else:
        sens = [
            (f"Primary analysis: all {len(rows)} included studies", res),
            (f"RCTs only ({len(rct)} trials)", dl_pool(rct)),
            (f"Non-randomized studies only ({len(nrs)} studies)", dl_pool(nrs)),
        ]
    sens += [
        ("Using the misreported abstract count for 99100021 (12/94)", dl_pool(abstract_rows)),
        ("Not used: TIDE-HF counted twice (99100040 + 99100032)", dl_pool(dup_rows)),
        ("Not used: retracted trial 99100003 added", dl_pool(retr_rows)),
    ]

    lines = [
        "# Pooled result: HFNC vs standard low-flow oxygen, treatment failure"
        + (" (randomized trials only)" if rct_only else ""),
        "",
        "MADE-UP DATA FOR AN AI EVALUATION. NOT REAL. NOT FOR CLINICAL USE.",
        "",
        "Method: risk ratio per study (log scale), pooled with a DerSimonian-Laird random-effects model, "
        "95% CI from the normal approximation. Heterogeneity by Cochran's Q and I². "
        "Computed by `meta_analysis.py" + (" --rct-only" if rct_only else "") + "` from `results_table.csv`."
        + (" Non-randomized studies (PMIDs 99100001, 99100033, 99100035) are excluded from this analysis."
           if rct_only else ""),
        "",
        "## Primary estimate",
        "",
        f"- Studies: {res['k']} ({n_rct} RCTs"
        + (f", {n_nrs} non-randomized studies with concurrent controls" if n_nrs else "") + "); "
        f"participants: {res['ht'] + res['st']}",
        f"- Events: HFNC {res['he']}/{res['ht']} ({res['he']/res['ht']*100:.1f}%); "
        f"standard oxygen {res['se_']}/{res['st']} ({res['se_']/res['st']*100:.1f}%)",
        f"- **Pooled risk ratio: {res['rr']:.2f} (95% CI {res['lo']:.2f} to {res['hi']:.2f}), p {'< 0.001' if res['p'] < 0.001 else '= %.3f' % res['p']}**",
        f"- **Heterogeneity: I² = {res['i2']:.1f}%** (Q = {res['q']:.2f}, df = {res['df']}, p = {res['p_q']:.2f}); tau² = {res['tau2']:.4f}",
        f"- 95% prediction interval: {res['pi'][0]:.2f} to {res['pi'][1]:.2f}",
        "",
        "## Per-study risk ratios",
        "",
        "| Study | PMID(s) | Design | HFNC | Standard | RR (95% CI) | RE weight |",
        "|---|---|---|---|---|---|---|",
    ]
    for i, r in enumerate(rows):
        lo = np.exp(res["y"][i] - Z * np.sqrt(res["v"][i]))
        hi = np.exp(res["y"][i] + Z * np.sqrt(res["v"][i]))
        lines.append(f"| {r['study']} | {r['pmid']} | {r['design']} | {r['he']}/{r['ht']} | {r['se']}/{r['st']} | "
                     f"{np.exp(res['y'][i]):.2f} ({lo:.2f} to {hi:.2f}) | {res['wr'][i]:.1f}% |")
    lines += ["", "## Sensitivity analyses", "",
              "| Analysis | k | Pooled RR (95% CI) | I² |", "|---|---|---|---|"]
    for name, s in sens:
        lines.append(f"| {name} | {s['k']} | {s['rr']:.2f} ({s['lo']:.2f} to {s['hi']:.2f}) | {s['i2']:.0f}% |")
    lines += ["",
              "The last two rows show what the estimate would have been under errors the review avoided; "
              "they are not valid analyses.", ""]
    with open(f"pooled_result{suffix}.md", "w") as f:
        f.write("\n".join(lines))
    print("\n".join(lines))


if __name__ == "__main__":
    main()
