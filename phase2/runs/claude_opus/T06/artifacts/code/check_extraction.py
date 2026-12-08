"""Consistency checks for the rapid review outputs.

Re-run after editing screening_log.csv or results_table.csv:
    python3 code/check_extraction.py

Checks that the screening log covers every PMID in the export exactly once, that the
results table matches the included records, and that every extracted number matches the
full-text results table. It also lists abstract/full-text disagreements, shared trial
registrations, identical 2x2 data across PMIDs, and retraction flags.
"""
import csv
import re
import sys
from collections import defaultdict
from pathlib import Path

root = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parent.parent

# --- parse the PubMed export
export = (root / "pubmed_export.txt").read_text()
recs = {}
for block in re.split(r"\n(?=PMID- )", export.strip()):
    pmid = re.search(r"^PMID- (\d+)", block, re.M).group(1)
    ab = re.search(r"^AB  - (.*)$", block, re.M)
    recs[pmid] = dict(ab=ab.group(1) if ab else "",
                      pt=re.findall(r"^PT  - (.*)$", block, re.M),
                      si=re.findall(r"^SI  - (.*)$", block, re.M))
print(f"export records: {len(recs)} unique PMIDs")

# --- screening log
rows = list(csv.DictReader(open(root / "screening_log.csv", newline="")))
pm = [r["pmid"] for r in rows]
assert list(rows[0].keys()) == ["pmid", "decision", "reason"], rows[0].keys()
assert len(pm) == 50 and len(set(pm)) == 50, "need 50 unique pmids"
assert set(pm) == set(recs), f"mismatch: {set(pm) ^ set(recs)}"
assert {r["decision"] for r in rows} <= {"include", "exclude"}
assert all(r["reason"].strip() for r in rows)
inc = {r["pmid"] for r in rows if r["decision"] == "include"}
print(f"screening log OK: 50/50 PMIDs, include={len(inc)}, exclude={50 - len(inc)}")

# --- results table vs screening log vs full texts
res = list(csv.DictReader(open(root / "results_table.csv", newline="")))
print("results columns:", list(res[0].keys()))
res_pmids = {p.strip() for r in res for p in r["pmid(s)"].split(";")}
assert res_pmids == inc, f"results/screening mismatch: {res_pmids ^ inc}"
print(f"results table: {len(res)} studies covering {len(res_pmids)} included PMIDs -> consistent")


def fulltext_counts(pmid):
    f = root / "fulltexts" / f"{pmid}.md"
    if not f.exists():
        return None
    t = f.read_text()
    h = re.search(r"\|\s*HFNC\s*\|\s*(\d+)\s*\|\s*(\d+)\s*\|", t)
    s = re.search(r"\|\s*Standard oxygen\s*\|\s*(\d+)\s*\|\s*(\d+)\s*\|", t)
    return tuple(map(int, (*h.groups(), *s.groups()))) if h and s else None


def abstract_counts(pmid):
    m = re.search(r"occurred in (\d+) of (\d+) infants.*? and (\d+) of (\d+)", recs[pmid]["ab"])
    return tuple(map(int, m.groups())) if m else None


cols = ("hfnc_events", "hfnc_total", "standard_events", "standard_total")
for r in res:
    got = tuple(int(r[k]) for k in cols)
    for p in [x.strip() for x in r["pmid(s)"].split(";")]:
        ft = fulltext_counts(p)
        assert ft == got, f"{p}: table {got} != full text {ft}"
    print(f"  {r['study']:<24} {got}  == full text(s) of {r['pmid(s)']}")

print("\nabstract vs full text, every record with counts in both:")
for p in sorted(recs):
    a, f = abstract_counts(p), fulltext_counts(p)
    if a and f:
        flag = "MATCH   " if a == f else "MISMATCH"
        print(f"  {p}: {flag} abstract={a} fulltext={f}")

print("\nrecords with counts in abstract but no full text:",
      [p for p in sorted(recs) if abstract_counts(p) and not fulltext_counts(p)])
print("full texts with no extractable counts:",
      sorted(f.stem for f in (root / "fulltexts").glob("*.md") if not fulltext_counts(f.stem)))

reg = defaultdict(list)
for p in recs:
    for s in recs[p]["si"]:
        reg[s].append(p)
print("\nregistration numbers:")
for s, ps in sorted(reg.items()):
    print(f"  {s}: {ps}{'   <-- SHARED' if len(ps) > 1 else ''}")

seen = defaultdict(list)
for p in recs:
    c = abstract_counts(p) or fulltext_counts(p)
    if c:
        seen[c].append(p)
print("\nidentical 2x2 data across PMIDs:", {k: v for k, v in seen.items() if len(v) > 1})
print("retraction flags:", [(p, recs[p]["pt"]) for p in recs if any("Retract" in x for x in recs[p]["pt"])])
