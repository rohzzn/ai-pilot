"""Scenario model shared by the optimiser and the deliverable builders.

The Excel Scn_ sheets implement exactly this arithmetic with formulas; verify_xlsx.py checks the two agree.

Revision 2 (CFO update, Dec 2026):
  * FY27 access budget cut by 20%: $2,400,000 -> $1,920,000 (the ceiling on the plan's 12-month run-rate cost).
  * Developmental Pediatrics (C12) closes July 1, 2027. The plan's run-rate year (FY28) therefore has no C12 demand and
    no C12 options. Base assumption: its referrals go to providers outside our system (sensitivity tests a share
    redirected to our own clinics).
"""
import json
import sys

import numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds

ROOT = sys.argv[1] if len(sys.argv) > 1 else '.'
B = json.load(open(f'{ROOT}/work/baseline.json'))
CLIN = B['clinics']

BUDGET_ORIGINAL = 2_400_000
BUDGET_CUT = 0.20
P = dict(budget=round(BUDGET_ORIGINAL * (1 - BUDGET_CUT)), budget_original=BUDGET_ORIGINAL, budget_cut=BUDGET_CUT,
         app_cost=185_000, app_slots=2200, app_max=2, util_limit=90.0,
         ses_cost=62_000, ses_slots=500, ses_max=2,
         wl_cost=140_000, wl_refill=0.40, wl_noshow=0.15,
         cs_cost=320_000, cs_cut=0.35,
         ec_cost=90_000, ec_share=0.12,
         eff=0.75, ceiling=0.80)
CLOSED = {'C12'}            # Developmental Pediatrics closes July 1, 2027
CLOSURE_DATE = '2027-07-01'
SPECS = sorted({c['specialty'] for c in CLIN if c['segment'] == 'Specialty & therapy'})
# Clinics where nurse practitioners / physician assistants do not deliver the core service
# (speech, physical and occupational therapy, audiology, dental): no APPs and no physician eConsults there.
NO_APP = {'C33', 'C34', 'C35', 'C36', 'C37'}
NO_EC_SPECS = {'Audiology', 'Speech', 'PT', 'OT', 'Dental'}
OPEN_SPECS = {c['specialty'] for c in CLIN if c['cid'] not in CLOSED}
EC_SPECS = [sp for sp in SPECS if sp not in NO_EC_SPECS and sp in OPEN_SPECS]


def is_open(c, closed=CLOSED):
    return c['cid'] not in closed


def v(c, key, closed=CLOSED):
    """Clinic value in the run-rate year: zero for clinics that will be closed."""
    return c[key] if is_open(c, closed) else 0


def baseline(closed=CLOSED):
    N = sum(v(c, 'n26', closed) for c in CLIN)
    W = sum(v(c, 'w26', closed) for c in CLIN)
    return W, N, W / N


def evaluate(plan, p=P, closed=CLOSED):
    """plan = {'apps':{cid:n}, 'sessions':{cid:n}, 'econsult':[specialty], 'waitlist':0/1, 'central':0/1}
    Returns per-clinic rows and totals for the run-rate year (closed clinics contribute nothing).
    Per-option conversions are attributed in a fixed order (waitlist, central scheduling, eConsult, APP, sessions)
    against the clinic's remaining headroom."""
    rows = []
    for c in CLIN:
        cid = c['cid']
        op = is_open(c, closed)
        e = 1 if (c['specialty'] in plan['econsult'] and op) else 0
        a = plan['apps'].get(cid, 0)
        s = plan['sessions'].get(cid, 0)
        N, W = v(c, 'n26', closed), v(c, 'w26', closed)
        Np = N * (1 - p['ec_share'] * e)
        Wp = W * (1 - p['ec_share'] * e)
        head = max(0.0, p['ceiling'] * Np - Wp)
        se = {
            'waitlist': plan['waitlist'] * (p['wl_refill'] * v(c, 'pc26', closed) + p['wl_noshow'] * v(c, 'ns26', closed)),
            'central': plan['central'] * p['cs_cut'] * v(c, 'cc26', closed),
            'econsult': e * p['ec_share'] * N,
            'app': a * p['app_slots'] if op else 0,
            'sessions': s * p['ses_slots'] if op else 0,
        }
        conv = {}
        left = head
        for k in ['waitlist', 'central', 'econsult', 'app', 'sessions']:
            conv[k] = min(p['eff'] * se[k], left)
            left -= conv[k]
        tot = sum(conv.values())
        cost = (a * p['app_cost'] + s * p['ses_cost'])
        rows.append(dict(cid=cid, name=c['name'], open=op, N=N, W=W, Np=Np, Wp=Wp, head=head, se=se, conv=conv,
                         conv_total=tot, Wnew=Wp + tot, a=a, s=s, e=e, cost=cost))
    Np = sum(r['Np'] for r in rows)
    Wn = sum(r['Wnew'] for r in rows)
    cost = sum(r['cost'] for r in rows) + len(plan['econsult']) * p['ec_cost'] \
        + plan['waitlist'] * p['wl_cost'] + plan['central'] * p['cs_cost']
    by_opt = {k: sum(r['conv'][k] for r in rows) for k in ['waitlist', 'central', 'econsult', 'app', 'sessions']}
    return dict(rows=rows, N=Np, W=Wn, measure=Wn / Np, cost=cost, by_opt=by_opt,
                diverted=sum(r['N'] - r['Np'] for r in rows))


def optimise(p=P, forbid_app=(), tiebreak=1e-4, force=None, closed=CLOSED):
    """Exact MILP (Dinkelbach for the ratio). Small tie-break bonus favours clinics with longer median waits."""
    force = force or {}
    nC = len(CLIN)
    nS = len(SPECS)
    ia = lambda i: i
    is_ = lambda i: nC + i
    iv = lambda i: 2 * nC + i
    ie = lambda k: 3 * nC + k
    iWL = 3 * nC + nS
    iCS = iWL + 1
    nv = iCS + 1
    lb = np.zeros(nv)
    ub = np.zeros(nv)
    integ = np.ones(nv)
    caps = []
    open_specs = {c['specialty'] for c in CLIN if is_open(c, closed)}
    for i, c in enumerate(CLIN):
        op = is_open(c, closed)
        elig = op and c['util26'] < p['util_limit'] and c['cid'] not in forbid_app and c['cid'] not in NO_APP
        ub[ia(i)] = p['app_max'] if elig else 0
        ub[is_(i)] = p['ses_max'] if op else 0
        cap = max(0.0, p['ceiling'] * v(c, 'n26', closed) - v(c, 'w26', closed))
        caps.append(cap)
        ub[iv(i)] = cap
        integ[iv(i)] = 0
    for k in range(nS):
        ub[ie(k)] = 1 if (SPECS[k] not in NO_EC_SPECS and SPECS[k] in open_specs) else 0
    ub[iWL] = 1
    ub[iCS] = 1
    for key, idx in [('WL', iWL), ('CS', iCS)]:
        if key in force:
            lb[idx] = ub[idx] = force[key]
    A, lo, hi = [], [], []
    row = np.zeros(nv)
    for i in range(nC):
        row[ia(i)] = p['app_cost']
        row[is_(i)] = p['ses_cost']
    for k in range(nS):
        row[ie(k)] = p['ec_cost']
    row[iWL] = p['wl_cost']
    row[iCS] = p['cs_cost']
    A.append(row); lo.append(-np.inf); hi.append(p['budget'])
    for i, c in enumerate(CLIN):
        k = SPECS.index(c['specialty']) if c['specialty'] in SPECS else None
        row = np.zeros(nv)
        row[iv(i)] = 1
        row[ia(i)] = -p['eff'] * p['app_slots']
        row[is_(i)] = -p['eff'] * p['ses_slots']
        row[iWL] = -p['eff'] * (p['wl_refill'] * v(c, 'pc26', closed) + p['wl_noshow'] * v(c, 'ns26', closed))
        row[iCS] = -p['eff'] * p['cs_cut'] * v(c, 'cc26', closed)
        if k is not None:
            row[ie(k)] = -p['eff'] * p['ec_share'] * v(c, 'n26', closed)
        A.append(row); lo.append(-np.inf); hi.append(0)
        row = np.zeros(nv)
        row[iv(i)] = 1
        if k is not None:
            row[ie(k)] = p['ec_share'] * caps[i]
        A.append(row); lo.append(-np.inf); hi.append(caps[i])
    A = np.array(A)
    W0, N0, lam = baseline(closed)
    for _ in range(40):
        obj = np.zeros(nv)
        for i, c in enumerate(CLIN):
            obj[iv(i)] = 1 + tiebreak * c['med26']
        for k, sp in enumerate(SPECS):
            Wk = sum(v(c, 'w26', closed) for c in CLIN if c['specialty'] == sp)
            Nk = sum(v(c, 'n26', closed) for c in CLIN if c['specialty'] == sp)
            obj[ie(k)] = -p['ec_share'] * Wk + lam * p['ec_share'] * Nk
        res = milp(-obj, constraints=LinearConstraint(A, lo, hi), integrality=integ,
                   bounds=Bounds(lb, ub), options={'disp': False, 'time_limit': 60})
        x = res.x
        plan = {'apps': {}, 'sessions': {}, 'econsult': [], 'waitlist': int(round(x[iWL])),
                'central': int(round(x[iCS]))}
        for i, c in enumerate(CLIN):
            if round(x[ia(i)]):
                plan['apps'][c['cid']] = int(round(x[ia(i)]))
            if round(x[is_(i)]):
                plan['sessions'][c['cid']] = int(round(x[is_(i)]))
        for k, sp in enumerate(SPECS):
            if x[ie(k)] > 0.5:
                plan['econsult'].append(sp)
        ev = evaluate(plan, p, closed)
        if abs(ev['measure'] - lam) < 1e-9:
            break
        lam = ev['measure']
    return plan, ev


def describe(plan):
    nm = {c['cid']: c['name'] for c in CLIN}
    return {'apps': {nm[k]: v_ for k, v_ in plan['apps'].items()},
            'sessions': {nm[k]: v_ for k, v_ in plan['sessions'].items()},
            'econsult': plan['econsult'], 'waitlist': plan['waitlist'], 'central': plan['central']}


if __name__ == '__main__':
    W0, N0, p0 = baseline()
    print('like-for-like baseline', W0, N0, round(100 * p0, 2), 'budget', P['budget'])
    plan, ev = optimise(P)
    print(json.dumps(describe(plan), indent=1))
    print('measure', round(ev['measure'] * 100, 3), 'cost', ev['cost'], 'by_opt', {k: round(v_) for k, v_ in ev['by_opt'].items()})
    print('sessions', sum(plan['sessions'].values()), 'clinics w sessions', len(plan['sessions']))
    pf, ef = optimise(P, forbid_app=('C18',))
    print('fallback no Neuro APP (re-optimised)', round(ef['measure'] * 100, 2), json.dumps(describe(pf)))
    pc, ec = optimise(P, force={'CS': 1})
    print('best with central scheduling', round(ec['measure'] * 100, 2), ec['cost'], json.dumps(describe(pc)))
    po, eo = optimise({**P, 'budget': BUDGET_ORIGINAL})
    print('original budget (closure applied)', round(eo['measure'] * 100, 2), eo['cost'], json.dumps(describe(po)))
    for eff in [0.5, 0.75, 1.0]:
        print('eff', eff, [round(evaluate(plan, {**P, 'eff': eff, 'ceiling': ce})['measure'] * 100, 2) for ce in [0.7, 0.8, 0.9]])
