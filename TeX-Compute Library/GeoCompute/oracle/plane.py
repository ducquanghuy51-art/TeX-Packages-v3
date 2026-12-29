"""Oracle của Plane (fastgeo). Viết từ định nghĩa toán, không từ mã TeX (luật T11)."""
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import _space as s  # noqa: E402
from _geo import cli  # noqa: E402
from _space import E, F, Fail, L, P, S, add, cross, dot, fmt, keys, mul, plane, size, sub, triple, way  # noqa: E402,F401

OBJECT = "Plane"
COMMAND = "GeoSolvePlane"
FIELDS = ["a", "b", "c", "d", "normal", "eq"]


def _across(u, v):
    n = cross(u, v)
    if size(n) < 1e-9:
        raise Fail("bad-input")
    return n


def _through_line(k, v):
    s.want(k["through"], "L")
    return _across(way(k["through"]), v), k["through"][2][0]


def _bisector(k):
    e, f = k["bisects"]
    (a, h), (b, d), i = plane(e), plane(f), int(k.get("index", 1))
    a, h, b, d = mul(a, 1 / size(a)), h / size(a), mul(b, 1 / size(b)), d / size(b)
    side = -1 if dot(a, b) < 0 else 1
    if size(cross(a, b)) < 1e-9:  # hai mặt song song: mặt cách đều, qua trung điểm hai chân đường vuông góc
        if i > 1:
            raise Fail("no-solution")
        return a, mul(add(mul(a, h), mul(b, d)), -0.5)
    side = -side if i == 2 else side
    n = add(a, b, side)
    return n, s.common(e, f)[0]


def _find(k):
    """(pháp tuyến, một điểm)"""
    if "points" in k:
        return plane(F(*(i[2] for i in k["points"])))[0], k["points"][0][2]
    if "lines" in k:
        m, n = k["lines"]
        found = s.near(m, n)
        if found is None:
            return _across(way(m), sub(n[2][0], m[2][0])), m[2][0]
        if size(sub(*found)) > 1e-7 * (1 + size(found[0])):
            raise Fail("bad-input")
        return _across(way(m), way(n)), found[0]
    if "midperp-of" in k:
        a, b = (i[2] for i in k["midperp-of"])
        if a == b:
            raise Fail("bad-input")
        return sub(b, a), s.mean([a, b])
    if "bisects" in k:
        return _bisector(k)
    if "radical-axis-of" in k:
        (o, r), (i, t) = (x[2] for x in k["radical-axis-of"])
        if o == i:
            raise Fail("bad-input")
        n = sub(i, o)  # |p-o|^2 - r^2 = |p-i|^2 - t^2
        return n, add(o, n, (dot(n, n) + r * r - t * t) / (2 * dot(n, n)))
    at = k["through"]
    if "normal" in k:
        n = way(k["normal"]) if k["normal"][0] == "L" else k["normal"][2]
        if size(n) == 0:
            raise Fail("bad-input")
        return n, at[2]
    if "directions" in k:
        return _across(*(way(i) if i[0] == "L" else i[2] for i in k["directions"])), at[2]
    if "tangent-to" in k:
        o, r = k["tangent-to"][2]
        if abs(size(sub(at[2], o)) - r) > 1e-6 * r:
            raise Fail("bad-input")
        return sub(at[2], o), at[2]
    if "parallel-to" in k:
        d = k["parallel-to"]
        return _through_line(k, way(d)) if d[0] == "L" else (plane(d)[0], at[2])
    d = k["perpendicular-to"]
    return (way(d), at[2]) if d[0] == "L" else _through_line(k, plane(d)[0])


def solve(**k):
    if "eq" in k:
        n, d = plane(k["eq"])
        return {**dict(zip("abcd", map(fmt, (*n, d)))), "normal": triple(n), "eq": k["eq"][1]}
    n, p = _find(k)
    q = s.c.scaled([*n, -dot(n, p)])
    return {**dict(zip("abcd", map(fmt, q))), "normal": triple(q[:3]), "eq": s.plane_text(n, -dot(n, p))}


XY, X, O = E(0, 0, 1, 0), L((0, 0, 0), (1, 0, 0)), P(0, 0, 0)
EDGE = [
    {"points": [P(1, 0, 0), P(0, 2, 0), P(0, 0, 3)]}, {"points": [O, P(1, 1, 1), P(2, 2, 2)]}, {"eq": E(2, -1, 2, 6)},
    {"lines": [X, L((0, 0, 0), (0, 1, 1))]}, {"lines": [X, L((0, 0, 2), (1, 0, 2))]}, {"lines": [X, L((0, 0, 2), (0, 1, 2))]}, {"lines": [X, X]},
    {"through": P(1, 2, 3), "normal": P(1, -1, 2)}, {"through": P(1, 2, 3), "normal": L((0, 0, 0), (0, 0, 2))}, {"through": O, "normal": P(0, 0, 0)},
    {"through": P(1, 2, 3), "directions": [P(1, 0, 0), P(0, 1, 1)]}, {"through": P(1, 2, 3), "directions": [P(1, 0, 0), P(2, 0, 0)]},
    {"through": P(1, 2, 3), "parallel-to": E(1, 1, 1, 5)}, {"through": P(1, 2, 3), "parallel-to": F((1, 0, 0), (0, 1, 0), (0, 0, 1))},
    {"through": L((0, 0, 1), (1, 0, 1)), "parallel-to": L((0, 0, 0), (0, 1, 0))}, {"through": L((0, 0, 1), (1, 0, 1)), "parallel-to": X},
    {"through": P(1, 2, 3), "perpendicular-to": L((0, 0, 0), (1, 2, 2))}, {"through": X, "perpendicular-to": XY}, {"through": L((0, 0, 0), (0, 0, 1)), "perpendicular-to": XY},
    {"midperp-of": [P(1, 2, 3), P(3, 2, 1)]}, {"midperp-of": [O, O]},
    {"bisects": [E(1, 0, 0, 0), E(0, 1, 0, 0)]}, {"bisects": [E(1, 0, 0, 0), E(0, 1, 0, 0)], "index": "2"},
    {"bisects": [E(0, 0, 1, 0), E(0, 0, 2, -8)]}, {"bisects": [E(0, 0, 1, 0), E(0, 0, 2, -8)], "index": "2"},
    {"tangent-to": S((0, 0, 0), 3), "through": P(1, 2, 2)}, {"tangent-to": S((0, 0, 0), 3), "through": P(1, 2, 3)},
    {"radical-axis-of": [S((0, 0, 0), 3), S((4, 0, 0), 1)]}, {"radical-axis-of": [S((0, 0, 0), 3), S((0, 0, 0), 1)]},
]
EXAMPLES = [({"points": [P(1, 0, 0), P(0, 2, 0), P(0, 0, 3)]}, {
    "a": "6", "b": "3", "c": "2", "d": "-6", "normal": "(6,3,2)", "eq": "6x + 3y + 2z - 6 = 0"})]


def cases(rng, count):
    out = list(EDGE)
    a = lambda t: s.any_of(t, rng)  # noqa: E731
    while len(out) < count:
        out.append(rng.choice([
            lambda: {"points": [a("P"), a("P"), a("P")]}, lambda: {"eq": a("E")}, lambda: {"lines": [a("L"), a("L")]},
            lambda: {"through": a("P"), "normal": a(rng.choice("PL"))}, lambda: {"through": a("P"), "directions": [a("P"), a("L")]},
            lambda: {"through": a("P"), "parallel-to": a(rng.choice("EF"))}, lambda: {"through": a("L"), "parallel-to": a("L")},
            lambda: {"through": a("P"), "perpendicular-to": a("L")}, lambda: {"through": a("L"), "perpendicular-to": a(rng.choice("EF"))},
            lambda: {"midperp-of": [a("P"), a("P")]}, lambda: {"bisects": [a("E"), a("E")], "index": rng.choice("12")},
            lambda: {"radical-axis-of": [a("S"), a("S")]},
        ])())
    return out


if __name__ == "__main__":
    cli(sys.modules[__name__])
