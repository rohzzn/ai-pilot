"""Build the one-page family handouts (English and Spanish) as PDFs.

Usage:  python3 -I scripts/make_handouts.py <output_dir>

Text lives in handout_text.py; reading level is checked with readability.py.
The body font size is the largest (15pt down to 12pt) that keeps the page to one sheet.
"""
import sys, importlib.util
from pathlib import Path

from reportlab.lib.pagesizes import letter
from reportlab.lib.units import inch
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import (BaseDocTemplate, PageTemplate, Frame, Paragraph, Spacer,
                                Table, TableStyle, KeepTogether)
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

HERE = Path(__file__).resolve().parent


def _load(name):
    spec = importlib.util.spec_from_file_location(name, HERE / (name + ".py"))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


ht = _load("handout_text")
rd = _load("readability")

FONT_DIR = Path("/System/Library/Fonts/Supplemental")
pdfmetrics.registerFont(TTFont("Arial", str(FONT_DIR / "Arial.ttf")))
pdfmetrics.registerFont(TTFont("Arial-Bold", str(FONT_DIR / "Arial Bold.ttf")))
# so that <b>...</b> inside a Paragraph maps to Arial Bold
pdfmetrics.registerFontFamily("Arial", normal="Arial", bold="Arial-Bold", italic="Arial", boldItalic="Arial-Bold")

NAVY = colors.HexColor("#1F4E79")
TEAL = colors.HexColor("#0F6E6E")
TINT = colors.HexColor("#EAF2F8")
GREY = colors.HexColor("#555555")

PAGE_W, PAGE_H = letter
MARGIN = 0.65 * inch
HEADER_H = 1.25 * inch
FOOTER_H = 0.45 * inch


def draw_clock(c, x, y, r):
    """Simple clock icon (white) centred at x, y."""
    c.setStrokeColor(colors.white)
    c.setLineWidth(3)
    c.circle(x, y, r, stroke=1, fill=0)
    c.setLineWidth(3.2)
    c.line(x, y, x, y + r * 0.62)          # minute hand to 12
    c.line(x, y, x + r * 0.45, y - r * 0.2)  # hour hand
    for k in range(12):
        import math
        a = math.radians(k * 30)
        c.setLineWidth(1.6)
        c.line(x + r * 0.82 * math.sin(a), y + r * 0.82 * math.cos(a),
               x + r * 0.95 * math.sin(a), y + r * 0.95 * math.cos(a))


def build(d, path, body_pt):
    lead = body_pt * 1.32
    st_intro = ParagraphStyle("intro", fontName="Arial", fontSize=body_pt, leading=lead, textColor=colors.black)
    st_head = ParagraphStyle("head", fontName="Arial-Bold", fontSize=body_pt + 4, leading=(body_pt + 4) * 1.2,
                             textColor=TEAL, spaceBefore=body_pt * 0.85, spaceAfter=body_pt * 0.3)
    st_bullet = ParagraphStyle("bullet", fontName="Arial", fontSize=body_pt, leading=lead, leftIndent=body_pt * 1.6,
                               bulletIndent=body_pt * 0.3, bulletFontName="Arial-Bold", bulletFontSize=body_pt,
                               bulletColor=TEAL, spaceAfter=body_pt * 0.42)

    def header_footer(c, doc):
        c.saveState()
        # header band
        c.setFillColor(NAVY)
        c.rect(0, PAGE_H - HEADER_H, PAGE_W, HEADER_H, stroke=0, fill=1)
        draw_clock(c, MARGIN + 0.38 * inch, PAGE_H - HEADER_H / 2, 0.33 * inch)
        c.setFillColor(colors.white)
        c.setFont("Arial-Bold", 25)
        tx = MARGIN + 0.95 * inch
        c.drawString(tx, PAGE_H - HEADER_H / 2 + 4, d["title"])
        c.setFont("Arial", 13)
        c.drawString(tx, PAGE_H - HEADER_H / 2 - 18, d["subtitle"])
        # footer
        c.setStrokeColor(colors.HexColor("#BBBBBB"))
        c.setLineWidth(0.8)
        c.line(MARGIN, FOOTER_H + 6, PAGE_W - MARGIN, FOOTER_H + 6)
        c.setFillColor(GREY)
        c.setFont("Arial", 10)
        c.drawString(MARGIN, FOOTER_H - 8, d["footer_left"])
        c.setFont("Arial-Bold", 10)
        c.drawRightString(PAGE_W - MARGIN, FOOTER_H - 8, d["footer_right"])
        c.restoreState()

    frame = Frame(MARGIN, FOOTER_H + 24, PAGE_W - 2 * MARGIN, PAGE_H - HEADER_H - FOOTER_H - 24 - 0.22 * inch,
                  leftPadding=0, rightPadding=0, topPadding=0, bottomPadding=0, id="body")
    doc = BaseDocTemplate(str(path), pagesize=letter, leftMargin=MARGIN, rightMargin=MARGIN,
                          title=d["title"], author="Riverbend Children's Hospital - Patient and Family Experience",
                          subject="Family handout: waiting at your child's visit", creator="Patient and Family Experience",
                          lang=d["lang"])
    doc.addPageTemplates([PageTemplate(id="p", frames=[frame], onPage=header_footer)])

    story = []
    intro = Paragraph(" ".join(d["intro"]), st_intro)
    box = Table([[intro]], colWidths=[PAGE_W - 2 * MARGIN])
    box.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), TINT),
        ("LINEBEFORE", (0, 0), (0, -1), 5, TEAL),
        ("LEFTPADDING", (0, 0), (-1, -1), 14), ("RIGHTPADDING", (0, 0), (-1, -1), 12),
        ("TOPPADDING", (0, 0), (-1, -1), 10), ("BOTTOMPADDING", (0, 0), (-1, -1), 11),
    ]))
    story.append(box)
    for head, bullets in d["sections"]:
        block = [Paragraph(head, st_head)]
        for b in bullets:
            # put the opening question in bold so families can scan for what applies to them
            q, sep, rest = b.partition("? ")
            text = ("<b>%s?</b> %s" % (q, rest)) if sep else b
            block.append(Paragraph(text, st_bullet, bulletText="•"))
        story.append(KeepTogether(block))
    doc.build(story)
    return doc.page if hasattr(doc, "page") else None


def page_count(path):
    from pypdf import PdfReader
    return len(PdfReader(str(path)).pages)


def main(outdir):
    outdir = Path(outdir)
    docs = [(ht.EN, outdir / "handout_en.pdf"), (ht.ES, outdir / "handout_es.pdf")]
    # one shared body size: the largest that keeps BOTH languages on one page
    chosen = None
    for pt in [15, 14.5, 14, 13.5, 13, 12.5, 12]:
        for d, path in docs:
            build(d, path, pt)
        if all(page_count(path) == 1 for _, path in docs):
            chosen = pt
            break
    if chosen is None:
        raise SystemExit("could not fit the handouts on one page")
    for d, path in docs:
        body = ht.body_text(d)
        scores = rd.english_scores(body) if d["lang"] == "en" else rd.spanish_scores(body)
        print(path.name, {"body_font_pt": chosen, "pages": page_count(path), **scores})


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else ".")
