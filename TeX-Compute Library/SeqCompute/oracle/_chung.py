"""Phần dùng chung của các oracle fastseq."""
import ast
import math
import re
import sys
from fractions import Fraction as Fr
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from oracle import Fail  # noqa: E402

NO = "undefined"


def bad(test=True):
    if test:
        raise Fail("bad-input")


def text(v):
    if isinstance(v, bool):
        return "true" if v else "false"
    if isinstance(v, (Fr, int)):
        return str(Fr(v))
    if isinstance(v, str):
        return v
    return f"{v:.15f}".rstrip("0").rstrip(".") if abs(v) < 1e15 else f"{v:.15g}"


def row(vs):
    return ", ".join(text(v) for v in vs)


def num(s):
    s = str(s).replace(" ", "")
    scale = 100 if s.endswith("%") else 1
    try:
        return Fr(s.rstrip("%")) / scale
    except (ValueError, ZeroDivisionError):
        raise Fail("bad-input") from None


def whole(s, lo, hi):
    bad(not re.fullmatch(r"-?\d{1,8}", str(s).strip()))
    bad(not lo <= int(s) <= hi)
    return int(s)


def keys(inputs):
    return ", ".join(f"{k} = {{{v}}}" for k, v in inputs.items()).replace("%", r"\%")


def make_cases(edge, some, limit=200):
    def cases(rng, count):
        out = list(edge)
        while len(out) < min(count, limit):
            out.append(some(rng))
        return out
    return cases


# ---- Biểu thức theo một biến: tính chính xác khi được, số thực khi không
def python_of(s):
    s = str(s).replace(" ", "").replace("^", "**").replace("{", "(").replace("}", ")")
    s = re.sub(r"(\d|\))(?=[A-Za-z(])", r"\1*", s)
    s = re.sub(r"\)(?=\d)", ")*", s)
    return re.sub(r"\d+(\.\d+)?", lambda m: f"Fr('{m[0]}')", s)


def root(x):
    if isinstance(x, Fr):
        bad(x < 0)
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
    """a/b và a**b đi qua over, raised để giữ phân số."""
    def visit_BinOp(self, node):
        self.generic_visit(node)
        name = {ast.Div: "over", ast.Pow: "raised"}.get(type(node.op))
        return ast.Call(ast.Name(name, ast.Load()), [node.left, node.right], []) if name else node


TOOLS = {"Fr": Fr, "over": over, "raised": raised, "sqrt": root, "abs": abs, "pi": math.pi, "e": math.e,
         "exp": math.exp, "ln": math.log, "sin": math.sin, "cos": math.cos, "tan": math.tan}


def function(s, names=("n",)):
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
    return at


# ---- Đa thức: hệ số từ bậc 0
def trim(p):
    p = list(p)
    while p and p[-1] == 0:
        p.pop()
    return p


def through(vals, start=0):
    """Đa thức bậc nhỏ nhất đi qua (start, v0), (start+1, v1), … bằng sai phân Newton."""
    out, base, fact, k, vals = [Fr(0)], [Fr(1)], 1, 0, list(vals)
    while vals and any(vals):
        c = Fr(vals[0]) / fact
        out = [(out[i] if i < len(out) else 0) + (c * base[i] if i < len(base) else 0) for i in range(max(len(out), len(base)))]
        x = start + k
        base = [(base[i - 1] if i else 0) - (x * base[i] if i < len(base) else 0) for i in range(len(base) + 1)]
        k, fact = k + 1, fact * (k + 1)
        vals = [b - a for a, b in zip(vals, vals[1:])]
    return trim(out)


def poly_text(p, x="n"):
    """2*n^2 - n + 1, bậc cao trước."""
    out = ""
    for k in range(len(p) - 1, -1, -1):
        c = p[k]
        if c == 0:
            continue
        name = "" if k == 0 else x if k == 1 else f"{x}^{k}"
        body = str(abs(c)) if not name else name if abs(c) == 1 else f"{abs(c)}*{name}"
        out += ("-" if c < 0 else "") + body if not out else (" - " if c < 0 else " + ") + body
    return out or "0"


def roots_of(p):
    """Nghiệm thực của đa thức hệ số hữu tỉ, xếp tăng: nghiệm hữu tỉ, rồi bậc hai."""
    p, out = trim(p), []
    while len(p) > 1 and p[0] == 0:
        p, out = p[1:], out + [Fr(0)]
    while len(p) > 3:
        n = math.lcm(*(c.denominator for c in p))
        q = [int(c * n) for c in p]
        found = next((Fr(s * a, b) for b in divisors(q[-1]) for a in divisors(q[0]) for s in (1, -1)
                      if sum(c * Fr(s * a, b) ** k for k, c in enumerate(p)) == 0), None)
        bad(found is None)
        out.append(found)
        rest, carry = [], Fr(0)
        for c in reversed(p):
            carry = carry * found + c
            rest.append(carry)
        p = rest[-2::-1]
    if len(p) == 2:
        out.append(-p[0] / p[1])
    if len(p) == 3:
        disc = p[1] ** 2 - 4 * p[2] * p[0]
        if disc >= 0:
            out += [(-p[1] + s * root(disc)) / (2 * p[2]) for s in (1, -1)]
    return sorted(set(out))


def divisors(n):
    return [d for d in range(1, abs(n) + 1) if n % d == 0]


# ---- Hệ thức truy hồi: u_(n+1) = … thành hàm của (chỉ số mới, số hạng trước, số hạng trước nữa)
def recurrence_of(s):
    s = str(s).replace(" ", "")
    left, right = s.split("=") if "=" in s else ("u_(n+1)", s)
    mark = r"[A-Za-z]_(?:\(n([+-]\d+)?\)|\{n([+-]\d+)?\}|n)"
    got = re.fullmatch(mark, left)
    bad(not got)
    up = int(got[1] or got[2] or 0)
    lags = set()

    def name(m):
        lag = up - int(m[1] or m[2] or 0)
        bad(lag not in (1, 2))
        lags.add(lag)
        return "(uone)" if lag == 1 else "(utwo)"

    right = re.sub(r"(\d)(?=[A-Za-z]_)", r"\1*", right)
    body = re.sub(mark, name, right)
    body = re.sub(r"(?<![A-Za-z])n(?![A-Za-z])", f"(n-{up})" if up else "(n)", body)
    return function(body, ("n", "uone", "utwo")), max(lags, default=1), bool(re.search(r"\(n(-\d+)?\)", body))


def shorten(v):
    """Phân số quá dài thì chuyển sang số thập phân."""
    if isinstance(v, Fr) and max(len(str(abs(v.numerator))), len(str(v.denominator))) > 20:
        return float(v)
    return v


def run(step, order, init, start, count):
    seq = [num(x) for x in init.split(",")][:count]
    bad(len(init.split(",")) < order)
    while len(seq) < count:
        seq.append(shorten(step(Fr(start + len(seq)), seq[-1], seq[-2] if order == 2 else Fr(0))))
    return seq
