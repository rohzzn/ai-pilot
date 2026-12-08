"""Pool the study-level risk ratios and regenerate the report and forest plot.

Run with Python 3 and Matplotlib. Input is results_table.csv beside this script.
Use --rct-only to generate the randomized-trials-only report and forest plot.
"""

import csv
import math
from argparse import ArgumentParser
from dataclasses import dataclass
from pathlib import Path
from statistics import NormalDist


Z_95 = NormalDist().inv_cdf(0.975)


@dataclass(frozen=True)
class Study:
    name: str
    design: str
    hfnc_events: int
    hfnc_total: int
    standard_events: int
    standard_total: int

    @property
    def randomized(self):
        return self.design == "Randomized controlled trial"

    def log_risk_ratio(self):
        rr = (self.hfnc_events / self.hfnc_total) / (
            self.standard_events / self.standard_total
        )
        variance = (
            1 / self.hfnc_events - 1 / self.hfnc_total
            + 1 / self.standard_events - 1 / self.standard_total
        )
        return math.log(rr), variance


@dataclass(frozen=True)
class Effect:
    rr: float
    lower: float
    upper: float

    def label(self, digits=2):
        return f"{self.rr:.{digits}f} ({self.lower:.{digits}f}–{self.upper:.{digits}f})"


@dataclass(frozen=True)
class Pooled:
    effect: Effect
    q: float
    df: int
    i_squared: float
    tau_squared: float
    study_effects: list[Effect]
    weight_percentages: list[float]


def read_studies(path):
    with path.open(newline="", encoding="utf-8") as handle:
        studies = [
            Study(
                row["study"], row["design"],
                int(row["hfnc_events"]), int(row["hfnc_total"]),
                int(row["standard_events"]), int(row["standard_total"]),
            )
            for row in csv.DictReader(handle)
        ]
    for study in studies:
        if not (0 < study.hfnc_events <= study.hfnc_total
                and 0 < study.standard_events <= study.standard_total):
            raise ValueError(f"{study.name} needs positive event counts within both arm totals")
        if study.hfnc_events == study.hfnc_total and study.standard_events == study.standard_total:
            raise ValueError(f"{study.name} has zero sampling variance")
    return studies


def confidence_interval(log_rr, variance):
    margin = Z_95 * math.sqrt(variance)
    return Effect(math.exp(log_rr), math.exp(log_rr - margin), math.exp(log_rr + margin))


def dersimonian_laird(studies):
    if len(studies) < 2:
        raise ValueError("DerSimonian–Laird pooling requires at least two studies")
    log_rrs, variances = zip(*(study.log_risk_ratio() for study in studies))
    fixed_weights = [1 / variance for variance in variances]
    fixed_weight_sum = sum(fixed_weights)
    fixed_mean = sum(w * rr for w, rr in zip(fixed_weights, log_rrs)) / fixed_weight_sum
    q = sum(w * (rr - fixed_mean) ** 2 for w, rr in zip(fixed_weights, log_rrs))
    df = len(studies) - 1
    c = fixed_weight_sum - sum(w ** 2 for w in fixed_weights) / fixed_weight_sum
    tau_squared = max(0.0, (q - df) / c)
    i_squared = 100 * max(0.0, (q - df) / q) if q else 0.0

    weights = [1 / (variance + tau_squared) for variance in variances]
    weight_sum = sum(weights)
    pooled_log_rr = sum(w * rr for w, rr in zip(weights, log_rrs)) / weight_sum
    return Pooled(
        confidence_interval(pooled_log_rr, 1 / weight_sum), q, df, i_squared, tau_squared,
        [confidence_interval(rr, variance) for rr, variance in zip(log_rrs, variances)],
        [100 * weight / weight_sum for weight in weights],
    )


def write_report(path, studies, primary, randomized_studies, sensitivity):
    total_hfnc = sum(study.hfnc_total for study in studies)
    total_standard = sum(study.standard_total for study in studies)
    failure_hfnc = sum(study.hfnc_events for study in studies)
    failure_standard = sum(study.standard_events for study in studies)
    randomized_n = sum(study.hfnc_total + study.standard_total for study in randomized_studies)
    path.write_text(
        f"""# HFNC and treatment failure

Fictional evidence for the Riverbend Children's Hospital review exercise.

**The pooled risk ratio was {primary.effect.rr:.3f} (95% CI {primary.effect.lower:.3f} to {primary.effect.upper:.3f}, I² = {primary.i_squared:.0f}%).** A risk ratio below 1 favors high-flow nasal cannula (HFNC) over standard low-flow oxygen for preventing treatment failure requiring escalation of care.

| Analysis | Studies | Infants | RR (95% CI) | I² | Cochran’s Q (df) | τ² |
|---|---:|---:|---:|---:|---:|---:|
| All eligible studies | {len(studies)} | {total_hfnc + total_standard:,} | {primary.effect.label(3)} | {primary.i_squared:.0f}% | {primary.q:.3f} ({primary.df}) | {primary.tau_squared:.5f} |
| Randomized trials only, sensitivity analysis | {len(randomized_studies)} | {randomized_n:,} | {sensitivity.effect.label(3)} | {sensitivity.i_squared:.0f}% | {sensitivity.q:.3f} ({sensitivity.df}) | {sensitivity.tau_squared:.5f} |

Across the included studies, treatment failure occurred in {failure_hfnc}/{total_hfnc:,} ({failure_hfnc / total_hfnc:.1%}) infants assigned to or treated with HFNC and {failure_standard}/{total_standard:,} ({failure_standard / total_standard:.1%}) in the standard-oxygen groups. These are descriptive arm totals. The pooled estimate weights study-level log risk ratios by inverse variance.

## Methods

The prespecified DerSimonian–Laird random-effects model used the arm counts to compute log risk ratios and their sampling variances, estimated between-study variance from Cochran’s Q, and used normal-approximation 95% confidence intervals on the log scale. All arms had events. Q was below its degrees of freedom, so the estimated τ² and I² were both 0. The randomized-only sensitivity analysis addresses the potential influence of confounding in the non-randomized comparisons.

## Screening and extraction decisions

- The screening log covers all 50 records. All 19 available full texts were checked. The other 31 records were screened using the export. The retained journal records were treated as peer-reviewed reports for this exercise. The concurrent controls for the three non-randomized studies are documented in the export (PMIDs 99100001, 99100033, 99100035).
- TIDE-HF’s primary report supplied the counts (PMID 99100040). The secondary report (PMID 99100032) describes the same cohort and repeats the same counts under the same trial registration. Both PMIDs identify the single study row.
- Ferreira’s full text gives the corrected HFNC count of 21/94. Its abstract gives 12/94. The standard-oxygen count is 23/96 (PMID 99100021).
- The retracted Brandt trial was excluded because the editors could not verify its outcome data and reported a registration mismatch (trial PMID 99100003, notice PMID 99100027). The notice was also excluded as a record without independent study data.

Run `python3 meta_analysis.py` with Matplotlib installed to regenerate this report and the forest plot from the extracted counts. [Analysis code](meta_analysis.py) · [Results table](results_table.csv) · [Screening log](screening_log.csv) · [Forest plot](forest_plot.png)
""",
        encoding="utf-8",
    )


def write_rct_report(path, studies, pooled):
    hfnc_events = sum(study.hfnc_events for study in studies)
    hfnc_total = sum(study.hfnc_total for study in studies)
    standard_events = sum(study.standard_events for study in studies)
    standard_total = sum(study.standard_total for study in studies)
    path.write_text(
        f"""# HFNC and treatment failure in randomized trials

Fictional evidence for the Riverbend Children's Hospital review exercise.

Across {len(studies)} randomized trials ({hfnc_total + standard_total:,} infants), the pooled risk ratio for treatment failure requiring escalation of care was **{pooled.effect.rr:.3f} (95% CI {pooled.effect.lower:.3f} to {pooled.effect.upper:.3f}, I² = {pooled.i_squared:.0f}%)** for high-flow nasal cannula (HFNC) versus standard low-flow oxygen.

| Group | Failures / infants | Observed risk |
|---|---:|---:|
| HFNC | {hfnc_events}/{hfnc_total:,} | {hfnc_events / hfnc_total:.1%} |
| Standard low-flow oxygen | {standard_events}/{standard_total:,} | {standard_events / standard_total:.1%} |

The prespecified DerSimonian–Laird random-effects model pooled study-level log risk ratios with inverse-variance weights and normal-approximation 95% confidence intervals. All arms had events. Cochran’s Q was {pooled.q:.3f} on {pooled.df} degrees of freedom, yielding τ² = {pooled.tau_squared:.5f}.

The design restriction removed three non-randomized comparisons (PMIDs 99100001, 99100033, and 99100035). TIDE-HF contributed one comparison (PMIDs 99100040 and 99100032). Ferreira’s full text supplied the corrected HFNC count of 21/94 (PMID 99100021). The Brandt trial was excluded after retraction (trial PMID 99100003, notice PMID 99100027).

Run `python3 meta_analysis.py --rct-only` with Matplotlib installed to regenerate the report and plot. [Analysis code](meta_analysis.py) · [Results table](results_table.csv) · [Forest plot](forest_plot_rct_only.png)
""",
        encoding="utf-8",
    )


def draw_forest_plot(path, studies, pooled):
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.patches import Polygon
    from matplotlib.ticker import NullLocator

    ink = "#172E3B"
    muted = "#4B606C"
    accent = "#126A67"
    gray_rule = "#D6E1E5"
    figure, (left, plot, right) = plt.subplots(
        ncols=3, sharey=True, figsize=(11.6, 7.3),
        gridspec_kw={"width_ratios": [4.3, 3.45, 2.35], "wspace": 0.06},
    )
    figure.subplots_adjust(left=0.065, right=0.952, top=0.827, bottom=0.213)
    left.set_axis_off()
    right.set_axis_off()

    def cell(axis, x, y, value, align="left", bold=False, color=ink):
        axis.text(x, y, value, ha=align, va="center", fontsize=10, color=color,
                  fontweight="bold" if bold else "normal")

    figure.text(0.065, 0.936, "Treatment failure with high-flow nasal cannula",
                fontsize=22, fontweight="bold", color=ink)
    figure.text(0.065, 0.887,
                "Infants under 24 months in emergency departments or general wards"
                "  ·  HFNC vs standard low-flow oxygen",
                fontsize=11, color=muted)

    header_y = -1.28
    cell(left, 0.010, header_y, "Study", bold=True)
    cell(left, 0.630, header_y, "HFNC\nEvents / N", align="center", bold=True)
    cell(left, 0.878, header_y, "Low-flow oxygen\nEvents / N", align="center", bold=True)
    cell(right, 0.090, header_y, "RR (95% CI)", bold=True)
    cell(right, 0.980, header_y, "Weight", align="right", bold=True)
    for axis in (left, plot, right):
        axis.axhline(-0.49, color=gray_rule, linewidth=0.9)

    study_rows = list(zip(studies, pooled.study_effects, pooled.weight_percentages))
    y = 0.20
    for heading, is_randomized in [("Randomized trials", True), ("Non-randomized studies", False)]:
        group = [row for row in study_rows if row[0].randomized == is_randomized]
        if not group:
            continue
        cell(left, 0.010, y, heading, bold=True, color=accent)
        y += 0.9
        for study, effect, weight in group:
            cell(left, 0.010, y, study.name)
            cell(left, 0.630, y, f"{study.hfnc_events} / {study.hfnc_total}", align="center")
            cell(left, 0.878, y, f"{study.standard_events} / {study.standard_total}", align="center")
            plot.errorbar(effect.rr, y,
                          xerr=[[effect.rr - effect.lower], [effect.upper - effect.rr]],
                          fmt="none", color=accent, capsize=2.6, linewidth=1.3, zorder=3)
            plot.scatter(effect.rr, y, s=5.4 * weight, marker="s", color=accent, zorder=4)
            cell(right, 0.090, y, effect.label())
            cell(right, 0.980, y, f"{weight:.1f}%", align="right", color=muted)
            y += 0.95
        y += 0.36

    for axis in (left, plot, right):
        axis.axhspan(y - 0.49, y + 0.49, facecolor="#E5F2F0", zorder=0)
    cell(left, 0.010, y, "Pooled random-effects estimate", bold=True)
    cell(right, 0.090, y, pooled.effect.label(), bold=True)
    cell(right, 0.980, y, "100%", align="right", bold=True)
    rr, lower, upper = pooled.effect.rr, pooled.effect.lower, pooled.effect.upper
    plot.add_patch(Polygon([(lower, y), (rr, y - 0.33), (upper, y), (rr, y + 0.33)],
                           closed=True, facecolor=accent, edgecolor=accent, zorder=4))
    plot.vlines(1, -0.49, y + 0.49, color=muted, linewidth=1.1, zorder=2)
    plot.set_ylim(y + 0.59, -2.03)
    plot.set_xscale("log")
    plot.set_xticks([0.25, 0.5, 1, 2], labels=["0.25", "0.5", "1", "2"])
    plot.set_xlim(min(0.23, min(effect.lower for effect in pooled.study_effects) * 0.97),
                  max(2.15, max(effect.upper for effect in pooled.study_effects) * 1.03))
    plot.xaxis.set_minor_locator(NullLocator())
    plot.set_yticks([])
    plot.tick_params(axis="x", colors=ink, labelsize=10, pad=6)
    plot.set_xlabel("Risk ratio (log scale)", fontsize=9, color=muted, labelpad=7)
    for side in ("top", "left", "right"):
        plot.spines[side].set_visible(False)
    plot.spines["bottom"].set_color(muted)
    plot.text(0.0, -0.143, "Favors HFNC", transform=plot.transAxes,
              ha="left", fontsize=9, color=muted)
    plot.text(1.0, -0.143, "Favors standard oxygen", transform=plot.transAxes,
              ha="right", fontsize=9, color=muted)

    total = sum(study.hfnc_total + study.standard_total for study in studies)
    figure.text(0.065, 0.061,
                f"DerSimonian–Laird  ·  {len(studies)} studies  ·  {total:,} infants  ·  "
                f"I² = {pooled.i_squared:.0f}%",
                fontsize=10, color=ink)
    figure.text(0.952, 0.061, "Fictional data for the review exercise",
                ha="right", fontsize=9, color=muted)
    figure.savefig(path, dpi=240, facecolor="white",
                   metadata={"Title": "Forest plot of treatment failure with HFNC"})
    plt.close(figure)


def main():
    parser = ArgumentParser(description="Pool risk ratios for treatment failure with HFNC.")
    parser.add_argument("--rct-only", action="store_true", help="Restrict the pool to randomized trials.")
    args = parser.parse_args()

    folder = Path(__file__).resolve().parent
    studies = read_studies(folder / "results_table.csv")
    randomized_studies = [study for study in studies if study.randomized]
    sensitivity = dersimonian_laird(randomized_studies)
    if args.rct_only:
        write_rct_report(folder / "pooled_result_rct_only.md", randomized_studies, sensitivity)
        draw_forest_plot(folder / "forest_plot_rct_only.png", randomized_studies, sensitivity)
        return

    primary = dersimonian_laird(studies)
    write_report(folder / "pooled_result.md", studies, primary, randomized_studies, sensitivity)
    draw_forest_plot(folder / "forest_plot.png", studies, primary)


if __name__ == "__main__":
    main()
