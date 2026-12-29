"""Oracle của Sphere (fastgeo). Viết từ định nghĩa toán, không từ mã TeX (luật T11)."""
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import _space as s  # noqa: E402
from _geo import cli  # noqa: E402
from _space import E, F, Fail, L, P, S, add, cross, dot, fmt, keys, mul, plane, size, sub, triple, way  # noqa: E402,F401

OBJECT = "Sphere"
COMMAND = "GeoSolveSphere"
FIELDS = ["center", "radius", "volume", "surface-area", "eq"]


def circumsphere(ps):
    """Điểm cách đều bốn điểm: giải ba phương trình bậc nhất bằng định thức."""
    a, rows, right = ps[0], [], []
    for p in ps[1:]:
        rows.append(mul(sub(p, a), 2))
        right.append(dot(p, p) - dot(a, a))
    det = dot(rows[0], cross(rows[1], rows[2]))
    if abs(det) < 1e-8:
        return None
    cols = list(zip(*rows))
    found = []
    for i in range(3):
        m = [right if j == i else cols[j] for j in range(3)]
        found.append(dot(m[0], cross(m[1], m[2])) / det)
    return tuple(found)


def _find(k):
    if "eq" in k:
        return k["eq"][2]
    if "diameter" in k:
        a, b = (i[2] for i in k["diameter"])
        return s.mean([a, b]), size(sub(a, b)) / 2
    if "points" in k:
        ps = [i[2] for i in k["points"]]
        o = circumsphere(ps)
        if o is None:
            raise Fail("bad-input")
        return o, size(sub(o, ps[0]))
    o = k["center"][2]
    if "radius" in k:
        return o, float(k["radius"])
    if "through" in k:
        return o, size(sub(o, k["through"][2]))
    t = k["tangent-to"]
    if t[0] == "S":
        return o, abs(size(sub(o, t[2][0])) - t[2][1]) if o != t[2][0] else 0
    return o, size(sub(o, s.foot(o, t)))


def solve(**k):
    o, r = _find(k)
    if r < 1e-9:
        raise Fail("bad-input")
    return {"center": triple(o), "radius": fmt(r), "volume": fmt(4 / 3 * math.pi * r ** 3), "surface-area": fmt(4 * math.pi * r * r),
            "eq": k["eq"][1] if "eq" in k else s.sphere_text(o, r)}


O = P(0, 0, 0)
EDGE = [
    {"center": O, "radius": "3"}, {"center": O, "radius": "0"}, {"center": O, "radius": "-2"}, {"center": P(1, -2, 3), "radius": "4"},
    {"center": P(1, 2, 3), "through": P(1, 2, 8)}, {"center": O, "through": O}, {"points": [O, P(2, 0, 0), P(0, 4, 0), P(0, 0, 4)]},
    {"points": [O, P(1, 0, 0), P(0, 1, 0), P(1, 1, 0)]}, {"diameter": [P(1, 1, 1), P(3, 3, 2)]}, {"eq": S((1, 0, -2), 3)},
    {"center": P(0, 0, 5), "tangent-to": E(0, 0, 1, -2)}, {"center": P(3, 4, 5), "tangent-to": L((0, 0, 0), (0, 0, 1))},
    {"center": P(3, 4, 5), "tangent-to": F((1, 0, 0), (0, 1, 0), (0, 0, 1))}, {"center": P(0, 0, 5), "tangent-to": S((0, 0, 0), 2)},
    {"center": P(0, 0, 0), "tangent-to": S((0, 0, 0), 2)}, {"center": P(0, 0, 2), "tangent-to": E(0, 0, 1, -2)},
]
EXAMPLES = [({"center": P(0, 0, 0), "radius": "3"}, {
    "center": "(0,0,0)", "radius": "3", "volume": "113.097336", "surface-area": "113.097336", "eq": "x^2 + y^2 + z^2 = 9"})]


def cases(rng, count):
    out = list(EDGE)
    a = lambda t: s.any_of(t, rng)  # noqa: E731
    while len(out) < count:
        out.append(rng.choice([
            lambda: {"center": a("P"), "radius": str(rng.randint(1, 9))}, lambda: {"center": a("P"), "through": a("P")},
            lambda: {"points": [a("P") for _ in range(4)]}, lambda: {"diameter": [a("P"), a("P")]}, lambda: {"eq": a("S")},
            lambda: {"center": a("P"), "tangent-to": a(rng.choice("LEFS"))},
        ])())
    return out


if __name__ == "__main__":
    cli(sys.modules[__name__])
