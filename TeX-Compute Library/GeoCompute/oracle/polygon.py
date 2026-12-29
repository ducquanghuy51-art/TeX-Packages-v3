"""Oracle của Polygon (fastgeo). Viết từ định nghĩa toán, không từ mã TeX (luật T11)."""
import cmath
import math
import re
import sys
from fractions import Fraction
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from oracle import Fail, cli  # noqa: E402

OBJECT = "Polygon"
COMMAND = "GeoSolvePolygon"
FIELDS = ["vertices", "area", "signed-area", "perimeter", "is-convex", "centroid"]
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

def _regular(k):
    """Đa giác đều có cạnh đáy nằm ngang: đỉnh đầu ở bên trái cạnh đáy, đi ngược chiều kim đồng hồ."""
    (x, y), = _pts(k["center"])
    r, n = _num(k["radius"]), int(k["n"])
    if r <= 0 or not 3 <= n <= 360:
        raise Fail("bad-input")
    z = -1j * cmath.rect(r, -math.pi / n)
    out = []
    for _ in range(n):
        out.append((x + z.real, y + z.imag))
        z *= cmath.rect(1, 2 * math.pi / n)
    return out

def _centroid(pts):
    """Trọng tâm của các tam giác chung đỉnh đầu, lấy theo diện tích có dấu."""
    (x0, y0), total, mx, my = pts[0], 0.0, 0.0, 0.0
    for (x1, y1), (x2, y2) in zip(pts[1:], pts[2:]):
        w = (x1 - x0) * (y2 - y0) - (x2 - x0) * (y1 - y0)
        total, mx, my = total + w, mx + w * (x0 + x1 + x2) / 3, my + w * (y0 + y1 + y2) / 3
    return f"({_fmt(mx / total)},{_fmt(my / total)})" if abs(total) > 1e-9 else "undefined"

def solve(**k):
    pts = _regular(k) if "n" in k else _pts(k["points"])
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
        "vertices": ",".join(f"({_fmt(x)},{_fmt(y)})" for x, y in pts),
        "centroid": _centroid(pts),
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
    {"points": "(0,0), (1,1), (2,2), (3,3)"},
    {"center": "(0,0)", "radius": "2", "n": "6"}, {"center": "(1,-2)", "radius": "3/2", "n": "3"},
    {"center": "(1,2)", "radius": "4", "n": "4"}, {"center": "(0,0)", "radius": "2", "n": "2"}, {"center": "(0,0)", "radius": "0", "n": "5"},
]
EXAMPLES = [({"points": "(0,0), (2,0), (2,2), (0,2)"}, {"vertices": "(0,0),(2,0),(2,2),(0,2)", "centroid": "(1,1)", "area": "4", "signed-area": "4", "perimeter": "8", "is-convex": "true"})]


def cases(rng, count):
    out = list(EDGE)
    while len(out) < count:
        if len(out) % 10 == 0:
            out.append({"center": f"({rng.randint(-6, 6)}, {rng.randint(-6, 6)})", "radius": str(rng.randint(1, 9)), "n": str(rng.randint(3, 12))})
            continue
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
