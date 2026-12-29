"""Oracle của Point (fastgeo). Viết từ định nghĩa toán, không từ mã TeX (luật T11)."""
import cmath
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import _conic as cq  # noqa: E402
import _geo as g  # noqa: E402
import _tri as t  # noqa: E402
from _geo import Fail, cli, fmt, num, pair, point  # noqa: E402,F401

OBJECT = "Point"
COMMAND = "GeoSolvePoint"
FIELDS = ["x", "y", "coords", "barycentric", "trilinear"]
WHICH = [
    "centroid", "circumcenter", "incenter", "orthocenter", "nine-point", "excenter-a", "excenter-b", "excenter-c",
    "gergonne", "nagel", "symmedian", "spieker", "mittenpunkt", "bevan", "de-longchamps", "feuerbach", "fermat-1",
    "fermat-2", "isodynamic-1", "isodynamic-2", "brocard-1", "brocard-2", "brocard-center", "brocard-midpoint",
    "schiffler", "kosnita", "taylor", "musselman", "johnson", "soddy-inner", "soddy-outer"]


def reals(raw, count=None):
    out = [num(w) for w in str(raw).split(",")]
    if count is not None and len(out) != count:
        raise Fail("bad-input")
    return out


def _ring(raw):
    x, y, r = raw
    return complex(x, y), r


def _basic(k):
    if "coords" in k:
        return point(k["coords"])
    if "radius" in k:
        turn = math.radians(num(k["angle"]))
        return point(k.get("center", "(0,0)")) + num(k["radius"]) * complex(math.cos(turn), math.sin(turn))
    if "midpoint-of" in k:
        p, q = g.points(k["midpoint-of"], 2)
        return p + (q - p) / 2
    if "centroid-of" in k:
        ps = g.points(k["centroid-of"])
        ws = reals(k["weights"]) if "weights" in k else [1.0] * len(ps)
        if len(ws) != len(ps) or sum(ws) == 0:
            raise Fail("bad-input")
        return sum(w * p for w, p in zip(ws, ps)) / sum(ws)
    if "divides" in k:
        p, q = g.points(k["divides"], 2)
        ratio = num(k["ratio"])
        if ratio == 1:
            raise Fail("bad-input")
        return p + (q - p) * ratio / (ratio - 1)  # MA = k.MB nên AM = k/(k-1).AB
    if "parallelogram-of" in k:
        a, b, c = g.points(k["parallelogram-of"], 3)
        return a + (c - b)
    if "foot-of" in k:
        return g.foot(point(k["foot-of"]), *g.line(k["onto"]))
    if "meet" in k:
        return _meet(k)
    return None


def _on(k):
    place = num(k["position"])
    if "_circle" in k:
        o, r = _ring(k["_circle"])
        return o + r * complex(math.cos(math.radians(place)), math.sin(math.radians(place)))
    p, q = g.line(k["on"])
    return p * (1 - place) + q * place


def _of_triangle(k, ps):
    which = k["which"]
    if (which == "terquem") != ("at" in k) or (which == "orthopole") != ("line" in k):
        raise Fail("missing-key")
    if which == "terquem":
        return t.cyclocevian(point(k["at"]), ps)
    if which == "orthopole":  # hạ vuông góc từ đỉnh xuống đường, rồi từ chân xuống cạnh đối
        p, q = g.line(k["line"])
        feet = [g.foot(z, p, q) for z in ps]
        return t.best([(f, f + 1j * (r - q)) for f, (_, q, r) in zip(feet, t.turns(ps))])
    return t.center(which, ps)


def _harmonic(k):
    """D chia ngoài theo đúng tỉ số mà C chia trong."""
    a, b, c = g.points(k["harmonic-of"], 3)
    if a == b or abs(g.cross(b - a, c - a)) > 1e-9:
        raise Fail("bad-input")
    ca, cb = g.dot(b - a, a - c), g.dot(b - a, b - c)  # tỉ số có dấu CA : CB
    # DA/DB = -CA/CB nên D = (CB.A + CA.B)/(CB + CA)
    return None if abs(ca + cb) < 1e-9 else (cb * a + ca * b) / (cb + ca)


def _similarity(k):
    (c, r), (d, s) = map(_ring, k["_circles"])
    if abs(c - d) < 1e-9:  # chung tâm: tâm ấy là tâm vị tự, trừ khi hai đường tròn trùng nhau
        if r == s and k.get("side") != "internal":
            raise Fail("no-solution")
        return c
    side = -1 if k.get("side") == "internal" else 1  # nối hai đầu bán kính cùng hướng, hoặc ngược hướng
    up = 1j * (d - c) / abs(d - c)
    return g.cut(c, d, c + r * up, d + side * s * up)


def _limit(k):
    """Đường tròn điểm của chùm: điểm có phương tích với hai đường tròn bằng bình phương khoảng cách tới trục đẳng phương."""
    (p, r), (q, s) = map(_ring, k["_circles"])
    if p == q:
        raise Fail("no-solution")
    d, unit = abs(q - p), (q - p) / abs(q - p)
    # x là hoành độ trên đường nối tâm: x^2 - 2xm + r^2 = 0 vì chùm chứa đường tròn bán kính 0 tại x
    m = (d * d + r * r - s * s) / 2 / d
    left = m * m - r * r
    if left < -1e-9:
        raise Fail("no-solution")
    half = math.sqrt(max(0, left)) if left > 1e-9 else 0
    return _choose(g.order({p + (m - half) * unit, p + (m + half) * unit}), k)


def _arc(k):
    o, r = _ring(k["_circle"])
    p, q = g.points(k["arc-midpoint-of"], 2)
    if p == q or max(abs(abs(p - o) - r), abs(abs(q - o) - r)) > 1e-6:
        raise Fail("bad-input")
    way = 1j * (q - p) / abs(q - p) * r
    found = g.order([o + way, o - way])
    if "avoids-point" in k:
        m = point(k["avoids-point"])
        found = [z for z in found if g.cross(q - p, z - p) * g.cross(q - p, m - p) < 0]
    return _choose(found, k)


def _choose(found, k):
    index = int(k.get("index", 1))
    if index > len(found):
        raise Fail("no-solution")
    return found[index - 1]


def _stream(seed):
    """Bộ sinh Wichmann-Hill, khởi tạo từ `seed`, bỏ mười số đầu."""
    s = [seed % 30268 + 1, seed % 30306 + 2, seed % 30322 + 3]
    skip = 10
    while True:
        s = [171 * s[0] % 30269, 172 * s[1] % 30307, 170 * s[2] % 30323]
        if skip:
            skip -= 1
            continue
        yield (s[0] / 30269 + s[1] / 30307 + s[2] / 30323) % 1


def _random(k):
    rng = _stream(int(k["seed"]))
    u, v = next(rng), next(rng)
    if "random-box" in k:
        a, b, c, d = reals(k["random-box"], 4)
        return complex(a + u * (b - a), c + v * (d - c))
    if "random-on" in k:
        low, high = reals(k["domain"], 2) if "domain" in k else (0, 360 if "_circle" in k else 1)
        return _on({**k, "on": k["random-on"], "position": str(low + u * (high - low))})
    if "_circle" in k:
        o, r = _ring(k["_circle"])
        return o + r * math.sqrt(u) * complex(math.cos(2 * math.pi * v), math.sin(2 * math.pi * v))
    if "_oval" in k:
        o, turn, p, q = k["_oval"]
        ring = math.sqrt(u) * cmath.exp(2j * math.pi * v)
        return o + turn * complex(p * ring.real, q * ring.imag)
    ps = g.points(k["random-in"])
    if len(ps) > 3:  # lấy trong khung bao tới khi rơi vào đa giác
        xs, ys = [z.real for z in ps], [z.imag for z in ps]
        while True:
            z = complex(min(xs) + u * (max(xs) - min(xs)), min(ys) + v * (max(ys) - min(ys)))
            if abs(sum(cmath.phase((b - z) / (a - z)) for a, b in zip(ps, ps[1:] + ps[:1]))) > 3:
                return z
            u, v = next(rng), next(rng)
    a, b, c = g.triangle(k["random-in"])
    if u + v > 1:
        u, v = 1 - u, 1 - v
    return a + u * (b - a) + v * (c - a)


def _build(k):
    z = _basic(k)
    if z is not None:
        return z
    if "triangle" in k:
        ps = g.triangle(k["triangle"])
        if "weights" in k:
            w = reals(k["weights"], 3)
            if k.get("system") == "trilinear":
                w = [x * s for x, s in zip(w, t.sizes(ps))]
            if abs(sum(w)) < 1e-9:
                raise Fail("bad-input")
            return sum(x * p for x, p in zip(w, ps)) / sum(w)
        if "conjugate-of" in k:
            return t.CONJUGATES[k["conjugate"]](point(k["conjugate-of"]), ps)
        return _of_triangle(k, ps)
    if "on" in k:
        return _on(k)
    if "harmonic-of" in k:
        return _harmonic(k)
    if "pole-of" in k:
        o, r = _ring(k["_circle"])
        return t.inverse(g.foot(o, *g.line(k["pole-of"])), o, r)
    if "limit-of" in k:
        return _limit(k)
    if "similarity-of" in k:
        return _similarity(k)
    if "arc-midpoint-of" in k:
        return _arc(k)
    return _random(k)


def solve(**k):
    z = _build(k)
    if z is None:
        raise Fail("no-solution")
    out = {"x": fmt(z.real), "y": fmt(z.imag), "coords": k.get("coords", pair(z)),
           "barycentric": "undefined", "trilinear": "undefined"}
    if "triangle" in k:  # tỉ số diện tích có dấu, và khoảng cách có dấu tới ba cạnh
        ps = g.triangle(k["triangle"])
        whole = g.cross(ps[1] - ps[0], ps[2] - ps[0])
        parts = [g.cross(q - z, r - z) / whole for _, q, r in t.turns(ps)]
        out["barycentric"] = ",".join(map(fmt, parts))
        out["trilinear"] = ",".join(
            fmt(math.copysign(abs(z - g.foot(z, q, r)), w)) for w, (_, q, r) in zip(parts, t.turns(ps)))
    return out


def _meet(k):
    """`meet`: hai đường viết bằng hai điểm, hoặc đường tròn viết bằng (tâm, bán kính)."""
    lines, circles = k["_lines"], k["_rings"]
    if "_conics" in k:
        return _choose(cq.common(*k["_conics"]), k)
    ls = [g.line(x) for x in lines]
    if len(ls) == 2:
        z = g.cut(*ls[0], *ls[1])
        found = [] if z is None else [z]
    elif len(ls) == 1:
        found = g.cut_circle(*ls[0], complex(*circles[0][:2]), circles[0][2])
    else:
        (a, b, r), (c, d, s) = circles
        found = g.meet_circles(complex(a, b), r, complex(c, d), s)
    if k.get("within", "line") != "line":
        for p, q in ls:
            place = lambda z: g.dot(q - p, z - p) / abs(q - p) ** 2
            top = 1 if k["within"] == "segment" else math.inf
            found = [z for z in found if -1e-7 < place(z) < top + 1e-7]
    if "other-than" in k:
        found = [z for z in found if abs(z - point(k["other-than"])) > 1e-6]
    if "nearest-to" in k:
        found.sort(key=lambda z: round(abs(z - point(k["nearest-to"])), 8))
    if "farthest-from" in k:
        found.sort(key=lambda z: -round(abs(z - point(k["farthest-from"])), 8))
    return _choose(found, k)


def keys(inputs):
    return g.keys({k: v for k, v in inputs.items() if not k.startswith("_")})


def _circle(c):
    return f"(x - ({c[0]}))^2 + (y - ({c[1]}))^2 = {c[2] ** 2}"


def meet(lines=(), circles=(), **more):
    parts = [f"{{{x}}}" for x in lines] + [f"{{{_circle(c)}}}" for c in circles]
    return {"meet": ", ".join(parts), "_lines": list(lines), "_rings": list(circles), **more}


def conics(m, n, **more):
    """`m`, `n`: hệ số A..F của hai đường bậc hai."""
    return {"meet": ", ".join("{" + _quadric(q) + "}" for q in (m, n)), "_lines": [], "_rings": [], "_conics": (m, n), **more}


def _quadric(q):
    return " + ".join(f"({v}){n}" for v, n in zip(q, ("*x^2", "*x*y", "*y^2", "*x", "*y", ""))) + " = 0"


def on(key, circle, **more):
    return {key: _circle(circle), "_circle": circle, **more}


def similar(c, d, key="similarity-of", **more):
    return {key: f"{{{_circle(c)}}}, {{{_circle(d)}}}", "_circles": [c, d], **more}


T = "(0,4), (-2,0), (4,0)"
RIGHT = "(0,0), (3,0), (0,4)"
EDGE = [
    {"coords": "(0, 0)"}, {"coords": "(3, 4)"}, {"coords": "(-6, 8)"}, {"coords": "(1/2, -3/4)"},
    {"coords": "(1, 1)", "triangle": T}, {"coords": "(-5, 7)", "triangle": RIGHT},
    {"divides": "(0,0), (4,2)", "ratio": "1"}, {"divides": "(0,0), (4,2)", "ratio": "-1"},
    {"centroid-of": "(0,0), (4,2)", "weights": "1, -1"}, {"triangle": "(0,0), (1,1), (2,2)", "which": "incenter"},
    meet(["(0,0), (1,1)", "(1,0), (2,1)"]), meet(["(-5,3), (0,3)"], [(0, 0, 3)]),
    meet(["(-5,4), (0,4)"], [(0, 0, 3)]), meet([], [(0, 0, 2), (0, 0, 3)]), meet([], [(0, 0, 2), (5, 0, 3)]),
    meet(["(0,-5), (0,1)"], [(0, 0, 5)], index="2"), {"index": "2", **meet(["(0,0), (1,1)", "(1,0), (2,2)"])},
    meet(["(-3,4), (3,4)"], [(0, 0, 5)], **{"other-than": "(-3,4)"}),
    {"harmonic-of": "(0,0), (6,0), (4,0)"}, {"harmonic-of": "(0,0), (6,0), (3,0)"}, {"harmonic-of": "(0,0), (6,0), (3,1)"},
    on("circle", (0, 0, 5), **{"pole-of": "(5,0), (0,5)"}), on("circle", (0, 0, 5), **{"pole-of": "(1,1), (2,2)"}),
    on("circle", (0, 0, 5), **{"arc-midpoint-of": "(5,0), (0,5)", "avoids-point": "(-5,0)"}),
    on("circle", (0, 0, 5), **{"arc-midpoint-of": "(3,4), (-3,4)", "index": "2"}),
    on("circle", (0, 0, 5), **{"arc-midpoint-of": "(3,4), (1,1)"}),
    similar((0, 0, 2), (6, 0, 2)), similar((0, 0, 2), (6, 0, 2), side="internal"), similar((1, 1, 2), (1, 1, 3)),
    similar((0, 0, 1), (6, 0, 2), "limit-of"), similar((0, 0, 1), (6, 0, 2), "limit-of", index="2"), similar((0, 0, 3), (4, 0, 3), "limit-of"),
    similar((0, 0, 2), (5, 0, 3), "limit-of"), similar((1, 1, 2), (1, 1, 3), "limit-of"), similar((1, 2, 1), (1, -3, 2), "limit-of"),
    *(conics((1, 0, 4, 0, 0, -16), (4, 0, 1, 0, 0, -16), index=str(i)) for i in range(1, 6)),
    conics((1, 0, 4, 0, 0, -16), (1, 0, 1, 0, 0, -4), index="2"), conics((1, 0, 4, 0, 0, -16), (1, 0, 1, 0, 0, -100)),
    conics((1, 0, 0, 0, -1, 0), (0, 0, 1, -1, 0, 0), index="2"), conics((1, 0, 4, 0, 0, -16), (1, 0, 1, -10, 0, 9), index="2"),
    conics((1, 0, -1, 0, 0, -1), (1, 0, 1, 0, 0, -9), index="3"), conics((0, 1, 0, 0, 0, -2), (1, 0, 1, 0, 0, -5), index="4"),
    {"random-in": "(0,0), (4,0), (4,4), (2,1), (0,4)", "seed": "7"},
    {"random-in": "x^2/9 + y^2/4 = 1", "_oval": (0j, 1, 3, 2), "seed": "7"},
    {"random-in": "(x - 1)^2/4 + (y + 2)^2/25 = 1", "_oval": (1 - 2j, 1, 2, 5), "seed": "11"},
    {"weights": "1, -1, 0", "triangle": T}, {"weights": "1, 2", "triangle": T},
    *({"triangle": tri, "which": w} for tri in (RIGHT, "(0,5), (-2,0), (2,0)") for w in WHICH),
]
EXAMPLES = [
    ({"coords": "(3, 4)"}, {"x": "3", "y": "4", "coords": "(3, 4)", "barycentric": "undefined", "trilinear": "undefined"}),
    ({"triangle": T, "which": "orthocenter"},
     {"x": "0", "y": "2", "coords": "(0,2)", "barycentric": "0.5,0.333333,0.166667", "trilinear": "2,1.414214,0.894427"}),
    ({"foot-of": "(0,4)", "onto": "(-2,0), (4,0)"},
     {"x": "0", "y": "0", "coords": "(0,0)", "barycentric": "undefined", "trilinear": "undefined"}),
]


def _ring_case(rng):
    return rng.randint(-3, 3), rng.randint(-3, 3), rng.randint(2, 6)


def _conic_case(rng):
    """Một elip hoặc hyperbol với một đường tròn hay parabol, bỏ các ca gần tiếp xúc."""
    while True:
        a, b, x, y = rng.randint(1, 9), rng.choice([1, 2, 4, 9, -1, -3]), rng.randint(-3, 3), rng.randint(-3, 3)
        m = (a, 0, b, -2 * a * x, -2 * b * y, a * x * x + b * y * y - rng.randint(5, 40))
        o, p, r = _ring_case(rng)
        n = rng.choice([(1, 0, 1, -2 * o, -2 * p, o * o + p * p - r * r), (1, 0, 0, -2 * o, -r, o * o - p)])
        found = cq.common(m, n)
        slope = [abs(g.cross(*(complex((cq.at(q, z + 1e-4) - cq.at(q, z - 1e-4)), (cq.at(q, z + 1e-4j) - cq.at(q, z - 1e-4j))) * 5e3
                               for q in (m, n)))) for z in found]
        if len(found) % 2 == 0 and all(s > 0.5 and abs(z) < 50 for s, z in zip(slope, found)):
            return conics(m, n, index=str(rng.randint(1, max(1, len(found)))))


def _case(kind, rng):
    seed = str(rng.randint(0, 10 ** 6))
    if kind == 26:
        return similar(_ring_case(rng), _ring_case(rng), "limit-of", index=rng.choice(["1", "2"]))
    if kind == 27:
        return _conic_case(rng)
    if kind == 0:
        return {"coords": g.spot(rng, 9), "triangle": g.spots(rng, 3)}
    if kind == 1:
        return {"radius": str(rng.randint(1, 6)), "angle": str(15 * rng.randint(-12, 12)), "center": g.spot(rng)}
    if kind == 2:
        return {"midpoint-of": g.spots(rng, 2)}
    if kind == 3:
        n = rng.randint(2, 5)
        return {"centroid-of": g.spots(rng, n), "weights": ", ".join(str(rng.randint(1, 5)) for _ in range(n))}
    if kind == 4:
        return {"divides": g.spots(rng, 2), "ratio": rng.choice(["2", "-1/2", "3", "-2", "1/4", "0"])}
    if kind == 5:
        return {"parallelogram-of": g.spots(rng, 3)}
    if kind == 6:
        return {"foot-of": g.spot(rng), "onto": g.spots(rng, 2)}
    if kind in (7, 8, 9):
        return {"triangle": g.spots(rng, 3, 9), "which": rng.choice(WHICH)}
    if kind == 10:
        return meet([g.spots(rng, 2), g.spots(rng, 2)], within=rng.choice(["line", "ray", "segment"]))
    if kind == 11:
        more = rng.choice([{"index": "2"}, {"nearest-to": g.spot(rng)}, {"farthest-from": g.spot(rng)}, {"within": "ray"}])
        return meet([g.spots(rng, 2)], [_ring_case(rng)], **more)
    if kind == 12:
        return meet([], [_ring_case(rng), _ring_case(rng)])
    if kind == 13:
        return on("on", _ring_case(rng), position=str(15 * rng.randint(-24, 24)))
    if kind == 14:
        return {"on": g.spots(rng, 2), "position": rng.choice(["1/3", "-2", "0.75", "0"])}
    if kind == 15:
        return {"weights": ", ".join(str(rng.randint(-3, 6)) for _ in range(3)), "triangle": g.spots(rng, 3),
                "system": rng.choice(["barycentric", "trilinear"])}
    if kind in (16, 17):
        return {"conjugate-of": g.spot(rng), "triangle": g.spots(rng, 3), "conjugate": rng.choice(list(t.CONJUGATES))}
    if kind == 18:
        return {"triangle": g.spots(rng, 3), "which": "terquem", "at": g.spot(rng)}
    if kind == 19:
        return {"triangle": g.spots(rng, 3), "which": "orthopole", "line": g.spots(rng, 2)}
    if kind == 20:
        return on("circle", _ring_case(rng), **{"pole-of": g.spots(rng, 2)})
    if kind == 21:
        return similar(_ring_case(rng), _ring_case(rng), side=rng.choice(["internal", "external"]))
    if kind == 22:
        a, u, m = complex(*(rng.randint(-4, 4) for _ in range(2))), complex(rng.randint(1, 3), rng.randint(-3, 3)), rng.randint(-4, 6)
        return {"harmonic-of": ", ".join(g.pair(z) for z in (a, a + 4 * u, a + m * u))}
    if kind == 23:
        return {"random-box": "-2, 5, 1, 4", "seed": seed}
    if kind == 24:
        return rng.choice([on("random-in", _ring_case(rng), seed=seed), {"random-in": g.spots(rng, 3), "seed": seed}])
    return rng.choice([on("random-on", _ring_case(rng), seed=seed, domain="0, 90"),
                       {"random-on": g.spots(rng, 2), "seed": seed}])


def cases(rng, count):
    out = list(EDGE)
    for n in range(max(count - len(out), 190)):
        out.append(_case(n % 28, rng))
    return out


if __name__ == "__main__":
    cli(sys.modules[__name__])
