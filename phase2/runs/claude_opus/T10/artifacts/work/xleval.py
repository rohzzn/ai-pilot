"""Minimal Excel formula evaluator for the subset of functions used in access_model.xlsx,
plus injection of cached values into the saved xlsx so every reader sees results.
Usage: python3 xleval.py in.xlsx out.xlsx values.json"""
import datetime as dt
import html
import json
import math
import re
import sys
import zipfile

import numpy as np
from openpyxl import load_workbook
from openpyxl.utils import column_index_from_string, get_column_letter

TOKEN = re.compile(r"""
 (?P<ws>\s+)
|(?P<str>"(?:[^"]|"")*")
|(?P<num>\d+\.\d*(?:[eE][+-]?\d+)?|\d*\.\d+(?:[eE][+-]?\d+)?|\d+(?:[eE][+-]?\d+)?)
|(?P<ref>(?:[A-Za-z_][A-Za-z0-9_]*!)?\$?[A-Z]{1,3}\$?\d+(?::\$?[A-Z]{1,3}\$?\d+)?)
|(?P<func>[A-Za-z_][A-Za-z0-9_.]*(?=\())
|(?P<name>[A-Za-z_][A-Za-z0-9_]*)
|(?P<op><=|>=|<>|[-+*/^&=<>(),:])
""", re.X)


class Rng:
    def __init__(self, vals):
        self.v = vals  # 2-D list of raw values

    def flat(self):
        return [x for row in self.v for x in row]

    def num(self):
        out = []
        for x in self.flat():
            if isinstance(x, bool):
                out.append(float(x))
            elif isinstance(x, (int, float)):
                out.append(float(x))
            else:
                out.append(0.0)
        return np.array(out)


def tokenize(s):
    pos = 0
    out = []
    while pos < len(s):
        m = TOKEN.match(s, pos)
        if not m:
            raise ValueError(f'cannot tokenize at {s[pos:]}')
        pos = m.end()
        k = m.lastgroup
        if k == 'ws':
            continue
        out.append((k, m.group(k)))
    return out


class Evaluator:
    def __init__(self, path):
        self.wb = load_workbook(path)
        self.names = {}
        for nm, dn in self.wb.defined_names.items():
            self.names[nm] = dn.attr_text
        self.cache = {}
        self.stack = set()

    # ---------------- cell access
    def cell(self, sheet, coord):
        key = (sheet, coord)
        if key in self.cache:
            return self.cache[key]
        if key in self.stack:
            raise RuntimeError(f'circular {key}')
        c = self.wb[sheet][coord]
        v = c.value
        if isinstance(v, str) and v.startswith('='):
            self.stack.add(key)
            try:
                v = self.eval_formula(v[1:], sheet)
            finally:
                self.stack.discard(key)
        if isinstance(v, dt.datetime):
            v = v
        self.cache[key] = v
        return v

    def rng(self, sheet, a, b):
        c1, r1 = split(a)
        c2, r2 = split(b)
        vals = []
        for r in range(r1, r2 + 1):
            row = []
            for c in range(c1, c2 + 1):
                row.append(self.cell(sheet, f'{get_column_letter(c)}{r}'))
            vals.append(row)
        return Rng(vals)

    def ref(self, text, sheet):
        if '!' in text:
            sheet, text = text.split('!')
        text = text.replace('$', '')
        if ':' in text:
            a, b = text.split(':')
            return self.rng(sheet, a, b)
        return self.cell(sheet, text)

    # ---------------- parser
    def eval_formula(self, f, sheet):
        saved = (getattr(self, 'toks', None), getattr(self, 'i', None), getattr(self, 'sheet', None))
        self.toks = tokenize(f)
        self.i = 0
        self.sheet = sheet
        v = self.comparison()
        if self.i != len(self.toks):
            raise ValueError(f'trailing tokens in {f}: {self.toks[self.i:]}')
        self.toks, self.i, self.sheet = saved
        return v

    def peek(self):
        return self.toks[self.i] if self.i < len(self.toks) else (None, None)

    def _arg(self):
        """Evaluate one function argument; on error, skip to the end of the argument and return the error."""
        start = self.i
        saved = (self.toks, self.sheet)
        try:
            return self.comparison(), None
        except Exception as e:  # noqa
            self.toks, self.sheet = saved
            self.i = start
            depth = 0
            while self.i < len(self.toks):
                kk, vv = self.toks[self.i]
                if (kk, vv) == ('op', '('):
                    depth += 1
                elif (kk, vv) == ('op', ')'):
                    if depth == 0:
                        break
                    depth -= 1
                elif (kk, vv) == ('op', ',') and depth == 0:
                    break
                self.i += 1
            return None, e

    def take(self):
        t = self.toks[self.i]
        self.i += 1
        return t

    def comparison(self):
        a = self.concat()
        while self.peek()[0] == 'op' and self.peek()[1] in ('=', '<>', '<', '>', '<=', '>='):
            op = self.take()[1]
            b = self.concat()
            a = compare(a, b, op)
        return a

    def concat(self):
        a = self.additive()
        while self.peek() == ('op', '&'):
            self.take()
            b = self.additive()
            a = tostr(a) + tostr(b)
        return a

    def additive(self):
        a = self.mult()
        while self.peek()[0] == 'op' and self.peek()[1] in ('+', '-'):
            op = self.take()[1]
            b = self.mult()
            a = arith(a, b, op)
        return a

    def mult(self):
        a = self.power()
        while self.peek()[0] == 'op' and self.peek()[1] in ('*', '/'):
            op = self.take()[1]
            b = self.power()
            a = arith(a, b, op)
        return a

    def power(self):
        a = self.unary()
        while self.peek() == ('op', '^'):
            self.take()
            b = self.unary()
            a = arith(a, b, '^')
        return a

    def unary(self):
        if self.peek() == ('op', '-'):
            self.take()
            return arith(0.0, self.unary(), '-')
        if self.peek() == ('op', '+'):
            self.take()
            return self.unary()
        return self.primary()

    def primary(self):
        k, v = self.take()
        if k == 'num':
            return float(v)
        if k == 'str':
            return v[1:-1].replace('""', '"')
        if k == 'ref':
            return self.ref(v, self.sheet)
        if k == 'name':
            if v.upper() == 'TRUE':
                return True
            if v.upper() == 'FALSE':
                return False
            target = self.names[v]
            saved = (self.toks, self.i, self.sheet)
            res = self.ref(target, None)
            self.toks, self.i, self.sheet = saved
            return res
        if k == 'op' and v == '(':
            x = self.comparison()
            assert self.take() == ('op', ')')
            return x
        if k == 'func' and v.upper() == 'IF':
            # Excel evaluates IF lazily: errors in the branch not taken are ignored
            assert self.take() == ('op', '(')
            cond = scal(self.comparison())
            cond = bool(tonum(cond)) if not isinstance(cond, (bool, np.bool_)) else bool(cond)
            assert self.take() == ('op', ',')
            a_val, a_err = self._arg()
            b_val, b_err = False, None
            if self.peek() == ('op', ','):
                self.take()
                b_val, b_err = self._arg()
            assert self.take() == ('op', ')')
            if cond:
                if a_err:
                    raise a_err
                return scal(a_val)
            if b_err:
                raise b_err
            return scal(b_val)
        if k == 'func':
            assert self.take() == ('op', '(')
            args = []
            if self.peek() != ('op', ')'):
                while True:
                    saved_sheet = self.sheet
                    args.append(self.comparison())
                    self.sheet = saved_sheet
                    if self.peek() == ('op', ','):
                        self.take()
                        continue
                    break
            assert self.take() == ('op', ')')
            return call(v.upper(), args)
        raise ValueError(f'unexpected token {k} {v}')


def split(a):
    m = re.match(r'([A-Z]+)(\d+)', a)
    return column_index_from_string(m.group(1)), int(m.group(2))


def scal(x):
    if isinstance(x, Rng):
        f = x.flat()
        if len(f) == 1:
            return f[0]
        raise ValueError('range used as scalar')
    return x


def tonum(x):
    if isinstance(x, Rng):
        return x.num()
    if isinstance(x, np.ndarray):
        return x.astype(float)
    if x is None or x == '':
        return 0.0
    if isinstance(x, bool):
        return float(x)
    if isinstance(x, (int, float)):
        return float(x)
    if isinstance(x, dt.datetime):
        return float((x - dt.datetime(1899, 12, 30)).days)
    try:
        return float(x)
    except Exception:
        raise ValueError(f'not a number: {x!r}')


def tostr(x):
    x = scal(x)
    if x is None:
        return ''
    if isinstance(x, float):
        return ('%.15g' % x)
    return str(x)


def arith(a, b, op):
    if isinstance(a, Rng) and len(a.flat()) == 1:
        a = a.flat()[0]
    if isinstance(b, Rng) and len(b.flat()) == 1:
        b = b.flat()[0]
    x, y = tonum(a), tonum(b)
    if op == '+':
        return x + y
    if op == '-':
        return x - y
    if op == '*':
        return x * y
    if op == '/':
        if np.isscalar(y) and y == 0:
            raise ZeroDivisionError('#DIV/0!')
        return x / y
    if op == '^':
        return x ** y


def compare(a, b, op):
    if isinstance(a, Rng) and len(a.flat()) == 1:
        a = a.flat()[0]
    if isinstance(b, Rng) and len(b.flat()) == 1:
        b = b.flat()[0]
    arr = isinstance(a, (Rng, np.ndarray)) or isinstance(b, (Rng, np.ndarray))
    has_text = lambda z: isinstance(z, str) or (isinstance(z, Rng) and any(isinstance(t, str) for t in z.flat()))
    if arr and (has_text(a) or has_text(b)):
        A = a.flat() if isinstance(a, Rng) else (list(a) if isinstance(a, np.ndarray) else None)
        Bv = b.flat() if isinstance(b, Rng) else (list(b) if isinstance(b, np.ndarray) else None)
        n = len(A) if A is not None else len(Bv)
        A = A if A is not None else [a] * n
        Bv = Bv if Bv is not None else [b] * n
        out = []
        for x_, y_ in zip(A, Bv):
            if isinstance(x_, str) or isinstance(y_, str):
                x_, y_ = ('' if x_ is None else str(x_)).lower(), ('' if y_ is None else str(y_)).lower()
            else:
                x_, y_ = tonum(x_), tonum(y_)
            out.append({'=': x_ == y_, '<>': x_ != y_, '<': x_ < y_, '>': x_ > y_, '<=': x_ <= y_, '>=': x_ >= y_}[op])
        return np.array(out, dtype=float)
    if arr:
        x, y = tonum(a), tonum(b)
    else:
        x, y = a, b
        if isinstance(x, str) or isinstance(y, str):
            x, y = tostr(x).lower(), tostr(y).lower()
        else:
            x, y = tonum(x), tonum(y)
    return {'=': lambda: x == y, '<>': lambda: x != y, '<': lambda: x < y, '>': lambda: x > y,
            '<=': lambda: x <= y, '>=': lambda: x >= y}[op]()


def crit_match(val, crit):
    crit = scal(crit)
    if isinstance(crit, str):
        m = re.match(r'^(<>|<=|>=|<|>|=)?(.*)$', crit)
        op, rhs = m.group(1) or '=', m.group(2)
        try:
            rnum = float(rhs)
            if isinstance(val, (int, float)) and not isinstance(val, bool):
                return compare(float(val), rnum, op)
            if op in ('<>',):
                return True
            if op != '=':
                return False
        except ValueError:
            pass
        sv = '' if val is None else str(val)
        if op == '=':
            return sv.lower() == rhs.lower()
        if op == '<>':
            return sv.lower() != rhs.lower()
        return False
    if isinstance(crit, (int, float)):
        return isinstance(val, (int, float)) and float(val) == float(crit)
    return val == crit


def numbers(args):
    out = []
    for a in args:
        if isinstance(a, Rng):
            out += [float(x) for x in a.flat() if isinstance(x, (int, float)) and not isinstance(x, bool)]
        elif isinstance(a, np.ndarray):
            out += list(a.astype(float).ravel())
        else:
            out.append(tonum(a))
    return out


def call(fn, args):
    if fn == 'SUM':
        return float(sum(numbers(args)))
    if fn == 'MIN':
        return float(min(numbers(args)))
    if fn == 'MAX':
        return float(max(numbers(args)))
    if fn == 'IF':
        c = scal(args[0])
        c = bool(tonum(c)) if not isinstance(c, (bool, np.bool_)) else bool(c)
        return scal(args[1]) if c else (scal(args[2]) if len(args) > 2 else False)
    if fn == 'AND':
        return all(bool(tonum(scal(a))) if not isinstance(scal(a), (bool, np.bool_)) else bool(scal(a)) for a in args)
    if fn == 'OR':
        return any(bool(tonum(scal(a))) if not isinstance(scal(a), (bool, np.bool_)) else bool(scal(a)) for a in args)
    if fn == 'SQRT':
        return math.sqrt(tonum(scal(args[0])))
    if fn == 'ROUNDUP':
        x = tonum(scal(args[0]))
        n = int(tonum(scal(args[1])))
        f = 10 ** n
        return float(math.ceil(abs(x) * f - 1e-9) / f * (1 if x >= 0 else -1))
    if fn == 'ROUND':
        x = tonum(scal(args[0]))
        n = int(tonum(scal(args[1])))
        return float(np.round(x + (1e-12 if x >= 0 else -1e-12), n))
    if fn == 'SUMPRODUCT':
        arrs = [tonum(a) for a in args]
        prod = arrs[0]
        for a in arrs[1:]:
            prod = prod * a
        return float(np.sum(prod))
    if fn == 'SUMIFS':
        s = args[0].flat()
        ok = [True] * len(s)
        for k in range(1, len(args), 2):
            rr = args[k].flat()
            ok = [o and crit_match(v, args[k + 1]) for o, v in zip(ok, rr)]
        return float(sum(float(v) for v, o in zip(s, ok) if o and isinstance(v, (int, float))))
    if fn == 'COUNTIFS':
        n = len(args[0].flat())
        ok = [True] * n
        for k in range(0, len(args), 2):
            rr = args[k].flat()
            ok = [o and crit_match(v, args[k + 1]) for o, v in zip(ok, rr)]
        return float(sum(ok))
    if fn == 'COUNTIF':
        return float(sum(1 for v in args[0].flat() if crit_match(v, args[1])))
    if fn == 'COUNTA':
        return float(sum(1 for a in args for v in (a.flat() if isinstance(a, Rng) else [a]) if v not in (None, '')))
    if fn == 'INDEX':
        f = args[0].v
        r = int(tonum(scal(args[1])))
        c = int(tonum(scal(args[2]))) if len(args) > 2 else 1
        if len(f) == 1 and len(args) == 2:
            return f[0][r - 1]
        return f[r - 1][c - 1]
    if fn == 'MATCH':
        target = scal(args[0])
        for k, v in enumerate(args[1].flat()):
            if isinstance(target, str) and isinstance(v, str):
                if v.lower() == target.lower():
                    return float(k + 1)
            elif v == target or (isinstance(v, (int, float)) and isinstance(target, (int, float)) and float(v) == float(target)):
                return float(k + 1)
        raise ValueError(f'MATCH not found {target}')
    if fn == 'CORREL':
        x, y = tonum(args[0]), tonum(args[1])
        return float(np.corrcoef(x, y)[0, 1])
    if fn == 'TEXT':
        x = tonum(scal(args[0]))
        fmt = scal(args[1])
        if fmt == '0.0%':
            return f'{x * 100:.1f}%'
        if fmt == '0%':
            return f'{x * 100:.0f}%'
        if fmt == '$#,##0':
            return f'${x:,.0f}'
        raise ValueError(f'TEXT format {fmt}')
    if fn == 'YEAR':
        return float(scal(args[0]).year)
    if fn == 'MONTH':
        return float(scal(args[0]).month)
    raise ValueError(f'unsupported function {fn}')


def evaluate_all(path):
    ev = Evaluator(path)
    out = {}
    errors = []
    for ws in ev.wb.worksheets:
        for row in ws.iter_rows():
            for c in row:
                if isinstance(c.value, str) and c.value.startswith('='):
                    try:
                        v = ev.cell(ws.title, c.coordinate)
                        if isinstance(v, Rng):
                            v = scal(v)
                        if isinstance(v, (np.floating, np.integer)):
                            v = float(v)
                        if isinstance(v, np.bool_):
                            v = bool(v)
                        out[f'{ws.title}!{c.coordinate}'] = v
                    except Exception as e:  # noqa
                        errors.append((ws.title, c.coordinate, c.value[:120], repr(e)))
    return out, errors


def inject(src, dst, values, sheet_files):
    zin = zipfile.ZipFile(src)
    zout = zipfile.ZipFile(dst, 'w', zipfile.ZIP_DEFLATED)
    pat = re.compile(r'<c r="([A-Z]+\d+)"([^>]*)><f>(.*?)</f><v\s*/?>(?:</v>)?</c>', re.S)
    for item in zin.infolist():
        data = zin.read(item.filename)
        if item.filename in sheet_files:
            sheet = sheet_files[item.filename]
            s = data.decode('utf-8')

            def rep(m):
                ref, attrs, f = m.group(1), m.group(2), m.group(3)
                v = values.get(f'{sheet}!{ref}')
                attrs = re.sub(r'\s+t="[^"]*"', '', attrs)
                if isinstance(v, bool):
                    return f'<c r="{ref}"{attrs} t="b"><f>{f}</f><v>{int(v)}</v></c>'
                if isinstance(v, (int, float)):
                    return f'<c r="{ref}"{attrs}><f>{f}</f><v>{repr(float(v))}</v></c>'
                if v is None:
                    return f'<c r="{ref}"{attrs}><f>{f}</f></c>'
                return f'<c r="{ref}"{attrs} t="str"><f>{f}</f><v>{html.escape(str(v), quote=False)}</v></c>'

            s, n = pat.subn(rep, s)
            data = s.encode('utf-8')
        zout.writestr(item, data)
    zout.close()


def sheet_map(path):
    z = zipfile.ZipFile(path)
    wbx = z.read('xl/workbook.xml').decode()
    rels = z.read('xl/_rels/workbook.xml.rels').decode()
    rid2target = dict(re.findall(r'Id="(rId\d+)"[^>]*Target="([^"]+)"', rels))
    rid2target.update({k: v for v, k in re.findall(r'Target="([^"]+)"[^>]*Id="(rId\d+)"', rels)})
    out = {}
    for nm, rid in re.findall(r'<sheet[^>]*name="([^"]+)"[^>]*r:id="(rId\d+)"', wbx):
        t = rid2target[rid]
        t = t.lstrip('/')
        if not t.startswith('xl/'):
            t = 'xl/' + t
        out[t] = html.unescape(nm)
    return out


if __name__ == '__main__':
    src, dst, vj = sys.argv[1:4]
    vals, errs = evaluate_all(src)
    print('formulas evaluated:', len(vals), 'errors:', len(errs))
    for e in errs[:30]:
        print('ERR', e)
    json.dump({k: (v if not isinstance(v, dt.datetime) else v.isoformat()) for k, v in vals.items()}, open(vj, 'w'), indent=0, default=str)
    inject(src, dst, vals, sheet_map(src))
    print('written', dst)
