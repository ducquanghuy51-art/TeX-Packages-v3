"""Oracle của Arc (fastgeo). Viết từ định nghĩa toán, không từ mã TeX (luật T11)."""
import cmath
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import _geo as g  # noqa: E402
from _geo import Fail, cli, fmt, num, pair  # noqa: E402

OBJECT = "Arc"
COMMAND = "GeoSolveArc"
FIELDS = ["length", "area", "chord", "midpoint"]


def _after(a, b):
    """Góc quay ngược chiều kim đồng hồ từ hướng a đến hướng b, trong (0, 360]."""
    turn = math.degrees(cmath.phase(b / a)) % 360
    return turn if turn > 1e-9 and 360 - turn > 1e-9 else 360.0


def _place(k):
    """(tâm, vectơ từ tâm đến đầu cung, số đo cung)."""
    if "from-angle" in k:
        a, b = num(k["from-angle"]), num(k["to-angle"])
        if a == b:
            raise Fail("bad-input")
        x, y, r = k["_circle"]
        turn = math.fmod(b - a, 360)
        return complex(x, y), cmath.rect(r, math.radians(a)), turn if turn > 0 else turn + 360
    if "points" in k:
        a, b, c = g.points(k["points"], 3)
        if abs(g.cross(b - a, c - a)) < 1e-9:
            raise Fail("bad-input")
        o = g.circumcenter(a, b, c)
        first = a if g.cross(b - a, c - a) > 0 else c  # đi ngược chiều kim đồng hồ mà vẫn qua b
        return o, first - o, _after(first - o, (c if first is a else a) - o)
    a, b = g.points(k["chord"], 2)
    if a == b:
        raise Fail("bad-input")
    if "inscribed-angle" in k:
        t = num(k["inscribed-angle"])
        if not 0 < t < 180:
            raise Fail("bad-input")
        # Trên phía được chọn: điểm giữa cung M cách trung điểm dây AB/2 / tan(t/2).
        way = 1j if k.get("side", "left") == "left" else -1j
        top = (a + b) / 2 + way * (b - a) / 2 / math.tan(math.radians(t / 2))
        o = g.circumcenter(a, b, top)
    else:
        x, y, r = k["_circle"]
        o = complex(x, y)
        if max(abs(abs(a - o) - r), abs(abs(b - o) - r)) > 1e-6 * r:
            raise Fail("bad-input")
        way = 1j if k.get("side", "right") == "left" else -1j
    first, last = (b, a) if way == 1j else (a, b)
    return o, first - o, _after(first - o, last - o)


def solve(**k):
    o, start, turn = _place(k)
    shape, r, w = k.get("shape", "arc"), abs(start), math.radians(turn)
    if (shape == "annulus") != ("inner-radius" in k):
        raise Fail("bad-input")
    end = start * cmath.rect(1, w)
    area = r * r * w / 2
    if shape == "segment":
        area -= g.cross(start, end) / 2
    if shape == "annulus":
        inner = num(k["inner-radius"])
        if not 0 < inner < r:
            raise Fail("bad-input")
        area -= inner * inner * w / 2
    return {"length": fmt(r * w), "area": "undefined" if shape == "arc" else fmt(area), "chord": fmt(abs(end - start)),
            "midpoint": pair(o + start * cmath.rect(1, w / 2))}


def keys(inputs):
    return g.keys({k: v for k, v in inputs.items() if not k.startswith("_")})


def on(x, y, r, **more):
    return {"circle": f"(x - ({x}))^2 + (y - ({y}))^2 = {r * r}", "_circle": (x, y, r), **more}


EDGE = [
    on(0, 0, 3, **{"from-angle": "0", "to-angle": "90"}), on(1, 2, 2, **{"from-angle": "90", "to-angle": "0", "shape": "sector"}),
    on(0, 0, 3, **{"from-angle": "0", "to-angle": "360", "shape": "segment"}), on(0, 0, 3, **{"from-angle": "30", "to-angle": "30"}),
    on(0, 0, 3, **{"from-angle": "-45", "to-angle": "60", "shape": "annulus", "inner-radius": "1"}),
    on(0, 0, 3, **{"from-angle": "0", "to-angle": "60", "shape": "annulus"}), on(0, 0, 3, **{"from-angle": "0", "to-angle": "60", "inner-radius": "1"}),
    on(0, 0, 3, **{"from-angle": "0", "to-angle": "60", "shape": "annulus", "inner-radius": "4"}),
    {"points": "(3, 0), (0, 3), (-3, 0)"}, {"points": "(-3, 0), (0, 3), (3, 0)", "shape": "segment"}, {"points": "(0, 0), (1, 1), (2, 2)"},
    on(0, 0, 5, chord="(3, 4), (-3, 4)"), on(0, 0, 5, chord="(3, 4), (-3, 4)", side="left", shape="segment"),
    on(0, 0, 5, chord="(3, 4), (4, 4)"), on(0, 0, 5, chord="(3, 4), (3, 4)"),
    {"chord": "(0, 0), (4, 0)", "inscribed-angle": "60"}, {"chord": "(0, 0), (4, 0)", "inscribed-angle": "60", "side": "right", "shape": "segment"},
    {"chord": "(0, 0), (4, 0)", "inscribed-angle": "90"}, {"chord": "(0, 0), (4, 0)", "inscribed-angle": "150", "shape": "sector"},
    {"chord": "(0, 0), (4, 0)", "inscribed-angle": "180"}, {"chord": "(0, 0), (0, 0)", "inscribed-angle": "60"},
]
EXAMPLES = [(on(0, 0, 3, **{"from-angle": "0", "to-angle": "90", "shape": "sector"}),
             {"length": "4.712389", "area": "7.068583", "chord": "4.242641", "midpoint": "(2.12132,2.12132)"})]


def cases(rng, count):
    out = list(EDGE)
    while len(out) < count:
        ring = (rng.randint(-4, 4), rng.randint(-4, 4), rng.randint(1, 5))
        kind = len(out) % 4
        if kind == 0:
            case = on(*ring, **{"from-angle": str(15 * rng.randint(-24, 24)), "to-angle": str(15 * rng.randint(-24, 24))})
        elif kind == 1:
            case = {"points": g.spots(rng, 3)}
        elif kind == 2:
            x, y, r = ring
            ends = rng.sample([(3, 4), (-3, 4), (4, -3), (5, 0), (0, -5), (-4, -3)], 2)
            case = on(x, y, 5 * r, chord=", ".join(f"({x + r * u},{y + r * v})" for u, v in ends))
        else:
            case = {"chord": g.spots(rng, 2), "inscribed-angle": str(15 * rng.randint(1, 11))}
        if kind > 1 and rng.random() < 0.6:
            case["side"] = rng.choice(["left", "right"])
        shape = rng.choice(["", "arc", "sector", "segment", "annulus"])
        if shape:
            case["shape"] = shape
        if shape == "annulus":
            case["inner-radius"] = rng.choice(["1/2", "1", "2"])
        out.append(case)
    return out


if __name__ == "__main__":
    cli(sys.modules[__name__])
