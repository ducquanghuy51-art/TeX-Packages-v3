"""Oracle của Circle (fastgeo). Viết từ định nghĩa toán, không từ mã TeX (luật T11)."""
import math
import re
import sys
from fractions import Fraction
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from oracle import Fail, cli  # noqa: E402

OBJECT = "Circle"
COMMAND = "GeoSolveCircle"
FIELDS = ["center", "radius", "area", "circumference", "power"]
_PT = re.compile(r"\(([^(),]+),([^(),]+)\)")

def _fmt(x):
    v = round(x, 6)
    if v == 0:
        return "0"
    s = f"{v:.6f}".rstrip("0").rstrip(".")
    return "0" if s in ("", "-0") else s

def _num(t):
    """Số nguyên, thập phân hoặc phân số."""
    try:
        return float(Fraction(str(t).replace(" ", "")))
    except (ValueError, ZeroDivisionError):
        raise Fail("bad-input")

def _pts(raw):
    return [(_num(x), _num(y)) for x, y in _PT.findall(str(raw or ""))]

def _circum(pts):
    """Giao hai đường trung trực: giải hệ 2x2 bằng quy tắc Cramer."""
    (x1, y1), (x2, y2), (x3, y3) = pts
    a1, b1, c1 = x2 - x1, y2 - y1, (x2 * x2 + y2 * y2 - x1 * x1 - y1 * y1) / 2
    a2, b2, c2 = x3 - x1, y3 - y1, (x3 * x3 + y3 * y3 - x1 * x1 - y1 * y1) / 2
    det = a1 * b2 - a2 * b1
    if abs(det) < 1e-9:
        raise Fail("bad-input")
    return (c1 * b2 - c2 * b1) / det, (a1 * c2 - a2 * c1) / det

def solve(center=None, radius=None, points=None):
    cen = _pts(center) if center is not None else [(0.0, 0.0)]
    if len(cen) != 1:
        raise Fail("bad-input")
    (cx, cy), pts = cen[0], _pts(points)
    if radius is not None:
        r = float(Fraction(str(radius).strip()))
    elif len(pts) >= 3:
        cx, cy = _circum(pts[:3])
        r = math.dist((cx, cy), pts[0])
    elif pts:
        if len(pts) == 2 and center is None:
            cx, cy = (pts[0][0] + pts[1][0]) / 2, (pts[0][1] + pts[1][1]) / 2
        r = math.dist((cx, cy), pts[0])
    else:
        r = 1.0
    if r <= 0:
        raise Fail("bad-input")
    return {
        "center": f"({_fmt(cx)},{_fmt(cy)})",
        "radius": _fmt(r),
        "area": _fmt(math.pi * r * r),
        "circumference": _fmt(2.0 * math.pi * r),
        "power": _fmt(cx * cx + cy * cy - r * r),
    }


def keys(inputs):
    return ", ".join(f"{k} = {{{v}}}" for k, v in inputs.items())


EDGE = [
    {"center": "(0, 0)", "radius": "5"}, {"center": "(3, 4)", "radius": "5"},
    {"points": "{(0,0), (4,0), (0,2)}"}, {"points": "{(-1,2), (3,-1)}"},
    {"center": "(1, 1)", "points": "{(4,5)}"}, {"points": "{(0,0), (1,1), (2,2)}"},
]
EXAMPLES = [({"center": "(0, 0)", "radius": "5"}, {"center": "(0,0)", "radius": "5", "area": "78.539816", "circumference": "31.415927", "power": "-25"})]


def cases(rng, count):
    out = list(EDGE)
    while len(out) < count:
        if len(out) % 3 == 0:
            pts = [(rng.randint(-6, 6), rng.randint(-6, 6)) for _ in range(3)]
            out.append({"points": "{" + ", ".join(f"({x},{y})" for x, y in pts) + "}"})
            continue
        cx, cy = rng.randint(-6, 6), rng.randint(-6, 6)
        r = rng.randint(1, 10)
        out.append({"center": f"({cx}, {cy})", "radius": str(r)})
    return out


if __name__ == "__main__":
    cli(sys.modules[__name__])
