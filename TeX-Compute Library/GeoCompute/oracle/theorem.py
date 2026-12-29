"""Oracle của Theorem (fastgeo). Viết từ định nghĩa toán, không từ mã TeX (luật T11)."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import _geo as g  # noqa: E402
from _geo import Fail, cli, cross, cut, fmt, pair  # noqa: E402

OBJECT = "Theorem"
COMMAND = "GeoSolveTheorem"
FIELDS = ["line", "point", "circle", "radius", "points"]


def _through(p, q):
    """Phương trình đường thẳng qua hai điểm."""
    return g.line_text(*g.coefficients(p, q))


def _axis(found):
    if None in found:
        raise Fail("no-solution")
    p, q = max(((u, v) for u in found for v in found), key=lambda t: abs(t[0] - t[1]))
    if abs(p - q) < 1e-9 or any(abs(cross(q - p, z - p)) > 1e-6 * abs(q - p) * max(1, abs(q - p)) for z in found):
        raise Fail("no-solution")
    return {"line": _through(p, q), "points": ",".join(map(pair, found))}


def _hexagon(a, b, c, d, e, f):
    """Ba cặp cạnh đối của lục giác."""
    return _axis([cut(a, b, d, e), cut(b, c, e, f), cut(c, d, f, a)])


def _in_line(a, b, c):
    return a != c and a != b and b != c and abs(cross(b - a, c - a)) < 1e-9


def _desargues(k):
    (a, b, c), (d, e, f) = k["_sets"]
    if min(abs(cross(b - a, c - a)), abs(cross(e - d, f - d))) < 1e-9:
        raise Fail("bad-input")
    out = _axis([cut(b, c, e, f), cut(c, a, f, d), cut(a, b, d, e)])
    m = cut(a, d, b, e)
    return {**out, "point": pair(m) if m is not None else "undefined"}


def _newton(k):
    a, b, c, d = g.points(k["points"], 4)
    m, n = (a + c) / 2, (b + d) / 2
    if abs(m - n) < 1e-9:
        raise Fail("no-solution")
    e, f = cut(a, b, c, d), cut(b, c, d, a)
    third = [(e + f) / 2] if e is not None and f is not None else []
    return {"line": _through(m, n), "points": ",".join(map(pair, [m, n, *third]))}


def _circle(a, b, c):
    if abs(cross(b - a, c - a)) < 1e-9:
        raise Fail("no-solution")
    z = g.circumcenter(a, b, c)
    return z, abs(z - a)


def _miquel(k):
    lines = k["_sets"]
    at = {}
    for i in range(4):
        for j in range(i + 1, 4):
            at[i, j] = cut(*lines[i], *lines[j])
            if at[i, j] is None:
                raise Fail("no-solution")
    rings = [_circle(at[i, j], at[i, k], at[j, k]) for i, j, k in ((0, 1, 2), (0, 1, 3), (0, 2, 3), (1, 2, 3))]
    centers = [z for z, _ in rings]
    # điểm cách đều đúng bán kính với cả bốn tâm
    found = [p for p in g.meet_circles(*rings[0], *rings[1]) if all(abs(abs(p - z) - r) < 1e-6 for z, r in rings)]
    z, r = _circle(*centers[:3])
    return {"point": pair(found[0]), "circle": g.circle_text(z, r), "radius": fmt(r), "points": ",".join(map(pair, centers))}


def _monge(k):
    rings = k["_sets"]
    out = []
    for (z, r), (w, s) in ((rings[1], rings[2]), (rings[2], rings[0]), (rings[0], rings[1])):
        if r == s:
            raise Fail("no-solution")
        out.append((r * w - s * z) / (r - s))
    return _axis(out)


def _poncelet(k):
    ps = g.points(k["points"], 4)
    rings = []
    for i in (3, 2, 1, 0):
        a, b, c = ps[:i] + ps[i + 1:]
        _circle(a, b, c)
        rings.append(_circle((a + b) / 2, (b + c) / 2, (c + a) / 2))
    if abs(rings[0][0] - rings[1][0]) < 1e-7:
        raise Fail("no-solution")
    found = [p for p in g.meet_circles(*rings[0], *rings[1]) if all(abs(abs(p - z) - r) < 1e-6 for z, r in rings)]
    return {"point": pair(found[0]), "points": ",".join(pair(z) for z, _ in rings)}


def _butterfly(k):
    z, r = k["_ring"]
    m = g.point(k["midpoint"])
    if not 1e-9 < abs(m - z) < r - 1e-9:
        raise Fail("bad-input")
    chord = (m, m + 1j * (m - z))
    ends = []
    for a, b in k["_sets"]:
        if a == b or abs(cross(b - a, m - a)) > 1e-9 or abs(g.dot(b - a, m - z)) < 1e-9:
            raise Fail("bad-input")
        ends.append(sorted(g.cut_circle(a, b, z, r), key=lambda p: -g.dot(p - z, m - z)))
    (a, b), (c, d) = ends
    if abs(a - c) < 1e-9:
        raise Fail("bad-input")
    return {"line": _through(*chord), "point": pair(m), "circle": g.circle_text(z, r), "radius": fmt(r),
            "points": ",".join([pair(cut(a, d, *chord)), pair(cut(c, b, *chord))])}


def _pappus(k):
    a, b, c, d, e, f = g.points(k["points"], 6)
    if not _in_line(a, b, c) or not _in_line(d, e, f):
        raise Fail("bad-input")
    return _hexagon(a, e, c, d, b, f)


BY_KIND = {"desargues": _desargues, "pappus": _pappus, "pascal": lambda k: _hexagon(*g.points(k["points"], 6)), "newton": _newton,
           "miquel": _miquel, "monge": _monge, "poncelet": _poncelet, "butterfly": _butterfly}


def solve(**k):
    return {**dict.fromkeys(FIELDS, "undefined"), **BY_KIND[k["kind"]](k)}


def keys(inputs):  # noqa: F811
    return g.keys({k: v for k, v in inputs.items() if not k.startswith("_")})


def spots(*ps):
    return ", ".join(f"({fmt(p[0])}, {fmt(p[1])})" for p in ps)


def of(kind, *sets, key="objects", **more):
    """Bộ đối tượng: danh sách điểm, hoặc (x, y, r) của đường tròn."""
    texts, values = [], []
    for s in sets:
        if isinstance(s[0], tuple):
            texts.append("{" + spots(*s) + "}")
            values.append(tuple(complex(*p) for p in s))
        else:
            texts.append(f"(x - ({s[0]}))^2 + (y - ({s[1]}))^2 = {s[2] ** 2}")
            values.append((complex(s[0], s[1]), s[2]))
    return {"kind": kind, key: ", ".join(texts), "_sets": values, **more}


def ring(x, y, r):
    return {"circle": f"(x - ({x}))^2 + (y - ({y}))^2 = {r * r}", "_ring": (complex(x, y), r)}


def wings(circle, m, *dirs):
    return of("butterfly", *[(m, (m[0] + u, m[1] + v)) for u, v in dirs], key="lines", midpoint=spots(m), **ring(*circle))


def perspective(o, tri, ks):
    return of("desargues", tri, tuple((o[0] + t * (x - o[0]), o[1] + t * (y - o[1])) for (x, y), t in zip(tri, ks)))


TRI = ((0, 0), (4, 0), (1, 3))
FOUR = (((0, 0), (1, 0)), ((0, 0), (1, 2)), ((4, 0), (3, 2)), ((0, 1), (5, 2)))
EDGE = [
    perspective((-2, -1), TRI, (2, 3, 1.5)), of("desargues", TRI, ((2, 1), (6, 1), (4, 6))), of("desargues", TRI, ((5, 1), (7, 2), (6, 6))),
    of("desargues", TRI, ((2, 1), (6, 1), (3, 4))),
    {"kind": "pappus", "points": spots((0, 0), (2, 0), (5, 0), (0, 3), (1, 4), (4, 7))}, {"kind": "pappus", "points": spots((0, 0), (2, 0), (5, 1), (0, 3), (1, 4), (4, 7))},
    {"kind": "pascal", "points": spots((5, 0), (3, 4), (-3, 4), (-5, 0), (0, -5), (4, -3))}, {"kind": "pascal", "points": spots((5, 0), (3, 4), (-3, 4), (-5, 0), (0, -5), (4, -2))},
    {"kind": "newton", "points": spots((0, 0), (4, 0), (3, 2), (1, 3))}, {"kind": "newton", "points": spots((0, 0), (4, 0), (3, 2), (1, 2))},
    {"kind": "newton", "points": spots((0, 0), (4, 0), (5, 2), (1, 2))},
    of("miquel", *FOUR), of("miquel", *FOUR[:3], ((0, 1), (5, 1))),
    of("monge", (0, 0, 1), (5, 0, 2), (2, 5, 3)), of("monge", (0, 0, 1), (5, 0, 2), (2, 5, 2)),
    {"kind": "poncelet", "points": spots((0, 0), (4, 0), (1, 3), (5, 4))}, {"kind": "poncelet", "points": spots((3, 4), (4, 3), (-5, 0), (0, 5))}, {"kind": "poncelet", "points": spots((0, 0), (4, 0), (8, 0), (5, 4))},
    wings((0, 0, 5), (0, 3), (1, 1), (2, -1)), wings((1, -1, 4), (2, 1), (1, 0), (0, 1)), wings((0, 0, 5), (0, 0), (1, 1), (2, -1)),
    wings((0, 0, 5), (0, 3), (1, 0), (2, -1)), wings((0, 0, 5), (0, 3), (1, 1), (2, 2)),
    {"kind": "newton", "points": spots((0, 0), (4, 0), (3, 2))},
]
EXAMPLES = [({"kind": "newton", "points": "(0, 0), (4, 0), (3, 2), (1, 3)"}, {
    "line": "2x - 4y + 1 = 0", "point": "undefined", "circle": "undefined", "radius": "undefined", "points": "(1.5,1),(2.5,1.5),(4.3,2.4)"}),
    (wings((0, 0, 5), (0, 3), (1, 1), (-1, 1)), {"line": "y - 3 = 0", "point": "(0,3)", "circle": "x^2 + y^2 = 25", "points": "(2.49878,3),(-2.49878,3)", "radius": "5"})]


def _some(kind, rng):
    p = lambda: (rng.randint(-6, 6), rng.randint(-6, 6))  # noqa: E731
    if kind == "desargues":
        t = (p(), p(), p())
        while abs(cross(complex(*t[1]) - complex(*t[0]), complex(*t[2]) - complex(*t[0]))) < 1:
            t = (p(), p(), p())
        return perspective((9, rng.randint(-5, 5)), t, rng.sample((0.5, 1.5, 2, 2.5, 3), 3))
    if kind == "pappus":
        xs, ys = rng.sample(range(-6, 7), 3), rng.sample(range(-6, 7), 3)
        k = rng.randint(-2, 2)
        return {"kind": kind, "points": spots(*[(x, 0) for x in xs], *[(y, 4 + k * y) for y in ys])}
    if kind == "pascal":
        ring25 = [(5, 0), (4, 3), (3, 4), (0, 5), (-3, 4), (-4, 3), (-5, 0), (-4, -3), (-3, -4), (0, -5), (3, -4), (4, -3)]
        return {"kind": kind, "points": spots(*rng.sample(ring25, 6))}
    if kind == "miquel":
        return of(kind, *[((rng.randint(-6, -1), rng.randint(-6, 6)), (rng.randint(1, 6), rng.randint(-6, 6))) for _ in range(4)])
    if kind == "monge":
        return of(kind, *[(*p(), r) for r in (rng.randint(1, 2), rng.randint(3, 4), rng.randint(5, 6))])
    if kind == "butterfly":
        return wings((0, 0, 7), rng.choice([(1, 2), (-3, 1), (0, 4), (2, -2)]), *rng.sample([(1, 0), (0, 1), (1, 3), (3, -1), (2, 5)], 2))
    return {"kind": kind, "points": spots(*[p() for _ in range(4)])}


def cases(rng, count):
    out = list(EDGE)
    kinds = list(BY_KIND)
    while len(out) < count:
        out.append(_some(kinds[len(out) % len(kinds)], rng))
    return out


if __name__ == "__main__":
    cli(sys.modules[__name__])
