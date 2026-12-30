"""Oracle của Angle (fasttrig). Viết từ định nghĩa toán (luật T11)."""
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from _chung import NO, TAU, Expression, Interval, bad, keys, make_cases, number, row, split, text, zeros  # noqa: E402
from oracle import cli  # noqa: E402

OBJECT = "Angle"
COMMAND = "TrigSolveAngle"
FIELDS = ["rad", "deg", "principal", "sin", "cos", "tan", "cot", "quadrant", "candidates", "turns", "dms", "range", "count", "result"]


def ratio(name, t):
    s, c = math.sin(t), math.cos(t)
    if name in ("sin", "cos"):
        return s if name == "sin" else c
    up, down = (s, c) if name == "tan" else (c, s)
    return None if abs(down) < 1e-12 else up / down


def quadrant_of(t):
    q = round(t / (math.pi / 2), 9)
    return 0 if q == round(q) else math.floor(q) % 4 + 1


def solve(angle=None, angles=None, unit="rad", value=None, quadrant=None, domain=None, expr=None, **more):
    deg = unit == "deg"
    bad(quadrant is not None and quadrant not in ("1", "2", "3", "4"))
    one = math.pi / 180

    def read(s):
        return number(s) * (one if deg and "pi" not in s else 1)
    where = Interval(domain, one if deg else 1) if domain else None

    def show(t):
        return t / one if deg else t
    name = more.get("ratio-name")
    out = {k: NO for k in FIELDS}
    if name:
        v = number(value)
        room = where or Interval(f"[0, {TAU!r})")
        f = Expression(f"{name}(x)", ("x",))
        lo, hi = room.ends
        ts = [t for t in zeros(lambda z: f.of(f.tree)(z) - v, lo, hi) if t in room and (quadrant is None or quadrant_of(t) == int(quadrant))]
        out["range"] = room.write(lambda t: text(show(t))) if quadrant is None else f"({text(show((int(quadrant) - 1) * math.pi / 2))}, {text(show(int(quadrant) * math.pi / 2))})"
    else:
        ts = [read(s) for s in split((angles or angle).strip("{}"))]
    out["count"] = str(len(ts))
    if not ts:
        return out
    if name:
        out["candidates"] = row(show(t) for t in ts)

    def principal(t):
        lo = where.ends[0] if where else -math.pi
        shut = where.shut[0] if where else False
        n = math.ceil((lo - t) / TAU - 1e-9)
        p = t + n * TAU
        if not shut and p < lo + 1e-9:
            p += TAU
        return None if where and p not in where else show(p)
    out |= {"rad": row(ts), "deg": row(t / one for t in ts), "turns": row(t / TAU for t in ts), "quadrant": row(quadrant_of(t) for t in ts), "principal": row(principal(t) for t in ts)}
    for f in ("sin", "cos", "tan", "cot"):
        out[f] = row(ratio(f, t) for t in ts)
    if len(ts) == 1:
        s = round(abs(ts[0]) / one * 3600, 2)
        out["dms"] = f"{'-' if ts[0] < 0 else ''}{s // 3600:.0f}, {s % 3600 // 60:.0f}, {text(round(s % 60, 2))}"
    if expr:
        e = Expression(expr, ("x",))
        vs = [e(t) for t in ts]
        if not any(math.isnan(v) or abs(v) > 1e12 for v in vs) and max(vs) - min(vs) < 1e-10:
            out["result"] = text(vs[0])
    return out


EDGE = [
    {"angle": "0", "unit": "rad"}, {"angle": "pi/6"}, {"angle": "pi/4"}, {"angle": "pi/2"}, {"angle": "180", "unit": "deg"}, {"angle": "-750", "unit": "deg"}, {"angle": "17pi/6", "domain": "[0, 2pi)"},
    {"angle": "pi/12"}, {"angle": "2pi/5"}, {"angle": "1"}, {"angle": "36.5", "unit": "deg"}, {"angle": "-20.51", "unit": "deg"}, {"angles": "0, pi/2, pi, 3pi/2"}, {"angles": "30, 45, 60, 90, 120", "unit": "deg"},
    {"angle": "pi/3", "expr": "2sin(x)^2 - cos(2x)"}, {"ratio-name": "sin", "value": "1/2"}, {"ratio-name": "sin", "value": "3/5", "quadrant": "2", "expr": "tan(x) + cos(x)"},
    {"ratio-name": "cos", "value": "-1/2", "unit": "deg"}, {"ratio-name": "tan", "value": "2", "domain": "(-pi/2, pi/2)"}, {"ratio-name": "cot", "value": "-sqrt(3)", "domain": "[-180, 180]", "unit": "deg"},
    {"ratio-name": "sin", "value": "2"}, {"ratio-name": "cos", "value": "-1/3", "quadrant": "3", "expr": "sin(2x)"}, {"ratio-name": "tan", "value": "1", "expr": "sin(x)cos(x)"}, {"angle": "x"},
    {"angle": "pi/3", "domain": "[pi, 2pi]"}, {"ratio-name": "sin", "value": "1", "quadrant": "5"}, {"angle": "pi/3", "domain": "[2, 1]"}, {"angle": "pi/2", "expr": "tan(x)"},
]
EXAMPLES = [
    ({"angle": "60", "unit": "deg"}, {"deg": "60", "cos": "0.5", "quadrant": "1", "dms": "60, 0, 0", "count": "1"}),
    ({"ratio-name": "cos", "value": "-1/2", "unit": "deg"}, {"candidates": "120, 240", "range": "[0, 360)"}),
    ({"ratio-name": "sin", "value": "3/5", "quadrant": "2"}, {"cos": "-0.8", "tan": "-0.75", "range": "(1.570796326795, 3.14159265359)"}),
]


def some(rng):
    if rng.random() < .35:
        name = rng.choice(["sin", "cos", "tan", "cot"])
        ca = {"ratio-name": name, "value": rng.choice(["1/2", "-1/2", "3/5", "-4/5", "sqrt(2)/2", "1", "0", "1/3"])}
        return ca | rng.choice([{}, {"unit": "deg"}, {"quadrant": str(rng.randint(1, 4))}, {"domain": "[-pi, pi]"}])
    if rng.random() < .5:
        return {"angle": f"{rng.randint(-30, 30)}pi/{rng.choice([1, 2, 3, 4, 5, 6, 8, 12])}"} | rng.choice([{}, {"domain": "[0, 2pi)"}, {"unit": "deg"}])
    return {"angles": ", ".join(str(rng.randint(-24, 48) * 15) for _ in range(rng.randint(1, 4))), "unit": "deg"}


cases = make_cases(EDGE, some, 150)

if __name__ == "__main__":
    cli(sys.modules[__name__])
