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
FIELDS = ["image", "matrix"]
KINDS = ["translation", "rotation", "line-reflection", "point-reflection", "glide-reflection", "homothety", "spiral"]


def _map(k):
    """Phép biến hình là một hàm trên số phức."""
    kind = k["kind"]
    if kind == "translation":
        v = point(k["vector"])
        return lambda z: z + v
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


def solve(**k):
    act = _map(k)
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
    return {"image": image, "matrix": ",".join(map(fmt, (e1.real, e2.real, e1.imag, e2.imag)))}


def keys(inputs):  # noqa: F811
    return g.keys({k: v for k, v in inputs.items() if not k.startswith("_")})


def circle(x, y, r):
    return {"object": f"(x - ({x}))^2 + (y - ({y}))^2 = {r * r}", "_circle": (x, y, r)}


EDGE = [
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
    ({"kind": "translation", "object": "(1, 2)", "vector": "(2, 3)"}, {"image": "(3,5)", "matrix": "1,0,0,1"}),
    ({"kind": "rotation", "object": "(3, 1)", "angle": "90", "center": "(0, 0)"}, {"image": "(-1,3)", "matrix": "0,-1,1,0"}),
    ({"kind": "line-reflection", "object": "(0, 4)", "axis": "(-2, 0), (4, 0)"}, {"image": "(0,-4)", "matrix": "1,0,0,-1"}),
]


def cases(rng, count):
    out = list(EDGE)
    while len(out) < count:
        kind = KINDS[len(out) % 7]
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
