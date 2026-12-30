"""Oracle của Inequality (fasttrig). Viết từ định nghĩa toán (luật T11)."""
import math
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from _chung import Interval, bad, family, flat, holes_in, join, keys, left_right, make_cases, one_turn, period_of, text, window, zeros  # noqa: E402
from oracle import cli  # noqa: E402

OBJECT = "Inequality"
COMMAND = "TrigSolveInequality"
FIELDS = ["status", "general", "intervals", "count"]


def written(a, b, p, q):
    return f"{{{a}}}" if a == b else f"{'(['[p]}{a}, {b}{')]'[q]}"


def solve(ineq, var="x", domain=None, unit="rad"):
    deg = unit == "deg"
    m = re.fullmatch(r"([^<>=]+)(<=|>=|<|>)([^<>=]+)", ineq)
    bad(not m)
    e = left_right(f"{m[1]} = {m[3]}", (var,), deg)
    where = Interval(domain) if domain else None
    T, f = period_of(e.slopes(), deg), e.of(e.tree)
    bad(T is None)
    lo, hi = window(T)
    holes, same = holes_in(e.lows(), lo, hi), flat(f, lo, hi)

    def true(x):
        v = 0 if same else f(x).real
        return "=" in m[2] if abs(v) < 1e-11 else (v > 0) == (">" in m[2])
    marks = sorted([(x, "=" in m[2]) for x in ([] if same else zeros(f, lo, hi, holes))] + [(x, False) for x in holes])
    everywhere = "(-infinity, +infinity)"
    pieces = []
    if marks:
        n = len(marks)
        far = [*marks, *((x + T, s) for x, s in marks), *((x + 2 * T, s) for x, s in marks)]
        gaps = [true((far[i][0] + far[i + 1][0]) / 2) for i in range(3 * n - 1)]
        # chỗ bắt đầu một đoạn: mốc không nằm trong nghiệm cùng với khoảng trước nó
        for i in range(n, 2 * n):
            (x, on), before, after = far[i], gaps[i - 1], gaps[i]
            if on and not before and not after:
                pieces.append((x, x, True, True))
            if after and not (on and before):
                j = i + 1
                while j < 3 * n - 1 and far[j][1] and gaps[j] and j < i + n:
                    j += 1
                pieces.append((x, far[j][0], on, far[j][1]))
    every = not pieces and true(.0123 if not marks else (marks[0][0] + (marks[1][0] if len(marks) > 1 else marks[0][0] + T)) / 2)
    if every:
        return {"status": "all", "general": everywhere, "intervals": where.write() if where else everywhere, "count": "1"}
    moved = []
    for a, b, p, q in sorted(pieces, key=lambda s: s[0] - (0 if s[0] < hi else T)):
        k = -math.ceil((a + b) / (2 * T) - .5 - 1e-9)
        moved.append((a + k * T, b + k * T, p, q))
    fam = join([((a + b) / 2, (round(b - a, 6), p, q)) for a, b, p, q in moved], T)
    bands = []
    for mid, step, mark in fam:
        a, b = next((a, b) for a, b, p, q in moved if abs((a + b) / 2 - mid) < 1e-6 and (round(b - a, 6), p, q) == mark)
        bands.append((a, b, mark[1], mark[2], step))
    out = []
    turn = one_turn(T, deg).ends[1]
    for a, b, p, q, step in bands:
        for k in range(-400, 401):
            u, v, r, s = a + k * step, b + k * step, p, q
            if where is None:
                if -turn / 2 + 1e-7 < (u + v) / 2 <= turn / 2 + 1e-7:   # tâm của khoảng nằm trong (-pi; pi]
                    out.append((u, v, r, s))
                continue
            (x, y), (g, h) = where.ends, where.shut
            if u <= x + 1e-9:
                u, r = x, g and (r or u < x - 1e-9)
            if v >= y - 1e-9:
                v, s = y, h and (s or v > y + 1e-9)
            if v - u > 1e-9 or abs(v - u) <= 1e-9 and r and s:
                out.append((u, v, r, s))
    out.sort()
    return {"status": "solvable" if bands else "none", "general": " U ".join(written(family(a, s), family(b, s), p, q) for a, b, p, q, s in bands) or "empty",
            "intervals": ", ".join(written(text(a), text(b), p, q) for a, b, p, q in out) or "empty", "count": str(len(out))}


EDGE = [
    {"ineq": "sin(x) > 1/2"}, {"ineq": "sin(x) >= 1/2", "domain": "[0, 2pi]"}, {"ineq": "cos(x) < 0"}, {"ineq": "tan(x) >= 1"}, {"ineq": "cot(x) < sqrt(3)", "domain": "(0, 2pi)"},
    {"ineq": "sin(x) <= 1"}, {"ineq": "sin(x) >= 1"}, {"ineq": "sin(x) > 1"}, {"ineq": "sin(x) < 1"}, {"ineq": "cos(2x) >= cos(x)", "domain": "[0, 2pi]"}, {"ineq": "sin(x) > cos(x)"},
    {"ineq": "2sin(x)^2 - sin(x) - 1 <= 0"}, {"ineq": "cos(x) >= sqrt(3)/2", "unit": "deg", "domain": "[-180, 180]"}, {"ineq": "sin(t)^2 > 3/4", "var": "t"}, {"ineq": "sin(x) > x"},
    {"ineq": "sin(x) = 1"}, {"ineq": "tan(x)^2 <= 3"}, {"ineq": "sin(x)/cos(x) > 0"}, {"ineq": "sin(x)^2 <= 0"}, {"ineq": "sin(2x) > 0", "domain": "(pi/4, 3pi/2)"},
]
EXAMPLES = [
    ({"ineq": "cos(x) >= sqrt(3)/2", "unit": "deg", "domain": "[-180, 180]"}, {"intervals": "[-30, 30]", "general": "[-30 + k*360, 30 + k*360]", "count": "1"}),
    ({"ineq": "sin(x) <= 1"}, {"status": "all", "count": "1"}),
    ({"ineq": "sin(x) > 1"}, {"status": "none", "general": "empty", "count": "0"}),
]


def some(rng):
    fn, k = rng.choice(["sin", "cos", "tan", "cot"]), rng.choice(["", "", "2", "3"])
    v = rng.choice(["0", "1/2", "-1/2", "sqrt(2)/2", "-sqrt(3)/2", "1", "-1", "1/3"])
    ca = {"ineq": f"{fn}({k}x{rng.choice(['', ' + pi/6', ' - pi/4'])}) {rng.choice(['<', '>', '<=', '>='])} {v}"}
    if rng.random() < .5:
        lo = rng.randint(-4, 2)
        ca["domain"] = f"{rng.choice('[(')}{lo}pi/2, {lo + rng.randint(1, 6)}pi/2{rng.choice(')]')}"
    return ca


cases = make_cases(EDGE, some, 80)

if __name__ == "__main__":
    cli(sys.modules[__name__])
