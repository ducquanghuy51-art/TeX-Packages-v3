"""Oracle của Condition (fasttrig). Viết từ định nghĩa toán (luật T11)."""
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from _chung import INF, NO, TAU, Interval, bad, holes_in, keys, left_right, make_cases, period_of, row, text, window  # noqa: E402
from _dang import image, pieces_of, write_pieces  # noqa: E402
from oracle import cli  # noqa: E402

OBJECT = "Condition"
COMMAND = "TrigSolveCondition"
FIELDS = ["condition", "intervals", "integers", "integer-count", "integer-sum"]


def solve(eq, param, count=None, domain=None, var="x"):
    bad(len(param) != 1 or param == var)
    e = left_right(eq, (var, param), False)
    f = e.of(e.tree)
    tests = (.21, 1.37, 2.9, 4.4)
    bend = max(abs(f(x, 2) - 2 * f(x, 1) + f(x, 0)) for x in tests)
    bad(bend > 1e-9 or max(abs(f(x, 1) - f(x, 0)) for x in tests) < 1e-12)

    def a(z):
        return f(z, 1) - f(z, 0)

    def g(z):
        try:
            return -f(z, 0) / a(z)
        except ZeroDivisionError:
            return complex(math.nan, 0)
    where = Interval(domain) if domain else Interval(f"[0, {TAU!r})") if count else None
    T = period_of(e.slopes())
    if where:
        lo, hi = where.ends
    else:
        bad(T is None)
        lo, hi = window(T)
    lows = [lambda z, h=h: h(z, 0) for h in e.lows()]
    outer = holes_in(lows, lo, hi)
    inner = [x for x in holes_in([a], lo, hi) if not any(abs(x - y) < 1e-6 for y in outer)]
    free = sum(abs(f(x, 0)) < 1e-9 and (where is None or x in where) for x in inner)
    marks, runs = image(g, lo, hi, [*outer, *inner], where)
    want = int(count) if count else None

    def holds(n):
        return n + free > 0 if want is None else n + free == want
    got = pieces_of(marks, runs, holds)
    said = []
    for u, v, p, q in got:
        if u == v:
            said.append(f"{param} = {text(u)}")
        elif (u, v) == (-INF, INF):
            said.append("all")
        elif v == INF:
            said.append(f"{param} >{'=' * p} {text(u)}")
        else:
            said.append((f"{text(u)} <{'=' * p} " if u > -INF else "") + f"{param} <{'=' * q} {text(v)}")
    out = {"condition": " or ".join(said) or "none", "intervals": write_pieces(got)}
    if any(abs(x) == INF for s in got for x in s[:2]):
        return out | {"integers": NO, "integer-count": "infinity", "integer-sum": NO}
    whole = [n for u, v, p, q in got for n in range(math.ceil(u + (-1e-9 if p else 1e-9)), math.floor(v + (1e-9 if q else -1e-9)) + 1)]
    return out | {"integers": row(whole) or "empty", "integer-count": str(len(whole)), "integer-sum": str(sum(whole))}


EDGE = [
    {"eq": "2sin(x) = m", "param": "m"}, {"eq": "sin(x) + cos(x) = m", "param": "m"}, {"eq": "3sin(x) + 4cos(x) = m", "param": "m"}, {"eq": "2sin(x) = m", "param": "m", "count": "2", "domain": "[0, pi]"},
    {"eq": "tan(x) = m", "param": "m"}, {"eq": "cos(2x) = 2m - 1", "param": "m"}, {"eq": "sin(x)^2 + 2cos(x) = m", "param": "m"}, {"eq": "m*sin(x) = 2", "param": "m"},
    {"eq": "(m - 1)sin(x) = m + 1", "param": "m"}, {"eq": "sin(x) = m", "param": "m", "domain": "(0, pi/2)"}, {"eq": "cos(2x) - 3cos(x) = m", "param": "m", "count": "4", "domain": "[0, 2pi)"},
    {"eq": "sin(x) = m", "param": "m", "count": "2"}, {"eq": "m^2 = sin(x)", "param": "m"}, {"eq": "sin(x) = 1", "param": "m"}, {"eq": "x = m", "param": "m"}, {"eq": "sin(x) = m", "param": "x"},
    {"eq": "sin(t) + 1 = a", "param": "a", "var": "t"}, {"eq": "m*sin(x) = sin(2x)", "param": "m"}, {"eq": "m*sin(x) = sin(2x)", "param": "m", "count": "3", "domain": "[0, pi]"},
    {"eq": "x + sin(x) = m", "param": "m", "domain": "[0, pi]"}, {"eq": "10sin(x) = m", "param": "m", "domain": "[0, pi/6]"},
]
EXAMPLES = [
    ({"eq": "2sin(x) = m", "param": "m"}, {"condition": "-2 <= m <= 2", "intervals": "[-2, 2]", "integer-count": "5", "integer-sum": "0"}),
    ({"eq": "2sin(x) = m", "param": "m", "count": "2", "domain": "[0, pi]"}, {"condition": "0 <= m < 2", "integers": "0, 1"}),
    ({"eq": "m*sin(x) = sin(2x)", "param": "m"}, {"condition": "all"}),
    ({"eq": "m*sin(x) = 2", "param": "m"}, {"condition": "m <= -2 or m >= 2", "integer-count": "infinity"}),
]


def some(rng):
    c, d, k = rng.choice([1, 2, 3, 5]), rng.randint(-3, 3), rng.choice(["", "2"])
    left = rng.choice([f"{c}sin({k}x) + ({d})", f"{c}cos({k}x) + ({d})", f"sin(x)^2 + ({d})sin(x)", f"cos(x)^2 - {c}cos(x)", f"{c}sin(x) + ({d})cos(x)"])
    ca = {"eq": f"{left} = {rng.choice(['m', 'm', 'm + 1', '2m', '3 - m'])}", "param": "m"}
    if rng.random() < .5:
        lo = rng.randint(-3, 2)
        ca["domain"] = f"{rng.choice('[(')}{lo}pi/2, {lo + rng.randint(1, 4)}pi/2{rng.choice(')]')}"
    if rng.random() < .4:
        ca["count"] = str(rng.randint(0, 3))
    return ca


cases = make_cases(EDGE, some, 80)

if __name__ == "__main__":
    cli(sys.modules[__name__])
