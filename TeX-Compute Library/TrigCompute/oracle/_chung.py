"""Phần dùng chung của các oracle fasttrig: đọc biểu thức, tìm nghiệm, gộp họ nghiệm."""
import ast
import cmath
import math
import re
import sys
from fractions import Fraction as Fr
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from oracle import Fail  # noqa: E402

NO, INF, TAU = "undefined", math.inf, 2 * math.pi
NAMES = ("sin", "cos", "tan", "cot")


def bad(test=True):
    if test:
        raise Fail("bad-input")


def text(v):
    if isinstance(v, bool):
        return "true" if v else "false"
    if v is None:
        return NO
    if isinstance(v, str):
        return v
    if abs(v) == INF:
        return "+infinity" if v > 0 else "-infinity"
    if abs(v - round(v)) < 1e-10:
        return str(round(v))
    return f"{float(v):.12f}".rstrip("0")


def row(vs):
    return ", ".join(text(v) for v in vs)


def split(s, mark=","):
    """Tách ở `mark` nằm ngoài mọi ngoặc, bỏ phần rỗng."""
    out, depth, start = [], 0, 0
    for i, ch in enumerate(s):
        depth += (ch in "([{") - (ch in ")]}")
        if depth == 0 and ch == mark:
            out.append(s[start:i])
            start = i + 1
    return [x.strip() for x in [*out, s[start:]] if x.strip()]


def keys(inputs):
    return ", ".join(f"{k} = {{{v}}}" for k, v in inputs.items())


def make_cases(edge, some, limit=200):
    def cases(rng, count):
        out = list(edge)
        while len(out) < min(count, limit):
            out.append(some(rng))
        return out
    return cases


# ---- Biểu thức
def python_of(s):
    s = str(s).replace("^", "**").replace("{", "(").replace("}", ")")
    s = re.sub(r"(\d|\))\s*(?=[A-Za-z(])", r"\1*", s)
    s = re.sub(r"\bpi\s*(?=[A-Za-z(])", "pi*", s)
    return re.sub(r"\)\s*(?=\d)", ")*", s).strip()


def size(z):
    return z if z.real >= 0 else -z


class Expression:
    """Biểu thức của các chữ `names`; góc tính bằng độ nếu `deg`."""

    def __init__(self, s, names=(), deg=False):
        try:
            self.tree = ast.parse(python_of(s), mode="eval").body
        except SyntaxError:
            raise Fail("bad-input") from None
        used = {n.id for n in ast.walk(self.tree) if isinstance(n, ast.Name)}
        bad(not used <= {*NAMES, "sqrt", "abs", "pi", *names})
        self.names, self.deg = tuple(names), deg

    def of(self, node):
        code = compile(ast.fix_missing_locations(ast.Expression(node)), "", "eval")
        unit = math.pi / 180 if self.deg else 1
        tools = {"sin": lambda u: cmath.sin(u * unit), "cos": lambda u: cmath.cos(u * unit), "sqrt": cmath.sqrt, "abs": size, "pi": math.pi,
                 "tan": lambda u: cmath.sin(u * unit) / cmath.cos(u * unit), "cot": lambda u: cmath.cos(u * unit) / cmath.sin(u * unit)}

        def at(*vals):
            try:
                return complex(eval(code, {**tools, "__builtins__": {}}, dict(zip(self.names, vals))))
            except (ZeroDivisionError, OverflowError):
                return complex(math.nan, 0)
        return at

    def __call__(self, *vals):
        z = self.of(self.tree)(*vals)
        return z.real if abs(z.imag) < 1e-9 * (1 + abs(z)) else math.nan

    def lows(self):
        """Những phần phải khác 0: mẫu số, cos của góc trong tan, sin của góc trong cot."""
        out = []
        for n in ast.walk(self.tree):
            if isinstance(n, ast.BinOp) and isinstance(n.op, ast.Div):
                out.append(n.right)
            if isinstance(n, ast.BinOp) and isinstance(n.op, ast.Pow) and isinstance(n.right, ast.UnaryOp):
                out.append(n.left)
            if isinstance(n, ast.Call) and n.func.id in ("tan", "cot"):
                out.append(ast.Call(ast.Name({"tan": "cos", "cot": "sin"}[n.func.id], ast.Load()), n.args, []))
        return [self.of(n) for n in out if self.has(n)]

    def has(self, node):
        return any(isinstance(n, ast.Name) and n.id == self.names[0] for n in ast.walk(node))

    def slopes(self):
        """Hệ số của biến trong từng góc; None nếu biến đứng ngoài các hàm hoặc góc không bậc nhất."""
        found, alone = [], []

        def walk(n):
            if isinstance(n, ast.Call) and n.func.id in NAMES:
                if self.has(n):
                    f = self.of(n.args[0])
                    a, b, c = f(0).real, f(1).real, f(3).real
                    alone.append(abs(c - a - 3 * (b - a)) > 1e-9)
                    found.append((b - a) * (math.pi / 180 if self.deg else 1))
            elif isinstance(n, ast.Name):
                alone.append(n.id == self.names[0])
            else:
                for x in ast.iter_child_nodes(n):
                    walk(x)
        walk(self.tree)
        return None if any(alone) else found


def number(s):
    v = Expression(s)()
    bad(math.isnan(v))
    return v


def period_of(slopes, deg=False):
    """Chu kỳ chung của các góc có hệ số cho trước; None nếu không có."""
    if slopes is None:
        return None
    slopes = [abs(a) for a in slopes if abs(a) > 1e-12]
    if not slopes:
        return 360.0 if deg else TAU
    n = 1
    for a in slopes:
        r = Fr(a / slopes[0]).limit_denominator(500)
        if abs(float(r) - a / slopes[0]) > 1e-9:
            return None
        n = math.lcm(n, r.denominator)
    g = math.gcd(*(round(a / slopes[0] * n) for a in slopes))
    return TAU * n / slopes[0] / g


# ---- Nghiệm: đổi dấu của f, hoặc f = 0 ở chỗ f' đổi dấu; đạo hàm lấy theo bước ảo
def slope(f):
    return lambda x: f(complex(x, 1e-30)).imag / 1e-30


def cross(f, a, b):
    """Chỗ hàm thực f đổi dấu giữa a và b."""
    u = f(a)
    for _ in range(200):
        c = (a + b) / 2
        if c in (a, b):
            break
        v = f(c)
        if v == 0:
            return c
        if (v > 0) == (u > 0):
            a, u = c, v
        else:
            b = c
    return (a + b) / 2


def zeros(f, lo, hi, holes=()):
    """Mọi số 0 của hàm f(z) trên [lo, hi], trừ các chỗ trong `holes`."""
    count = 1500
    w = (hi - lo) / count
    real, turn = (lambda x: f(x).real), slope(f)
    xs = [lo - w * .37 + w * i * 1.0007 for i in range(count + 2)]
    out = []
    for a, b in zip(xs, xs[1:]):
        for g, touch in ((real, False), (turn, True)):
            u, v = g(a), g(b)
            if u == 0 or v == 0 or (u > 0) != (v > 0):
                x = a if u == 0 else b if v == 0 else cross(g, a, b)
                if abs(f(x)) < (1e-11 if touch else 1e-7):
                    out.append(x)
    out = [0.0 if abs(x) < 1e-12 else x for x in out if lo - 1e-10 <= x <= hi + 1e-10]
    kept = []
    for x in sorted(out):
        if not any(abs(x - y) < 1e-6 for y in [*kept, *holes]):
            kept.append(x)
    return kept


def flat(f, lo, hi):
    return all(abs(f(lo + (hi - lo) * t)) < 1e-10 for t in (.137, .291, .533, .711, .877))


def window(T):
    return -T / 2 + 1e-6 * T, T / 2 + 1e-6 * T


# ---- Họ nghiệm
def join(spots, T):
    """Gộp các điểm (chỗ, nhãn) của một chu kỳ thành ít họ nhất: (gốc, bước, nhãn)."""
    def near(p, q):
        d = abs(p[0] - q[0]) / T % 1
        return p[1] == q[1] and min(d, 1 - d) < 4e-6
    left = []
    for p in spots:
        if not any(near(p, q) for q in left):
            left.append(p)
    out = []
    for n in range(len(left), 0, -1):
        for p in list(left):
            if p not in left or len(left) < n:
                continue
            same = [next((q for q in left if near(q, (p[0] + T * i / n, p[1]))), None) for i in range(1, n + 1)]
            if None not in same:
                base = min(same, key=lambda q: abs(q[0]) - 1e-7 * (q[0] > 0))
                left = [q for q in left if q not in same]
                out.append((base[0], T / n, base[1]))
    return sorted(out, key=lambda q: abs(q[0]) - 1e-7 * (q[0] > 0))


def family(b, s):
    return f"{text(b)} + k*{text(s)}" if abs(b) > 1e-10 else f"k*{text(s)}"


def families(fam):
    return ", ".join(family(b, s) for b, s, _ in fam)


def general(fam, var):
    """Hai họ có gốc đối nhau, cùng bước thì viết chung một dấu +-."""
    def twin(b, s):
        return abs(b) > 1e-9 and any(abs(c + b) < 1e-9 and abs(u - s) < 1e-9 for c, u, _ in fam)
    return " or ".join(f"{var} = {'+-' if twin(b, s) else ''}{family(b, s)}" for b, s, _ in fam if b > 0 or not twin(b, s)) or "none"


class Interval:
    def __init__(self, s, scale=1.0):
        m = re.fullmatch(r"\{?\s*([\[(])(.*)([\])])\s*\}?", s.strip())
        bad(not m)
        ends = split(m[2])
        bad(len(ends) != 2)
        self.ends = [number(x) for x in ends]
        if "pi" not in s:
            self.ends = [x * scale for x in self.ends]
        self.shut = (m[1] == "[", m[3] == "]")
        bad(self.ends[0] >= self.ends[1])

    def __contains__(self, x):
        (a, b), (p, q) = self.ends, self.shut
        return x > a - (1e-9 if p else -1e-9) and x < b + (1e-9 if q else -1e-9)

    def write(self, show=text):
        return f"{'(['[self.shut[0]]}{show(self.ends[0])}, {show(self.ends[1])}{')]'[self.shut[1]]}"


def listed(fam, where):
    lo, hi = where.ends
    out = [b + k * s for b, s, _ in fam for k in range(math.ceil((lo - b) / s - 1e-9), math.floor((hi - b) / s + 1e-9) + 1)]
    return sorted(x for x in out if x in where)


def one_turn(T, deg=False):
    """Một vòng từ 0, hoặc một chu kỳ khi vòng không chứa đúng một số chu kỳ."""
    whole = 360 if deg else TAU
    r = whole / T
    return Interval(f"[0, {whole if abs(r - round(r)) < 1e-9 or fraction(r) else T!r})")


def fraction(r, most=1000):
    q = Fr(r).limit_denominator(most)
    return q if abs(float(q) - r) < 1e-10 * max(1, abs(r)) else None


def read_family(s):
    """Họ b + k*s viết với một chữ, thường là k."""
    names = set(re.findall(r"[A-Za-z]+", python_of(s))) - {*NAMES, "sqrt", "pi", "abs"}
    bad(len(names) > 1)
    f = Expression(s, tuple(names) or ("k",))
    b, step = f(0), abs(f(1) - f(0))
    bad(step < 1e-12)
    return b, step


def left_right(eq, names, deg, mark="="):
    parts = eq.split(mark)
    bad(len(parts) != 2 or not all(x.strip() for x in parts))
    return Expression(f"({parts[0]}) - ({parts[1]})", names, deg)


def excluded_by(exclude, var, deg):
    """Các hàm bằng 0 ở những chỗ phải loại, kèm hệ số của biến."""
    out = []
    for s in split(re.sub(r"^\{(.*)\}$", r"\1", (exclude or "").strip())):
        parts = split(s, "=")
        if len(parts) == 2 and parts[0] != var:
            e = left_right(s, (var,), deg)
            out.append((e.of(e.tree), e.slopes()))
        else:
            b, step = read_family(parts[-1])
            out.append((lambda z, b=b, step=step: cmath.sin(math.pi * (z - b) / step), [math.pi / step]))
    return out


def holes_in(lows, lo, hi):
    out = []
    for f in lows:
        out += [x for x in zeros(f, lo, hi) if not any(abs(x - y) < 1e-6 for y in out)]
    return sorted(out)
