"""Oracle của RootSet (fasttrig). Viết từ định nghĩa toán (luật T11)."""
import math
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
sys.path.insert(0, str(Path(__file__).resolve().parent))
import equation  # noqa: E402
from _chung import NO, TAU, Interval, bad, excluded_by, families, fraction, general, join, keys, listed, make_cases, one_turn, period_of, read_family, row, split, text  # noqa: E402
from oracle import cli  # noqa: E402

OBJECT = "RootSet"
COMMAND = "TrigSolveRootSet"
FIELDS = ["families", "roots", "count", "sum", "points", "sum-over-pi", "smallest-positive", "largest-negative", "general", "excluded"]
KNOWN = {"half": "sin(x) = 1/2", "zero": "sin(x) = 0", "twice": "cos(2x) = 0", "one": "tan(x) = 1", "never": "sin(x) = 2"}


def setup(cid, ca):
    names = [x for x in split(ca.get("roots-of", "")) if x in KNOWN]
    return [f"\\TrigSolveEquation{{id = {x}, eq = {{{KNOWN[x]}}}}}" for x in names]


def solve(families_=None, exclude=None, domain=None, var="x", **more):
    where = Interval(domain) if domain else None
    text_in = more.get("families", families_)
    if text_in:
        given = [read_family(split(s, "=")[-1]) for s in split(re.sub(r"\s+or\s+", ", ", text_in))]
    else:
        given = []
        for name in split(more["roots-of"]):
            bad(name not in KNOWN)
            got = equation.solve(KNOWN[name])["families"]
            given += [read_family(s) for s in split(got) if s != "empty"]
    ban = excluded_by(exclude, var, False)
    T = period_of([math.pi / s for _, s in given] + [a for _, slopes in ban for a in slopes])
    bad(T is None)
    keep, drop = [], []
    for b, s in given:
        for k in range(1, min(400, round(T / s)) + 1):
            x = b + k * s
            y = x - T * math.ceil(x / T - .500001)
            (drop if any(abs(f(y)) < 1e-9 for f, _ in ban) else keep).append((y, 0))
    fam, out = join(keep, T), {"excluded": families(join(drop, T)) or "none"}
    roots = listed(fam, where or one_turn(T))
    total = math.fsum(roots)
    over = fraction(total / math.pi)
    up = min((b + s * (1 + math.floor(1e-9 - b / s)) for b, s, _ in fam), default=None)
    down = max((b + s * (math.ceil(-1e-9 - b / s) - 1) for b, s, _ in fam), default=None)
    places, whole = [], True
    for b, s, _ in fam:
        q = fraction(s / TAU, 60)
        whole = whole and q is not None
        for k in range(1, (q.denominator if q else 0) + 1):
            t = (b + k * s) / TAU % 1
            t = 0.0 if t > 1 - 1e-6 else t
            if not any(abs(t - u) < 4e-6 for u in places):
                places.append(t)
    dots = ", ".join(f"({text(math.cos(TAU * t))}, {text(math.sin(TAU * t))})" for t in sorted(places))
    return out | {"families": families(fam) or "empty", "general": general(fam, var), "roots": row(roots) or "none", "count": str(len(roots)), "sum": text(total),
                  "sum-over-pi": NO if over is None else text(over), "smallest-positive": text(up), "largest-negative": text(down), "points": (dots or "empty") if whole else NO}


EDGE = [
    {"families": "pi/6 + k*2pi, 5pi/6 + k*2pi", "domain": "[0, 4pi]"}, {"families": "x = pi/6 + k*2pi or x = 5pi/6 + k*2pi"}, {"families": "k*pi, pi/2 + k*pi"},
    {"families": "k*pi/2", "exclude": "k*pi"}, {"families": "k*pi/3", "exclude": "sin(x) = 0", "domain": "[0, 2pi)"}, {"roots-of": "half, zero"}, {"roots-of": "zero, twice", "domain": "(-pi, pi]"},
    {"roots-of": "one"}, {"roots-of": "never"}, {"roots-of": "nothing"}, {"families": "pi/4 + k*pi/2, pi/3 + k*2pi/3"}, {"families": "k*pi", "exclude": "k*pi"}, {"families": "pi"},
    {"families": "k*1"}, {"families": "pi/4 + n*pi", "var": "t"}, {"families": "k*2pi, pi/5 + k*2pi/5"}, {"roots-of": "half, never", "exclude": "pi/6 + k*2pi"},
]
EXAMPLES = [
    ({"families": "k*pi/2", "exclude": "k*pi"}, {"count": "2", "points": "(0, 1), (0, -1)", "sum-over-pi": "2"}),
    ({"families": "pi/6 + k*2pi, 5pi/6 + k*2pi", "domain": "[0, 4pi]"}, {"count": "4", "sum-over-pi": "6"}),
]


def some(rng):
    def one():
        d = rng.choice([2, 3, 4, 6, 12])
        return f"{rng.randint(-5, 7)}pi/{d} + k*{rng.choice(['2pi', 'pi', 'pi/2', '2pi/3', 'pi/3'])}"
    ca = {"families": ", ".join(one() for _ in range(rng.randint(1, 3)))}
    if rng.random() < .3:
        ca["exclude"] = rng.choice(["k*pi", "cos(x) = 0", "pi/6 + k*2pi", "sin(2x) = 0"])
    if rng.random() < .5:
        lo = rng.randint(-4, 2)
        ca["domain"] = f"{rng.choice('[(')}{lo}pi/2, {lo + rng.randint(1, 6)}pi/2{rng.choice(')]')}"
    return ca


cases = make_cases(EDGE, some, 80)

if __name__ == "__main__":
    cli(sys.modules[__name__])
