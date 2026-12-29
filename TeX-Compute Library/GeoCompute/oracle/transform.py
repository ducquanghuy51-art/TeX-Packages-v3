"""Oracle của Transform (fastgeo). Viết từ định nghĩa toán, không từ mã TeX (luật T11)."""
import cmath
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import _geo as g  # noqa: E402
from _geo import Fail, cli, fmt, keys, num, pair, point  # noqa: E402,F401

OBJECT = "Transform"
COMMAND = "GeoSolveTransform"
FIELDS = ["image", "matrix", "center", "angle", "ratio"]
KINDS = ["translation", "rotation", "line-reflection", "point-reflection", "glide-reflection", "homothety", "spiral"]


def _map(k):
    """Phép biến hình là một hàm trên số phức."""
    kind = k["kind"]
    if kind == "translation":
        v = point(k["vector"])
        return lambda z: z + v
    if kind == "between":
        return _similar(g.points(k["from-object"]), g.points(k["to-object"]))
    if kind in ("line-reflection", "glide-reflection"):
        p, q = g.line(k["axis"])
        unit = (q - p) / abs(q - p)
        v = point(k["vector"]) if kind == "glide-reflection" else 0
        if v and abs(g.cross(unit, v)) > 1e-9:
            raise Fail("bad-input")
        return lambda z: p + unit * ((z - p) / unit).conjugate() + v
    if kind not in KINDS:
        raise Fail("bad-choice")
    c = point(k["center"])
    ratio = -1.0 if kind == "point-reflection" else num(k.get("ratio", "1"))
    if ratio == 0:
        raise Fail("bad-input")
    turn = ratio * cmath.rect(1, math.radians(num(k.get("angle", "0"))))
    return lambda z: c + turn * (z - c)


def _similar(source, goal):
    """z -> uz + v giữ hướng, hoặc z -> u.conj(z) + v đảo hướng."""
    if len(source) != len(goal) or len(source) not in (1, 2, 3) or len(set(source)) != len(source) or len(set(goal)) != len(goal):
        raise Fail("bad-input")
    if len(source) == 1:
        return lambda z: z + goal[0] - source[0]
    for turn in (lambda z: z, lambda z: z.conjugate()):
        u = (goal[1] - goal[0]) / turn(source[1] - source[0])
        act = lambda z, u=u, turn=turn: goal[0] + u * turn(z - source[0])
        if all(abs(act(p) - q) < 1e-6 for p, q in zip(source, goal)):
            if len(source) == 3:
                g.triangle(", ".join(map(pair, source)))
            return act
    raise Fail("bad-input")


def _inverse(k):
    """Ảnh của ba điểm trên hình xác định đường tròn ảnh; điểm ở tâm đi ra vô cực."""
    a, b, r = k["_by"]
    o = complex(a, b)
    act = lambda z: None if abs(z - o) < 1e-9 else o + r * r / (z - o).conjugate()
    if "_circle" in k:
        x, y, s = k["_circle"]
        spots = [complex(x, y) + s * cmath.rect(1, w) for w in (0.3, 1.1, 2.0, 2.9, 3.8, 4.9)]
        through = abs(abs(complex(x, y) - o) - s) < 1e-9
    else:
        ps = g.points(k["object"])
        if len(ps) == 1:
            if ps[0] == o:
                raise Fail("no-solution")
            return pair(act(ps[0]))
        if len(ps) != 2:
            raise Fail("bad-input")
        p, q = g.line(k["object"])
        spots = [p + (q - p) * w for w in (-1.37, -0.41, 0.19, 0.83, 1.61, 2.7)]
        through = abs(g.cross(q - p, o - p)) < 1e-9
    images = [act(z) for z in spots if abs(z - o) > 1e-6]
    if through:
        return g.line_text(*g.coefficients(*images[:2]))
    z = g.circumcenter(*images[:3])
    return g.circle_text(z, abs(z - images[0]))


def _values(k, act):
    if "center" in k:
        middle = pair(point(k["center"]))
    else:  # điểm bất động: giải hệ của phần tuyến tính
        o, e, f = act(0j), act(1 + 0j) - act(0j), act(1j) - act(0j)
        det = (1 - e.real) * (1 - f.imag) - f.real * e.imag
        middle = "undefined" if abs(det) < 1e-9 else pair(complex(
            ((1 - f.imag) * o.real + f.real * o.imag) / det, (e.imag * o.real + (1 - e.real) * o.imag) / det))
    size = abs(act(1 + 0j) - act(0j))
    keeps = g.cross(act(1 + 0j) - act(0j), act(1j) - act(0j)) > 0
    turn = act(1 + 0j) - act(0j)
    turn = complex(turn.real, round(turn.imag, 12) + 0.0)
    return {"center": middle, "angle": fmt(math.degrees(cmath.phase(turn))) if keeps else "undefined", "ratio": fmt(size)}


def solve(**k):
    if k["kind"] == "inversion":
        return {"image": _inverse(k), "matrix": "undefined", "angle": "undefined", "ratio": "undefined",
                "center": pair(complex(*k["_by"][:2]))}
    act = _map(k)
    if k["kind"] == "between":
        k = {**k, "object": k["from-object"]}
    if "_circle" in k:
        x, y, r = k["_circle"]
        z = complex(x, y)
        image = g.circle_text(act(z), abs(act(z + r) - act(z)))
    else:
        ps = g.points(k["object"])
        if len(ps) == 2:
            image = g.line_text(*g.coefficients(*map(act, g.line(k["object"]))))
        elif len(ps) in (1, 3):
            image = ",".join(pair(act(z)) for z in (ps if len(ps) == 1 else g.triangle(k["object"])))
        else:
            raise Fail("bad-input")
    e1, e2 = act(1 + 0j) - act(0j), act(1j) - act(0j)  # ảnh của hai vectơ đơn vị là hai cột của ma trận
    return {"image": image, "matrix": ",".join(map(fmt, (e1.real, e2.real, e1.imag, e2.imag))), **_values(k, act)}


def keys(inputs):  # noqa: F811
    return g.keys({k: v for k, v in inputs.items() if not k.startswith("_")})


def circle(x, y, r):
    return {"object": f"(x - ({x}))^2 + (y - ({y}))^2 = {r * r}", "_circle": (x, y, r)}


def invert(by, **more):
    x, y, r = by
    return {"kind": "inversion", "circle": f"(x - ({x}))^2 + (y - ({y}))^2 = {r * r}", "_by": by, **more}


EDGE = [
    invert((0, 0, 5), object="(1, 1)"), invert((0, 0, 5), object="(0, 0)"), invert((0, 0, 5), object="(0, 0), (1, 2)"),
    invert((0, 0, 5), object="(5, 0), (0, 5)"), invert((1, 2, 3), **circle(4, 2, 3)), invert((1, 2, 3), **circle(3, 3, 1)),
    invert((0, 0, 5), object="(0, 0), (1, 0), (0, 1)"),
    {"kind": "between", "from-object": "(0,0), (1,0)", "to-object": "(2,2), (2,4)"},
    {"kind": "between", "from-object": "(0,0), (3,0), (0,4)", "to-object": "(0,0), (-6,0), (0,8)"},
    {"kind": "between", "from-object": "(0,0), (3,0), (0,4)", "to-object": "(1,1), (1,7), (-7,1)"},
    {"kind": "between", "from-object": "(0,0), (3,0), (0,4)", "to-object": "(0,0), (5,0), (0,4)"},
    {"kind": "between", "from-object": "(1,1)", "to-object": "(3,4)"},
    {"kind": "translation", "object": "(1, 2)", "vector": "(2, 3)"},
    {"kind": "translation", "object": "(1/2, 2)", "vector": "(-2, 1/4)"},
    {"kind": "rotation", "object": "(3, 1)", "angle": "-60", "center": "(1, 1)"},
    {"kind": "homothety", "object": "(3, 1)", "ratio": "-1/2", "center": "(1, 5)"},
    {"kind": "homothety", "object": "(3, 1)", "ratio": "0", "center": "(1, 5)"},
    {"kind": "line-reflection", "object": "(3, 1)", "axis": "(1, 1), (1, 1)"},
    {"kind": "glide-reflection", "object": "(3, 1)", "axis": "(0, 0), (1, 1)", "vector": "(2, 2)"},
    {"kind": "glide-reflection", "object": "(3, 1)", "axis": "(0, 0), (1, 1)", "vector": "(2, 1)"},
    {"kind": "binomial", "object": "(3, 1)", "center": "(0, 0)"},
]
EXAMPLES = [
    ({"kind": "translation", "object": "(1, 2)", "vector": "(2, 3)"}, {"image": "(3,5)", "matrix": "1,0,0,1", "center": "undefined", "angle": "0", "ratio": "1"}),
    ({"kind": "rotation", "object": "(3, 1)", "angle": "90", "center": "(0, 0)"}, {"image": "(-1,3)", "matrix": "0,-1,1,0", "center": "(0,0)", "angle": "90", "ratio": "1"}),
    ({"kind": "line-reflection", "object": "(0, 4)", "axis": "(-2, 0), (4, 0)"}, {"image": "(0,-4)", "matrix": "1,0,0,-1", "center": "undefined", "angle": "undefined", "ratio": "1"}),
]


def _more(kind, rng):
    if kind == 7:
        what = rng.choice([circle(rng.randint(-4, 4), rng.randint(-4, 4), rng.randint(1, 5)),
                           {"object": g.spots(rng, rng.choice([1, 2]))}])
        return invert((rng.randint(-3, 3), rng.randint(-3, 3), rng.randint(1, 5)), **what)
    return {"kind": "between", "from-object": g.spots(rng, 2), "to-object": g.spots(rng, 2)}


def cases(rng, count):
    out = list(EDGE)
    while len(out) < count:
        if len(out) % 9 > 6:
            out.append(_more(len(out) % 9, rng))
            continue
        kind = KINDS[len(out) % 9]
        case = {"kind": kind}
        case |= circle(rng.randint(-4, 4), rng.randint(-4, 4), rng.randint(1, 5)) if rng.random() < 0.2 else {
            "object": g.spots(rng, rng.choice([1, 1, 2, 3]))}
        if kind == "translation":
            case["vector"] = g.spot(rng)
        elif kind.startswith(("line", "glide")):
            x, y, u, v = (rng.randint(-5, 5) for _ in range(4))
            case["axis"] = f"({x},{y}), ({x + u},{y + v})"
            if kind == "glide-reflection":
                case["vector"] = f"({2 * u},{2 * v})"
        else:
            case["center"] = g.spot(rng)
            if kind in ("rotation", "spiral"):
                case["angle"] = str(15 * rng.randint(-24, 24))
            if kind in ("homothety", "spiral"):
                case["ratio"] = rng.choice(["2", "-1/2", "3", "-2", "1/4"])
        out.append(case)
    return out


if __name__ == "__main__":
    cli(sys.modules[__name__])
