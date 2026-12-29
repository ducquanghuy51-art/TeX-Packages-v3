"""Oracle của Lattice (fastgraph). Viết từ định nghĩa toán, không từ mã TeX (luật T11).

Điểm trong đếm bằng số vòng quấn; đa thức Ehrhart nội suy từ số điểm của
đa giác phóng to 1 và 2 lần, không dùng công thức Pick.
"""
import math
import re
import sys
from fractions import Fraction as Fr
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _chung import NO, bad, keys, make_cases, row, text  # noqa: E402,F401
from oracle import cli  # noqa: E402

OBJECT = "Lattice"
COMMAND = "GraphSolveLattice"
FIELDS = ["area", "interior", "boundary", "interior-points", "boundary-points", "ehrhart", "minkowski", "minkowski-point"]


def turn(a, b, c):
    return (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])


def on(p, a, b):
    return turn(a, b, p) == 0 and min(a[0], b[0]) <= p[0] <= max(a[0], b[0]) and min(a[1], b[1]) <= p[1] <= max(a[1], b[1])


def meet(a, b, c, d):
    if any((on(a, c, d), on(b, c, d), on(c, a, b), on(d, a, b))):
        return True
    return turn(a, b, c) * turn(a, b, d) < 0 and turn(c, d, a) * turn(c, d, b) < 0


def split(pts):
    """Điểm nguyên bên trong và trên biên."""
    n, inside, edge = len(pts), [], []
    xs, ys = [p[0] for p in pts], [p[1] for p in pts]
    for x in range(min(xs), max(xs) + 1):
        for y in range(min(ys), max(ys) + 1):
            p, wind = (x, y), 0
            sides = [(pts[i], pts[(i + 1) % n]) for i in range(n)]
            if any(on(p, a, b) for a, b in sides):
                edge.append(p)
                continue
            for a, b in sides:
                if a[1] <= y < b[1] and turn(a, b, p) > 0:
                    wind += 1
                elif b[1] <= y < a[1] and turn(a, b, p) < 0:
                    wind -= 1
            if wind:
                inside.append(p)
    return inside, edge


def show(ps):
    return ", ".join(f"({x}, {y})" for x, y in ps)


def solve(points):
    raw = [x.strip() for x in re.split(r",(?![^()]*\))", points)]
    pts = []
    for r in raw:
        m = re.fullmatch(r"\(\s*(-?\d{1,3})\s*,\s*(-?\d{1,3})\s*\)", r)
        bad(m is None)
        pts.append((int(m[1]), int(m[2])))
    n = len(pts)
    bad(not 3 <= n <= 30)
    for i in range(n):
        a, b, c = pts[i], pts[(i + 1) % n], pts[(i + 2) % n]
        bad(a == b or on(c, a, b) or on(a, b, c))
        for j in range(i + 2, n):
            if (i, j) != (0, n - 1):
                bad(meet(a, b, pts[j], pts[(j + 1) % n]))
    inside, edge = split(pts)
    area = abs(Fr(sum(pts[i - 1][0] * pts[i][1] - pts[i][0] * pts[i - 1][1] for i in range(n)), 2))
    one = len(inside) + len(edge)
    two = sum(map(len, split([(2 * x, 2 * y) for x, y in pts])))
    a2 = Fr(two - 1 - 2 * (one - 1), 2)
    a1 = one - 1 - a2
    walk = []
    for i in range(n):
        a, b = pts[i], pts[(i + 1) % n]
        walk += sorted((p for p in edge if on(p, a, b) and p != b), key=lambda p: math.dist(a, p))
    turns = [turn(pts[i - 2], pts[i - 1], pts[i]) for i in range(n)]
    full = all(t >= 0 for t in turns) or all(t <= 0 for t in turns)
    good = full and {(-x, -y) for x, y in pts} == set(pts) and area > 4
    box = (max(p[0] for p in pts) - min(p[0] for p in pts) + 1) * (max(p[1] for p in pts) - min(p[1] for p in pts) + 1)
    small = box <= 400 and len(edge) <= 200

    def co(v):
        return "" if v == 1 else f"{v}*"
    other = [p for p in inside if p != (0, 0)]
    return {k: text(v) for k, v in {
        "area": area, "interior": len(inside), "boundary": len(edge),
        "interior-points": show(inside) if small else NO, "boundary-points": show(walk) if len(edge) <= 200 else NO,
        "ehrhart": f"{co(a2)}t^2 + {co(a1)}t + 1", "minkowski": good,
        "minkowski-point": show(other[:1]) if good and small and other else NO}.items()}


EDGE = [
    {"points": "(0,0), (2,0), (0,2)"},
    {"points": "(0,0), (4,0), (4,4), (0,4)"},
    {"points": "(0,0), (5,0), (5,4), (2,2), (0,4)"},
    {"points": "(0,0), (2,2), (2,0), (0,2)"},
    {"points": "(0,0), (2,0), (4,0)"},
    {"points": "(0,0), (2,0), (4,0), (4,4), (0, 4)"},
    {"points": "(0,0), (4,0), (4,4), (2,0), (0,4)"},
    {"points": "(0,0), (4,0), (2,0), (2,3)"},
    {"points": "(0,0), (1,0)"},
    {"points": "(0,0), (1/2,0), (3, 4)"},
    {"points": "(-2,-1), (2,-1), (2,1), (-2,1)"},
    {"points": "(-1,-1), (1,-1), (1,1), (-1,1)"},
    {"points": "(3,1), (-1,2), (-3,-1), (1,-2)"},
    {"points": "(0,0), (30,1), (12,25)"},
]
EXAMPLES = [
    ({"points": "(0,0), (3,0), (0,3)"}, {"area": "9/2", "interior": "1", "boundary": "9", "interior-points": "(1, 1)", "ehrhart": "9/2*t^2 + 9/2*t + 1", "minkowski": "false", "minkowski-point": "undefined"}),
    ({"points": "(-2,-1), (2,-1), (2,1), (-2,1)"}, {"area": "8", "interior": "3", "boundary": "12", "interior-points": "(-1, 0), (0, 0), (1, 0)", "minkowski": "true", "minkowski-point": "(-1, 0)"}),
    ({"points": "(0,0), (2,2), (2,0), (0,2)"}, "bad-input"),
]


def some(rng):
    k = rng.randint(3, 8)
    pts = [(rng.randint(-5, 5), rng.randint(-5, 5)) for _ in range(k)]
    if rng.random() < .25:
        pts = pts[:3] + [(-x, -y) for x, y in pts[:3]]
    cx, cy = sum(p[0] for p in pts) / len(pts), sum(p[1] for p in pts) / len(pts)
    pts = sorted(set(pts), key=lambda p: math.atan2(p[1] - cy, p[0] - cx))
    return {"points": ", ".join(f"({x},{y})" for x, y in pts)}


cases = make_cases(EDGE, some, 120)


if __name__ == "__main__":
    cli(sys.modules[__name__])
