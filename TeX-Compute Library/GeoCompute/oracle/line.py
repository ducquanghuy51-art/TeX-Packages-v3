"""Oracle của Line (fastgeo). Viết từ định nghĩa toán, không từ mã TeX (luật T11)."""
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import _geo as g  # noqa: E402
import _tri as t  # noqa: E402
from _geo import Fail, cli, fmt, keys, num, pair, point  # noqa: E402,F401

OBJECT = "Line"
COMMAND = "GeoSolveLine"
FIELDS = ["a", "b", "c", "slope", "angle", "direction", "length", "midpoint", "contacts"]
AT = ["altitude", "median", "internal-bisector", "external-bisector", "symmedian", "splitter", "cleaver"]
BY_POINT = ["simson", "steiner", "droz-farny", "trilinear-polar"]
WHOLE = ["euler", "orthic", "lemoine", "external-bisector-axis"]


def _choose(found, k):
    index = int(k.get("index", 1))
    if index > len(found):
        raise Fail("no-solution")
    return found[index - 1]


def _touch(m, o, r):
    """Tiếp điểm của các tiếp tuyến kẻ từ m: giao với đường tròn đường kính mo."""
    gap = abs(m - o) - r
    if abs(gap) < g.EPS:
        return [m]
    return [] if gap < 0 else g.meet_circles(o, r, (m + o) / 2, abs(m - o) / 2)


def _tangent(k):
    x, y, r = k["_circle"]
    o = complex(x, y)
    if "parallel-to" in k:
        p, q = g.line(k["parallel-to"])
        unit = (q - p) / abs(q - p)
        z = _choose(g.order([o + 1j * unit * r, o - 1j * unit * r]), k)
        return z, z + unit, False, [z]
    m = point(k["through"])
    z = _choose(_touch(m, o, r), k)
    return (m, z, True, [z]) if abs(z - m) > 1e-9 else (m, m + 1j * (m - o), False, [z])


def _common(k):
    """Tiếp tuyến chung đi qua tâm vị tự; hai bán kính bằng nhau thì song song với đường nối tâm."""
    (a, b, r), (c, d, s) = k["_circles"]
    o, i = complex(a, b), complex(c, d)
    if abs(o - i) < 1e-9:
        raise Fail("no-solution")
    side = -1 if k.get("side") == "internal" else 1
    if side == 1 and r == s:
        up = 1j * (i - o) / abs(i - o) * r
        z = _choose(g.order([o + up, o - up]), k)
        return z, z + i - o, True, [z, z + i - o]
    m = (o * side * s - i * r) / (side * s - r)
    z = _choose(_touch(m, o, r), k)
    w = i + (z - o) * side * s / r
    if abs(z - w) < 1e-6:
        return z, z + 1j * (z - o), False, [z]
    return z, w, True, [z, w]


def _chord(k):
    """Trung điểm dây nhìn tâm và điểm cho trước dưới góc vuông, cách tâm một khoảng biết trước."""
    x, y, r = k["_circle"]
    o, half = complex(x, y), num(k["chord-length"]) / 2
    if half <= 0:
        raise Fail("bad-input")
    if half > r + 1e-12:
        raise Fail("no-solution")
    h = math.sqrt(max(0.0, r * r - half * half))
    if "through" in k:
        m = point(k["through"])
        found = _touch(m, o, h) if h > 1e-6 else [o]
        z = _choose(found, k)
        way = z - m if abs(z - m) > 1e-9 else 1j * (z - o)
        if abs(way) < 1e-9:
            raise Fail("no-solution")
    else:
        if "angle" in k:
            way = complex(math.cos(math.radians(num(k["angle"]))), math.sin(math.radians(num(k["angle"]))))
        else:
            p, q = g.line(k["parallel-to"])
            way = q - p
        up = 1j * way / abs(way) * h
        z = _choose(g.order([o + up, o - up]) if h > 1e-6 else [o], k)
    way *= half / abs(way)
    return z - way, z + way, True, []


def _radical(k):
    (a, b, r), (c, d, s) = k["_circles"]
    p, q = t_radical(complex(a, b), r, complex(c, d), s)
    return p, q, False, []


def t_radical(o, r, i, s):
    """Điểm trên đường nối tâm có hai phương tích bằng nhau, và phương vuông góc."""
    d = abs(o - i)
    if d < 1e-9:
        raise Fail("no-solution")
    z = o + (i - o) * (d * d + r * r - s * s) / (2 * d * d)
    return z, z + 1j * (i - o)


def _polar(k):
    x, y, r = k["_circle"]
    o, p = complex(x, y), point(k["polar-of"])
    if p == o:
        raise Fail("no-solution")
    found = _touch(p, o, r)
    if len(found) == 2:
        return *found, True, found
    z = t.inverse(p, o, r)
    return z, z + 1j * (p - o), False, []


def _isogonal(k):
    p, at, q = g.points(k["points"], 3)
    m, n = g.line(k["isogonal-of"])
    if at in (p, q) or abs(g.cross(n - m, at - m)) > 1e-6:
        raise Fail("bad-input")
    unit = (p - at) / abs(p - at) * (q - at) / abs(q - at)  # tổng hai góc của hai cạnh
    return at, at + unit * ((n - m) / abs(n - m)).conjugate(), False, []


def _widest(points):
    """Hai điểm xa nhau nhất, theo thứ tự đã cho."""
    pick, size = None, 1e-9
    for p in points:
        for q in points:
            if abs(p - q) > size + 1e-9:
                pick, size = (p, q), abs(p - q)
    if pick is None:
        raise Fail("no-solution")
    return pick


def _harmonic(foot, q, r):
    """Điểm chia ngoài cạnh qr theo cùng tỉ số mà foot chia trong; foot ở vô cực thì là trung điểm."""
    if foot is None:
        return (q + r) / 2
    m, half = (q + r) / 2, abs(r - q) / 2
    gap = g.dot(foot - m, r - q) / abs(r - q)
    return None if abs(gap) < 1e-9 else m + (r - q) / abs(r - q) * half * half / gap


def _whole(which, ps, k):
    a, b, c = ps
    o, r = g.circumcenter(*ps), abs(g.circumcenter(*ps) - a)
    if which == "euler":
        h = g.center("orthocenter", *ps)
        if abs(o - h) < 1e-9:
            raise Fail("no-solution")
        return o, h, True
    if which == "orthic":  # trục đẳng phương của đường tròn ngoại tiếp và đường tròn chín điểm
        return *t_radical(o, r, g.center("nine-point", *ps), r / 2), False
    if which in BY_POINT:
        p = point(k["at"])
        feet = [g.foot(p, y, z) for _, y, z in t.turns(ps)]
        if which in ("simson", "steiner"):
            if abs(abs(p - o) - r) > 1e-7 * r:
                raise Fail("bad-input")
            return *_widest(feet if which == "simson" else [2 * f - p for f in feet]), True
        if which == "droz-farny":
            h = g.center("orthocenter", *ps)
            if abs(p - h) < 1e-9:
                raise Fail("bad-input")
            both = [(g.cut(y, z, h, p), g.cut(y, z, h, h + 1j * (p - h))) for _, y, z in t.turns(ps)]
            return *_widest([(u + v) / 2 for u, v in both if u is not None and v is not None]), True
        cuts = [_harmonic(t.trace(p, *x), *x[1:]) for x in t.turns(ps)]
        if any(z is not None and abs(z - v) < 1e-9 for z in cuts for v in ps):
            raise Fail("no-solution")
    elif which == "lemoine":
        cuts = t.apollonius(ps)
    else:
        cuts = [g.cut(x, x + way, y, z) if abs(way := g.bisector(x, y, z, -1)) > 1e-9 else None for x, y, z in t.turns(ps)]
    cuts = [z for z in cuts if z is not None and abs(z) < 1e8]
    if len(cuts) < 2:
        raise Fail("no-solution")
    return *_widest(cuts), False


def _triangle(k):
    ps = a, b, c = g.triangle(k["triangle"])
    which = k["which"]
    if (which in WHOLE) == ("at" in k):
        raise Fail("missing-key")
    if which in WHOLE + BY_POINT:
        return _whole(which, ps, k)
    if k["at"] not in ("1", "2", "3", "A", "B", "C"):
        raise Fail("bad-input")
    n = "ABC".find(k["at"]) if k["at"] in "ABC" else int(k["at"]) - 1
    at, p, q = [(a, b, c), (b, a, c), (c, a, b)][n]
    if which == "median":
        return at, (p + q) / 2, True
    if which == "altitude":
        end = g.foot(at, p, q)
        return (at, end, True) if abs(end - at) > 1e-9 else (at, at + 1j * (q - p), False)
    if which in ("symmedian", "splitter"):
        return at, t.triple("symmedian" if which == "symmedian" else "extouch", ps)[n], True
    if which == "cleaver":  # song song với phân giác tại đỉnh, qua trung điểm cạnh đối
        m, far = (p + q) / 2, p if abs(p - at) > abs(q - at) + 1e-9 else q
        if abs(abs(p - at) - abs(q - at)) < 1e-9:
            return m, at, True
        return m, g.cut(m, m + g.bisector(at, p, q), at, far), True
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


def _of_lines(k):
    """Hai phân giác của hai đường: phân giác góc nhọn, rồi góc tù."""
    (a, b), (c, d) = (g.line(x) for x in k["_lines"])
    u, v = (b - a) / abs(b - a), (d - c) / abs(d - c)
    second = k.get("index") == "2" or k.get("side") == "external"
    z = g.cut(a, b, c, d)
    if z is None:
        if second:
            raise Fail("no-solution")
        m = (a + g.foot(a, c, d)) / 2
        return m, m + u, False
    if g.dot(u, v) < -1e-9:
        v = -v
    return z, z + (u - v if second else u + v), False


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
            turn, size = math.radians(num(k["angle"])), num(k.get("length", "1"))
            if size <= 0:
                raise Fail("bad-input")
            return m, m + size * complex(math.cos(turn), math.sin(turn)), "length" in k
        way = point(k["direction"])
        if way == 0:
            raise Fail("bad-input")
        return m, m + way, False
    if "_lines" in k:
        return _of_lines(k)
    if "bisects" in k:
        p, at, q = g.points(k["bisects"], 3)
        if at in (p, q):
            raise Fail("bad-input")
        return _bisect(at, p, q, k.get("side") == "external" or k.get("index") == "2")
    if "midperp-of" in k:
        p, q = g.line(k["midperp-of"])
        return (p + q) / 2, (p + q) / 2 + 1j * (q - p), False
    return _triangle(k)


def _ends(k):
    for key, make in (("chord-length", _chord), ("radical-axis-of", _radical), ("polar-of", _polar), ("isogonal-of", _isogonal)):
        if key in k:
            return make(k)
    if "tangent-to" in k:
        return _common(k) if "_circles" in k else _tangent(k)
    if "points" in k:
        p, q = g.line(k["points"])
        return p, p + (q - p) / abs(q - p), True, []
    found = _build(k)
    if found is None:
        raise Fail("no-solution")
    return *found, []


def solve(**k):
    contact = []
    if "eq" in k:
        left, _, right = str(k["eq"]).partition("=")
        a, b, c = (u - v for u, v in zip(g.side(left), g.side(right or "0")))
        if a == b == 0:
            raise Fail("bad-input")
        ends = None
    elif "points" in k and "isogonal-of" not in k and k.get("unit-length") != "true":
        p, q = ends = g.line(k["points"])
        a, b = (q - p).imag, -(q - p).real
        c = -a * p.real - b * p.imag
    else:
        p, q, known, contact = _ends(k)
        a, b, c = g.coefficients(p, q)
        ends = (p, q) if known else None
    out = {"a": fmt(a), "b": fmt(b), "c": fmt(c), "contacts": ",".join(map(pair, contact)) or "undefined",
           "slope": fmt(-a / b) if abs(b) > 1e-12 else "undefined"}
    if ends:
        d = ends[1] - ends[0]
        out |= {"length": fmt(abs(d)), "midpoint": pair(sum(ends) / 2), "direction": pair(d),
                "angle": fmt(math.degrees(math.atan2(round(d.imag, 9) + 0.0, d.real)))}
    else:
        out |= {"length": "undefined", "midpoint": "undefined", "direction": pair(complex(-b, a)),
                "angle": fmt(math.degrees(math.atan(-a / b))) if abs(b) > 1e-12 else "90"}
    return out


def keys(inputs):  # noqa: F811
    return g.keys({k: v for k, v in inputs.items() if not k.startswith("_")})


def ring(circle):
    x, y, r = circle
    return f"(x - ({x}))^2 + (y - ({y}))^2 = {r * r}"


def tangent(circle, **more):
    return {"tangent-to": ring(circle), "_circle": circle, **more}


def pair_of(key, c, d, **more):
    return {key: f"{{{ring(c)}}}, {{{ring(d)}}}", "_circles": [c, d], **more}


def within(circle, **more):
    return {"circle": ring(circle), "_circle": circle, **more}


def crossing(p, q, **more):
    return {"bisects": f"{{{p}}}, {{{q}}}", "_lines": [p, q], **more}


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
    {"points": "(0,0), (3,4)", "unit-length": "true"}, {"through": "(1,2)", "angle": "150", "length": "4"},
    {"through": "(1,2)", "angle": "150", "length": "0"},
    crossing("(0,0), (1,0)", "(0,0), (0,1)"), crossing("(0,0), (1,0)", "(0,0), (0,1)", index="2"),
    crossing("(0,1), (1,1)", "(0,5), (2,5)"), crossing("(0,1), (1,1)", "(0,5), (2,5)", index="2"),
    {"bisects": "(4,0), (0,0), (0,3)", "index": "2"},
    pair_of("tangent-to", (0, 0, 3), (5, 0, 2)), pair_of("tangent-to", (0, 0, 3), (5, 0, 2), side="internal"),
    pair_of("tangent-to", (0, 0, 3), (4, 0, 2), side="internal"), pair_of("tangent-to", (0, 0, 2), (6, 1, 2), index="2"),
    pair_of("tangent-to", (0, 0, 5), (1, 0, 2)), pair_of("tangent-to", (0, 0, 5), (3, 0, 2)),
    pair_of("radical-axis-of", (0, 0, 5), (10, 0, 2)), pair_of("radical-axis-of", (1, 1, 5), (1, 1, 2)),
    within((0, 0, 5), **{"polar-of": "(10,0)"}), within((0, 0, 5), **{"polar-of": "(1,1)"}),
    within((0, 0, 5), **{"polar-of": "(3,4)"}), within((0, 0, 5), **{"polar-of": "(0,0)"}),
    within((0, 0, 5), **{"chord-length": "10", "angle": "30"}), within((0, 0, 5), **{"chord-length": "11", "angle": "30"}),
    within((0, 0, 5), **{"chord-length": "8", "through": "(1,1)"}), within((0, 0, 5), **{"chord-length": "8", "through": "(0,3)"}),
    within((0, 0, 5), **{"chord-length": "10", "through": "(1,7)"}),
    {"triangle": T, "which": "euler", "at": "A"}, {"triangle": T, "which": "simson", "at": "(1,1)"},
    {"triangle": "(5,0), (0,5), (-3,-4)", "which": "simson", "at": "(-4,3)"},
    {"triangle": "(5,0), (0,5), (-3,-4)", "which": "steiner", "at": "(3,-4)"},
    {"triangle": T, "which": "droz-farny", "at": "(0,2)"},
    *({"triangle": tri, "which": w} for tri in (T, "(0,0), (3,0), (0,4)", "(0,5), (-2,0), (2,0)") for w in WHOLE),
]
EXAMPLES = [
    ({"points": "(0,0), (3,4)"}, {"a": "4", "b": "-3", "c": "0", "slope": "1.333333", "length": "5",
                                  "angle": "53.130102", "midpoint": "(1.5,2)", "contacts": "undefined", "direction": "(3,4)"}),
    ({"through": "(0,4)", "perpendicular-to": "(-2,0), (4,0)"},
     {"a": "1", "b": "0", "c": "0", "slope": "undefined", "length": "4", "angle": "-90", "midpoint": "(0,2)",
      "contacts": "undefined", "direction": "(0,-4)"}),
    (tangent((0, 0, 5), through="(3,4)"), {"a": "3", "b": "4", "c": "-25", "contacts": "(3,4)",
                                               "slope": "-0.75", "length": "undefined", "midpoint": "undefined",
                                               "angle": "-36.869898", "direction": "(-4,3)"}),
]


def _ring(rng):
    return rng.randint(-3, 3), rng.randint(-3, 3), rng.randint(1, 5)


def _more(kind, rng):
    index = str(rng.randint(1, 2))
    if kind == 12:
        return pair_of("tangent-to", _ring(rng), _ring(rng), index=index, side=rng.choice(["internal", "external"]))
    if kind == 13:
        key, value = rng.choice([("through", g.spot(rng, 9)), ("angle", str(15 * rng.randint(0, 11))), ("parallel-to", g.spots(rng, 2))])
        return within(_ring(rng), **{"chord-length": str(rng.randint(1, 8)), key: value, "index": index})
    if kind == 14:
        return pair_of("radical-axis-of", _ring(rng), _ring(rng))
    if kind == 15:
        return within(_ring(rng), **{"polar-of": g.spot(rng)})
    if kind == 16:
        p, a, q, m = (complex(rng.randint(-6, 6), rng.randint(-6, 6)) for _ in range(4))
        return {"isogonal-of": f"{pair(a)}, {pair(m)}", "points": f"{pair(p)}, {pair(a)}, {pair(q)}"}
    if kind == 17:
        return crossing(g.spots(rng, 2), g.spots(rng, 2), index=index)
    if kind == 18:
        return {"triangle": g.spots(rng, 3), "which": rng.choice(WHOLE)}
    if kind == 19:
        return {"triangle": g.spots(rng, 3), "which": rng.choice(BY_POINT[2:]), "at": g.spot(rng)}
    spots = rng.sample(["(5,0)", "(3,4)", "(0,5)", "(-3,4)", "(-4,-3)", "(0,-5)", "(4,-3)"], 4)
    return {"triangle": ", ".join(spots[:3]), "which": rng.choice(BY_POINT[:2]), "at": spots[3]}


def cases(rng, count):
    out = list(EDGE)
    for n in range(max(count - len(out), 168)):
        kind = n % 21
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
            which = rng.choice(AT)
            out.append({"triangle": g.spots(rng, 3), "which": which, "at": rng.choice("123ABC")})
        elif kind == 10:
            circle = (rng.randint(-3, 3), rng.randint(-3, 3), rng.randint(1, 5))
            out.append(tangent(circle, through=g.spot(rng, 9), index=str(rng.randint(1, 2))))
        elif kind >= 12:
            out.append(_more(kind, rng))
        else:
            circle = (rng.randint(-3, 3), rng.randint(-3, 3), rng.randint(1, 5))
            out.append(tangent(circle, **{"parallel-to": g.spots(rng, 2), "index": str(rng.randint(1, 2))}))
    return out


if __name__ == "__main__":
    cli(sys.modules[__name__])
