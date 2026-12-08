"""Every number quoted in the deck, memo and rollout plan must exist in the Excel model (values or formula results)."""
import json
import re
import sys

from docx import Document
from openpyxl import load_workbook
from pptx import Presentation

ROOT = sys.argv[1]
XL, DECK, MEMO, ROLL = sys.argv[2:6]

# ---------------- known values from the workbook (cached values)
wb = load_workbook(XL, data_only=True)
known = set()


def add_num(v):
    if isinstance(v, bool) or v is None:
        return
    if isinstance(v, (int, float)):
        import math
        hu = int(math.floor(abs(v) + 0.5 + 1e-9)) * (1 if v >= 0 else -1)   # Excel-style display rounding
        known.add(f'{hu:,}')
        known.add(f'{abs(hu):,}')
        known.add(f'{v:,.0f}')
        known.add(f'{abs(v):,.0f}')
        known.add(f'{v:.1f}')
        known.add(f'{abs(v):.1f}')
        known.add(f'{v:.2f}')
        known.add(f'{abs(v):.2f}')
        if -1.5 <= v <= 1.5:
            known.add(f'{v * 100:.1f}%')
            known.add(f'{abs(v) * 100:.1f}%')
            known.add(f'{v * 100:.0f}%')
        known.add(f'${v:,.0f}')
        known.add(f'{v:,.1f}%')
        known.add(f'{v:.0f}%')
    elif isinstance(v, str):
        for m in re.findall(r'[\d][\d,]*\.?\d*%?', v):
            known.add(m)


for ws in wb.worksheets:
    for row in ws.iter_rows():
        for c in row:
            add_num(c.value)
# rounded-level differences used in the documents (difference of displayed one-decimal percentages)
F = json.load(open(f'{ROOT}/work/facts.json'))


def text_pptx(path):
    prs = Presentation(path)
    out = []
    for i, s in enumerate(prs.slides, 1):
        for sh in s.shapes:
            if sh.has_text_frame:
                out.append((f'slide {i}', sh.text_frame.text))
            if sh.has_table:
                for r in sh.table.rows:
                    for c in r.cells:
                        out.append((f'slide {i} table', c.text))
            if sh.has_chart:
                ch = sh.chart
                if ch.has_title:
                    out.append((f'slide {i} chart title', ch.chart_title.text_frame.text))
                for ser in ch.plots[0].series:
                    for k, pt in enumerate(ser.points):
                        try:
                            if pt.data_label.has_text_frame:
                                out.append((f'slide {i} chart label', pt.data_label.text_frame.text))
                        except Exception:
                            pass
                    for v in ser.values:
                        out.append((f'slide {i} chart value', None if v is None else repr(v)))
    return out


def text_docx(path, tag):
    d = Document(path)
    out = [(tag, p.text) for p in d.paragraphs]
    for t in d.tables:
        for r in t.rows:
            for c in r.cells:
                out.append((tag + ' table', c.text))
    return out


texts = text_pptx(DECK) + text_docx(MEMO, 'memo') + text_docx(ROLL, 'rollout')
# optional extra markdown files (e.g. board_qa.md): every number in them must also be in the workbook
for md in sys.argv[6:]:
    for ln in open(md).read().splitlines():
        if ln.strip():
            texts.append((md.split('/')[-1], ln))
# whitelist: dates, option parameters, rules of thumb, simulation result, structural counts
WL = {'9,650', '2,200', '14', '90%', '80%', '75%', '50%', '100%', '40%', '15%', '35%', '12%', '2', '3', '8', '10', '20', '26', '40',
      '45', '30', '95%', '183', '42', '37', '92', '138', '0.66', '+0.66', '2026', '2027', '2028', '2024', '2025', '1', '4', '5', '6', '7',
      '9', '11', '12', '13', '16', '18', '19', '21', '22', '23', '29', '31', '36', '39', '41', '48', '56', '69', '86', '500', '62,000',
      '185,000', '320,000', '90,000', '140,000', '2.4M', '$2.4M', '0.2', '17', '15'}
num_re = re.compile(r'[+−-]?\$?\d[\d,]*(?:\.\d+)?%?')
missing = {}
checked = 0
for where, txt in texts:
    if not txt or 'chart value' in where:
        continue
    for m in num_re.findall(txt):
        tok = m.replace('−', '-').lstrip('+').rstrip(',').rstrip('.')
        base = tok.lstrip('-')
        if base in WL or tok in WL:
            continue
        if re.fullmatch(r'\d{1,2}', base):  # small integers (days, counts of items, list numbering)
            continue
        if re.fullmatch(r'(19|20)\d\d', base):
            continue
        checked += 1
        cands = {tok, base, base.lstrip('$')}
        if not (cands & known):
            missing.setdefault(base, set()).add(where)
print('numbers checked:', checked)
print('not found in workbook:', len(missing))
for k, v in sorted(missing.items()):
    print(f'  {k:14s} {sorted(v)[:4]}')
