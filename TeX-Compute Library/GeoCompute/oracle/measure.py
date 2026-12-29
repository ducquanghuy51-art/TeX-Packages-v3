"""Oracle của Measure (fastgeo). Viết từ định nghĩa toán, không từ mã TeX (luật T11)."""
import cmath
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import _objects as o  # noqa: E402
from _geo import Fail, cli, cross, fmt  # noqa: E402
from _objects import C, L, P, given, keys, off  # noqa: E402,F401

OBJECT = "Measure"
COMMAND = "GeoSolveMeasure"
FIELDS = ["value", "sin", "cos"]


def _distance(types, vs):
    if types in ("LP", "CP", "CL"):
        types, vs = types[::-1], vs[::-1]
    u, v = vs
    if types == "PP":
        return abs(u - v)
    if types == "PL":
        return off(u, v)
    if types == "PC":
        return abs(abs(u - v[0]) - v[1])
    if types == "LL":
        return off(v[0], u) if abs(cross(u[1] - u[0], v[1] - v[0])) < 1e-9 else 0.0
    if types == "LC":
        return max(0.0, off(v[0], u) - v[1])
    d, r, s = abs(u[0] - v[0]), u[1], v[1]
    return d - r - s if d > r + s else abs(r - s) - d if d < abs(r - s) else 0.0


def _angle(types, vs, directed):
    if types == "PPP":
        a, b = vs[0] - vs[1], vs[2] - vs[1]
        if not a or not b:
            raise Fail("bad-input")
    elif types == "LL":
        a, b = (v[1] - v[0] for v in vs)
    else:
        raise Fail("bad-input")
    turn = b * a.conjugate()
    t = math.degrees(cmath.phase(complex(turn.real, turn.imag + 0.0)))
    if directed:
        return t
    return min(abs(t), 180 - abs(t)) if types == "LL" else abs(t)


def solve(**k):
    types, vs = o.read(k)
    kind = k["kind"]
    out = {"sin": "undefined", "cos": "undefined"}
    if kind == "angle":
        t = _angle(types, vs, k.get("directed") == "true")
        value = math.radians(t) if k.get("unit") == "rad" else t
        return {"value": fmt(value), "sin": fmt(math.sin(math.radians(t))), "cos": fmt(math.cos(math.radians(t)))}
    if len(vs) != 2 or "S" in types:
        raise Fail("bad-input")
    if kind == "distance":
        return {"value": fmt(_distance(types, vs)), **out}
    if sorted(types) != ["C", "P"]:
        raise Fail("bad-input")
    p, (z, r) = sorted(zip(types, vs), key=lambda i: i[0] == "C")[0][1], vs[types.index("C")]
    power = abs(p - z) ** 2 - r * r
    if kind == "power":
        return {"value": fmt(power), **out}
    if power < -1e-9:
        raise Fail("no-solution")
    return {"value": fmt(math.sqrt(max(0, power))), **out}


EDGE = [
    given("distance", P(0, 0), P(3, 4)), given("distance", P(1, 5), L(-2, 1, 4, 1)), given("distance", L(-2, 1, 4, 1), P(1, 5)),
    given("distance", P(1, 0), C(0, 0, 5)), given("distance", L(0, 0, 1, 1), L(0, 2, 1, 3)), given("distance", L(0, 0, 1, 1), L(0, 2, 1, 5)),
    given("distance", L(0, 7, 1, 7), C(0, 0, 5)), given("distance", C(0, 0, 5), L(0, 2, 1, 2)), given("distance", C(0, 0, 1), C(5, 0, 2)),
    given("distance", C(0, 0, 5), C(1, 0, 2)), given("distance", C(0, 0, 2), C(1, 0, 2)), given("distance", P(1, 1), P(1, 1), P(2, 2)),
    given("angle", P(1, 0), P(0, 0), P(0, 1)), given("angle", P(0, 1), P(0, 0), P(1, 0), directed="true"),
    given("angle", P(1, 0), P(0, 0), P(-1, 0), directed="true"), given("angle", P(1, 0), P(0, 0), P(1, 1), unit="rad"),
    given("angle", L(0, 0, 1, 0), L(0, 0, -1, 1)), given("angle", L(0, 0, 1, 0), L(0, 0, -1, 1), directed="true"),
    given("angle", L(0, 0, 1, 0), L(0, 0, 0, 3), unit="deg"), given("angle", P(0, 0), P(0, 0), P(1, 0)), given("angle", P(0, 0), P(1, 0)),
    given("power", P(7, 0), C(0, 0, 5)), given("power", C(0, 0, 5), P(1, 0)), given("power", P(1, 0), P(2, 0)),
    given("tangent-length", P(13, 0), C(0, 0, 5)), given("tangent-length", P(5, 0), C(0, 0, 5)), given("tangent-length", P(1, 0), C(0, 0, 5)),
]
EXAMPLES = [
    (given("distance", P(0, 0), P(3, 4)), {"value": "5", "sin": "undefined", "cos": "undefined"}),
    (given("angle", P(1, 0), P(0, 0), P(0, 1)), {"value": "90", "sin": "1", "cos": "0"}),
]


def cases(rng, count):
    out = list(EDGE)
    while len(out) < count:
        kind = rng.choice(["distance", "distance", "angle", "power", "tangent-length"])
        if kind == "distance":
            items = [o.any_of(rng.choice("PLC"), rng) for _ in range(2)]
        elif kind == "angle":
            items = [o.any_of(t, rng) for t in rng.choice(["PPP", "LL"])]
        else:
            items = [o.any_of(t, rng) for t in "PC"]
        more = {}
        if kind == "angle":
            more = {k: v for k, v in (("directed", "true"), ("unit", "rad")) if rng.random() < 0.4}
        out.append(given(kind, *items, **more))
    return out


if __name__ == "__main__":
    cli(sys.modules[__name__])
