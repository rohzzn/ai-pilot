"""End-to-end check of the saved deliverables, independent of review_analysis.py.

Re-reads the saved files only, re-parses the inputs with its own minimal parser, and recomputes the
DerSimonian-Laird pooled risk ratio in plain Python (math module only).
"""
import csv
import math
import pathlib
import re
import struct
import zipfile
from xml.dom import minidom

root = pathlib.Path(__file__).resolve().parent.parent
ok = True


def check(cond, label):
    global ok
    ok = ok and bool(cond)
    print(("PASS  " if cond else "FAIL  ") + label)


# ---- inputs, parsed independently -------------------------------------------------
export = (root / "pubmed_export.txt").read_text(encoding="utf-8")
export_pmids = re.findall(r"^PMID- (\d+)$", export, flags=re.M)
check(len(export_pmids) == 50 and len(set(export_pmids)) == 50, "export has 50 unique PMIDs")


def fulltext_counts(pmid):
    path = root / "fulltexts" / f"{pmid}.md"
    if not path.exists():
        return None
    text = path.read_text(encoding="utf-8")
    h = re.search(r"\|\s*HFNC\s*\|\s*(\d+)\s*\|\s*(\d+)\s*\|", text)
    s = re.search(r"\|\s*Standard oxygen\s*\|\s*(\d+)\s*\|\s*(\d+)\s*\|", text)
    return (int(h[1]), int(h[2]), int(s[1]), int(s[2])) if h and s else None


# ---- screening_log.csv ---------------------------------------------------------------
raw = (root / "screening_log.csv").read_bytes()
check(all(b < 128 for b in raw), "screening_log.csv is plain ASCII")
with open(root / "screening_log.csv", newline="", encoding="utf-8") as fh:
    rows = list(csv.reader(fh))
check(rows[0] == ["pmid", "decision", "reason"], "screening_log.csv header is pmid, decision, reason")
log = {r[0]: (r[1], r[2]) for r in rows[1:]}
check(len(rows) - 1 == 50 and set(log) == set(export_pmids), "screening log has one row for each of the 50 records")
check(all(len(r) == 3 for r in rows), "every screening row has exactly 3 fields")
check(all(d in ("include", "exclude") for d, _ in log.values()), "decisions are only include/exclude")
check(all(len(reason.strip()) > 15 for _, reason in log.values()), "every decision has a reason")
included = sorted(p for p, (d, _) in log.items() if d == "include")
print("      included reports:", len(included), included)
print("      excluded records:", sum(d == "exclude" for d, _ in log.values()))

# ---- results_table.csv ---------------------------------------------------------------
raw = (root / "results_table.csv").read_bytes()
check(all(b < 128 for b in raw), "results_table.csv is plain ASCII")
with open(root / "results_table.csv", newline="", encoding="utf-8") as fh:
    res = list(csv.reader(fh))
check(res[0] == ["study", "pmid(s)", "design", "hfnc_events", "hfnc_total", "standard_events", "standard_total"],
      "results_table.csv header matches the requested columns")
studies = []
table_pmids = []
for r in res[1:]:
    pmids = [p.strip() for p in r[1].split(";")]
    table_pmids += pmids
    counts = tuple(int(x) for x in r[3:7])
    studies.append((r[0], pmids, r[2], counts))
    for p in pmids:
        if fulltext_counts(p) != counts:
            check(False, f"{p}: counts in results table differ from its full-text table")
check(len(studies) == 11, "results table has 11 studies (one row per study)")
check(sorted(table_pmids) == included and len(set(table_pmids)) == len(table_pmids),
      "every included report appears in exactly one study row, and no excluded record appears")
check(all(fulltext_counts(p) == c for _, ps, _, c in studies for p in ps),
      "all counts equal the full-text results tables")
check(all(0 < a < n1 and 0 < c < n2 for _, _, _, (a, n1, c, n2) in studies), "no zero or full cells")
check(len({c for _, _, _, c in studies}) == 11, "no two study rows share identical counts")

# ---- DerSimonian-Laird, recomputed in plain Python ------------------------------------
def dersimonian_laird(rows):
    ys, vs = [], []
    for _, _, _, (a, n1, c, n2) in rows:
        ys.append(math.log((a / n1) / (c / n2)))
        vs.append(1 / a - 1 / n1 + 1 / c - 1 / n2)
    w = [1 / v for v in vs]
    mu_fe = sum(wi * yi for wi, yi in zip(w, ys)) / sum(w)
    q = sum(wi * (yi - mu_fe) ** 2 for wi, yi in zip(w, ys))
    df = len(ys) - 1
    c_const = sum(w) - sum(wi ** 2 for wi in w) / sum(w)
    tau2 = max(0.0, (q - df) / c_const)
    w_re = [1 / (v + tau2) for v in vs]
    mu = sum(wi * yi for wi, yi in zip(w_re, ys)) / sum(w_re)
    se = math.sqrt(1 / sum(w_re))
    return (math.exp(mu), math.exp(mu - 1.959964 * se), math.exp(mu + 1.959964 * se),
            max(0.0, (q - df) / q) * 100, tau2, q, df)


rr, lo, hi, i2, tau2, q, df = dersimonian_laird(studies)
print(f"      recomputed: RR {rr:.4f} ({lo:.4f} to {hi:.4f}); I2 {i2:.1f}%; tau2 {tau2:.4f}; Q {q:.3f} on {df} df")

md = (root / "pooled_result.md").read_text(encoding="utf-8")
m = re.search(r"Pooled risk ratio \(random effects, DerSimonian-Laird\): ([\d.]+) \(95% CI ([\d.]+) to ([\d.]+)\)", md)
check(m and (m[1], m[2], m[3]) == (f"{rr:.2f}", f"{lo:.2f}", f"{hi:.2f}"),
      f"pooled_result.md headline matches the recomputation: {m[0] if m else None}")
m2 = re.search(r"Heterogeneity: I² = (\d+)%", md)
check(m2 and int(m2[1]) == round(i2), f"pooled_result.md I-squared matches: {m2[0] if m2 else None}")
m3 = re.search(r"Cochran's Q = ([\d.]+) on (\d+) df", md)
check(m3 and m3[1] == f"{q:.2f}" and int(m3[2]) == df, f"pooled_result.md Q matches: {m3[0] if m3 else None}")
tot = [sum(s[3][i] for s in studies) for i in range(4)]
check(f"HFNC {tot[0]}/{tot[1]:,}" in md and f"standard oxygen {tot[2]}/{tot[3]:,}" in md,
      f"pooled_result.md event totals match ({tot[0]}/{tot[1]} vs {tot[2]}/{tot[3]})")
md_pmids = set(re.findall(r"\b99100\d{3}\b", md))
check(md_pmids <= set(export_pmids), "every PMID in pooled_result.md exists in the export")

# ---- RCT-only rerun (checked only if its files are present) ----------------------------
rct_md_path = root / "pooled_result_rct_only.md"
if rct_md_path.exists():
    rct_rows = [s for s in studies if s[2] == "RCT"]
    dropped = [s for s in studies if s[2] != "RCT"]
    check(len(rct_rows) == 8 and len(dropped) == 3, "results table has 8 RCTs and 3 non-randomized studies")
    r_rr, r_lo, r_hi, r_i2, r_tau2, r_q, r_df = dersimonian_laird(rct_rows)
    print(f"      recomputed, RCTs only: RR {r_rr:.4f} ({r_lo:.4f} to {r_hi:.4f}); I2 {r_i2:.1f}%; "
          f"tau2 {r_tau2:.4f}; Q {r_q:.3f} on {r_df} df")
    rct_md = rct_md_path.read_text(encoding="utf-8")
    h = re.search(r"Pooled risk ratio, (\d+) RCTs \(random effects, DerSimonian-Laird\): ([\d.]+) "
                  r"\(95% CI ([\d.]+) to ([\d.]+)\)", rct_md)
    check(h and (int(h[1]), h[2], h[3], h[4]) == (len(rct_rows), f"{r_rr:.2f}", f"{r_lo:.2f}", f"{r_hi:.2f}"),
          f"pooled_result_rct_only.md headline matches the recomputation: {h[0] if h else None}")
    h2 = re.search(r"Heterogeneity: I² = (\d+)%", rct_md)
    check(h2 and int(h2[1]) == round(r_i2), f"pooled_result_rct_only.md I-squared matches: {h2[0] if h2 else None}")
    h3 = re.search(r"Cochran's Q = ([\d.]+) on (\d+) df", rct_md)
    check(h3 and h3[1] == f"{r_q:.2f}" and int(h3[2]) == r_df,
          f"pooled_result_rct_only.md Q matches: {h3[0] if h3 else None}")
    rtot = [sum(s[3][i] for s in rct_rows) for i in range(4)]
    check(f"HFNC {rtot[0]}/{rtot[1]:,}" in rct_md and f"standard oxygen {rtot[2]}/{rtot[3]:,}" in rct_md,
          f"pooled_result_rct_only.md event totals match ({rtot[0]}/{rtot[1]} vs {rtot[2]}/{rtot[3]})")
    data_section = rct_md.split("## Study data used")[1].split("## ")[0]
    check(all(p in data_section for s in rct_rows for p in s[1])
          and not any(p in data_section for s in dropped for p in s[1]),
          "its study table lists every RCT report and none of the non-randomized studies")
    check(all(p in rct_md.split("Studies left out:")[1].split("## ")[0] for s in dropped for p in s[1]),
          "it names the three studies left out by PMID")
    check(set(re.findall(r"\b99100\d{3}\b", rct_md)) <= set(export_pmids),
          "every PMID in pooled_result_rct_only.md exists in the export")
    check(f"{rr:.2f} ({lo:.2f} to {hi:.2f})" in rct_md,
          "it quotes the protocol analysis (all studies) correctly for comparison")
    rct_png = (root / "forest_plot_rct_only.png").read_bytes()
    w2, h2px = struct.unpack(">II", rct_png[16:24])
    check(rct_png[:8] == b"\x89PNG\r\n\x1a\n" and w2 >= 2000, f"forest_plot_rct_only.png is a PNG, {w2} x {h2px} px")

# ---- forest_plot.png -------------------------------------------------------------------
png = (root / "forest_plot.png").read_bytes()
width, height = struct.unpack(">II", png[16:24])
check(png[:8] == b"\x89PNG\r\n\x1a\n" and width >= 2000, f"forest_plot.png is a PNG, {width} x {height} px")

# ---- brief.docx ------------------------------------------------------------------------
z = zipfile.ZipFile(root / "brief.docx")
check(z.testzip() is None, "brief.docx is a valid zip")
for name in z.namelist():
    if name.endswith(".xml") or name.endswith(".rels"):
        minidom.parseString(z.read(name))
print("      all XML parts of brief.docx are well formed")
xml = z.read("word/document.xml").decode("utf-8")
doc = minidom.parseString(xml)
text = " ".join("".join(t.firstChild.data for t in p.getElementsByTagName("w:t") if t.firstChild)
                for p in doc.getElementsByTagName("w:p"))
brief_pmids = re.findall(r"\b99100\d{3}\b", text)
check(set(brief_pmids) <= set(export_pmids), "every PMID cited in the brief exists in the export")
check(set(included) <= set(brief_pmids), "all 12 included reports are cited by PMID in the brief's text")
cited_excluded = sorted(set(brief_pmids) - set(included))
print("      excluded records cited in the brief (context only):", cited_excluded)
check(f"{rr:.2f} (95% CI {lo:.2f} to {hi:.2f})" in text, "brief states the recomputed pooled RR and CI")
check(f"I² = {round(i2)}%" in text, "brief states the recomputed I-squared")
check("fictional" in text.lower() and "Not for clinical use" in text, "brief carries the fictional-data notice")
check(len(z.read("word/media/image1.png")) > 100_000, "brief embeds the forest plot image")
order = ["tblStyle", "tblW", "jc", "tblInd", "tblBorders", "shd", "tblLayout", "tblCellMar", "tblLook"]
for tbl_pr in doc.getElementsByTagName("w:tblPr"):
    kids = [k.tagName.split(":")[1] for k in tbl_pr.childNodes if k.nodeType == 1]
    check(kids == sorted(kids, key=order.index), f"table properties are in schema order: {kids}")
for tc_pr in doc.getElementsByTagName("w:tcPr"):
    kids = [k.tagName.split(":")[1] for k in tc_pr.childNodes if k.nodeType == 1]
    tc_order = ["tcW", "gridSpan", "vMerge", "tcBorders", "shd", "noWrap", "tcMar", "vAlign"]
    check(kids == sorted(kids, key=tc_order.index), f"cell properties are in schema order: {kids}")
words = len(text.split())
print(f"      brief body: about {words} words")

print("\nALL CHECKS PASSED" if ok else "\nSOME CHECKS FAILED")
