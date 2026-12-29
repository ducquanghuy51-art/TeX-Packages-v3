"""Oracle của Solid (fastgeo). Viết từ định nghĩa toán, không từ mã TeX (luật T11)."""
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import _space as s  # noqa: E402
from _geo import cli  # noqa: E402
from _space import E, F, Fail, L, P, S, add, cross, dot, fmt, keys, mul, plane, size, sub, triple, way  # noqa: E402,F401

from itertools import combinations  # noqa: E402

from sphere import circumsphere  # noqa: E402

OBJECT = "Solid"
COMMAND = "GeoSolveSolid"
FIELDS = ["volume", "surface-area", "lateral-area", "center", "radius"]


def _hull(ps):
    """Các mặt của bao lồi: (diện tích, pháp tuyến đơn vị, các đỉnh); thể tích bằng tổng các hình chóp từ trọng tâm."""
    faces = {}
    for a, b, c in combinations(ps, 3):
        n = cross(sub(b, a), sub(c, a))
        if size(n) < 1e-9:
            continue
        n = mul(n, 1 / size(n))
        sides = [dot(n, sub(p, a)) for p in ps]
        if max(sides) > 1e-9 and min(sides) < -1e-9:
            continue
        flat = frozenset(i for i, t in enumerate(sides) if abs(t) < 1e-9)
        faces[flat] = (n, a)
    if len(faces) < 4:
        return None
    w, out = s.mean(ps), {}
    for flat, (n, a) in faces.items():
        m = s.mean([ps[i] for i in flat])
        u = sub(ps[min(flat)], m)
        ring = sorted(flat, key=lambda i: math.atan2(dot(cross(u, sub(ps[i], m)), n), dot(u, sub(ps[i], m))))
        area = size(s.newell([ps[i] for i in ring])) / 2
        out[flat] = (area, area * abs(dot(n, sub(a, w))) / 3)
    return out


def _round(k):
    r, h = float(k["radius"]), float(k["height"])
    if r <= 0 or h <= 0 or "direction" in k and size(k["direction"][2]) == 0:
        raise Fail("bad-input")
    cone = k["kind"] == "cone"
    side = math.pi * r * math.hypot(r, h) if cone else 2 * math.pi * r * h
    ends = math.pi * r * r * (1 if cone else 2)
    return {"volume": fmt(math.pi * r * r * h / (3 if cone else 1)), "surface-area": fmt(side + ends), "lateral-area": fmt(side),
            "center": triple(k["center"][2]), "radius": fmt(r)}


def _corners(k):
    """(các đỉnh, số thứ tự các đỉnh của những mặt đáy)"""
    kind = k["kind"]
    if kind == "box":
        at, d = k.get("at", P(0, 0, 0))[2], k["_sizes"]
        if len(d) != 3 or min(d) <= 0:
            raise Fail("bad-input")
        ps = [add(at, (i * d[0], j * d[1], m * d[2])) for m in (0, 1) for i, j in ((0, 0), (1, 0), (1, 1), (0, 1))]
        return ps, [frozenset(range(4)), frozenset(range(4, 8))]
    if kind == "tetrahedron":
        return [i[2] for i in k["points"]], [frozenset(range(3))]
    if kind == "polyhedron":
        if len(k["_faces"]) < 4:
            raise Fail("bad-input")
        ps = []
        for f in k["_faces"]:
            ps += [p for p in f[2] if p not in ps]
        return ps, None
    base = [i[2] for i in k["base"]]
    n = s.newell(base)
    if size(n) < 1e-9:
        raise Fail("bad-input")
    if kind == "pyramid":
        return base + [k["apex"][2]], [frozenset(range(len(base)))]
    if ("height" in k) == ("vector" in k):
        raise Fail("bad-input")
    if "vector" in k:
        n = k["vector"][2]
    else:
        h = float(k["height"])
        if h <= 0:
            raise Fail("bad-input")
        n = mul(n, h / size(n) * (-1 if n[2] < -1e-9 else 1))
    return base + [add(p, n) for p in base], [frozenset(range(len(base))), frozenset(range(len(base), 2 * len(base)))]


def solve(**k):
    if k["kind"] in ("cone", "cylinder"):
        return _round(k)
    ps, base = _corners(k)
    faces = _hull(ps)
    if faces is None:
        raise Fail("no-solution")
    total = sum(a for a, _ in faces.values())
    o = next((o for four in combinations(ps, 4) if (o := circumsphere(four))), None)
    r = size(sub(o, ps[0]))
    round_ = all(abs(size(sub(o, p)) - r) < 1e-7 * r for p in ps)
    return {"volume": fmt(sum(v for _, v in faces.values())), "surface-area": fmt(total),
            "lateral-area": "undefined" if base is None else fmt(total - sum(faces[b][0] for b in base)),
            "center": triple(o) if round_ else "undefined", "radius": fmt(r) if round_ else "undefined"}


def _box(sizes, **more):
    return {"kind": "box", "sizes": ", ".join(map(str, sizes)), "_sizes": sizes, **more}


def _poly(*faces):
    return {"kind": "polyhedron", "faces": ", ".join(f[1] for f in faces), "_faces": faces}


SQ = [P(0, 0, 0), P(4, 0, 0), P(4, 4, 0), P(0, 4, 0)]
a, b, c, d = (0, 0, 0), (3, 0, 0), (0, 4, 0), (0, 0, 5)
EDGE = [
    _box([3, 4, 5]), _box([1, 2, 2], at=P(1, 1, 1)), _box([1, 0, 2]), {"kind": "tetrahedron", "points": [P(*a), P(*b), P(*c), P(*d)]},
    {"kind": "tetrahedron", "points": [P(0, 0, 0), P(1, 0, 0), P(0, 1, 0), P(1, 1, 0)]}, {"kind": "pyramid", "base": SQ, "apex": P(2, 2, 6)},
    {"kind": "pyramid", "base": SQ, "apex": P(0, 0, 3)}, {"kind": "pyramid", "base": SQ[:2], "apex": P(0, 0, 3)}, {"kind": "prism", "base": SQ[:3], "height": "5"},
    {"kind": "prism", "base": [P(1, 0, 0), P(0, 1, 0), P(0, 0, 1)], "height": "2"}, {"kind": "prism", "base": SQ, "height": "-1"},
    {"kind": "prism", "base": [P(0, 0, 0), P(4, 0, 0), P(5, 2, 0), P(2, 4, 0), P(0, 3, 0)], "height": "3"},
    {"kind": "cone", "center": P(0, 0, 0), "radius": "3", "height": "4"}, {"kind": "cylinder", "center": P(1, 0, 2), "radius": "2", "height": "5"},
    {"kind": "cone", "center": P(0, 0, 0), "radius": "0", "height": "4"}, {"kind": "cylinder", "center": P(0, 0, 0), "radius": "1", "height": "0"},
    {"kind": "prism", "base": SQ, "vector": P(1, 2, 5)}, {"kind": "prism", "base": SQ[:3], "vector": P(-1, 0, -3)}, {"kind": "prism", "base": SQ, "vector": P(1, 2, 0)},
    {"kind": "prism", "base": SQ, "vector": P(1, 2, 5), "height": "3"}, {"kind": "prism", "base": SQ}, {"kind": "cone", "center": P(1, 2, 0), "radius": "3", "height": "4", "direction": P(1, 0, 1)},
    {"kind": "cylinder", "center": P(0, 0, 0), "radius": "1", "height": "2", "direction": P(0, 0, 0)},
    _poly(F(a, b, c), F(a, b, d), F(b, c, d), F(c, a, d)), _poly(F(a, b, c), F(a, b, d)),
]
EXAMPLES = [
    (_box([3, 4, 5]), {"volume": "60", "surface-area": "94", "lateral-area": "70", "center": "(1.5,2,2.5)", "radius": "3.535534"}),
    ({"kind": "cone", "center": P(0, 0, 0), "radius": "3", "height": "4"},
     {"volume": "37.699112", "surface-area": "75.398224", "lateral-area": "47.12389", "center": "(0,0,0)", "radius": "3"}),
]


def cases(rng, count):
    out = list(EDGE)
    n = lambda: rng.randint(1, 6)  # noqa: E731
    while len(out) < count:
        out.append(rng.choice([
            lambda: _box([n(), n(), n()], at=s.any_of("P", rng)), lambda: {"kind": "tetrahedron", "points": [s.any_of("P", rng) for _ in range(4)]},
            lambda: {"kind": "pyramid", "base": [P(0, 0, 0), P(n(), 0, 0), P(6, n(), 0), P(0, n(), 0)][: rng.choice([3, 4])], "apex": P(n(), n(), n())},
            lambda: {"kind": "prism", "base": [s.any_of("P", rng) for _ in range(3)], "height": str(n())},
            lambda: {"kind": rng.choice(["cone", "cylinder"]), "center": s.any_of("P", rng), "radius": str(n()), "height": str(n())},
        ])())
    return out


if __name__ == "__main__":
    cli(sys.modules[__name__])
