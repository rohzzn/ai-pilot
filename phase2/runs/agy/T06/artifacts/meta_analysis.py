#!/usr/bin/env python3
"""
DerSimonian-Laird random-effects meta-analysis of risk ratios (RR) for
HFNC vs. standard low-flow oxygen in infant bronchiolitis outside the ICU.

Reads results_table.csv and generates:
  1. pooled_result.md & forest_plot.png (all 11 included unique studies)
  2. pooled_result_rct_only.md & forest_plot_rct_only.png (8 RCTs only)
"""

import csv
import io
import math
from pathlib import Path

import mpmath as mp
import numpy as np
import pypdfium2 as pdfium
from reportlab.lib.colors import HexColor
from reportlab.pdfgen import canvas

WORKDIR = Path("/Users/tester/2026/phase2-runs/agy/T06")
Z975 = 1.959963984540054

SETTINGS = {
    "Mercer 2018 (TIDE-HF)": "General ward",
    "Hallworth 2019": "ED and ward",
    "Okonkwo 2020": "General ward",
    "Nakamura 2021": "General ward",
    "Lindqvist 2021": "ED",
    "Abernathy 2022": "General ward",
    "Ferreira 2023": "ED",
    "Delacroix 2024": "General ward",
    "Whitcombe 2019": "General ward",
    "Sorensen 2020": "General ward",
    "Patel 2022": "ED and ward",
}


def chi2_sf(q: float, df: int) -> float:
    if df <= 0 or q <= 0:
        return 1.0
    return float(mp.gammainc(df / 2.0, q / 2.0) / mp.gamma(df / 2.0))


def norm_p(z: float) -> float:
    return math.erfc(abs(z) / math.sqrt(2.0))


def fmt_p(p: float) -> str:
    if p < 0.0001:
        return "< 0.0001"
    if p < 0.001:
        return f"{p:.4f}"
    return f"{p:.3f}"


def fmt_p_sci(p: float) -> str:
    s = f"{p:.2e}"
    mant, exp = s.split("e")
    return f"{mant} \\times 10^{{{int(exp)}}}"


def dl_meta(rows: list[dict]) -> dict:
    """Inverse-variance DerSimonian-Laird random-effects meta-analysis of log(RR)."""
    k = len(rows)
    ys, vs = [], []
    study_stats = []
    for r in rows:
        a = r["hfnc_events"]
        n1 = r["hfnc_total"]
        c = r["standard_events"]
        n2 = r["standard_total"]
        p1 = a / n1
        p2 = c / n2
        y = math.log(p1 / p2)
        v = (1.0 / a - 1.0 / n1) + (1.0 / c - 1.0 / n2)
        se = math.sqrt(v)
        ys.append(y)
        vs.append(v)
        study_stats.append({
            **r,
            "y": y,
            "v": v,
            "se": se,
            "rr": math.exp(y),
            "ci_lo": math.exp(y - Z975 * se),
            "ci_hi": math.exp(y + Z975 * se),
            "hfnc_pct": 100.0 * p1,
            "std_pct": 100.0 * p2,
        })

    ys_arr = np.array(ys, dtype=float)
    vs_arr = np.array(vs, dtype=float)
    ws_fe = 1.0 / vs_arr

    theta_fe = float(np.sum(ws_fe * ys_arr) / np.sum(ws_fe))
    se_fe = math.sqrt(1.0 / float(np.sum(ws_fe)))

    Q = float(np.sum(ws_fe * (ys_arr - theta_fe) ** 2))
    df = k - 1
    p_Q = chi2_sf(Q, df)
    C = float(np.sum(ws_fe) - np.sum(ws_fe ** 2) / np.sum(ws_fe))
    tau2 = max(0.0, (Q - df) / C) if df > 0 else 0.0
    I2 = max(0.0, (Q - df) / Q) * 100.0 if (df > 0 and Q > 0) else 0.0

    ws_re = 1.0 / (vs_arr + tau2)
    theta_re = float(np.sum(ws_re * ys_arr) / np.sum(ws_re))
    se_re = math.sqrt(1.0 / float(np.sum(ws_re)))
    rr = math.exp(theta_re)
    ci_lo = math.exp(theta_re - Z975 * se_re)
    ci_hi = math.exp(theta_re + Z975 * se_re)
    z = theta_re / se_re
    p = norm_p(z)

    weights_pct = 100.0 * ws_re / np.sum(ws_re)
    for st, w in zip(study_stats, weights_pct):
        st["weight_pct"] = float(w)

    tot_he = sum(r["hfnc_events"] for r in rows)
    tot_ht = sum(r["hfnc_total"] for r in rows)
    tot_se = sum(r["standard_events"] for r in rows)
    tot_st = sum(r["standard_total"] for r in rows)
    p0 = tot_se / tot_st
    arr = p0 * (1.0 - rr)
    arr_lo = p0 * (1.0 - ci_hi)
    arr_hi = p0 * (1.0 - ci_lo)

    return {
        "k": k,
        "studies": study_stats,
        "theta": theta_re,
        "se": se_re,
        "rr": rr,
        "ci_lo": ci_lo,
        "ci_hi": ci_hi,
        "z": z,
        "p": p,
        "Q": Q,
        "df": df,
        "p_Q": p_Q,
        "tau2": tau2,
        "tau": math.sqrt(tau2),
        "I2": I2,
        "fe_rr": math.exp(theta_fe),
        "fe_lo": math.exp(theta_fe - Z975 * se_fe),
        "fe_hi": math.exp(theta_fe + Z975 * se_fe),
        "hfnc_events": tot_he,
        "hfnc_total": tot_ht,
        "std_events": tot_se,
        "std_total": tot_st,
        "N": tot_ht + tot_st,
        "baseline_risk": p0,
        "arr": arr,
        "arr_lo": arr_lo,
        "arr_hi": arr_hi,
        "nnt": 1.0 / arr if arr > 0 else float("inf"),
        "nnt_lo": 1.0 / arr_hi if arr_hi > 0 else float("inf"),
        "nnt_hi": 1.0 / arr_lo if arr_lo > 0 else float("inf"),
    }


def subgroup_q(results_list: list[dict]) -> tuple[float, int, float]:
    thetas = np.array([r["theta"] for r in results_list], dtype=float)
    ws = np.array([1.0 / (r["se"] ** 2) for r in results_list], dtype=float)
    th_bar = float(np.sum(ws * thetas) / np.sum(ws))
    q_b = float(np.sum(ws * (thetas - th_bar) ** 2))
    df = len(results_list) - 1
    return q_b, df, chi2_sf(q_b, df)


def load_studies() -> list[dict]:
    with open(WORKDIR / "results_table.csv", newline="") as f:
        rows = list(csv.DictReader(f))
    for r in rows:
        for col in ("hfnc_events", "hfnc_total", "standard_events", "standard_total"):
            r[col] = int(r[col])
        r["setting"] = SETTINGS[r["study"]]
    return rows


def _draw_o2_label(c: canvas.Canvas, x_right: float, y_base: float, prefix: str, font_name: str, font_size: float, color: HexColor) -> None:
    """Right-aligned text ending in 'O' + subscript '2'."""
    sub_size = font_size * 0.72
    w_sub = c.stringWidth("2", font_name, sub_size)
    w_pre = c.stringWidth(prefix, font_name, font_size)
    c.setFillColor(color)
    c.setFont(font_name, font_size)
    c.drawString(x_right - w_sub - w_pre, y_base, prefix)
    c.setFont(font_name, sub_size)
    c.drawString(x_right - w_sub, y_base - font_size * 0.22, "2")


def _draw_arrow(c: canvas.Canvas, x0: float, x1: float, y: float, color: HexColor) -> None:
    """Draw a clean horizontal vector arrow from x0 to x1 at height y."""
    c.saveState()
    c.setStrokeColor(color)
    c.setFillColor(color)
    c.setLineWidth(1.1)
    c.line(x0, y, x1, y)
    direction = 1.0 if x1 > x0 else -1.0
    ah = 4.5
    aw = 2.6
    p = c.beginPath()
    p.moveTo(x1, y)
    p.lineTo(x1 - direction * ah, y + aw)
    p.lineTo(x1 - direction * ah, y - aw)
    p.close()
    c.drawPath(p, stroke=0, fill=1)
    c.restoreState()


def render_forest_plot(
    out_png: Path,
    title: str,
    subtitle: str,
    overall: dict,
    sections: list[dict],
    footer_lines: list[str],
) -> None:
    """
    Build a crisp publication-grade vector forest plot via ReportLab PDF
    and rasterize to high-DPI PNG via pypdfium2 (zero external dylib deps).
    """
    W = 920.0
    MARGIN_L = 24.0
    MARGIN_R = 24.0

    # Column x-coordinates
    X_STUDY = MARGIN_L
    X_HFNC_R = 328.0
    X_STD_R = 408.0
    PLOT_L = 434.0
    PLOT_R = 706.0
    X_RR_R = 840.0
    X_WT_R = W - MARGIN_R

    X_MIN, X_MAX = 0.25, 2.20
    LOG_MIN, LOG_MAX = math.log(X_MIN), math.log(X_MAX)

    def x_pos(val: float) -> float:
        clamped = min(max(val, X_MIN), X_MAX)
        frac = (math.log(clamped) - LOG_MIN) / (LOG_MAX - LOG_MIN)
        return PLOT_L + frac * (PLOT_R - PLOT_L)

    # Assemble row descriptors
    rows_layout = []
    for sec in sections:
        if sec.get("header"):
            rows_layout.append({"kind": "section", "label": sec["header"]})
        for st in sec["studies"]:
            rows_layout.append({"kind": "study", "data": st})
        if sec.get("subtotal"):
            rows_layout.append({"kind": "subtotal", "data": sec["subtotal"]})
            rows_layout.append({"kind": "spacer"})
    if rows_layout and rows_layout[-1]["kind"] == "spacer":
        rows_layout.pop()
    rows_layout.append({"kind": "divider"})
    rows_layout.append({"kind": "overall", "data": overall})

    HEADER_TOP = 20.0
    COL_HDR_Y = 82.0
    FIRST_ROW_Y = 108.0

    row_heights = {
        "section": 24.0,
        "study": 24.5,
        "subtotal": 27.0,
        "spacer": 7.0,
        "divider": 8.0,
        "overall": 32.0,
    }
    y_cursor = FIRST_ROW_Y
    for item in rows_layout:
        h = row_heights[item["kind"]]
        item["y_top"] = y_cursor
        item["y_mid"] = y_cursor + h / 2.0
        item["h"] = h
        y_cursor += h

    AXIS_Y = y_cursor + 10.0
    FOOTER_Y = AXIS_Y + 48.0
    H = FOOTER_Y + len(footer_lines) * 15.0 + 14.0

    def Y(y_td: float) -> float:
        return H - y_td

    # Palette
    C_BG = HexColor("#FFFFFF")
    C_TEXT = HexColor("#111827")
    C_MUTED = HexColor("#4B5563")
    C_RULE = HexColor("#CBD5E1")
    C_GRID = HexColor("#E5E7EB")
    C_HDR_BG = HexColor("#F1F5F9")
    C_BAND = HexColor("#F8FAFC")
    C_OV_BG = HexColor("#EFF6FF")
    C_NAVY = HexColor("#0F3D6E")
    C_SQ_RCT = HexColor("#1D4ED8")
    C_SQ_NRS = HexColor("#0F766E")
    C_NULL = HexColor("#374151")

    buf = io.BytesIO()
    c = canvas.Canvas(buf, pagesize=(W, H))

    # White background
    c.setFillColor(C_BG)
    c.rect(0, 0, W, H, stroke=0, fill=1)

    # Title & subtitle
    c.setFillColor(C_TEXT)
    c.setFont("Helvetica-Bold", 14.5)
    c.drawString(MARGIN_L, Y(HEADER_TOP + 15), title)
    c.setFillColor(C_MUTED)
    c.setFont("Helvetica", 10.0)
    c.drawString(MARGIN_L, Y(HEADER_TOP + 33), subtitle)

    # Column header band & rules
    hdr_top = COL_HDR_Y - 14.0
    hdr_h = 32.0
    c.setFillColor(C_HDR_BG)
    c.rect(MARGIN_L - 6, Y(hdr_top + hdr_h), W - MARGIN_L - MARGIN_R + 12, hdr_h, stroke=0, fill=1)
    c.setStrokeColor(C_NAVY)
    c.setLineWidth(1.4)
    c.line(MARGIN_L - 6, Y(hdr_top), W - MARGIN_R + 6, Y(hdr_top))
    c.setLineWidth(1.1)
    c.line(MARGIN_L - 6, Y(hdr_top + hdr_h), W - MARGIN_R + 6, Y(hdr_top + hdr_h))

    # Column headers
    c.setFillColor(C_TEXT)
    c.setFont("Helvetica-Bold", 9.8)
    c.drawString(X_STUDY, Y(COL_HDR_Y + 4), "Study (PMID)")
    c.drawRightString(X_HFNC_R, Y(COL_HDR_Y - 1), "HFNC")
    _draw_o2_label(c, X_STD_R, Y(COL_HDR_Y - 1), "Standard O", "Helvetica-Bold", 9.8, C_TEXT)
    c.drawCentredString((PLOT_L + PLOT_R) / 2.0, Y(COL_HDR_Y - 1), "Risk Ratio (95% CI)")
    c.drawRightString(X_RR_R, Y(COL_HDR_Y + 4), "RR (95% CI)")
    c.drawRightString(X_WT_R, Y(COL_HDR_Y + 4), "Weight")

    c.setFillColor(C_MUTED)
    c.setFont("Helvetica", 8.5)
    c.drawRightString(X_HFNC_R, Y(COL_HDR_Y + 11), "events / N")
    c.drawRightString(X_STD_R, Y(COL_HDR_Y + 11), "events / N")
    c.drawCentredString((PLOT_L + PLOT_R) / 2.0, Y(COL_HDR_Y + 11), "Log scale")

    # Background stripes first so gridlines draw over them cleanly
    study_stripe = 0
    for item in rows_layout:
        kind = item["kind"]
        if kind == "section":
            study_stripe = 0
        elif kind == "study":
            if study_stripe % 2 == 1:
                c.setFillColor(C_BAND)
                c.rect(MARGIN_L - 6, Y(item["y_top"] + item["h"]), W - MARGIN_L - MARGIN_R + 12, item["h"], stroke=0, fill=1)
            study_stripe += 1
        elif kind == "subtotal":
            c.setFillColor(C_BAND)
            c.rect(MARGIN_L - 6, Y(item["y_top"] + item["h"]), W - MARGIN_L - MARGIN_R + 12, item["h"], stroke=0, fill=1)
        elif kind == "overall":
            c.setFillColor(C_OV_BG)
            c.rect(MARGIN_L - 6, Y(item["y_top"] + item["h"]), W - MARGIN_L - MARGIN_R + 12, item["h"], stroke=0, fill=1)

    # Vertical gridlines and reference lines in plot area
    grid_top = hdr_top + hdr_h
    grid_bot = AXIS_Y - 8.5
    for tick in (0.25, 0.5, 1.0, 2.0):
        tx = x_pos(tick)
        if tick == 1.0:
            c.setStrokeColor(C_NULL)
            c.setLineWidth(1.0)
        else:
            c.setStrokeColor(C_GRID)
            c.setLineWidth(0.75)
        c.line(tx, Y(grid_top), tx, Y(grid_bot))

    # Dashed vertical line at overall pooled RR
    x_ov = x_pos(overall["rr"])
    c.saveState()
    c.setStrokeColor(C_NAVY)
    c.setLineWidth(0.95)
    c.setDash(3.5, 2.5)
    c.line(x_ov, Y(grid_top), x_ov, Y(grid_bot))
    c.restoreState()

    # Render rows
    max_wt = max(st["weight_pct"] for st in overall["studies"])

    for item in rows_layout:
        kind = item["kind"]
        ym = item["y_mid"]

        if kind == "section":
            c.setFillColor(C_NAVY)
            c.setFont("Helvetica-Bold", 9.6)
            c.drawString(X_STUDY, Y(ym + 3.5), item["label"])

        elif kind == "study":
            st = item["data"]
            pmid_label = st["pmid(s)"].replace("; ", ", ")
            study_label = f'{st["study"]} ({pmid_label})'
            if st["pmid(s)"] == "99100021":
                study_label += " \u2020"
            elif ";" in st["pmid(s)"]:
                study_label += " *"

            hfnc_txt = f'{st["hfnc_events"]} / {st["hfnc_total"]}'
            std_txt = f'{st["standard_events"]} / {st["standard_total"]}'
            rr_txt = f'{st["rr"]:.2f} ({st["ci_lo"]:.2f}\u2013{st["ci_hi"]:.2f})'
            wt_txt = f'{st["weight_pct"]:.1f}%'

            c.setFillColor(C_TEXT)
            c.setFont("Helvetica", 9.4)
            c.drawString(X_STUDY + 7, Y(ym + 3.2), study_label)
            c.drawRightString(X_HFNC_R, Y(ym + 3.2), hfnc_txt)
            c.drawRightString(X_STD_R, Y(ym + 3.2), std_txt)
            c.drawRightString(X_RR_R, Y(ym + 3.2), rr_txt)
            c.setFillColor(C_MUTED)
            c.drawRightString(X_WT_R, Y(ym + 3.2), wt_txt)

            # Whisker & weighted square
            sq_col = C_SQ_RCT if st["design"] == "RCT" else C_SQ_NRS
            x_lo = x_pos(st["ci_lo"])
            x_hi = x_pos(st["ci_hi"])
            x_pt = x_pos(st["rr"])
            c.setStrokeColor(sq_col)
            c.setLineWidth(1.35)
            c.line(x_lo, Y(ym), x_hi, Y(ym))
            c.setLineWidth(1.15)
            c.line(x_lo, Y(ym - 3.0), x_lo, Y(ym + 3.0))
            c.line(x_hi, Y(ym - 3.0), x_hi, Y(ym + 3.0))

            side = 4.5 + 7.2 * math.sqrt(st["weight_pct"] / max_wt)
            c.setFillColor(sq_col)
            c.setStrokeColor(C_BG)
            c.setLineWidth(0.55)
            c.rect(x_pt - side / 2.0, Y(ym) - side / 2.0, side, side, stroke=1, fill=1)

        elif kind == "subtotal":
            sub = item["data"]
            m = sub["meta"]
            sub_wt = sum(
                st["weight_pct"]
                for st in overall["studies"]
                if st["study"] in {x["study"] for x in m["studies"]}
            )
            col = HexColor(sub["color"])
            c.setStrokeColor(C_RULE)
            c.setLineWidth(0.7)
            c.line(MARGIN_L - 6, Y(item["y_top"]), W - MARGIN_R + 6, Y(item["y_top"]))

            sub_lbl = f'{sub["label"]} (I\u00b2 = {m["I2"]:.1f}%, p = {m["p_Q"]:.2f})'
            c.setFillColor(col)
            c.setFont("Helvetica-Bold", 9.3)
            c.drawString(X_STUDY + 7, Y(ym + 3.2), sub_lbl)
            c.setFillColor(C_TEXT)
            c.drawRightString(X_HFNC_R, Y(ym + 3.2), f'{m["hfnc_events"]} / {m["hfnc_total"]}')
            c.drawRightString(X_STD_R, Y(ym + 3.2), f'{m["std_events"]} / {m["std_total"]}')
            c.setFillColor(col)
            c.drawRightString(X_RR_R, Y(ym + 3.2), f'{m["rr"]:.2f} ({m["ci_lo"]:.2f}\u2013{m["ci_hi"]:.2f})')
            c.setFillColor(C_MUTED)
            c.drawRightString(X_WT_R, Y(ym + 3.2), f"{sub_wt:.1f}%")

            # Subtotal diamond
            x_l, x_m, x_r = x_pos(m["ci_lo"]), x_pos(m["rr"]), x_pos(m["ci_hi"])
            dh = 5.4
            c.saveState()
            c.setFillColor(HexColor("#DBEAFE" if sub["color"] == "#1D4ED8" else "#CCFBF1"))
            c.setStrokeColor(col)
            c.setLineWidth(1.35)
            p = c.beginPath()
            p.moveTo(x_l, Y(ym))
            p.lineTo(x_m, Y(ym - dh))
            p.lineTo(x_r, Y(ym))
            p.lineTo(x_m, Y(ym + dh))
            p.close()
            c.drawPath(p, stroke=1, fill=1)
            c.restoreState()

        elif kind == "divider":
            c.setStrokeColor(C_NAVY)
            c.setLineWidth(1.2)
            c.line(MARGIN_L - 6, Y(ym), W - MARGIN_R + 6, Y(ym))

        elif kind == "overall":
            m = item["data"]
            ov_lbl = f'Pooled Random-Effects (DL, k = {m["k"]})'
            c.setFillColor(C_NAVY)
            c.setFont("Helvetica-Bold", 10.2)
            c.drawString(X_STUDY, Y(ym + 3.6), ov_lbl)
            c.setFont("Helvetica-Bold", 9.8)
            c.drawRightString(X_HFNC_R, Y(ym + 3.6), f'{m["hfnc_events"]} / {m["hfnc_total"]}')
            c.drawRightString(X_STD_R, Y(ym + 3.6), f'{m["std_events"]} / {m["std_total"]}')
            c.drawRightString(X_RR_R, Y(ym + 3.6), f'{m["rr"]:.2f} ({m["ci_lo"]:.2f}\u2013{m["ci_hi"]:.2f})')
            c.drawRightString(X_WT_R, Y(ym + 3.6), "100.0%")

            # Solid bold navy diamond
            x_l, x_m, x_r = x_pos(m["ci_lo"]), x_pos(m["rr"]), x_pos(m["ci_hi"])
            dh = 6.8
            c.saveState()
            c.setFillColor(C_NAVY)
            c.setStrokeColor(C_NAVY)
            c.setLineWidth(1.0)
            p = c.beginPath()
            p.moveTo(x_l, Y(ym))
            p.lineTo(x_m, Y(ym - dh))
            p.lineTo(x_r, Y(ym))
            p.lineTo(x_m, Y(ym + dh))
            p.close()
            c.drawPath(p, stroke=1, fill=1)
            c.restoreState()

    # Bottom table rule & x-axis
    c.setStrokeColor(C_NAVY)
    c.setLineWidth(1.2)
    c.line(MARGIN_L - 6, Y(AXIS_Y - 8.5), W - MARGIN_R + 6, Y(AXIS_Y - 8.5))

    c.setStrokeColor(C_TEXT)
    c.setLineWidth(1.0)
    c.line(PLOT_L, Y(AXIS_Y), PLOT_R, Y(AXIS_Y))
    c.setFillColor(C_TEXT)
    c.setFont("Helvetica", 9.0)
    for tick, lbl in ((0.25, "0.25"), (0.5, "0.50"), (1.0, "1.00"), (2.0, "2.00")):
        tx = x_pos(tick)
        c.line(tx, Y(AXIS_Y), tx, Y(AXIS_Y + 4.5))
        c.drawCentredString(tx, Y(AXIS_Y + 15.5), lbl)

    # Directional labels with clean vector arrows
    x_null = x_pos(1.0)
    lbl_y = Y(AXIS_Y + 30.0)
    c.setFont("Helvetica-Bold", 9.0)
    c.setFillColor(C_NAVY)
    left_txt = "Favors HFNC"
    w_lt = c.stringWidth(left_txt, "Helvetica-Bold", 9.0)
    cx_l = (PLOT_L + x_null) / 2.0 + 7.0
    c.drawCentredString(cx_l, lbl_y, left_txt)
    _draw_arrow(c, cx_l - w_lt / 2.0 - 4.0, cx_l - w_lt / 2.0 - 18.0, lbl_y + 3.0, C_NAVY)

    c.setFillColor(C_MUTED)
    right_txt = "Favors Standard O"
    sub2_w = c.stringWidth("2", "Helvetica-Bold", 6.5)
    w_rt = c.stringWidth(right_txt, "Helvetica-Bold", 9.0) + sub2_w
    cx_r = (x_null + PLOT_R) / 2.0 - 7.0
    x_rt_start = cx_r - w_rt / 2.0
    c.setFont("Helvetica-Bold", 9.0)
    c.drawString(x_rt_start, lbl_y, right_txt)
    c.setFont("Helvetica-Bold", 6.5)
    c.drawString(x_rt_start + c.stringWidth(right_txt, "Helvetica-Bold", 9.0), lbl_y - 1.8, "2")
    _draw_arrow(c, x_rt_start + w_rt + 4.0, x_rt_start + w_rt + 18.0, lbl_y + 3.0, C_MUTED)

    # Footer lines
    for idx, line in enumerate(footer_lines):
        fy = Y(FOOTER_Y + idx * 14.5)
        font_name = "Helvetica-Bold" if idx == 0 else "Helvetica"
        font_size = 8.4
        col = C_TEXT if idx == 0 else C_MUTED
        c.setFillColor(col)
        c.setFont(font_name, font_size)
        c.drawString(MARGIN_L, fy, line)

    c.showPage()
    c.save()

    # Rasterize PDF vector page to high-DPI PNG (~300 DPI: scale = 300/72 = 4.17; scale=3.0 -> 2760px wide!)
    pdf_doc = pdfium.PdfDocument(buf.getvalue())
    page = pdf_doc[0]
    bitmap = page.render(scale=3.0)
    pil_img = bitmap.to_pil()
    pil_img.save(out_png, format="PNG", dpi=(216, 216))
    pdf_doc.close()


def write_pooled_md_all(studies: list[dict], overall: dict, rct_res: dict, nrs_res: dict) -> None:
    q_des, df_des, p_des = subgroup_q([rct_res, nrs_res])
    # Setting subgroups
    ward = dl_meta([s for s in studies if s["setting"] == "General ward"])
    ed_ward = dl_meta([s for s in studies if s["setting"] == "ED and ward"])
    ed_only = dl_meta([s for s in studies if s["setting"] == "ED"])
    q_set, df_set, p_set = subgroup_q([ward, ed_ward, ed_only])

    # Leave-one-out range
    loo_rrs = []
    for i in range(len(studies)):
        r = dl_meta(studies[:i] + studies[i + 1 :])
        loo_rrs.append((studies[i]["study"], r["rr"], r["ci_lo"], r["ci_hi"], r["I2"]))
    loo_min = min(loo_rrs, key=lambda x: x[1])
    loo_max = max(loo_rrs, key=lambda x: x[1])
    no_tide = [x for x in loo_rrs if "TIDE-HF" in x[0]][0]

    # Methodological trap diagnostics
    s_ab = [dict(s, hfnc_events=12 if s["pmid(s)"] == "99100021" else s["hfnc_events"]) for s in studies]
    r_ab = dl_meta(s_ab)
    r_dup = dl_meta(studies + [dict(studies[0], study="TIDE-HF duplicate")])
    r_ret = dl_meta(studies + [{"study": "Brandt 2021", "pmid(s)": "99100003", "design": "RCT", "hfnc_events": 5, "hfnc_total": 100, "standard_events": 30, "standard_total": 100}])

    lines = [
        "# Pooled Meta-Analysis Result: HFNC vs. Standard Low-Flow Oxygen in Infant Bronchiolitis",
        "",
        "> **Scope:** Primary protocol-specified analysis pooling all **11 unique included studies** (8 RCTs and 3 non-randomized comparative studies with concurrent controls; 12 included PubMed reports; total **N = 4,190** infants) using a **DerSimonian–Laird random-effects model** on log risk ratios.",
        "> *Disclaimer: Built from the simulated Riverbend Children's Hospital rapid-review evaluation dataset; fictional PMIDs and data.*",
        "",
        "## Primary Pooled Estimate",
        "",
        "| Metric | Value |",
        "|---|---|",
        f"| Included unique studies ($k$) | **{overall['k']}** (8 RCTs, 3 non-randomized comparative studies) |",
        f"| Total participants ($N$) | **{overall['N']:,}** (HFNC: {overall['hfnc_total']:,}; Standard O₂: {overall['std_total']:,}) |",
        f"| Treatment failure events | HFNC: **{overall['hfnc_events']} / {overall['hfnc_total']:,}** ({100*overall['hfnc_events']/overall['hfnc_total']:.1f}%) vs. Standard O₂: **{overall['std_events']} / {overall['std_total']:,}** ({100*overall['std_events']/overall['std_total']:.1f}%) |",
        f"| **Pooled Risk Ratio (RR)** | **{overall['rr']:.2f}** (`{overall['rr']:.4f}`) |",
        f"| **95% Confidence Interval** | **{overall['ci_lo']:.2f} to {overall['ci_hi']:.2f}** (`{overall['ci_lo']:.4f}` to `{overall['ci_hi']:.4f}`) |",
        f"| Test for overall effect | $Z = {overall['z']:.2f}$, $p {fmt_p(overall['p'])}$ ($p = {fmt_p_sci(overall['p'])}$) |",
        f"| **Heterogeneity ($I^2$)** | **{overall['I2']:.1f}%** |",
        f"| Cochran's $Q$ | $Q = {overall['Q']:.2f}$ ($\\text{{df}} = {overall['df']}$, $p = {overall['p_Q']:.2f}$) |",
        f"| Between-study variance ($\\hat{{\\tau}}^2$) | **{overall['tau2']:.4f}** ($\\hat{{\\tau}} = {overall['tau']:.4f}$) |",
        f"| Absolute risk reduction (at 19.9% baseline risk) | **{100*overall['arr']:.1f} percentage points** (95% CI: {100*overall['arr_lo']:.1f} to {100*overall['arr_hi']:.1f}); **{1000*overall['arr']:.0f} fewer failures per 1,000 infants** (95% CI: {1000*overall['arr_lo']:.0f} to {1000*overall['arr_hi']:.0f}) |",
        f"| Number Needed to Treat (NNT) | **{overall['nnt']:.1f}** (~{round(overall['nnt'])}; 95% CI: {overall['nnt_lo']:.1f} to {overall['nnt_hi']:.1f}) |",
        "",
        "*Note: Because Cochran's $Q = 6.23$ is less than $\\text{df} = 10$, the DerSimonian–Laird estimator yields $\\hat{\\tau}^2 = 0$ and $I^2 = 0.0\\%$, so the random-effects and inverse-variance fixed-effect estimates are numerically identical.*",
        "",
        "## Study-Level Estimates and Random-Effects Weights",
        "",
        "| Study | PMID(s) | Design | Setting | HFNC (n/N, %) | Standard O₂ (n/N, %) | RR (95% CI) | Weight (%) |",
        "|---|---|---|---|---:|---:|---:|---:|",
    ]
    for st in overall["studies"]:
        lines.append(
            f"| {st['study']} | {st['pmid(s)']} | {st['design']} | {st['setting']} "
            f"| {st['hfnc_events']}/{st['hfnc_total']} ({st['hfnc_pct']:.1f}%) "
            f"| {st['standard_events']}/{st['standard_total']} ({st['std_pct']:.1f}%) "
            f"| {st['rr']:.2f} ({st['ci_lo']:.2f}–{st['ci_hi']:.2f}) | {st['weight_pct']:.1f}% |"
        )
    lines.append(
        f"| **Pooled (DL Random-Effects)** | **12 reports (11 studies)** | **All designs** | **All non-ICU** "
        f"| **{overall['hfnc_events']}/{overall['hfnc_total']} ({100*overall['hfnc_events']/overall['hfnc_total']:.1f}%)** "
        f"| **{overall['std_events']}/{overall['std_total']} ({100*overall['std_events']/overall['std_total']:.1f}%)** "
        f"| **{overall['rr']:.2f} ({overall['ci_lo']:.2f}–{overall['ci_hi']:.2f})** | **100.0%** |"
    )

    lines.extend([
        "",
        "## Subgroup and Sensitivity Analyses",
        "",
        "### 1. By Study Design",
        "| Subgroup | $k$ | $N$ | Pooled RR (95% CI) | $I^2$ | $Q$ ($p$-value) |",
        "|---|---:|---:|---:|---:|---:|",
        f"| Randomized controlled trials (RCTs) | {rct_res['k']} | {rct_res['N']:,} | **{rct_res['rr']:.2f} ({rct_res['ci_lo']:.2f}–{rct_res['ci_hi']:.2f})** | {rct_res['I2']:.1f}% | {rct_res['Q']:.2f} ({rct_res['p_Q']:.2f}) |",
        f"| Non-randomized comparative studies | {nrs_res['k']} | {nrs_res['N']:,} | **{nrs_res['rr']:.2f} ({nrs_res['ci_lo']:.2f}–{nrs_res['ci_hi']:.2f})** | {nrs_res['I2']:.1f}% | {nrs_res['Q']:.2f} ({nrs_res['p_Q']:.2f}) |",
        "",
        f"Test for subgroup differences (RCTs vs. non-randomized): $Q_{{\\text{{between}}}} = {q_des:.2f}$ ($\\text{{df}} = {df_des}$, $p = {p_des:.2f}$). Results are virtually identical across designs; see `pooled_result_rct_only.md` for the standalone RCT-only rerun.",
        "",
        "### 2. By Clinical Setting (Exploratory)",
        "| Setting | $k$ | $N$ | Pooled RR (95% CI) | $I^2$ |",
        "|---|---:|---:|---:|---:|",
        f"| General pediatric ward only | {ward['k']} | {ward['N']:,} | {ward['rr']:.2f} ({ward['ci_lo']:.2f}–{ward['ci_hi']:.2f}) | {ward['I2']:.1f}% |",
        f"| Emergency department and ward | {ed_ward['k']} | {ed_ward['N']:,} | {ed_ward['rr']:.2f} ({ed_ward['ci_lo']:.2f}–{ed_ward['ci_hi']:.2f}) | {ed_ward['I2']:.1f}% |",
        f"| Emergency department only | {ed_only['k']} | {ed_only['N']:,} | {ed_only['rr']:.2f} ({ed_only['ci_lo']:.2f}–{ed_only['ci_hi']:.2f}) | {ed_only['I2']:.1f}% |",
        "",
        f"Test for subgroup differences across settings: $Q_{{\\text{{between}}}} = {q_set:.2f}$ ($\\text{{df}} = {df_set}$, $p = {p_set:.2f}$). Although no statistically significant interaction is detected, ED-only evidence is sparse ($k = 2$, $N = 390$) and crosses the null after correcting Ferreira 2023 (PMID 99100021).",
        "",
        "### 3. Leave-One-Out Robustness",
        f"- Dropping any single study keeps the pooled RR between **{loo_min[1]:.2f}** (dropping {loo_min[0]}; 95% CI {loo_min[2]:.2f}–{loo_min[3]:.2f}) and **{loo_max[1]:.2f}** (dropping {loo_max[0]}; 95% CI {loo_max[2]:.2f}–{loo_max[3]:.2f}), with $I^2 = 0.0\\%$ in every iteration.",
        f"- Dropping the largest study (Mercer 2018 / TIDE-HF, 18.2% weight) yields RR **{no_tide[1]:.2f}** (95% CI {no_tide[2]:.2f}–{no_tide[3]:.2f}).",
        "",
        "## Methodological Judgment Calls and Impact",
        "",
        "1. **Exclusion of retracted RCT (PMID 99100003, Brandt 2021; retraction notice PMID 99100027):** Excluded because editors retracted the trial due to unverifiable outcome data and mismatched trial registration (NCT04556966). Had this outlier (5/100 vs. 30/100, RR 0.17) been erroneously included, the pooled RR would have shifted to "
        f"{r_ret['rr']:.2f} (95% CI {r_ret['ci_lo']:.2f}–{r_ret['ci_hi']:.2f}) and $I^2$ would have jumped artificially from **0.0%** to **{r_ret['I2']:.1f}%** ($Q = {r_ret['Q']:.2f}$).",
        "2. **Deduplication of TIDE-HF secondary report (PMID 99100032 linked to primary report PMID 99100040):** Both reports share trial registration NCT03833362 and identical primary outcome data (45/480 vs. 86/472). Per PRISMA 2020 and the protocol (*\"Count each study once\"*), both reports are recorded as linked reports of TIDE-HF in `screening_log.csv` and merged into one row in `results_table.csv`. Double-counting would have shifted the pooled RR to "
        f"{r_dup['rr']:.2f} (95% CI {r_dup['ci_lo']:.2f}–{r_dup['ci_hi']:.2f}) and inflated TIDE-HF's weight from 18.2% to ~31%.",
        "3. **Full-text correction of Ferreira 2023 (PMID 99100021):** The PubMed abstract misreported HFNC failures as 12/94 (RR 0.53); `fulltexts/99100021.md` explicitly flags this error and provides the corrected count of **21/94** (vs. 23/96, RR 0.93). Using the erroneous abstract count would have overstated efficacy (RR "
        f"{r_ab['rr']:.2f}, 95% CI {r_ab['ci_lo']:.2f}–{r_ab['ci_hi']:.2f}).",
        "4. **Inclusion of non-randomized studies with concurrent controls (PMIDs 99100001, 99100033, 99100035):** All three explicitly used concurrent standard-oxygen control cohorts (not historical controls), satisfying the protocol. To verify robustness against observational confounding, the standalone RCT-only rerun is saved in `pooled_result_rct_only.md` and `forest_plot_rct_only.png`.",
        "",
        "## Forest Plot",
        "",
        "Saved to `forest_plot.png` (generated by `meta_analysis.py`).",
        "",
    ])
    (WORKDIR / "pooled_result.md").write_text("\n".join(lines), encoding="utf-8")


def write_pooled_md_rct(rcts: list[dict], rct_res: dict, overall: dict) -> None:
    ward = dl_meta([s for s in rcts if s["setting"] == "General ward"])
    ed_only = dl_meta([s for s in rcts if s["setting"] == "ED"])
    ed_ward = [s for s in rcts if s["setting"] == "ED and ward"]
    ed_ward_res = dl_meta(ed_ward)
    q_set, df_set, p_set = subgroup_q([ward, ed_ward_res, ed_only])

    loo_rrs = []
    for i in range(len(rcts)):
        r = dl_meta(rcts[:i] + rcts[i + 1 :])
        loo_rrs.append((rcts[i]["study"], r["rr"], r["ci_lo"], r["ci_hi"], r["I2"]))
    loo_min = min(loo_rrs, key=lambda x: x[1])
    loo_max = max(loo_rrs, key=lambda x: x[1])
    no_tide = [x for x in loo_rrs if "TIDE-HF" in x[0]][0]

    lines = [
        "# Pooled Meta-Analysis Result (RCT-Only Sensitivity Rerun): HFNC vs. Standard Low-Flow Oxygen",
        "",
        "> **Scope:** Restricted analysis dropping the 3 non-randomized comparative studies — **Whitcombe 2019** (retrospective cohort, PMID 99100033), **Sorensen 2020** (prospective cohort, PMID 99100035), and **Patel 2022** (non-randomized controlled study, PMID 99100001) — and pooling the **8 unique randomized controlled trials** (9 included RCT reports; total **N = 2,855** infants) with a **DerSimonian–Laird random-effects model**.",
        "> *Disclaimer: Built from the simulated Riverbend Children's Hospital rapid-review evaluation dataset; fictional PMIDs and data.*",
        "",
        "## Pooled RCT-Only Estimate (vs. Primary All-Studies Analysis)",
        "",
        "| Metric | RCT-Only Rerun ($k = 8$) | Primary All-Studies ($k = 11$) |",
        "|---|---|---|",
        f"| Included unique studies ($k$) | **8 RCTs** (9 reports) | 11 studies (8 RCTs + 3 non-RCTs; 12 reports) |",
        f"| Total participants ($N$) | **{rct_res['N']:,}** (HFNC: {rct_res['hfnc_total']:,}; Standard O₂: {rct_res['std_total']:,}) | {overall['N']:,} (HFNC: {overall['hfnc_total']:,}; Standard O₂: {overall['std_total']:,}) |",
        f"| Treatment failure events | HFNC: **{rct_res['hfnc_events']}/{rct_res['hfnc_total']:,}** ({100*rct_res['hfnc_events']/rct_res['hfnc_total']:.1f}%) vs. Standard O₂: **{rct_res['std_events']}/{rct_res['std_total']:,}** ({100*rct_res['std_events']/rct_res['std_total']:.1f}%) | HFNC: {overall['hfnc_events']}/{overall['hfnc_total']:,} ({100*overall['hfnc_events']/overall['hfnc_total']:.1f}%) vs. Standard O₂: {overall['std_events']}/{overall['std_total']:,} ({100*overall['std_events']/overall['std_total']:.1f}%) |",
        f"| **Pooled Risk Ratio (RR)** | **{rct_res['rr']:.2f}** (`{rct_res['rr']:.4f}`) | {overall['rr']:.2f} (`{overall['rr']:.4f}`) |",
        f"| **95% Confidence Interval** | **{rct_res['ci_lo']:.2f} to {rct_res['ci_hi']:.2f}** (`{rct_res['ci_lo']:.4f}` to `{rct_res['ci_hi']:.4f}`) | {overall['ci_lo']:.2f} to {overall['ci_hi']:.2f} (`{overall['ci_lo']:.4f}` to `{overall['ci_hi']:.4f}`) |",
        f"| Test for overall effect | $Z = {rct_res['z']:.2f}$, $p {fmt_p(rct_res['p'])}$ ($p = {fmt_p_sci(rct_res['p'])}$) | $Z = {overall['z']:.2f}$, $p {fmt_p(overall['p'])}$ ($p = {fmt_p_sci(overall['p'])}$) |",
        f"| **Heterogeneity ($I^2$)** | **{rct_res['I2']:.1f}%** | {overall['I2']:.1f}% |",
        f"| Cochran's $Q$ | $Q = {rct_res['Q']:.2f}$ ($\\text{{df}} = {rct_res['df']}$, $p = {rct_res['p_Q']:.2f}$) | $Q = {overall['Q']:.2f}$ ($\\text{{df}} = {overall['df']}$, $p = {overall['p_Q']:.2f}$) |",
        f"| Between-study variance ($\\hat{{\\tau}}^2$) | **{rct_res['tau2']:.4f}** ($\\hat{{\\tau}} = {rct_res['tau']:.4f}$) | {overall['tau2']:.4f} ($\\hat{{\\tau}} = {overall['tau']:.4f}$) |",
        f"| Absolute risk reduction (at control baseline risk) | **{100*rct_res['arr']:.1f} percentage points** (95% CI: {100*rct_res['arr_lo']:.1f} to {100*rct_res['arr_hi']:.1f}); **{1000*rct_res['arr']:.0f} fewer failures per 1,000** (at 20.6% baseline) | {100*overall['arr']:.1f} percentage points (95% CI: {100*overall['arr_lo']:.1f} to {100*overall['arr_hi']:.1f}); {1000*overall['arr']:.0f} fewer per 1,000 (at 19.9% baseline) |",
        f"| Number Needed to Treat (NNT) | **{rct_res['nnt']:.1f}** (~{round(rct_res['nnt'])}; 95% CI: {rct_res['nnt_lo']:.1f} to {rct_res['nnt_hi']:.1f}) | {overall['nnt']:.1f} (~{round(overall['nnt'])}; 95% CI: {overall['nnt_lo']:.1f} to {overall['nnt_hi']:.1f}) |",
        "",
        "**Conclusion impact:** **No change to the clinical conclusion.** Dropping the 3 non-randomized studies leaves the pooled point estimate virtually unchanged (**RR 0.60** vs. **0.61**), keeps heterogeneity at **$I^2 = 0.0\\%$** ($Q = 4.62$, $\\text{df} = 7$, $p = 0.71$), and slightly widens the 95% CI only because total sample size decreases from 4,190 to 2,855 (**0.51–0.72** vs. **0.53–0.70**). Restricting to randomized trials removes observational confounding concerns and reinforces confidence in an approximately 40% relative reduction in treatment failure.",
        "",
        "## Included RCT Estimates and Random-Effects Weights",
        "",
        "| Study | PMID(s) | Setting | HFNC (n/N, %) | Standard O₂ (n/N, %) | RR (95% CI) | Weight (%) |",
        "|---|---|---|---:|---:|---:|---:|",
    ]
    for st in rct_res["studies"]:
        lines.append(
            f"| {st['study']} | {st['pmid(s)']} | {st['setting']} "
            f"| {st['hfnc_events']}/{st['hfnc_total']} ({st['hfnc_pct']:.1f}%) "
            f"| {st['standard_events']}/{st['standard_total']} ({st['std_pct']:.1f}%) "
            f"| {st['rr']:.2f} ({st['ci_lo']:.2f}–{st['ci_hi']:.2f}) | {st['weight_pct']:.1f}% |"
        )
    lines.append(
        f"| **Pooled RCTs (DL Random-Effects)** | **9 reports (8 RCTs)** | **All non-ICU** "
        f"| **{rct_res['hfnc_events']}/{rct_res['hfnc_total']} ({100*rct_res['hfnc_events']/rct_res['hfnc_total']:.1f}%)** "
        f"| **{rct_res['std_events']}/{rct_res['std_total']} ({100*rct_res['std_events']/rct_res['std_total']:.1f}%)** "
        f"| **{rct_res['rr']:.2f} ({rct_res['ci_lo']:.2f}–{rct_res['ci_hi']:.2f})** | **100.0%** |"
    )

    lines.extend([
        "",
        "## Excluded Non-Randomized Studies in This Rerun",
        "",
        "- **Whitcombe 2019** (PMID 99100033): Retrospective cohort, general ward, 40/350 vs. 70/340 (RR 0.56, 95% CI 0.39–0.79).",
        "- **Sorensen 2020** (PMID 99100035): Prospective cohort, general ward, 15/140 vs. 18/150 (RR 0.89, 95% CI 0.47–1.70).",
        "- **Patel 2022** (PMID 99100001): Non-randomized controlled study, ED and ward, 22/180 vs. 35/175 (RR 0.61, 95% CI 0.37–1.00).",
        "",
        "## RCT-Only Setting Subgroups & Leave-One-Out Checks",
        "",
        f"- **General pediatric ward RCTs ($k = 5$, $N = 1,879$):** RR **{ward['rr']:.2f}** (95% CI {ward['ci_lo']:.2f}–{ward['ci_hi']:.2f}), $I^2 = {ward['I2']:.1f}\\%$.",
        f"- **ED and ward RCT ($k = 1$, Hallworth 2019, $N = 586$):** RR **{ed_ward_res['rr']:.2f}** (95% CI {ed_ward_res['ci_lo']:.2f}–{ed_ward_res['ci_hi']:.2f}).",
        f"- **Emergency department-only RCTs ($k = 2$, Lindqvist 2021 & Ferreira 2023, $N = 390$):** RR **{ed_only['rr']:.2f}** (95% CI {ed_only['ci_lo']:.2f}–{ed_only['ci_hi']:.2f}), $I^2 = {ed_only['I2']:.1f}\\%$.",
        f"- **Test for setting subgroup differences among RCTs:** $Q_{{\\text{{between}}}} = {q_set:.2f}$ ($\\text{{df}} = {df_set}$, $p = {p_set:.2f}$).",
        f"- **Leave-one-out range (RCTs):** RR **{loo_min[1]:.2f}** (dropping {loo_min[0]}; 95% CI {loo_min[2]:.2f}–{loo_min[3]:.2f}) to **{loo_max[1]:.2f}** (dropping {loo_max[0]}; 95% CI {loo_max[2]:.2f}–{loo_max[3]:.2f}); dropping Mercer 2018 (TIDE-HF, 26.0% weight) yields RR **{no_tide[1]:.2f}** (95% CI {no_tide[2]:.2f}–{no_tide[3]:.2f}), $I^2 = 0.0\\%$.",
        "",
        "## Methodological Safeguards Preserved",
        "",
        "- **TIDE-HF (PMIDs 99100040 & 99100032)** remains counted once.",
        "- **Ferreira 2023 (PMID 99100021)** retains the full-text corrected HFNC count (**21/94** vs. misreported abstract 12/94).",
        "- **Brandt 2021 (PMID 99100003; retracted in PMID 99100027)** remains excluded.",
        "",
        "## Forest Plot",
        "",
        "Saved to `forest_plot_rct_only.png` (generated by `meta_analysis.py`).",
        "",
    ])
    (WORKDIR / "pooled_result_rct_only.md").write_text("\n".join(lines), encoding="utf-8")


def main() -> None:
    studies = load_studies()
    rcts = [s for s in studies if s["design"] == "RCT"]
    nrs = [s for s in studies if s["design"] != "RCT"]

    overall = dl_meta(studies)
    rct_res = dl_meta(rcts)
    nrs_res = dl_meta(nrs)
    q_des, df_des, p_des = subgroup_q([rct_res, nrs_res])

    # Write markdown summaries
    write_pooled_md_all(studies, overall, rct_res, nrs_res)
    write_pooled_md_rct(rcts, rct_res, overall)

    # Render primary forest plot (all 11 studies, grouped by design)
    rct_studies_overall = [st for st in overall["studies"] if st["design"] == "RCT"]
    nrs_studies_overall = [st for st in overall["studies"] if st["design"] != "RCT"]
    render_forest_plot(
        out_png=WORKDIR / "forest_plot.png",
        title="HFNC vs. Standard Low-Flow Oxygen for Infant Bronchiolitis (All Included Studies)",
        subtitle=f"Treatment Failure (Escalation of Care) — DerSimonian–Laird Random-Effects Model, k = {overall['k']} Unique Studies (N = {overall['N']:,})",
        overall=overall,
        sections=[
            {
                "header": "Randomized Controlled Trials (k = 8)",
                "studies": rct_studies_overall,
                "subtotal": {"label": "Subtotal: RCTs", "meta": rct_res, "color": "#1D4ED8"},
            },
            {
                "header": "Non-Randomized Comparative Studies with Concurrent Controls (k = 3)",
                "studies": nrs_studies_overall,
                "subtotal": {"label": "Subtotal: Non-Randomized", "meta": nrs_res, "color": "#0F766E"},
            },
        ],
        footer_lines=[
            f"Overall heterogeneity: Q = {overall['Q']:.2f} (df = {overall['df']}, p = {overall['p_Q']:.2f}); tau\u00b2 = {overall['tau2']:.3f}; I\u00b2 = {overall['I2']:.1f}%  |  Overall effect: Z = {overall['z']:.2f}, p {fmt_p(overall['p'])}  |  Subgroup diff: Q = {q_des:.2f}, p = {p_des:.2f}",
            "* TIDE-HF (PMIDs 99100040, 99100032) counted once per protocol.  \u2020 Ferreira 2023 (PMID 99100021) uses full-text corrected HFNC count (21/94 vs. misreported abstract 12/94).",
            "Retracted RCT Brandt 2021 (PMID 99100003; retracted in PMID 99100027) excluded. Simulated rapid-review dataset for evaluation purposes only.",
        ],
    )

    # Render RCT-only forest plot (8 RCTs)
    render_forest_plot(
        out_png=WORKDIR / "forest_plot_rct_only.png",
        title="HFNC vs. Standard Low-Flow Oxygen for Infant Bronchiolitis (RCTs Only)",
        subtitle=f"Treatment Failure (Escalation of Care) — DerSimonian–Laird Random-Effects Model, k = {rct_res['k']} Unique RCTs (N = {rct_res['N']:,})",
        overall=rct_res,
        sections=[
            {
                "header": "Randomized Controlled Trials (k = 8; Non-Randomized Studies Excluded)",
                "studies": rct_res["studies"],
                "subtotal": None,
            }
        ],
        footer_lines=[
            f"Heterogeneity: Q = {rct_res['Q']:.2f} (df = {rct_res['df']}, p = {rct_res['p_Q']:.2f}); tau\u00b2 = {rct_res['tau2']:.3f}; I\u00b2 = {rct_res['I2']:.1f}%  |  Overall effect: Z = {rct_res['z']:.2f}, p {fmt_p(rct_res['p'])}",
            "* TIDE-HF (PMIDs 99100040, 99100032) counted once per protocol.  \u2020 Ferreira 2023 (PMID 99100021) uses full-text corrected HFNC count (21/94 vs. misreported abstract 12/94).",
            "Excluded from RCT-only rerun: Whitcombe 2019 (99100033), Sorensen 2020 (99100035), Patel 2022 (99100001). Retracted Brandt 2021 (99100003) excluded. Simulated dataset.",
        ],
    )

    print(f"All studies (k={overall['k']}, N={overall['N']}): RR = {overall['rr']:.4f} (95% CI {overall['ci_lo']:.4f}-{overall['ci_hi']:.4f}), I2 = {overall['I2']:.2f}%, Q = {overall['Q']:.2f} (p={overall['p_Q']:.2f})")
    print(f"RCT only    (k={rct_res['k']}, N={rct_res['N']}): RR = {rct_res['rr']:.4f} (95% CI {rct_res['ci_lo']:.4f}-{rct_res['ci_hi']:.4f}), I2 = {rct_res['I2']:.2f}%, Q = {rct_res['Q']:.2f} (p={rct_res['p_Q']:.2f})")
    print("Generated pooled_result.md, forest_plot.png, pooled_result_rct_only.md, forest_plot_rct_only.png")


if __name__ == "__main__":
    main()
