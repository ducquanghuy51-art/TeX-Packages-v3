"""Oracle của Equation (fasttrig). Viết từ định nghĩa toán (luật T11)."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from _chung import NO, Interval, bad, excluded_by, families, flat, general, holes_in, join, keys, left_right, listed, make_cases, one_turn, period_of, row, window, zeros  # noqa: E402
from oracle import cli  # noqa: E402

OBJECT = "Equation"
COMMAND = "TrigSolveEquation"
FIELDS = ["status", "roots", "count", "general", "families", "excluded"]


def solve(eq, var="x", domain=None, unit="rad", exclude=None):
    deg = unit == "deg"
    bad(len(var) != 1)
    e = left_right(eq, (var,), deg)
    more = excluded_by(exclude, var, deg)
    where = Interval(domain) if domain else None
    parts = [e.slopes(), *(s for _, s in more)]
    T = None if None in parts else period_of([a for s in parts for a in s], deg)
    lows, f = [*e.lows(), *(g for g, _ in more)], e.of(e.tree)
    if T is None:
        bad(where is None)
        lo, hi = where.ends
        roots = [x for x in zeros(f, lo, hi, holes_in(lows, lo, hi)) if x in where]
        return {"status": "solvable" if roots else "none", "roots": row(roots) or "none", "count": str(len(roots)), "general": NO, "families": NO, "excluded": "none"}
    lo, hi = window(T)
    holes = holes_in(lows, lo, hi)
    out = {"excluded": families(join([(x, 0) for x in holes], T)) or "none"}
    if flat(f, lo, hi):
        return out | {"status": "all", "general": "all", "roots": NO, "count": NO, "families": NO}
    fam = join([(x, 0) for x in zeros(f, lo, hi, holes)], T)
    roots = listed(fam, where or one_turn(T, deg))
    return out | {"status": "solvable" if fam else "none", "roots": row(roots) or "none", "count": str(len(roots)), "general": general(fam, var), "families": families(fam) or "empty"}


EDGE = [
    {"eq": "sin(x) = 1/2"}, {"eq": "cos(x) = 1"}, {"eq": "sin(x) = 2"}, {"eq": "tan(x) = 1"}, {"eq": "cot(x) = -sqrt(3)"}, {"eq": "sin(x) = 0", "domain": "[0, 2pi]"},
    {"eq": "sin(x) = 0", "domain": "(0, 2pi)"}, {"eq": "cos(x) = 1/2", "domain": "[-pi, 3*pi]"}, {"eq": "sin(x) = 1", "domain": "[0, 1]"}, {"eq": "tan(x) = -1", "domain": "(-pi/4, 7pi/4]"},
    {"eq": "sin(x) = 0", "domain": "[2pi, 0]"}, {"eq": "sin(x) = 0", "domain": "0..pi"}, {"eq": "2cos(2x - pi/3) = sqrt(3)", "domain": "[0, 2pi)"}, {"eq": "sin(x) + sqrt(3)cos(x) = 1"},
    {"eq": "2sin(x)^2 - 3sin(x) + 1 = 0"}, {"eq": "sin(3x) = sin(x)"}, {"eq": "sin(2x) = cos(x)"}, {"eq": "cos(x) = 1/2", "unit": "deg", "domain": "[0, 360)"},
    {"eq": "sin(t) = -sqrt(2)/2", "var": "t"}, {"eq": "sin(x)^2 + cos(x)^2 = 1"}, {"eq": "sin(2x)/(1 + cos(2x)) = 0"}, {"eq": "tan(x)*cot(x) = 1"}, {"eq": "sin(x) = x/2", "domain": "[-3, 3]"},
    {"eq": "sin(x) = x/2"}, {"eq": "sin(2x) = 0", "exclude": "sin(x) = 0"}, {"eq": "sin(2x) = 0", "exclude": "pi/2 + k*pi"}, {"eq": "sin(x) = 1/3"}, {"eq": "3sin(x) + 4cos(x) = 5"},
    {"eq": "sin(x)^4 + cos(x)^4 = 1/2"}, {"eq": "cos(pi*x) = 0", "domain": "[0, 3]"}, {"eq": "cos(x) + cos(3x) + cos(5x) = 0"}, {"eq": "tan(2x) = tan(x)"}, {"eq": "sin(y) = 1"}, {"eq": "sin(x)"},
]
EXAMPLES = [
    ({"eq": "sin(x) = 1/2"}, {"status": "solvable", "count": "2", "roots": "0.523598775598, 2.617993877991"}),
    ({"eq": "cos(x) = 1/2", "unit": "deg"}, {"roots": "60, 300", "general": "x = 60 + k*360 or x = -60 + k*360"}),
    ({"eq": "sin(2x) = 0", "exclude": "sin(x) = 0"}, {"count": "2", "status": "solvable"}),
    ({"eq": "sin(x) = 2"}, {"status": "none", "families": "empty", "count": "0"}),
]


def some(rng):
    fn, k = rng.choice(["sin", "cos", "tan", "cot"]), rng.choice(["", "2", "3"])
    v = rng.choice(["0", "1", "-1", "1/2", "-1/2", "sqrt(2)/2", "-sqrt(3)/2", "sqrt(3)", "-sqrt(3)/3", "1/4", "3/2"])
    c = rng.choice(["", " + pi/6", " - pi/4", " + pi/3"])
    eq = rng.choice([f"{fn}({k}x{c}) = {v}", f"{fn}({k}x{c}) = {v}", f"2cos(x)^2 + ({rng.choice([-1, 1, 3, -3])})cos(x) + ({rng.choice([-1, 1, 0])}) = 0", f"sin({k}x) = cos(x{c})"])
    if rng.random() < .4:
        return {"eq": eq}
    lo = rng.randint(-6, 4)
    return {"eq": eq, "domain": f"{rng.choice('[(')}{lo}pi/2, {lo + rng.randint(1, 8)}pi/2{rng.choice(')]')}"}


cases = make_cases(EDGE, some, 90)

if __name__ == "__main__":
    cli(sys.modules[__name__])
