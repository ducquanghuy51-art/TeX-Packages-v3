"""Oracle của Triangle (fastgeo). Viết từ định nghĩa toán, không từ mã TeX (luật T11)."""
import math
import re
import sys
from fractions import Fraction
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from oracle import Fail, cli  # noqa: E402

OBJECT = "Triangle"
COMMAND = "GeoSolveTriangle"
FIELDS = ["area", "perimeter", "sides", "angles", "circumcenter", "incenter", "orthocenter", "centroid"]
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

def solve(points):
    pts = _pts(points)
    if len(pts) != 3:
        raise Fail("bad-input")
    ox, oy = _circum(pts)
    (x1, y1), (x2, y2), (x3, y3) = pts
    a, b, c = math.dist(pts[1], pts[2]), math.dist(pts[0], pts[2]), math.dist(pts[0], pts[1])
    p = a + b + c
    # Góc theo định lí côsin; trực tâm là giao hai đường cao; O suy từ hai đường trung trực.
    cos = lambda u, v, w: max(-1.0, min(1.0, (v * v + w * w - u * u) / (2 * v * w)))
    angles = [math.degrees(math.acos(t)) for t in (cos(a, b, c), cos(b, c, a), cos(c, a, b))]
    a1, b1, c1 = x3 - x2, y3 - y2, (x3 - x2) * x1 + (y3 - y2) * y1
    a2, b2, c2 = x3 - x1, y3 - y1, (x3 - x1) * x2 + (y3 - y1) * y2
    det = a1 * b2 - a2 * b1
    hx, hy = (c1 * b2 - c2 * b1) / det, (a1 * c2 - a2 * c1) / det
    return {
        "area": _fmt(abs((x2 - x1) * (y3 - y1) - (x3 - x1) * (y2 - y1)) / 2.0),
        "perimeter": _fmt(p),
        "sides": ",".join(_fmt(s) for s in (a, b, c)),
        "angles": ",".join(_fmt(t) for t in angles),
        "circumcenter": f"({_fmt(ox)},{_fmt(oy)})",
        "incenter": f"({_fmt((a * x1 + b * x2 + c * x3) / p)},{_fmt((a * y1 + b * y2 + c * y3) / p)})",
        "orthocenter": f"({_fmt(hx)},{_fmt(hy)})",
        "centroid": f"({_fmt((x1 + x2 + x3) / 3.0)},{_fmt((y1 + y2 + y3) / 3.0)})",
    }


def keys(inputs):
    return ", ".join(f"{k} = {{{v}}}" for k, v in inputs.items())


EDGE = [
    {"points": "(0,0), (3,0), (0,4)"}, {"points": "(-2,0), (4,0), (0,1.5)"},
    {"points": "(-3,2), (2,2), (-1/2,-2)"}, {"points": "(0,0), (1,1), (2,2)"},
]
EXAMPLES = [({"points": "(0,0), (3,0), (0,4)"}, {"area": "6", "perimeter": "12", "sides": "5,4,3", "angles": "90,53.130102,36.869898", "circumcenter": "(1.5,2)", "incenter": "(1,1)", "orthocenter": "(0,0)", "centroid": "(1,1.333333)"})]


def cases(rng, count):
    out = list(EDGE)
    while len(out) < count:
        pts = [(rng.randint(-8, 8), rng.randint(-8, 8)) for _ in range(3)]
        out.append({"points": ", ".join(f"({x},{y})" for x, y in pts)})
    return out


if __name__ == "__main__":
    cli(sys.modules[__name__])
