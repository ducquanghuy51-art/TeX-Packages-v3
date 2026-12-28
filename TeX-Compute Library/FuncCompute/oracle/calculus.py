"""Oracle của Calculus (fastfunc). Viết từ định nghĩa toán, không từ mã TeX (luật T11).

Đạo hàm, giới hạn và hệ số Taylor lấy từ tích phân Cauchy trên đường tròn phức
quanh điểm đang xét; bộ giải TeX dùng sai phân nên hai cách độc lập nhau.
"""
import cmath
import sys
from functools import lru_cache
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from oracle import Fail, cli  # noqa: E402

OBJECT = "Calculus"
COMMAND = "CalcSolveCalculus"
FIELDS = ["result", "expr", "points", "line", "inflections"]


def _fmt(x):
    v = round(float(x), 6)
    if v == 0:
        return "0"
    return f"{v:.6f}".rstrip("0").rstrip(".")


def _line(m, b):
    if float(_fmt(m)) == 0:
        return f"y = {_fmt(b)}"
    head = {"1": "x", "-1": "-x"}.get(_fmt(m), f"{_fmt(m)}*x")
    if float(_fmt(b)) == 0:
        return f"y = {head}"
    return f"y = {head} {'-' if b < 0 else '+'} {_fmt(abs(b))}"


_NAMES = {"sin": cmath.sin, "cos": cmath.cos, "tan": cmath.tan, "exp": cmath.exp,
          "ln": cmath.log, "sqrt": cmath.sqrt, "pi": cmath.pi, "e": cmath.e, "__builtins__": {}}


@lru_cache(maxsize=None)
def _compiled(expr):
    try:
        return eval("lambda x: " + str(expr).replace("^", "**"), dict(_NAMES))
    except SyntaxError as exc:
        raise Fail("bad-input") from exc


def _f(expr, z):
    try:
        return complex(_compiled(expr)(z))
    except Exception as exc:
        raise Fail("bad-input") from exc


def _coeff(expr, a, k, radius=0.5, n=64):
    """Hệ số bậc k của khai triển quanh a."""
    total = 0
    for i in range(n):
        w = cmath.exp(2j * cmath.pi * (i + 0.5) / n)
        total += _f(expr, a + radius * w) * w ** -k
    return (total / n).real / radius ** k


def _simpson(expr, a, b, n=400):
    h = (b - a) / n
    s = _f(expr, a) + _f(expr, b)
    for i in range(1, n):
        s += (4 if i % 2 else 2) * _f(expr, a + i * h)
    return (s * h / 3).real


def _poly(coeffs, a):
    base = "x" if a == 0 else f"(x{'+' if a < 0 else '-'}{_fmt(abs(a))})"
    out = ""
    for k, c in enumerate(coeffs):
        size = _fmt(abs(c))
        if size == "0":
            continue
        body = size
        if k:
            body = ("" if size == "1" else size + "*") + base + (f"^{k}" if k > 1 else "")
        if out:
            out += " - " if c < 0 else " + "
        elif c < 0:
            out = "-"
        out += body
    return out or "0"


def _curvature(expr, x, radius=0.05):
    """f'' từ tích phân Cauchy trên đường tròn bé; None ở chỗ hàm không xác định."""
    try:
        return 2 * _coeff(expr, x, 2, radius=radius, n=16)
    except (Fail, ZeroDivisionError, OverflowError):
        return None


def _inflections(expr, lo, hi, n=211):
    """Điểm mà f'' đổi dấu khi đi qua 0. Lưới lẻ nên không rơi trúng nghiệm đẹp."""
    out, last = [], None
    for i in range(n + 1):
        x = lo + (hi - lo) * i / n
        c = _curvature(expr, x)
        if c is None:
            last = None
            continue
        if abs(c) < 1e-9:
            continue
        if last and last[1] * c < 0:
            (a, fa), b = last, x
            for _ in range(60):
                m = (a + b) / 2
                fm = _curvature(expr, m) or 0.0
                if fa * fm > 0:
                    a = m
                else:
                    b = m
            here = _curvature(expr, a, radius=1e-4)  # đường tròn nhỏ không chứa cực ở gần
            if here is not None and abs(here) < 1e-3 and lo + 1e-7 < a < hi - 1e-7:
                out.append((a, _coeff(expr, a, 0, radius=0.05, n=16)))
        last = (x, c)
    return out


def solve(func, op="deriv", **kwargs):
    def number(key, default):
        raw = kwargs.get(key)
        return float(default if raw is None or str(raw).strip() == "" else str(raw))

    op = str(op or "deriv").strip()
    a = number("eval-at", 0)
    expr, point, line, bends = str(func).strip(), "", "", ""
    if op in ("deriv", "tangent"):
        res, here = _coeff(func, a, 1), _coeff(func, a, 0)
        point = f"({_fmt(a)}, {_fmt(here)})"
        line = _line(res, here - res * a)
    elif op == "area":
        res = _simpson(func, number("lower-bound", 0), number("upper-bound", 1))
    elif op == "limit":
        res = _coeff(func, a, 0)
        point = f"({_fmt(a)}, {_fmt(res)})"
    elif op == "taylor":
        coeffs = [_coeff(func, a, k) for k in range(int(number("order", 2)) + 1)]
        res, expr = coeffs[0], _poly(coeffs, a)
        point = f"({_fmt(a)}, {_fmt(res)})"
    elif op == "concavity":
        lo, hi = number("lower-bound", -5), number("upper-bound", 5)
        if lo >= hi:
            raise Fail("bad-input")
        found = _inflections(func, lo, hi)
        res, bends = len(found), ", ".join(f"({_fmt(x)}, {_fmt(y)})" for x, y in found)
        point = bends
    else:
        raise Fail("bad-input")
    return {"result": _fmt(res), "expr": expr, "points": point, "line": line, "inflections": bends}


def keys(inputs):
    parts = [f"func = {{{inputs['func']}}}"]
    for k in ("op", "eval-at", "lower-bound", "upper-bound", "order"):
        if inputs.get(k) is not None:
            parts.append(f"{k} = {inputs[k]}")
    return ", ".join(parts)


EDGE = [
    {"func": "x^2", "op": "deriv", "eval-at": "1"},
    {"func": "x^3", "op": "deriv", "eval-at": "2"},
    {"func": "x^2", "op": "area", "lower-bound": "0", "upper-bound": "1"},
    {"func": "(x^2 - 1)/(x - 1)", "op": "limit", "eval-at": "1"},
    {"func": "sin(x)/x", "op": "limit", "eval-at": "0"},
    {"func": "sin(x)", "op": "taylor", "eval-at": "0", "order": "4"},
    {"func": "exp(x)", "op": "taylor", "eval-at": "0", "order": "5"},
    {"func": "cos(x)", "op": "taylor", "eval-at": "0", "order": "6"},
    {"func": "x^3", "op": "taylor", "eval-at": "-1", "order": "3"},
    {"func": "1/(1 - x)", "op": "taylor", "eval-at": "0", "order": "3"},
    {"func": "x^3 - 3*x^2 - x + 3", "op": "concavity"},
    {"func": "x^4 - 6*x^2 + 1", "op": "concavity"},
    {"func": "x^4", "op": "concavity"},
    {"func": "2*x - 1", "op": "concavity"},
    {"func": "sin(x)", "op": "concavity"},
    {"func": "x*exp(-x)", "op": "concavity"},
    {"func": "1/(x^2 + 1)", "op": "concavity"},
    {"func": "(2*x - 1)/(x + 1)", "op": "concavity"},
    {"func": "tan(x)", "op": "concavity"},
    {"func": "1/(x - 0.33) + x", "op": "concavity"},
    {"func": "x^3", "op": "concavity", "lower-bound": "0", "upper-bound": "4"},
    {"func": "x^3", "op": "concavity", "lower-bound": "2", "upper-bound": "1"},
]

EXAMPLES = [
    (
        {"func": "x^2", "op": "deriv", "eval-at": "1"},
        {"result": "2", "expr": "x^2", "points": "(1, 1)", "line": "y = 2*x - 1", "inflections": ""},
    ),
    (
        {"func": "x^3 - 3*x^2", "op": "concavity"},
        {"result": "1", "expr": "x^3 - 3*x^2", "points": "(1, -2)", "line": "", "inflections": "(1, -2)"},
    ),
]


def cases(rng, count):
    out = list(EDGE)
    while len(out) < count:
        c = rng.randint(1, 4)
        p = rng.randint(1, 3)
        op = rng.choice(["deriv", "area", "concavity"])
        if op == "deriv":
            x0 = rng.randint(-3, 3)
            out.append({"func": f"{c}*x^{p}", "op": "deriv", "eval-at": str(x0)})
        elif op == "concavity":
            b, d = rng.randint(-6, 6), rng.randint(-5, 5)
            out.append({"func": f"{c}*x^3 + ({b})*x^2 + ({d})*x", "op": "concavity"})
        else:
            a = rng.randint(0, 2)
            b = a + rng.randint(1, 3)
            out.append({"func": f"{c}*x^{p}", "op": "area", "lower-bound": str(a), "upper-bound": str(b)})
    return out


if __name__ == "__main__":
    cli(sys.modules[__name__])
