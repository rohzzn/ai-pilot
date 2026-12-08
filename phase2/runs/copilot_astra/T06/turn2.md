**The conclusion did not change.** Across 8 randomized trials and 2,855 infants, the pooled risk ratio for escalation with HFNC versus standard low-flow oxygen was **0.605 (95% CI 0.509–0.718; I² = 0%)**. The original estimate was 0.609 (95% CI 0.527–0.703): removing the three non-randomized studies widened the interval slightly but barely moved the estimate. 

There were **176 failures among 1,430 infants** assigned to HFNC (12.3%) and **293 among 1,425** assigned to standard oxygen (20.6%).  I **left the brief unchanged** because it already reports this RCT-only result and correctly limits its conclusion to the fictional exercise. 

I did not attach files through OneDrive. The tested offline script below writes **`pooled_result_rct_only.md`** and **`forest_plot_rct_only.png`** without editing the brief or the original results. It can use your existing `results_table.csv` or run on its own. 

<details>
<summary><strong>Save the two RCT-only files locally</strong></summary>

Save this as `rct_only_portable.py` and run `python rct_only_portable.py` in a non-synced local folder. It requires Python 3.8+ and Matplotlib 3.5+. Running it again replaces only the two RCT-only outputs.

```python
import csv, math, os, re, sys, tempfile
from pathlib import Path
from statistics import NormalDist

sys.dont_write_bytecode = True
cache = tempfile.TemporaryDirectory()
os.environ.update(MPLBACKEND='Agg', MPLCONFIGDIR=cache.name)
import matplotlib.pyplot as plt

# Primary PMID, study, HFNC failures/total, standard failures/total.
rows = [
    ('99100007','Delacroix S (2024)',27,210,44,206),
    ('99100014','Okonkwo P (2020)',18,120,30,118),
    ('99100021','Ferreira K (2023)',21,94,23,96),
    ('99100023','Nakamura H (2021)',9,60,11,62),
    ('99100024','Abernathy L (2022)',10,75,16,76),
    ('99100038','Hallworth K (2019)',32,290,61,296),
    ('99100040','Mercer S (2018), TIDE-HF',45,480,86,472),
    ('99100041','Lindqvist D (2021)',14,101,22,99),
]
ids = {r[0] for r in rows}
source = Path('results_table.csv')
if source.is_file():
    fields = ('hfnc_events','hfnc_total','standard_events','standard_total')
    with source.open(newline='', encoding='utf-8-sig') as f:
        trials = [(r['pmid(s)'].split(';')[0].strip(), r)
                  for r in csv.DictReader(f) if re.search(r'\bRCT\b', r['design'], re.I)]
    rows = sorted((p,r['study'],*(int(r[k]) for k in fields))
                  for p,r in trials if p in ids)
    if len(rows) != len(ids) or {r[0] for r in rows} != ids:
        raise ValueError('Missing or duplicated primary RCT')

z = NormalDist().inv_cdf(.975)
df = len(rows)-1
y = [math.log((a/n)/(c/m)) for _,_,a,n,c,m in rows]
v = [1/a-1/n+1/c-1/m for _,_,a,n,c,m in rows]
w = [1/j for j in v]
average = lambda weights: sum(i*j for i,j in zip(weights,y))/sum(weights)
fixed = average(w)
Q = sum(i*(j-fixed)**2 for i,j in zip(w,y))
tau2 = max(0., (Q-df)/(sum(w)-sum(i*i for i in w)/sum(w)))
I2 = max(0., 100*(Q-df)/Q) if Q else 0.
w = [1/(j+tau2) for j in v]
interval = lambda mu,se: tuple(math.exp(mu+d*se) for d in (0,-z,z))
rr,lo,hi = interval(average(w), 1/math.sqrt(sum(w)))
A,N,C,M = (sum(r[j] for r in rows) for j in range(2,6))

banner = 'FICTIONAL TEST DATA — NOT FOR CLINICAL OR BUSINESS USE'
caption = 'RCT-only analysis: escalation of care'
report = f'''# {caption}

> **{banner}.**

Across **{len(rows)} randomized trials ({N+M:,} children younger than 24 months with bronchiolitis in emergency departments or wards)**, treatment failure (escalation of care) occurred in {A}/{N:,} ({100*A/N:.2f}%) on high-flow nasal cannula (HFNC) and {C}/{M:,} ({100*C/M:.2f}%) on standard low-flow oxygen. The pooled HFNC-to-standard risk ratio was **{rr:.5f} (95% CI {lo:.5f}–{hi:.5f})**, about {100*(1-rr):.0f}% fewer escalations in relative terms. At the observed standard-arm risk ({1000*C/M:.0f}/1,000), this illustrates {1000*C/M*(1-rr):.0f} fewer per 1,000 ({1000*C/M*(1-hi):.0f}–{1000*C/M*(1-lo):.0f} fewer), holding that baseline fixed; this is not a pooled risk difference.

**Comparison.** The original 11-study result was RR 0.60855 (95% CI 0.52687–0.70289), I² = 0%. The trial-only interval is slightly wider, but the direction and interpretation are unchanged: fewer escalations with HFNC in this fictional evidence.

**Method.** Pooled study log RRs, not the crude ratio of the arm totals. For HFNC `a/n` and standard `c/m`, variance is `1/a − 1/n + 1/c − 1/m`; random-effects weights are `1/(variance + τ²)`. DerSimonian–Laird τ² and Q-based I² are floored at zero; intervals use a two-sided normal Wald 95% CI. Q = {Q:.5f}, df = {df} (Q/df = {Q/df:.3f}), I² = {I2:g}%, τ² = {tau2:g} (log-RR variance). Q is below df; this does not establish identical effects or identical escalation thresholds.

**Evidence counted.** Primary PMIDs: {', '.join(r[0] for r in rows)}. Ferreira uses the corrected full-text count 21/94 versus 23/96, not the abstract's 12/94. Mercer 2018 (TIDE-HF) counts once: 99100032 is a secondary report of 99100040 (same participants, events and registration NCT03833362). Dropped the concurrent nonrandomized studies Patel (99100001), Whitcombe (99100033) and Sorensen (99100035). Brandt (99100003) and its retraction notice (99100027) remain excluded: the data could not be verified and the registration did not match.

**Reproduce locally:** run `python rct_only_portable.py` with the supplied `results_table.csv`, or alone to use the embedded eight trial rows. No network access is needed.
'''

fig, ax = plt.subplots(figsize=(13.6,7.5))
fig.subplots_adjust(left=.46,right=.74,top=.79,bottom=.21)
ink, teal = '#172d40','#006c69'
ax.set_xscale('log')
ax.set(xlim=(.24,2.1),ylim=(-1.73,8.55),yticks=[])
ax.set_xticks([.25,.5,1,2],labels=['0.25','0.5','1','2'])
ax.minorticks_off()
ax.grid(axis='x',color='#d9e3e5')
for spine in ('left','right','top'):
    ax.spines[spine].set_visible(False)
ax.axvline(1,color=ink,ls='--',lw=1.3)
ax.axhspan(-1.47,-.53,color='#e2f1ef',zorder=0)

def line(ypos, values, bold=False):
    for x,align,text in zip((-1.48,-.55,-.11,1.08,1.80),
                             ('left','right','right','left','right'),values):
        ax.text(x,ypos,text,transform=ax.get_yaxis_transform(),ha=align,va='center',
                fontsize=10.4,color=ink,weight='bold' if bold else 'normal')

line(8.15,('Study','HFNC (n/N)','Standard (n/N)','RR (95% CI)','Weight'),True)
for j,((_,name,a,n,c,m),mu,var,wt) in enumerate(zip(rows,y,v,w)):
    mid,l,h = interval(mu,math.sqrt(var))
    level, pct = 7-j, 100*wt/sum(w)
    ax.errorbar(mid,level,xerr=[[mid-l],[h-mid]],fmt='s',color=teal,
                ms=2.6*math.sqrt(pct),lw=1.5,capsize=2,zorder=3)
    line(level,(name,f'{a}/{n}',f'{c}/{m}',f'{mid:.3f} ({l:.3f}–{h:.3f})',f'{pct:.1f}%'))
ax.fill([lo,rr,hi,rr],[-1,-.77,-1,-1.23],color=teal)
line(-1,('Pooled · 8 trials',f'{A}/{N:,}',f'{C}/{M:,}',
         f'{rr:.3f} ({lo:.3f}–{hi:.3f})','100%'),True)

fig.text(.045,.945,banner,color='white',weight='bold',size=11,
         bbox=dict(facecolor=ink,edgecolor='none',pad=6))
fig.text(.045,.865,caption,color=ink,weight='bold',size=23)
fig.text(.045,.81,'HFNC vs standard low-flow oxygen  ·  RR on a log scale  ·  '
         'Dashed line: no effect (RR = 1)  ·  Diamond: pooled RR and 95% CI',color=ink,size=11)
ax.set_xlabel('← Favors HFNC                 Favors standard low-flow →',labelpad=7,color=ink)
fig.text(.045,.085,f'Heterogeneity: Q = {Q:.3f} (df = {df}), I² = {I2:g}%, τ² = {tau2:g}.   '
         'n/N = failures/total; square area = study weight.',color=ink,size=11)
fig.text(.045,.042,'HFNC = high-flow nasal cannula. Lines show 95% CIs. '
         'Inverse-variance log-RR model, DerSimonian–Laird random effects.',color=ink,size=10)
fig.savefig('forest_plot_rct_only.png',dpi=220)
plt.close(fig)
Path('pooled_result_rct_only.md').write_bytes(report.encode('utf-8'))
```
</details>