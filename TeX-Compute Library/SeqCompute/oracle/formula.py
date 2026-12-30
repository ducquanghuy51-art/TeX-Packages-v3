"""Oracle của Formula (fastseq). Viết từ định nghĩa toán (luật T11)."""
import ast
import math
import re
import sys
from fractions import Fraction as Fr
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from decimal import Decimal as D, InvalidOperation, Overflow, localcontext

from _chung import (NO, Num, bad, function, keys, make_cases, num, poly_text, python_of, recurrence_of,  # noqa: E402
                    root, roots_of, row, run, shorten, text, through, whole)
from oracle import Fail, cli  # noqa: E402

OBJECT = "Formula"
COMMAND = "SeqSolveFormula"
FIELDS = ["terms", "diffs", "limit", "limit-status", "limit-form", "converges", "closed-form", "found-index", "epsilon-index",
          "is-monotonic", "trend", "poly-degree", "char-roots", "fixed-point"]
MOST, LONG, ITERATE = 1000, 200, 500


def lim(expr, var):
    """Giới hạn tính bằng số 80 chữ số ở n = 10^6, 10^9, 10^12."""
    tools = {"D": D, "over": lambda a, b: a / b, "raised": lambda a, b: a ** b, "sqrt": lambda a: a.sqrt(), "abs": abs,
             "exp": lambda a: a.exp(), "ln": lambda a: a.ln(), "e": D(1).exp(), "pi": D(math.pi)}
    for f in ("sin", "cos", "tan"):
        tools[f] = lambda a, f=f: D(getattr(math, f)(float(a)))
    code = compile(ast.fix_missing_locations(Num().visit(ast.parse(python_of(expr).replace("Fr(", "D("), mode="eval"))), "", "eval")

    def at(n):
        return eval(code, tools, {var: D(n)})
    with localcontext() as c:
        c.prec, c.Emax, c.Emin = 80, 10 ** 17, -10 ** 17
        try:
            a, b, x, y = at(10 ** 6), at(10 ** 9), at(10 ** 12), at(10 ** 12 + 1)
        except (InvalidOperation, Overflow, ZeroDivisionError):
            raise Fail("bad-input") from None
        if abs(x - y) > max(1, abs(x)) / D(10 ** 6) and (abs(x) < 10 or x * y < 0):
            return "none", None
        if abs(x) > 4 * max(abs(a), 1) and abs(x) > abs(b) or abs(x) > 1000 and abs(x - b) > 1 or abs(x - b) > D("0.5") * abs(b - a) > D("0.1"):
            return "infinite", "infinity" if x > 0 else "-infinity"
        x = D(0) if abs(x) < D("1e-5") else x
        return "finite", float(x)


def form(expr, var):
    """Dạng của biểu thức, theo thứ tự ưu tiên."""
    tree = ast.parse(python_of(expr), mode="eval")
    has = lambda node: any(isinstance(x, ast.Name) and x.id == var for x in ast.walk(node))  # noqa: E731
    seen = {"constant"} if not has(tree) else {"rational"}
    for x in ast.walk(tree):
        if isinstance(x, ast.Call) and x.args and has(x.args[0]):
            seen.add({"sin": "trig", "cos": "trig", "tan": "trig", "sqrt": "radical", "ln": "logarithm", "exp": "exponential"}.get(x.func.id, "rational"))
        if isinstance(x, ast.BinOp) and isinstance(x.op, ast.Pow) and has(x.right):
            seen.add("power" if has(x.left) else "exponential")
    return next(f for f in ("trig", "power", "exponential", "radical", "logarithm", "rational", "constant") if f in seen)


class Closed:
    def __init__(self, expr, var, start):
        self.expr, self.var, self.start = expr, var, start
        f = function(expr, (var,))
        self.at = lambda n: shorten(f(Fr(n)))

    def take(self, count):
        return [self.at(self.start + k) for k in range(count)]


class Listed:
    expr = None

    def __init__(self, vals, start):
        self.vals, self.start, self.var = vals, start, "n"
        p = through(vals, start)
        r = {y / x for x, y in zip(vals, vals[1:])} if all(vals) else set()
        if len(p) < len(vals):
            self.expr = poly_text(p)
        elif len(r) == 1 and len(vals) > 2:
            self.expr = f"({vals[0]})*({r.pop()})^(n-{start})"

    def take(self, count):
        return self.vals[:count]


class Recur:
    def __init__(self, recurrence, init, start):
        self.start, self.var, self.expr, self.init = start, "n", None, init
        self.step, self.order, self.free = recurrence_of(recurrence)
        self.roots, self.fixed, self.linear = NO, NO, None
        if not self.free:
            self.solve()
        elif self.order == 1:
            self.growth()

    def growth(self):
        """u_(n+1) = u_n + g(n) với g đa thức: số hạng là đa thức của n."""
        try:
            g = {self.step(Fr(self.start + 3), Fr(u), Fr(0)) - u for u in (0, 1, -5)}
        except Fail:
            return
        first = self.take(12)
        if len(g) == 1 and all(isinstance(x, Fr) for x in first):
            p = through(first, self.start)
            self.expr = poly_text(p) if len(p) <= 8 else None

    def take(self, count):
        return run(self.step, self.order, self.init, self.start, count)

    def solve(self):
        f = lambda u, v: self.step(Fr(self.start + 2), Fr(u), Fr(v))  # noqa: E731
        try:
            c = f(0, 0)
            a, b = f(1, 0) - c, f(0, 1) - c
            straight = all(f(u, v) == a * u + b * v + c for u, v in ((2, 3), (-5, 7), (11, -4)))
        except Fail:
            straight = False
        if straight and isinstance(a + b + c, Fr):
            self.lines(a, b, c)
        elif self.order == 1:
            self.fixed = self.fractional(lambda u: f(u, 0))

    def lines(self, a, b, c):
        s, m = self.start, f"(n-{self.start})"
        u = self.take(2)
        if self.order == 1:
            self.linear = (a, c)
            self.roots = text(a)
            if a == 1:
                self.expr = f"({u[0]}) + ({c})*{m}"
                self.fixed = NO
                return
            x = c / (1 - a)
            self.fixed = text(x)
            self.expr = f"({u[0] - x})*({a})^{m} + ({x})" if a else NO
            self.expr = self.expr if a else None
            return
        self.linear = (a, b, c)
        if a + b != 1:
            p, shape = (lambda k: c / (1 - a - b)), f"({c / (1 - a - b)})"
            self.fixed = text(c / (1 - a - b))
        elif b != -1:
            p, shape = (lambda k: c / (1 + b) * k), f"({c / (1 + b)})*{m}"
        else:
            p, shape = (lambda k: c / 2 * k * k), f"({c / 2})*{m}^2"
        disc = a * a + 4 * b
        if disc < 0:
            return
        x, y = u[0] - p(0), u[1] - p(1)
        if disc == 0:
            r = a / 2
            self.roots = text(r)
            self.expr = f"(({x}) + ({y / r - x})*{m})*({r})^{m} + {shape}"
            return
        d = root(disc)
        q, r = (a - d) / 2, (a + d) / 2
        w = (y - x * q) / (r - q)
        self.roots = row([r, q])
        q, r = (f"({a / 2} - sqrt({disc})/2)", f"({a / 2} + sqrt({disc})/2)")
        low = f"(({y}) - ({x})*{q})/sqrt({disc})"
        self.expr = f"({low})*{r}^{m} + (({x}) - ({low}))*{q}^{m} + {shape}"

    def fractional(self, f):
        """f(u) = (a u^2 + b u + c)/(d u + e) hoặc đa thức bậc hai: giải f(u) = u."""
        pts = []
        for k in range(-12, 13):
            try:
                pts.append((Fr(k), f(Fr(k))))
            except Fail:
                pass
        if len(pts) < 9 or not all(isinstance(y, Fr) for _, y in pts):
            return NO
        # a u^2 + b u + c - d u y - e y = 0 tại mọi điểm
        for low in (True, False):
            rows = [[u * u, u, Fr(1), -u * y] if not low else [u * u, u, Fr(1)] for u, y in pts]
            want = [y for _, y in pts]
            sol = least(rows, want) if low else kernel([r + [-y] for r, y in zip(rows, want)])
            if sol:
                a, b, c, d, e = (*sol, Fr(0), Fr(1)) if low else sol
                found = [x for x in roots_of([c, b - e, a - d]) if abs(d * x + e) > 1e-12]
                return row(found) or NO
        return NO

    def limit(self):
        """Lặp 500 bước bằng số thực."""
        seq = self.take(3)
        u = [float(x) for x in seq]
        try:
            for k in range(3, ITERATE):
                u.append(float(self.step(Fr(self.start + k), u[-1], u[-2])))
                if abs(u[-1]) > 1e50:
                    return ("infinite", "infinity" if u[-1] > 0 else "-infinity") if u[-1] * u[-2] > 0 else ("none", None)
                if abs(u[-1] - u[-2]) + abs(u[-2] - u[-3]) <= 1e-14 * max(1, abs(u[-1])):
                    return "finite", u[-1]
        except Fail:
            return "unknown", None
        return ("none" if abs(u[-1] - u[-3]) < 1e-12 and abs(u[-1] - u[-2]) > 1e-6 else "unknown"), None


def least(rows, want):
    """Nghiệm đúng của hệ thừa phương trình, hoặc None."""
    sol = kernel([r + [-w] for r, w in zip(rows, want)])
    return sol[:-1] if sol and sol[-1] == 1 else None


def kernel(m):
    """Véc-tơ duy nhất (sai khác hệ số) với m v = 0, thành phần cuối khác 0 thì bằng 1."""
    m, n, at, piv = [list(r) for r in m], len(m[0]), 0, []
    for c in range(n):
        p = next((i for i in range(at, len(m)) if m[i][c] != 0), None)
        if p is None:
            continue
        m[at], m[p] = m[p], m[at]
        m[at] = [x / m[at][c] for x in m[at]]
        m = [r if i == at else [x - r[c] * y for x, y in zip(r, m[at])] for i, r in enumerate(m)]
        piv.append(c)
        at += 1
    free = [c for c in range(n) if c not in piv]
    if len(free) != 1:
        return None
    v = [Fr(0)] * n
    v[free[0]] = Fr(1)
    for i, c in enumerate(piv):
        v[c] = -m[i][free[0]]
    return [x / v[-1] for x in v] if v[-1] else v


def derived(base, op, second, by):
    s, var = base.start, base.var
    put = lambda e, x: re.sub(rf"(?<![A-Za-z]){var}(?![A-Za-z])", f"({x})", e)  # noqa: E731
    at = base.at if isinstance(base, Closed) else None
    much = base.take(260) if not at else None
    u = (lambda n: at(n)) if at else (lambda n: much[n - s])
    e = base.expr
    start, shape = s, None
    if op in ("add", "sub", "mul", "div"):
        other = Closed(second, var, s)
        f = {"add": lambda a, b: a + b, "sub": lambda a, b: a - b, "mul": lambda a, b: a * b, "div": over}[op]
        w = lambda n: f(u(n), other.at(n))  # noqa: E731
        shape = e and f"({e}) {dict(add='+', sub='-', mul='*', div='/')[op]} ({second})"
    elif op == "shift":
        k = whole(by, -99, 99)
        start = max(s, s - k)
        w, shape = (lambda n: u(n + k)), e and put(e, f"{var}+({k})")
    elif op == "reciprocal":
        w, shape = (lambda n: over(Fr(1), u(n))), e and f"1/({e})"
    elif op == "difference":
        w, shape = (lambda n: u(n + 1) - u(n)), e and f"({put(e, var + '+1')}) - ({e})"
    elif op == "partial-sum":
        w = lambda n: sum(u(j) for j in range(s, n + 1))  # noqa: E731
        if e:
            import importlib.util as iu
            spec = iu.spec_from_file_location("o_sum", Path(__file__).with_name("sum.py"))
            mod = iu.module_from_spec(spec)
            spec.loader.exec_module(mod)
            shape = mod.kind_of(function(e, (var,)), s)[1]
            shape = shape and shape.replace("n", var)
    else:
        odd = op == "odd-terms"
        start = max(1, -((-s - odd) // 2))
        w, shape = (lambda n: u(2 * n - odd)), e and put(e, f"2*{var}-1" if odd else f"2*{var}")
    out = Closed(shape or "0", var, start)
    out.expr, out.at = shape, w
    return out


def over(a, b):
    bad(b == 0)
    return a / b


def test(where, var):
    m = re.fullmatch(r"(.+?)(<=|>=|=|<|>)(.+)", where.replace(" ", ""))
    bad(not m)
    side = lambda s: function(re.sub(r"[A-Za-z]_\(?\{?" + var + r"\)?\}?", lambda k: "(ssum)" if k[0][0] == "S" else "(uone)", s), (var, "uone", "ssum"))  # noqa: E731
    a, b, op = side(m[1]), side(m[3]), m[2]
    return lambda *v: {"<=": lambda x, y: x <= y, ">=": lambda x, y: x >= y, "=": lambda x, y: x == y,
                       "<": lambda x, y: x < y, ">": lambda x, y: x > y}[op](a(*v), b(*v))


def trend(vals):
    """Dấu của các hiệu; hiệu quá nhỏ ở cuối là do số thực hết chỗ, không tính."""
    ups = [(b > a) - (b < a) if abs(b - a) > 1e-12 * max(1, abs(a)) else 0 for a, b in zip(vals, vals[1:])]
    while any(ups) and not ups[-1]:
        ups.pop()
    return {frozenset({1}): "increasing", frozenset({-1}): "decreasing", frozenset({0}): "constant",
            frozenset({0, 1}): "non-decreasing", frozenset({0, -1}): "non-increasing"}.get(frozenset(ups), "none")


def solve(n=None, start="1", var="n", where=None, epsilon=None, sequence=None, op=None, second=None, terms=None, **k):
    s = whole(start, -9999, 9999)
    count = whole(n or "10", 1, 100)
    if "expr" in k:
        q = Closed(k["expr"], var, s)
    elif "recurrence" in k:
        q = Recur(k["recurrence"], k["init"], s)
    elif terms is not None:
        vals = [num(x) for x in terms.split(",")]
        q = Listed(vals, s)
        count = min(count, len(vals)) if n else len(vals)
    else:
        q = derived(Closed(sequence, var, s), op, second, k.get("shift-by"))
        s = q.start
    a = q.take(count)
    out = {f: NO for f in FIELDS} | {"terms": row(a), "closed-form": q.expr or NO}
    rows, d = [], a
    for _ in range(min(whole(k.get("max-order", "3"), 1, 20), count - 1)):
        d = [y - x for x, y in zip(d, d[1:])]
        rows.append(d)
    out["diffs"] = "; ".join(f"[{row(r)}]" for r in rows) or NO
    if all(isinstance(x, Fr) for x in a):
        p = through(a, s)
        out["poly-degree"] = str(max(len(p) - 1, 0)) if len(p) < count and len(p) <= 12 else NO
    far = [float(x) for x in reach(q, LONG, len(a))]
    out["trend"] = trend(far) if len(far) > 1 else NO
    out["is-monotonic"] = text(out["trend"] != "none") if len(far) > 1 else NO
    status, value = "unknown", None
    if isinstance(q, Recur):
        out["char-roots"], out["fixed-point"], out["limit-form"] = q.roots, q.fixed, "recurrence"
        status, value = lim(q.expr, "n") if q.expr else q.limit()
        if q.fixed == NO and not q.expr and status == "finite" and q.order == 1 and not q.free:
            out["fixed-point"] = text(value)
    elif q.expr:
        out["limit-form"] = form(q.expr, q.var)
        if len(a) > 2 and len(set(a)) == 1 and isinstance(a[0], Fr):
            out["limit-form"] = "constant"   # rút gọn thành một số, như (1^n + 5^n)/(1^n + 5^n)
        status, value = lim(q.expr, q.var)
    out["limit-status"], out["converges"] = status, NO if status == "unknown" else text(status == "finite")
    out["limit"] = NO if value is None else text(value)
    if where is not None:
        ok, total = test(where, q.var), Fr(0)
        for j, u in enumerate(reach(q, MOST, len(a))):
            total = total + u if j < LONG else float(total) + float(u)
            if ok(Fr(s + j), u, total):
                out["found-index"] = str(s + j)
                break
    if epsilon is not None:
        bad(num(epsilon) <= 0)
        for j, u in enumerate(reach(q, MOST, len(a)) if status == "finite" else []):
            if abs(float(u) - value) < float(num(epsilon)) - 1e-10:   # đúng bằng epsilon thì chưa đạt
                out["epsilon-index"] = str(s + j)
                break
    return out


def reach(q, most, given):
    """Các số hạng tới số thứ `most`; dừng khi quá lớn hoặc hết xác định."""
    if isinstance(q, Listed):
        return q.vals[:given]
    if isinstance(q, Closed):
        out = []
        for j in range(most):
            v = q.at(q.start + j)
            if abs(v) > 1e100:
                break
            out.append(v)
        return out
    out = [num(x) for x in q.init.split(",")]
    while len(out) < most and abs(out[-1]) < 1e100:
        out.append(shorten(q.step(Fr(q.start + len(out)), out[-1], out[-2] if q.order == 2 else Fr(0))))
    return out


EDGE = [
    {"expr": "2n - 1"}, {"expr": "(3n-2)/(n+1)", "epsilon": "1/100"}, {"expr": "sqrt(n^2+4*n)-n", "n": "3"}, {"expr": "(1/2)^n", "start": "0"},
    {"expr": "(1+1/n)^n", "n": "3"}, {"expr": "(-1)^n", "n": "4"}, {"expr": "(-1)^n/n", "n": "4"}, {"expr": "sin(n)/n", "n": "2"},
    {"expr": "(2^n + 3^n)/(3^n - 1)", "n": "4"}, {"expr": "n^2 - 5n", "where": "u_n > 100"}, {"expr": "k^2", "var": "k", "where": "S_k >= 100"},
    {"expr": "1/n", "n": "4", "where": "S_n > 3", "epsilon": "1/10"}, {"expr": "7", "n": "3"}, {"expr": "ln(n)/n", "n": "2"}, {"expr": "1/(n-3)"},
    {"expr": "(2n^2+1)/(n+3)", "n": "4"}, {"expr": "sqrt(4n^2+n)/(n+1)", "n": "2"}, {"expr": "n/2^n", "n": "5"}, {"expr": "sin(n)", "n": "2"},
    {"recurrence": "u_(n+1) = u_n/2 + 3", "init": "2"}, {"recurrence": "u_{n+1} = 3u_n - 2", "init": "2", "n": "5"}, {"recurrence": "u_n + 4", "init": "1", "n": "5"},
    {"recurrence": "u_(n+2) = u_(n+1) + u_n", "init": "1, 1"}, {"recurrence": "u_(n+2) = 5u_(n+1) - 6u_n", "init": "1, 4", "start": "0", "n": "6"},
    {"recurrence": "u_(n+2) = 4u_(n+1) - 4u_n", "init": "1, 6", "start": "0", "n": "6"}, {"recurrence": "u_(n+1) = sqrt(2 + u_n)", "init": "1", "n": "4"},
    {"recurrence": "u_(n+1) = (u_n + 2/u_n)/2", "init": "1", "n": "5"}, {"recurrence": "u_(n+1) = u_n + n", "init": "1", "n": "6"},
    {"recurrence": "u_(n+1) = u_n^2", "init": "2", "n": "5"}, {"recurrence": "u_(n+1) = 1 - u_n", "init": "3", "n": "4"}, {"recurrence": "u_(n+1) = -u_n/2", "init": "3", "n": "4"},
    {"recurrence": "u_(n+2) = u_(n+1) - u_n", "init": "1, 2", "n": "8"}, {"recurrence": "u_(n+1) = 3u_n + u_(n-5)", "init": "1"}, {"recurrence": "u_(n+2) = u_n", "init": "1"},
    {"terms": "1, 4, 9, 16, 25"}, {"terms": "2, 6, 18, 54"}, {"terms": "1, 2, 4, 9, 7", "max-order": "2"},
    {"sequence": "n^2", "op": "partial-sum", "n": "5"}, {"sequence": "1/n", "op": "reciprocal", "n": "4"}, {"sequence": "2^n", "op": "difference", "n": "4"},
    {"sequence": "n^2", "op": "shift", "shift-by": "2", "n": "4"}, {"sequence": "(-1)^n*n", "op": "even-terms", "n": "4"}, {"sequence": "(-1)^n*n", "op": "odd-terms", "n": "4"},
    {"sequence": "n", "op": "div", "second": "2n+1", "n": "4"}, {"sequence": "1/n", "op": "add", "second": "3", "n": "4"}, {"sequence": "1/n", "op": "partial-sum", "n": "4"},
    {"sequence": "n^2", "op": "shift", "shift-by": "-2", "n": "3"},
]
EXAMPLES = [
    ({"recurrence": "u_(n+1) = u_n/2 + 3", "init": "2"}, {"limit": "6", "fixed-point": "6", "trend": "increasing", "char-roots": "1/2"}),
    ({"expr": "sqrt(n^2+4*n)-n", "n": "3"}, {"limit-status": "finite", "limit-form": "radical", "trend": "increasing"}),
    ({"terms": "1, 4, 9, 16, 25"}, {"closed-form": "n^2", "poly-degree": "2", "diffs": "[3, 5, 7, 9]; [2, 2, 2]; [0, 0]"}),
    ({"expr": "n^2 - 5n", "where": "u_n > 100"}, {"found-index": "13", "limit": "infinity"}),
]


def some(rng):
    a, b, c, d = (rng.randint(-5, 5) or 1 for _ in range(4))
    n = str(rng.randint(3, 8))
    pick = rng.randint(0, 5)
    if pick == 0:
        return {"expr": f"({a}*n^2 + ({b})*n + {c})/({d}*n^2 + n + {rng.randint(20, 30)})", "n": n}
    if pick == 1:
        return {"expr": f"({a}*{abs(b)}^n + {abs(c)}^n)/({abs(b)}^n + {abs(d)}*{abs(c)}^n)", "n": n}
    if pick == 2:
        return {"recurrence": f"u_(n+1) = ({Fr(a, rng.randint(1, 6))})*u_n + ({b})", "init": str(c), "n": n}
    if pick == 3:
        return {"recurrence": f"u_(n+2) = ({a + b})*u_(n+1) - ({a * b})*u_n", "init": f"{c}, {d}", "n": n}
    if pick == 4:
        return {"expr": f"sqrt({a * a}*n^2 + ({abs(b)})*n + 1) - {abs(a)}*n", "n": n}
    return {"expr": f"{a}*n^2 + ({b})*n + ({c})", "n": n, "where": f"u_n > {rng.randint(1, 90)}", "start": str(rng.randint(0, 3))}


cases = make_cases(EDGE, some, 150)

if __name__ == "__main__":
    cli(sys.modules[__name__])
