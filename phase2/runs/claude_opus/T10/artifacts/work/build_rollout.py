"""Build rollout_plan.docx: who does what, by when, and how we will measure it. All numbers from display/facts."""
import os
import sys

from docx import Document
from docx.enum.section import WD_ORIENT
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Pt, Inches, RGBColor

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from display import D, F, NM, SES2, SES1  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(ROOT, 'rollout_plan.docx')
NAVY = RGBColor(0x1F, 0x3A, 0x5F)
TEAL = RGBColor(0x2A, 0x7F, 0x8E)
GREY = RGBColor(0x59, 0x59, 0x59)
ORANGE = RGBColor(0xC0, 0x6A, 0x1A)

doc = Document()
sec = doc.sections[0]
sec.orientation = WD_ORIENT.LANDSCAPE
sec.page_width, sec.page_height = Inches(11), Inches(8.5)
for side in ('left_margin', 'right_margin'):
    setattr(sec, side, Inches(0.6))
sec.top_margin = sec.bottom_margin = Inches(0.6)
st = doc.styles['Normal']
st.font.name = 'Calibri'
st.element.rPr.rFonts.set(qn('w:eastAsia'), 'Calibri')
st.font.size = Pt(10)
st.paragraph_format.space_after = Pt(3)
st.paragraph_format.line_spacing = 1.0

# footer with page numbers
fp = sec.footer.paragraphs[0]
fp.alignment = WD_ALIGN_PARAGRAPH.RIGHT
r = fp.add_run('Rollout plan, FY27 new-patient access plan  |  MADE-UP DATA FOR A TEST  |  page ')
r.font.size = Pt(8)
r.font.color.rgb = GREY
for t in ('begin', None, 'end'):
    if t is None:
        instr = OxmlElement('w:instrText')
        instr.set(qn('xml:space'), 'preserve')
        instr.text = 'PAGE'
        run = fp.add_run()
        run.font.size = Pt(8)
        run._r.append(instr)
    else:
        fc = OxmlElement('w:fldChar')
        fc.set(qn('w:fldCharType'), t)
        run = fp.add_run()
        run.font.size = Pt(8)
        run._r.append(fc)


def para(runs, size=10, after=3, before=0, style=None):
    p = doc.add_paragraph(style=style)
    p.paragraph_format.space_after = Pt(after)
    p.paragraph_format.space_before = Pt(before)
    for rr in runs:
        if isinstance(rr, str):
            rr = (rr, False)
        run = p.add_run(rr[0])
        run.bold = rr[1]
        run.font.size = Pt(size)
        if len(rr) > 2 and rr[2] is not None:
            run.font.color.rgb = rr[2]
    return p


def heading(text, size=13):
    return para([(text, True, NAVY)], size=size, before=8, after=3)


def bullet(runs):
    p = para(runs, style='List Bullet', after=2)
    return p


def shade(cell, hexcolor):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement('w:shd')
    shd.set(qn('w:val'), 'clear')
    shd.set(qn('w:color'), 'auto')
    shd.set(qn('w:fill'), hexcolor)
    tcPr.append(shd)


def repeat_header(row):
    trPr = row._tr.get_or_add_trPr()
    e = OxmlElement('w:tblHeader')
    e.set(qn('w:val'), 'true')
    trPr.append(e)


def no_split(row):
    trPr = row._tr.get_or_add_trPr()
    e = OxmlElement('w:cantSplit')
    e.set(qn('w:val'), 'true')
    trPr.append(e)


def table(headers, rows, widths, size=9, bold_first=True, group_col=None):
    t = doc.add_table(rows=1 + len(rows), cols=len(headers))
    t.style = 'Table Grid'
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    tblPr = t._tbl.tblPr
    mar = OxmlElement('w:tblCellMar')
    for k, v in (('top', 25), ('bottom', 25), ('left', 60), ('right', 60)):
        e = OxmlElement(f'w:{k}')
        e.set(qn('w:w'), str(v))
        e.set(qn('w:type'), 'dxa')
        mar.append(e)
    tblPr.append(mar)
    for j, h in enumerate(headers):
        c = t.cell(0, j)
        c.width = Inches(widths[j])
        c.text = ''
        run = c.paragraphs[0].add_run(h)
        run.bold = True
        run.font.size = Pt(size)
        run.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)
        shade(c, '1F3A5F')
        c.paragraphs[0].paragraph_format.space_after = Pt(0)
    repeat_header(t.rows[0])
    for i, row in enumerate(rows):
        for j, txt in enumerate(row):
            c = t.cell(i + 1, j)
            c.width = Inches(widths[j])
            c.text = ''
            pp = c.paragraphs[0]
            pp.paragraph_format.space_after = Pt(0)
            run = pp.add_run(str(txt))
            run.font.size = Pt(size)
            run.bold = bold_first and j == 0
            if group_col is not None and row[group_col] and i % 2 == 1:
                pass
            if i % 2 == 1:
                shade(c, 'F2F2F2')
        no_split(t.rows[i + 1])
    return t


# ======================================================================================
para([('Rollout plan: FY27 new-patient access plan (revised)', True, NAVY)], size=18, after=2)
para([(f"Riverbend Children's Hospital ambulatory clinics  |  Prepared December 4, 2026 by the Operations Analyst, Ambulatory; revised for the "
       f"CFO update  |  Companion to board_memo.docx, board_deck.pptx, access_model.xlsx (Scn_Recommended, Glide_Path, Spend) and "
       f"changes.md.", False, GREY)], size=9, after=4)
para([('CFO update reflected here: ', True, ORANGE),
      (f"the FY27 access budget is cut {D['cut_pct']} to {D['budget']}, and {D['dp']} closes on July 1, 2027. The plan was re-optimised "
       f"within the reduced budget with nothing invested in the closing clinic, and a closure-transition workstream was added (section 3).",
       False)], after=6)

heading('1. What we are rolling out, and the target')
para([(f"Plan ({D['cost']} a year, 12-month run-rate, within {D['budget']}): ", True),
      (f"waitlist auto-fill + text reminders in all clinics ({D['cost_wl']}); {D['n_apps']} advanced practice providers in Neurology, "
       f"Gastroenterology and Dermatology ({D['cost_apps']}); {D['n_ses']} evening/weekend sessions a week in {D['n_ses_clin']} clinics "
       f"({D['cost_ses']}); a Behavioral Health eConsult ({D['cost_ec']}). The central scheduling team is not funded this year, and "
       f"nothing is invested in {D['dp']}.", False)])
para([("Target: ", True),
      (f"on the clinics that stay open, the board measure (share of new-patient appointments scheduled within 14 days of the request) "
       f"rises from {D['lfl']} (FY26, like-for-like) to {D['proj']} at full run-rate, with every option live by July 1, 2027: "
       f"{D['moved']} more families a year seen within 14 days. FY27 (a partial year, still including {D['dp']}) projects to "
       f"{D['fy27p']}; FY28, the first full year, to {D['fy28p']}. Planning range: {D['low']} to {D['high']}. Do not compare FY28 with "
       f"the {D['fy26']} reported for FY26: the closure alone adds {D['closure_pts']} points.", False)])
para([("Sessions by clinic: ", True),
      (f"2 a week in {', '.join(SES2)}; 1 a week in {', '.join(SES1)}. Wave 1 (from Feb 1, 2027): the {len(D['wave1'])} clinics with "
       f"median waits of 39 days or more ({', '.join(D['wave1'])}; {D['n_w1']} sessions). Wave 2 (from Mar 1, 2027): the other "
       f"{len(D['wave2'])} clinics ({D['n_w2']} sessions).", False)])

heading('2. Who is accountable')
roles = [
    ('Chief Operating Officer', 'Executive sponsor', 'Removes barriers; chairs the monthly steering review; signs off on reallocations.'),
    ('VP, Ambulatory Services', 'Accountable executive', 'Owns the target and the budget; decides the Neurology fallback; owns the closure transition; reports to the board.'),
    ('Director, Ambulatory Access & Scheduling', 'Program lead', 'Runs the workplan; owns the waitlist tool, session scheduling, the backlog sweep and referral redirection.'),
    ('Operations Analyst, Ambulatory', 'Measurement lead', 'Builds and runs the access dashboard; owns the data rules, like-for-like baseline, targets and model re-runs.'),
    ('Medical director + practice manager of each funded clinic', f"Clinic leads ({D['n_funded']} clinics)", 'Staff sessions, build templates, hire and onboard APPs, hit clinic targets.'),
    (f"{D['dp']} medical director + practice manager", 'Closure transition', 'Waiting-list and established-patient handoffs, family letters, records; last visits by June 30, 2027.'),
    ('Ambulatory Finance Partner', 'Finance', 'Cost centers, spend tracking against the reduced budget, FY27 carry-forward request, FY28 budget.'),
    ('Talent Acquisition Manager; Medical Staff Office', 'Hiring and credentialing', 'APP postings, offers, credentialing and privileging by Apr 23, 2027.'),
    ('IT Applications (EHR) Manager', 'Systems', 'Waitlist and texting integration, eConsult order, preferred-language field, closed-clinic booking block.'),
    ('Patient Experience & Language Services Manager', 'Language access', 'Spanish (and other top-language) texts and closure letters; interpreter-supported scheduling.'),
    ('Compliance & Privacy Officer', 'Compliance', 'Texting consent and privacy review before go-live; records transfer for the closing clinic.'),
    ('Facilities & Space Planning Manager', 'Rooms', 'Confirms an exam room for each APP (Neurology by Feb 15, 2027); plans use of the rooms freed on July 1, 2027.'),
    ('Behavioral Health Clinical Director; Primary Care Medical Director', 'eConsult', 'BH response protocol; trains and enrols referring primary care clinicians.'),
]
table(['Role', 'Part', 'Accountable for'], roles, [3.2, 1.9, 4.7])

heading('3. Workplan: who does what, by when')
work = [
    ('Governance', 'Name the program lead; set a fortnightly working group and monthly steering review', 'VP, Ambulatory Services', 'Dec 7, 2026', 'Dec 18, 2026', 'Charter signed; meetings booked through Aug 2028'),
    ('Governance', 'Open cost centers against the reduced budget; set up spend tracking; submit the FY27-to-FY28 carry-forward request', 'Ambulatory Finance Partner', 'Dec 7, 2026', 'Jan 15, 2027', f"Request for {D['unspent27']} submitted"),
    ('Measurement', 'Build the access dashboard (board measure, like-for-like and fixed-mix measures, segments, clinics, backlog, no-shows, payer)', 'Operations Analyst', 'Dec 7, 2026', 'Jan 29, 2027', f"FY26 reproduced exactly ({D['fy26']} reported; {D['lfl']} like-for-like)"),
    ('Measurement', 'Reconcile FY26 primary and urgent care volumes with billing (test the July 2025 step)', 'Operations Analyst + revenue-cycle analyst', 'Dec 7, 2026', 'Jan 29, 2027', 'Variance explained; if a feed gap, FY26 restated and model re-run'),
    ('Measurement', 'Add preferred language to the scheduling extract', 'IT Applications Manager', 'Jan 4, 2027', 'Mar 31, 2027', 'Language recorded on at least 95% of new referrals'),
    ('Closure', f"Agree receiving providers and referral routing for {D['dp']} (outside partners or our own clinics)", f"VP, Ambulatory Services + {D['dp']} medical director", 'Dec 14, 2026', 'Feb 15, 2027', 'Written agreements; if our own clinics will take referrals, model re-run and capacity added before July 1'),
    ('Closure', f"Redirect new {D['dp']} referrals to the receiving providers and stop booking past June 30, 2027", 'Director, Access & Scheduling + IT Applications', 'Apr 1, 2027', 'Apr 1, 2027', 'No appointment booked after June 30; every new referral routed'),
    ('Closure', f"Hand off every waiting family (about {D['dp_queue']} at any time) and established patient ({D['dp_ret']} return visits a year), with letters in English and Spanish", f"{D['dp']} practice manager + Language Services", 'Mar 1, 2027', 'Jun 30, 2027', 'Each family has a confirmed appointment or accepted referral elsewhere; records sent'),
    ('Closure', 'Plan the use of the three exam rooms freed on July 1, 2027 (for example, capacity for Behavioral Health, whose rooms are full)', 'Facilities & Space Planning + VP, Ambulatory Services', 'Apr 1, 2027', 'Jun 30, 2027', 'Option costed for the August 2027 review'),
    ('APPs', 'Validate exam-room availability against scheduling templates (Neurology, GI, Dermatology)', 'Facilities & Space Planning + practice managers', 'Dec 14, 2026', 'Feb 15, 2027', 'Room confirmed per APP; Neurology go/fallback decided'),
    ('APPs', 'Post three APP positions', 'Talent Acquisition Manager', 'Jan 4, 2027', 'Jan 8, 2027', 'Postings live'),
    ('APPs', 'Interview and make offers', 'Clinic medical directors', 'Jan 11, 2027', 'Feb 26, 2027', 'Three offers accepted (Neurology contingent on room)'),
    ('APPs', 'Credentialing and privileging', 'Medical Staff Office', 'Mar 1, 2027', 'Apr 23, 2027', 'Privileges granted'),
    ('APPs', f"Build new-patient APP templates ({D['app_month']} new-patient slots a month at full template)", 'Practice managers', 'Mar 15, 2027', 'Apr 23, 2027', 'Templates open for booking 4 weeks ahead'),
    ('APPs', 'APPs start at 50% of template in May, 75% in June, 100% from July 1', 'Clinic medical directors', 'May 1, 2027', 'Jul 1, 2027', 'Full template from Jul 1, 2027'),
    ('Sessions', f"Wave 1: staff and template {D['n_w1']} sessions (MA, front desk, security coverage)", 'Practice managers + nursing/clinical operations', 'Dec 14, 2026', 'Feb 1, 2027', 'First wave-1 sessions held the week of Feb 1'),
    ('Sessions', f"Wave 2: staff and template {D['n_w2']} sessions", 'Practice managers + nursing/clinical operations', 'Jan 11, 2027', 'Mar 1, 2027', f"All {D['n_ses']} sessions running from Mar 1, 2027"),
    ('Sessions', 'Backlog sweep: offer new session slots first to families already waiting more than 14 days', 'Director, Access & Scheduling', 'Feb 1, 2027', 'Apr 30, 2027', 'Every family waiting > 14 days in funded clinics offered an earlier slot'),
    ('Waitlist', 'Sign the vendor contract with performance terms (40% refill, 15% fewer no-shows, multilingual texts)', 'Director, Access & Scheduling + procurement', 'Dec 14, 2026', 'Jan 15, 2027', 'Contract signed with remedies if terms are missed'),
    ('Waitlist', 'Texting consent and privacy review', 'Compliance & Privacy Officer', 'Jan 4, 2027', 'Feb 12, 2027', 'Consent language approved'),
    ('Waitlist', 'EHR integration, testing, and Spanish text templates', 'IT Applications Manager + Language Services', 'Jan 18, 2027', 'Feb 26, 2027', 'Test refills and reminders pass in English and Spanish'),
    ('Waitlist', 'Go live in all clinics', 'Director, Access & Scheduling', 'Mar 1, 2027', 'Mar 1, 2027', 'Live in all clinics'),
    ('eConsult', 'Build the BH eConsult order and response protocol (answer within 3 business days)', 'BH Clinical Director + IT Applications', 'Jan 18, 2027', 'Mar 19, 2027', 'Order live in test; protocol approved'),
    ('eConsult', 'Train and enrol referring primary care clinicians', 'Primary Care Medical Director', 'Mar 1, 2027', 'Mar 31, 2027', 'All five primary care sites trained'),
    ('eConsult', 'Go live', 'BH Clinical Director', 'Apr 1, 2027', 'Apr 1, 2027', f"About {D['ec_month']} BH referrals a month answered by eConsult"),
    ('Reporting', 'Monthly dashboard to the steering review', 'Operations Analyst', 'Feb 2027', 'Monthly', 'Pack sent 10 working days after month end'),
    ('Reporting', 'Quarterly board report (within 45 days of quarter end; prior quarter restated for late bookings)', 'VP, Ambulatory Services', 'May 15, 2027', 'Quarterly', 'Results vs. the targets in section 4'),
    ('Decision', 'FY28 funding decision using FY27 Q4 results; decide on the freed-room option', 'COO + VP, Ambulatory + Finance', 'Aug 2027', 'Aug 14, 2027', 'FY28 budget confirmed or plan reallocated'),
    ('Decision', 'Revisit central scheduling using clinic-cancellation trends', 'Director, Access & Scheduling', 'Oct 2027', 'Dec 17, 2027', 'Recommendation for FY29 budget'),
]
table(['Workstream', 'Action', 'Owner', 'Start', 'Due', 'Done when'], work, [0.95, 3.3, 1.85, 0.9, 0.9, 1.9], size=8.5)

heading('4. How we will measure it')
para([("Board measure targets by quarter of request ", True),
      ("(same-quarter FY26 shown because Oct-Dec runs lower every year; targets assume FY26 demand; FY27 Jul-Dec is assumed to equal "
       f"FY26; FY27 quarters still include {D['dp']}, FY28 quarters cover the 39 clinics that stay open):", False)])
qrows = []
labels = ['FY27 Q3 (Jan-Mar 2027)', 'FY27 Q4 (Apr-Jun 2027)', 'FY28 Q1 (Jul-Sep 2027)', 'FY28 Q2 (Oct-Dec 2027)', 'FY28 Q3 (Jan-Mar 2028)',
          'FY28 Q4 (Apr-Jun 2028)']
due = ['May 15, 2027', 'Aug 14, 2027', 'Nov 15, 2027', 'Feb 14, 2028', 'May 15, 2028', 'Aug 14, 2028']
live = ['Sessions (part), waitlist from Mar 1', 'All sessions, waitlist, eConsult from Apr 1, APPs from May 1 (ramping)',
        'Everything at full run-rate; Dev. Pediatrics closed', 'Everything at full run-rate', 'Everything at full run-rate',
        'Everything at full run-rate']
basis = ['all 40 clinics', 'all 40 clinics', '39 open clinics', '39 open clinics', '39 open clinics', '39 open clinics']
for i in range(6):
    qrows.append((labels[i], f"{D['gb'][i]} ({basis[i]})", D['g'][i], live[i], due[i]))
qrows.append(('FY27 full year (Jul 2026-Jun 2027)', D['fy26'] + ' (FY26, all 40 clinics)', D['fy27p'], 'Partial year: plan live from February',
              'Aug 14, 2027'))
qrows.append(('FY28 full year (Jul 2027-Jun 2028)', D['lfl'] + ' (FY26, 39 open clinics)', D['fy28p'], 'First full year at run-rate',
              'Aug 14, 2028'))
table(['Period (by request date)', 'Same period FY26', 'Target', 'What is live', 'Reported to board by'], qrows, [2.3, 2.1, 0.8, 3.2, 1.4])
para([], after=2)
kpis = [
    ('Board measure (headline)', 'Scheduled new-patient appointments with appointment date minus request date <= 14 days, divided by all scheduled new-patient appointments (any status), by request-date quarter/FY',
     f"{D['fy26']} reported; {D['lfl']} like-for-like", f"See quarterly targets; {D['proj']} at full run-rate", 'Monthly / quarterly', 'Operations Analyst'),
    ('Fixed-mix measure', 'Same, with each open clinic weighted by its FY26 share of new-patient appointments, so mix shifts and closures cannot move it',
     D['lfl'], 'Same as the board measure while the mix is stable', 'Monthly', 'Operations Analyst'),
    ('Specialty & therapy measure', 'Board measure for open specialty and therapy clinics', D['sp26_lfl'], f"{D['sp_after']} at full run-rate", 'Monthly', 'Operations Analyst'),
    ('Primary and urgent care measures (guardrail)', 'Board measure for each segment', f"{D['pc26']} / {D['uc26']}", 'No fall of more than 2 points', 'Monthly', 'Operations Analyst'),
    ('Families waiting > 14 days, funded clinics', f"Count of new-patient appointments over 14 days in the {D['n_funded']} funded clinics (12-month total)",
     D['funded_long'], f"{D['funded_long_after']} a year (includes BH referrals answered by eConsult)", 'Monthly', 'Clinic leads'),
    (f"{D['dp']} transition", 'Waiting families and established patients with a confirmed appointment or accepted referral elsewhere',
     f"About {D['dp_queue']} waiting; {D['dp_ret']} return visits a year", '100% by June 30, 2027; none lost to follow-up', 'Weekly from Mar 2027', f"{D['dp']} practice manager"),
    ('APP productivity', 'New-patient visits per APP per month', '-', f"{D['app_may']} in May, {D['app_jun']} in June, {D['app_month']} from July 2027", 'Monthly', 'Clinic medical directors'),
    ('Session fill', 'New-patient slots offered and booked per session per month', '-', f"About {D['ses_month']} offered; at least 90% booked", 'Monthly', 'Practice managers'),
    ('Waitlist refill', 'Share of patient-cancelled new-patient slots refilled within 48 hours', '-', 'At least 40%', 'Monthly', 'Director, Access & Scheduling'),
    ('New-patient no-show rate', 'No-shows / scheduled new-patient appointments (open clinics)', D['ns_rate'], f"{D['ns_target']} (15% lower)", 'Monthly', 'Director, Access & Scheduling'),
    ('BH eConsults', 'BH referrals answered by eConsult; response time', '-', f"About {D['ec_month']} a month (12% of referrals); within 3 business days", 'Monthly', 'BH Clinical Director'),
    ('Equity', 'Board measure by payer, and by preferred language once captured', f"{D['pay_com']} commercial / {D['pay_med']} Medicaid / {D['pay_self']} self-pay",
     'Groups within 2 points; reminders in the family\'s language', 'Quarterly', 'Language Services + Analyst'),
    ('Other guardrails', 'Return-visit waits; clinic-cancellation rate; room use in APP clinics; session staffing overtime', f"Clinic cancellations {D['cc_rate']}",
     'Return waits no worse than FY26; clinic cancellations no higher', 'Monthly', 'Program lead'),
]
table(['Measure', 'Definition', 'FY26 baseline', 'Target', 'Frequency', 'Owner'], kpis, [1.75, 3.0, 1.45, 1.95, 0.85, 0.85], size=8.5)

heading('5. Review triggers and fallbacks')
trig = [
    ('No confirmed Neurology exam room by Feb 15, 2027', f"Switch to the fallback: a second Neurology session plus a Neurology eConsult ({D['fb_cost']}; projected {D['fb']})", 'VP, Ambulatory Services'),
    (f"Receiving providers for {D['dp']} not agreed by Feb 15, 2027", 'Escalate to the COO; no family is discharged without a confirmed next appointment', 'VP, Ambulatory Services'),
    (f"Some {D['dp']} referrals will come to our own clinics", f"Re-run the model and add capacity in the receiving clinics: if half ({D['redirect_n']} a year) arrive with no added capacity, the projection falls to {D['redirect']}", 'Operations Analyst + program lead'),
    ('A quarter more than 3 points below target', 'Clinic-level root cause within 30 days; move sessions from clinics at or above 80% to those with the largest backlogs', 'Program lead'),
    ('A session less than 80% booked for two months', 'Move it to the next clinic with long waits (Otolaryngology, then Cardiology)', 'Program lead'),
    ('An APP below 75% of template by August 2027', 'Review referral routing and template; consider a session instead', 'Clinic medical director'),
    ('Waitlist refill under 30% or no-shows down less than 10% after three months', 'Vendor remediation under the contract', 'Director, Access & Scheduling'),
    ('Specialty share of new-patient requests moves more than 3 points from FY26', 'Re-run the model and restate targets; judge performance on the fixed-mix measure', 'Operations Analyst'),
    ('Billing reconciliation finds missing primary or urgent care visits', 'Restate the FY26 baseline and targets before the next board report', 'Operations Analyst'),
    ('A payer or language group more than 2 points behind', 'Targeted outreach and interpreter-supported scheduling', 'Language Services Manager'),
]
table(['Trigger', 'Action', 'Owner'], trig, [3.4, 4.8, 1.6])

heading('6. Data rules for the access dashboard (so the data cannot mislead us again)')
rules = [
    'Count every scheduled new-patient appointment, whatever its status, by the fiscal year (July-June) of its request date; "within 14 days" means appointment date minus request date is 14 days or less.',
    f"Compare like with like across the closure: report FY28 against the FY26 baseline of the clinics that stay open ({D['lfl']}), not the {D['fy26']} reported, which includes {D['dp']}.",
    'Keep a clinic crosswalk for renames: Eastgate Pediatrics (C27) and Eastgate Children\'s Health (C41) are one clinic.',
    'Do not delete rows that match on every field except the appointment ID: with no patient ID, identical-looking appointments are expected by chance.',
    'Always show the fixed-mix measure and the segment results beside the headline, so a shift in mix (or a closure) is not read as a change in performance.',
    'Do not rely on status for future-dated appointments (some are marked completed); report these to the EHR team.',
    'Report a quarter 45 days after it ends and restate the prior quarter once late bookings arrive. The measure cannot see families not yet scheduled, or families sent elsewhere, so also track the referral queue and the closure handoffs.',
]
for rr in rules:
    bullet([(rr, False)])

heading('7. Spend timing')
para([(f"Options are priced per year. Starting in February means FY27 spend of {D['spend27']}; keeping everything running all of FY28 costs "
       f"the full {D['spend_ann']} run-rate, within the reduced {D['budget']}. We are asking the board to carry the unspent FY27 balance "
       f"({D['unspent27']}) into FY28.", False)])
sp = []
for s_ in F['spend']:
    gl = {'2027-03-01': 'Mar 1, 2027', '2027-04-01': 'Apr 1, 2027', '2027-02-01': 'Feb 1, 2027', '2027-05-01': 'May 1, 2027'}[s_['golive']]
    sp.append((s_['item'], str(s_['units']), f"${s_['annual']:,.0f}", gl, str(s_['m27']), f"${s_['fy27']:,.0f}"))
sp.append(('Total', '', D['spend_ann'], '', '', D['spend27']))
table(['Item', 'Units', 'Annual run-rate', 'Go-live', 'Months in FY27', 'FY27 spend'], sp, [3.6, 0.7, 1.4, 1.3, 1.2, 1.4])

heading('8. Risks and mitigations')
risks = [
    (f"{D['dp']} families are lost between providers", 'Named handoff for every waiting family and established patient; weekly tracking from March; letters in English and Spanish', f"{D['dp']} practice manager"),
    (f"{D['dp']} referrals land on our Behavioral Health or Neurology clinics", f"Agree routing by Feb 15, 2027; re-run the model and add capacity before July 1 (50% redirected with no capacity: {D['redirect']})", 'VP, Ambulatory Services'),
    ('APP hiring slips past May 1, 2027', 'Post in January; use locum coverage or an extra session as a bridge', 'Talent Acquisition + clinic medical directors'),
    ('Not enough staff for evening/weekend sessions', 'At most 2 per clinic; rotate across the team; per-diem cover within the session budget', 'Practice managers'),
    ('New slots first clear families already waiting, so the measure lags', 'Backlog sweep Feb-Apr 2027; targets already assume a lag', 'Director, Access & Scheduling'),
    ('Demand shifts again', 'Fixed-mix measure; re-run the model when the specialty share moves more than 3 points', 'Operations Analyst'),
    ('The July 2025 drop was partly a data-feed problem', 'Billing reconciliation by Jan 29, 2027; restate if needed', 'Operations Analyst'),
    ('Families who do not read English miss texts and offers', 'Spanish templates before go-live; capture preferred language; interpreter-supported calls', 'Language Services Manager'),
    ('Rooms are tighter than the utilization file shows', 'Validate against templates before hiring; Neurology fallback ready', 'Facilities & Space Planning'),
    ('FY27 money lapses on June 30, 2027', 'Carry-forward request by Jan 15, 2027; FY28 budget decision in August 2027', 'Ambulatory Finance Partner'),
]
table(['Risk', 'Mitigation', 'Owner'], risks, [3.2, 4.6, 2.0])

doc.save(OUT)
print('saved', OUT)
