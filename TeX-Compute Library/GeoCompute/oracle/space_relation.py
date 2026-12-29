"""Oracle của Relation trong không gian (fastgeo). Viết từ định nghĩa toán, không từ mã TeX (luật T11)."""
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import _space as s  # noqa: E402
from _geo import cli  # noqa: E402
from _space import E, F, Fail, L, P, S, add, cross, dot, fmt, keys, mul, plane, size, sub, triple, way  # noqa: E402,F401

from space_measure import corner, gap, given, power, sort  # noqa: E402

OBJECT = "Relation"
COMMAND = "GeoSolveRelation"
FIELDS = ["holds", "error"]


def _points(items, least, exact=False):
    if any(i[0] != "P" for i in items) or len(items) < least or exact and len(items) != least:
        raise Fail("bad-input")
    return [i[2] for i in items]


def _directions(items):
    items = sort(items)
    kinds = "".join(i[0] for i in items)
    if kinds not in ("LL", "LE", "EE"):
        raise Fail("bad-input")
    u, v = (way(i) if i[0] == "L" else i[2][0] for i in items)
    u, v = mul(u, 1 / size(u)), mul(v, 1 / size(v))
    return items, kinds, size(cross(u, v)), abs(dot(u, v))


def _check(k):
    """(sai số, có thỏa điều kiện phụ không)"""
    kind, items = k["kind"], k["objects"]
    if kind == "collinear":
        ps = _points(items, 3)
        far = max(ps, key=lambda p: size(sub(p, ps[0])))
        u = sub(far, ps[0])
        return (max(size(cross(sub(p, ps[0]), u)) / size(u) for p in ps) if size(u) else 0), True
    if kind == "between":
        m, a, b = _points(items, 3, True)
        return max(0, size(sub(m, a)) + size(sub(m, b)) - size(sub(a, b))), True
    if kind == "midpoint":
        m, a, b = _points(items, 3, True)
        return size(sub(m, s.mean([a, b]))), True
    if kind == "equal-distances":
        ps = _points(items, 4)
        if len(ps) % 2:
            raise Fail("bad-input")
        ds = [size(sub(p, q)) for p, q in zip(ps[::2], ps[1::2])]
        return max(abs(d - ds[0]) for d in ds), True
    if kind == "supplementary":
        ps = _points(items, 6, True)
        return abs(corner(*ps[:3]) + corner(*ps[3:]) - 180), True
    if kind == "parallel":
        items, kinds, sine, cosine = _directions(items)
        return (cosine if kinds == "LE" else sine), gap(*items) > 1e-6
    if kind == "perpendicular":
        _, kinds, sine, cosine = _directions(items)
        return (sine if kinds == "LE" else cosine), True
    items = sort(items)
    kinds = "".join(i[0] for i in items)
    if kind == "has-power":
        return abs(power(items) - float(k["value"])), True
    if kind == "inside":
        if kinds != "PS":
            raise Fail("bad-input")
        d = gap(*items) - items[1][2][1]
        return max(0, d), k.get("strict") != "true" or d < -1e-6
    if kinds not in ("LS", "ES", "SS"):
        raise Fail("bad-input")
    d, t = gap(*items), items[1][2][1]
    r = items[0][2][1] if kinds == "SS" else 0
    return min(abs(d - r - t), abs(d - abs(r - t))), kinds != "SS" or d > 1e-6


def solve(**k):
    error, side = _check(k)
    good = side and error <= float(k.get("tolerance", 1e-6))
    if not good and k.get("assert") == "true":
        raise Fail("not-true")
    return {"holds": "true" if good else "false", "error": fmt(error)}


O, X, Z, XY = P(0, 0, 0), L((0, 0, 0), (1, 0, 0)), L((0, 0, 0), (0, 0, 1)), E(0, 0, 1, 0)
EDGE = [
    given("collinear", O, P(1, 1, 1), P(2, 2, 2)), given("collinear", O, P(1, 1, 1), P(2, 2, 3)), given("collinear", O, P(1, 1, 1)),
    given("between", P(1, 1, 1), O, P(2, 2, 2)), given("midpoint", P(1, 1, 1), O, P(2, 2, 2)), given("equal-distances", O, P(1, 2, 2), P(1, 1, 1), P(1, 1, 4)),
    given("supplementary", P(1, 0, 0), O, P(1, 0, 1), P(1, 0, 0), O, P(-1, 0, 1)), given("parallel", X, L((0, 0, 1), (1, 0, 1))), given("parallel", X, X),
    given("parallel", X, E(0, 0, 1, -1)), given("parallel", X, XY), given("parallel", XY, E(0, 0, 2, -2)), given("perpendicular", X, Z), given("perpendicular", Z, XY),
    given("perpendicular", XY, E(1, 1, 0, 3)), given("perpendicular", O, XY), given("tangent", E(0, 0, 1, -3), S((0, 0, 0), 3)), given("tangent", X, S((0, 0, 2), 2)),
    given("tangent", S((0, 0, 0), 2), S((0, 0, 5), 3)), given("tangent", S((0, 0, 0), 2), S((0, 0, 0), 2)), given("inside", P(0, 0, 2), S((0, 0, 0), 2)),
    given("inside", P(0, 0, 2), S((0, 0, 0), 2), strict="true"), given("inside", P(0, 0, 2), XY), given("has-power", P(0, 0, 5), S((0, 0, 0), 3), value="16"),
    given("collinear", O, P(1, 1, 1), P(2, 2, 3), **{"assert": "true"}), given("collinear", O, P(1, 1, 1), P(2, 2, 3), tolerance="1"),
]
EXAMPLES = [(given("perpendicular", L((0, 0, 0), (0, 0, 1)), E(0, 0, 1, 0)), {"holds": "true", "error": "0"})]


def cases(rng, count):
    out = list(EDGE)
    n = {"collinear": "PPP", "between": "PPP", "midpoint": "PPP", "equal-distances": "PPPP", "supplementary": "P" * 6, "inside": "PS"}
    while len(out) < count:
        kind = rng.choice([*n, "parallel", "perpendicular", "tangent"])
        types = n.get(kind) or (rng.choice("LES") + "S" if kind == "tangent" else rng.choice(["LL", "LE", "EE", "FL"]))
        out.append(given(kind, *(s.any_of(t, rng) for t in types)))
    return out


if __name__ == "__main__":
    cli(sys.modules[__name__])
