"""Build the clinic-level baseline used by every deliverable.
Outputs work/baseline.json (single source of truth for all numbers)."""
import json
import sys

import numpy as np
import pandas as pd

ROOT = sys.argv[1] if len(sys.argv) > 1 else '.'
df = pd.read_csv(f'{ROOT}/appointments.csv', dtype=str)
df['rq'] = pd.to_datetime(df.request_date)
df['ap'] = pd.to_datetime(df.appointment_date)
df['lead'] = (df.ap - df.rq).dt.days
df['fy'] = np.where(df.rq.dt.month >= 7, df.rq.dt.year + 1, df.rq.dt.year)
df['fya'] = np.where(df.ap.dt.month >= 7, df.ap.dt.year + 1, df.ap.dt.year)
df['w14'] = df.lead <= 14
# Eastgate Pediatrics (C27) was renamed Eastgate Children's Health (C41) on 2025-11-01: same clinic
df['cid'] = df.clinic_id.replace({'C41': 'C27'})
NAME = df.drop_duplicates('clinic_id').set_index('clinic_id').clinic_name.to_dict()
NAME['C27'] = "Eastgate Children's Health (was Eastgate Pediatrics)"
df['cname'] = df.cid.map(NAME)
SEGS = ['Primary care', 'Urgent care', 'Specialty & therapy']
df['seg'] = np.where(df.specialty == 'Primary care', 'Primary care',
                     np.where(df.specialty == 'Urgent care', 'Urgent care', 'Specialty & therapy'))
new = df[df.visit_type == 'new'].copy()


def nw(frame, key):
    g = frame.groupby(key).agg(n=('w14', 'size'), w=('w14', 'sum'))
    return {int(k): {'n': int(v.n), 'w': int(v.w)} for k, v in g.iterrows()}


out = {'headline': nw(new, 'fy')}

# monthly series by segment
new['m'] = new.rq.dt.strftime('%Y-%m')
mt = new.groupby('m').agg(n=('w14', 'size'), w=('w14', 'sum'))
ms = new.groupby(['m', 'seg']).agg(n=('w14', 'size'), w=('w14', 'sum'))
monthly = []
for k in mt.index:
    row = {'month': k, 'n': int(mt.loc[k, 'n']), 'w': int(mt.loc[k, 'w'])}
    for s in SEGS:
        row['n_' + s] = int(ms.loc[(k, s), 'n'])
        row['w_' + s] = int(ms.loc[(k, s), 'w'])
    monthly.append(row)
out['monthly'] = monthly

# segment by FY
sg = new.groupby(['seg', 'fy']).agg(n=('w14', 'size'), w=('w14', 'sum'))
out['segment'] = {s: {int(fy): {'n': int(sg.loc[(s, fy), 'n']), 'w': int(sg.loc[(s, fy), 'w'])}
                      for fy in [2025, 2026]} for s in SEGS}

# clinic-level, new patients
st = new.groupby(['cid', 'fy', 'status']).size().unstack(fill_value=0)
cl = new.groupby(['cid', 'fy']).agg(n=('w14', 'size'), w=('w14', 'sum'), med=('lead', 'median'))
staff = pd.read_csv(f'{ROOT}/staffing_by_month.csv')
staff['cid'] = staff.clinic_id.replace({'C41': 'C27'})
mon = staff.month.str[5:7].astype(int)
yr = staff.month.str[:4].astype(int)
staff['fy'] = np.where(mon >= 7, yr + 1, yr)
s26 = staff[staff.fy == 2026].groupby('cid').agg(fte=('provider_fte_budgeted', 'mean'),
                                                 vac=('provider_fte_vacant', 'mean'),
                                                 rooms=('exam_rooms', 'mean'),
                                                 util=('exam_room_utilization_pct', 'mean'))
s25 = staff[staff.fy == 2025].groupby('cid').agg(util25=('exam_room_utilization_pct', 'mean'),
                                                 fte25=('provider_fte_budgeted', 'mean'),
                                                 vac25=('provider_fte_vacant', 'mean'))
sh2 = staff[staff.month >= '2026-01'].groupby('cid').exam_room_utilization_pct.mean()
spec = new.drop_duplicates('cid').set_index('cid').specialty
segc = new.drop_duplicates('cid').set_index('cid').seg
clin = []
for c in sorted(new.cid.unique(), key=lambda x: int(x[1:])):
    r = {'cid': c, 'name': NAME[c], 'specialty': spec[c], 'segment': segc[c]}
    for fy in [2025, 2026]:
        t = fy % 100
        r[f'n{t}'] = int(cl.loc[(c, fy), 'n'])
        r[f'w{t}'] = int(cl.loc[(c, fy), 'w'])
        r[f'med{t}'] = float(cl.loc[(c, fy), 'med'])
        for s, k in [('cancelled_by_patient', 'pc'), ('cancelled_by_clinic', 'cc'),
                     ('no_show', 'ns'), ('completed', 'cp')]:
            r[f'{k}{t}'] = int(st.loc[(c, fy), s]) if s in st.columns else 0
    r['mean26'] = round(float(new[(new.cid == c) & (new.fy == 2026)].lead.mean()), 2)
    r['ret26'] = int(((df.cid == c) & (df.fy == 2026) & (df.visit_type == 'return')).sum())
    r['payer26'] = {k: int(v) for k, v in new[(new.cid == c) & (new.fy == 2026)].payer_type.value_counts().items()}
    r['util26'] = round(float(s26.loc[c, 'util']), 2)
    r['util25'] = round(float(s25.loc[c, 'util25']), 2)
    r['util26_h2'] = round(float(sh2.loc[c]), 2)
    r['rooms'] = int(round(s26.loc[c, 'rooms']))
    r['fte'] = round(float(s26.loc[c, 'fte']), 2)
    r['fte25'] = round(float(s25.loc[c, 'fte25']), 2)
    r['vac26'] = round(float(s26.loc[c, 'vac']), 3)
    r['vac25'] = round(float(s25.loc[c, 'vac25']), 3)
    clin.append(r)
out['clinics'] = clin
mc = new.groupby(['cid', 'm']).agg(n=('w14', 'size'), w=('w14', 'sum'))
out['monthly_clinic'] = {c: [{'month': m_, 'n': int(v.n), 'w': int(v.w)} for (cc, m_), v in mc.loc[[c]].iterrows()]
                         for c in sorted(new.cid.unique())}

# data checks / alternative definitions
cols = ['clinic_id', 'clinic_name', 'specialty', 'visit_type', 'request_date', 'appointment_date',
        'status', 'payer_type', 'age_group']
dd = df[~df.duplicated(subset=cols)]
eg = new[new.clinic_id.isin(['C27', 'C41'])].groupby(['clinic_id', 'fy']).agg(n=('w14', 'size'), w=('w14', 'sum'))
out['checks'] = {
    'rows': int(len(df)), 'new_rows': int(len(new)),
    'identical_rows_extra_copies': int(df.duplicated(subset=cols).sum()),
    'dedup_measure': nw(dd[dd.visit_type == 'new'], 'fy'),
    'appt_date_fy_measure': nw(new[new.fya.isin([2025, 2026])], 'fya'),
    'strict_lt14_measure': nw(new.assign(w14=new.lead < 14), 'fy'),
    'excl_urgent_measure': nw(new[new.seg != 'Urgent care'], 'fy'),
    'eastgate_split': {f'{a}_{b}': {'n': int(v.n), 'w': int(v.w)} for (a, b), v in eg.iterrows()},
    'appts_after_2026_12_04': int((df.ap > '2026-12-04').sum()),
    'appts_after_2026_12_04_completed': int(((df.ap > '2026-12-04') & (df.status == 'completed')).sum()),
    'new_fy26_after_2026_12_04': int(((new.ap > '2026-12-04') & (new.fy == 2026)).sum()),
    'max_appt_date': str(df.ap.max().date()),
    'lead_gt_365': int((df.lead > 365).sum()),
    'lead_zero': int((df.lead == 0).sum()),
    'neg_lead': int((df.lead < 0).sum()),
    'request_min': str(df.rq.min().date()), 'request_max': str(df.rq.max().date()),
}
pe = new.groupby(['fy', 'seg', 'payer_type']).agg(n=('w14', 'size'), w=('w14', 'sum'))
out['payer'] = [{'fy': int(a), 'seg': b, 'payer': c, 'n': int(v.n), 'w': int(v.w)} for (a, b, c), v in pe.iterrows()]
pt = new.groupby(['fy', 'payer_type']).agg(n=('w14', 'size'), w=('w14', 'sum'))
out['payer_total'] = [{'fy': int(a), 'payer': b, 'n': int(v.n), 'w': int(v.w)} for (a, b), v in pt.iterrows()]
tv = df.groupby(['seg', 'fy', 'visit_type']).size()
out['volume_all'] = [{'seg': a, 'fy': int(b), 'visit_type': c, 'n': int(v)} for (a, b, c), v in tv.items()]
bh = new[new.cid == 'C28'].groupby('m').agg(n=('w14', 'size'), w=('w14', 'sum'), med=('lead', 'median'))
out['bh_monthly'] = [{'month': k, 'n': int(v.n), 'w': int(v.w), 'med': float(v.med)} for k, v in bh.iterrows()]

with open(f'{ROOT}/work/baseline.json', 'w') as f:
    json.dump(out, f, indent=1)
print('ok', len(clin), 'clinics')
print(out['headline'])
print(json.dumps(out['checks'], indent=1))
