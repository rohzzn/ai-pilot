"""Independent check of underpayments.xlsx.

Reads the saved workbook (formulas + cached values), evaluates every formula with a small Excel-semantics
interpreter, and compares the result with the cached value written by build_workbook.py. Ranges that contain
formula cells are evaluated recursively (cached values are never used as inputs to other formulas).
"""
import re
import sys
import time
from datetime import datetime, timedelta
from decimal import Decimal, ROUND_HALF_UP

import numpy as np
import pandas as pd
from openpyxl import load_workbook
from openpyxl.formula.tokenizer import Tokenizer, Token

PATH = sys.argv[1] if len(sys.argv) > 1 else '/Users/tester/2026/phase2-runs/claude_opus/T07/underpayments.xlsx'
sys.setrecursionlimit(20000)
EPOCH = datetime(1899, 12, 30)


class ExcelError:
    def __init__(self, code):
        self.code = code

    def __repr__(self):
        return self.code


NA = ExcelError('#N/A')
VALUE = ExcelError('#VALUE!')
DIV0 = ExcelError('#DIV/0!')


def to_serial(v):
    if isinstance(v, datetime):
        d = v - EPOCH
        s = d.days + d.seconds / 86400
        return int(s) if s == int(s) else s
    return v


# ------------------------------------------------------------------ load workbook
t0 = time.time()
wb_f = load_workbook(PATH, read_only=True, data_only=False)
wb_v = load_workbook(PATH, read_only=True, data_only=True)
DEFNAMES = {n: dn.attr_text for n, dn in wb_f.defined_names.items()}
VALS, FORMS, CACHED = {}, {}, {}
for ws in wb_f.worksheets:
    sname = ws.title
    cols, forms = {}, {}
    for r_idx, row in enumerate(ws.iter_rows(), start=1):
        for c_idx, cell in enumerate(row, start=1):
            v = getattr(cell, 'value', None)
            if v is None:
                continue
            if getattr(cell, 'data_type', None) == 'f':
                forms[(r_idx, c_idx)] = v
                continue
            col = cols.setdefault(c_idx, {})
            col[r_idx] = to_serial(v)
    VALS[sname], FORMS[sname] = cols, forms
    cache = {}
    if forms:
        wsv = wb_v[sname]
        for r_idx, row in enumerate(wsv.iter_rows(values_only=True), start=1):
            for c_idx, v in enumerate(row, start=1):
                if (r_idx, c_idx) in forms:
                    cache[(r_idx, c_idx)] = to_serial(v)
    CACHED[sname] = cache
print(f'loaded in {time.time() - t0:.0f}s; formulas per sheet:', {k: len(v) for k, v in FORMS.items() if v})
FORM_COLS = {s: {c for (_, c) in f} for s, f in FORMS.items()}


# ------------------------------------------------------------------ parser
PREC = {'=': 0, '<>': 0, '<': 0, '>': 0, '<=': 0, '>=': 0, '&': 1, '+': 2, '-': 2, '*': 3, '/': 3, '^': 4}
PARSE_CACHE = {}


def parse(formula):
    if formula in PARSE_CACHE:
        return PARSE_CACHE[formula]
    toks = [t for t in Tokenizer(formula).items if t.type != Token.WSPACE]
    pos = [0]

    def peek():
        return toks[pos[0]] if pos[0] < len(toks) else None

    def nxt():
        t = toks[pos[0]]; pos[0] += 1; return t

    def primary():
        t = nxt()
        if t.type == Token.OPERAND:
            if t.subtype == Token.NUMBER:
                node = ('num', float(t.value))
            elif t.subtype == Token.TEXT:
                node = ('str', t.value[1:-1].replace('""', '"'))
            elif t.subtype == Token.LOGICAL:
                node = ('bool', t.value.upper() == 'TRUE')
            elif t.subtype == Token.ERROR:
                node = ('err', t.value)
            else:
                node = ('ref', t.value)
        elif t.type == Token.FUNC and t.subtype == Token.OPEN:
            fname = t.value[:-1].upper()
            args = []
            p = peek()
            if p.type == Token.FUNC and p.subtype == Token.CLOSE:
                nxt()
            else:
                while True:
                    args.append(expr(0))
                    t2 = nxt()
                    if t2.type == Token.SEP and t2.subtype == Token.ARG:
                        continue
                    if t2.type == Token.FUNC and t2.subtype == Token.CLOSE:
                        break
                    raise ValueError(f'bad token {t2} in {formula}')
            node = ('func', fname, args)
        elif t.type == Token.PAREN and t.subtype == Token.OPEN:
            node = expr(0)
            t2 = nxt()
            assert t2.type == Token.PAREN and t2.subtype == Token.CLOSE, formula
        elif t.type == Token.OP_PRE:
            node = ('un', t.value, primary())
        else:
            raise ValueError(f'unexpected {t} in {formula}')
        p = peek()
        while p is not None and p.type == Token.OP_POST:
            nxt(); node = ('pct', node); p = peek()
        return node

    def expr(min_prec):
        left = primary()
        while True:
            p = peek()
            if p is not None and p.type == Token.OP_IN and PREC[p.value] >= min_prec:
                op = nxt().value
                right = expr(PREC[op] + 1)
                left = ('bin', op, left, right)
            else:
                return left

    ast = expr(0)
    assert pos[0] == len(toks), f'trailing tokens in {formula}'
    PARSE_CACHE[formula] = ast
    return ast


# ------------------------------------------------------------------ references
REF_RE = re.compile(r"^(?:(?P<sheet>'[^']+'|[A-Za-z_][\w\.]*)!)?\$?(?P<c1>[A-Z]{1,3})\$?(?P<r1>\d+)(?::\$?(?P<c2>[A-Z]{1,3})\$?(?P<r2>\d+))?$")


def col_num(s):
    n = 0
    for ch in s:
        n = n * 26 + ord(ch) - 64
    return n


class Ref:
    __slots__ = ('sheet', 'r1', 'c1', 'r2', 'c2')

    def __init__(self, sheet, r1, c1, r2, c2):
        self.sheet, self.r1, self.c1, self.r2, self.c2 = sheet, r1, c1, r2, c2

    def key(self):
        return (self.sheet, self.r1, self.c1, self.r2, self.c2)

    def single(self):
        return self.r1 == self.r2 and self.c1 == self.c2


def resolve_ref(text, cur_sheet):
    if text in DEFNAMES:
        return resolve_ref(DEFNAMES[text], cur_sheet)
    m = REF_RE.match(text)
    if not m:
        raise ValueError(f'cannot resolve reference {text}')
    sheet = m.group('sheet') or cur_sheet
    sheet = sheet.strip("'")
    r1, c1 = int(m.group('r1')), col_num(m.group('c1'))
    if m.group('c2'):
        r2, c2 = int(m.group('r2')), col_num(m.group('c2'))
    else:
        r2, c2 = r1, c1
    return Ref(sheet, r1, c1, r2, c2)


MEMO = {}
IN_PROGRESS = set()


def cell_value(sheet, r, c):
    k = (sheet, r, c)
    if k in MEMO:
        return MEMO[k]
    f = FORMS[sheet].get((r, c))
    if f is None:
        return VALS[sheet].get(c, {}).get(r)
    if k in IN_PROGRESS:
        raise RuntimeError(f'circular reference at {k}')
    IN_PROGRESS.add(k)
    v = evaluate(parse(f), sheet)
    if isinstance(v, Ref):
        v = cell_value(v.sheet, v.r1, v.c1) if v.single() else VALUE
    if v is None:
        v = 0  # a formula that returns an empty cell displays 0
    IN_PROGRESS.discard(k)
    MEMO[k] = v
    return v


RANGE_CACHE = {}


def range_values(ref):
    """Flattened list of values for a 1-D range (formula cells evaluated)."""
    k = ref.key()
    if k in RANGE_CACHE:
        return RANGE_CACHE[k]
    out = []
    fc = FORM_COLS.get(ref.sheet, set())
    for c in range(ref.c1, ref.c2 + 1):
        if c in fc:
            for r in range(ref.r1, ref.r2 + 1):
                out.append(cell_value(ref.sheet, r, c))
        else:
            col = VALS[ref.sheet].get(c, {})
            out.extend(col.get(r) for r in range(ref.r1, ref.r2 + 1))
    if ref.r1 != ref.r2 and ref.c1 != ref.c2:
        raise ValueError('2-D ranges not expected')
    RANGE_CACHE[k] = out
    return out


# ------------------------------------------------------------------ Excel value semantics
def is_num(v):
    return isinstance(v, (int, float)) and not isinstance(v, bool)


def to_num(v):
    if isinstance(v, ExcelError):
        return v
    if v is None:
        return 0
    if isinstance(v, bool):
        return 1 if v else 0
    if is_num(v):
        return v
    if isinstance(v, str):
        try:
            return float(v)
        except ValueError:
            return VALUE
    return VALUE


def to_text(v):
    if v is None:
        return ''
    if isinstance(v, bool):
        return 'TRUE' if v else 'FALSE'
    if is_num(v):
        if float(v).is_integer():
            return str(int(v))
        return format(v, '.15g')
    return str(v)


def to_bool(v):
    if isinstance(v, bool):
        return v
    if v is None:
        return False
    if is_num(v):
        return v != 0
    if isinstance(v, str):
        if v.upper() in ('TRUE', 'FALSE'):
            return v.upper() == 'TRUE'
        return VALUE
    return v


def cmp(a, b):
    if a is None and b is None:
        return 0
    if a is None:
        a = '' if isinstance(b, str) else (False if isinstance(b, bool) else 0)
    if b is None:
        b = '' if isinstance(a, str) else (False if isinstance(a, bool) else 0)
    ta = 2 if isinstance(a, bool) else (1 if isinstance(a, str) else 0)
    tb = 2 if isinstance(b, bool) else (1 if isinstance(b, str) else 0)
    if ta != tb:
        return -1 if ta < tb else 1
    if ta == 1:
        a, b = a.casefold(), b.casefold()
    return (a > b) - (a < b)


def excel_round(x, n):
    d = Decimal(format(float(x), '.15g'))
    q = Decimal(1).scaleb(-int(n))
    return float(d.quantize(q, rounding=ROUND_HALF_UP))


def scalar_binop(op, a, b):
    if isinstance(a, ExcelError):
        return a
    if isinstance(b, ExcelError):
        return b
    if op == '&':
        return to_text(a) + to_text(b)
    if op in ('=', '<>', '<', '>', '<=', '>='):
        c = cmp(a, b)
        return {'=': c == 0, '<>': c != 0, '<': c < 0, '>': c > 0, '<=': c <= 0, '>=': c >= 0}[op]
    x, y = to_num(a), to_num(b)
    if isinstance(x, ExcelError):
        return x
    if isinstance(y, ExcelError):
        return y
    if op == '+':
        return x + y
    if op == '-':
        return x - y
    if op == '*':
        return x * y
    if op == '/':
        return DIV0 if y == 0 else x / y
    if op == '^':
        return x ** y
    raise ValueError(op)


def lift(v):
    """Turn a Ref into a scalar (single cell) or a list (multi-cell)."""
    if isinstance(v, Ref):
        return cell_value(v.sheet, v.r1, v.c1) if v.single() else range_values(v)
    return v


def elementwise(fn, *args):
    arrs = [a for a in args if isinstance(a, list)]
    if not arrs:
        return fn(*args)
    n = len(arrs[0])
    return [fn(*[(a[i] if isinstance(a, list) else a) for a in args]) for i in range(n)]


# ------------------------------------------------------------------ criteria (SUMIFS / COUNTIFS / COUNTIF)
MASK_CACHE = {}
SERIES_CACHE = {}


def series_for(ref):
    k = ref.key()
    if k not in SERIES_CACHE:
        vals = range_values(ref)
        s = pd.Series(vals, dtype=object)
        num = pd.Series([v if is_num(v) else np.nan for v in vals], dtype=float)
        low = pd.Series([v.casefold() if isinstance(v, str) else None for v in vals], dtype=object)
        blank = pd.Series([(v is None) or (v == '') for v in vals], dtype=bool)
        SERIES_CACHE[k] = (s, num, low, blank)
    return SERIES_CACHE[k]


def crit_mask(ref, crit):
    ck = (ref.key(), crit if not isinstance(crit, float) else float(crit))
    if ck in MASK_CACHE:
        return MASK_CACHE[ck]
    s, num, low, blank = series_for(ref)
    if is_num(crit):
        mask = (num == float(crit)).to_numpy()
    else:
        text = to_text(crit)
        op = '='
        for p in ('>=', '<=', '<>', '>', '<', '='):
            if text.startswith(p):
                op, text = p, text[len(p):]
                break
        try:
            x = float(text)
            numeric = text.strip() != ''
        except ValueError:
            numeric = False
        if numeric:
            cmpf = {'=': num.__eq__, '<>': num.__ne__, '>': num.__gt__, '<': num.__lt__, '>=': num.__ge__, '<=': num.__le__}[op]
            mask = cmpf(x).to_numpy() & num.notna().to_numpy()
            if op == '<>':
                mask = ~((num == x).to_numpy() & num.notna().to_numpy())
        elif text == '':
            mask = blank.to_numpy() if op == '=' else ~blank.to_numpy()
        else:
            t = text.casefold()
            if '*' in t or '?' in t:
                rx = re.compile('^' + re.escape(t).replace(r'\*', '.*').replace(r'\?', '.') + '$', re.S)
                eq = np.array([bool(v is not None and rx.match(v)) for v in low], dtype=bool)
            else:
                eq = (low == t).to_numpy(dtype=bool)
            if op == '=':
                mask = eq
            elif op == '<>':
                mask = ~eq
            else:
                raise ValueError(f'text inequality criteria not supported: {crit}')
    MASK_CACHE[ck] = mask
    return mask


# ------------------------------------------------------------------ functions
MATCH_CACHE = {}


def fn_match(lookup, ref, mtype):
    assert to_num(mtype) == 0, 'only exact MATCH supported'
    k = ref.key()
    if k not in MATCH_CACHE:
        d = {}
        for i, v in enumerate(range_values(ref), start=1):
            key = v.casefold() if isinstance(v, str) else (float(v) if is_num(v) else v)
            d.setdefault(key, i)
        MATCH_CACHE[k] = d
    d = MATCH_CACHE[k]

    def one(x):
        if isinstance(x, ExcelError):
            return x
        key = x.casefold() if isinstance(x, str) else (float(x) if is_num(x) else x)
        return d.get(key, NA)
    return elementwise(one, lookup)


def fn_index(ref, n, m=None):
    n = to_num(n)
    if isinstance(n, ExcelError):
        return n
    n = int(n)
    if ref.c1 == ref.c2:
        if not 1 <= n <= ref.r2 - ref.r1 + 1:
            return ExcelError('#REF!')
        return Ref(ref.sheet, ref.r1 + n - 1, ref.c1, ref.r1 + n - 1, ref.c1)
    if ref.r1 == ref.r2:
        return Ref(ref.sheet, ref.r1, ref.c1 + n - 1, ref.r1, ref.c1 + n - 1)
    raise ValueError('2-D INDEX not supported')


def nums_in(args):
    out = []
    for a in args:
        if isinstance(a, Ref):
            vals = [cell_value(a.sheet, a.r1, a.c1)] if a.single() else range_values(a)
            for v in vals:
                if isinstance(v, ExcelError):
                    return v
                if is_num(v):
                    out.append(v)
        elif isinstance(a, list):
            out.extend(v for v in a if is_num(v))
        else:
            v = to_num(a)
            if isinstance(v, ExcelError):
                return v
            out.append(v)
    return out


def text_fmt(v, fmt):
    v = to_num(v)
    if fmt == '0.00':
        return f'{excel_round(v, 2):.2f}'
    if fmt == '#,##0':
        return f'{excel_round(v, 0):,.0f}'
    if fmt == '#,##0.00':
        return f'{excel_round(v, 2):,.2f}'
    if fmt == '0%':
        return f'{excel_round(v * 100, 0):.0f}%'
    if fmt.lower() == 'mmmm d, yyyy':
        d = EPOCH + timedelta(days=float(v))
        return f'{d.strftime("%B")} {d.day}, {d.year}'
    raise ValueError(f'TEXT format not supported: {fmt}')


def edate(serial, months):
    d = EPOCH + timedelta(days=float(serial))
    y, m = divmod(d.month - 1 + int(months), 12)
    y += d.year; m += 1
    import calendar
    day = min(d.day, calendar.monthrange(y, m)[1])
    return (datetime(y, m, day) - EPOCH).days


def evaluate(node, sheet):
    kind = node[0]
    if kind == 'num':
        return node[1]
    if kind == 'str':
        return node[1]
    if kind == 'bool':
        return node[1]
    if kind == 'err':
        return ExcelError(node[1])
    if kind == 'ref':
        return resolve_ref(node[1], sheet)
    if kind == 'un':
        v = lift(evaluate(node[2], sheet))
        if node[1] == '+':
            return v

        def neg(x):
            n = to_num(x)
            return n if isinstance(n, ExcelError) else -n
        return elementwise(neg, v)
    if kind == 'pct':
        v = lift(evaluate(node[1], sheet))
        return elementwise(lambda x: to_num(x) / 100, v)
    if kind == 'bin':
        a = lift(evaluate(node[2], sheet)); b = lift(evaluate(node[3], sheet))
        return elementwise(lambda x, y: scalar_binop(node[1], x, y), a, b)
    if kind == 'func':
        name, args = node[1], node[2]
        if name == 'IF':
            c = to_bool(lift(evaluate(args[0], sheet)))
            if isinstance(c, ExcelError):
                return c
            if c:
                return evaluate(args[1], sheet)
            return evaluate(args[2], sheet) if len(args) > 2 else False
        ev = [evaluate(a, sheet) for a in args]
        if name == 'AND':
            vals = [to_bool(lift(v)) for v in ev]
            for v in vals:
                if isinstance(v, ExcelError):
                    return v
            return all(vals)
        if name == 'OR':
            vals = [to_bool(lift(v)) for v in ev]
            for v in vals:
                if isinstance(v, ExcelError):
                    return v
            return any(vals)
        if name == 'INDEX':
            n = lift(ev[1])
            return fn_index(ev[0], n)
        if name == 'MATCH':
            return fn_match(lift(ev[0]), ev[1], lift(ev[2]))
        if name == 'ROUND':
            x, n = to_num(lift(ev[0])), to_num(lift(ev[1]))
            if isinstance(x, ExcelError):
                return x
            return excel_round(x, n)
        if name in ('MIN', 'MAX', 'SUM'):
            vals = nums_in([lift(v) if not isinstance(v, Ref) else v for v in ev])
            if isinstance(vals, ExcelError):
                return vals
            if name == 'SUM':
                return float(sum(vals))
            if not vals:
                return 0
            return min(vals) if name == 'MIN' else max(vals)
        if name in ('SUMIFS', 'COUNTIFS', 'COUNTIF'):
            if name == 'SUMIFS':
                sum_ref, pairs = ev[0], ev[1:]
            else:
                sum_ref, pairs = None, ev
            mask = None
            for i in range(0, len(pairs), 2):
                m = crit_mask(pairs[i], lift(pairs[i + 1]))
                mask = m if mask is None else (mask & m)
            if sum_ref is None:
                return int(mask.sum())
            _, num, _, _ = series_for(sum_ref)
            return float(np.nansum(num.to_numpy()[mask]))
        if name == 'COUNT':
            return len(nums_in(ev))
        if name == 'ROWS':
            return ev[0].r2 - ev[0].r1 + 1
        if name == 'COUNTBLANK':
            return sum(1 for v in range_values(ev[0]) if v is None or v == '')
        if name == 'ISNA':
            return elementwise(lambda x: x is NA or (isinstance(x, ExcelError) and x.code == '#N/A'), lift(ev[0]))
        if name == 'SUMPRODUCT':
            arr = lift(ev[0])
            if not isinstance(arr, list):
                arr = [arr]
            return float(sum(v for v in arr if is_num(v)))
        if name == 'SQRT':
            return float(np.sqrt(to_num(lift(ev[0]))))
        if name == 'TEXT':
            return text_fmt(lift(ev[0]), lift(ev[1]))
        if name == 'DATE':
            y, m, d = (int(to_num(lift(v))) for v in ev)
            return (datetime(y, m, d) - EPOCH).days
        if name == 'EDATE':
            return edate(to_num(lift(ev[0])), to_num(lift(ev[1])))
        raise ValueError(f'function not implemented: {name}')
    raise ValueError(f'node {kind}')


# ------------------------------------------------------------------ optional mutation test
# usage: verify_workbook.py <xlsx> --mutate=A_IncPct:0.02  (overrides a single-cell named input; mismatches are then EXPECTED)
for arg in sys.argv[2:]:
    if arg.startswith('--mutate='):
        nm, val = arg[len('--mutate='):].split(':', 1)
        ref = resolve_ref(nm, None)
        old = VALS[ref.sheet].get(ref.c1, {}).get(ref.r1)
        VALS[ref.sheet].setdefault(ref.c1, {})[ref.r1] = float(val)
        print(f'MUTATION: {nm} ({ref.sheet}!R{ref.r1}C{ref.c1}) {old} -> {float(val)}')

# ------------------------------------------------------------------ evaluate and compare every formula
ORDER =['Contract_Terms', 'Data_Invoices', 'Underpayments', 'Appeal_List', 'Duplicate_Refunds', 'Totals', 'Recovery_Forecast', 'Reconciliation', 'README']
ORDER += [s for s in FORMS if s not in ORDER]
summary = {}
mismatches = []
t1 = time.time()
for sname in ORDER:
    forms = FORMS.get(sname, {})
    n_ok = 0
    for (r, c) in sorted(forms, key=lambda rc: (rc[1], rc[0])):  # column-major keeps running-total chains shallow
        got = cell_value(sname, r, c)
        exp = CACHED[sname].get((r, c))
        if exp is None:
            exp = ''
        g = '' if got is None else got
        if isinstance(g, bool):
            g = 'TRUE' if g else 'FALSE'
        ok = False
        if is_num(g) and is_num(exp):
            ok = abs(float(g) - float(exp)) <= 1e-6 * max(1.0, abs(float(exp)))
        elif isinstance(g, ExcelError):
            ok = False
        else:
            ok = (to_text(g) == to_text(exp)) or (g == 0 and exp == '')
        if ok:
            n_ok += 1
        else:
            mismatches.append((sname, r, c, forms[(r, c)][:160], g, exp))
    summary[sname] = (len(forms), n_ok)
print(f'evaluated in {time.time() - t1:.0f}s')
for s, (n, ok) in summary.items():
    if n:
        print(f'{s:20s} formulas={n:7d} match={ok:7d} mismatch={n - ok}')
print('TOTAL formulas', sum(n for n, _ in summary.values()), 'mismatches', len(mismatches))
shown = {}
for m in mismatches:
    if shown.get(m[0], 0) < 8:
        shown[m[0]] = shown.get(m[0], 0) + 1
        print('MISMATCH', m)
