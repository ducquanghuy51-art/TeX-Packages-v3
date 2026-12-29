"""Oracle của Circle (fastgeo). Viết từ định nghĩa toán, không từ mã TeX (luật T11)."""
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import _geo as g  # noqa: E402
from _geo import Fail, cli, fmt, keys, num, pair, point  # noqa: E402,F401

OBJECT = "Circle"
COMMAND = "GeoSolveCircle"
FIELDS = ["center", "radius", "area", "circumference", "power", "eq"]
WHICH = ["circumcircle", "incircle", "nine-point", "excircle-a", "excircle-b", "excircle-c"]


def solve(**k):
    if "center" in k:
        z = point(k["center"])
        r = num(k["radius"]) if "radius" in k else abs(point(k["through"]) - z)
    elif "points" in k:
        ps = g.triangle(k["points"])
        z = g.circumcenter(*ps)
        r = abs(ps[0] - z)
    elif "diameter" in k:
        p, q = g.line(k["diameter"])
        z, r = (p + q) / 2, abs(p - q) / 2
    elif "_circle" in k:
        x, y, r2 = k["_circle"]
        z, r = complex(x, y), math.sqrt(r2)
    else:
        a, b, c = g.triangle(k["triangle"])
        which = k["which"]
        if which == "circumcircle":
            z = g.circumcenter(a, b, c)
            r = abs(a - z)
        elif which == "nine-point":
            z = g.center("nine-point", a, b, c)
            r = abs((a + b) / 2 - z)
        else:  # tiếp xúc cạnh BC nên bán kính là khoảng cách từ tâm tới BC
            z = g.center("incenter" if which == "incircle" else "excenter-" + which[-1], a, b, c)
            r = abs(z - g.foot(z, b, c))
    if r <= 0:
        raise Fail("bad-input")
    return {
        "center": pair(z), "radius": fmt(r), "area": fmt(math.pi * r * r), "circumference": fmt(2 * math.pi * r),
        "power": fmt(abs(z) ** 2 - r * r), "eq": k["eq"] if "eq" in k else g.circle_text(z, r),
    }


def keys(inputs):  # noqa: F811
    return g.keys({k: v for k, v in inputs.items() if not k.startswith("_")})


def general(x, y, r2):
    """Phương trình khai triển x^2 + y^2 - 2ax - 2by + c = 0."""
    term = lambda v, name: f" {'-' if v < 0 else '+'} {abs(v)}{name}"
    return {"eq": f"x^2 + y^2{term(-2 * x, 'x')}{term(-2 * y, 'y')}{term(x * x + y * y - r2, '')} = 0", "_circle": (x, y, r2)}


EDGE = [
    {"center": "(0, 0)", "radius": "5"}, {"center": "(3, 4)", "radius": "5"},
    {"points": "(0,0), (4,0), (0,2)"}, {"diameter": "(-1,2), (3,-1)"},
    {"center": "(1, 1)", "through": "(4,5)"}, {"points": "(0,0), (1,1), (2,2)"},
    {"center": "(1, 1)", "through": "(1,1)"}, {"center": "(1, 1)", "radius": "0"}, {"diameter": "(1,1), (1,1)"},
    general(1, -2, 9), general(0, 3, 7),
]
EXAMPLES = [
    ({"center": "(0, 0)", "radius": "5"}, {"center": "(0,0)", "radius": "5", "area": "78.539816",
                                           "circumference": "31.415927", "power": "-25", "eq": "x^2 + y^2 = 25"}),
    ({"triangle": "(0,4), (-2,0), (4,0)", "which": "circumcircle"}, {
        "center": "(1,1)", "radius": "3.162278", "area": "31.415927", "circumference": "19.869177", "power": "-8",
        "eq": "(x - 1)^2 + (y - 1)^2 = 10"}),
]


def cases(rng, count):
    out = list(EDGE)
    while len(out) < count:
        kind = len(out) % 6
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
        else:
            out.append({"triangle": g.spots(rng, 3), "which": rng.choice(WHICH)})
    return out


if __name__ == "__main__":
    cli(sys.modules[__name__])
