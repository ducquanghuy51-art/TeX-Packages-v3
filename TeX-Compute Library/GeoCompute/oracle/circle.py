"""Oracle của Circle (fastgeo). Viết từ định nghĩa toán, không từ mã TeX (luật T11)."""
import itertools
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import _geo as g  # noqa: E402
import _tri as t  # noqa: E402
from _geo import Fail, cli, fmt, keys, num, pair, point  # noqa: E402,F401

OBJECT = "Circle"
COMMAND = "GeoSolveCircle"
FIELDS = ["center", "radius", "area", "circumference", "eq", "contacts"]
WHICH = ["circumcircle", "incircle", "nine-point", "excircle-a", "excircle-b", "excircle-c", "mixtilinear-a", "mixtilinear-b",
         "mixtilinear-c", "ex-mixtilinear-a", "ex-mixtilinear-b", "ex-mixtilinear-c", "spieker", "brocard", "taylor",
         "apollonius-a", "apollonius-b", "apollonius-c"]


def _of_triangle(k):
    ps = a, b, c = g.triangle(k["triangle"])
    which = k["which"]
    o = g.circumcenter(*ps)
    if (which in ("hagge", "terquem")) != ("at" in k):
        raise Fail("missing-key")
    if which == "circumcircle":
        return o, abs(a - o), []
    if which == "nine-point":
        z = g.center("nine-point", *ps)
        return z, abs((a + b) / 2 - z), []
    if which == "incircle" or which.startswith("excircle"):
        z = g.center("incenter" if which == "incircle" else "excenter-" + which[-1], *ps)
        feet = [g.foot(z, q, r) for _, q, r in t.turns(ps)]
        return z, abs(z - feet[0]), feet
    if which == "spieker":
        z = g.center("incenter", *t.middles(ps))
        return z, abs(z - g.foot(z, *t.middles(ps)[:2])), []
    if which == "brocard":  # đường kính nối tâm ngoại tiếp và điểm Lemoine
        k = g.center("symmedian", *ps)
        return (o + k) / 2, abs(o - k) / 2, []
    if which == "taylor":
        z, six = t.taylor(ps)
        return z, abs(z - six[0]), []
    if which in ("hagge", "terquem"):
        return _by_point(which, ps, o, point(k["at"]))
    n = "abc".index(which[-1])
    at, q, r = t.turns(ps)[n]
    if which.startswith("apollonius"):
        z = t.apollonius(ps)[n]
        if z is None:
            raise Fail("no-solution")
        return z, abs(z - at), []
    # Hai tiếp điểm trên hai cạnh và tâm nội (bàng) tiếp thẳng hàng, đường ấy vuông góc với phân giác.
    i = g.center("excenter-" + which[-1] if which.startswith("ex-") else "incenter", *ps)
    touch = g.cut(i, i + 1j * (i - at), at, q)
    z = g.cut(at, i, touch, touch + 1j * (q - at))
    return z, abs(z - touch), []


def _by_point(which, ps, o, p):
    if which == "terquem":
        feet = [t.trace(p, *x) for x in t.turns(ps)]
        if None in feet:
            raise Fail("bad-input")
    else:  # giao thứ hai với đường tròn ngoại tiếp, rồi đối xứng qua cạnh
        if min(abs(p - z) for z in ps) < 1e-9:
            raise Fail("bad-input")
        feet = [t.mirror(t.mirror(at, o, g.foot(o, at, p)) if abs(g.foot(o, at, p) - o) > 1e-9 else 2 * o - at, q, r)
                for at, q, r in t.turns(ps)]
    if abs(g.cross(feet[1] - feet[0], feet[2] - feet[0])) < 1e-7:
        raise Fail("no-solution")
    z = g.circumcenter(*feet)
    return z, abs(z - feet[0]), []


def _touching(k):
    """Bài toán Apollonius: coi bán kính (hoặc một tọa độ) là ẩn cuối, khử hai ẩn kia rồi giải phương trình bậc hai."""
    items = k["_items"]
    contact = k.get("contact")
    signs = {"external": [1], "soddy-inner": [1], "internal": [-1], "soddy-outer": [-1]}.get(contact, [1, -1])
    found = []
    choices = [[1, -1] if i[0] == "L" else signs if i[0] == "C" else [1] for i in items]
    for pick in itertools.product(*choices):
        found += _solve([(kind, *rest, s) for (kind, *rest), s in zip(items, pick)])
    if contact == "soddy-inner":
        found.sort(key=lambda c: c[2])
    elif contact == "soddy-outer":
        found.sort(key=lambda c: -c[2])
    else:
        found.sort(key=lambda c: tuple(round(v, 7) for v in c))
    index = int(k.get("index", 1))
    if index > len(found):
        raise Fail("no-solution")
    x, y, r = found[index - 1]
    z = complex(x, y)
    return z, r, [_contact(z, r, i) for i in items[: k["_touched"]]]


def _solve(rows):
    linear, quad = [], []
    for kind, a, b, c, s in rows:
        if kind == "L":
            linear.append((a, b, -s, -c))
        elif kind == "R":
            linear.append((0, 0, 1, c))
        else:
            quad.append((a, b, s * c))
    for a, b, c in quad[1:]:
        p, q, r = quad[0]
        linear.append((2 * (p - a), 2 * (q - b), 2 * (r - c), p * p + q * q - r * r - a * a - b * b + c * c))
    (a, b), free = _minor(linear[:2])
    if a is None:
        return []
    line = lambda v: [a[i] + v * b[i] for i in range(3)]
    if not quad:
        p, q, r, m = linear[2]
        den = p * b[0] + q * b[1] + r * b[2]
        roots = [] if abs(den) < 1e-9 else [(m - p * a[0] - q * a[1] - r * a[2]) / den]
    else:
        p, q, r = quad[0]
        gap = (a[0] - p, a[1] - q, a[2] + r)
        u = b[0] ** 2 + b[1] ** 2 - b[2] ** 2
        v = 2 * (gap[0] * b[0] + gap[1] * b[1] - gap[2] * b[2])
        w = gap[0] ** 2 + gap[1] ** 2 - gap[2] ** 2
        if abs(u) < 1e-10:
            roots = [] if abs(v) < 1e-10 else [-w / v]
        else:
            d = v * v - 4 * u * w
            small = 1e-9 * (v * v + abs(w)) + 1e-12
            roots = [-v / 2 / u] if abs(d) < small else [] if d < 0 else [(-v + s * math.sqrt(d)) / 2 / u for s in (1, -1)]
    return [tuple(c) for c in map(line, roots) if c[2] > 1e-7]


def _minor(rows):
    """Nghiệm của hai phương trình ba ẩn, dạng gốc + tham số * hướng."""
    (p, q) = rows
    size, free = max((abs(p[i] * q[j] - p[j] * q[i]), 3 - i - j) for i, j in ((0, 1), (0, 2), (1, 2)))
    if size < 1e-9:
        return (None, None), None
    i, j = [n for n in range(3) if n != free]
    det = p[i] * q[j] - p[j] * q[i]
    base, way = [0.0] * 3, [0.0] * 3
    base[i], base[j] = (p[3] * q[j] - p[j] * q[3]) / det, (p[i] * q[3] - p[3] * q[i]) / det
    way[i], way[j] = -(p[free] * q[j] - p[j] * q[free]) / det, -(p[i] * q[free] - p[free] * q[i]) / det
    way[free] = 1.0
    return (base, way), free


def _contact(z, r, item):
    kind, a, b, c = item
    if kind == "L":
        return g.foot(z, *item_line(a, b, c))
    o = complex(a, b)
    if kind == "P":
        return o
    ends = [z + r * (o - z) / abs(o - z), z - r * (o - z) / abs(o - z)]
    return min(ends, key=lambda e: abs(abs(e - o) - c))


def item_line(a, b, c):
    p = -c * complex(a, b)
    return p, p + 1j * complex(a, b)


def _given(k):
    if "tangent-to" in k and "center" not in k:
        return _touching(k)
    if "tangent-to" in k:
        z = point(k["center"])
        f = g.foot(z, *g.line(k["tangent-to"]))
        return z, abs(z - f), [f]
    if "center" in k:
        z = point(k["center"])
        return z, num(k["radius"]) if "radius" in k else abs(point(k["through"]) - z), []
    if "points" in k:
        ps = g.triangle(k["points"])
        return g.circumcenter(*ps), abs(ps[0] - g.circumcenter(*ps)), []
    if "diameter" in k:
        p, q = g.line(k["diameter"])
        return (p + q) / 2, abs(p - q) / 2, []
    if "_circle" in k:
        x, y, r2 = k["_circle"]
        return complex(x, y), math.sqrt(r2), []
    if "divides" in k:  # hai điểm chia trong và chia ngoài là hai đầu đường kính
        p, q = g.line(k["divides"])
        m = num(k["ratio"])
        if m <= 0 or m == 1:
            raise Fail("bad-input")
        u, v = (p + m * q) / (1 + m), (p - m * q) / (1 - m)
        return (u + v) / 2, abs(u - v) / 2, []
    if "coaxial-with" in k:
        return *_coaxial(k), []
    if "orthogonal-to" in k:
        return *_orthogonal(k), []
    return _of_triangle(k)


def _coaxial(k):
    """Một điểm của trục đẳng phương có cùng phương tích với mọi đường tròn của chùm."""
    (_, a, b, r), (_, c, d, s) = k["_items"]
    o, i, m = complex(a, b), complex(c, d), num(k["position"])
    if o == i:  # cùng tâm: bình phương bán kính trộn theo trọng số
        z, square = o, (1 - m) * r * r + m * s * s
    else:
        h = o + (i - o) * (abs(i - o) ** 2 + r * r - s * s) / (2 * abs(i - o) ** 2)
        z = (1 - m) * o + m * i
        square = abs(z - h) ** 2 - (abs(o - h) ** 2 - r * r)
    if square <= 1e-12:
        raise Fail("no-solution")
    return z, math.sqrt(square)


def _orthogonal(k):
    items = [(complex(a, b), c) for _, a, b, c in k["_items"]]
    axes = []
    for (o, r), (i, s) in ((items[0], items[1]), (items[0], items[2])):
        if o == i:
            raise Fail("no-solution")
        h = o + (i - o) * (abs(i - o) ** 2 + r * r - s * s) / (2 * abs(i - o) ** 2)
        axes += [h, h + 1j * (i - o)]
    z = g.cut(*axes)
    square = -1 if z is None else abs(z - items[0][0]) ** 2 - items[0][1] ** 2
    if square <= 1e-12:
        raise Fail("no-solution")
    return z, math.sqrt(square)


def solve(**k):
    z, r, feet = _given(k)
    if r <= 1e-9:
        raise Fail("no-solution")
    return {
        "center": pair(z), "radius": fmt(r), "area": fmt(math.pi * r * r), "circumference": fmt(2 * math.pi * r),
        "eq": k["eq"] if "eq" in k else g.circle_text(z, r), "contacts": ",".join(map(pair, feet)) or "undefined",
    }


def keys(inputs):  # noqa: F811
    return g.keys({k: v for k, v in inputs.items() if not k.startswith("_")})


def general(x, y, r2):
    """Phương trình khai triển x^2 + y^2 - 2ax - 2by + c = 0."""
    term = lambda v, name: f" {'-' if v < 0 else '+'} {abs(v)}{name}"
    return {"eq": f"x^2 + y^2{term(-2 * x, 'x')}{term(-2 * y, 'y')}{term(x * x + y * y - r2, '')} = 0", "_circle": (x, y, r2)}


def ring(c):
    return f"(x - ({c[0]}))^2 + (y - ({c[1]}))^2 = {c[2] ** 2}"


def build(key, lines=(), circles=(), through="", **more):
    """Khóa nhận nhiều đối tượng, kèm danh sách số để tính."""
    text, items = [], []
    for p in lines:
        a, b = g.line(p)
        way = 1j * (b - a) / abs(b - a)
        text.append(f"{{{p}}}")
        items.append(("L", way.real, way.imag, -g.dot(way, a)))
    for c in circles:
        text.append(f"{{{ring(c)}}}")
        items.append(("C", *c))
    out = {key: ", ".join(text), "_touched": len(items), **more}
    for z in g.points(through):
        items.append(("P", z.real, z.imag, 0))
    if through:
        out["through"] = through
    if "radius" in more:
        items.append(("R", 0, 0, num(more["radius"])))
    return {**out, "_items": items}


OX, OY = "(0,0), (1,0)", "(0,0), (0,1)"
T = "(0,4), (-2,0), (4,0)"
EDGE = [
    {"center": "(0, 0)", "radius": "5"}, {"center": "(3, 4)", "radius": "5"},
    {"points": "(0,0), (4,0), (0,2)"}, {"diameter": "(-1,2), (3,-1)"},
    {"center": "(1, 1)", "through": "(4,5)"}, {"points": "(0,0), (1,1), (2,2)"},
    {"center": "(1, 1)", "through": "(1,1)"}, {"center": "(1, 1)", "radius": "0"}, {"diameter": "(1,1), (1,1)"},
    general(1, -2, 9), general(0, 3, 7),
    {"center": "(1, 1)", "tangent-to": "(4,5), (4,0)"}, {"center": "(4, 1)", "tangent-to": "(4,5), (4,0)"},
    *(build("tangent-to", [OX, OY, "(4,0), (0,3)"], index=str(n)) for n in range(1, 6)),
    build("tangent-to", [OX, OY], radius="2", index="3"), build("tangent-to", [OX], through="(1,1), (3,1)"),
    build("tangent-to", [OX], through="(1,1), (3,4)", index="2"), build("tangent-to", [], [(0, 0, 5)], through="(8,0), (0,8)"),
    build("tangent-to", [], [(0, 0, 1), (3, 0, 2), (0, 4, 3)], contact="soddy-inner"),
    build("tangent-to", [], [(0, 0, 1), (3, 0, 2), (0, 4, 3)], contact="soddy-outer"),
    build("tangent-to", [], [(0, 0, 5), (10, 0, 2)], radius="4", contact="external"),
    build("tangent-to", [], [(0, 0, 5), (10, 0, 2)], radius="1", contact="external"),
    build("coaxial-with", [], [(0, 0, 5), (10, 0, 2)], position="2"), build("coaxial-with", [], [(0, 0, 5), (10, 0, 2)], position="0.4"),
    build("orthogonal-to", [], [(0, 0, 5), (10, 0, 2), (0, 9, 1)]), build("orthogonal-to", [], [(0, 0, 5), (10, 0, 2)], through="(5,9)"),
    build("orthogonal-to", [], [(0, 0, 5), (10, 0, 2), (20, 0, 1)]),
    {"divides": "(0,0), (6,0)", "ratio": "2"}, {"divides": "(0,0), (6,0)", "ratio": "1"},
    *({"triangle": tri, "which": w} for tri in (T, "(0,0), (3,0), (0,4)") for w in WHICH),
    {"triangle": T, "which": "hagge", "at": "(1,1)"}, {"triangle": T, "which": "terquem", "at": "(1,1)"},
]
EXAMPLES = [
    ({"center": "(0, 0)", "radius": "5"}, {"center": "(0,0)", "radius": "5", "area": "78.539816",
                                           "circumference": "31.415927", "eq": "x^2 + y^2 = 25",
                                           "contacts": "undefined"}),
    ({"triangle": "(0,4), (-2,0), (4,0)", "which": "circumcircle"}, {
        "center": "(1,1)", "radius": "3.162278", "area": "31.415927", "circumference": "19.869177",
        "eq": "(x - 1)^2 + (y - 1)^2 = 10", "contacts": "undefined"}),
]


def _pair(rng):
    """Hai điểm phân biệt."""
    x, y, u, v = rng.randint(-6, 6), rng.randint(-6, 6), rng.randint(1, 5), rng.randint(-5, 5)
    return f"({x},{y}), ({x + u},{y + v})"


def _more(kind, rng):
    circles = [(rng.randint(-6, 6), rng.randint(-6, 6), rng.randint(1, 4)) for _ in range(3)]
    if kind == 8:
        return {"triangle": g.spots(rng, 3), "which": rng.choice(["hagge", "terquem"]), "at": g.spot(rng)}
    if kind == 9:
        return build("tangent-to", [_pair(rng) for _ in range(3)], index=str(rng.randint(1, 4)))
    if kind == 10:
        return build("tangent-to", [], circles, index=str(rng.randint(1, 3)))
    if kind == 11:
        return rng.choice([
            build("tangent-to", [_pair(rng)], circles[:1], through=g.spot(rng)),
            build("tangent-to", [], circles[:2], radius=str(rng.randint(1, 8)), index=str(rng.randint(1, 3)))])
    if kind == 12:
        return build("coaxial-with", [], circles[:2], position=rng.choice(["-1", "1/2", "2", "3"]))
    return rng.choice([build("orthogonal-to", [], circles), build("orthogonal-to", [], circles[:1], through=g.spots(rng, 2)),
                       {"divides": g.spots(rng, 2), "ratio": rng.choice(["2", "1/3", "3/2"])}])


def cases(rng, count):
    out = list(EDGE)
    for n in range(max(count - len(out), 140)):
        kind = n % 14
        if kind == 0:
            out.append({"points": g.spots(rng, 3)})
        elif kind == 1:
            out.append({"center": g.spot(rng), "radius": str(rng.randint(1, 10))})
        elif kind == 2:
            out.append({"center": g.spot(rng), "through": g.spot(rng)})
        elif kind == 3:
            out.append({"diameter": g.spots(rng, 2)})
        elif kind == 4:
            out.append(general(rng.randint(-5, 5), rng.randint(-5, 5), rng.randint(1, 30)))
        elif kind in (5, 6, 7):
            out.append({"triangle": g.spots(rng, 3), "which": rng.choice(WHICH)})
        else:
            out.append(_more(kind, rng))
    return out


if __name__ == "__main__":
    cli(sys.modules[__name__])
