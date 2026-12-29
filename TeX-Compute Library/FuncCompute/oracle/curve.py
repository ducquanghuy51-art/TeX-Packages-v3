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
FIELDS = ["conic-type", "center", "axes", "eccentricity", "analysis"]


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


def solve(eq, **kwargs):
    a, b, c, d, e, f = _read(eq)
    disc = b * b - 4 * a * c
    det = 4 * a * c * f + b * d * e - a * e * e - c * d * d - f * b * b
    if det == 0:
        raise Fail("bad-input")
    turn = math.atan2(b, a - c) / 2 if b else 0.0
    cs, sn = math.cos(turn), math.sin(turn)
    along = float(a) * cs * cs + float(b) * cs * sn + float(c) * sn * sn
    across = float(a + c) - along
    if disc == 0:
        down, flat = float(d) * cs + float(e) * sn, float(e) * cs - float(d) * sn
        p = abs(flat / (2 * along)) if abs(along) > abs(across) else abs(down / (2 * across))
        return {"conic-type": "parabola", "center": "undefined", "axes": "undefined", "eccentricity": "1",
                "analysis": f"p = {_fmt(p)}"}
    x0, y0 = (2 * c * d - b * e) / disc, (2 * a * e - b * d) / disc
    level = -float(a * x0 * x0 + b * x0 * y0 + c * y0 * y0 + d * x0 + e * y0 + f)
    first, second = level / along, level / across
    if disc < 0:
        if first < 0:
            raise Fail("bad-input")
        first, second = max(first, second), min(first, second)
        kind = "circle" if abs(first - second) < 1e-12 else "ellipse"
        focal = math.sqrt(abs(first - second))
    else:
        kind = "hyperbola"
        first, second = max(first, second), -min(first, second)
        focal = math.sqrt(first + second)
    big, small = math.sqrt(first), math.sqrt(second)
    return {"conic-type": kind, "center": f"({_fmt(x0)}, {_fmt(y0)})", "axes": f"{_fmt(big)}, {_fmt(small)}",
            "eccentricity": _fmt(focal / big), "analysis": f"a = {_fmt(big)}, b = {_fmt(small)}, c = {_fmt(focal)}"}


def keys(inputs):
    return f"eq = {{{inputs['eq']}}}, decimals = 6"


EDGE = [{"eq": e} for e in [
    "x^2 + y^2 = 1", "x^2 - y^2 = 1", "y = x^2", "(x-1)^2/9 + (y+2)^2/4 = 1", "x^2/4 - y^2/9 = 1",
    "y^2/4 - x^2/9 = 1", "y^2 = 4*x", "x^2/4 + y^2/9 = 1", "x^2 + y^2 - 2*x + 4*y = 4",
]]

EXAMPLES = [
    (
        {"eq": "x^2/25 + y^2/9 = 1"},
        {"conic-type": "ellipse", "center": "(0, 0)", "axes": "5, 3", "eccentricity": "0.8",
         "analysis": "a = 5, b = 3, c = 4"},
    ),
]


def cases(rng, count):
    out = list(EDGE)
    while len(out) < min(count, 60):
        h, k, a, b = rng.randint(-3, 3), rng.randint(-3, 3), rng.randint(1, 5), rng.randint(1, 5)
        out.append({"eq": rng.choice([
            f"(x-({h}))^2/{a * a} + (y-({k}))^2/{b * b} = 1", f"(x-({h}))^2/{a * a} - (y-({k}))^2/{b * b} = 1",
            f"y = {a}*x^2 + ({h})*x + ({k})", f"x = -{a}*y^2 + ({h})*y + ({k})"])})
    return out


if __name__ == "__main__":
    cli(sys.modules[__name__])
