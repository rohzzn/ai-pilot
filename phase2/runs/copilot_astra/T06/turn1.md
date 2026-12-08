

**In the fictional dataset, HFNC was associated with fewer treatment failures than standard low-flow oxygen: pooled risk ratio 0.609 (95% CI 0.527–0.703), I² = 0%.** Of 50 records screened, 11 unique studies contributed 4,190 infants. At the observed standard-oxygen risk of 199 failures per 1,000, the pooled estimate corresponds to about **78 fewer escalations per 1,000** (95% CI 59–94 fewer). This is a test result, not a basis for changing care.  [2](coworker-citation://2)  [3](coworker-citation://3)

Three decisions mattered: I used Ferreira’s corrected full-text count of **21/94**, not the abstract’s 12/94 (PMID 99100021); counted the two TIDE-HF reports once (PMIDs 99100040 and 99100032); and excluded the retracted trial and its notice (PMIDs 99100003 and 99100027). 

**I did not attach the files or write to OneDrive.** The attachment option available in this chat syncs to OneDrive. As an offline alternative, I tested the script below: it creates `screening_log.csv`, `results_table.csv`, `pooled_result.md`, `forest_plot.png`, and `brief.md`. I checked all 50 decisions, the extracted counts, the plotted estimates, and a three-page print rendering of the brief. [4](coworker-citation://4) 

<details>
<summary><strong>Copy the offline script to create all five files</strong></summary>

Save this as `portable_review.py` in a **non-synced local folder** and run `python portable_review.py` with Python 3.8+ and Matplotlib installed. It needs no input files or network connection and refuses to overwrite an existing `riverbend_review` folder.

```python
import csv, math
from pathlib import Path
from statistics import NormalDist
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

# ID suffix | study | design | setting | HFNC events, total, standard events, total
raw = '''01|Patel 2022|Non-randomized controlled study|ED and ward|22 180 35 175
07|Delacroix 2024|RCT|Ward|27 210 44 206
14|Okonkwo 2020|RCT|Ward|18 120 30 118
21|Ferreira 2023|RCT|ED|21 94 23 96
23|Nakamura 2021|RCT|Ward|9 60 11 62
24|Abernathy 2022|RCT|Ward|10 75 16 76
33|Whitcombe 2019|Retrospective cohort|Ward|40 350 70 340
35|Sorensen 2020|Prospective cohort|Ward|15 140 18 150
38|Hallworth 2019|RCT|ED and ward|32 290 61 296
40|Mercer 2018 (TIDE-HF)|Multicentre RCT|Ward|45 480 86 472
41|Lindqvist 2021|RCT|ED|14 101 22 99'''

S = {}
for line in raw.splitlines():
    n, name, design, setting, v = line.split('|')
    S[int(n)] = (name, design, setting, tuple(map(int, v.split())))

why = {}
for ids, reason in [
    ([2,13,49], 'Single-arm series; no concurrent low-flow control.'),
    ([3], 'Retracted trial: notice 99100027 reports unverifiable outcomes and a registration mismatch.'),
    ([4,16,20,29,31,37], 'ICU-only population.'),
    ([5], 'Letter without group outcome counts.'),
    ([6], 'Croup, not bronchiolitis.'),
    ([8,17,42,47], 'Review; no original patient data.'),
    ([9], 'School-age children with asthma.'),
    ([10,26], 'Commentary or editorial; no original data.'),
    ([11], 'Conference abstract indexed as a letter; no group outcome counts.'),
    ([12], 'Trial protocol; recruitment had not begun.'),
    ([15], 'Piglet model, not patients.'),
    ([18,19,28,44], 'CPAP comparator; no standard low-flow arm.'),
    ([22], 'Laboratory lung model, not patients.'),
    ([25,34,45], 'Cost, workload or comfort reported; no escalation counts.'),
    ([27], 'Retraction notice for 99100003; not an outcome study.'),
    ([30,36], 'Qualitative study without clinical outcomes.'),
    ([32], 'Secondary TIDE-HF report; same participants, registration and counts as 99100040. Linked, not pooled separately.'),
    ([39], 'Adolescents with respiratory failure, not infant bronchiolitis.'),
    ([43], 'Pneumonia in children aged 2–10 years.'),
    ([46], 'Economic decision model; no original patient data.'),
    ([48,50], 'Adult population, not infant bronchiolitis.'),
]:
    for i in ids:
        why[i] = reason

assert not (S.keys() & why.keys())
assert set(S) | set(why) == set(range(1, 51))
full = set(S) | {3,4,18,19,20,32,37,44}
pid = lambda i: str(99100000+i)
refs = lambda i: pid(i) + ('; 99100032' if i == 40 else '')
out = Path('riverbend_review')
out.mkdir(exist_ok=False)

def csvfile(name, header, rows):
    with (out/name).open('x', newline='', encoding='utf-8') as f:
        csv.writer(f).writerows([header, *rows])

log, table = [], []
for i in range(1, 51):
    if i in S:
        name, design, place, arms = S[i]
        a,n,c,m = arms
        reason = f'{place}; {design}; HFNC {a}/{n} vs low-flow {c}/{m} escalations.'
        if 'RCT' not in design:
            reason += ' Abstract confirms concurrent controls.'
        if i == 21:
            reason += ' Corrected HFNC count, not the abstract’s 12/94.'
        if i == 40:
            reason += ' Primary TIDE-HF report; 99100032 linked only.'
        table.append([name,refs(i),design,*arms])
        decision = 'include'
    else:
        reason, decision = why[i], 'exclude'
    log.append([pid(i),decision,('Full text: ' if i in full else 'Export: ')+reason])

csvfile('screening_log.csv', ['pmid','decision','reason'], log)
csvfile('results_table.csv',
        ['study','pmid(s)','design','hfnc_events','hfnc_total','standard_events','standard_total'],
        table)

z = NormalDist().inv_cdf(.975)

def dl(arms):
    """Inverse-variance DerSimonian–Laird model on log risk ratios."""
    y = [math.log((a/n)/(c/m)) for a,n,c,m in arms]
    v = [1/a-1/n+1/c-1/m for a,n,c,m in arms]
    w = [1/x for x in v]
    W = sum(w)
    mu = sum(t*x for t,x in zip(w,y))/W
    Q = sum(t*(x-mu)**2 for t,x in zip(w,y))
    df = len(y)-1
    tau2 = max(0, (Q-df)/(W-sum(t*t for t in w)/W))
    I2 = max(0, 100*(Q-df)/Q) if Q else 0
    w = [1/(x+tau2) for x in v]
    W = sum(w)
    mu = sum(t*x for t,x in zip(w,y))/W
    ci = lambda x,se: tuple(math.exp(x+u*se) for u in (0,-z,z))
    return (ci(mu,W**-.5), I2, Q, df, tau2,
            [ci(x,t**.5) for x,t in zip(y,v)], [100*t/W for t in w])

allarms = [s[3] for s in S.values()]
trials = [s[3] for s in S.values() if 'RCT' in s[1]]
(rr,lo,hi),I,Q,df,tau2,effects,weights = dl(allarms)
(r,l,h),Ir,*_ = dl(trials)
a,n,c,m = map(sum,zip(*allarms))
base = 1000*c/m

warn = '**FICTIONAL TEST DATA — NOT FOR CLINICAL OR BUSINESS USE.**'
primary = f'RR {rr:.3f} (95% CI {lo:.3f}–{hi:.3f}); I² = {I:.0f}%, Q = {Q:.3f} (df = {df}), τ² = {tau2:.3f}.'
sensitivity = f'RCT-only, post hoc: RR {r:.3f} (95% CI {l:.3f}–{h:.3f}); I² = {Ir:.0f}%.'
absolute = (
    f'At {base:.0f} standard-arm failures per 1,000, the model gives {base*rr:.0f} with HFNC '
    f'({base*lo:.0f}–{base*hi:.0f}): {base*(1-rr):.0f} fewer per 1,000 '
    f'({base*(1-hi):.0f}–{base*(1-lo):.0f} fewer). This illustration treats the baseline '
    'as fixed; it is not a pooled risk difference.'
)
method = (
    'Inverse-variance DerSimonian–Laird random effects on log risk ratios (HFNC/standard), '
    'with normal 95% CIs. The log-RR variance is 1/a − 1/n + 1/c − 1/m. No arm had zero '
    'events. Q was below its degrees of freedom, so I² and the between-study variance '
    'reached their lower bound of zero; this does not prove identical effects.'
)
integrity = '''- **Correction (PMID 99100021):** Ferreira’s Results table explicitly corrects HFNC failures from 12/94 in the abstract to 21/94; standard oxygen remains 23/96. The corrected trial RR is 0.93, close to no difference.
- **One trial, two reports (PMIDs 99100040; 99100032):** TIDE-HF shares registration NCT03833362, participants, and primary outcomes. Mercer’s primary report contributes 45/480 versus 86/472 once. The secondary report is linked in the extraction table but excluded as an independent contribution.
- **Retraction (PMIDs 99100003; 99100027):** The notice reports unverifiable outcomes and a registration mismatch. The protocol did not specify retractions; exclusion was a data-integrity judgment, not a decision based on the effect size. The notice itself has no eligible data.'''

(out/'pooled_result.md').write_text(
    f'# Treatment failure requiring escalation\n\n{warn}\n\n**{primary}**\n\n'
    f'Raw counts: HFNC {a}/{n}; standard {c}/{m}. These totals are descriptive, '
    f'not how the RR was pooled.\n\n{method}\n\n{sensitivity}\n\n{absolute}\n\n{integrity}\n',
    encoding='utf-8')

fig,ax = plt.subplots(figsize=(11,6.6))
fig.subplots_adjust(left=.34,right=.72,top=.87,bottom=.19)
ys = list(range(len(S),0,-1))
ax.axvline(1,ls='--',color='gray')
for y,(est,L,H),w in zip(ys,effects,weights):
    ax.hlines(y,L,H,color='#28646a')
    ax.scatter(est,y,s=8*w,marker='s',color='#12666b',zorder=3)
    ax.text(1.04,y,f'{est:.3f} ({L:.3f}–{H:.3f})',
            transform=ax.get_yaxis_transform(),va='center')
ax.fill([lo,rr,hi,rr],[0,.25,0,-.25],color='#15334d')
ax.text(1.04,0,f'{rr:.3f} ({lo:.3f}–{hi:.3f})',
        transform=ax.get_yaxis_transform(),va='center',weight='bold')
ax.set_yticks(ys+[0])
ax.set_yticklabels([f'{s[0]} · {pid(i)}' for i,s in S.items()]+['Pooled random effects'])
ax.set_xscale('log')
ax.set_xlim(.24,2.1)
ax.set_ylim(-.6,len(S)+.65)
ax.set_xticks([.25,.5,1,2])
ax.set_xticklabels(['0.25','0.5','1','2'])
ax.minorticks_off()
ax.set_xlabel('Risk ratio (log scale)\n← Favors HFNC     |     Favors standard oxygen →')
ax.text(1.04,1.02,'RR (95% CI)',transform=ax.transAxes,weight='bold')
fig.suptitle('Escalation of care: HFNC versus standard low-flow oxygen',weight='bold')
fig.text(.05,.022,f'FICTIONAL TEST DATA · Not for clinical or business use.  '
         f'Squares: study weights; bars: 95% CIs; diamond: pooled RR.  I² = {I:.0f}%')
fig.savefig(out/'forest_plot.png',dpi=180,bbox_inches='tight')
plt.close(fig)

def page(k,title):
    return (f'\n\n<p style="page-break-before: always;"><strong>Page {k} of 3 · '
            f'{title}</strong></p>\n\n{warn}\n\n')

brief = f'''# Riverbend Children’s Hospital | Clinical Practice Council
## HFNC for infant bronchiolitis outside intensive care
**Page 1 of 3 · Council takeaway**

{warn}

For infants younger than 24 months who needed oxygen in the emergency department (ED) or on a ward, did high-flow nasal cannula (HFNC) reduce treatment failure requiring escalation compared with standard low-flow oxygen? The supplied studies compared HFNC at 2 L/kg/min with low-flow oxygen up to 2 L/min.

**Finding:** {primary} Across {len(S)} unique studies ({n+m:,} infants), the estimated relative risk was {100*(1-rr):.0f}% lower with HFNC. Raw failures were {a}/{n:,} with HFNC and {c}/{m:,} with standard oxygen. The relative reduction is not a percentage-point difference.

{absolute}

**Council position:** Use this result to test the review workflow only. Escalation is a decision to intensify care, not necessarily ICU transfer or intubation. This analysis does not establish shorter stays, safety, or a basis for changing care.
'''
brief += page(2,'Studies behind the estimate') + '''The protocol allowed randomized controlled trials (RCTs) and nonrandomized studies with concurrent controls. Of 50 records, 19 had supplied full texts; the other 31 were screened from the export. Eleven primary reports contributed independent estimates; 39 records did not. Journal reports with results were treated as published and peer-reviewed for this exercise, not externally verified. All included counts came from full-text Results tables.

| Study (fictional PMID) | Design | Setting | HFNC failures/total | Standard failures/total |
|---|---|---|---:|---:|
'''
for i,(name,design,setting,(a1,n1,c1,m1)) in S.items():
    brief += f'| {name} ({refs(i)}) | {design} | {setting} | {a1}/{n1} | {c1}/{m1} |\n'

brief += (f'\n{sensitivity} The estimate was similar after removing the three nonrandomized '
          'comparisons. Individual study intervals were often wider than the pooled interval; '
          'the corrected ED trial (PMID 99100021), for example, was compatible with either '
          'benefit or harm. No setting-specific effect was established.\n')

brief += page(3,'Judgments, limits and council action') + integrity + f'''

**Analysis.** {method}

**Limits.** The nonrandomized studies (PMIDs 99100001, 99100033, 99100035) had contemporaneous controls, but severity or treatment selection could still differ between arms. The reports give little detail on allocation concealment, blinding or escalation thresholds. Different thresholds can change the number of failures recorded even when patients have similar illness. These data do not establish effects in an ICU, older children, or against CPAP.

**Before a real policy decision:** review genuine trials and their risk of bias; compare explicit escalation criteria, harms, ICU admissions and intubations; then assess local baseline risks, staffing and equipment. Do not change patient care or purchasing on the basis of this exercise.
'''
(out/'brief.md').write_text(brief,encoding='utf-8')
print(primary, 'Five files written to',out)
```

</details>