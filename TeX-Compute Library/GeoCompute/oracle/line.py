"""Oracle của Line (fastgeo). Viết từ định nghĩa toán, không từ mã TeX (luật T11)."""
import math
import re
import sys
from fractions import Fraction
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from oracle import Fail, cli  # noqa: E402

OBJECT = "Line"
COMMAND = "GeoSolveLine"
FIELDS = ["a", "b", "c", "slope", "length", "angle"]
_PT = re.compile(r"\(([^(),]+),([^(),]+)\)")

def _fmt(x):
    v = round(x, 6)
    if v == 0:
        return "0"
    s = f"{v:.6f}".rstrip("0").rstrip(".")
    return "0" if s in ("", "-0") else s

def _side(text):
    """Hệ số (x, y, tự do) của một vế bậc nhất viết như 3x - 2y + 6."""
    out = [0.0, 0.0, 0.0]
    text = text.replace(" ", "")
    if not re.fullmatch(r"([+-]?(\d+(\.\d+)?)?[xy]?)+", text):
        raise Fail("bad-input")
    for sign, num, var in re.findall(r"([+-]?)(\d+(?:\.\d+)?)?([xy]?)", text):
        if num or var:
            out[{"x": 0, "y": 1, "": 2}[var]] += float(sign + (num or "1"))
    return out

def _num(t):
    """Số nguyên, thập phân hoặc phân số."""
    try:
        return float(Fraction(str(t).replace(" ", "")))
    except (ValueError, ZeroDivisionError):
        raise Fail("bad-input")

def _pts(raw):
    return [(_num(x), _num(y)) for x, y in _PT.findall(str(raw or ""))]

def solve(points=None, eq=None):
    if points is None and eq is not None:
        left, _, right = str(eq).partition("=")
        a, b, c = (u - v for u, v in zip(_side(left), _side(right or "0")))
        if a == b == 0:
            raise Fail("bad-input")
        return {
            "a": _fmt(a), "b": _fmt(b), "c": _fmt(c),
            "slope": _fmt(-a / b) if b else "undefined", "length": "undefined",
            "angle": _fmt(math.degrees(math.atan(-a / b))) if b else "90",
        }
    pts = _pts(points)
    if len(pts) < 2 or pts[0] == pts[1]:
        raise Fail("bad-input")
    (x1, y1), (x2, y2) = pts[0], pts[1]
    dx, dy = x2 - x1, y2 - y1
    return {
        "a": _fmt(dy), "b": _fmt(-dx), "c": _fmt(dx * y1 - dy * x1),
        "slope": _fmt(dy / dx) if dx else "undefined", "length": _fmt(math.hypot(dx, dy)),
        "angle": _fmt(math.degrees(math.atan2(dy, dx))),
    }


def keys(inputs):
    return ", ".join(f"{k} = {{{v}}}" for k, v in inputs.items())


EDGE = [
    {"points": "(0,0), (3,4)"}, {"points": "(1,1), (4,1)"}, {"points": "(2,0), (2,5)"},
    {"points": "(1/2,0), (2,-3/4)"}, {"points": "(1,1), (1,1)"},
    {"eq": "3x - 2y + 6 = 0"}, {"eq": "y = 2x - 1"}, {"eq": "x = 4"}, {"eq": "2y = 5"}, {"eq": "x + y = 0"},
]
EXAMPLES = [({"points": "(0,0), (3,4)"}, {"a": "4", "b": "-3", "c": "0", "slope": "1.333333", "length": "5", "angle": "53.130102"})]


def cases(rng, count):
    out = list(EDGE)
    while len(out) < count:
        if len(out) % 3 == 0:
            a, b, c = rng.randint(1, 9), rng.randint(-9, 9), rng.randint(-9, 9)
            out.append({"eq": f"{a}x {'-' if b < 0 else '+'} {abs(b)}y = {c}"})
            continue
        x1, y1 = rng.randint(-6, 6), rng.randint(-6, 6)
        x2, y2 = rng.randint(-6, 6), rng.randint(-6, 6)
        if x1 != x2 or y1 != y2:
            out.append({"points": f"({x1},{y1}), ({x2},{y2})"})
    return out


if __name__ == "__main__":
    cli(sys.modules[__name__])
