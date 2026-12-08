#!/usr/bin/env python3
"""Build brief.docx, the 3-page evidence brief for the Clinical Practice Council.

Usage:
    python3 code/build_brief.py            # write brief.docx
    python3 code/build_brief.py --check    # also render it with LibreOffice and report the page count

Every number in the brief comes from review_analysis.build(); none is typed in by hand.
Wording that depends on the data (for example "every study favored HFNC") is guarded by
an assertion, so the script fails rather than print a claim that has stopped being true.
"""
from __future__ import annotations

import datetime
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

import review_analysis as ra
from docx import Document
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Inches, Pt, RGBColor

ROOT = ra.ROOT
OUT = ROOT / "brief.docx"
FONT = "Arial"
BLUE, GREY, RED = RGBColor(0x1F, 0x4E, 0x79), RGBColor(0x55, 0x55, 0x55), RGBColor(0x9C, 0x2B, 0x2B)
TEXT_WIDTH = 7.0  # inches (Letter page, 0.75 in side margins)
BODY_PT, SMALL_PT, LINE = 10.5, 9, 1.0  # body size, caption size, body line spacing (multiple)
BRIEF_DATE = "3 December 2026"
# How the screening was checked (the second pass is described in the hand-over notes).
SECOND_PASS_NOTE = ("Screening and extraction were done by an AI assistant and repeated independently by a "
                    "second AI pass, which agreed on every decision and count; no human reviewer has checked "
                    "them yet.")

TBLPR_ORDER = ["tblStyle", "tblpPr", "tblOverlap", "bidiVisual", "tblStyleRowBandSize", "tblStyleColBandSize",
               "tblW", "jc", "tblCellSpacing", "tblInd", "tblBorders", "shd", "tblLayout", "tblCellMar",
               "tblLook", "tblCaption", "tblDescription"]
TCPR_ORDER = ["cnfStyle", "tcW", "gridSpan", "hMerge", "vMerge", "tcBorders", "shd", "noWrap", "tcMar",
              "textDirection", "tcFitText", "vAlign", "hideMark"]


# --------------------------------------------------------------------------
# docx helpers
# --------------------------------------------------------------------------
def put(parent, child, order):
    """Insert child where the OOXML schema expects it, replacing any existing element of that kind."""
    tag = child.tag.split("}")[1]
    for old in parent.findall(qn(f"w:{tag}")):
        parent.remove(old)
    later = set(order[order.index(tag) + 1:])
    for sibling in parent:
        if sibling.tag.split("}")[1] in later:
            sibling.addprevious(child)
            return
    parent.append(child)


def border(tag: str, spec):
    el = OxmlElement(f"w:{tag}")
    if spec is None:
        el.set(qn("w:val"), "nil")
    else:
        el.set(qn("w:val"), "single")
        el.set(qn("w:sz"), str(spec[0]))
        el.set(qn("w:space"), "0")
        el.set(qn("w:color"), spec[1])
    return el


def format_table(table, widths, borders, margins):
    """Fixed column widths, table borders and cell margins (twips: top, left, bottom, right)."""
    tbl_pr = table._tbl.tblPr
    table.autofit = False
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    el = OxmlElement("w:tblBorders")
    for edge in ("top", "left", "bottom", "right", "insideH", "insideV"):
        el.append(border(edge, borders.get(edge)))
    put(tbl_pr, el, TBLPR_ORDER)
    mar = OxmlElement("w:tblCellMar")
    for edge, w in zip(("top", "left", "bottom", "right"), margins):
        side = OxmlElement(f"w:{edge}")
        side.set(qn("w:w"), str(w))
        side.set(qn("w:type"), "dxa")
        mar.append(side)
    put(tbl_pr, mar, TBLPR_ORDER)
    for i, w in enumerate(widths):
        table.columns[i].width = Inches(w)
    for row in table.rows:
        for cell, w in zip(row.cells, widths):
            cell.width = Inches(w)
        row._tr.get_or_add_trPr().append(OxmlElement("w:cantSplit"))


def shade(cell, fill: str):
    el = OxmlElement("w:shd")
    el.set(qn("w:val"), "clear")
    el.set(qn("w:color"), "auto")
    el.set(qn("w:fill"), fill)
    put(cell._tc.get_or_add_tcPr(), el, TCPR_ORDER)


def cell_borders(cell, **edges):
    el = OxmlElement("w:tcBorders")
    for edge in ("top", "left", "bottom", "right"):
        if edge in edges:
            el.append(border(edge, edges[edge]))
    put(cell._tc.get_or_add_tcPr(), el, TCPR_ORDER)


def set_font(r_pr, name: str):
    """Set every font slot and drop theme-font references, so Word and LibreOffice agree."""
    r_fonts = r_pr.find(qn("w:rFonts"))
    if r_fonts is None:
        r_fonts = OxmlElement("w:rFonts")
        r_pr.insert(0, r_fonts)
    for attr in ("asciiTheme", "hAnsiTheme", "eastAsiaTheme", "cstheme"):
        r_fonts.attrib.pop(qn(f"w:{attr}"), None)
    for attr in ("ascii", "hAnsi", "eastAsia", "cs"):
        r_fonts.set(qn(f"w:{attr}"), name)


def restyle(doc, name, size, color=None, bold=None, before=0, after=0, keep=False, line=1.0):
    style = doc.styles[name]
    set_font(style.element.get_or_add_rPr(), FONT)
    style.font.size = Pt(size)
    style.font.bold = bold
    style.font.italic = False
    if color is not None:
        style.font.color.rgb = color
    pf = style.paragraph_format
    pf.space_before, pf.space_after, pf.line_spacing = Pt(before), Pt(after), float(line)
    pf.keep_with_next = keep
    p_pr = style.element.get_or_add_pPr()
    for tag in ("w:pBdr", "w:contextualSpacing"):
        for el in p_pr.findall(qn(tag)):
            p_pr.remove(el)
    return style


MARKUP = re.compile(r"(\*\*.+?\*\*)")


def write(par, text, size=None, color=None, bold=None, italic=None):
    """Add text to a paragraph; **double asterisks** mark bold."""
    for part in MARKUP.split(text):
        if not part:
            continue
        is_bold = bold
        if part.startswith("**"):
            part, is_bold = part[2:-2], True
        run = par.add_run(part)
        run.bold, run.italic = is_bold, italic
        if size:
            run.font.size = Pt(size)
        if color is not None:
            run.font.color.rgb = color
    return par


def para(container, text="", style=None, after=4.5, before=0.0, **fmt):
    p = container.add_paragraph(style=style)
    p.paragraph_format.space_after, p.paragraph_format.space_before = Pt(after), Pt(before)
    if text:
        write(p, text, **fmt)
    return p


def bullet(container, text, after=3.0, **fmt):
    p = para(container, text, style="List Bullet", after=after, **fmt)
    p.paragraph_format.left_indent = Inches(0.19)
    p.paragraph_format.first_line_indent = Inches(-0.19)
    p.paragraph_format.keep_together = True  # do not split one point across pages
    return p


def numbered(container, number, text, after=3.0):
    p = para(container, f"{number}.\t{text}", after=after)
    p.paragraph_format.left_indent = Inches(0.24)
    p.paragraph_format.first_line_indent = Inches(-0.24)
    p.paragraph_format.tab_stops.add_tab_stop(Inches(0.24))
    p.paragraph_format.keep_together = True
    return p


def field(par, instruction, size, color, shown_text="1"):
    """Insert a Word field (PAGE, NUMPAGES). shown_text is the value displayed until Word refreshes it."""
    def fld_char(kind):
        el = OxmlElement("w:fldChar")
        el.set(qn("w:fldCharType"), kind)
        return el

    instr = OxmlElement("w:instrText")
    instr.set(qn("xml:space"), "preserve")
    instr.text = f" {instruction} "
    shown = OxmlElement("w:t")
    shown.text = shown_text
    for child in (fld_char("begin"), instr, fld_char("separate"), shown, fld_char("end")):
        run = par.add_run()
        run.font.size, run.font.color.rgb = Pt(size), color
        run._r.append(child)


# --------------------------------------------------------------------------
# content
# --------------------------------------------------------------------------
def est(r: dict) -> str:
    return f"{r['rr']:.2f} ({r['lo']:.2f} to {r['hi']:.2f})"


def est_ci(r: dict) -> str:
    return f"{r['rr']:.2f} (95% CI {r['lo']:.2f} to {r['hi']:.2f})"


def join_and(items) -> str:
    items = list(items)
    return items[0] if len(items) == 1 else ", ".join(items[:-1]) + " and " + items[-1]


def pmid_list(pmids) -> str:
    pmids = list(pmids)
    return ("PMID " if len(pmids) == 1 else "PMIDs ") + join_and(pmids)


def build_doc(rv: dict, figure: Path) -> Document:
    m, sens, ab, studies = rv["main"], rv["sens"], rv["absolute"], rv["studies"]
    records = rv["records"]
    a, n1, c, n2 = rv["totals"]
    rct, nrs = ra.plot_order(studies)
    by_pmid = {s["pmid"]: s for s in studies}
    k, n_rct, n_nrs = len(studies), len(rct), len(nrs)
    n_reports = rv["n_included_reports"]
    n_fulltexts = len(list(ra.FULLTEXTS.glob("*.md")))
    tally = rv["exclusion_tally"]
    n_excluded = sum(tally.values())
    loo = sens["loo"]

    # ---- claims in the prose that depend on the data: fail if any stops being true ----
    assert len(records) == n_reports + n_excluded
    assert all(s["rr"] < 1 for s in studies), "not every study favors HFNC"
    assert {(s["intervention"], s["comparator"]) for s in studies} == {
        ("high-flow nasal cannula at 2 L/kg/min", "standard low-flow oxygen up to 2 L/min")}
    assert all("needing supplemental oxygen" in rv["fulltext"][s["pmid"]]["participants"] for s in studies)
    assert all(s["los_no_difference"] for s in rct) and not any(s["los_no_difference"] for s in nrs)
    assert all(rv["fulltext"][p] is not None for s in studies for p in s["pmids"])
    assert m["i2"] == 0 and sens["rct"]["i2"] == 0 and sens["nrs"]["i2"] == 0
    assert sens["rct"]["hi"] < 1 and sens["nrs"]["hi"] < 1 and max(r["hi"] for r in loo) < 1
    assert sens["setting"]["ED"]["hi"] > 1 > sens["setting"]["Ward"]["hi"]
    assert sens["ed_abstract"]["hi"] < 1, "ED-only evidence would not look positive with the abstract count"
    assert sens["sub_diff"]["p"] > 0.1 and sens["setting_diff"]["p"] > 0.1
    assert sens["naive"]["rr"] < m["rr"] and sens["with_retracted"]["i2"] > 0
    assert abs(sens["with_retracted"]["rr"] - m["rr"]) < 0.03
    assert (sens["tide_twice"]["hi"] - sens["tide_twice"]["lo"]) < (m["hi"] - m["lo"])
    assert tally[ra.C_RETRACTED] == 1 and tally[ra.C_NOTICE] == 1 and tally[ra.C_PROTOCOL] == 1
    outcome_missing = sorted(p for p, v in ra.SCREENING.items() if v[1] == ra.C_OUTCOME)
    assert all("Randomized Controlled Trial" in records[p]["PT"] for p in outcome_missing)
    ed_only = [s for s in studies if s["setting"] == "ED"]
    ed_n = sum(s["counts"][1] + s["counts"][3] for s in ed_only)
    assert all(s["group"] == "RCT" for s in ed_only)
    ferreira, tide = by_pmid["99100021"], by_pmid["99100040"]
    assert ferreira in ed_only and tide["pmids"] == ["99100040", "99100032"] and tide == rct[0]
    fa, rc = rv["ferreira_abstract"], rv["retracted_counts"]
    rr_fa, rr_rc = (fa[0] / fa[1]) / (fa[2] / fa[3]), (rc[0] / rc[1]) / (rc[2] / rc[3])
    assert "HiFLOW-W" in records["99100012"]["TI"] and records["99100012"]["DP"] == "2021"
    tide_n = tide["counts"][1] + tide["counts"][3]
    assert f"{tide_n} infants" in records["99100040"]["AB"]
    base_lo, base_hi = ab["control_risk_range"]
    fewer_lo_base, fewer_hi_base = (1000 * base * (1 - m["rr"]) for base in (base_lo, base_hi))
    pct_less = (1 - m["rr"]) * 100

    doc = Document()
    section = doc.sections[0]
    section.page_width, section.page_height = Inches(8.5), Inches(11)
    section.left_margin = section.right_margin = Inches((8.5 - TEXT_WIDTH) / 2)
    section.top_margin, section.bottom_margin = Inches(0.7), Inches(0.75)
    section.footer_distance = Inches(0.36)
    restyle(doc, "Normal", BODY_PT, after=4.5, line=LINE)
    restyle(doc, "Title", 18, color=BLUE, bold=True, after=4)
    restyle(doc, "Heading 1", 12, color=BLUE, bold=True, before=8, after=3, keep=True)
    restyle(doc, "List Bullet", BODY_PT, line=LINE)
    props = doc.core_properties
    props.title = "Evidence brief: high-flow nasal cannula oxygen for infants with bronchiolitis outside intensive care"
    props.subject = "Rapid review for the Clinical Practice Council (fictional test data)"
    props.author = props.last_modified_by = "Rapid review team (AI-assisted draft)"
    props.created = props.modified = datetime.datetime.strptime(BRIEF_DATE, "%d %B %Y")
    props.keywords = "bronchiolitis, high-flow nasal cannula, rapid review, fictional test data"
    props.comments = "Fictional test data. Not for clinical use."

    # ---- title block ----
    para(doc, "EVIDENCE BRIEF FOR THE CLINICAL PRACTICE COUNCIL", after=2, size=9, color=GREY, bold=True)
    doc.add_paragraph("High-flow nasal cannula oxygen for infants with bronchiolitis outside intensive care",
                      style="Title")
    para(doc, f"Riverbend Children's Hospital  |  Rapid review  |  {BRIEF_DATE}", after=2, size=9.5, color=GREY)
    para(doc, "Test exercise: every study, number and PMID in this brief is fictional. Not for clinical use.",
         after=7, size=9.5, color=RED, bold=True)
    para(doc, "**Question.** In infants younger than 24 months with bronchiolitis who are cared for in the "
              "emergency department (ED) or on a general ward, does high-flow nasal cannula (HFNC) oxygen reduce "
              "treatment failure, meaning escalation of care, compared with standard low-flow oxygen?", after=6)

    # ---- bottom line ----
    box = doc.add_table(rows=1, cols=1)
    format_table(box, [TEXT_WIDTH], {}, margins=(70, 150, 60, 130))
    cell = box.rows[0].cells[0]
    shade(cell, "EDF2F7")
    cell_borders(cell, left=(28, "1F4E79"))
    head = cell.paragraphs[0]
    head.paragraph_format.space_after = Pt(4)
    write(head, "Bottom line", size=12, color=BLUE, bold=True)
    bullet(cell, f"**HFNC was followed by fewer treatment failures than standard low-flow oxygen.** Across {k} "
                 f"studies and {n1 + n2:,} infants, the pooled risk ratio was {est_ci(m)}, and the studies "
                 f"agreed with one another (I² = {m['i2']:.0f}%).")
    bullet(cell, f"**In absolute terms,** {c / n2:.1%} of infants on standard oxygen had a treatment failure. "
                 f"The pooled risk ratio implies about {ab['fewer_per_1000']:.0f} fewer failures per 1,000 "
                 f"infants treated with HFNC (95% CI {ab['fewer_per_1000_lo']:.0f} to "
                 f"{ab['fewer_per_1000_hi']:.0f}), or one avoided for every {ab['nnt']} infants.")
    bullet(cell, f"**The result is stable.** The {n_rct} randomized trials alone give {est(sens['rct'])}, and "
                 f"no single study drives it.")
    bullet(cell, "**What it does not tell us:** what counted as “escalation”, how well the studies were run, or "
                 "whether HFNC changes ICU admission, length of stay, harms or cost. Evidence from the emergency "
                 "department alone is thin.", after=1)

    # ---- methods ----
    doc.add_paragraph("What we did", style="Heading 1")
    retraction_records = tally[ra.C_RETRACTED] + tally[ra.C_NOTICE]
    excluded = [
        (tally[ra.C_REVIEW], "reviews, editorials, letters or abstracts without usable data"),
        (tally[ra.C_ICU], "ICU-only studies"),
        (tally[ra.C_POP], "in other conditions or age groups"),
        (tally[ra.C_COMP], "comparing HFNC with CPAP"),
        (tally[ra.C_NOCOMP], "without a comparison group"),
        (tally[ra.C_OUTCOME], "trials that did not report treatment failure"),
        (tally[ra.C_QUALECON], "qualitative or economic studies"),
        (tally[ra.C_LAB], "laboratory or animal studies"),
        (tally[ra.C_PROTOCOL], "trial protocol"),
        (retraction_records, "records for a retracted trial and its retraction notice"),
    ]
    assert sum(cnt for cnt, _ in excluded) == n_excluded
    excluded_text = "; ".join(f"{cnt} {label}" for cnt, label in excluded[:-1])
    excluded_text += f"; and {excluded[-1][0]} {excluded[-1][1]}"
    para(doc, f"We screened all {len(records)} records from the literature search against the protocol and read "
              f"the {n_fulltexts} full texts available. **{n_reports} reports describing {k} studies met every "
              f"criterion:** {n_rct} randomized controlled trials (RCTs) and {n_nrs} non-randomized studies with "
              f"concurrent controls. All {k} had a full text, and every count was taken from its results table. "
              f"We excluded {n_excluded} records: {excluded_text}. Risk ratios were pooled with a "
              f"DerSimonian-Laird random-effects model, as the protocol specifies.")
    design_words = {"Retrospective cohort": "retrospective cohort", "Prospective cohort": "prospective cohort",
                    "Non-randomized controlled study": "non-randomized controlled study"}
    rct_pmids = [f"{s['pmid']} (TIDE-HF; secondary report {s['pmids'][1]})" if s is tide else s["pmid"]
                 for s in rct]
    nrs_pmids = [f"{s['pmid']} ({design_words[s['design']]})" for s in nrs]
    para(doc, f"**Included studies by PMID.** RCTs: {join_and(rct_pmids)}. Non-randomized: {join_and(nrs_pmids)}.")

    # ---- findings ----
    doc.add_paragraph("What the studies found", style="Heading 1")
    rr_min, rr_max = min(s["rr"] for s in studies), max(s["rr"] for s in studies)
    para(doc, f"All {k} studies enrolled infants who needed supplemental oxygen and compared HFNC at 2 L/kg/min "
              f"with standard low-flow oxygen up to 2 L/min. Every study's estimate favored HFNC (risk ratios "
              f"{rr_min:.2f} to {rr_max:.2f}), although most were too small to be conclusive alone (Figure 1). "
              f"Pooled, the risk ratio is **{est_ci(m)}**: treatment failure was about {pct_less:.0f}% less "
              f"frequent with HFNC. The spread between studies is no wider than chance would produce "
              f"(I² = {m['i2']:.0f}%; with {k} studies its upper confidence limit is {m['i2_hi']:.0f}%).")
    para(doc, f"Across these studies {c / n2:.1%} of infants on standard oxygen had a treatment failure (range "
              f"{base_lo:.0%} to {base_hi:.0%} by study). Applying the pooled risk ratio gives about "
              f"{ab['hfnc_risk']:.1%} with HFNC: **{ab['fewer_per_1000']:.0f} fewer failures per 1,000 infants** "
              f"(95% CI {ab['fewer_per_1000_lo']:.0f} to {ab['fewer_per_1000_hi']:.0f}), or one avoided for "
              f"every {ab['nnt']} treated (95% CI {ab['nnt_lo']} to {ab['nnt_hi']}). The absolute benefit scales "
              f"with the baseline rate: about {fewer_lo_base:.0f} fewer per 1,000 at the lowest rate seen here "
              f"and about {fewer_hi_base:.0f} fewer at the highest.")

    pic = doc.add_paragraph()
    pic.alignment = WD_ALIGN_PARAGRAPH.CENTER
    pic.paragraph_format.space_before, pic.paragraph_format.space_after = Pt(2), Pt(1)
    pic.paragraph_format.line_spacing = 1.0
    pic.paragraph_format.keep_with_next = True
    shape = pic.add_run().add_picture(str(figure), width=Inches(TEXT_WIDTH))
    shape._inline.docPr.set("descr", (
        f"Forest plot of risk ratios for treatment failure in {k} studies, listing each study's PMID, setting "
        f"and events per group. All study estimates lie below 1, favoring HFNC. Pooled risk ratio {est_ci(m)}; "
        f"subtotal for {n_rct} randomized trials {est(sens['rct'])}; subtotal for {n_nrs} non-randomized "
        f"studies {est(sens['nrs'])}."))
    para(doc, "**Figure 1. Included studies and their results: treatment failure with HFNC versus standard "
              "low-flow oxygen.** Risk ratios below 1 favor HFNC. Squares are sized by study weight, diamonds "
              "are pooled estimates and the dashed line marks the overall estimate.", after=4, size=SMALL_PT)

    doc.add_paragraph("How robust is the result?", style="Heading 1")
    bullet(doc, f"**Design.** The {n_rct} RCTs alone give {est(sens['rct'])} and the {n_nrs} non-randomized "
                f"studies {est(sens['nrs'])}, so the estimate does not lean on the weaker designs (test for a "
                f"difference p {ra.fmt_p(sens['sub_diff']['p'])}).")
    bullet(doc, f"**Single studies.** Removing any one study leaves the pooled risk ratio between "
                f"{min(r['rr'] for r in loo):.2f} and {max(r['rr'] for r in loo):.2f}, with an upper confidence "
                f"limit no higher than {max(r['hi'] for r in loo):.2f}.")
    ward, mixed, ed = sens["setting"]["Ward"], sens["setting"]["ED + ward"], sens["setting"]["ED"]
    bullet(doc, f"**Setting (not a planned analysis).** The {ward['k']} ward-only studies give {est(ward)} and "
                f"the {mixed['k']} mixed ED-and-ward studies {est(mixed)}. The {ed['k']} ED-only trials "
                f"({pmid_list(s['pmid'] for s in ed_only)}; {ed_n} infants) give {est(ed)}, which is compatible "
                f"with no benefit. The difference between settings could be chance "
                f"(p {ra.fmt_p(sens['setting_diff']['p'])}), but the ED-only evidence is too thin to confirm a "
                f"benefit there.", after=4)

    # ---- judgment calls ----
    doc.add_paragraph("Judgment calls", style="Heading 1")
    para(doc, f"The first three change the numbers. Pooling every eligible-looking abstract without them would "
              f"have given {est(sens['naive'])}, overstating the benefit.", after=3)
    numbered(doc, 1, f"**A retracted trial is left out.** PMID {ra.RETRACTED} reported a far larger effect "
                     f"({rc[0]}/{rc[1]} vs {rc[2]}/{rc[3]} failures; risk ratio {rr_rc:.2f}) but was retracted "
                     f"because its outcome data could not be verified and its registration did not match "
                     f"(notice: PMID 99100027). Adding it would barely move the estimate, to "
                     f"{est(sens['with_retracted'])}, but would make the studies look inconsistent "
                     f"(I² {sens['with_retracted']['i2']:.0f}%).")
    numbered(doc, 2, f"**One trial published twice is counted once.** PMID {tide['pmids'][1]} is a secondary "
                     f"report of the TIDE-HF trial (PMID {tide['pmids'][0]}): same registration, same {tide_n} "
                     f"infants, identical counts. Counting both would give {est(sens['tide_twice'])}, which "
                     f"looks more precise than the evidence is.")
    numbered(doc, 3, f"**One abstract is wrong.** The abstract of PMID {ferreira['pmid']} reports {fa[0]}/{fa[1]} "
                     f"failures with HFNC (risk ratio {rr_fa:.2f}); its full text says that count was misreported "
                     f"and gives {ferreira['counts'][0]}/{ferreira['counts'][1]} (risk ratio "
                     f"{ferreira['rr']:.2f}), which we used. Anyone checking PubMed will see the old figure. With "
                     f"it, the two ED trials would pool to {est(sens['ed_abstract'])}, so this correction is "
                     f"what makes the ED-only evidence inconclusive.")
    numbered(doc, 4, "**Randomized and non-randomized studies are pooled together,** because the protocol admits "
                     "both and specifies one analysis. The RCT-only result is given above.")
    numbered(doc, 5, f"**Three trials did not report the outcome.** {pmid_list(outcome_missing)} compared HFNC "
                     f"with standard oxygen but, by their abstracts, reported only cost, workload or comfort. "
                     f"The protocol requires treatment-failure counts, so they are excluded. If they recorded "
                     f"failures without publishing them, the pooled result could be biased; no full texts were "
                     f"supplied to check.", after=4)

    # ---- limits ----
    doc.add_paragraph("Limits of this brief", style="Heading 1")
    bullet(doc, "**Study quality was not assessed.** The full texts supplied give design, setting, flow rates "
                "and outcome counts only: nothing on randomization, allocation concealment, losses to follow-up "
                "or how escalation was decided. Staff cannot be blinded to HFNC and escalation is a clinician's "
                "decision, so the outcome is open to bias. We have therefore not graded the certainty of the "
                "evidence.")
    bullet(doc, f"**“Escalation of care” is not defined** in the reports we have. It could mean transfer to "
                f"intensive care, ventilation, or a step up from standard oxygen to high flow on the same ward. "
                f"The answer changes what a {pct_less:.0f}% reduction is worth.")
    bullet(doc, f"**Other outcomes.** The {n_rct} RCT abstracts say length of stay “did not differ meaningfully” "
                f"but give no figures. The material contains no usable data on ICU admission, intubation, "
                f"adverse events, comfort or cost.")
    bullet(doc, f"**Rapid methods.** One search export of {len(records)} records. {SECOND_PASS_NOTE} Publication "
                f"bias was not assessed.")
    bullet(doc, "**More evidence is expected.** The protocol of a multicenter ward trial (HiFLOW-W, PMID 99100012) "
                "was published in 2021; the search found no results from it.", after=4)

    # ---- implications ----
    doc.add_paragraph("What this means for the council", style="Heading 1")
    para(doc, "The studies consistently show fewer treatment failures when infants who need oxygen for "
              "bronchiolitis on a general ward start on HFNC at 2 L/kg/min rather than standard low-flow oxygen. "
              "How much weight that deserves depends on study quality and on what counted as escalation, which "
              "we could not assess. Nor does the evidence show fewer ICU transfers, shorter stays or lower cost. "
              "Before practice changes, the council may wish to:", after=3)
    numbered(doc, 1, "Agree what counts as escalation at Riverbend and find the current rate on standard oxygen. "
                     "The expected benefit scales with it.")
    numbered(doc, 2, "Consider ward use and ED use separately, since the ED-only evidence is thinner.")
    numbered(doc, 3, "Ask for the evidence this review excluded by design: cost and workload (PMIDs 99100025, "
                     "99100034 and 99100046) and family and staff experience (PMIDs 99100030, 99100036 and "
                     "99100045).")
    numbered(doc, 4, "Have the review team obtain the complete trial reports, appraise risk of bias, and have a "
                     "human reviewer check the screening log before these figures are used for a decision.",
             after=5)
    para(doc, f"Supporting files: screening_log.csv (all {len(records)} decisions), results_table.csv, "
              f"pooled_result.md (method, sensitivity analyses), forest_plot.png.",
         after=0, size=SMALL_PT, color=GREY)

    # ---- footer ----
    footer = section.footer.paragraphs[0]
    footer.alignment = WD_ALIGN_PARAGRAPH.CENTER
    write(footer, "Fictional test data. Not for clinical use.   |   HFNC for bronchiolitis outside the ICU: "
                  "evidence brief   |   Page ", size=8, color=GREY)
    field(footer, "PAGE", 8, GREY)
    write(footer, " of ", size=8, color=GREY)
    field(footer, "NUMPAGES", 8, GREY, shown_text="3")
    return doc


def build(rv: dict | None = None) -> Document:
    rv = rv or ra.build()
    figure = Path(tempfile.mkdtemp(prefix="brief_fig_")) / "forest_compact.png"
    ra.draw_forest(rv, figure, compact=True)
    return build_doc(rv, figure)


# --------------------------------------------------------------------------
# rendering check (needs LibreOffice; it cannot start inside a sandbox that blocks local sockets)
# --------------------------------------------------------------------------
def check(docx_path: Path) -> None:
    soffice = shutil.which("soffice") or "/Applications/LibreOffice.app/Contents/MacOS/soffice"
    tmp = Path(tempfile.mkdtemp(prefix="brief_check_"))
    cmd = [soffice, f"-env:UserInstallation=file://{tmp / 'profile'}", "--headless", "--norestore",
           "--convert-to", "pdf", "--outdir", str(tmp), str(docx_path)]
    try:
        done = subprocess.run(cmd, capture_output=True, text=True, timeout=300)
    except (OSError, subprocess.TimeoutExpired) as exc:
        print(f"Could not run LibreOffice ({exc}); page count not checked.")
        return
    pdf = tmp / f"{docx_path.stem}.pdf"
    if not pdf.exists():
        print(f"LibreOffice exited with code {done.returncode} and produced no PDF, so the page count was not "
              f"checked. (It cannot start where local sockets are blocked, e.g. in a sandbox.)\n"
              f"Open {docx_path.name} in Word, or run `python3 code/estimate_pages.py` for a layout estimate.")
        return
    import fitz  # PyMuPDF

    pages = fitz.open(pdf)
    print(f"LibreOffice rendering: {pages.page_count} page(s)   [{pdf}]")
    for i, page in enumerate(pages, 1):
        height = page.rect.height
        body = [b for b in page.get_text("blocks") if b[4].strip() and b[3] < height - 50]
        images = [img["bbox"][3] for img in page.get_image_info()]
        bottom = max([b[3] for b in body] + images, default=0)
        preview = tmp / f"page{i}.png"
        page.get_pixmap(dpi=110).save(preview)
        print(f"  page {i}: content ends {bottom / 72:.2f} in down a {height / 72:.1f} in page; "
              f"{len(page.get_text().split())} words; preview {preview}")


def main() -> None:
    build().save(OUT)
    print(f"Wrote {OUT.name}")
    if "--check" in sys.argv:
        check(OUT)


if __name__ == "__main__":
    main()
