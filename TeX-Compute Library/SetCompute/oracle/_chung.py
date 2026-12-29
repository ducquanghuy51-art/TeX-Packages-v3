"""Phần dùng chung của các oracle fastset."""
import ast
import math
import re
import sys
from fractions import Fraction as Fr
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from oracle import Fail  # noqa: E402

NO, INF = "undefined", math.inf


def bad(test=True):
    if test:
        raise Fail("bad-input")


def text(v):
    if isinstance(v, bool):
        return "true" if v else "false"
    if isinstance(v, float) and math.isinf(v):
        return "+infinity" if v > 0 else "-infinity"
    if isinstance(v, (Fr, int)):
        return str(Fr(v))
    return v if isinstance(v, str) else f"{v:.15f}".rstrip("0").rstrip(".")


def row(vs):
    return ", ".join(text(v) for v in vs)


def split(s, mark=",", most=-1):
    """Tách ở `mark` nằm ngoài mọi ngoặc."""
    out, depth, start, i = [], 0, 0, 0
    while i < len(s):
        depth += (s[i] in "([{") - (s[i] in ")]}")
        if depth == 0 and s.startswith(mark, i) and most != len(out):
            out.append(s[start:i])
            i = start = i + len(mark)
        else:
            i += 1
    return [x.strip() for x in [*out, s[start:]]]


def keys(inputs):
    return ", ".join(f"{k} = {{{v}}}" for k, v in inputs.items())


def make_cases(edge, some, limit=200):
    def cases(rng, count):
        out = list(edge)
        while len(out) < min(count, limit):
            out.append(some(rng))
        return out
    return cases


# ---- Số: phân số khi được, số thực khi có căn
def python_of(s):
    s = str(s).replace(" ", "").replace("^", "**").replace("{", "(").replace("}", ")")
    s = re.sub(r"\|([^|]+)\|", r"abs(\1)", s)
    s = re.sub(r"(\d|\))(?=[A-Za-z(])", r"\1*", s)
    s = re.sub(r"\)(?=\d)", ")*", s)
    return re.sub(r"\d+(\.\d+)?", lambda m: f"Fr('{m[0]}')", s)


def root(x):
    bad(x < 0)
    if isinstance(x, Fr):
        p, q = math.isqrt(x.numerator), math.isqrt(x.denominator)
        if p * p == x.numerator and q * q == x.denominator:
            return Fr(p, q)
    return math.sqrt(x)


def over(a, b):
    bad(b == 0)
    return a / b


def raised(a, b):
    if isinstance(b, Fr) and b.denominator == 1:
        bad(a == 0 and b < 0)
        return a ** int(b)
    return float(a) ** float(b)


class Num(ast.NodeTransformer):
    def visit_BinOp(self, node):
        self.generic_visit(node)
        name = {ast.Div: "over", ast.Pow: "raised"}.get(type(node.op))
        return ast.Call(ast.Name(name, ast.Load()), [node.left, node.right], []) if name else node


TOOLS = {"Fr": Fr, "over": over, "raised": raised, "sqrt": root, "abs": abs, "pi": math.pi}


def function(s, names):
    try:
        tree = ast.fix_missing_locations(Num().visit(ast.parse(python_of(s), mode="eval")))
    except SyntaxError:
        raise Fail("bad-input") from None
    used = {x.id for x in ast.walk(tree) if isinstance(x, ast.Name)}
    bad(not used <= set(TOOLS) | set(names))
    code = compile(tree, "", "eval")

    def at(*vals):
        try:
            return eval(code, {**TOOLS, "__builtins__": {}}, dict(zip(names, vals)))
        except (ValueError, OverflowError, ZeroDivisionError, TypeError):
            raise Fail("bad-input") from None
    at.source = python_of(s)
    return at


def number(s):
    s = s.strip().replace("\\infty", "inf")
    if re.fullmatch(r"[+-]?\s*inf(inity|ty)?", s):
        return -INF if s[0] == "-" else INF
    return function(s, ())()


def close(a, b):
    return a == b or not (math.isinf(a) or math.isinf(b)) and abs(a - b) <= 1e-11 * max(1, abs(a), abs(b))


# ---- Tập con của R: danh sách (đầu, cuối, có lấy đầu, có lấy cuối), xếp tăng, rời nhau
def tidy(parts):
    parts = sorted((p for p in parts if p[0] < p[1] and not close(p[0], p[1]) or close(p[0], p[1]) and p[2] and p[3]),
                   key=lambda p: (p[0], not p[2]))
    out = []
    for p in parts:
        if out:
            a, b, la, lb = out[-1]
            if p[0] < b and not close(p[0], b) or close(p[0], b) and (lb or p[2]):
                if p[1] > b and not close(p[1], b):
                    b, lb = p[1], p[3]
                elif close(p[1], b):
                    lb = lb or p[3]
                if close(p[0], a):
                    la = la or p[2]
                out[-1] = (a, b, la, lb)
                continue
        out.append(p)
    return out


def comp(s):
    out, a, la = [], -INF, False
    for p in s:
        out.append((a, p[0], la, not p[2]))
        a, la = p[1], not p[3]
    return tidy([*[q for q in out if q[0] != q[1] or abs(q[0]) != INF], *([(a, INF, la, False)] if a != INF else [])])


def join(s, t):
    return tidy([*s, *t])


def meet(s, t):
    return comp(join(comp(s), comp(t)))


ALL = [(-INF, INF, False, False)]


def show(s):
    if not s:
        return "empty"
    if s == ALL:
        return "R"
    if all(close(p[0], p[1]) for p in s):
        return f"{{{row(p[0] for p in s)}}}"
    one = lambda p: f"{{{text(p[0])}}}" if close(p[0], p[1]) else f"{'[' if p[2] else '('}{text(p[0])}, {text(p[1])}{']' if p[3] else ')'}"  # noqa: E731
    return " U ".join(one(p) for p in s)


def inner(s):
    """Hợp nhiều khoảng thì có ngoặc khi đứng trong phép toán."""
    return f"({show(s)})" if " U " in show(s) else show(s)


def has(s, x):
    return any((p[0] < x and not close(p[0], x) or close(p[0], x) and p[2]) and (x < p[1] and not close(p[1], x) or close(p[1], x) and p[3])
               for p in s)


def real_set(s, known=None, log=None):
    """[0, 2) U (3, +inf), giao &, hiệu \\, phần bù A', ngoặc tròn để nhóm."""
    s = s.strip()
    for name, f in ((" U ", join), (" & ", meet), (" \\ ", lambda a, b: meet(a, comp(b)))):
        cut = split(s, name)
        if len(cut) > 1:
            got = real_set(cut[0], known, log)
            for x in cut[1:]:
                a, b = got, real_set(x, known, log)
                got = f(a, b)
                if log is not None:
                    log.append(f"{inner(a)}{name}{inner(b)} = {show(got)}")
            return got
    if s.endswith("'"):
        a = real_set(s[:-1], known, log)
        if log is not None:
            log.append(f"{inner(a)}' = {show(comp(a))}")
        return comp(a)
    if known and s in known:
        return known[s]
    if s in ("R", "empty"):
        return ALL if s == "R" else []
    bad(len(s) < 2)
    if s[0] == "{" and s[-1] == "}":
        return tidy([(v, v, True, True) for v in map(number, split(s[1:-1]))])
    bad(s[0] not in "([" or s[-1] not in ")]")
    cut = split(s[1:-1], ";" if ";" in s else ",")
    if len(cut) == 1:
        bad(s[0] + s[-1] != "()")
        return real_set(cut[0], known, log)
    bad(len(cut) != 2)
    a, b = map(number, cut)
    bad(a == INF or b == -INF)
    return tidy([(a, b, s[0] == "[" and a != -INF, s[-1] == "]" and b != INF)])


# ---- Bất phương trình một ẩn: các điểm có thể đổi dấu, rồi thử từng khoảng
MARKS = {"<": lambda a, b: a < b and not close(a, b), ">": lambda a, b: a > b and not close(a, b), "<=": lambda a, b: a <= b or close(a, b),
         ">=": lambda a, b: a >= b or close(a, b), "=": close, "!=": lambda a, b: not close(a, b)}


def statement(s, names):
    """Một câu có and, or, chuỗi 1 < x <= 3; trả (hàm đúng sai, các hiệu hai vế)."""
    for word, f in ((" or ", any), (" and ", all), (",", all)):
        cut = split(s, word)
        if len(cut) > 1:
            parts = [statement(x, names) for x in cut]
            return (lambda *v: f([p[0](*v) for p in parts])), [d for p in parts for d in p[1]]
    cut = [x.strip() for x in re.split(r"(<=|>=|!=|<|>|=)", s)]
    bad(len(cut) < 3 or not all(cut))
    sides = [function(x, names) for x in cut[::2]]

    def true(*v):
        try:
            vals = [f(*v) for f in sides]
        except Fail:
            return False
        return all(MARKS[m](a, b) for a, m, b in zip(vals, cut[1::2], vals[1:]))
    return true, [f"({a})-({b})" for a, b in zip(cut[::2], cut[2::2])]


class Poly:
    """Phân thức hữu tỉ: tử, mẫu là danh sách hệ số từ bậc 0."""
    def __init__(self, p, q=(Fr(1),)):
        self.p, self.q = trim(p), trim(q)
        bad(not self.q or len(self.p) > 9 or len(self.q) > 9)

    def __add__(self, o): return Poly(plus(times(self.p, o.q), times(o.p, self.q)), times(self.q, o.q))
    def __neg__(self): return Poly([-c for c in self.p], self.q)
    def __pos__(self): return self
    def __sub__(self, o): return self + -o
    def __mul__(self, o): return Poly(times(self.p, o.p), times(self.q, o.q))
    def __truediv__(self, o): return Poly(times(self.p, o.q), times(self.q, o.p))

    def __pow__(self, o):
        bad(len(o.p) > 1 or len(o.q) > 1)
        n = (o.p[0] if o.p else Fr(0)) / o.q[0]
        bad(n.denominator != 1 or not 0 <= n <= 8)
        out = Poly([Fr(1)])
        for _ in range(int(n)):
            out = out * self
        return out


def trim(p):
    p = list(p)
    while p and p[-1] == 0:
        p.pop()
    return p


def plus(p, q):
    return [(p[i] if i < len(p) else Fr(0)) + (q[i] if i < len(q) else Fr(0)) for i in range(max(len(p), len(q)))]


def times(p, q):
    out = [Fr(0)] * max(len(p) + len(q) - 1, 0)
    for i, a in enumerate(p):
        for j, b in enumerate(q):
            out[i + j] += a * b
    return out


def turning(expr, var):
    """Các nghiệm của tử và mẫu, với mọi cách bỏ dấu giá trị tuyệt đối."""
    s, out = python_of(expr), set()
    count = s.count("abs(")
    bad(count > 4 or "sqrt" in s and re.search(rf"sqrt\([^()]*{var}", s))
    for k in range(2 ** count):
        order = iter(range(count))

        def cut(x, order=order, k=k):
            f = eval(compile(x, "", "eval"), {"Fr": lambda t: Poly([Fr(t)]), "sqrt": None, var: Poly([Fr(0), Fr(1)]),
                                             "abs": lambda u: (out.update(real_roots(u.p)), -u if k >> next(order) & 1 else u)[1]})
            return f
        try:
            f = cut(s)
        except (SyntaxError, TypeError, NameError):
            raise Fail("bad-input") from None
        out |= set(real_roots(f.p)) | set(real_roots(f.q))
    return out


def real_roots(p):
    """Nghiệm hữu tỉ, rồi nghiệm của phần bậc hai còn lại."""
    p, out = trim(p), []
    while len(p) > 1 and p[0] == 0:
        p, out = p[1:], [*out, Fr(0)]
    while len(p) > 3:
        n = math.lcm(*(c.denominator for c in p))
        q = [int(c * n) for c in p]
        div = lambda v: [d for d in range(1, abs(v) + 1) if v % d == 0]  # noqa: E731
        got = next((Fr(s * a, b) for b in div(q[-1]) for a in div(q[0]) for s in (1, -1)
                    if sum(c * Fr(s * a, b) ** k for k, c in enumerate(p)) == 0), None)
        bad(got is None)
        out.append(got)
        rest, carry = [], Fr(0)
        for c in reversed(p):
            carry = carry * got + c
            rest.append(carry)
        p = rest[-2::-1]
    if len(p) == 2:
        out.append(-p[0] / p[1])
    if len(p) == 3 and p[1] ** 2 >= 4 * p[0] * p[2]:
        d = root(p[1] ** 2 - 4 * p[2] * p[0])
        out += [(-p[1] + s * d) / (2 * p[2]) for s in (1, -1)]
    return out


def scan(points, true, within=ALL):
    """Tập các x làm `true` đúng, biết chỉ có thể đổi ở `points`."""
    pts = []
    for x in sorted(points):
        if not pts or not close(pts[-1], x):
            pts.append(x)
    out = [(x, x, True, True) for x in pts if true(x)]
    ends = [-INF, *pts, INF]
    for a, b in zip(ends, ends[1:]):
        mid = Fr(0) if a == -INF and b == INF else b - 1 if a == -INF else a + 1 if b == INF else (a + b) / 2
        if true(mid):
            out.append((a, b, False, False))
    return meet(tidy(out), within)


def trail(points, true, var):
    """Bảng thử: từng khoảng và từng điểm; quá 12 điểm thì không viết."""
    pts = []
    for x in sorted(points):
        if not pts or not close(pts[-1], x):
            pts.append(x)
    if len(pts) > 12:
        return "none"
    say = lambda x: "yes" if true(x) else "no"  # noqa: E731
    if not pts:
        return f"all: {say(Fr(0))}"
    out = [f"{var} < {text(pts[0])}: {say(pts[0] - 1)}"]
    for a, b in zip(pts, [*pts[1:], None]):
        out.append(f"{var} = {text(a)}: {say(a)}")
        out.append(f"{var} > {text(a)}: {say(a + 1)}" if b is None else f"{text(a)} < {var} < {text(b)}: {say((a + b) / 2)}")
    return ", ".join(out)


def ends_in(s):
    return {x for p in s for x in p[:2] if abs(x) != INF}


def solve_ineq(s, var, within=ALL):
    true, sides = statement(s, (var,))
    return scan({x for d in sides for x in turning(d, var)}, true, within)
