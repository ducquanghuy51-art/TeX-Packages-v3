"""Oracle của Measure trong không gian (fastgeo). Viết từ định nghĩa toán, không từ mã TeX (luật T11)."""
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import _space as s  # noqa: E402
from _geo import cli  # noqa: E402
from _space import E, F, Fail, L, P, S, add, cross, dot, fmt, keys, mul, plane, size, sub, triple, way  # noqa: E402,F401

OBJECT = "Measure"
COMMAND = "GeoSolveMeasure"
FIELDS = ["value", "sin", "cos"]


def given(kind, *items, **more):
    return {"kind": kind, "objects": list(items), **more}


def sort(items):
    """Các đối tượng xếp điểm, đường, mặt, cầu; mặt cho bằng đỉnh đổi thành phương trình."""
    out = [("E", i[1], plane(i)) if i[0] == "F" else i for i in items]
    for i in out:
        s.want(i, "P", "L", "E", "S")
    return sorted(out, key=lambda i: "PLES".index(i[0]))


def gap(m, n):
    """Khoảng cách, mặt cầu tính từ tâm."""
    kinds = m[0] + n[0]
    a, b = m[2], n[2]
    if kinds in ("PP", "PS", "SS"):
        return size(sub(b[0] if n[0] == "S" else b, a[0] if m[0] == "S" else a))
    if kinds in ("PL", "PE"):
        return size(sub(a, s.foot(a, n)))
    if kinds in ("LS", "ES"):
        return size(sub(b[0], s.foot(b[0], m)))
    if kinds == "LL":
        found = s.near(m, n)
        return size(sub(*found)) if found else size(sub(a[0], s.foot(a[0], n)))
    if kinds == "LE":
        u = way(m)
        return size(sub(a[0], s.foot(a[0], n))) if abs(dot(u, b[0])) < 1e-9 * size(u) * size(b[0]) else 0.0
    if size(cross(a[0], b[0])) > 1e-9 * size(a[0]) * size(b[0]):
        return 0.0
    p = mul(a[0], -a[1] / dot(a[0], a[0]))
    return size(sub(p, s.foot(p, n)))


def corner(a, o, b):
    u, v = sub(a, o), sub(b, o)
    if not size(u) or not size(v):
        raise Fail("bad-input")
    return math.degrees(math.atan2(size(cross(u, v)), dot(u, v)))


def _angle(items):
    kinds = "".join(i[0] for i in items)
    if kinds == "PPP":
        return corner(*(i[2] for i in items))
    items = sort(items)
    kinds = "".join(i[0] for i in items)
    if kinds not in ("LL", "LE", "EE"):
        raise Fail("bad-input")
    u, v = (way(i) if i[0] == "L" else i[2][0] for i in items)
    t = math.degrees(math.atan2(size(cross(u, v)), abs(dot(u, v))))
    return 90 - t if kinds == "LE" else t


def power(items):
    if "".join(i[0] for i in items) != "PS":
        raise Fail("bad-input")
    (o, r) = items[1][2]
    return size(sub(items[0][2], o)) ** 2 - r * r


def solve(**k):
    items, kind = k["objects"], k["kind"]
    out = {"sin": "undefined", "cos": "undefined"}
    if k.get("directed") == "true":
        raise Fail("not-in-space")
    if kind == "angle":
        t = _angle(items)
        return {"value": fmt(math.radians(t) if k.get("unit") == "rad" else t), "sin": fmt(math.sin(math.radians(t))), "cos": fmt(math.cos(math.radians(t)))}
    items = sort(items)
    if len(items) != 2:
        raise Fail("bad-input")
    if kind == "distance":
        d, (m, n) = gap(*items), items
        if m[0] == "S":
            r, t = m[2][1], n[2][1]
            return {"value": fmt(max(0, d - r - t, abs(r - t) - d)), **out}
        if n[0] == "S":
            d = abs(d - n[2][1]) if m[0] == "P" else max(0, d - n[2][1])
        return {"value": fmt(d), **out}
    p = power(items)
    if kind == "power":
        return {"value": fmt(p), **out}
    if p < -1e-9:
        raise Fail("no-solution")
    return {"value": fmt(math.sqrt(max(0, p))), **out}


O, X, Z, XY = P(0, 0, 0), L((0, 0, 0), (1, 0, 0)), L((0, 0, 0), (0, 0, 1)), E(0, 0, 1, 0)
EDGE = [
    given("distance", O, P(1, 2, 2)), given("distance", P(3, 4, 9), Z), given("distance", P(1, 2, 3), E(1, 2, 2, 4)), given("distance", P(1, 2, 3), F((1, 0, 0), (0, 1, 0), (0, 0, 1))),
    given("distance", X, L((0, 0, 2), (0, 1, 2))), given("distance", X, L((0, 3, 4), (1, 3, 4))), given("distance", X, Z), given("distance", X, E(0, 0, 1, -3)),
    given("distance", Z, XY), given("distance", XY, E(0, 0, 2, -8)), given("distance", XY, E(0, 1, 1, 0)), given("distance", O, S((0, 0, 5), 2)),
    given("distance", S((0, 0, 5), 2), XY), given("distance", X, S((0, 3, 4), 6)), given("distance", S((0, 0, 0), 1), S((0, 0, 5), 2)), given("distance", S((0, 0, 0), 5), S((0, 0, 1), 1)),
    given("angle", P(1, 0, 0), O, P(0, 0, 1)), given("angle", P(1, 0, 0), O, P(-1, 0, 0), unit="rad"), given("angle", X, L((0, 0, 0), (-1, 0, 1))), given("angle", L((0, 0, 0), (1, 0, 1)), XY),
    given("angle", XY, E(0, 1, 1, 3)), given("angle", O, O, P(0, 0, 1)), given("angle", P(1, 0, 0), O, P(0, 0, 1), directed="true"),
    given("power", P(0, 0, 7), S((0, 0, 0), 5)), given("power", O, XY), given("tangent-length", P(0, 0, 13), S((0, 0, 0), 5)), given("tangent-length", P(0, 0, 1), S((0, 0, 0), 5)),
]
EXAMPLES = [
    (given("distance", P(0, 0, 0), P(1, 2, 2)), {"value": "3", "sin": "undefined", "cos": "undefined"}),
    (given("angle", L((0, 0, 0), (1, 0, 1)), E(0, 0, 1, 0)), {"value": "45", "sin": "0.707107", "cos": "0.707107"}),
]


def cases(rng, count):
    out = list(EDGE)
    while len(out) < count:
        kind = rng.choice(["distance", "distance", "angle", "power", "tangent-length"])
        types = rng.choice(["PPP", "LL", "LE", "FE"]) if kind == "angle" else "PS" if kind != "distance" else rng.choice("PLEFS") + rng.choice("PLES")
        out.append(given(kind, *(s.any_of(t, rng) for t in types), **({"unit": "rad"} if kind == "angle" and rng.random() < 0.3 else {})))
    return out


if __name__ == "__main__":
    cli(sys.modules[__name__])
