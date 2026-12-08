"""Re-check of the parking finding (prints aggregate numbers only).

Usage:  python3 -I scripts/parking_check.py survey_comments.csv coded_comments.csv

1. Coverage: every sentence that mentions parking / finding the clinic, and the theme it got.
2. Parking vs other themes on several measures (problem mentions, all mentions, Spanish,
   per-clinic rank, star-rating gap), all on unique comments.
3. Detail of what families said about parking.
"""
import sys, re, importlib.util
from collections import Counter
from pathlib import Path
import pandas as pd

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("an", HERE / "analyze.py")
an = importlib.util.module_from_spec(spec)
spec.loader.exec_module(an)

raw = pd.read_csv(sys.argv[1], dtype=str, keep_default_na=False)
cc = pd.read_csv(sys.argv[2], dtype=str, keep_default_na=False)
df = raw.merge(cc[["comment_id", "duplicate_of"]], on="comment_id")
u = df[df.duplicate_of == ""].copy()
coded = u.comment.map(an.code_comment)
u["tp"] = [c["theme_pol"] for c in coded]
u["subs"] = [c["subs"] for c in coded]
u["sents"] = [c["sents"] for c in coded]
u["r"] = u.rating_1to5.astype(int)
N, es, en = len(u), u[u.language == "es"], u[u.language == "en"]
THEMES = an.THEMES[:-1]

# 1. coverage: sentences with parking / way-finding words, and the theme each was given
KW = re.compile(r"park|garage|valet|estacion|signs?\b|lost|perdimos|find the clinic|buscando la clinica|stroller|entrance")
by_theme = Counter()
for ss in u.sents:
    for s in ss:
        if KW.search(s):
            th, pol, sub, sar = an.match(s)[0]
            if sub == "contact_info":      # never print contact/ID sentences (names, MRNs, phones)
                continue
            by_theme[(tuple(th), s if not re.search(r"\d", s) else re.sub(r"\$?\d[\d:,]*", "N", s))] += 1
print("1. Sentences mentioning parking/way-finding words -> theme given (unique comments)")
for (th, s), n in sorted(by_theme.items(), key=lambda x: -x[1]):
    print("   %4d  %-22s %s" % (n, "/".join(th) or "(none)", s))

# 2. parking vs other themes
neg = lambda f, t: f.tp.map(lambda d: an.NEG in d.get(t, set()))
pos = lambda f, t: f.tp.map(lambda d: an.POS in d.get(t, set()))
anym = lambda f, t: f.tp.map(lambda d: t in d)
rows = []
for t in THEMES:
    m = neg(u, t)
    rows.append({"theme": t, "problem_n": int(m.sum()), "problem_pct": round(100 * m.mean(), 1),
                 "praise_n": int(pos(u, t).sum()), "all_mentions_n": int(anym(u, t).sum()),
                 "es_problem_pct": round(100 * neg(es, t).mean(), 1),
                 "en_problem_pct": round(100 * neg(en, t).mean(), 1),
                 "stars_with_problem": round(u[m].r.mean(), 2), "stars_without": round(u[~m].r.mean(), 2)})
tab = pd.DataFrame(rows).sort_values("problem_n", ascending=False).reset_index(drop=True)
tab.index += 1
print("\n2. Themes ranked by families raising a problem (unique comments, N=%d)" % N)
print(tab.to_string())
for col in ["problem_n", "all_mentions_n", "es_problem_pct", "en_problem_pct"]:
    order = tab.sort_values(col, ascending=False).theme.tolist()
    print("   parking rank by %-15s #%d of %d" % (col, order.index("parking_wayfinding") + 1, len(order)))
gap = (tab.stars_without - tab.stars_with_problem)
print("   star-rating gap (without - with problem), parking: %.2f; largest: %s %.2f" % (
    gap[tab.theme == "parking_wayfinding"].iloc[0], tab.theme[gap.idxmax()], gap.max()))

ranks, shares = {}, {}
for clinic, g in u.groupby("clinic"):
    sh = sorted(((neg(g, t).mean(), t) for t in THEMES), reverse=True)
    ranks[clinic] = [t for _, t in sh].index("parking_wayfinding") + 1
    shares[clinic] = float(round(100 * neg(g, "parking_wayfinding").mean(), 1))
print("   parking rank within each clinic:", dict(sorted(ranks.items(), key=lambda x: x[1])),
      "| #1 in %d clinics" % list(ranks.values()).count(1))
print("   parking problem share by clinic (%):", dict(sorted(shares.items(), key=lambda x: -x[1])))
valet = u.sents.map(lambda ss: any(s.startswith("valet parking") for s in ss))
print("   clinics where valet parking was praised: %d of 12 -> %s" % (
    u[valet].clinic.nunique(), {k: int(v) for k, v in u[valet].clinic.value_counts().items()}))

# most common sentences among unique comments (contact/ID sentences excluded)
common = Counter()
for ss in u.sents:
    for s in set(ss):
        if an.match(s)[0][2] != "contact_info":
            common[re.sub(r"\$?\d[\d:,]*", "N", s)] += 1
print("   ten most common sentences (unique comments):")
for i, (s, n) in enumerate(common.most_common(10), 1):
    print("     %2d. %4d  %s" % (i, n, s))

# keyword frequency (what a quick skim of the file would show)
kw_park = u.comment.str.contains(r"park|estacion", case=False)
kw_wait = u.comment.str.contains(r"\bwait|esper", case=False)
print("   comments containing 'park'/'estacion': %d | containing 'wait'/'esper': %d" % (kw_park.sum(), kw_wait.sum()))

# 3. parking detail
print("\n3. Parking detail (unique comments)")
cnt, cnt_es = Counter(), Counter()
for _, r in u.iterrows():
    for s in {s for (t, p, s) in r.subs if t == "parking_wayfinding" and p == an.NEG}:
        cnt[s] += 1
        cnt_es[s] += r.language == "es"
for s, n in cnt.most_common():
    print("   problem %-26s %3d  (Spanish %d)" % (s, n, cnt_es[s]))
pk = neg(u, "parking_wayfinding")
print("   problem total %d (%.1f%%); praise %d; Spanish problem %d of %d (%.1f%%)" % (
    pk.sum(), 100 * pk.mean(), pos(u, "parking_wayfinding").sum(), neg(es, "parking_wayfinding").sum(), len(es),
    100 * neg(es, "parking_wayfinding").mean()))
print("   wait-time problems / parking problems = %.1fx" % (neg(u, "wait_time").sum() / pk.sum()))
