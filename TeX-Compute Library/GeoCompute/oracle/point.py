"""Oracle của Point (fastgeo). Viết từ định nghĩa toán, không từ mã TeX (luật T11)."""
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import _geo as g  # noqa: E402
from _geo import Fail, cli, fmt, keys, num, pair, point  # noqa: E402,F401

OBJECT = "Point"
COMMAND = "GeoSolvePoint"
FIELDS = ["x", "y", "coords", "distance", "midpoint"]
WHICH = ["centroid", "circumcenter", "incenter", "orthocenter", "nine-point", "excenter-a", "excenter-b", "excenter-c",
         "gergonne", "nagel", "symmedian"]


def solve(**k):
    if "coords" in k:
        z = point(k["coords"])
    elif "radius" in k:
        turn = math.radians(num(k["angle"]))
        z = point(k.get("center", "(0,0)")) + num(k["radius"]) * complex(math.cos(turn), math.sin(turn))
    elif "midpoint-of" in k:
        p, q = g.points(k["midpoint-of"], 2)
        z = p + (q - p) / 2
    elif "centroid-of" in k:
        ps = g.points(k["centroid-of"])
        ws = [num(w) for w in k["weights"].split(",")] if "weights" in k else [1.0] * len(ps)
        if len(ws) != len(ps) or sum(ws) == 0:
            raise Fail("bad-input")
        z = sum(w * p for w, p in zip(ws, ps)) / sum(ws)
    elif "divides" in k:
        p, q = g.points(k["divides"], 2)
        ratio = num(k["ratio"])
        if ratio == 1:
            raise Fail("bad-input")
        z = p + (q - p) * ratio / (ratio - 1)  # MA = k.MB nên AM = k/(k-1).AB
    elif "parallelogram-of" in k:
        a, b, c = g.points(k["parallelogram-of"], 3)
        z = a + (c - b)
    elif "foot-of" in k:
        z = g.foot(point(k["foot-of"]), *g.line(k["onto"]))
    elif "triangle" in k:
        z = g.center(k["which"], *g.triangle(k["triangle"]))
    else:
        z = _meet(k)
    return {"x": fmt(z.real), "y": fmt(z.imag), "coords": k.get("coords", pair(z)), "distance": fmt(abs(z)), "midpoint": pair(z / 2)}


def _meet(k):
    """`meet`: hai đường viết bằng hai điểm, hoặc đường tròn viết bằng (tâm, bán kính)."""
    lines, circles = k["_lines"], k["_circles"]
    ls = [g.line(t) for t in lines]
    if len(ls) == 2:
        z = g.cut(*ls[0], *ls[1])
        found = [] if z is None else [z]
    elif len(ls) == 1:
        found = g.cut_circle(*ls[0], complex(*circles[0][:2]), circles[0][2])
    else:
        (a, b, r), (c, d, s) = circles
        found = g.meet_circles(complex(a, b), r, complex(c, d), s)
    if "other-than" in k:
        found = [z for z in found if abs(z - point(k["other-than"])) > 1e-6]
    index = int(k.get("index", 1))
    if index > len(found):
        raise Fail("no-solution")
    return found[index - 1]


def keys(inputs):  # noqa: F811
    return g.keys({k: v for k, v in inputs.items() if not k.startswith("_")})


def _circle(c):
    return f"(x - ({c[0]}))^2 + (y - ({c[1]}))^2 = {c[2] ** 2}"


def meet(lines=(), circles=(), **more):
    parts = [f"{{{t}}}" for t in lines] + [f"{{{_circle(c)}}}" for c in circles]
    return {"meet": ", ".join(parts), "_lines": list(lines), "_circles": list(circles), **more}


EDGE = [
    {"coords": "(0, 0)"}, {"coords": "(3, 4)"}, {"coords": "(-6, 8)"}, {"coords": "(1/2, -3/4)"},
    {"divides": "(0,0), (4,2)", "ratio": "1"}, {"divides": "(0,0), (4,2)", "ratio": "-1"},
    {"centroid-of": "(0,0), (4,2)", "weights": "1, -1"}, {"triangle": "(0,0), (1,1), (2,2)", "which": "incenter"},
    meet(["(0,0), (1,1)", "(1,0), (2,1)"]), meet(["(-5,3), (0,3)"], [(0, 0, 3)]),
    meet(["(-5,4), (0,4)"], [(0, 0, 3)]), meet([], [(0, 0, 2), (0, 0, 3)]), meet([], [(0, 0, 2), (5, 0, 3)]),
    meet(["(0,-5), (0,1)"], [(0, 0, 5)], index="2"), {"index": "2", **meet(["(0,0), (1,1)", "(1,0), (2,2)"])},
    meet(["(-3,4), (3,4)"], [(0, 0, 5)], **{"other-than": "(-3,4)"}),
]
EXAMPLES = [
    ({"coords": "(3, 4)"}, {"x": "3", "y": "4", "coords": "(3, 4)", "distance": "5", "midpoint": "(1.5,2)"}),
    ({"triangle": "(0,4), (-2,0), (4,0)", "which": "orthocenter"},
     {"x": "0", "y": "2", "coords": "(0,2)", "distance": "2", "midpoint": "(0,1)"}),
    ({"foot-of": "(0,4)", "onto": "(-2,0), (4,0)"},
     {"x": "0", "y": "0", "coords": "(0,0)", "distance": "0", "midpoint": "(0,0)"}),
]


def cases(rng, count):
    out = list(EDGE)
    while len(out) < count:
        kind = len(out) % 11
        if kind == 0:
            out.append({"coords": g.spot(rng, 9)})
        elif kind == 1:
            out.append({"radius": str(rng.randint(1, 6)), "angle": str(15 * rng.randint(-12, 12)), "center": g.spot(rng)})
        elif kind == 2:
            out.append({"midpoint-of": g.spots(rng, 2)})
        elif kind == 3:
            n = rng.randint(2, 5)
            out.append({"centroid-of": g.spots(rng, n), "weights": ", ".join(str(rng.randint(1, 5)) for _ in range(n))})
        elif kind == 4:
            out.append({"divides": g.spots(rng, 2), "ratio": rng.choice(["2", "-1/2", "3", "-2", "1/4", "0"])})
        elif kind == 5:
            out.append({"parallelogram-of": g.spots(rng, 3)})
        elif kind == 6:
            out.append({"foot-of": g.spot(rng), "onto": g.spots(rng, 2)})
        elif kind in (7, 8):
            out.append({"triangle": g.spots(rng, 3), "which": rng.choice(WHICH)})
        elif kind == 9:
            out.append(meet([g.spots(rng, 2), g.spots(rng, 2)]))
        else:
            c = (rng.randint(-3, 3), rng.randint(-3, 3), rng.randint(2, 6))
            d = (rng.randint(-3, 3), rng.randint(-3, 3), rng.randint(2, 6))
            out.append(meet([g.spots(rng, 2)], [c], index=str(rng.randint(1, 2))) if rng.random() < 0.6 else meet([], [c, d]))
    return out


if __name__ == "__main__":
    cli(sys.modules[__name__])
