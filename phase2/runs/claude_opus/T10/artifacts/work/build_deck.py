"""Build board_deck.pptx (10 slides) from facts/display. Native charts; text-fit checks with Arial metrics."""
import os
import sys

from lxml import etree
from PIL import ImageFont
from pptx import Presentation
from pptx.chart.data import CategoryChartData
from pptx.dml.color import RGBColor
from pptx.enum.chart import XL_CHART_TYPE, XL_LEGEND_POSITION, XL_LABEL_POSITION, XL_TICK_LABEL_POSITION
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.oxml.ns import qn
from pptx.util import Inches, Pt, Emu

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from display import D, F, B, NM, BYID, APPS, SES2, SES1, clinic_row, FUNDED, pct  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(ROOT, 'board_deck.pptx')

NAVY = RGBColor(0x1F, 0x3A, 0x5F)
TEAL = RGBColor(0x2A, 0x7F, 0x8E)
ORANGE = RGBColor(0xD9, 0x82, 0x2B)
RED = RGBColor(0xB0, 0x3A, 0x2E)
GREY = RGBColor(0x6E, 0x6E, 0x6E)
MIDGREY = RGBColor(0xA6, 0xA6, 0xA6)
LIGHT = RGBColor(0xF2, 0xF2, 0xF2)
PALE = RGBColor(0xE8, 0xF1, 0xF5)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
DARK = RGBColor(0x26, 0x26, 0x26)
FONT = 'Calibri'

AR = '/System/Library/Fonts/Supplemental/Arial.ttf'
ARB = '/System/Library/Fonts/Supplemental/Arial Bold.ttf'
_fc = {}
WARN = []


def tw(text, size, bold=False):
    key = (size, bold)
    if key not in _fc:
        _fc[key] = ImageFont.truetype(ARB if bold else AR, size=int(size * 20))
    return _fc[key].getlength(text) / 20.0


def nlines(text, size, width_pt, bold=False):
    lines = 0
    for para in text.split('\n'):
        words = para.split(' ')
        cur = ''
        n = 1
        for w in words:
            t = (cur + ' ' + w).strip()
            if tw(t, size, bold) <= width_pt:
                cur = t
            else:
                n += 1
                cur = w
        lines += n
    return lines


prs = Presentation()
prs.slide_width = Inches(13.333)
prs.slide_height = Inches(7.5)
BLANK = prs.slide_layouts[6]
SW = 13.333


def set_bullet(p, char='•', level_indent=0.22):
    pPr = p._p.get_or_add_pPr()
    pPr.set('marL', str(int(Inches(level_indent))))
    pPr.set('indent', str(-int(Inches(level_indent))))
    for tag in ('a:buNone', 'a:buChar', 'a:buAutoNum'):
        for el in pPr.findall(qn(tag)):
            pPr.remove(el)
    bu = etree.SubElement(pPr, qn('a:buChar'))
    bu.set('char', char)


def textbox(slide, x, y, w, h, paras, size=14, color=DARK, fill=None, line=None, anchor=MSO_ANCHOR.TOP,
            margins=(0.08, 0.05, 0.08, 0.05), name=''):
    """paras: list of dicts {runs:[(text,bold,color)], bullet:bool, align, space_after, size}"""
    shp = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    if fill is not None:
        shp.fill.solid()
        shp.fill.fore_color.rgb = fill
    if line is not None:
        shp.line.color.rgb = line
        shp.line.width = Pt(1)
    tf = shp.text_frame
    tf.word_wrap = True
    tf.auto_size = None
    tf.vertical_anchor = anchor
    ml, mt, mr, mb = margins
    tf.margin_left, tf.margin_top, tf.margin_right, tf.margin_bottom = Inches(ml), Inches(mt), Inches(mr), Inches(mb)
    total_h = 0.0
    width_pt = (w - ml - mr) * 72
    for i, pd in enumerate(paras):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        sz = pd.get('size', size)
        if pd.get('bullet'):
            set_bullet(p)
        p.alignment = pd.get('align', PP_ALIGN.LEFT)
        sa = pd.get('space_after', 4)
        p.space_after = Pt(sa)
        full = ''
        anybold = False
        for txt, bold, col in pd['runs']:
            r = p.add_run()
            r.text = txt
            r.font.size = Pt(sz)
            r.font.bold = bold
            r.font.name = FONT
            r.font.color.rgb = col if col is not None else color
            full += txt
            anybold = anybold or bold
        indent = 0.22 * 72 if pd.get('bullet') else 0
        nl = nlines(full, sz, width_pt - indent, bold=False) if not anybold else max(
            nlines(full, sz, width_pt - indent, bold=False),
            nlines(full, sz, width_pt - indent, bold=True) if all(b for _, b, _ in pd['runs']) else 0)
        total_h += nl * sz * 1.2 + sa
    avail = (h - mt - mb) * 72
    if total_h > avail + 1:
        WARN.append(f'OVERFLOW {name}: need {total_h:.0f}pt, have {avail:.0f}pt')
    return shp


def P(text, bold=False, color=None, **kw):
    return {'runs': [(text, bold, color)], **kw}


def R(*runs, **kw):
    return {'runs': list(runs), **kw}


def rect(slide, x, y, w, h, fill, line=None):
    s = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(x), Inches(y), Inches(w), Inches(h))
    s.fill.solid()
    s.fill.fore_color.rgb = fill
    if line is None:
        s.line.fill.background()
    else:
        s.line.color.rgb = line
    s.shadow.inherit = False
    return s


def header(slide, title, num, source):
    rect(slide, 0, 0, SW, 0.12, NAVY)
    textbox(slide, 0.45, 0.25, 12.4, 1.0, [P(title, True, NAVY, size=24, space_after=0)], anchor=MSO_ANCHOR.MIDDLE,
            name=f'title {num}')
    ln = slide.shapes.add_connector(1, Inches(0.5), Inches(1.28), Inches(SW - 0.5), Inches(1.28))
    ln.line.color.rgb = MIDGREY
    ln.line.width = Pt(0.75)
    textbox(slide, 0.45, 6.97, 10.6, 0.5, [P(source, False, GREY, size=9, space_after=0)], margins=(0.08, 0.03, 0.08, 0.02),
            name=f'source {num}')
    textbox(slide, 11.1, 6.97, 1.8, 0.38, [P(f'{num} / 10', False, GREY, size=9, align=PP_ALIGN.RIGHT, space_after=0)],
            name=f'num {num}')


def style_chart(chart, size=12):
    chart.font.size = Pt(size)
    chart.font.name = FONT
    chart.font.color.rgb = DARK


def color_series(series, rgb):
    series.format.fill.solid()
    series.format.fill.fore_color.rgb = rgb


def kill_gridlines(axis):
    axis.has_major_gridlines = False
    axis.has_minor_gridlines = False


FOOT = 'Made-up data for a test. '
SRC_APPT = FOOT + 'Source: appointments.csv (500,000 appointments, requests Jul 2024-Jun 2026); new-patient appointments by request-date fiscal year.'

# ======================================================================================
# ======================================================================================
# 1. Title
# ======================================================================================
s = prs.slides.add_slide(BLANK)
rect(s, 0, 0, SW, 3.35, NAVY)
textbox(s, 0.7, 0.45, 11.9, 1.5, [P('New-patient access: why the board measure fell, and a revised plan to fix it', True, WHITE, size=36,
                                    space_after=0)], name='t1 title')
textbox(s, 0.7, 2.0, 11.9, 1.2, [P("Riverbend Children's Hospital  |  Ambulatory clinics  |  Board of Directors, December 2026", False,
                                   WHITE, size=18, space_after=2),
                                 P('Prepared by Ambulatory Operations Analytics  |  Revised for the CFO update', False,
                                   RGBColor(0xC9, 0xD6, 0xE3), size=14, space_after=0)],
        name='t1 sub')
rect(s, 0.7, 3.55, 11.95, 0.5, RGBColor(0xFD, 0xF1, 0xE3))
textbox(s, 0.8, 3.55, 11.8, 0.5, [R(('CFO update:  ', True, ORANGE),
                                    (f"FY27 access budget cut {D['cut_pct']} to {D['budget']}.  {D['dp']} closes July 1, 2027.", False, DARK),
                                    size=15, space_after=0)], anchor=MSO_ANCHOR.MIDDLE, name='t1 banner')
cards = [
    ('What happened', f"The share of new-patient appointments scheduled within 14 days fell from {D['fy25']} in FY25 to {D['fy26']} in FY26."),
    ('Why', f"Clinics did not get slower. Demand moved to specialty care, where only {D['sp26']} are seen within 14 days. "
            f"At last year's mix, FY26 would have been {D['at25mix']}."),
    ('What we recommend', f"{D['cost']} for specialty capacity and a waitlist tool: {D['proj']} within 14 days at full run-rate, "
                          f"vs. {D['lfl']} like-for-like ({D['moved']} more families a year)."),
]
for i, (h, t) in enumerate(cards):
    x = 0.7 + i * 4.05
    rect(s, x, 4.25, 3.8, 2.35, PALE)
    rect(s, x, 4.25, 0.09, 2.35, TEAL)
    textbox(s, x + 0.2, 4.35, 3.5, 2.2, [P(h, True, TEAL, size=16, space_after=6), P(t, False, DARK, size=15)], name=f't1 card{i}')
textbox(s, 0.7, 6.8, 12, 0.45, [P('MADE-UP DATA FOR A TEST. Not real patients, clinics or finances.', False, GREY, size=10)],
        name='t1 foot')

# ======================================================================================
# 2. Executive summary
# ======================================================================================
s = prs.slides.add_slide(BLANK)
header(s, f"Executive summary: the {D['drop']}-point drop is a shift in demand, and the fix is specialty capacity", 2,
       FOOT + 'Sources: appointments.csv, staffing_by_month.csv, budget_and_options.md, CFO update (Dec 2026). Projections are 12-month '
              'run-rates on FY26 demand of the clinics that stay open; see access_model.xlsx.')
rows = [
    ('What happened', [R((f"Share of new-patient appointments scheduled within 14 days of the request fell from ", False, None),
                         (f"{D['fy25']} (FY25) to {D['fy26']} (FY26)", True, None), ('.', False, None))]),
    ('Why', [R((f"Demand shifted to specialty & therapy ({D['sp_share25']} → {D['sp_share26']} of requests), which sees only "
                f"{D['sp26']} within 14 days vs. {D['pc26']} in primary care and {D['uc26']} in urgent care. ", False, None),
               (f"At FY25's mix, FY26 would have been {D['at25mix']}.", True, None))]),
    ('What it is not', [R((f"No clinic got significantly slower ({D['impr']} of {D['n_clin']} improved, {D['impr_sig']} significantly). "
                           f"Vacancies, payer mix, the Eastgate rename and the BH intake change do not explain the drop. "
                           f"{D['long_sp']} specialty & therapy new patients waited more than 14 days.", False, None))]),
    ('CFO update', [R((f"Budget cut {D['cut_pct']} to {D['budget']}. {D['dp']} ({D['dp_p']} within 14 days) closes July 1, 2027; "
                       f"removing it lifts FY26 from {D['fy26']} to {D['lfl']} with no family seen sooner, ", False, None),
                      (f"so we judge the plan against {D['lfl']}.", True, None))]),
    ('Recommendation', [R((f"{D['cost']}: ", True, None),
                          (f"waitlist auto-fill + reminders; {D['n_apps']} APPs (Neurology*, Gastroenterology, Dermatology); "
                           f"{D['n_ses']} evening/weekend sessions in {D['n_ses_clin']} clinics; BH eConsult. No central scheduling; "
                           f"nothing for the closing clinic.", False, None))]),
    ('Expected result', [R((f"{D['proj']} within 14 days at full run-rate", True, TEAL),
                           (f" (range {D['low']}–{D['high']}) vs. {D['lfl']} like-for-like: {D['moved']} more families a year. "
                            f"The uncut {D['budget_orig']} would have reached {D['orig']}.", False, None))]),
    ('Decisions today', [R(("1) Approve the plan. 2) Carry the unspent FY27 balance into FY28. 3) Report like-for-like and fixed-mix "
                            "measures beside the board measure. 4) Agree where Developmental Pediatrics families go by Feb 15, 2027.",
                            False, None))]),
]


def _rows_height(sz):
    tot = 0
    for _, paras in rows:
        full = ''.join(t for pd_ in paras for t, _, _ in pd_['runs'])
        tot += max(0.6, nlines(full, sz, (9.85 - 0.16) * 72, bold=True) * sz * 1.2 / 72 + 0.2)
    return tot


S2SIZE = next(sz for sz in (15, 14, 13, 12.5) if _rows_height(sz) <= 5.15 or sz == 12.5)
y = 1.42
for i, (lab, paras) in enumerate(rows):
    full = ''.join(t for pd_ in paras for t, _, _ in pd_['runs'])
    h = max(0.6, nlines(full, S2SIZE, (9.85 - 0.16) * 72, bold=True) * S2SIZE * 1.2 / 72 + 0.2)
    fill = PALE if lab in ('Recommendation', 'Expected result', 'Decisions today') else (
        RGBColor(0xFD, 0xF1, 0xE3) if lab == 'CFO update' else LIGHT)
    rect(s, 0.5, y, 12.33, h - 0.06, fill)
    textbox(s, 0.6, y, 2.3, h - 0.06, [P(lab, True, ORANGE if lab == 'CFO update' else NAVY, size=16, space_after=0)],
            anchor=MSO_ANCHOR.MIDDLE, name=f's2 lab{i}')
    for pdct in paras:
        pdct['size'] = S2SIZE
        pdct['space_after'] = 0
    textbox(s, 2.9, y, 9.85, h - 0.06, paras, anchor=MSO_ANCHOR.MIDDLE, name=f's2 txt{i}')
    y += h
if y > 6.62:
    WARN.append(f'OVERFLOW s2 rows end at {y:.2f}')
textbox(s, 0.5, y + 0.0, 12.3, 0.35, [P(f"* Neurology APP is conditional on confirming a free exam room (FY26 room use {D['neuro_u']}, "
                                         f"but {D['neuro_u_h2']} in Jan-Jun 2026). Fallback costed: {D['fb']}.", False, GREY, size=11)],
        name='s2 note')

# 3. Measure fell while every segment held or improved
# ======================================================================================
s = prs.slides.add_slide(BLANK)
header(s, f"The measure fell {D['drop']} points, yet every segment held steady or improved", 3, SRC_APPT)
seg = F['segments']
cd = CategoryChartData()
cd.categories = ['All new patients', 'Primary care', 'Urgent care', 'Specialty & therapy']
cd.add_series('FY25', [F['fy25']['p'], seg['Primary care']['2025']['p'], seg['Urgent care']['2025']['p'],
                       seg['Specialty & therapy']['2025']['p']])
cd.add_series('FY26', [F['fy26']['p'], seg['Primary care']['2026']['p'], seg['Urgent care']['2026']['p'],
                       seg['Specialty & therapy']['2026']['p']])
gf = s.shapes.add_chart(XL_CHART_TYPE.COLUMN_CLUSTERED, Inches(0.5), Inches(1.45), Inches(7.9), Inches(5.4), cd)
ch = gf.chart
style_chart(ch, 13)
ch.has_title = True
ch.chart_title.text_frame.text = 'Share of new-patient appointments scheduled within 14 days'
ch.chart_title.text_frame.paragraphs[0].runs[0].font.size = Pt(14)
ch.chart_title.text_frame.paragraphs[0].runs[0].font.bold = True
ch.has_legend = True
ch.legend.position = XL_LEGEND_POSITION.TOP
ch.legend.include_in_layout = False
va = ch.value_axis
va.minimum_scale = 0
va.maximum_scale = 1.0
va.visible = False
kill_gridlines(va)
color_series(ch.series[0], MIDGREY)
color_series(ch.series[1], NAVY)
pl = ch.plots[0]
pl.gap_width = 60
pl.overlap = -5
pl.has_data_labels = True
dl = pl.data_labels
dl.number_format = '0.0%'
dl.number_format_is_linked = False
dl.position = XL_LABEL_POSITION.OUTSIDE_END
dl.font.size = Pt(13)
dl.font.bold = True
rect(s, 8.75, 1.55, 4.1, 5.2, PALE)
textbox(s, 8.9, 1.65, 3.85, 5.0, [
    P('How can every part improve while the total falls?', True, NAVY, size=16, space_after=8),
    P('The headline is a weighted average of very different services.', False, None, size=14, space_after=8),
    R((f"Primary care ({D['pc26']}) and urgent care ({D['uc26']}) ", False, None),
      ('see almost everyone within 14 days; specialty & therapy sees ', False, None), (D['sp26'], True, None), ('.', False, None),
      size=14, space_after=8),
    R(("In FY26 more new patients needed specialty care, so more of the weight sat on the slowest segment. "
       "This is Simpson's paradox: ", False, None), ('the mix changed, not the performance.', True, None), size=14, space_after=8),
    P(f"Measured as the board defines it: appointment date minus request date ≤ 14 days, every scheduled new-patient "
      f"appointment, by fiscal year of request ({D['fy25_w']} of {D['fy25_n']} in FY25; {D['fy26_w']} of {D['fy26_n']} in FY26).",
      False, GREY, size=11, space_after=0),
], name='s3 panel')

# ======================================================================================
# 4. Demand moved to specialty care in July 2025
# ======================================================================================
s = prs.slides.add_slide(BLANK)
header(s, 'New-patient demand moved to specialty care in July 2025 and stayed there', 4, SRC_APPT + ' Monthly counts by request month.')
months = F['monthly']
lab = []
for m in months:
    y_, mo = m['month'].split('-')
    lab.append(['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'][int(mo) - 1] + ' ' + y_[2:])
cd = CategoryChartData()
cd.categories = lab
cd.add_series('Specialty & therapy', [m['n_Specialty & therapy'] for m in months])
cd.add_series('Primary care', [m['n_Primary care'] for m in months])
cd.add_series('Urgent care', [m['n_Urgent care'] for m in months])
gf = s.shapes.add_chart(XL_CHART_TYPE.LINE_MARKERS, Inches(0.5), Inches(1.45), Inches(8.3), Inches(5.45), cd)
ch = gf.chart
style_chart(ch, 11)
ch.has_title = True
ch.chart_title.text_frame.text = 'New-patient requests per month, by segment'
ch.chart_title.text_frame.paragraphs[0].runs[0].font.size = Pt(14)
ch.chart_title.text_frame.paragraphs[0].runs[0].font.bold = True
ch.has_legend = True
ch.legend.position = XL_LEGEND_POSITION.TOP
ch.legend.include_in_layout = False
va = ch.value_axis
va.minimum_scale = 0
va.maximum_scale = 6000
va.major_unit = 1000
va.tick_labels.number_format = '#,##0'
va.tick_labels.number_format_is_linked = False
va.major_gridlines.format.line.color.rgb = LIGHT
ca = ch.category_axis
ca.tick_labels.font.size = Pt(10)
for ser, col in zip(ch.series, [TEAL, NAVY, MIDGREY]):
    ser.format.line.color.rgb = col
    ser.format.line.width = Pt(2.5)
    ser.smooth = False
    ser.marker.size = 5
    ser.marker.format.fill.solid()
    ser.marker.format.fill.fore_color.rgb = col
    ser.marker.format.line.color.rgb = col
rect(s, 9.1, 1.55, 3.75, 5.2, PALE)
textbox(s, 9.25, 1.62, 3.5, 5.1, [
    P('FY25 → FY26 new-patient requests', True, NAVY, size=15, space_after=8),
    R(('Specialty & therapy  ', False, None), (f"{D['sp_dn']} ({D['sp_dnp']})", True, TEAL), size=14, space_after=2),
    P(f"share {D['sp_share25']} → {D['sp_share26']}", False, GREY, size=12, space_after=8),
    R(('Primary care  ', False, None), (f"{D['pc_dn']} ({D['pc_dnp']})", True, NAVY), size=14, space_after=2),
    P(f"share {D['pc_share25']} → {D['pc_share26']}", False, GREY, size=12, space_after=8),
    R(('Urgent care  ', False, None), (f"{D['uc_dn']} ({D['uc_dnp']})", True, GREY), size=14, space_after=2),
    P(f"share {D['uc_share25']} → {D['uc_share26']}", False, GREY, size=12, space_after=8),
    R(('All new patients  ', False, None), (f"{D['tot_dn']} ({D['tot_dnp']})", True, None), size=14, space_after=10),
    P('All 8 primary and urgent care sites dropped in the same month. The data cannot tell a referral shift from a data-feed '
      'change, so we will reconcile FY26 primary and urgent care visits with billing before the next board report.',
      False, DARK, size=12, space_after=0),
], name='s4 panel')

# ======================================================================================
# 5. Waterfall
# ======================================================================================
s = prs.slides.add_slide(BLANK)
header(s, f"Clinics got faster ({D['perf']} points); the shift toward specialty care took away {D['mix_abs']} points", 5,
       SRC_APPT + ' Clinic-level decomposition (40 clinics); Eastgate Pediatrics and Eastgate Children\'s Health merged.')
p25 = F['fy25']['p']
p26 = F['fy26']['p']
m25 = F['mix_adjusted']['fy26_at_fy25_mix']
cd = CategoryChartData()
cd.categories = ['FY25 actual', 'Clinic performance', 'FY26 at FY25 mix', 'Mix shift to specialty', 'FY26 actual']
cd.add_series('base', [0, p25, 0, p26, 0])
cd.add_series('total', [p25, 0, m25, 0, p26])
cd.add_series('up', [0, m25 - p25, 0, 0, 0])
cd.add_series('down', [0, 0, 0, m25 - p26, 0])
gf = s.shapes.add_chart(XL_CHART_TYPE.COLUMN_STACKED, Inches(0.5), Inches(1.45), Inches(8.0), Inches(5.3), cd)
ch = gf.chart
style_chart(ch, 12)
ch.has_legend = False
ch.has_title = True
ch.chart_title.text_frame.text = 'Share within 14 days: FY25 to FY26 bridge (axis starts at 40%)'
ch.chart_title.text_frame.paragraphs[0].runs[0].font.size = Pt(14)
ch.chart_title.text_frame.paragraphs[0].runs[0].font.bold = True
va = ch.value_axis
va.minimum_scale = 0.40
va.maximum_scale = 0.70
va.major_unit = 0.05
va.tick_labels.number_format = '0%'
va.tick_labels.number_format_is_linked = False
va.major_gridlines.format.line.color.rgb = LIGHT
ch.plots[0].gap_width = 55
ch.series[0].format.fill.background()
ch.series[0].format.line.fill.background()
color_series(ch.series[1], NAVY)
color_series(ch.series[2], TEAL)
color_series(ch.series[3], RED)
labels = {1: [(0, D['fy25']), (2, D['at25mix']), (4, D['fy26'])], 2: [(1, D['perf'] + ' pts')], 3: [(3, D['mix'] + ' pts')]}
for si, pts_ in labels.items():
    for idx, txt in pts_:
        dlb = ch.series[si].points[idx].data_label
        dlb.has_text_frame = True
        dlb.text_frame.text = txt
        dlb.text_frame.paragraphs[0].runs[0].font.size = Pt(14)
        dlb.text_frame.paragraphs[0].runs[0].font.bold = True
        dlb.text_frame.paragraphs[0].runs[0].font.color.rgb = WHITE if si == 1 else DARK
        dlb.position = XL_LABEL_POSITION.INSIDE_END if si == 1 else XL_LABEL_POSITION.CENTER
rect(s, 8.8, 1.55, 4.05, 5.2, PALE)
textbox(s, 8.95, 1.62, 3.8, 5.1, [
    P('Clinic by clinic, access improved', True, NAVY, size=15, space_after=6),
    P(f"{D['impr']} of {D['n_clin']} clinics improved; {D['impr_sig']} significantly (95% test).", False, None, size=13, bullet=True,
      space_after=3),
    P(f"{D['worse']} declined, none significantly (largest: {D['worst_name']}, {D['worst_pts']} pts).", False, None, size=13, bullet=True,
      space_after=8),
    P('Ruled out as causes', True, NAVY, size=15, space_after=6),
    P(f"Staffing: budgeted provider FTE unchanged at {D['fte']}; vacancies {D['vac25']} → {D['vac26']} of FTE.", False, None, size=13,
      bullet=True, space_after=3),
    P(f"Equity: FY26 payers within half a point (Medicaid {D['pay_med']}, commercial {D['pay_com']}, self-pay {D['pay_self']}).", False,
      None, size=13, bullet=True, space_after=3),
    P(f"Eastgate rename: merged, the clinic improved {D['eg_p25']} → {D['eg_p26']}.", False, None, size=13, bullet=True, space_after=3),
    P(f"BH intake change (Jan 2026): {D['bh_pre']} before vs. {D['bh_post']} after.", False, None, size=13, bullet=True, space_after=3),
    P("Cancellation and no-show rates: each within a quarter of a point of FY25.", False, None, size=13, bullet=True, space_after=0),
], name='s5 panel')

# ======================================================================================
# 6. Where families wait
# ======================================================================================
s = prs.slides.add_slide(BLANK)
header(s, f"The real gap: {D['sp_wait_share_over']} of specialty & therapy new patients wait more than 14 days", 6,
       FOOT + 'Sources: appointments.csv (FY26 new patients), staffing_by_month.csv (FY26 average exam-room utilization), CFO update.')
top = F['top_long'][::-1]


def cat(r):
    cid = r['cid']
    if cid in F['closed']:
        return 'closing'
    if cid in F['no_app']:
        return 'noapp'
    if r['util26'] >= 90:
        return 'full'
    if r['util26_h2'] >= 90:
        return 'border'
    return 'ok'


COLS = {'ok': TEAL, 'border': RGBColor(0x7F, 0xB8, 0xC2), 'full': ORANGE, 'noapp': MIDGREY, 'closing': RGBColor(0x40, 0x40, 0x40)}
cd = CategoryChartData()
cd.categories = [r['name'] for r in top]
cd.add_series('Waiting > 14 days', [r['long26'] for r in top])
gf = s.shapes.add_chart(XL_CHART_TYPE.BAR_CLUSTERED, Inches(0.5), Inches(1.4), Inches(8.6), Inches(5.55), cd)
ch = gf.chart
style_chart(ch, 11)
ch.has_legend = False
ch.has_title = True
ch.chart_title.text_frame.text = 'FY26 new patients waiting more than 14 days (label: median wait)'
ch.chart_title.text_frame.paragraphs[0].runs[0].font.size = Pt(13)
ch.chart_title.text_frame.paragraphs[0].runs[0].font.bold = True
va = ch.value_axis
va.visible = False
va.maximum_scale = 4400
kill_gridlines(va)
ch.plots[0].gap_width = 35
ser = ch.series[0]
for i, r in enumerate(top):
    pt_ = ser.points[i]
    pt_.format.fill.solid()
    pt_.format.fill.fore_color.rgb = COLS[cat(r)]
    dlb = pt_.data_label
    dlb.has_text_frame = True
    dlb.text_frame.text = f"{r['long26']:,}  |  {r['med26']:.0f} days" + ('  |  closes Jul 1, 2027' if cat(r) == 'closing' else '')
    dlb.text_frame.paragraphs[0].runs[0].font.size = Pt(11)
    dlb.text_frame.paragraphs[0].runs[0].font.bold = cat(r) == 'closing'
    dlb.position = XL_LABEL_POSITION.OUTSIDE_END
rect(s, 9.35, 1.5, 3.5, 5.35, PALE)
legend = [('ok', 'Room available (<90%): APP possible'), ('border', 'Borderline room use: APP only if a room is confirmed'),
          ('full', 'Rooms full (≥90%): no APP; use evenings/weekends'), ('noapp', 'Therapy: NPs/PAs do not deliver it; no APP'),
          ('closing', 'Closing July 1, 2027: families need a new home')]
textbox(s, 9.5, 1.58, 3.25, 0.4, [P('Room and staffing constraints', True, NAVY, size=14, space_after=0)], name='s6 legtitle')
yy = 2.0
for k, t in legend:
    rect(s, 9.55, yy + 0.07, 0.22, 0.22, COLS[k])
    textbox(s, 9.85, yy, 2.95, 0.48, [P(t, False, None, size=11.5, space_after=0)], name=f's6 leg {k}')
    yy += 0.48
textbox(s, 9.5, 4.45, 3.25, 2.35, [
    P(f"{D['long_tot']} new patients waited more than 14 days in FY26; {D['long_sp_share']} were in specialty & therapy. "
      f"These {D['top_n']} clinics hold {D['top_share']}.", False, None, size=12, space_after=6),
    P(f"{D['dp']}: {D['dp_long']} waited; about {D['dp_queue']} families are in its queue at any time. The plan adds nothing "
      f"there; the rollout plan moves them to other providers.", False, None, size=12, space_after=0),
], name='s6 notes')

# ======================================================================================
# 7. Could mislead
# ======================================================================================
s = prs.slides.add_slide(BLANK)
header(s, 'Several features of the data could mislead us; here is how we handled each', 7,
       FOOT + 'Details and numbers: access_model.xlsx, sheets Data_Checks and Measure (alternative definitions, closing clinic).')
rows = [
    ('Mix shift (Simpson\'s paradox)', 'Looks like clinics got slower', 'Decomposed by clinic; add a fixed-mix companion measure'),
    ('Closing the slowest clinic (CFO update)', f"Lifts FY26 from {D['fy26']} to {D['lfl']} with no family seen sooner",
     f"Plan judged against {D['lfl']} like-for-like; track where its families go"),
    ('Eastgate renamed Nov 2025 (two IDs)',
     f"A false {D['eg_unmerged_drop']} collapse ({D['eg25']} → {D['eg26_unmerged']}) and a phantom new clinic",
     f"Merged: {D['eg25']} → {D['eg26']}; {D['eg_p25']} → {D['eg_p26']}"),
    (f"{D['dups']} rows identical except the ID", f"Deleting them lowers FY26 to {D['dedup26']}",
     f"Kept: chance alone predicts about {D['dups_chance']} (no patient ID)"),
    ('Grouping by appointment date', f"Overstates the drop ({D['apptfy_drop']} pts vs. −{D['drop']}): FY25 misses older referrals",
     'Used request date, as the board defines it'),
    ('Family survey', f"Most negative clinics (urgent care) have the best access; r = {D['survey_r']} across {D['survey_n']} clinics",
     'Not used to pick clinics; used for language access (Spanish texts)'),
    ('Room-use window for the APP rule', f"Neurology passes on FY26 ({D['neuro_u']}) but not Jan-Jun 2026 ({D['neuro_u_h2']})",
     f"APP conditional on a confirmed room; fallback costed ({D['fb']})"),
    ('Sleep lab beds; BH intake change', 'Beds are not exam rooms; the intake change came after the volume jump',
     'Neither treated as capacity or as a cause'),
    (f"Data quality: {D['future_completed']} future visits marked completed; all 8 primary/urgent sites fell the same month",
     'Status unreliable for future dates; the drop could be a data-feed change',
     'Measure uses dates only; reconcile with billing by Jan 29, 2027'),
]
tbl_h = 5.5
gt = s.shapes.add_table(len(rows) + 1, 3, Inches(0.5), Inches(1.42), Inches(12.33), Inches(tbl_h))
tb = gt.table
cw = [3.6, 4.6, 4.13]
for j, w in enumerate(cw):
    tb.columns[j].width = Inches(w)
hdrs = ['What could mislead', 'What would go wrong', 'What we did']
est_total = 0
for j, h in enumerate(hdrs):
    c = tb.cell(0, j)
    c.text = h
    c.fill.solid()
    c.fill.fore_color.rgb = NAVY
    p = c.text_frame.paragraphs[0]
    p.runs[0].font.size = Pt(13)
    p.runs[0].font.bold = True
    p.runs[0].font.color.rgb = WHITE
    p.runs[0].font.name = FONT
for i, row in enumerate(rows):
    mx = 1
    for j, txt in enumerate(row):
        c = tb.cell(i + 1, j)
        c.text = txt
        c.fill.solid()
        c.fill.fore_color.rgb = (RGBColor(0xFD, 0xF1, 0xE3) if i == 1 else (LIGHT if i % 2 == 0 else WHITE))
        c.margin_top = c.margin_bottom = Inches(0.03)
        p = c.text_frame.paragraphs[0]
        p.runs[0].font.size = Pt(12)
        p.runs[0].font.bold = (j == 0)
        p.runs[0].font.name = FONT
        p.runs[0].font.color.rgb = DARK
        mx = max(mx, nlines(txt, 12, (cw[j] - 0.2) * 72, bold=(j == 0)))
    est_total += mx * 12 * 1.2 + 6
    tb.rows[i + 1].height = Inches(0.42)
tb.rows[0].height = Inches(0.4)
est_total += 0.4 * 72
if est_total > tbl_h * 72:
    WARN.append(f'OVERFLOW s7 table: need {est_total:.0f}pt have {tbl_h * 72:.0f}pt')

# ======================================================================================
# 8. Options compared
# ======================================================================================
s = prs.slides.add_slide(BLANK)
header(s, f"The options differ more than 3.5-fold in cost per family moved inside 14 days", 8,
       FOOT + 'Each option on its own vs. the like-for-like FY26 baseline (clinics open in FY28); costs and effects from '
              'budget_and_options.md; 75% of added slots reach a long-waiting family; no clinic above 80%. See access_model.xlsx, Options.')
opts = [('APP (Neurology)', F['econ']['APP (Neurology)'], TEAL),
        ('Waitlist + reminders', F['econ']['Waitlist auto-fill + reminders'], TEAL),
        ('Evening/weekend session', F['econ']['Evening/weekend session (Behavioral Health)'], TEAL),
        ('eConsult (BH)', F['econ']['eConsult (Behavioral Health)'], TEAL),
        ('Central scheduling', F['econ']['Central scheduling team'], MIDGREY)]
cd = CategoryChartData()
cd.categories = [o[0] for o in opts][::-1]
cd.add_series('Cost per family moved', [o[1]['cost_per_moved'] for o in opts][::-1])
gf = s.shapes.add_chart(XL_CHART_TYPE.BAR_CLUSTERED, Inches(0.5), Inches(1.45), Inches(7.4), Inches(4.3), cd)
ch = gf.chart
style_chart(ch, 12)
ch.has_legend = False
ch.has_title = True
ch.chart_title.text_frame.text = 'Annual cost per family moved from a >14-day wait to ≤14 days'
ch.chart_title.text_frame.paragraphs[0].runs[0].font.size = Pt(13)
ch.chart_title.text_frame.paragraphs[0].runs[0].font.bold = True
va = ch.value_axis
va.visible = False
va.maximum_scale = 540
va.minimum_scale = 0
kill_gridlines(va)
ch.plots[0].gap_width = 45
ser = ch.series[0]
for i, o in enumerate(opts[::-1]):
    pt_ = ser.points[i]
    pt_.format.fill.solid()
    pt_.format.fill.fore_color.rgb = o[2]
    dlb = pt_.data_label
    dlb.has_text_frame = True
    dlb.text_frame.text = f"${o[1]['cost_per_moved']:,.0f}  ({o[1]['moved']:,.0f} families, ${o[1]['cost']:,.0f})"
    dlb.text_frame.paragraphs[0].runs[0].font.size = Pt(11)
    dlb.position = XL_LABEL_POSITION.OUTSIDE_END
textbox(s, 0.5, 5.85, 7.4, 1.1, [
    P('Teal = funded in the recommended plan; grey = not funded. An APP is cheapest only where enough families wait: '
      'in smaller clinics its 2,200 slots hit the 80% ceiling, so two evening/weekend sessions do the job for less.',
      False, GREY, size=11.5, space_after=0)], name='s8 note')
rect(s, 8.2, 1.55, 4.65, 5.3, PALE)
textbox(s, 8.35, 1.62, 4.4, 5.2, [
    P('Rules we applied', True, NAVY, size=15, space_after=6),
    P('APPs only where FY26 exam-room use is under 90% (max 2 per clinic) and where nurse practitioners or physician assistants '
      'deliver the care: not speech, physical or occupational therapy, audiology or dental.', False, None, size=12, bullet=True,
      space_after=3),
    P('Evening/weekend sessions use rooms after hours, so they work where rooms are full (Behavioral Health, Genetics); at most 2 per '
      'clinic.', False, None, size=12, bullet=True, space_after=3),
    P(f"No new money for {D['dp']}, which closes July 1, 2027.", False, None, size=12, bullet=True, space_after=3),
    P('Waitlist refill applied only to patient cancellations.', False, None, size=12, bullet=True, space_after=8),
    P('Why not central scheduling now?', True, NAVY, size=15, space_after=6),
    P(f"At {D['c_cs']} per family it buys the least access per dollar ({D['m_cs']} families for $320,000). The best plan that includes "
      f"it reaches {D['cs_alt']}, vs. {D['proj']} without it. Revisit in FY28 if clinic cancellations stay high.", False, None, size=12,
      space_after=0),
], name='s8 panel')

# ======================================================================================
# 9. Recommended plan
# ======================================================================================
s = prs.slides.add_slide(BLANK)
header(s, f"Recommended plan: {D['cost']}, within the reduced {D['budget']}, lifts the measure to {D['proj']} at full run-rate", 9,
       FOOT + 'Projection = 12-month run-rate on FY26 demand of the 39 clinics that stay open; families moved attributed in order '
              'waitlist, eConsult, APPs, sessions. See access_model.xlsx, Scn_Recommended and Compare.')
plan_rows = [
    ('Waitlist auto-fill + text reminders', 'All clinics (English and Spanish texts)', '1', D['cost_wl'], D['mv_wl']),
    ('APPs (1.0 FTE each)', 'Neurology*, Gastroenterology, Dermatology', D['n_apps'], D['cost_apps'], D['mv_app']),
    ('Evening/weekend sessions', f"2 a week: {', '.join(SES2)}.  1 a week: {', '.join(SES1)}", D['n_ses'], D['cost_ses'], D['mv_ses']),
    ('eConsult', f"Behavioral Health (also answers {D['diverted']} referrals without a visit)", '1', D['cost_ec'], D['mv_ec']),
    ('Central scheduling team', 'Not funded this year', '0', '$0', '–'),
    ('Dev. Pediatrics (closing)', 'Closes July 1, 2027: no new capacity; families transferred', '0', '$0', '–'),
    ('Total', f"{D['unalloc']} of the reduced {D['budget']} unallocated", '', D['cost'], D['moved']),
]
cw = [2.45, 4.35, 0.75, 1.25, 1.25]
gt = s.shapes.add_table(len(plan_rows) + 1, 5, Inches(0.5), Inches(1.42), Inches(sum(cw)), Inches(3.0))
tb = gt.table
for j, w in enumerate(cw):
    tb.columns[j].width = Inches(w)
hd = ['Option', 'Where', 'Units', 'Annual cost', 'Families moved']
est = 0.45 * 72
for j, h in enumerate(hd):
    c = tb.cell(0, j)
    c.text = h
    c.fill.solid()
    c.fill.fore_color.rgb = NAVY
    r_ = c.text_frame.paragraphs[0].runs[0]
    r_.font.size, r_.font.bold, r_.font.color.rgb, r_.font.name = Pt(12), True, WHITE, FONT
    c.text_frame.paragraphs[0].alignment = PP_ALIGN.LEFT if j < 2 else PP_ALIGN.RIGHT
for i, row in enumerate(plan_rows):
    mx = 1
    last = i == len(plan_rows) - 1
    for j, txt in enumerate(row):
        c = tb.cell(i + 1, j)
        c.text = txt if txt else ' '
        c.fill.solid()
        c.fill.fore_color.rgb = PALE if last else (LIGHT if i % 2 == 0 else WHITE)
        c.margin_top = c.margin_bottom = Inches(0.03)
        pp = c.text_frame.paragraphs[0]
        pp.alignment = PP_ALIGN.LEFT if j < 2 else PP_ALIGN.RIGHT
        r_ = pp.runs[0]
        sz = 11 if j == 1 else 12
        r_.font.size, r_.font.bold, r_.font.name = Pt(sz), (j == 0 or last), FONT
        r_.font.color.rgb = GREY if i in (4, 5) else DARK
        mx = max(mx, nlines(txt, sz, (cw[j] - 0.2) * 72, bold=(j == 0 or last)))
    est += mx * 12 * 1.2 + 6
    tb.rows[i + 1].height = Inches(0.3)
tb.rows[0].height = Inches(0.42)
gt.height = Inches(0.42 + 0.3 * len(plan_rows))
S9_TABLE_END = 1.42 + est / 72
if S9_TABLE_END > 4.9:
    WARN.append(f'OVERFLOW s9 table ends at {S9_TABLE_END:.2f} in')
textbox(s, 0.5, S9_TABLE_END + 0.03, 10.1, 0.5, [P(f"* Neurology APP only if a free exam room is confirmed by Feb 15, 2027; otherwise a second "
                                                   f"Neurology session plus a Neurology eConsult ({D['fb_cost']}, projected {D['fb']}).",
                                                   False, GREY, size=11, space_after=0)], name='s9 note')
long8 = sorted(FUNDED, key=lambda k: -BYID[k]['med26'])[:8]
textbox(s, 0.5, 5.42, 10.1, 0.35, [P('Share seen within 14 days in the eight funded clinics with the longest FY26 waits', True, NAVY,
                                     size=13, space_after=0)], name='s9 strip title')
gt2 = s.shapes.add_table(3, 9, Inches(0.5), Inches(5.77), Inches(10.1), Inches(1.05))
t2 = gt2.table
t2.columns[0].width = Inches(1.3)
for j in range(1, 9):
    t2.columns[j].width = Inches(1.1)
short = {'Developmental Pediatrics': 'Dev. Pediatrics'}
vals2 = [['', *[short.get(NM[k], NM[k]) for k in long8]],
         ['FY26 actual', *[clinic_row(k)['before'] for k in long8]],
         ['With plan', *[clinic_row(k)['after'] for k in long8]]]
for i_, rowv in enumerate(vals2):
    t2.rows[i_].height = Inches(0.33 if i_ else 0.39)
    for j, txt in enumerate(rowv):
        c = t2.cell(i_, j)
        c.text = txt if txt else ' '
        c.fill.solid()
        c.fill.fore_color.rgb = NAVY if i_ == 0 else (LIGHT if i_ == 1 else PALE)
        c.margin_top = c.margin_bottom = Inches(0.02)
        c.margin_left = c.margin_right = Inches(0.05)
        pp = c.text_frame.paragraphs[0]
        pp.alignment = PP_ALIGN.LEFT if j == 0 else PP_ALIGN.CENTER
        r_ = pp.runs[0]
        r_.font.size = Pt(10.5 if i_ == 0 else 12)
        r_.font.bold = (i_ == 0 or j == 0 or i_ == 2)
        r_.font.name = FONT
        r_.font.color.rgb = WHITE if i_ == 0 else (TEAL if (i_ == 2 and j > 0) else DARK)
        if nlines(txt, 10.5 if i_ == 0 else 12, ((1.3 if j == 0 else 1.1) - 0.1) * 72, bold=True) > (2 if i_ == 0 else 1):
            WARN.append(f'OVERFLOW s9 strip cell {txt}')
rect(s, 10.75, 1.42, 2.1, 5.4, NAVY)
LT = RGBColor(0xC9, 0xD6, 0xE3)
textbox(s, 10.8, 1.47, 2.0, 5.3, [
    P('Board measure, like-for-like', False, LT, size=11.5, align=PP_ALIGN.CENTER, space_after=0),
    P(D['lfl'], True, WHITE, size=20, align=PP_ALIGN.CENTER, space_after=0),
    P('↓', True, WHITE, size=16, align=PP_ALIGN.CENTER, space_after=0),
    P(D['proj'], True, WHITE, size=28, align=PP_ALIGN.CENTER, space_after=0),
    P(f"range {D['low']}–{D['high']}", False, LT, size=11.5, align=PP_ALIGN.CENTER, space_after=2),
    P(f"(FY26 as reported, with the closing clinic: {D['fy26']})", False, LT, size=10, align=PP_ALIGN.CENTER, space_after=8),
    P('Specialty & therapy', False, LT, size=11.5, align=PP_ALIGN.CENTER, space_after=0),
    P(f"{D['sp26_lfl']} → {D['sp_after']}", True, WHITE, size=15, align=PP_ALIGN.CENTER, space_after=8),
    P('Alternatives tested', False, LT, size=11.5, align=PP_ALIGN.CENTER, space_after=0),
    P(f"Uncut {D['budget_orig']}: {D['orig']}", False, WHITE, size=11.5, align=PP_ALIGN.CENTER, space_after=0),
    P(f"With central scheduling: {D['cs_alt']}", False, WHITE, size=11.5, align=PP_ALIGN.CENTER, space_after=0),
    P(f"{D['ah_n']} APPs, no sessions: {D['ah']}", False, WHITE, size=11.5, align=PP_ALIGN.CENTER, space_after=0),
], name='s9 kpi')

# ======================================================================================
# 10. Rollout and decisions
# ======================================================================================
s = prs.slides.add_slide(BLANK)
header(s, 'Rollout: everything live by July 1, 2027, reported quarterly; four decisions for the board today', 10,
       FOOT + 'Targets assume FY26 demand; FY28 quarters exclude Developmental Pediatrics (closed); same-quarter FY26 values carry '
              'seasonality (Oct-Dec runs lower). FY27 Jul-Dec assumed at FY26 levels. Owners and dates: rollout_plan.docx.')
cd = CategoryChartData()
cd.categories = ['FY27 Q3\nJan-Mar 27', 'FY27 Q4\nApr-Jun 27', 'FY28 Q1\nJul-Sep 27', 'FY28 Q2\nOct-Dec 27', 'FY28 Q3\nJan-Mar 28',
                 'FY28 Q4\nApr-Jun 28']
cd.add_series('Same quarter FY26, no plan (FY28: open clinics)', [g['base_p'] for g in F['glide']])
cd.add_series('Target with plan', [g['proj_p'] for g in F['glide']])
gf = s.shapes.add_chart(XL_CHART_TYPE.LINE_MARKERS, Inches(0.5), Inches(1.45), Inches(6.3), Inches(4.0), cd)
ch = gf.chart
style_chart(ch, 11)
ch.has_title = True
ch.chart_title.text_frame.text = 'Quarterly target for the board measure'
ch.chart_title.text_frame.paragraphs[0].runs[0].font.size = Pt(13)
ch.chart_title.text_frame.paragraphs[0].runs[0].font.bold = True
ch.has_legend = True
ch.legend.position = XL_LEGEND_POSITION.BOTTOM
ch.legend.include_in_layout = False
va = ch.value_axis
va.minimum_scale = 0.40
va.maximum_scale = 0.90
va.major_unit = 0.10
va.tick_labels.number_format = '0%'
va.tick_labels.number_format_is_linked = False
va.major_gridlines.format.line.color.rgb = LIGHT
ch.category_axis.tick_labels.font.size = Pt(9)
for ser, col in zip(ch.series, [MIDGREY, TEAL]):
    ser.format.line.color.rgb = col
    ser.format.line.width = Pt(2.5)
    ser.smooth = False
    ser.marker.format.fill.solid()
    ser.marker.format.fill.fore_color.rgb = col
    ser.marker.format.line.color.rgb = col
tser = ch.series[1]
for i, g in enumerate(F['glide']):
    dlb = tser.points[i].data_label
    dlb.has_text_frame = True
    dlb.text_frame.text = pct(g['proj_p'])
    dlb.text_frame.paragraphs[0].runs[0].font.size = Pt(11)
    dlb.text_frame.paragraphs[0].runs[0].font.bold = True
    dlb.position = XL_LABEL_POSITION.ABOVE
textbox(s, 0.5, 5.55, 6.3, 1.4, [
    P(f"FY27 (partial year) projected {D['fy27p']}; FY28, the first full year, {D['fy28p']} vs. {D['lfl']} like-for-like.", True, NAVY,
      size=12.5, space_after=4),
    P(f"Companion measures each quarter: like-for-like and fixed-mix measures, segments, families waiting > 14 days in funded clinics, "
      f"no-shows ({D['ns_rate']} → {D['ns_target']}), payer and language, and where Developmental Pediatrics families were seen.",
      False, None, size=11.5, space_after=0),
], name='s10 left')
textbox(s, 7.1, 1.42, 5.75, 0.4, [P('Key dates', True, NAVY, size=15, space_after=0)], name='s10 kd')
miles = [
    ('Dec 2026', 'Board approval; program lead and steering group named'),
    ('Jan 29, 2027', 'Access dashboard live; billing reconciliation done'),
    ('Feb 1', f"Wave 1: {D['n_w1']} sessions in the {len(D['wave1'])} longest-wait clinics"),
    ('Feb 15', 'Neurology room decided; Dev. Peds partners agreed'),
    ('Mar 1', f"Wave 2: {D['n_w2']} sessions; waitlist auto-fill + reminders live"),
    ('Apr 1', 'BH eConsult live; Dev. Peds referrals redirected'),
    ('May 1', 'APPs start (100% schedule by July 1)'),
    ('Jul 1, 2027', 'Developmental Pediatrics closes; plan at full run-rate'),
    ('Aug 2027', 'FY27 results to the board; confirm FY28 funding'),
]
yy = 1.82
for d_, t_ in miles:
    textbox(s, 7.1, yy, 1.35, 0.34, [P(d_, True, TEAL, size=11.5, space_after=0)], name=f's10 m {d_}')
    textbox(s, 8.4, yy, 4.45, 0.34, [P(t_, False, None, size=11.5, space_after=0)], name=f's10 t {d_}')
    yy += 0.335
rect(s, 7.1, 4.92, 5.75, 2.0, NAVY)
textbox(s, 7.2, 4.95, 5.6, 1.95, [
    P('Decisions requested today', True, WHITE, size=13.5, space_after=3),
    P(f"1. Approve the {D['cost']} plan (12-month run-rate, within {D['budget']}).", False, WHITE, size=11.5, space_after=2),
    P(f"2. Carry the unspent FY27 balance ({D['unspent27']}) into FY28: only {D['spend27']} can be spent by June 30, 2027.",
      False, WHITE, size=11.5, space_after=2),
    P('3. Report like-for-like and fixed-mix measures beside the board measure.', False, WHITE, size=11.5, space_after=2),
    P(f"4. Agree by Feb 15, 2027 where {D['dp']} families will be seen.", False, WHITE, size=11.5, space_after=0),
], name='s10 decisions')

prs.save(OUT)
print('saved', OUT, 'slides', len(prs.slides))
for w in WARN:
    print(w)
print('warnings', len(WARN))
