"""Oracle của Polygon (fastgeo). Viết từ định nghĩa toán, không từ mã TeX (luật T11)."""
import math
import re
import sys
from fractions import Fraction
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from oracle import Fail, cli  # noqa: E402

OBJECT = "Polygon"
COMMAND = "GeoSolvePolygon"
FIELDS = ["area", "signed-area", "perimeter", "is-convex"]
_PT = re.compile(r"\(([^(),]+),([^(),]+)\)")

def _fmt(x):
    v = round(x, 6)
    if v == 0:
        return "0"
    s = f"{v:.6f}".rstrip("0").rstrip(".")
    return "0" if s in ("", "-0") else s

def _convex(pts):
    """Lồi khi mọi đỉnh nằm về một phía của mỗi cạnh; đỉnh chỉ đi quanh một vòng."""
    n = len(pts)
    side = set()
    for i in range(n):
        (x1, y1), (x2, y2) = pts[i], pts[(i + 1) % n]
        side |= {(d > 0) - (d < 0) for x, y in pts for d in [(x2 - x1) * (y - y1) - (y2 - y1) * (x - x1)]}
    if side >= {1, -1} or side == {0}:
        return False
    mx, my = sum(x for x, _ in pts) / n, sum(y for _, y in pts) / n
    turn = 0.0
    for i in range(n):
        (x1, y1), (x2, y2) = pts[i], pts[(i + 1) % n]
        u, v = (x1 - mx, y1 - my), (x2 - mx, y2 - my)
        turn += math.atan2(u[0] * v[1] - u[1] * v[0], u[0] * v[0] + u[1] * v[1])
    return abs(abs(turn) - 2 * math.pi) < 1e-6

def _num(t):
    """Số nguyên, thập phân hoặc phân số."""
    try:
        return float(Fraction(str(t).replace(" ", "")))
    except (ValueError, ZeroDivisionError):
        raise Fail("bad-input")

def _pts(raw):
    return [(_num(x), _num(y)) for x, y in _PT.findall(str(raw or ""))]

def solve(points):
    pts = _pts(points)
    m = len(pts)
    if m < 3:
        raise Fail("bad-input")
    sa = 0.0
    perim = 0.0
    for i in range(m):
        x1, y1 = pts[i]
        x2, y2 = pts[(i + 1) % m]
        sa += x1 * y2 - x2 * y1
        perim += math.hypot(x2 - x1, y2 - y1)
    sa /= 2.0
    return {
        "area": _fmt(abs(sa)),
        "signed-area": _fmt(sa),
        "perimeter": _fmt(perim),
        "is-convex": "true" if _convex(pts) else "false",
    }


def keys(inputs):
    return ", ".join(f"{k} = {{{v}}}" for k, v in inputs.items())


EDGE = [
    {"points": "(0,0), (2,0), (2,2), (0,2)"}, {"points": "(0,0), (3,0), (0,4)"},
    {"points": "(0,0), (4,0), (1,1), (0,4)"}, {"points": "(0,3), (2,2), (3,0), (0,0)"},
    {"points": "(0,0), (2,0), (4,0), (4,3)"}, {"points": "(0,5), (3,-4), (-5,1), (5,1), (-3,-4)"},
]
EXAMPLES = [({"points": "(0,0), (2,0), (2,2), (0,2)"}, {"area": "4", "signed-area": "4", "perimeter": "8", "is-convex": "true"})]


def cases(rng, count):
    out = list(EDGE)
    while len(out) < count:
        n = rng.randint(3, 6)
        pts = []
        while len(pts) < n:
            p = (rng.randint(-6, 6), rng.randint(-6, 6))
            if p not in pts:
                pts.append(p)
        if len(out) % 2:
            pts.sort(key=lambda p: math.atan2(p[1] + 0.1, p[0] + 0.1))
        out.append({"points": ", ".join(f"({x},{y})" for x, y in pts)})
    return out


if __name__ == "__main__":
    cli(sys.modules[__name__])
