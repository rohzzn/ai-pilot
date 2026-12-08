#!/usr/bin/env python3
"""Estimate how brief.docx paginates in Word, when no renderer is available.

This is an estimate, not a rendering. It rebuilds the brief in memory, wraps every paragraph
using Arial's real glyph widths (no kerning, greedy line breaks at spaces and after hyphens,
which is how Word breaks left-aligned text) and stacks lines at 1.15 x the font size (Word's
single spacing for Arial). It then fills pages using the widow/orphan and keep-with-next rules.

Usage:
    python3 code/estimate_pages.py                 # layout listing and page estimate
    python3 code/estimate_pages.py 1.03 1.03 -q    # stress test: text 3% wider and lines 3% taller

The reliable check is still to open brief.docx in Word, or to run
`python3 code/build_brief.py --check` where LibreOffice can start.
"""
from __future__ import annotations

import sys
import warnings

warnings.filterwarnings("ignore")

import build_brief as bb  # noqa: E402
from docx.oxml.ns import qn  # noqa: E402
from docx.table import Table  # noqa: E402
from docx.text.paragraph import Paragraph  # noqa: E402
from fontTools.ttLib import TTFont  # noqa: E402
from matplotlib import font_manager  # noqa: E402

NUMBERS = [float(a) for a in sys.argv[1:] if not a.startswith("-")]
WIDTH_FACTOR = NUMBERS[0] if NUMBERS else 1.0
HEIGHT_FACTOR = NUMBERS[1] if len(NUMBERS) > 1 else 1.0
VERBOSE = "-q" not in sys.argv
_fonts: dict = {}


def font(bold: bool, italic: bool):
    key = (bool(bold), bool(italic))
    if key not in _fonts:
        props = font_manager.FontProperties(family=bb.FONT, weight="bold" if key[0] else "normal",
                                            style="italic" if key[1] else "normal")
        path = font_manager.findfont(props, fallback_to_default=False)
        f = TTFont(path)
        _fonts[key] = (f.getBestCmap(), f["hmtx"], f["head"].unitsPerEm, f["hhea"])
    return _fonts[key]


def char_width(ch: str, size: float, bold: bool, italic: bool) -> float:
    cmap, hmtx, upm, _ = font(bold, italic)
    glyph = cmap.get(ord(ch)) or cmap.get(ord("x"))
    return hmtx[glyph][0] / upm * size * WIDTH_FACTOR


def line_factor() -> float:
    _, _, upm, hhea = font(False, False)
    return (hhea.ascent - hhea.descent + hhea.lineGap) / upm  # 1.15 for Arial


def chain(style):
    while style is not None:
        yield style
        style = style.base_style


def run_props(run, par):
    size, bold, italic = run.font.size, run.bold, run.italic
    for st in chain(par.style):
        size = st.font.size if size is None else size
        bold = st.font.bold if bold is None else bold
        italic = st.font.italic if italic is None else italic
    return (size.pt if size else float(bb.BODY_PT)), bool(bold), bool(italic)


def pf(par, attr):
    value = getattr(par.paragraph_format, attr)
    for st in chain(par.style):
        if value is not None:
            break
        value = getattr(st.paragraph_format, attr)
    return value


def pt(length) -> float:
    return length.pt if length is not None else 0.0


def measure_paragraph(par, width: float) -> dict:
    before, after = pt(pf(par, "space_before")), pt(pf(par, "space_after"))
    spacing = pf(par, "line_spacing") or 1.0
    keep = bool(pf(par, "keep_with_next"))
    inline = par._p.findall(".//" + qn("wp:inline"))
    if inline:
        height = int(inline[0].find(qn("wp:extent")).get("cy")) / 12700
        return dict(lines=[height + 3.0], before=before, after=after, keep=keep, split=False,
                    text=f"[picture, {height / 72:.2f} in tall]")
    avail = width - pt(pf(par, "left_indent")) - pt(pf(par, "right_indent"))
    chars = [(ch, *run_props(run, par)) for run in par.runs for ch in run.text]
    text = "".join(c[0] for c in chars)
    if "\t" in text:  # "1.<tab>text": the number hangs in the indent
        chars = chars[text.index("\t") + 1:]
    sizes = [c[1] for c in chars] or [float(bb.BODY_PT)]
    tokens, word = [], 0.0
    for ch, size, bold, italic in chars:
        w = char_width(ch, size, bold, italic)
        if ch in " \n":
            if word:
                tokens.append((word, "word"))
                word = 0.0
            tokens.append((w, "space") if ch == " " else (0.0, "break"))
        else:
            word += w
            if ch == "-":  # a line may break after a hyphen
                tokens.append((word, "word"))
                word = 0.0
    if word:
        tokens.append((word, "word"))
    n_lines, x = 1, 0.0
    for w, kind in tokens:
        if kind == "break":
            n_lines, x = n_lines + 1, 0.0
        elif kind == "space":
            x += w
        elif x > 0 and x + w > avail + 0.01:
            n_lines, x = n_lines + 1, w
        else:
            x += w
    multiple = spacing if isinstance(spacing, float) else 1.0
    line = max(sizes) * line_factor() * multiple * HEIGHT_FACTOR
    return dict(lines=[line] * n_lines, before=before, after=after, keep=keep,
                split=not pf(par, "keep_together"), text=text[:68])


def measure_table(tbl) -> list[dict]:
    mar = tbl._tbl.tblPr.find(qn("w:tblCellMar"))
    m = {e.tag.split("}")[1]: int(e.get(qn("w:w"))) / 20 for e in mar} if mar is not None else {}
    blocks = []
    for row in tbl.rows:
        tallest, label = 0.0, ""
        for cell in row.cells:
            width = cell.width.pt - m.get("left", 5.4) - m.get("right", 5.4)
            parts = [measure_paragraph(p, width) for p in cell.paragraphs]
            height = sum(b["before"] + sum(b["lines"]) + b["after"] for b in parts)
            if height > tallest:
                n_lines = sum(len(b["lines"]) for b in parts)
                tallest, label = height, f"[box, {n_lines} lines] {parts[0]['text']}"
        blocks.append(dict(lines=[tallest + m.get("top", 0) + m.get("bottom", 0) + 0.5], before=0.0, after=0.0,
                           keep=False, split=False, text=label[:68]))
    return blocks


def head_height(block: dict) -> float:
    """Height that must stay together at the start of a block."""
    lines = block["lines"]
    return sum(lines) if not block["split"] else sum(lines[:min(2, len(lines))])


def estimate() -> tuple[int, float, float]:
    doc = bb.build()
    section = doc.sections[0]
    width = (section.page_width - section.left_margin - section.right_margin) / 12700
    capacity = (section.page_height - section.top_margin - section.bottom_margin) / 12700
    blocks = []
    for child in doc.element.body.iterchildren():
        if child.tag == qn("w:p"):
            blocks.append(measure_paragraph(Paragraph(child, doc), width))
        elif child.tag == qn("w:tbl"):
            blocks.extend(measure_table(Table(child, doc)))

    page, y = 1, 0.0
    for i, b in enumerate(blocks):
        lines = b["lines"]
        before = b["before"] if y > 0 else 0.0
        need, j = before + head_height(b), i
        while blocks[j]["keep"] and j + 1 < len(blocks):  # keep-with-next chain
            if j > i:
                need += sum(blocks[j]["lines"])
            need += blocks[j]["after"] + blocks[j + 1]["before"]
            if not blocks[j + 1]["keep"]:
                need += head_height(blocks[j + 1])
            j += 1
        if b["keep"]:
            need += sum(lines) - head_height(b)
        if y > 0 and y + need > capacity + 0.01:
            page, y, before = page + 1, 0.0, 0.0
        start_page, start_y = page, y
        y += before
        k = 0
        while k < len(lines):
            if y + lines[k] > capacity + 0.01:
                if len(lines) - k == 1 and k >= 2:  # widow control: take one more line along
                    k -= 1
                page, y = page + 1, 0.0
            y += lines[k]
            k += 1
        y += b["after"]
        if VERBOSE:
            where = f"p{start_page} {start_y / 72:5.2f} -> " + (f"p{page} " if page != start_page else "") + \
                    f"{y / 72:5.2f} in"
            print(f"{where:26s} {len(lines):2d} ln  {b['text']}")
    return page, y, capacity


def main() -> None:
    page, y, capacity = estimate()
    print(f"\nEstimate (text width x{WIDTH_FACTOR:.2f}, line height x{HEIGHT_FACTOR:.2f}): {page} pages; "
          f"page {page} is filled to {y / 72:.2f} of {capacity / 72:.2f} in ({y / capacity:.0%}), "
          f"leaving {(capacity - y) / 72:.2f} in spare.")


if __name__ == "__main__":
    main()
