"""Build board_memo.docx (2 pages) from display values, with a page-length estimate (Arial metrics, conservative)."""
import os
import sys

from docx import Document
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Pt, Inches, RGBColor
from PIL import ImageFont

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from display import D, SES2, SES1  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(ROOT, 'board_memo.docx')
NAVY = RGBColor(0x1F, 0x3A, 0x5F)
GREY = RGBColor(0x59, 0x59, 0x59)
ORANGE = RGBColor(0xC0, 0x6A, 0x1A)
BODY = 10.5
LM = RM = 0.7
TM = BM = 0.6
TEXT_W = (8.5 - LM - RM) * 72
PAGE_H = (11 - TM - BM) * 72

AR = '/System/Library/Fonts/Supplemental/Arial.ttf'
ARB = '/System/Library/Fonts/Supplemental/Arial Bold.ttf'
_fc = {}
HEIGHT = [0.0]


def tw(t, size, bold=False):
    k = (size, bold)
    if k not in _fc:
        _fc[k] = ImageFont.truetype(ARB if bold else AR, int(size * 20))
    return _fc[k].getlength(t) / 20


def nlines(text, size, width_pt, bold=False):
    n = 0
    for para in text.split('\n'):
        cur, k = '', 1
        for w in para.split(' '):
            t = (cur + ' ' + w).strip()
            if tw(t, size, bold) <= width_pt or not cur:
                cur = t
            else:
                k += 1
                cur = w
        n += k
    return n


doc = Document()
sec = doc.sections[0]
sec.page_width, sec.page_height = Inches(8.5), Inches(11)
sec.left_margin, sec.right_margin = Inches(LM), Inches(RM)
sec.top_margin, sec.bottom_margin = Inches(TM), Inches(BM)
st = doc.styles['Normal']
st.font.name = 'Calibri'
st.element.rPr.rFonts.set(qn('w:eastAsia'), 'Calibri')
st.font.size = Pt(BODY)
st.paragraph_format.space_after = Pt(3)
st.paragraph_format.space_before = Pt(0)
st.paragraph_format.line_spacing = 1.0
lb = doc.styles['List Bullet']
lb.font.size = Pt(BODY)
lb.paragraph_format.space_after = Pt(2)
lb.paragraph_format.line_spacing = 1.0


def para(runs, size=BODY, after=3, before=0, align=None, style=None, indent_pt=0):
    p = doc.add_paragraph(style=style)
    p.paragraph_format.space_after = Pt(after)
    p.paragraph_format.space_before = Pt(before)
    if align:
        p.alignment = align
    full = ''
    allbold = True
    for r in runs:
        if isinstance(r, str):
            r = (r, False)
        txt, bold = r[0], r[1]
        col = r[2] if len(r) > 2 else None
        run = p.add_run(txt)
        run.bold = bold
        run.font.size = Pt(size)
        if col is not None:
            run.font.color.rgb = col
        full += txt
        allbold = allbold and bold
    HEIGHT[0] += nlines(full, size, TEXT_W - indent_pt, bold=allbold) * size * 1.22 + after + before
    return p


def bullet(runs):
    return para(runs, style='List Bullet', after=2, indent_pt=18)


def heading(text):
    return para([(text, True, NAVY)], size=11.5, before=5, after=2)


def shade(cell, hexcolor):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement('w:shd')
    shd.set(qn('w:val'), 'clear')
    shd.set(qn('w:color'), 'auto')
    shd.set(qn('w:fill'), hexcolor)
    tcPr.append(shd)


def cell_margins(table, top=30, bottom=30, left=70, right=70):
    tblPr = table._tbl.tblPr
    mar = OxmlElement('w:tblCellMar')
    for k, v in (('top', top), ('bottom', bottom), ('left', left), ('right', right)):
        e = OxmlElement(f'w:{k}')
        e.set(qn('w:w'), str(v))
        e.set(qn('w:type'), 'dxa')
        mar.append(e)
    tblPr.append(mar)


# ---------------- header
para([('MEMORANDUM', True, NAVY)], size=16, after=4)
for lab, val in [('To:', 'Board of Directors, Riverbend Children\'s Hospital'),
                 ('From:', 'Operations Analyst, Ambulatory Clinics'),
                 ('Date:', 'December 4, 2026 (revised for the CFO update)'),
                 ('Re:', 'Why new-patient access fell, and the revised plan for the FY27 access budget')]:
    para([(f'{lab} ', True), (val, False)], after=0)
p = para([('MADE-UP DATA FOR A TEST. Attachments: board_deck.pptx, access_model.xlsx (all numbers and formulas), rollout_plan.docx, '
           'changes.md (what changed in this revision).', False, GREY)], size=8.5, after=4, before=2)
pPr = p._p.get_or_add_pPr()
bdr = OxmlElement('w:pBdr')
bottom = OxmlElement('w:bottom')
for k, v in (('w:val', 'single'), ('w:sz', '6'), ('w:space', '4'), ('w:color', '1F3A5F')):
    bottom.set(qn(k), v)
bdr.append(bottom)
pPr.append(bdr)

# ---------------- revision + bottom line
para([('What changed. ', True, ORANGE),
      (f"The CFO has cut the FY27 access budget by {D['cut_pct']}, to {D['budget']}, and {D['dp']} will close on July 1, 2027. "
       f"The analysis of why the measure fell is unchanged; the plan, targets and decisions below are revised.", False)], after=4)
para([('Bottom line. ', True, NAVY),
      (f"The board's access measure (the share of new-patient appointments scheduled within 14 days of the request) fell from "
       f"{D['fy25']} in FY25 to {D['fy26']} in FY26. Our clinics did not get slower: {D['impr']} of {D['n_clin']} improved and none got "
       f"significantly worse. The measure fell because new-patient demand moved toward specialty care, where only {D['sp26']} of "
       f"families are seen within 14 days. I recommend spending {D['cost']} of the reduced {D['budget']} on specialty capacity and a "
       f"waitlist tool, which the model projects will lift the measure to {D['proj']} at full run-rate (range {D['low']}–{D['high']}). "
       f"Judge that against {D['lfl']}, not {D['fy26']}: closing {D['dp']} lifts the measure by {D['closure_pts']} points without any "
       f"family being seen sooner.", False)], after=4)

# ---------------- 1
heading('1. What happened and why')
bullet([(f"New-patient requests were flat ({D['fy25_n']} in FY25, {D['fy26_n']} in FY26), but in July 2025 the mix changed in one step: "
         f"specialty and therapy rose by {D['sp_dn'].lstrip('+')} ({D['sp_dnp']}) to {D['sp_share26']} of requests, while primary care fell "
         f"by {D['pc_dn'].lstrip(chr(8722))} ({D['pc_dnp']}) and urgent care by {D['uc_dn'].lstrip(chr(8722))} ({D['uc_dnp']}).", False)])
bullet([(f"Within each segment access held or improved: primary care {D['pc25']} → {D['pc26']}, urgent care {D['uc25']} → "
         f"{D['uc26']}, specialty and therapy {D['sp25']} → {D['sp26']}. The headline is a weighted average, so moving volume into the "
         f"slowest segment pulls it down even when every segment improves (Simpson's paradox).", False)])
bullet([("Clinic by clinic: ", True),
        (f"had FY26 kept FY25's clinic mix, the measure would have been {D['at25mix']}. Clinic performance added {D['perf'].lstrip('+')} "
         f"points; the mix shift took away {D['mix_abs']}. In all, {D['impr_sig']} clinics improved significantly; the largest decline "
         f"({D['worst_name']}, {D['worst_pts']} points) is within chance. Staffing (budgeted FTE unchanged at {D['fte']}), payer mix and "
         f"the Behavioral Health intake change ({D['bh_pre']} before, {D['bh_post']} after) do not explain it.", False)])
bullet([("The real problem the shift exposed: ", True),
        (f"{D['long_sp']} specialty and therapy new patients waited more than 14 days in FY26 ({D['long_sp_share']} of all long waits), and "
         f"specialty demand grew {D['sp_dnp'].lstrip('+')} with no added provider FTE.", False)])

# ---------------- 2
heading('2. Where the data could mislead, and what I did')
bullet([("Closing the slowest clinic (new): ", True),
        (f"{D['dp']} sees only {D['dp_p']} of new patients within 14 days. Taking its {D['dp_n']} FY26 appointments out of the measure "
         f"lifts FY26 from {D['fy26']} to {D['lfl']}. That is not better access, so the plan is judged like-for-like, and the rollout "
         f"plan tracks where its families go (about {D['dp_queue']} are waiting for a first visit at any time).", False)])
bullet([("Renamed clinic and look-alike rows: ", True),
        (f"Eastgate Pediatrics appears under two IDs after its November 2025 rename (unmerged, a false {D['eg_unmerged_drop']} collapse); "
         f"merged, it improved from {D['eg_p25']} to {D['eg_p26']}. {D['dups']} rows match apart from the ID, about what chance predicts "
         f"with no patient ID ({D['dups_chance']}), so I kept them; deleting them would cut FY26 to {D['dedup26']}.", False)])
bullet([("Wrong date and the survey: ", True),
        (f"grouping by appointment date overstates the decline ({D['apptfy_drop']} points). The survey's most negative clinics (urgent "
         f"care) have the best access (correlation {D['survey_r']}), so I used it only for language access.", False)])
bullet([("Room rule and data quality: ", True),
        (f"Neurology passes the APP room rule on its FY26 average ({D['neuro_u']}) but ran at {D['neuro_u_h2']} in Jan–Jun 2026, so "
         f"its APP is conditional. {D['future_completed']} future-dated visits are marked completed, and all eight primary and urgent care "
         f"sites fell in the same month, so I will reconcile FY26 volumes with billing by January 29, 2027.", False)])

# ---------------- 3
heading(f"3. Recommendation: {D['cost']} a year, within the reduced {D['budget']}")
rows = [
    ('Option', 'Where', 'Annual cost', 'Families moved*'),
    ('Waitlist auto-fill + text reminders', 'All clinics; English and Spanish', D['cost_wl'], D['mv_wl']),
    (f"{D['n_apps']} advanced practice providers", 'Neurology**, Gastroenterology, Dermatology', D['cost_apps'], D['mv_app']),
    (f"{D['n_ses']} evening/weekend sessions a week",
     f"2 each: {', '.join(SES2)}; 1 each: {', '.join(SES1)}", D['cost_ses'], D['mv_ses']),
    ('eConsult', f"Behavioral Health ({D['diverted']} referrals answered without a visit)", D['cost_ec'], D['mv_ec']),
    ('Central scheduling team', 'Not funded this year', '$0', '–'),
    (D['dp'], 'Closes July 1, 2027: no new capacity', '$0', '–'),
    ('Total', f"{D['unalloc']} of the reduced budget left unallocated", D['cost'], D['moved']),
]
widths = [1.75, 3.45, 0.95, 0.95]
tbl = doc.add_table(rows=len(rows), cols=4)
tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
tbl.style = 'Table Grid'
cell_margins(tbl)
th = 0
for i, row in enumerate(rows):
    mx = 1
    for j, txt in enumerate(row):
        c = tbl.cell(i, j)
        c.width = Inches(widths[j])
        c.text = ''
        pp = c.paragraphs[0]
        pp.paragraph_format.space_after = Pt(0)
        r = pp.add_run(txt)
        r.font.size = Pt(9.5)
        r.bold = (i == 0 or i == len(rows) - 1 or j == 0)
        if i == 0:
            r.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)
            shade(c, '1F3A5F')
        elif i == len(rows) - 1:
            shade(c, 'E8F1F5')
        if j >= 2:
            pp.alignment = WD_ALIGN_PARAGRAPH.RIGHT
        mx = max(mx, nlines(txt, 9.5, (widths[j] - 0.12) * 72, bold=r.bold))
    th += mx * 9.5 * 1.22 + 4
HEIGHT[0] += th + 4
para([(f"* Families moved from a wait of more than 14 days to 14 days or less, per year.  ** Only if a free exam room is confirmed by "
       f"Feb 15, 2027; otherwise a second Neurology session plus a Neurology eConsult ({D['fb_cost']}; projected {D['fb']}).", False, GREY)],
     size=8.5, after=3, before=2)
para([("Why this mix. ", True),
      (f"An APP moves a family inside 14 days for about {D['c_app']}, the waitlist tool for {D['c_wl']}, a session for {D['c_ses']}, an "
       f"eConsult for {D['c_ec']} and central scheduling for {D['c_cs']}. APPs go only where rooms are under 90% used and nurse "
       f"practitioners or physician assistants deliver the care. Behavioral Health and Genetics have full rooms, so they get sessions. "
       f"The cut removed the sessions with the shortest waits first: compared with the first version ({D['v1_n_ses']} sessions), "
       f"Otolaryngology and {D['dp']} lose two each and Allergy, Cardiology, Audiology and Dental one each. The uncut "
       f"{D['budget_orig']} would have reached {D['orig']}, so the cut costs about {D['cut_cost_pts']} points. The best plan with "
       f"central scheduling reaches {D['cs_alt']}, and {D['ah_n']} APPs with no sessions {D['ah']}.", False)], after=3)

# ---------------- 4
heading('4. Expected impact, risks and how we will measure it')
bullet([(f"On FY26 demand of the 39 clinics that stay open, the measure rises from {D['lfl']} to {D['proj']} ({D['gain']} points; "
         f"{D['gain_reported']} against the {D['fy26']} reported, of which {D['closure_pts']} comes from the closure), and specialty and "
         f"therapy from {D['sp26_lfl']} to {D['sp_after']}. If only half the new slots reach families who would otherwise wait, "
         f"{D['low']}; if all do, {D['high']}.", False)])
bullet([(f"Closure risk: if half of {D['dp']}' referrals ({D['redirect_n']} a year) come to our own clinics instead of outside "
         f"providers, with no added capacity, the projection falls to {D['redirect']}.", False)])
bullet([(f"Timing: all options live by July 1, 2027. Quarterly targets: {D['g'][0]} (Jan–Mar 2027) and {D['g'][1]} (Apr–Jun "
         f"2027), then {D['g'][3]}–{D['g'][5]} through FY28. FY27 projects to {D['fy27p']}, FY28 to {D['fy28p']}. Each quarter I "
         f"will report the like-for-like and fixed-mix measures beside the board measure.", False)])

# ---------------- 5
heading('5. Decisions requested')
para([("1. ", True), (f"Approve the {D['cost']} plan.  ", False),
      ("2. ", True), (f"Carry the unspent FY27 balance ({D['unspent27']}) into FY28; only {D['spend27']} can be spent by June 30, 2027.  ",
                      False),
      ("3. ", True), ("Report like-for-like and fixed-mix measures beside the board measure.  ", False),
      ("4. ", True), (f"Agree by February 15, 2027 where {D['dp']}' families will be seen, including its {D['dp_ret']} return visits a "
                      f"year.", False)], after=0)

doc.save(OUT)
pages = HEIGHT[0] / PAGE_H
print('saved', OUT, f'estimated height {HEIGHT[0]:.0f}pt = {pages:.2f} pages (Arial metrics; Calibri is ~8% narrower)')
