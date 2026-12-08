"""Render brief.md to brief.docx (US Letter) with forest_plot.png embedded.

brief.md is the single source; edit it, then re-run:  python3 code/build_brief_docx.py

Supports the small Markdown subset brief.md uses: '#'/'##' headings, paragraphs, '- ' bullets,
'1. ' numbered items, a '> ' call-out, pipe tables, one image line, **bold** and *italic*.
"""
import re
import sys
from pathlib import Path

from docx import Document
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Inches, Pt, RGBColor

ROOT = Path(__file__).resolve().parent.parent
FONT = "Arial"
BODY_PT = 9.5
SMALL_PT = 8
NAVY = RGBColor(0x1F, 0x4E, 0x79)
MARGIN_IN = 0.7
TEXT_WIDTH_IN = 8.5 - 2 * MARGIN_IN
INLINE = re.compile(r"(\*\*.+?\*\*|\*[^*\s][^*]*?\*)")


def set_font(element, name=FONT):
    """Force a font on a style or run, removing theme-font overrides that Word would prefer."""
    rpr = element.get_or_add_rPr()
    rfonts = rpr.find(qn("w:rFonts"))
    if rfonts is None:
        rfonts = OxmlElement("w:rFonts")
        rpr.insert(0, rfonts)
    for attr in ("w:asciiTheme", "w:hAnsiTheme", "w:eastAsiaTheme", "w:cstheme"):
        rfonts.attrib.pop(qn(attr), None)
    for attr in ("w:ascii", "w:hAnsi", "w:eastAsia", "w:cs"):
        rfonts.set(qn(attr), name)


def shade(element_pr, fill):
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear")
    shd.set(qn("w:color"), "auto")
    shd.set(qn("w:fill"), fill)
    element_pr.append(shd)


def add_runs(par, text, size=None, italic=False, color=None):
    for tok in INLINE.split(text):
        if not tok:
            continue
        if tok.startswith("**") and tok.endswith("**"):
            run = par.add_run(tok[2:-2])
            run.bold = True
        elif tok.startswith("*") and tok.endswith("*") and len(tok) > 2:
            run = par.add_run(tok[1:-1])
            run.italic = True
        else:
            run = par.add_run(tok)
        if italic:
            run.italic = True
        if size:
            run.font.size = Pt(size)
        if color is not None:
            run.font.color.rgb = color


def setup(doc):
    sec = doc.sections[0]
    sec.page_width, sec.page_height = Inches(8.5), Inches(11)
    for side in ("left_margin", "right_margin", "top_margin", "bottom_margin"):
        setattr(sec, side, Inches(MARGIN_IN))
    sec.footer_distance = Inches(0.35)

    normal = doc.styles["Normal"]
    normal.font.size = Pt(BODY_PT)
    set_font(normal.element)
    normal.paragraph_format.space_after = Pt(3)
    normal.paragraph_format.space_before = Pt(0)
    normal.paragraph_format.line_spacing = 1.0
    for name in ("List Bullet", "List Number"):
        st = doc.styles[name]
        st.font.size = Pt(BODY_PT)
        set_font(st.element)
        st.paragraph_format.space_after = Pt(2)
        st.paragraph_format.line_spacing = 1.0
    for name, size in (("Title", 14.5), ("Heading 1", 11.5)):
        st = doc.styles[name]
        set_font(st.element)
        st.font.size = Pt(size)
        st.font.bold = True
        st.font.color.rgb = NAVY
        st.paragraph_format.space_before = Pt(0 if name == "Title" else 7)
        st.paragraph_format.space_after = Pt(2)
        st.paragraph_format.keep_with_next = True
    # drop the Title style's bottom border and expanded spacing from the default template
    title_ppr = doc.styles["Title"].element.get_or_add_pPr()
    for bdr in title_ppr.findall(qn("w:pBdr")):
        title_ppr.remove(bdr)
    title_rpr = doc.styles["Title"].element.get_or_add_rPr()
    for tag in ("w:spacing", "w:kern"):
        for el in title_rpr.findall(qn(tag)):
            title_rpr.remove(el)

    foot = sec.footer.paragraphs[0]
    foot.alignment = WD_ALIGN_PARAGRAPH.CENTER
    add_runs(foot, "HFNC vs standard oxygen in bronchiolitis: evidence brief  |  Fictional test data, "
                   "not for clinical use  |  Page ", size=7.5, color=RGBColor(0x59, 0x59, 0x59))
    fld = OxmlElement("w:fldSimple")
    fld.set(qn("w:instr"), "PAGE")
    r = OxmlElement("w:r")
    t = OxmlElement("w:t")
    t.text = "1"
    r.append(t)
    fld.append(r)
    foot._p.append(fld)


def add_callout(doc, text):
    p = doc.add_paragraph()
    ppr = p._p.get_or_add_pPr()
    bdr = OxmlElement("w:pBdr")
    left = OxmlElement("w:left")
    for k, v in (("w:val", "single"), ("w:sz", "18"), ("w:space", "6"), ("w:color", "1F4E79")):
        left.set(qn(k), v)
    bdr.append(left)
    ppr.append(bdr)
    shade(ppr, "EAF1FB")
    p.paragraph_format.left_indent = Inches(0.08)
    p.paragraph_format.space_after = Pt(4)
    add_runs(p, text, size=8.5)


def add_table(doc, lines):
    rows = [[c.strip() for c in ln.strip().strip("|").split("|")] for ln in lines]
    rows = [r for r in rows if not all(re.fullmatch(r":?-{3,}:?", c) for c in r)]
    ncol = len(rows[0])
    table = doc.add_table(rows=len(rows), cols=ncol)
    table.style = doc.styles["Table Grid"]
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.autofit = False
    widths = {5: [2.05, 0.95, 1.35, 1.45, 1.3]}.get(ncol, [TEXT_WIDTH_IN / ncol] * ncol)
    for i, row in enumerate(rows):
        tr_pr = table.rows[i]._tr.get_or_add_trPr()
        tr_pr.append(OxmlElement("w:cantSplit"))                      # rows never split across pages
        if i == 0:
            tr_pr.append(OxmlElement("w:tblHeader"))
        for j, text in enumerate(row):
            cell = table.cell(i, j)
            cell.width = Inches(widths[j])
            par = cell.paragraphs[0]
            par.paragraph_format.space_after = Pt(0)
            add_runs(par, f"**{text}**" if i == 0 else text, size=SMALL_PT)
            if i == 0:
                shade(cell._tc.get_or_add_tcPr(), "D9E2F3")
    return table


def build(md_path, out_path):
    doc = Document()
    setup(doc)
    lines = md_path.read_text().splitlines()
    i = 0
    while i < len(lines):
        ln = lines[i].rstrip()
        if not ln:
            i += 1
            continue
        if ln.startswith("# "):
            doc.add_paragraph(ln[2:], style="Title")
        elif ln.startswith("## "):
            doc.add_paragraph(ln[3:], style="Heading 1")
        elif ln.startswith("> "):
            add_callout(doc, ln[2:])
        elif ln.startswith("|"):
            block = []
            while i < len(lines) and lines[i].startswith("|"):
                block.append(lines[i])
                i += 1
            add_table(doc, block)
            continue
        elif m := re.fullmatch(r"!\[[^\]]*\]\(([^)]+)\)", ln):
            doc.add_picture(str(md_path.parent / m.group(1)), width=Inches(TEXT_WIDTH_IN))
            pic = doc.paragraphs[-1]
            pic.alignment = WD_ALIGN_PARAGRAPH.CENTER
            pic.paragraph_format.space_after = Pt(0)
            pic.paragraph_format.keep_with_next = True               # keep caption with figure
        elif ln.startswith("- "):
            add_runs(doc.add_paragraph(style="List Bullet"), ln[2:])
        elif m := re.match(r"\d+\. (.*)", ln):
            add_runs(doc.add_paragraph(style="List Number"), m.group(1))
        elif ln.startswith("*") and ln.endswith("*") and not ln.startswith("**"):
            p = doc.add_paragraph()
            add_runs(p, ln[1:-1], size=SMALL_PT, italic=True)       # figure caption
        elif ln.startswith("*") and not ln.startswith("**"):
            p = doc.add_paragraph()
            add_runs(p, ln, size=SMALL_PT - 0.5)                      # table footnote
            p.paragraph_format.space_before = Pt(1)
        else:
            p = doc.add_paragraph()
            add_runs(p, ln)
            if ln.startswith("**Table"):                              # keep table title with table
                p.paragraph_format.keep_with_next = True
                p.paragraph_format.space_before = Pt(4)
                p.paragraph_format.space_after = Pt(2)
        i += 1
    doc.core_properties.title = "Evidence brief: HFNC vs standard oxygen for infants with bronchiolitis"
    doc.core_properties.subject = "Rapid review (fictional test data)"
    doc.save(out_path)


if __name__ == "__main__":
    md = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "brief.md"
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else ROOT / "brief.docx"
    build(md, out)
    print(f"wrote {out}")
