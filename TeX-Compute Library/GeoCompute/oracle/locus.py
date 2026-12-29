"""Oracle của Locus (fastgeo). Viết từ định nghĩa toán, không từ mã TeX (luật T11).

Hàm được viết hai lần: một lần bằng chữ cho TeX, một lần bằng Python cho oracle.
"""
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import _geo as g  # noqa: E402
from _geo import Fail, cli, fmt, pair  # noqa: E402

OBJECT = "Locus"
COMMAND = "GeoSolveLocus"
FIELDS = ["points", "value", "at", "max", "min", "max-at", "min-at"]
NONE = dict.fromkeys(FIELDS, "undefined")
ENDS = {"0": 0, "pi": math.pi, "2pi": 2 * math.pi}


def _at(f, t):
    try:
        v = f(t)
    except (ValueError, ZeroDivisionError):
        return None
    return v


def solve(**k):
    a, b = (ENDS.get(e, None) if e in ENDS else float(e) for e in k["domain"].strip("[]").replace(" ", "").split(","))
    n, f = int(k.get("steps", "0")), k["_f"]
    if a >= b or f is None or n == 1:
        raise Fail("bad-input")
    if "point" in k:
        found = [_at(f, a + (b - a) * i / (n or 60)) for i in range((n or 60) + 1)]
        found = [z for z in found if z is not None]
        if len(found) < 2:
            raise Fail("no-solution")
        if len(found[0]) == 3:
            return NONE | {"points": ", ".join("(" + ",".join(map(fmt, z)) + ")" for z in found)}
        found = [complex(*z) for z in found]
        return NONE | {"points": ",".join(map(pair, found))}
    out = dict(NONE)
    for sign, name in ((1, "max"), (-1, "min")):
        if k["goal"] in (name, "both"):
            best = max((sign * v, -t) for t in (a, b, *k["_stops"]) if a <= t <= b and (v := _at(f, t)) is not None)
            value, where = (name, name + "-at") if k["goal"] == "both" else ("value", "at")
            out |= {value: fmt(sign * best[0]), where: fmt(-best[1])}
    return out


def keys(inputs):  # noqa: F811
    return g.keys({k: v for k, v in inputs.items() if not k.startswith("_")})


def path(point, f, domain, steps="4", var="t", **more):
    return {"point": point, "var": var, "domain": domain, "steps": steps, "_f": f, **more}


def best(measure, f, domain, goal, stops, var="t", **more):
    """`stops` là các điểm dừng, giải từ đạo hàm."""
    return {"measure": measure, "var": var, "domain": domain, "goal": goal, "_f": f, "_stops": stops, **more}


EDGE = [
    path("(2cos(t), sin(t))", lambda t: (2 * math.cos(t), math.sin(t)), "[0, 2pi]"),
    path("(cos(2t), t/2)", lambda t: (math.cos(2 * t), t / 2), "[0, pi]", "6", **{"is-cycle": "true"}),
    path("(a, 1/a)", lambda t: (t, 1 / t), "[-1, 1]", "4", "a"), path("(1/t, sqrt(t - 5))", lambda t: (1 / t, math.sqrt(t - 5)), "[0, 1]"),
    path("(1, 2)", None, "[0, 1]"), path("(t, t^2)", lambda t: (t, t * t), "[2, 1]"), path("(t, t^2)", lambda t: (t, t * t), "[0, 3]", "1"),
    best("t*(6 - t)", lambda t: t * (6 - t), "[0, 6]", "max", [3]), best("t*(6 - t)", lambda t: t * (6 - t), "[0, 6]", "min", [3]),
    best("sqrt(t^2 + 1) + sqrt((4 - t)^2 + 4)", lambda t: math.hypot(t, 1) + math.hypot(4 - t, 2), "[0, 4]", "min", [4 / 3]),
    best("x^3 - 3x", lambda t: t ** 3 - 3 * t, "[-2, 3]", "min", [1], "x", steps="40"), best("x^3 - 3x", lambda t: t ** 3 - 3 * t, "[-2, 3]", "max", [-1], "x"),
    best("x^3 - 3x", lambda t: t ** 3 - 3 * t, "[-2, 3]", "both", [1, -1], "x", steps="40"), best("t*(6 - t)", lambda t: t * (6 - t), "[1, 6]", "both", [3]),
    best("5", None, "[0, 1]", "max", []),
]
EXAMPLES = [({k: v for k, v in EDGE[7].items()}, NONE | {"value": "9", "at": "3"}),
            (EDGE[0], NONE | {"points": "(2,0),(0,1),(-2,0),(0,-1),(2,0)"})]


def _some(kind, a, b, c):
    if kind == 4:
        return path(f"({a}cos(t), {b}sin(t), t/{a} + ({c}))", lambda t: (a * math.cos(t), b * math.sin(t), t / a + c), "[0, 2pi]", str(b + 2))
    if kind == 0:
        return path(f"({a}t, {b}t^2 + ({c}))", lambda t: (a * t, b * t * t + c), f"[{-b}, {a}]", str(a + 1))
    if kind == 1:
        return path(f"({c} + {a}cos(t), {b}sin(t))", lambda t: (c + a * math.cos(t), b * math.sin(t)), "[0, 2pi]", str(b + 3))
    if kind == 2:
        return best(f"{a}*(t - ({c}))^2 + {b}", lambda t: a * (t - c) ** 2 + b, "[-7, 8]", "min" if a % 2 else "both", [c], steps="12")
    return best(f"{a}*t + {b * b}/t", lambda t: a * t + b * b / t, "[0.5, 20]", "min", [b / math.sqrt(a)], steps="30")


def cases(rng, count):
    out = list(EDGE)
    while len(out) < count:
        out.append(_some(len(out) % 5, rng.randint(1, 6), rng.randint(1, 6), rng.randint(-6, 6)))
    return out


if __name__ == "__main__":
    cli(sys.modules[__name__])
