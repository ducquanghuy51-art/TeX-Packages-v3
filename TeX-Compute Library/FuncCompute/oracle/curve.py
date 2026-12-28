"""Oracle của Curve (fastfunc). Viết từ định nghĩa toán, không từ mã TeX (luật T11).

Phương trình được khai triển thành đa thức hai biến chính xác; loại conic và
kích thước suy từ các bất biến (định thức, trị riêng), không từ các điểm thử.
`path` là dãy điểm dày, do Atlas đối chiếu trên hình nên không so ở đây.
"""
import math
from fractions import Fraction
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from oracle import Fail, cli  # noqa: E402

OBJECT = "Curve"
COMMAND = "CalcSolveCurve"
FIELDS = ["conic-type", "intersections", "line-relation", "analysis"]


def _fmt(x):
    v = round(float(x), 6)
    if v == 0:
        return "0"
    return f"{v:.6f}".rstrip("0").rstrip(".")


class _Poly(dict):
    """Đa thức hai biến: {(bậc x, bậc y): hệ số}."""

    @staticmethod
    def _of(v):
        return v if isinstance(v, _Poly) else _Poly({(0, 0): Fraction(v)})

    def __add__(self, o, k=1):
        out = _Poly(self)
        for key, c in self._of(o).items():
            out[key] = out.get(key, 0) + k * c
        return out

    def __sub__(self, o):
        return self.__add__(o, -1)

    def __mul__(self, o):
        out = _Poly()
        for (i, j), c in self.items():
            for (p, q), d in self._of(o).items():
                out[i + p, j + q] = out.get((i + p, j + q), 0) + c * d
        return out

    def __truediv__(self, o):
        return self * (1 / Fraction(self._of(o)[0, 0]))

    def __pow__(self, n):
        out = _Poly({(0, 0): Fraction(1)})
        for _ in range(n):
            out = out * self
        return out

    def __neg__(self):
        return self * -1

    __radd__ = __add__
    __rmul__ = __mul__

    def __rsub__(self, o):
        return self._of(o) - self


def _read(eq):
    ns = {"x": _Poly({(1, 0): Fraction(1)}), "y": _Poly({(0, 1): Fraction(1)}), "__builtins__": {}}
    try:
        left, right = (_Poly._of(eval(s.strip().replace("^", "**"), ns)) for s in str(eq).split("="))
    except Exception as exc:
        raise Fail("bad-input") from exc
    poly = left - right
    if any(sum(key) > 2 and c for key, c in poly.items()):
        raise Fail("bad-input")
    return [poly.get(key, Fraction(0)) for key in ((2, 0), (1, 1), (0, 2), (1, 0), (0, 1), (0, 0))]


def _analyse(eq):
    a, b, c, d, e, f = _read(eq)
    if a == b == c == 0:
        if d == e == 0:
            raise Fail("bad-input")
        return "line", "ok"
    disc = b * b - 4 * a * c
    det = 4 * a * c * f + b * d * e - a * e * e - c * d * d - f * b * b
    if det == 0:
        raise Fail("bad-input")
    turn = math.atan2(b, a - c) / 2 if b else 0.0
    cs, sn = math.cos(turn), math.sin(turn)
    along = float(a) * cs * cs + float(b) * cs * sn + float(c) * sn * sn
    across = float(a + c) - along
    tail = f"; angle = {_fmt(math.degrees(turn))}" if b else ""
    if disc == 0:
        du, dv = float(d) * cs + float(e) * sn, float(e) * cs - float(d) * sn
        if abs(along) > abs(across):
            u = -du / (2 * along)
            v, p = (along * u * u - float(f)) / dv, -dv / (4 * along)
        else:
            v = -dv / (2 * across)
            u, p = (across * v * v - float(f)) / du, -du / (4 * across)
        vertex = f"({_fmt(cs * u - sn * v)}, {_fmt(sn * u + cs * v)})"
        return "parabola", f"vertex = {vertex}; p = {_fmt(p)}{tail}"
    x0, y0 = (2 * c * d - b * e) / disc, (2 * a * e - b * d) / disc
    level = -float(a * x0 * x0 + b * x0 * y0 + c * y0 * y0 + d * x0 + e * y0 + f)
    first, second = level / along, level / across
    if disc < 0:
        if first < 0:
            raise Fail("bad-input")
        kind = "ellipse"
    else:
        kind = "hyperbola"
        if first < 0:
            first, second = second, first
    half = f"a = {_fmt(math.sqrt(abs(first)))}; b = {_fmt(math.sqrt(abs(second)))}"
    return kind, f"center = ({_fmt(x0)}, {_fmt(y0)}); {half}{tail}"


def solve(eq, **kwargs):
    if kwargs.get("x-expr") and kwargs.get("y-expr"):
        kind, text = "parametric", "ok"
    else:
        kind, text = _analyse(eq)
    return {"conic-type": kind, "intersections": "", "line-relation": "none", "analysis": text}


def keys(inputs):
    return ", ".join(f"{k} = {{{v}}}" for k, v in inputs.items())


EDGE = [
    {"eq": "x^2 + y^2 = 1"},
    {"eq": "x^2 - y^2 = 1"},
    {"eq": "y = x^2"},
    {"eq": "x + y = 1"},
    {"eq": "(x-1)^2/9 + (y+2)^2/4 = 1"},
    {"eq": "x^2/4 - y^2/9 = 1"},
    {"eq": "y^2/4 - x^2/9 = 1"},
    {"eq": "y^2 = 4*x"},
    {"eq": "x*y = 1"},
    {"eq": "x^2 + x*y + y^2 = 3"},
    {"eq": "x^2 + y^2 = -1"},
    {"eq": "x^2 - y^2 = 0"},
    {"eq": "y = x^3"},
    {"eq": "x = 0", "x-expr": "2*cos(t)", "y-expr": "sin(2*t)", "t-range": "0, 6.283"},
]

EXAMPLES = [
    (
        {"eq": "(x-1)^2/9 + (y+2)^2/4 = 1"},
        {
            "conic-type": "ellipse",
            "intersections": "",
            "line-relation": "none",
            "analysis": "center = (1, -2); a = 3; b = 2",
        },
    ),
]


def cases(rng, count):
    out = list(EDGE)
    while len(out) < count:
        h, k = rng.randint(-3, 3), rng.randint(-3, 3)
        a, b = rng.randint(1, 5), rng.randint(1, 5)
        kind = rng.randrange(5)
        if kind == 0:
            eq = f"(x-({h}))^2/{a * a} + (y-({k}))^2/{b * b} = 1"
        elif kind == 1:
            eq = f"(x-({h}))^2/{a * a} - (y-({k}))^2/{b * b} = 1"
        elif kind == 2:
            eq = f"y = {a}*x^2 + ({h})*x + ({k})"
        elif kind == 3:
            eq = f"x = -{a}*y^2 + ({h})*y + ({k})"
        else:
            eq = f"{a}*x + ({k})*y = {h}"
        out.append({"eq": eq})
    return out


if __name__ == "__main__":
    cli(sys.modules[__name__])
