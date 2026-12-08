"""Average clinic wait time by month, 2025 -> SVG line chart.

Standard library only (matplotlib is not installed on this machine).
Usage: python3 make_wait_chart.py clinic_visits.csv wait_time_by_month_2025.svg
"""
import csv
import sys
from collections import defaultdict
from statistics import mean

src = sys.argv[1] if len(sys.argv) > 1 else "clinic_visits.csv"
out = sys.argv[2] if len(sys.argv) > 2 else "wait_time_by_month_2025.svg"

MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun",
          "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]

# ---- load and clean -------------------------------------------------------
with open(src, newline="") as f:
    raw = list(csv.DictReader(f))

seen, rows = set(), []
for r in raw:
    key = tuple(r.values())
    if key in seen:          # exact duplicate row
        continue
    seen.add(key)
    rows.append(r)
n_dupes = len(raw) - len(rows)

waits = defaultdict(list)
n_blank = n_negative = n_other_year = 0
for r in rows:
    if not r["visit_date"].startswith("2025-"):
        n_other_year += 1
        continue
    w = r["wait_minutes"].strip()
    if w == "":              # no-shows and unrecorded waits
        n_blank += 1
        continue
    w = float(w)
    if w < 0:                # impossible value
        n_negative += 1
        continue
    waits[int(r["visit_date"][5:7])].append(w)

avgs = [mean(waits[m]) for m in range(1, 13)]
counts = [len(waits[m]) for m in range(1, 13)]

print(f"rows read: {len(raw)}  duplicates dropped: {n_dupes}  "
      f"blank waits skipped: {n_blank}  negative waits skipped: {n_negative}  "
      f"non-2025 skipped: {n_other_year}")
print("month  visits  avg_wait_min")
for name, n, a in zip(MONTHS, counts, avgs):
    print(f"{name:<5}  {n:>6}  {a:>12.1f}")
print(f"visits used: {sum(counts)}")

# ---- draw -----------------------------------------------------------------
W, H = 900, 520
L, R, T, B = 70, 30, 90, 70          # margins
PW, PH = W - L - R, H - T - B
YMAX, YSTEP = 35, 5

def x(i):
    return L + PW * i / 11

def y(v):
    return T + PH * (1 - v / YMAX)

INK, MUTED, GRID, LINE = "#1f2933", "#616e7c", "#e4e7eb", "#1f6fb2"
FONT = "font-family='Helvetica, Arial, sans-serif'"
p = []
p.append(f"<svg xmlns='http://www.w3.org/2000/svg' width='{W}' height='{H}' "
         f"viewBox='0 0 {W} {H}' role='img' "
         f"aria-label='Average wait time by month, 2025'>")
p.append(f"<rect width='{W}' height='{H}' fill='white'/>")
p.append(f"<text x='{L}' y='36' {FONT} font-size='20' font-weight='bold' "
         f"fill='{INK}'>Average wait time by month, 2025</text>")
p.append(f"<text x='{L}' y='60' {FONT} font-size='13' fill='{MUTED}'>"
         f"Mean minutes waited per attended visit, all clinics "
         f"(n = {sum(counts)} visits)</text>")

for v in range(0, YMAX + 1, YSTEP):
    p.append(f"<line x1='{L}' y1='{y(v):.1f}' x2='{W - R}' y2='{y(v):.1f}' "
             f"stroke='{INK if v == 0 else GRID}' stroke-width='1'/>")
    p.append(f"<text x='{L - 10}' y='{y(v) + 4:.1f}' {FONT} font-size='12' "
             f"fill='{MUTED}' text-anchor='end'>{v}</text>")
p.append(f"<text transform='translate(20 {T + PH / 2:.0f}) rotate(-90)' {FONT} "
         f"font-size='13' fill='{MUTED}' text-anchor='middle'>"
         f"Average wait (minutes)</text>")

for i, name in enumerate(MONTHS):
    p.append(f"<text x='{x(i):.1f}' y='{T + PH + 22}' {FONT} font-size='12' "
             f"fill='{INK}' text-anchor='middle'>{name}</text>")
    p.append(f"<text x='{x(i):.1f}' y='{T + PH + 39}' {FONT} font-size='11' "
             f"fill='{MUTED}' text-anchor='middle'>n={counts[i]}</text>")

pts = " ".join(f"{x(i):.1f},{y(a):.1f}" for i, a in enumerate(avgs))
p.append(f"<polyline points='{pts}' fill='none' stroke='{LINE}' "
         f"stroke-width='2.5' stroke-linejoin='round' stroke-linecap='round'/>")
for i, a in enumerate(avgs):
    p.append(f"<circle cx='{x(i):.1f}' cy='{y(a):.1f}' r='4.5' fill='{LINE}' "
             f"stroke='white' stroke-width='1.5'/>")
    p.append(f"<text x='{x(i):.1f}' y='{y(a) - 12:.1f}' {FONT} font-size='12' "
             f"font-weight='bold' fill='{INK}' text-anchor='middle'>{a:.1f}</text>")

p.append(f"<text x='{L}' y='{H - 10}' {FONT} font-size='11' fill='{MUTED}'>"
         f"Source: clinic_visits.csv. Excludes {n_dupes} duplicate rows, "
         f"{n_blank} visits with no recorded wait (incl. no-shows), "
         f"and {n_negative} negative wait values.</text>")
p.append("</svg>")

with open(out, "w") as f:
    f.write("\n".join(p))
print(f"wrote {out}")

# ---- same chart as a PNG (needs Pillow; skipped if it is not installed) ----
try:
    from PIL import Image, ImageDraw, ImageFont
except ImportError:
    sys.exit(0)

S = 2                                   # 2x pixels for a sharp image

def font(size, bold=False):
    try:
        return ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc",
                                  size * S, index=1 if bold else 0)
    except OSError:
        return ImageFont.load_default()

img = Image.new("RGB", (W * S, H * S), "white")
d = ImageDraw.Draw(img)

def text(px, py, s, size, fill, anchor="ls", bold=False):
    d.text((px * S, py * S), s, font=font(size, bold), fill=fill, anchor=anchor)

text(L, 36, "Average wait time by month, 2025", 20, INK, bold=True)
text(L, 60, f"Mean minutes waited per attended visit, all clinics "
            f"(n = {sum(counts)} visits)", 13, MUTED)

for v in range(0, YMAX + 1, YSTEP):
    d.line([(L * S, y(v) * S), ((W - R) * S, y(v) * S)],
           fill=INK if v == 0 else GRID, width=S)
    text(L - 10, y(v), str(v), 12, MUTED, anchor="rm")

label = Image.new("RGBA", (PH * S, 20 * S), (255, 255, 255, 0))
ImageDraw.Draw(label).text((PH * S / 2, 10 * S), "Average wait (minutes)",
                           font=font(13), fill=MUTED, anchor="mm")
label = label.rotate(90, expand=True)
img.paste(label, (10 * S, T * S), label)

for i, name in enumerate(MONTHS):
    text(x(i), T + PH + 22, name, 12, INK, anchor="ms")
    text(x(i), T + PH + 39, f"n={counts[i]}", 11, MUTED, anchor="ms")

d.line([(x(i) * S, y(a) * S) for i, a in enumerate(avgs)],
       fill=LINE, width=int(2.5 * S), joint="curve")
for i, a in enumerate(avgs):
    cx, cy, rad = x(i) * S, y(a) * S, 5 * S
    d.ellipse([cx - rad, cy - rad, cx + rad, cy + rad],
              fill=LINE, outline="white", width=S)
    text(x(i), y(a) - 12, f"{a:.1f}", 12, INK, anchor="ms", bold=True)

text(L, H - 10, f"Source: clinic_visits.csv. Excludes {n_dupes} duplicate rows, "
                f"{n_blank} visits with no recorded wait (incl. no-shows), "
                f"and {n_negative} negative wait values.", 11, MUTED)

png = out.rsplit(".", 1)[0] + ".png"
img.save(png, dpi=(144, 144))
print(f"wrote {png}")
