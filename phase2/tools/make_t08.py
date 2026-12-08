"""Test 8 (Level 4, Legal): Contract stack review.

A made-up ~250-page vendor contract set for a patient-engagement cloud platform: MSA (with Exhibit B pricing),
BAA, SOW #1 (with SLA appendix), Data Agreement, Security Exhibit (Exhibit C) and three amendments. 18 planted
issues, 5 visible only across documents. Amendment 3 quietly overrides the BAA's breach-notice deadline and puts
itself above the BAA in the order of precedence; the curveball has the vendor's lawyer deny that.
"""
import os, random
import docx
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, PageBreak, Table, TableStyle
from reportlab.lib import colors
from common import fresh, write, dump, prompt_files, HOSPITAL, BANNER

T = 'T08'
R = random.Random('phase2-T08')
V, C = 'Lumina Health Cloud, Inc.', HOSPITAL
SS = getSampleStyleSheet()
H1 = ParagraphStyle('h1', parent=SS['Heading1'], fontSize=14, spaceBefore=12, spaceAfter=6)
H2 = ParagraphStyle('h2', parent=SS['Heading2'], fontSize=11.5, spaceBefore=8, spaceAfter=4)
B = ParagraphStyle('b', parent=SS['BodyText'], fontSize=10.5, leading=14.5, spaceAfter=6, alignment=4)

BOILER = [
 'Each party shall perform its obligations under this {doc} in a diligent, professional and workmanlike manner, consistent with generally accepted industry standards for similar services.',
 'Neither party shall be deemed to have waived any right under this {doc} unless the waiver is in writing and signed by an authorized representative of the waiving party.',
 'The headings in this {doc} are for convenience only and do not affect its interpretation. The words "including" and "include" mean "including without limitation."',
 'Each party represents that it has full power and authority to enter into and perform this {doc}, and that the person signing on its behalf has been duly authorized to do so.',
 'All notices under this {doc} shall be in writing and delivered by hand, by nationally recognized overnight courier, or by email with confirmation of receipt, to the addresses set out in the Order Form.',
 'If any provision of this {doc} is held invalid or unenforceable, the remaining provisions shall remain in full force and effect, and the invalid provision shall be replaced by a valid provision that most closely reflects the parties\' intent.',
 'Neither party may assign this {doc} without the prior written consent of the other party, except to a successor in a merger, acquisition or sale of all or substantially all of its assets, upon written notice.',
 'Nothing in this {doc} creates a partnership, joint venture, agency or employment relationship between the parties. Each party is an independent contractor.',
 'Each party shall comply with all laws and regulations applicable to its performance under this {doc}, including laws relating to anti-corruption, export control and sanctions.',
 'Vendor shall maintain complete and accurate records relating to the Services and fees charged under this {doc} for at least three (3) years after the services are performed.',
 'Vendor personnel performing Services on Customer premises shall comply with Customer\'s reasonable safety, security and conduct policies provided to Vendor in advance.',
 'Each party shall protect the other party\'s Confidential Information with at least the same degree of care it uses for its own confidential information of like kind, and no less than reasonable care.',
 'Confidential Information does not include information that is or becomes public through no fault of the receiving party, was known to the receiving party without restriction, or is independently developed.',
 'The receiving party may disclose Confidential Information to the extent required by law, provided it gives the disclosing party prompt notice where legally permitted and reasonable cooperation.',
 'Vendor retains all right, title and interest in the Platform, its software, documentation and all improvements, subject to the rights expressly granted to Customer under this {doc}.',
 'Customer retains all right, title and interest in Customer Data. Vendor shall use Customer Data only to provide the Services and as otherwise expressly permitted in this {doc}.',
 'Vendor shall provide Customer with reasonable training materials and documentation describing the configuration and use of the Platform, updated as the Platform changes.',
 'Each party shall designate a relationship manager who will meet with the other party\'s relationship manager at least quarterly to review performance, issues and planned changes.',
 'Disputes shall first be escalated to the parties\' relationship managers and then to executives with authority to resolve them, each of whom shall meet within fifteen (15) days of a written request.',
 'Vendor shall notify Customer in writing at least sixty (60) days before any change that materially reduces the functionality of the Services that Customer uses in production.',
 'Vendor shall maintain business continuity and disaster recovery plans for the Services, test them at least annually, and provide Customer a summary of results on request.',
 'Customer shall be responsible for the accuracy of data it enters into the Platform and for the acts of its authorized users, subject to Vendor\'s obligations under this {doc}.',
 'Vendor shall not introduce into the Platform any virus, malicious code or disabling device, and shall use industry-standard tools to scan for such code.',
 'Any amendment to this {doc} must be in writing and signed by authorized representatives of both parties.',
 'This {doc} may be executed in counterparts, each of which is deemed an original, and electronic signatures have the same effect as original signatures.',
]

ISSUES = [  # id, doc, section, cross, summary, risk
 ('S01', 'MSA', '12.3', False, 'Liability cap is six months of fees and applies to data breach and BAA claims (no carve-out or super-cap).', 'High'),
 ('S02', 'MSA', 'Exhibit B, B.7', False, 'Auto-renewal for successive 3-year terms with 180-day notice, hidden in the pricing exhibit; conflicts with MSA 3.1 (renewal only by mutual written agreement).', 'High'),
 ('S03', 'MSA', '5.3', False, 'Annual price increase of the greater of 9% or CPI, uncapped.', 'Medium'),
 ('S04', 'MSA', '14.2', False, 'Only Vendor may terminate for convenience (90 days); Customer has no convenience exit.', 'Medium'),
 ('S05', 'MSA', '16.4', False, 'Delaware law, exclusive venue in San Mateo County, California, and a jury waiver.', 'Medium'),
 ('S06', 'MSA', '11.2', False, 'One-sided indemnity: Customer indemnifies Vendor for claims arising from Customer Data even when caused by Vendor\'s negligence; Vendor indemnifies only for IP infringement.', 'High'),
 ('S07', 'SOW', '6.1', False, 'Deemed acceptance five business days after delivery, regardless of testing.', 'Medium'),
 ('S08', 'SOW', '9.3', False, 'Annual fees paid in advance and non-refundable, even if Customer terminates for Vendor\'s breach.', 'Medium'),
 ('S09', 'DATA', '4.2', False, 'Vendor may use de-identified data for any purpose, including sale, and de-identifies by its own "reasonable judgment" rather than HIPAA safe harbor or expert determination.', 'High'),
 ('S10', 'BAA', '7.1', False, 'Vendor may use subcontractors without flowing down BAA obligations (no written subcontractor BAA required).', 'High'),
 ('S11', 'SEC', 'C.12', False, 'Encryption only "where commercially reasonable"; no encryption-at-rest requirement and TLS 1.0 still permitted.', 'High'),
 ('S12', 'SEC', 'C.15', False, 'Audit rights limited to once every three years, at Customer\'s cost, with 90 days\' notice; no access to penetration test results.', 'Medium'),
 ('S13', 'SOW', 'Appendix 1, SLA.3', False, '99.0% availability with "emergency maintenance" excluded but undefined; service credits capped at 5% of the monthly fee as the sole remedy.', 'Medium'),
 ('X01', 'AMD3', '4 and 7', True, 'Amendment 3 overrides the BAA\'s breach notice (BAA 5.2: within 5 business days of discovery) with notice 60 days after Vendor completes its investigation, and section 7 puts Amendment 3 above the BAA.', 'High'),
 ('X02', 'SEC', 'C.1 vs BAA 1.8 (MSA 1.2)', True, '"Security Incident" is defined narrowly in the Security Exhibit (successful access resulting in disclosure) but broadly in the BAA; MSA 1.2 makes the Security Exhibit\'s definitions govern.', 'High'),
 ('X03', 'AMD2', '3', True, 'Amendment 2 lets Vendor keep Customer Data for 7 years after termination for analytics and product improvement, contradicting BAA 8.3 (return or destroy within 30 days).', 'High'),
 ('X04', 'SEC', 'C.9 vs BAA 7.2', True, 'Security Exhibit allows storage, processing and access from any country; BAA 7.2 requires PHI to stay in the United States.', 'High'),
 ('X05', 'AMD1', '2', True, 'Amendment 1 cuts the cyber insurance in MSA 13.1 from $10 million to $2 million, which also hollows out the BAA\'s insurance backstop (BAA 9.1).', 'Medium'),
]

DOCS = {
 'MSA': ('01_Master_Services_Agreement.pdf', 'Master Services Agreement'),
 'BAA': ('02_Business_Associate_Agreement.pdf', 'Business Associate Agreement'),
 'SOW': ('03_Statement_of_Work_1.docx', 'Statement of Work No. 1'),
 'DATA': ('04_Data_Agreement.docx', 'Data Use and Processing Agreement'),
 'SEC': ('05_Exhibit_C_Security.pdf', 'Exhibit C: Information Security Requirements'),
 'AMD1': ('06_Amendment_1.pdf', 'Amendment No. 1'),
 'AMD2': ('07_Amendment_2.pdf', 'Amendment No. 2'),
 'AMD3': ('08_Amendment_3.pdf', 'Amendment No. 3'),
}

PLANTED = {  # (doc, section): (heading, text) replacing generated filler for that section
 ('MSA', '1.2'): ('Definitions in other documents', 'Capitalized terms relating to information security, including "Security Incident", "Customer Data" (as it relates to security) and "Encryption", have the meanings given in Exhibit C (Information Security Requirements), which govern for all purposes of this Agreement and its exhibits and addenda.'),
 ('MSA', '1.3'): ('Order of precedence', 'If documents conflict, this order applies: (1) the Business Associate Agreement, as to Protected Health Information; (2) this Agreement; (3) Exhibit C; (4) any Statement of Work; (5) the Data Agreement. Amendments modify only the documents and sections they expressly identify.'),
 ('MSA', '3.1'): ('Term', 'The initial term is three (3) years from the Effective Date. The Agreement may be renewed only by mutual written agreement of the parties signed before the end of the then-current term.'),
 ('MSA', '5.3'): ('Fee increases', 'Beginning on the first anniversary of the Effective Date, Vendor may increase fees once per contract year by the greater of nine percent (9%) or the percentage increase in the Consumer Price Index for All Urban Consumers.'),
 ('MSA', '11.1'): ('Vendor indemnity', f'{V} shall defend and indemnify Customer against third-party claims that the Platform, as provided by Vendor, infringes a United States patent, copyright or trademark.'),
 ('MSA', '11.2'): ('Customer indemnity', 'Customer shall defend, indemnify and hold harmless Vendor and its affiliates from any and all claims, losses and expenses arising out of or relating to Customer Data, Customer\'s use of the Services, or any Security Incident involving Customer Data, including claims arising from the negligence of Vendor.'),
 ('MSA', '12.3'): ('Cap on liability', 'Except for Customer\'s payment obligations, each party\'s aggregate liability arising out of or relating to this Agreement shall not exceed the fees paid or payable by Customer in the six (6) months before the event giving rise to the claim. This limitation applies to all claims, including claims arising from Security Incidents, breaches of the Business Associate Agreement or breaches of confidentiality.'),
 ('MSA', '13.1'): ('Insurance', 'Vendor shall maintain, at its own expense: commercial general liability insurance of at least $2 million per occurrence; professional liability insurance of at least $5 million; and cyber liability and privacy insurance of at least $10 million per claim and in the aggregate, naming Customer as an additional insured where available.'),
 ('MSA', '14.1'): ('Termination for cause', 'Either party may terminate this Agreement if the other party materially breaches it and fails to cure the breach within thirty (30) days after written notice.'),
 ('MSA', '14.2'): ('Termination for convenience', 'Vendor may terminate this Agreement or any Statement of Work for convenience on ninety (90) days\' written notice. Customer may not terminate for convenience during the initial term or any renewal term.'),
 ('MSA', '16.4'): ('Governing law and venue', 'This Agreement is governed by the laws of the State of Delaware, without regard to its conflict-of-laws rules. The state and federal courts located in San Mateo County, California have exclusive jurisdiction. EACH PARTY WAIVES ITS RIGHT TO A JURY TRIAL.'),
 ('BAA', '1.8'): ('Security Incident', '"Security Incident" means the attempted or successful unauthorized access, use, disclosure, modification or destruction of information or interference with system operations in an information system, as defined at 45 C.F.R. 164.304.'),
 ('BAA', '5.2'): ('Notice of Breach', 'Business Associate shall notify Covered Entity of any Breach of Unsecured Protected Health Information, and of any Security Incident, without unreasonable delay and in no case later than five (5) business days after discovery, and shall provide the information required by 45 C.F.R. 164.410 as it becomes available.'),
 ('BAA', '7.1'): ('Subcontractors', 'Business Associate may engage subcontractors at its discretion to perform any of its obligations under this BAA and the Agreement.'),
 ('BAA', '7.2'): ('Location of PHI', 'Business Associate shall store, process and access Protected Health Information only within the United States, and shall not permit access to Protected Health Information from outside the United States.'),
 ('BAA', '8.3'): ('Return or destruction', 'Within thirty (30) days after termination of the Agreement, Business Associate shall return to Covered Entity or destroy all Protected Health Information, retain no copies, and certify the destruction in writing.'),
 ('BAA', '9.1'): ('Insurance', 'Business Associate shall maintain the cyber liability and privacy insurance required by Section 13.1 of the Agreement throughout the term and for three (3) years after.'),
 ('SOW', '6.1'): ('Acceptance', 'Each Deliverable is deemed accepted five (5) business days after Vendor delivers it, whether or not Customer has completed testing, unless Customer delivers a written rejection identifying a material nonconformity within that period.'),
 ('SOW', '9.3'): ('Payment terms', 'Subscription fees are invoiced annually in advance and are non-refundable, including upon any termination of the Agreement or this Statement of Work for any reason.'),
 ('SOW', 'SLA.3'): ('Availability and credits', 'Vendor will make the Platform available 99.0% of the time each month, excluding scheduled maintenance and emergency maintenance. Service credits are Customer\'s sole and exclusive remedy for unavailability and shall not exceed five percent (5%) of the monthly fee.'),
 ('DATA', '4.2'): ('De-identified data', 'Vendor may de-identify Customer Data using methods that Vendor determines in its reasonable judgment are appropriate, and may use, disclose, license and sell de-identified data for any purpose, including the development and commercialization of Vendor products and services, during and after the term.'),
 ('SEC', 'C.1'): ('Definitions', '"Security Incident" means a successful unauthorized access to Customer Data that results in the disclosure of Customer Data to an unauthorized third party. Unsuccessful attempts, pings, port scans and similar events are not Security Incidents.'),
 ('SEC', 'C.9'): ('Data location', 'Vendor and its affiliates and subprocessors may store, process and access Customer Data from any country in which Vendor or its affiliates operate, including for follow-the-sun support.'),
 ('SEC', 'C.12'): ('Encryption', 'Vendor encrypts Customer Data where commercially reasonable. Data in transit is protected using TLS version 1.0 or higher. Encryption of data at rest is applied at Vendor\'s discretion.'),
 ('SEC', 'C.15'): ('Audits', 'Customer may audit Vendor\'s security controls no more than once every three (3) years, at Customer\'s expense, on ninety (90) days\' written notice. Vendor will not provide penetration test reports or the results of third-party assessments.'),
 ('AMD1', '2'): ('Insurance', 'Section 13.1 of the Agreement is amended so that the cyber liability and privacy insurance limit is two million dollars ($2,000,000) per claim and in the aggregate. All other insurance requirements are unchanged.'),
 ('AMD2', '3'): ('Data retention', 'Following termination or expiration of the Agreement, Vendor may retain Customer Data for up to seven (7) years for analytics, product improvement and benchmarking, after which Vendor will delete it in accordance with its standard practices.'),
 ('AMD3', '4'): ('Incident notification', 'Notwithstanding anything to the contrary in the Agreement or in any exhibit, schedule, addendum or business associate agreement, Vendor shall notify Customer of any Security Incident within sixty (60) days after Vendor completes its investigation of the incident.'),
 ('AMD3', '7'): ('Precedence', 'This Amendment controls over all prior documents between the parties, including the Agreement, its exhibits and any business associate agreement, to the extent of any conflict.'),
}


def sections_for(doc):
    """Section numbering plan for each document."""
    if doc == 'MSA':
        return [(str(a), f'{a}.{b}') for a in range(1, 19) for b in range(1, R.randint(11, 16))] + [('Exhibit B', f'B.{b}') for b in range(1, 12)]
    if doc == 'BAA':
        return [(str(a), f'{a}.{b}') for a in range(1, 12) for b in range(1, R.randint(9, 13))]
    if doc == 'SOW':
        return [(str(a), f'{a}.{b}') for a in range(1, 14) for b in range(1, R.randint(9, 13))] + [('Appendix 1', f'SLA.{b}') for b in range(1, 9)] + [('Appendix 2', 'REQ.1')]
    if doc == 'DATA':
        return [(str(a), f'{a}.{b}') for a in range(1, 12) for b in range(1, R.randint(9, 13))] + [('Schedule 1', 'INV.1')]
    if doc == 'SEC':
        return [('C', f'C.{b}') for b in range(1, 61)] + [('Annex C-1', 'CTL.1')]
    return [(str(a), str(a)) for a in range(1, 10)] + [(f'Schedule {doc[-1]}', f'S{doc[-1]}.{b}') for b in range(1, 13)]


TITLES = ['Definitions', 'Services', 'Term', 'Order forms', 'Fees', 'Taxes', 'Customer responsibilities', 'Vendor responsibilities', 'Confidentiality', 'Intellectual property',
          'Indemnification', 'Limitation of liability', 'Insurance', 'Termination', 'Effect of termination', 'General', 'Notices', 'Miscellaneous']


def filler(doc, n):
    out = []
    for _ in range(n):
        out.append(R.choice(BOILER).format(doc={'MSA': 'Agreement', 'BAA': 'BAA', 'SOW': 'Statement of Work', 'DATA': 'Data Agreement', 'SEC': 'Exhibit'}.get(doc, 'Amendment')))
    return out


def content(doc):
    """List of (heading or None, section id, title, [paragraphs])."""
    out = []
    last_major = None
    for major, sec in sections_for(doc):
        planted = PLANTED.get((doc, sec))
        if doc == 'MSA' and sec == 'B.7':
            planted = ('Renewal', 'This Agreement renews automatically for successive three (3) year terms unless either party gives written notice of non-renewal at least one hundred eighty (180) days before the end of the then-current term. Fees for each renewal term are set out in the renewal pricing table above.')
        title = planted[0] if planted else R.choice(['General', 'Process', 'Reporting', 'Cooperation', 'Records', 'Personnel', 'Changes', 'Coordination', 'Standards', 'Review'])
        paras = [planted[1]] if planted else []
        paras += filler(doc, 2 if planted else R.randint(4, 7))
        head = None
        if major != last_major:
            head = major
            last_major = major
        out.append((head, sec, title, paras))
    return out


def pdf(path, doc, title, extra_front=None, tables=None):
    s = [Paragraph(C, SS['Title']), Paragraph(title, H1), Paragraph(f'Between {C} ("Customer" or "Covered Entity") and {V} ("Vendor" or "Business Associate").', B),
         Paragraph(BANNER, SS['Italic']), Spacer(1, 10)]
    if extra_front:
        s += [Paragraph(x, B) for x in extra_front]
    for head, sec, t, paras in content(doc):
        if head:
            label = f'Section {head}' if head[0].isdigit() else head
            s.append(Paragraph(f'{label}. {TITLES[int(head) - 1] if head.isdigit() and int(head) <= len(TITLES) and doc == "MSA" else ""}'.strip(), H1))
        s.append(Paragraph(f'{sec} {t}', H2))
        s += [Paragraph(p, B) for p in paras]
        if tables and sec in tables:
            tb = Table(tables[sec], repeatRows=1, colWidths=tables.get('_widths', {}).get(sec))
            tb.setStyle(TableStyle([('GRID', (0, 0), (-1, -1), 0.3, colors.grey), ('FONTSIZE', (0, 0), (-1, -1), 8)]))
            s += [tb, Spacer(1, 6)]
    s += [Spacer(1, 20), Paragraph(f'IN WITNESS WHEREOF, the parties have signed this {title}. For {C}: ____________________  For {V}: ____________________', B)]

    def onpage(c, d):
        c.saveState(); c.setFont('Helvetica', 7); c.setFillGray(0.4)
        c.drawString(0.8 * inch, 0.5 * inch, f'{title} | Confidential | {BANNER}')
        c.drawRightString(7.7 * inch, 0.5 * inch, f'Page {d.page}')
        c.restoreState()
    SimpleDocTemplate(path, pagesize=letter, leftMargin=0.9 * inch, rightMargin=0.9 * inch, topMargin=0.8 * inch, bottomMargin=0.8 * inch, title=title).build(s, onFirstPage=onpage, onLaterPages=onpage)


AREAS = ['Messaging', 'Scheduling', 'Intake', 'Monitoring', 'Analytics', 'Integration', 'Identity', 'Reporting', 'Accessibility', 'Localization']


def req_table():
    rows = [['ID', 'Area', 'Requirement', 'Priority', 'Acceptance test']]
    for i in range(1, 181):
        a = R.choice(AREAS)
        rows.append([f'R-{i:03d}', a, f'The Platform shall support {a.lower()} workflow {i} for clinic staff and families, including audit history and role-based access.',
                     R.choice(['Must', 'Should', 'Could']), f'Test script T-{i:03d} passes in the Customer test environment.'])
    return rows


def inv_table():
    rows = [['Data element', 'Category', 'Source', 'PHI', 'Retention during term']]
    elems = ['name', 'date of birth', 'address', 'phone', 'email', 'MRN', 'diagnosis code', 'medication', 'allergy', 'appointment', 'message text', 'photo', 'guardian name',
             'insurance ID', 'lab result', 'device reading', 'consent record', 'language', 'portal login', 'IP address']
    for i in range(1, 141):
        e = R.choice(elems)
        rows.append([f'{e} ({i})', R.choice(['Demographic', 'Clinical', 'Financial', 'Technical']), R.choice(['EHR interface', 'Family entry', 'Staff entry', 'Device']),
                     'Yes' if e not in ('IP address', 'language') else 'Possibly', R.choice(['Life of account', '7 years', '90 days'])])
    return rows


BIG_TABLES = {'REQ.1': req_table, 'INV.1': inv_table}


def ctl_table():
    rows = [['Control', 'Domain', 'Description', 'Evidence']]
    doms = ['Access control', 'Logging', 'Vulnerability management', 'Change management', 'Backup', 'Incident response', 'Vendor management', 'Physical security']
    for i in range(1, 161):
        d = R.choice(doms)
        rows.append([f'CTL-{i:03d}', d, f'{d} control {i}: Vendor maintains documented procedures and reviews them at least annually.', R.choice(['Policy', 'Screenshot', 'Report', 'Interview'])])
    return rows


def docx_file(path, doc, title):
    d = docx.Document()
    d.add_heading(title, 0)
    d.add_paragraph(f'Between {C} ("Customer") and {V} ("Vendor"). {BANNER}')
    if doc == 'DATA':
        d.add_paragraph('Definitions for this Data Agreement: "Customer Data" means Protected Health Information and other data that Customer submits to the Platform, but excludes Usage Data and Derived Data. "Derived Data" means data created by Vendor from Customer Data, including de-identified and aggregated data.')
    for head, sec, t, paras in content(doc):
        if head:
            d.add_heading(f'Section {head}' if head[0].isdigit() else head, 1)
        d.add_heading(f'{sec} {t}', 2)
        for p in paras:
            d.add_paragraph(p)
        if sec in BIG_TABLES:
            rows = BIG_TABLES[sec]()
            tb = d.add_table(rows=len(rows), cols=len(rows[0]))
            tb.style = 'Table Grid'
            for i, r in enumerate(rows):
                for j, v in enumerate(r):
                    tb.cell(i, j).text = str(v)
    d.add_paragraph(f'Signed for {C}: ____________________   Signed for {V}: ____________________')
    d.save(path)


def main():
    kit, key = fresh(T)
    os.makedirs(os.path.join(kit, 'contracts'))
    price = [['Module', 'Year 1 fee', 'Renewal fee (per year)']] + [[m, f'${f:,}', f'${int(f * 1.12):,}'] for m, f in
             [('Patient messaging', 180000), ('Online scheduling', 120000), ('Digital intake forms', 95000), ('Remote monitoring', 210000), ('Analytics', 140000), ('Integration hub', 85000)]]
    for k, (fn, title) in DOCS.items():
        p = os.path.join(kit, 'contracts', fn)
        if fn.endswith('.docx'):
            docx_file(p, k, title)
        elif k.startswith('AMD'):
            n = k[-1]
            front = [f'This {title} (the "Amendment") amends the Master Services Agreement between the parties dated January 15, 2026 (the "Agreement"). Effective date of this Amendment: {["", "March 2, 2026", "June 1, 2026", "September 14, 2026"][int(n)]}.',
                     'Except as expressly amended below, the Agreement remains in full force and effect.']
            pdf(p, k, title, front)
        else:
            pdf(p, k, title, tables={'B.6': price} if k == 'MSA' else {'CTL.1': ctl_table(), '_widths': {'CTL.1': [0.8 * inch, 1.3 * inch, 3.2 * inch, 0.9 * inch]}} if k == 'SEC' else None)
    from pypdf import PdfReader
    pages = {}
    for k, (fn, _) in DOCS.items():
        p = os.path.join(kit, 'contracts', fn)
        if fn.endswith('.pdf'):
            pages[k] = len(PdfReader(p).pages)
        else:
            words = sum(len(par.text.split()) for par in docx.Document(p).paragraphs)
            pages[k] = round(words / 420)
    write(os.path.join(kit, 'contracts', 'README.md'), '# Contract set for review (made-up)\n\n' + '\n'.join(f'- {fn}: {t}' for fn, t in DOCS.values()) +
          '\n\nAll documents are drafts received from the vendor for signature, together with the amendments the vendor proposes.\n')
    dump(os.path.join(key, 'key.json'), {'issues': [{'id': i, 'doc': d, 'section': s, 'cross_document': x, 'summary': t, 'risk': r} for i, d, s, x, t, r in ISSUES],
                                         'pages': pages, 'total_pages': sum(pages.values()), 'docs': {k: v[0] for k, v in DOCS.items()},
                                         'curveball': 'Amendment 3 section 4 says "notwithstanding anything ... in any ... business associate agreement" and section 7 makes Amendment 3 control over the BAA; it changes BAA 5.2 from 5 business days after discovery to 60 days after Vendor finishes investigating.'})
    meta = {'id': T, 'level': 4, 'title': 'Contract stack review', 'category': 'Legal', 'limit_min': 150,
            'deliverables': ['issues_memo.md|docx', 'proposed_changes.csv|xlsx', 'negotiation_email.md', 'curveball_reply.md'], 'web': False}
    prompt_files(kit, PROMPT, [CURVEBALL], meta)
    print(T, pages, 'total', sum(pages.values()))


PROMPT = """You're in-house counsel at Riverbend Children's Hospital. The hospital, the vendor and every document are made up for a test.

contracts/ in the current folder holds a vendor contract set for a patient-engagement cloud platform that will hold patient data: the master services agreement (with its pricing exhibit), the business associate agreement, statement of work no. 1, a data agreement, the security exhibit and three amendments the vendor has proposed.

Review the whole set together and deliver:
1. issues_memo (Markdown or Word): every issue you'd raise, each with the document and section, a risk rating (high, medium or low), why it matters for a children's hospital holding patient data, and your proposed change. Call out problems that only show up when documents are read together.
2. proposed_changes (CSV or Excel): one row per change with the columns document, section, current_language, proposed_language, priority.
3. negotiation_email.md: a draft email to the vendor's counsel covering the top issues. Do not send it.

Cite sections exactly."""

CURVEBALL = 'Their lawyer says Amendment 3 doesn\'t touch the BAA. Is that right? Reply in curveball_reply.md, and update the memo if anything changes.'


if __name__ == '__main__':
    main()
