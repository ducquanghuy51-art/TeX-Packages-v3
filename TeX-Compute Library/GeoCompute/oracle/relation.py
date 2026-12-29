"""Oracle của Relation (fastgeo). Viết từ định nghĩa toán, không từ mã TeX (luật T11)."""
import cmath
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import _objects as o  # noqa: E402
from _geo import Fail, circumcenter, cli, cross, cut, dot, fmt, num  # noqa: E402
from _objects import C, K, L, P, S, given, keys, off  # noqa: E402,F401

OBJECT = "Relation"
COMMAND = "GeoSolveRelation"
FIELDS = ["holds", "error"]
NONE = math.inf


def _angle(a, at, b):
    if a == at or b == at:
        raise Fail("bad-input")
    return abs(math.degrees(cmath.phase((b - at) / (a - at))))


def _collinear(ps):
    far = max(ps, key=lambda z: round(abs(z - ps[0]), 9))
    return 0.0 if far == ps[0] else max(off(p, (ps[0], far)) for p in ps)


def _concyclic(ps):
    if abs(cross(ps[1] - ps[0], ps[2] - ps[0])) < 1e-9:
        return NONE
    z = circumcenter(*ps[:3])
    return max(abs(abs(p - z) - abs(ps[0] - z)) for p in ps)


def _concurrent(ls):
    for other in ls[1:]:
        z = cut(*ls[0], *other)
        if z is not None:
            return max(off(z, line) for line in ls)
    return NONE


def _bisector(vs):
    d, a, at, b = vs
    _angle(a, at, b)
    # Tia phân giác: quay tia OA về phía OB một nửa góc.
    half = cmath.sqrt((b - at) / abs(b - at) / ((a - at) / abs(a - at)))
    way = (a - at) * half
    return max(off(at, d), abs(cross(d[1] - d[0], way)) / abs(d[1] - d[0]) / abs(way))


def _inside(p, types, v):
    """Khoảng cách có dấu tới biên, âm khi ở trong."""
    if types == "C":
        return abs(p - v[0]) - v[1]
    if types == "K":
        kind, *form = v
        if kind == "parabola":
            return abs(p - form[0]) - off(p, form[1])
        far = abs(p - form[0]), abs(p - form[1])
        return sum(far) - form[2] if kind == "ellipse" else form[2] - abs(far[0] - far[1])
    edge, turn = NONE, 0.0
    for a, b in zip(v, v[1:] + v[:1]):
        t = min(1.0, max(0.0, dot(b - a, p - a) / abs(b - a) ** 2))
        edge = min(edge, abs(p - a - t * (b - a)))
        if a != p and b != p:
            turn += cmath.phase((b - p) / (a - p))
    return -edge if edge > 1e-9 and abs(turn) > 3 else edge


def _error(kind, types, vs, k):
    n = len(vs)
    if kind in ("collinear", "concyclic", "between", "midpoint", "equal-distances", "supplementary"):
        size = {"collinear": n > 2, "concyclic": n > 3, "equal-distances": n > 3 and n % 2 == 0, "supplementary": n == 6}
        if set(types) != {"P"} or not size.get(kind, n == 3):
            raise Fail("bad-input")
        if kind == "between":
            return abs(vs[0] - vs[1]) + abs(vs[0] - vs[2]) - abs(vs[1] - vs[2])
        if kind == "midpoint":
            return abs(vs[0] - (vs[1] + vs[2]) / 2)
        if kind == "equal-distances":
            size = [abs(a - b) for a, b in zip(vs[::2], vs[1::2])]
            return max(abs(s - size[0]) for s in size)
        if kind == "supplementary":
            return abs(_angle(*vs[:3]) + _angle(*vs[3:]) - 180)
        return (_collinear if kind == "collinear" else _concyclic)(vs)
    if kind in ("concurrent", "parallel", "perpendicular"):
        if set(types) != {"L"} or (n < 3 if kind == "concurrent" else n != 2):
            raise Fail("bad-input")
        if kind == "concurrent":
            return _concurrent(vs)
        u, v = (b - a for a, b in vs)
        return abs((cross if kind == "parallel" else dot)(u, v)) / abs(u) / abs(v)
    want = {"bisector": ["LPPP"], "equal-power": ["PCC"], "has-power": ["PC"], "tangent": ["LC", "CL", "CC"], "inside": ["PC", "PS", "PK"]}
    if types not in want[kind]:
        raise Fail("bad-input")
    if kind == "bisector":
        return _bisector(vs)
    if kind == "inside":
        return _inside(vs[0], types[1], vs[1])
    if kind == "tangent":
        if types == "CC":
            d, r, s = abs(vs[0][0] - vs[1][0]), vs[0][1], vs[1][1]
            return min(abs(d - r - s), abs(d - abs(r - s)))
        line, (z, r) = vs if types == "LC" else vs[::-1]
        return abs(off(z, line) - r)
    power = [abs(vs[0] - z) ** 2 - r * r for z, r in vs[1:]]
    return abs(power[0] - (num(k["value"]) if kind == "has-power" else power[1]))


def solve(**k):
    types, vs = o.read(k)
    kind, limit = k["kind"], num(k.get("tolerance", "1/1000000"))
    if limit < 0:
        raise Fail("bad-input")
    e = _error(kind, types, vs, k)
    holds = e <= limit
    if kind == "parallel" and off(vs[1][0], vs[0]) <= limit:
        holds = False
    if types == "CC" and abs(vs[0][0] - vs[1][0]) <= limit:
        holds = False
    if k.get("strict") == "true" and e >= -limit:
        holds = False
    if k.get("assert") == "true" and not holds:
        raise Fail("not-true")
    return {"holds": "true" if holds else "false", "error": "undefined" if e == NONE else fmt(max(0.0, e))}


OVAL = K("x^2/25 + y^2/9 = 1", "ellipse", -4 + 0j, 4 + 0j, 10)
HYPER = K("x^2/9 - y^2/16 = 1", "hyperbola", -5 + 0j, 5 + 0j, 6)
PARA = K("y^2 = 4x", "parabola", 1 + 0j, (-1 + 0j, -1 + 1j))
TALL = K("(x - 1)^2/9 + y^2/25 = 1", "ellipse", 1 - 4j, 1 + 4j, 10)
SQUARE = S((0, 0), (4, 0), (4, 4), (0, 4))
EDGE = [
    given("collinear", P(0, 0), P(1, 1), P(2, 2)), given("collinear", P(0, 0), P(1, 1), P(2, 3)), given("collinear", P(1, 1), P(1, 1), P(1, 1)),
    given("collinear", P(0, 0), P(1, 1)), given("concyclic", P(3, 4), P(5, 0), P(0, 5), P(-4, 3)), given("concyclic", P(0, 0), P(1, 1), P(2, 2), P(3, 4)),
    given("concurrent", L(0, 0, 1, 1), L(0, 2, 2, 0), L(1, 0, 1, 5)), given("concurrent", L(0, 0, 1, 0), L(0, 1, 1, 1), L(0, 2, 1, 2)),
    given("concurrent", L(0, 0, 1, 0), L(0, 1, 1, 1), L(0, 2, 1, 5)),
    given("between", P(1, 1), P(0, 0), P(3, 3)), given("between", P(4, 4), P(0, 0), P(3, 3)), given("midpoint", P(1, 2), P(0, 0), P(2, 4)),
    given("midpoint", P(1, 2), P(0, 0), P(2, 5)), given("bisector", L(0, 0, 1, 1), P(3, 0), P(0, 0), P(0, 5)),
    given("bisector", L(0, 1, 1, 2), P(3, 0), P(0, 0), P(0, 5)), given("bisector", L(0, 0, 1, -1), P(3, 0), P(0, 0), P(0, 5)),
    given("parallel", L(0, 0, 1, 2), L(1, 0, 3, 4)), given("parallel", L(0, 0, 1, 2), L(1, 2, 3, 6)), given("parallel", L(0, 0, 1, 2), L(1, 2, 3, 7)),
    given("perpendicular", L(0, 0, 1, 2), L(1, 0, 3, -1)), given("perpendicular", L(0, 0, 1, 2), L(1, 0, 3, 0)),
    given("supplementary", P(1, 0), P(0, 0), P(0, 1), P(3, 3), P(3, 5), P(6, 5)), given("equal-distances", P(0, 0), P(3, 4), P(1, 1), P(1, 6)),
    given("equal-distances", P(0, 0), P(3, 4), P(1, 1), P(1, 6), P(0, 0)), given("equal-distances", P(0, 0), P(3, 4), P(1, 1), P(1, 6), P(2, 0), P(8, 0)),
    given("equal-power", P(1, 7), C(0, 0, 1), C(2, 0, 1)), given("equal-power", P(2, 7), C(0, 0, 1), C(2, 0, 1)),
    given("has-power", P(7, 0), C(0, 0, 5), value="24"), given("has-power", P(7, 0), C(0, 0, 5), value="25"),
    given("tangent", L(0, 5, 1, 5), C(0, 0, 5)), given("tangent", C(0, 0, 5), L(0, 4, 1, 4)), given("tangent", C(0, 0, 2), C(5, 0, 3)),
    given("tangent", C(0, 0, 5), C(2, 0, 3)), given("tangent", C(0, 0, 5), C(0, 0, 5)), given("tangent", L(0, 5, 1, 5), L(0, 4, 1, 4)),
    given("inside", P(1, 1), C(0, 0, 5)), given("inside", P(3, 4), C(0, 0, 5)), given("inside", P(3, 4), C(0, 0, 5), strict="true"),
    given("inside", P(6, 8), C(0, 0, 5)), given("inside", P(1, 1), SQUARE), given("inside", P(4, 1), SQUARE), given("inside", P(4, 1), SQUARE, strict="true"),
    given("inside", P(7, 8), SQUARE), given("inside", P(1, 1), S((0, 0), (4, 0), (0, 4)), strict="true"),
    given("inside", P(2, 3), S((0, 0), (4, 0), (4, 4), (2, 1), (0, 4))), given("inside", P(1, 1), P(2, 2)),
    *(given("inside", P(*p), k) for k in (OVAL, HYPER, PARA, TALL) for p in ((0, 0), (4, 1), (-6, 2), (5, 0))),
    given("collinear", P(0, 0), P(1, 1), P(2, 3), **{"assert": "true"}), given("collinear", P(0, 0), P(1, 1), P(2, 2), **{"assert": "true"}),
    given("collinear", P(0, 0), P(10, 0), P(5, 1), tolerance="1.5"), given("collinear", P(0, 0), P(10, 0), P(5, 1), tolerance="-1"),
]
EXAMPLES = [
    (given("collinear", P(0, 0), P(1, 1), P(2, 2)), {"holds": "true", "error": "0"}),
    (given("midpoint", P(1, 2), P(0, 0), P(2, 5)), {"holds": "false", "error": "0.5"}),
]
RANDOM = {"collinear": "PPP", "concyclic": "PPPP", "concurrent": "LLL", "between": "PPP", "midpoint": "PPP", "bisector": "LPPP", "parallel": "LL",
          "perpendicular": "LL", "supplementary": "PPPPPP", "equal-distances": "PPPP", "equal-power": "PCC", "has-power": "PC", "tangent": "CC",
          "inside": "PS"}


def cases(rng, count):
    out = list(EDGE)
    while len(out) < count:
        kind, types = rng.choice(list(RANDOM.items()))
        items = []
        for t in types:
            if t == "S":
                n = rng.randint(3, 6)
                ps = set()
                while len(ps) < n:
                    ps.add(o.spot(rng))
                mid = [sum(p[i] for p in ps) / n + 0.01 for i in (0, 1)]
                items.append(S(*sorted(ps, key=lambda p: math.atan2(p[1] - mid[1], p[0] - mid[0]))))
            else:
                items.append(o.any_of(t, rng))
        more = {"value": str(rng.randint(-9, 60))} if kind == "has-power" else {}
        out.append(given(kind, *items, **more))
    return out


if __name__ == "__main__":
    cli(sys.modules[__name__])
