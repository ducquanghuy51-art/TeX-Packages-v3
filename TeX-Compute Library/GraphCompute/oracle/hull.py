"""Oracle của Hull (fastgraph). Viết từ định nghĩa toán, không từ mã TeX (luật T11).

Đỉnh bao lồi là điểm không thuộc tam giác hay đoạn nào của các điểm khác;
đường tròn nhỏ nhất tìm bằng cách thử mọi cặp và mọi bộ ba.
"""
import itertools
import math
import re
import sys
from fractions import Fraction as Fr
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _chung import bad, keys, make_cases, text  # noqa: E402,F401
from oracle import cli  # noqa: E402

OBJECT = "Hull"
COMMAND = "GraphSolveHull"
FIELDS = ["vertices", "area", "perimeter", "diameter", "width", "enclosing-circle", "diameter-pair", "antipodal-pairs", "jung-bound", "reuleaux-area", "reuleaux-perimeter", "lune"]


def turn(a, b, c):
    return (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])


def d2(a, b):
    return (a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2


def dot(o, a, b):
    return (a[0] - o[0]) * (b[0] - o[0]) + (a[1] - o[1]) * (b[1] - o[1])


def corners(pts):
    out = []
    for p in pts:
        rest = [q for q in pts if q != p]
        if any(turn(a, b, p) == 0 and dot(p, a, b) < 0 for a, b in itertools.combinations(rest, 2)):
            continue
        if any(len({turn(a, b, p) > 0, turn(b, c, p) > 0, turn(c, a, p) > 0}) == 1 and turn(a, b, c) for a, b, c in itertools.combinations(rest, 3)):
            continue
        out.append(p)
    return out


def around(ps):
    cx, cy = sum(p[0] for p in ps) / len(ps), sum(p[1] for p in ps) / len(ps)
    ps = sorted(ps, key=lambda p: math.atan2(p[1] - cy, p[0] - cx))
    k = ps.index(min(ps))
    return ps[k:] + ps[:k]


def circle(ps):
    best = None
    tries = [((a[0] + b[0]) / 2, (a[1] + b[1]) / 2) for a, b in itertools.combinations(ps, 2)]
    for a, b, c in itertools.combinations(ps, 3):
        w = 2 * turn(a, b, c)
        s = [p[0] ** 2 + p[1] ** 2 for p in (a, b, c)]
        tries.append(((s[0] * (b[1] - c[1]) + s[1] * (c[1] - a[1]) + s[2] * (a[1] - b[1])) / w, (s[0] * (c[0] - b[0]) + s[1] * (a[0] - c[0]) + s[2] * (b[0] - a[0])) / w))
    for m in tries:
        r = max(d2(m, p) for p in ps)
        if best is None or r < best[1]:
            best = m, r
    return best


def parallel(ps, a, b):
    """Có hướng u sao cho u.a lớn nhất và u.b nhỏ nhất trên bao lồi: chỉ cần thử các pháp tuyến cạnh và trung gian."""
    n = len(ps)
    normals = [(ps[(i + 1) % n][1] - ps[i][1], ps[i][0] - ps[(i + 1) % n][0]) for i in range(n)]
    normals += [(-x, -y) for x, y in normals]
    for x, y in normals:
        val = [x * p[0] + y * p[1] for p in ps]
        if x * a[0] + y * a[1] == max(val) and x * b[0] + y * b[1] == min(val):
            return True
    return False


def show(p):
    return f"({p[0]}, {p[1]})"


def term(v, c):
    return f"{v}^2" if c == 0 else f"({v} {'-' if c > 0 else '+'} {abs(c)})^2"


def solve(points, method=None):
    pts = []
    for r in re.split(r",(?![^()]*\))", points):
        m = re.fullmatch(r"\(([^,]*),([^,]*)\)", r.strip())
        bad(m is None)
        try:
            pts.append((Fr(m[1].strip()), Fr(m[2].strip())))
        except ValueError:
            bad()
    bad(len(pts) > 60)
    pts = sorted(set(pts))
    bad(all(turn(a, b, c) == 0 for a, b, c in itertools.combinations(pts, 3)))
    ps = around(corners(pts))
    n = len(ps)
    pairs = list(itertools.combinations(ps, 2))
    far = max(d2(a, b) for a, b in pairs)
    d = math.sqrt(far)
    first = next(p for p in pairs if d2(*p) == far)
    (cx, cy), r2 = circle(ps)
    width = min(max(turn(ps[i - 1], ps[i], p) for p in ps) / math.sqrt(d2(ps[i - 1], ps[i])) for i in range(n))
    anti = [p for p in pairs if parallel(ps, *p) or parallel(ps, *p[::-1])]
    third = [(a, b, a[0] * b[1] - b[0] * a[1]) for a, b in zip(ps, ps[1:] + ps[:1])]
    return {k: f"{v:.10g}" if isinstance(v, float) else text(v) for k, v in {
        "vertices": ", ".join(map(show, ps)), "area": sum(t[2] for t in third) / 2,
        "perimeter": sum(math.sqrt(d2(a, b)) for a, b, _ in third), "diameter": d, "width": float(width),
        "enclosing-circle": f"{term('x', cx)} + {term('y', cy)} = {r2}",
        "diameter-pair": ", ".join(map(show, first)), "antipodal-pairs": ", ".join(show(a) + "-" + show(b) for a, b in anti),
        "jung-bound": d / math.sqrt(3), "reuleaux-area": (math.pi - math.sqrt(3)) / 2 * d * d, "reuleaux-perimeter": math.pi * d,
        "lune": 2 * (math.pi / 3 - math.sqrt(3) / 4) * d * d}.items()}


EDGE = [
    {"points": "(0,0), (4,0), (4,3), (1,1), (0,3)"},
    {"points": "(0,0), (4,0), (4,3), (1,1), (0,3)", "method": "graham"},
    {"points": "(0,0), (4,0), (4,3), (1,1), (0,3)", "method": "jarvis"},
    {"points": "(0,0), (6,0), (3,1)"},
    {"points": "(0,0), (6,0), (3,5)"},
    {"points": "(0,0), (1,1), (2,2)"},
    {"points": "(0,0), (1,1), (2,2)", "method": "jarvis"},
    {"points": "(0,0), (1,1), (2,2)", "method": "graham"},
    {"points": "(0,0), (1,0)"},
    {"points": "(1/2,0), (3,1/3), (2,5/2), (1,1), (-1,4)"},
    {"points": "(0,0), (2,0), (4,0), (4,2), (4,4), (2,4), (0,4), (0,2)"},
    {"points": "(0,0), (2,0), (4,0), (4,2), (4,4), (2,4), (0,4), (0,2)", "method": "jarvis"},
    {"points": "(0,0), (2,0), (4,0), (4,2), (4,4), (2,4), (0,4), (0,2)", "method": "graham"},
    {"points": "(0,0), (a,0), (3,4)"},
]
EXAMPLES = [
    ({"points": "(0,0), (4,0), (4,3), (1,1), (0,3)"}, {"vertices": "(0, 0), (4, 0), (4, 3), (0, 3)", "area": "12", "perimeter": "14", "diameter": "5", "width": "3", "diameter-pair": "(0, 0), (4, 3)", "enclosing-circle": "(x - 2)^2 + (y - 3/2)^2 = 25/4"}),
    ({"points": "(0,0), (6,0), (3,1)"}, {"enclosing-circle": "(x - 3)^2 + y^2 = 9", "diameter": "6", "width": "1", "area": "3"}),
    ({"points": "(0,0), (1,1), (2,2)"}, "bad-input"),
]


def some(rng):
    m = rng.choice([4, 9])

    def co():
        v = Fr(rng.randint(-m, m), rng.choice([1, 1, 1, 2, 3]))
        return str(v)
    out = {"points": ", ".join(f"({co()},{co()})" for _ in range(rng.randint(3, 9)))}
    if rng.random() < .7:
        out["method"] = rng.choice(["graham", "jarvis", "monotone-chain"])
    return out


cases = make_cases(EDGE, some, 100)


if __name__ == "__main__":
    cli(sys.modules[__name__])
