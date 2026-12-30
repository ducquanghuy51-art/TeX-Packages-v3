"""Oracle của Wave (fasttrig). Viết từ định nghĩa toán (luật T11)."""
import ast
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from _chung import INF, NAMES, NO, TAU, Expression, Interval, bad, families, holes_in, join, keys, make_cases, number, period_of, row, split, text, window, zeros  # noqa: E402
from _dang import bounds, image, limit, pieces_of, write_pieces  # noqa: E402
from oracle import cli  # noqa: E402

OBJECT = "Wave"
COMMAND = "TrigSolveWave"
FIELDS = ["amplitude", "period", "phase", "min-val", "max-val", "value-at", "reaches", "height", "range", "max-at", "min-at", "parity", "shift", "reach-times", "distance", "asymptotes", "roots"]


def tower(distance, angles, eye="0"):
    d, e = number(distance), number(eye or "0")
    ws = [number(s) * (1 if "pi" in s else math.pi / 180) for s in split(angles.strip("{}"))]
    bad(d <= 0 or len(ws) not in (1, 2) or not all(0 < w < math.pi / 2 for w in ws))
    if len(ws) == 1:
        return {"height": text(d * math.tan(ws[0]) + e), "distance": text(d)}
    bad(ws[1] <= ws[0])
    # chân tháp cách người đứng gần là t: (t + d) tan a1 = t tan a2
    t = d * math.tan(ws[0]) / (math.tan(ws[1]) - math.tan(ws[0]))
    return {"height": text(t * math.tan(ws[1]) + e), "distance": text(t)}


def solve(expr=None, domain=None, var=None, at=None, threshold=None, **k):
    out = {n: NO for n in FIELDS}
    if "angles" in k:
        return out | tower(k["distance"], k["angles"], k.get("eye-height"))
    if not expr:
        T, var = number(k["period"]), "t"
        bad(T <= 0)
        w = TAU / T
        if "radius" in k:
            r, c = number(k["radius"]), number(k["center-height"])
            bad(r <= 0)
            turn = {"bottom": "-cos", "top": "cos", "right": "sin", "left": "-sin"}[k.get("start-position", "bottom")]
            expr = f"({r!r})*({turn}({w!r}*t)) + ({c!r})"
        else:
            bad(number(k["amplitude"]) == 0)
            expr = f"({number(k['amplitude'])!r})*cos({w!r}*t + ({number(k.get('phase', '0'))!r})) + ({number(k.get('shift', '0'))!r})"
    var = var or "x"
    e = Expression(expr, (var,))
    f = e.of(e.tree)
    bad(not e.has(e.tree))
    where = Interval(domain) if domain else None
    T = period_of(e.slopes())
    bad(where is None and T is None)
    lo, hi = where.ends if where else window(T)
    holes = holes_in(e.lows(), lo, hi)
    marks, runs = image(f, lo, hi, holes, where)
    low, high, has_low, has_high = bounds(marks, runs)
    still = low == high

    def places(xs):
        if where:
            return row(sorted(xs)) or "none"
        return families(join([(x, 0) for x in xs], T)) or "none"
    out |= {"min-val": text(low) if has_low else NO, "max-val": text(high) if has_high else NO, "range": write_pieces(pieces_of(marks, runs)),
            "max-at": places([] if still else [x for v, x in marks if v == high]), "min-at": places([] if still else [x for v, x in marks if v == low]),
            "roots": places([x for x in zeros(f, lo, hi, holes) if where is None or x in where]), "asymptotes": places([h for h in holes if INF in (abs(limit(f, h, 1, hi - lo)), abs(limit(f, h, -1, hi - lo)))])}

    def near(u, v):
        return abs(u - v) < 1e-8 * (1 + abs(u))
    tests = (.37, 1.21, 2.93)
    if where and (abs(lo + hi) > 1e-9 or where.shut[0] != where.shut[1]):
        out["parity"] = "neither"
    else:
        out["parity"] = "even" if all(near(f(x), f(-x)) for x in tests) else "odd" if all(near(f(x), -f(-x)) for x in tests) else "neither"
    if T and not still:
        P = next(T / n for n in range(12, 0, -1) if all(near(f(T * s), f(T * s + T / n)) for s in (.137, .391, .713)))
        out["period"] = text(P)
        # hệ số Fourier; f là một sóng nếu không còn phần dư
        n, w = 4096, TAU / P
        xs = [P * (i + .3) / n for i in range(n)]
        ys = [f(x).real for x in xs]
        c, a, b = math.fsum(ys) / n, 2 * math.fsum(y * math.sin(w * x) for x, y in zip(xs, ys)) / n, 2 * math.fsum(y * math.cos(w * x) for x, y in zip(xs, ys)) / n
        if all(abs(y - c - a * math.sin(w * x) - b * math.cos(w * x)) < 1e-7 for x, y in zip(xs, ys)):
            calls = [q for q in ast.walk(e.tree) if isinstance(q, ast.Call) and q.func.id in NAMES]
            plain = len(calls) == 1 and not any(isinstance(q, ast.Pow) for q in ast.walk(e.tree))
            phase = e.of(calls[0].args[0])(0).real if plain else math.atan2(b, a)
            out |= {"amplitude": text(math.hypot(a, b)), "phase": text(phase), "shift": text(c)}
    if at:
        out["value-at"] = text(f(number(at)).real)
        if "radius" in k:
            out["height"] = out["value-at"]
    if threshold:
        m = number(threshold)
        u, v = where.ends if where else (0, T)
        times = [x for x in zeros(lambda z: f(z) - m, u, v, holes_in(e.lows(), u, v)) if (x in where if where else x < T - 1e-7)]
        out |= {"reaches": text(bool(times)), "reach-times": row(times) or "none"}
    return out


EDGE = [
    {"expr": "2sin(x)"}, {"expr": "3sin(2x - pi/3) + 1"}, {"expr": "-3/2*cos(x/2)"}, {"expr": "tan(x)"}, {"expr": "cot(2x)"}, {"expr": "sin(x) + sqrt(3)cos(x)"}, {"expr": "3sin(x) - 4cos(x) + 2"},
    {"expr": "2sin(x)", "domain": "[0, 2pi]"}, {"expr": "sin(x)^2"}, {"expr": "sin(x)^4 + cos(x)^4"}, {"expr": "cos(2x) - 2cos(x)", "domain": "[0, pi]"}, {"expr": "2sin(x)^2 - 3sin(x) + 1"},
    {"expr": "1/sin(x)"}, {"expr": "sin(x)/(2 + cos(x))"}, {"expr": "tan(x)", "domain": "(-pi/2, pi/2)"}, {"expr": "x + 2cos(x)", "domain": "[0, pi/2]"}, {"expr": "x + sin(x)"}, {"expr": "sin(2t)", "var": "t"},
    {"expr": "3"}, {"expr": "sin(x) + cos(2x)"}, {"expr": "2sin(x) + 1", "at": "pi/6", "threshold": "2"}, {"expr": "sin(x)", "domain": "(0, pi)", "threshold": "0"},
    {"amplitude": "3", "period": "2"}, {"amplitude": "5", "period": "12", "phase": "-pi/3", "shift": "10", "at": "4", "threshold": "12.5"}, {"amplitude": "2", "period": "3", "threshold": "4"},
    {"amplitude": "2", "period": "4", "domain": "[0, 10]", "threshold": "1"}, {"amplitude": "0", "period": "2"}, {"radius": "50", "center-height": "60", "period": "30", "at": "10", "threshold": "85"},
    {"radius": "20", "center-height": "22", "period": "12", "start-position": "right", "at": "3"}, {"radius": "20", "center-height": "22", "period": "12", "start-position": "left"}, {"radius": "-2", "center-height": "3", "period": "4"},
    {"distance": "30", "angles": "60", "eye-height": "1.5"}, {"distance": "20", "angles": "30, 45"}, {"distance": "20", "angles": "45, 30"}, {"distance": "12", "angles": "pi/6, pi/3"}, {"distance": "10", "angles": "95"},
]
EXAMPLES = [
    ({"expr": "2sin(x)"}, {"amplitude": "2", "phase": "0", "shift": "0", "range": "[-2, 2]", "parity": "odd", "asymptotes": "none"}),
    ({"radius": "50", "center-height": "60", "period": "30", "at": "10", "threshold": "85"}, {"height": "85", "reaches": "true", "reach-times": "10, 20", "min-val": "10"}),
    ({"distance": "30", "angles": "45"}, {"height": "30", "distance": "30"}),
]


def some(rng):
    c, k, d = rng.choice(["2", "3", "-2", "1/2", "5"]), rng.choice(["", "2", "3", "4"]), rng.choice(["", " + pi/6", " - pi/4", " + pi/3"])
    kind = rng.random()
    if kind < .5:
        ca = {"expr": f"{c}*{rng.choice(['sin', 'cos'])}({k}x{d}) + ({rng.randint(-3, 3)})"}
        if rng.random() < .4:
            lo = rng.randint(-2, 1)
            ca["domain"] = f"{rng.choice('[(')}{lo}pi/2, {lo + rng.randint(1, 4)}pi/2{rng.choice(')]')}"
        return ca
    if kind < .7:
        return {"expr": rng.choice(["sin(x)^2 + ({0})sin(x)", "cos(x)^2 + ({0})cos(x)", "({0})sin(x) + cos(x)", "sin({1}x) + ({0})cos({1}x)"]).format(rng.choice([-3, -2, -1, 1, 2]), rng.randint(1, 3))}
    if kind < .85:
        return {"amplitude": str(rng.randint(1, 9)), "period": str(rng.randint(1, 12)), "phase": rng.choice(["0", "pi/3", "-pi/2"]), "threshold": str(rng.randint(-5, 9)), "at": str(rng.randint(0, 9))}
    r = rng.randint(10, 60)
    return {"radius": str(r), "center-height": str(r + rng.randint(1, 5)), "period": str(rng.randint(6, 40)), "start-position": rng.choice(["bottom", "top", "left", "right"]), "at": str(rng.randint(1, 20)), "threshold": str(rng.randint(2, 90))}


cases = make_cases(EDGE, some, 90)

if __name__ == "__main__":
    cli(sys.modules[__name__])
