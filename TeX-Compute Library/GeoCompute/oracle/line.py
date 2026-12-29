"""Oracle của Line (fastgeo). Viết từ định nghĩa toán, không từ mã TeX (luật T11)."""
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import _geo as g  # noqa: E402
from _geo import Fail, cli, fmt, keys, num, pair, point  # noqa: E402,F401

OBJECT = "Line"
COMMAND = "GeoSolveLine"
FIELDS = ["a", "b", "c", "slope", "length", "angle", "midpoint", "contacts"]


def _tangent(k):
    """Tiếp điểm là giao của đường tròn đã cho với đường tròn đường kính tâm-điểm."""
    (x, y, r) = k["_circle"]
    o = complex(x, y)
    if "parallel-to" in k:
        p, q = g.line(k["parallel-to"])
        unit = (q - p) / abs(q - p)
        found = g.order([o + 1j * unit * r, o - 1j * unit * r])
        t = found[int(k.get("index", 1)) - 1]
        return t, t + unit, False, t
    m = point(k["through"])
    gap = abs(m - o) - r
    if abs(gap) < g.EPS:
        found = [m]
    elif gap < 0:
        found = []
    else:
        found = g.meet_circles(o, r, (m + o) / 2, abs(m - o) / 2)
    if int(k.get("index", 1)) > len(found):
        raise Fail("no-solution")
    t = found[int(k.get("index", 1)) - 1]
    return (m, t, True, t) if abs(t - m) > 1e-9 else (m, m + 1j * (m - o), False, t)


def _triangle(k):
    a, b, c = g.triangle(k["triangle"])
    which = k["which"]
    if which == "euler":
        o, h = g.center("circumcenter", a, b, c), g.center("orthocenter", a, b, c)
        if abs(o - h) < 1e-9:
            raise Fail("no-solution")
        return o, h, True
    if "at" not in k:
        raise Fail("missing-key")
    if k["at"] not in ("1", "2", "3", "A", "B", "C"):
        raise Fail("bad-input")
    at, p, q = {"1": (a, b, c), "2": (b, a, c), "3": (c, a, b)}[str("ABC".find(k["at"]) + 1 or k["at"])]
    if which == "median":
        return at, (p + q) / 2, True
    if which == "altitude":
        end = g.foot(at, p, q)
        return (at, end, True) if abs(end - at) > 1e-9 else (at, at + 1j * (q - p), False)
    return _bisect(at, p, q, which == "external-bisector")


def _bisect(at, p, q, outer):
    if outer:
        way = g.bisector(at, p, q, -1)
        return at, at + (way if abs(way) > 1e-9 else 1j * (p - at)), False
    way = g.bisector(at, p, q)
    if abs(way) < 1e-9:
        return at, at + 1j * (p - at), False
    if abs(g.cross(p - at, q - at)) < g.EPS:  # hai cạnh trùng hướng: chia theo tỉ số hai cạnh
        u, v = abs(p - at), abs(q - at)
        return at, (v * p + u * q) / (u + v), True
    return at, g.cut(at, at + way, p, q), True


def _build(k):
    """Hai điểm của đường, và đường có hai đầu thật hay không."""
    if "through" in k:
        m = point(k["through"])
        if "parallel-to" in k:
            p, q = g.line(k["parallel-to"])
            return m, m + q - p, False
        if "perpendicular-to" in k:
            p, q = g.line(k["perpendicular-to"])
            end = g.foot(m, p, q)
            return (m, end, True) if abs(end - m) > 1e-9 else (m, m + 1j * (q - p), False)
        if "slope" in k:
            return m, m + complex(1, num(k["slope"])), False
        if "angle" in k:
            t = math.radians(num(k["angle"]))
            return m, m + complex(math.cos(t), math.sin(t)), False
        way = point(k["direction"])
        if way == 0:
            raise Fail("bad-input")
        return m, m + way, False
    if "bisects" in k:
        p, at, q = g.points(k["bisects"], 3)
        if at in (p, q):
            raise Fail("bad-input")
        return _bisect(at, p, q, k.get("side") == "external")
    if "midperp-of" in k:
        p, q = g.line(k["midperp-of"])
        return (p + q) / 2, (p + q) / 2 + 1j * (q - p), False
    return _triangle(k)


def solve(**k):
    contact = "undefined"
    if "eq" in k:
        left, _, right = str(k["eq"]).partition("=")
        a, b, c = (u - v for u, v in zip(g.side(left), g.side(right or "0")))
        if a == b == 0:
            raise Fail("bad-input")
        ends = None
    elif "points" in k:
        p, q = ends = g.line(k["points"])
        a, b = (q - p).imag, -(q - p).real
        c = -a * p.real - b * p.imag
    else:
        if "tangent-to" in k:
            p, q, known, contact = _tangent(k)
            contact = pair(contact)
        else:
            p, q, known = _build(k)
        a, b, c = g.coefficients(p, q)
        ends = (p, q) if known else None
    out = {"a": fmt(a), "b": fmt(b), "c": fmt(c), "contacts": contact,
           "slope": fmt(-a / b) if abs(b) > 1e-12 else "undefined"}
    if ends:
        d = ends[1] - ends[0]
        out |= {"length": fmt(abs(d)), "midpoint": pair(sum(ends) / 2),
                "angle": fmt(math.degrees(math.atan2(round(d.imag, 9) + 0.0, d.real)))}
    else:
        out |= {"length": "undefined", "midpoint": "undefined",
                "angle": fmt(math.degrees(math.atan(-a / b))) if abs(b) > 1e-12 else "90"}
    return out


def keys(inputs):  # noqa: F811
    return g.keys({k: v for k, v in inputs.items() if not k.startswith("_")})


def tangent(circle, **more):
    x, y, r = circle
    return {"tangent-to": f"(x - ({x}))^2 + (y - ({y}))^2 = {r * r}", "_circle": circle, **more}


T = "(0,4), (-2,0), (4,0)"
EDGE = [
    {"points": "(0,0), (3,4)"}, {"points": "(1,1), (4,1)"}, {"points": "(2,0), (2,5)"},
    {"points": "(1/2,0), (2,-3/4)"}, {"points": "(1,1), (1,1)"},
    {"eq": "3x - 2y + 6 = 0"}, {"eq": "y = 2x - 1"}, {"eq": "x = 4"}, {"eq": "2y = 5"}, {"eq": "x + y = 0"},
    {"through": "(1,1)", "perpendicular-to": "(0,0), (2,2)"}, {"through": "(1,1)", "direction": "(0,0)"},
    {"bisects": "(-1,0), (0,0), (3,0)"}, {"bisects": "(-1,0), (0,0), (3,0)", "side": "external"},
    {"bisects": "(1,1), (0,0), (3,3)"}, {"bisects": "(1,1), (0,0), (3,3)", "side": "external"},
    {"triangle": T, "which": "altitude", "at": "A"}, {"triangle": "(0,0), (3,0), (0,4)", "which": "altitude", "at": "1"},
    {"triangle": "(0,0), (3,0), (0,4)", "which": "altitude", "at": "2"}, {"triangle": T, "which": "median"},
    {"triangle": T, "which": "median", "at": "D"}, {"triangle": T, "which": "euler"},
    tangent((0, 0, 5), through="(3,4)"), tangent((0, 0, 5), through="(1,1)"), tangent((0, 0, 5), through="(7,1)", index="2"),
]
EXAMPLES = [
    ({"points": "(0,0), (3,4)"}, {"a": "4", "b": "-3", "c": "0", "slope": "1.333333", "length": "5",
                                  "angle": "53.130102", "midpoint": "(1.5,2)", "contacts": "undefined"}),
    ({"through": "(0,4)", "perpendicular-to": "(-2,0), (4,0)"},
     {"a": "1", "b": "0", "c": "0", "slope": "undefined", "length": "4", "angle": "-90", "midpoint": "(0,2)",
      "contacts": "undefined"}),
    (tangent((0, 0, 5), through="(3,4)"), {"a": "3", "b": "4", "c": "-25", "contacts": "(3,4)",
                                               "slope": "-0.75", "length": "undefined", "midpoint": "undefined",
                                               "angle": "-36.869898"}),
]


def cases(rng, count):
    out = list(EDGE)
    while len(out) < count:
        kind = len(out) % 12
        if kind == 0:
            a, b, c = rng.randint(1, 9), rng.randint(-9, 9), rng.randint(-9, 9)
            out.append({"eq": f"{a}x {'-' if b < 0 else '+'} {abs(b)}y = {c}"})
        elif kind == 1:
            out.append({"points": g.spots(rng, 2)})
        elif kind in (2, 3):
            out.append({"through": g.spot(rng), ("parallel-to", "perpendicular-to")[kind - 2]: g.spots(rng, 2)})
        elif kind == 4:
            out.append({"through": g.spot(rng), "slope": rng.choice(["2", "-1/3", "0", "5/4", "-3"])})
        elif kind == 5:
            out.append({"through": g.spot(rng), "angle": str(15 * rng.randint(0, 11))})
        elif kind == 6:
            out.append({"through": g.spot(rng), "direction": g.spot(rng)})
        elif kind == 7:
            out.append({"bisects": g.spots(rng, 3), "side": rng.choice(["internal", "external"])})
        elif kind == 8:
            out.append({"midperp-of": g.spots(rng, 2)})
        elif kind == 9:
            which = rng.choice(["altitude", "median", "internal-bisector", "external-bisector"])
            out.append({"triangle": g.spots(rng, 3), "which": which, "at": rng.choice("123ABC")})
        elif kind == 10:
            circle = (rng.randint(-3, 3), rng.randint(-3, 3), rng.randint(1, 5))
            out.append(tangent(circle, through=g.spot(rng, 9), index=str(rng.randint(1, 2))))
        else:
            circle = (rng.randint(-3, 3), rng.randint(-3, 3), rng.randint(1, 5))
            out.append(tangent(circle, **{"parallel-to": g.spots(rng, 2), "index": str(rng.randint(1, 2))}))
    return out


if __name__ == "__main__":
    cli(sys.modules[__name__])
