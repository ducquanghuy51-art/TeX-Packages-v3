"""Oracle của Calculus (fastfunc). Viết từ định nghĩa toán, không từ mã TeX (luật T11).

Đạo hàm, giới hạn và hệ số Taylor lấy từ tích phân Cauchy trên đường tròn phức
quanh điểm đang xét; bộ giải TeX dùng sai phân nên hai cách độc lập nhau.
"""
import cmath
import math
import sys
from fractions import Fraction
from functools import lru_cache
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from oracle import Fail, cli  # noqa: E402

OBJECT = "Calculus"
COMMAND = "CalcSolveCalculus"
FIELDS = ["result", "line"]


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
          "ln": cmath.log, "sqrt": cmath.sqrt, "abs": lambda z: abs(z.real), "pi": cmath.pi, "e": cmath.e, "__builtins__": {}}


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


def solve(op, function=None, at=None, between=None, lower=None, upper=None, **kwargs):
    line = "undefined"
    if op in ("deriv", "tangent"):
        a = float(Fraction(at))
        res = _coeff(function, a, int(kwargs.get("order", 1))) * math.factorial(int(kwargs.get("order", 1)))
        if op == "tangent":
            line = _line(res, _coeff(function, a, 0) - res * a)
    elif op == "limit":
        res = _coeff(function, float(Fraction(at)), 0)
    elif op == "integral":
        res = _simpson(function, float(Fraction(lower)), float(Fraction(upper)))
    elif op == "area":
        f, g = (between.split(",") + ["0*x"])[:2]
        res = _simpson(f"abs(({f}) - ({g}))", float(Fraction(lower)), float(Fraction(upper)))
    else:
        raise Fail("bad-input")
    return {"result": _fmt(res), "line": line}


def keys(inputs):
    return ", ".join(f"{k} = {{{v}}}" for k, v in inputs.items()) + ", decimals = 6"


EDGE = [
    {"op": "deriv", "function": "x^2", "at": "1"},
    {"op": "deriv", "function": "x*sin(x)", "at": "1/2", "order": "2"},
    {"op": "deriv", "function": "(x + 1)/(x - 2)", "at": "0"},
    {"op": "tangent", "function": "x^3 - 2*x", "at": "1/2"},
    {"op": "tangent", "function": "sqrt(x)", "at": "4"},
    {"op": "tangent", "function": "exp(x)", "at": "0"},
    {"op": "limit", "function": "(x^2 - 1)/(x - 1)", "at": "1"},
    {"op": "limit", "function": "sin(x)/x", "at": "0"},
    {"op": "limit", "function": "(1 - cos(x))/x^2", "at": "0"},
    {"op": "integral", "function": "x*exp(x)", "lower": "0", "upper": "1"},
    {"op": "integral", "function": "sin(x)^2", "lower": "0", "upper": "2"},
    {"op": "integral", "function": "1/(x^2 + 1)", "lower": "-1", "upper": "1"},
    {"op": "integral", "function": "x^2", "lower": "2", "upper": "0"},
    {"op": "area", "between": "x^3 - x", "lower": "-2", "upper": "2"},
    {"op": "area", "between": "x^2, x + 2", "lower": "-1", "upper": "2"},
    {"op": "area", "between": "exp(x), 1", "lower": "-1", "upper": "1"},
]

EXAMPLES = [
    ({"op": "deriv", "function": "x^2", "at": "1"}, {"result": "2", "line": "undefined"}),
    ({"op": "tangent", "function": "x^2", "at": "1"}, {"result": "2", "line": "y = 2*x - 1"}),
    ({"op": "area", "between": "x^3 - x", "lower": "-2", "upper": "2"}, {"result": "5", "line": "undefined"}),
]


def cases(rng, count):
    out = list(EDGE)
    while len(out) < min(count, 80):
        b, c, d = rng.randint(1, 4), rng.randint(-4, 4), rng.randint(-3, 3)
        f = f"{b}*x^{rng.randint(1, 3)} + ({c})*x + ({d})"
        a = rng.randint(-2, 2)
        op = rng.choice(["deriv", "tangent", "limit", "integral"])
        ends = {"lower": str(a), "upper": str(a + rng.randint(1, 3))} if op == "integral" else {"at": str(a)}
        out.append({"op": op, "function": f, **ends})
    return out


if __name__ == "__main__":
    cli(sys.modules[__name__])
