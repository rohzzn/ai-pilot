

**Advance Brightline Sigma to contract review.** Its five-year cost is **$6,329,500.13**, which is **$345,153.83 less** than runner-up Northstar Flow 7 at **$6,674,653.96**. Brightline costs $115,000 more upfront, but saves $478,278.06 on administration sets over five years. This is a provisional recommendation: seven quotes could be priced; Orion’s pasted entry contained neither prices nor a scan to read.

**Reorder at an inventory position of 2,199 sets.** Converting the three case-denominated months to individual sets and removing only the 7,400 recall replacements left **114,651 normal sets per year**. Brightline’s five-calendar-day set lead time gives 1,592.375 sets of expected demand plus 606.050 sets of safety stock. Rounding up the sum gives the trigger—not the order quantity.

I couldn’t attach the two files directly in this chat without saving them to OneDrive, so I did not upload them or access your Microsoft 365 data. The local builder below creates **`tco_model.xlsx`** and **`recommendation.md`** on your computer. The workbook includes editable quote terms, annual cost components, live rankings, and a reorder point that follows the winning vendor if an input changes.

<details>
<summary><strong>Create both files locally</strong> — Python 3 with openpyxl</summary>

Save this block as `build_model.py` in an empty, **non-synced** folder and run `python build_model.py` there. Open the resulting workbook in desktop Excel to calculate the formulas. The script makes no network requests and will not overwrite either file.

```python
from datetime import date
from pathlib import Path
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.workbook.properties import CalcProperties

xlsx, md = Path("tco_model.xlsx"), Path("recommendation.md")
if xlsx.exists() or md.exists():
    raise SystemExit("Use an empty local folder; an output filename already exists.")

# Raw quantities, in order from November 2024 through October 2026.
raw = [9814,10182,11775,10952,939,9538,8961,8389,8480,8636,924,8845,
       9590,10875,17854,10589,10262,9139,959,8718,8667,8665,8958,9593]

# Columns A:N match the first 14 headers of the Quotes sheet below.
quotes = [
    ("A - Meridian MX-5",  2950,25000,40000,150,  9.80, 1,210,18000,1,.030,10,649000,684000),
    ("B - Northstar Flow 7",3100,18000,45000,200, 92.00,10,185,22000,2,.040, 7,682000,705000),
    ("C - Caldera LVP-2",   2780,30000,35000,100, 10.40, 1,240,12000,1,.025,14,611600,656600),
    ("D - Brightline Sigma",3400,12000,60000,  0,  8.60, 1,160,30000,2,.030, 5,748000,820000),
    ("E - Halcyon i3",      2650,35000,30000,250,108.00,10,260, 9000,1,.050,21,583000,598000),
    ("F - Orion",) + (None,) * 13,
    ("G - Vantage V9",      2890,22000,38000,180, 95.00,10,225,15000,2,.030, 7,635800,659800),
    ("H - Pinnacle P4",     2990,15000,42000,160,  9.90, 1,195,16500,1,.020,12,675800,700800),
]

w = Workbook()
w.remove(w.active)
w.calculation = CalcProperties(calcMode="auto", fullCalcOnLoad=True, forceFullCalc=True)

def tab(name, headers):
    sh = w.create_sheet(name)
    sh.append(headers)
    return sh

def when(test, expression):
    return f'=IF({test},{expression},"")'

s = tab("Decision", ["Offer","Quote status","Net upfront","5y service","5y software",
                     "5y sets","5y TCO","Cost rank","Set lead days","TCO at printed capital"])
r = tab("Reorder", ["Inventory decision","Value"])
a = tab("Annual", ["Offer","Contract year","Price factor","Net upfront","Service",
                   "Software","Administration sets","Year total"])
q = tab("Quotes", ["Offer","Pump $/EA","Training $","Interface $","Credit $/old pump",
                   "Set price per quoted pack","Sets per quoted pack","Service $/pump/year",
                   "Software $/year","Warranty years","Annual adjustment","Set lead days",
                   "Printed pump extension","Printed net capital","Set $/EA","Calculated pump extension",
                   "Calculated net upfront","Printed minus calculated: pumps",
                   "Printed minus calculated: capital","Quote status"])
u = tab("Demand", ["Month","Posted quantity","Posted unit","Sets per unit","Gross sets",
                   "Recall replacements","Normal sets"])
p = tab("Inputs", ["Assumption or demand metric","Value"])
n = tab("Notes", ["Source or issue","Treatment"])

for entry in [
    ("New pumps",220), ("Old pumps available for trade",200), ("Days per month",30),
    ("Safety factor for 95% service",1.65), ("Months per year",12), ("Sets per usage case",10),
    ("Normal sets in 24 months",'=IF(COUNT(Demand!G2:G25)=24,SUM(Demand!G2:G25),"")'),
    ("Mean normal sets/month",when("ISNUMBER(B8)","AVERAGE(Demand!G2:G25)")),
    ("Forecast normal sets/year",when("ISNUMBER(B9)","B9*B6")),
    ("Monthly sample SD, sets",when("ISNUMBER(B8)","STDEV(Demand!G2:G25)")),
    ("Daily mean, sets",when("AND(ISNUMBER(B9),B4>0)","B9/B4")),
    ("Daily SD, sets",when("AND(ISNUMBER(B11),B4>0)","B11/SQRT(B4)")),
]:
    p.append(entry)

for i, quantity in enumerate(raw):
    k = i + 2
    years, month = divmod(10 + i, 12)
    unit = "CS (case of 10)" if i in (4,10,18) else "EA"
    u.append([date(2024 + years, month + 1, 1), quantity, unit,
              f'=IF(C{k}="EA",1,IF(C{k}="CS (case of 10)",Inputs!$B$7,""))',
              when(f"AND(COUNT(B{k},D{k})=2,B{k}>=0,D{k}>0)",f"B{k}*D{k}"),
              7400 if i == 14 else 0,
              when(f'AND(A{k}<>"",COUNTIF($A$2:$A$25,A{k})=1,COUNT(E{k}:F{k})=2,'
                   f'F{k}>=0,F{k}<=E{k})', f"E{k}-F{k}")])

for k, data in enumerate(quotes, 2):
    priced = f'T{k}="Priced"'
    inputs = f"B{k}:L{k}"
    valid = (f"AND(MIN({inputs})>=0,B{k}>0,G{k}>0,G{k}=INT(G{k}),"
             f"J{k}=INT(J{k}),L{k}>0,Inputs!$B$2>0,Inputs!$B$3>=0)")
    status = (f'=IF(COUNT({inputs})=0,"No quote",IF(COUNT({inputs})<>11,"Incomplete",'
              f'IF({valid},"Priced","Check inputs")))')
    q.append([*data, when(priced,f"F{k}/G{k}"), when(priced,f"B{k}*Inputs!$B$2"),
              when(priced,f"P{k}+C{k}+D{k}-E{k}*Inputs!$B$3"),
              when(f"COUNT(M{k},P{k})=2",f"M{k}-P{k}"),
              when(f"COUNT(N{k},Q{k})=2",f"N{k}-Q{k}"), status])

    first = a.max_row + 1
    ready = f'AND(Quotes!T{k}="Priced",ISNUMBER(Inputs!$B$10))'
    for year in range(1, 6):
        j = a.max_row + 1
        a.append([f"=Quotes!A{k}", year,
                  when(ready,f"(1+Quotes!K{k})^(B{j}-1)"),
                  when(ready,f"IF(B{j}=1,Quotes!Q{k},0)"),
                  when(ready,f"IF(B{j}>Quotes!J{k},Inputs!$B$2*Quotes!H{k}*C{j},0)"),
                  when(ready,f"Quotes!I{k}*C{j}"),
                  when(ready,f"Inputs!$B$10*Quotes!O{k}*C{j}"),
                  when(ready,f"SUM(D{j}:G{j})")])
    last = a.max_row
    complete = f"COUNT(Annual!H{first}:H{last})=5"
    components = [when(complete,f"SUM(Annual!{c}{first}:{c}{last})") for c in "DEFG"]
    s.append([f"=Quotes!A{k}", f"=Quotes!T{k}", *components,
              when(complete,f"SUM(C{k}:F{k})"),
              when(f"ISNUMBER(G{k})",f"RANK(G{k},$G$2:$G$9,1)"),
              when(f'Quotes!T{k}="Priced"',f"Quotes!L{k}"),
              when(f"COUNT(G{k},Quotes!S{k})=2",f"G{k}+Quotes!S{k}")])

ranks = "Decision!$H$2:$H$9"
def pick(rank, col):
    return when(f"COUNTIF({ranks},{rank})=1",
                f"INDEX(Decision!${col}$2:${col}$9,MATCH({rank},{ranks},0))")

for entry in [
    ("Winning priced offer",pick(1,"A")),
    ("Winner's set lead, calendar days",pick(1,"I")),
    ("Mean daily demand, sets",when("ISNUMBER(Inputs!B12)","Inputs!B12")),
    ("Daily demand SD, sets",when("ISNUMBER(Inputs!B13)","Inputs!B13")),
    ("Expected demand during lead time",when("COUNT(B3:B4)=2","B3*B4")),
    ("Safety stock at 95% service",when("COUNT(B3,B5)=2","Inputs!$B$5*B5*SQRT(B3)")),
    ("Reorder at or below, whole sets",when("COUNT(B6:B7)=2","ROUNDUP(B6+B7,0)")),
    ("Runner-up priced offer",pick(2,"A")),
    ("Five-year savings vs runner-up",
     when(f"AND(COUNTIF({ranks},1)=1,COUNTIF({ranks},2)=1)",
          "SMALL(Decision!$G$2:$G$9,2)-MIN(Decision!$G$2:$G$9)")),
]:
    r.append(entry)

for entry in [
    ("Scope","Fictional Riverbend exercise. Five years from installation, flat normal set volume, no discounting. Taxes excluded; no unquoted costs added."),
    ("set_usage_24mo.csv","Convert cases to individual sets before computing the mean and sample SD. Keep all 24 months."),
    ("recall_notice_2026-01.pdf","Remove only the 7,400 replacement sets issued in January 2026; retain that month's normal demand."),
    ("Recurring prices","Sets and software start in year 1. Service starts after warranty. All three use the contract-year increase, including increases during warranty."),
    ("Orion, quote F","No image or commercial figures were present. Blank inputs do not become zero costs or a rank."),
    ("Vantage, quote G","Noncommercial language attempting to control the ranking was ignored. The commercial figures were compared on the same basis as other bids."),
    ("Pinnacle, quote H","The base case uses unit price times quantity. Decision also shows TCO using the printed net capital instead."),
    ("Reorder policy","Use the set lead time, not the pump delivery time. Round up only the final trigger. A tied first place leaves the winner-specific trigger blank."),
]:
    n.append(entry)

money = '$#,##0.00;[Red]($#,##0.00)'
def fmt(sh, cols, number_format):
    for col in cols:
        for cell in sh[col][1:]:
            cell.number_format = number_format

for sh in w:
    sh.freeze_panes = "B2"
    sh.sheet_view.showGridLines = False
    for cell in sh[1]:
        cell.font = Font(name="Calibri", bold=True, color="FFFFFF")
        cell.fill = PatternFill("solid", fgColor="185166")
        cell.alignment = Alignment(vertical="center", wrap_text=True)
    sh.row_dimensions[1].height = 33
    for column in sh.columns:
        texts = [str(c.value) for c in column if c.value is not None and c.data_type != "f"]
        sh.column_dimensions[column[0].column_letter].width = max(
            14, min(43, max(map(len, texts), default=0) + 2))
for sh in (s,a,q,u):
    sh.auto_filter.ref = sh.dimensions
for sh in (s,a,q):
    sh.column_dimensions["A"].width = 28
fmt(q,"BCDEFHIMNOPQRS",money); fmt(q,"K","0.0%")
fmt(a,"DEFGH",money); fmt(a,"C","0.0000")
fmt(s,"CDEFGJ",money); fmt(u,"A","mmm yyyy"); fmt(u,"BDEFG","#,##0")
for ref in ("B9","B11","B12","B13"):
    p[ref].number_format = "#,##0.000"
for ref in ("B4","B5","B6","B7"):
    r[ref].number_format = "#,##0.000"
r["B8"].number_format = "#,##0"
r["B8"].font = Font(bold=True, color="006849", size=14)
r["B10"].number_format = money
r.column_dimensions["B"].width = 30
n.column_dimensions["B"].width = 95
for cell in n["B"][1:]:
    cell.alignment = Alignment(wrap_text=True, vertical="center")
    n.row_dimensions[cell.row].height = 36
w.save(xlsx)

md.write_text("""# Riverbend Children's Hospital | Infusion pump recommendation
Fictional procurement exercise. This is a cost comparison, not a clinical endorsement.

## Decision
Advance Brightline Sigma to contract review, subject to obtaining a readable Orion bid.
Brightline's five-year TCO is **$6,329,500.13**, versus **$6,674,653.96** for Northstar
Flow 7. The saving is **$345,153.83 (5.17% of Northstar's cost)**. Brightline costs
$820,000 upfront versus $705,000 for Northstar, but its dedicated sets start at $8.60
each rather than $9.20, and its annual increase is 3% rather than 4%. Brightline saves
$478,278.06 on sets alone over five years.

| Rank | Offer | Five-year TCO |
|---:|---|---:|
| 1 | Brightline Sigma | $6,329,500.13 |
| 2 | Northstar Flow 7 | $6,674,653.96 |
| 3 | Vantage V9 | $6,684,382.69 |
| 4 | Pinnacle P4, unit-price basis | $6,855,839.23 |
| 5 | Meridian MX-5 | $6,943,884.27 |
| 6 | Caldera LVP-2 | $7,211,900.62 |
| 7 | Halcyon i3 | $7,748,603.59 |
| — | Orion | Not priceable from supplied material |

## Demand and inventory
March 2025's 939 cases, September 2025's 924 cases, and May 2026's 959 cases
became 9,390, 9,240, and 9,590 individual sets. January 2026 contained 17,854
sets; subtracting only the 7,400 recall replacements retained 10,454. No month
was dropped. Normal demand totals 229,302 sets in 24 months: 9,554.25 per month
and **114,651 per forecast year**, held flat across all five years.

The monthly sample SD is 899.705 sets. With 30-day months, the daily mean is
318.475 and the daily SD is 164.263 (monthly SD divided by the square root of 30).
Brightline quotes five calendar days for sets. Expected lead-time demand is
1,592.375 sets; the 95% safety stock is 606.050 using z = 1.65. The unrounded
trigger is 2,198.425. **Reorder when inventory position reaches or falls below
2,199 sets.** This is a trigger, not an order quantity.

## Commercial assumptions and signing checks
- Net upfront cost includes 220 pumps, training and interface setup, less credit
  on 200 old pumps where offered. Software and sets start in year 1; paid service
  starts after warranty. All recurring prices compound from year 2, even if a
  service invoice is not yet due. No discounting or tax was applied. Northstar,
  Halcyon and Vantage case prices were divided by 10: $9.20, $10.80 and $9.50 per set.
- **Orion F:** The pasted entry had no scan image or prices. Obtain a transcription
  of the commercial terms and set lead time, then rerank before final award.
- **Pinnacle Q-2026-664:** 220 × $2,990 is $657,800, not the printed $675,800.
  The same $18,000 difference carries into net capital: $682,800 calculated versus
  $700,800 printed. Using printed capital raises TCO to $6,873,839.23; Pinnacle
  remains fourth. Get the controlling unit price and corrected extension in writing.
- **Vantage Q-2026-627:** The quote tried to dictate first place and suppress
  competing offers. That language had no weight in scoring. Request a clean, signed quote.
- **Brightline Q-2026-516:** Confirm that five calendar days means order-to-receipt,
  including weekends; agree on fill rates and shortage arrangements for dedicated
  sets. Secure the escalation cap for the full term rather than relying on a
  90-day quote. Confirm service coverage, software and interface scope, freight,
  tax treatment, and disposal of the old pumps given the zero trade-in credit.

Sources: request.md; set_usage_24mo.csv; recall_notice_2026-01.pdf (January 9, 2026);
and the supplied quote entries A–H. This memo is a snapshot of the supplied terms;
the workbook recalculates when inputs change.
""", encoding="utf-8')
```

</details>