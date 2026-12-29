"""Oracle của RealSet (fastset). Viết từ định nghĩa toán (luật T11)."""
import math
import sys
from fractions import Fraction as Fr
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from _chung import ALL, INF, inner, trail, ends_in, turning, NO, bad, close, comp, function, has, join, keys, make_cases, meet, number, real_set, row, show, solve_ineq, split, statement, text  # noqa: E402,E501
from oracle import cli  # noqa: E402

OBJECT = "RealSet"
COMMAND = "SetSolveRealSet"
FIELDS = ["normalized", "intervals", "kind", "lower", "upper", "length", "is-empty", "is-bounded", "contains", "integers", "integer-count",
          "integer-sum", "min-integer", "max-integer", "interval-count", "is-all-reals", "steps"]


def kind_of(s):
    if not s:
        return "empty"
    if s == ALL:
        return "line"
    points = [close(a, b) for a, b, _, _ in s]
    if len(s) > 1:
        return "finite" if all(points) else "union"
    a, b, la, lb = s[0]
    return "singleton" if points[0] else "ray" if INF in (b, -a) else {2: "closed", 1: "half-open", 0: "open"}[la + lb]


def whole_in(s):
    """Các số nguyên của tập; None khi vô hạn."""
    out = []
    for a, b, la, lb in s:
        if INF in (b, -a):
            return None
        near = lambda x: Fr(round(x)) if close(x, round(x)) else x  # noqa: E731
        a, b = near(a), near(b)
        first = math.ceil(a) + (a == math.ceil(a) and not la)
        last = math.floor(b) - (b == math.floor(b) and not lb)
        out += range(first, last + 1)
    return out


def edge_integer(s, sign):
    """Số nguyên nhỏ nhất (sign = 1) hoặc lớn nhất của tập có thể vô hạn."""
    if sign < 0:
        got = edge_integer([(-b, -a, lb, la) for a, b, la, lb in reversed(s)], 1)
        return got if isinstance(got, str) else -got
    for a, b, la, lb in s:
        if a == -INF:
            return NO
        got = whole_in([(a, min(b, math.floor(a) + 2), la, lb if b <= math.floor(a) + 2 else True)])
        if got:
            return got[0]
    return NO


def solve(expr=None, ineq=None, op=None, sets=None, var="x", domain=None, at=None):
    log = []
    if ineq:
        within = real_set(domain) if domain else ALL
        s = solve_ineq(ineq, var, within)
        true, sides = statement(ineq, (var,))
        log = [trail({x for d in sides for x in turning(d, var)} | ends_in(within), lambda x: true(x) and has(within, x), var)]
    elif op:
        parts = [real_set(x) for x in split(sets)]
        bad(len(parts) != 1 if op == "comp" else len(parts) < 2)
        s = parts[0]
        for t in parts[1:]:
            sign = {"union": "U", "inter": "&", "diff": "\\"}[op]
            old, s = s, {"union": join, "inter": meet, "diff": lambda a, b: meet(a, comp(b))}[op](s, t)
            log.append(f"{inner(old)} {sign} {inner(t)} = {show(s)}")
        if op == "comp":
            s = comp(s)
            log.append(f"{inner(comp(s))}' = {show(s)}")
    else:
        s = real_set(expr, log=log)
    all_z = whole_in(s)
    bad(all_z is not None and len(all_z) > 1000)
    low, high = (s[0][0], s[-1][1]) if s else (NO, NO)
    return {
        "normalized": show(s), "intervals": "empty" if not s else ", ".join(show([p]) for p in s), "kind": kind_of(s),
        "lower": text(low), "upper": text(high), "length": text(sum((b - a for a, b, _, _ in s), Fr(0))),
        "is-empty": text(not s), "is-bounded": text(not s or INF not in (-low, high)),
        "contains": NO if at is None else row(has(s, number(x)) for x in split(at)),
        "integers": NO if all_z is None else row(all_z) or "empty", "integer-count": "infinity" if all_z is None else str(len(all_z)),
        "integer-sum": NO if all_z is None else str(sum(all_z)), "min-integer": text(edge_integer(s, 1)), "max-integer": text(edge_integer(s, -1)),
        "interval-count": str(len(s)), "is-all-reals": text(s == ALL),
        "steps": ", ".join(log) or "none"}


EDGE = [
    {"expr": "[0, 2]", "at": "1"}, {"expr": "(3, 1)"}, {"expr": "(-inf, 3]", "at": "2, 3, 4"}, {"expr": "[0, 2) U (1, 5]"}, {"expr": "[0, 2) U (2, 5]"},
    {"expr": "[0, 5] \\ (2, 3)", "at": "5/2, 3"}, {"expr": "(-inf, 3) & [1, +inf)"}, {"expr": "[1, 2]'"}, {"expr": "{1, 2, 4} U (2, 3)"}, {"expr": "R \\ {0}"},
    {"expr": "([0, 4] U [6, 9]) & (3, 7)"}, {"expr": "[2, 2]"}, {"expr": "[2, 2)"}, {"expr": "(-inf, 1) U [1, +inf)"}, {"expr": "[sqrt(2), 5)", "at": "sqrt(2)"},
    {"expr": "{1, 3, 5}"}, {"expr": "empty"}, {"expr": "[0; 5/2]"}, {"expr": "0, 5"}, {"expr": "[0, 1, 2]"}, {"expr": "(1/3, 2/3)"},
    {"op": "union", "sets": "[0, 2], (1, 4)"}, {"op": "inter", "sets": "[0, 2], (1, 4), [3/2, 3]"}, {"op": "diff", "sets": "[0, 4], (1, 2)"}, {"op": "comp", "sets": "[0, 4)"},
    {"op": "comp", "sets": "[0, 4), [1, 2]"},
    {"ineq": "x^2 - 5x + 6 <= 0"}, {"ineq": "2x - 3 <= 5"}, {"ineq": "abs(x - 1) < 2"}, {"ineq": "(x-1)/(x+2) >= 0", "at": "-2, 1"}, {"ineq": "x^2 - 2 > 0"},
    {"ineq": "2x - 3 <= 5 and x > 0"}, {"ineq": "x < 1 or x >= 3"}, {"ineq": "1 < x <= 3"}, {"ineq": "x^2 + 1 > 0"}, {"ineq": "x^2 + 1 < 0"}, {"ineq": "x^3 - x > 0"},
    {"ineq": "abs(x) + abs(x - 2) <= 4"}, {"ineq": "t^2 != 4", "var": "t"}, {"ineq": "x^2 = 4"}, {"ineq": "x^2 >= 4", "domain": "[-3, 5)"}, {"ineq": "1/x < 2"},
    {"ineq": "x + 1/x >= 2"}, {"ineq": "(x^2 - 4)/(x - 2) > 0"}, {"ineq": "x^2 - 2x + 1 > 0"}, {"ineq": "x^2 <= 0"}, {"ineq": "2x + 1"}, {"ineq": "sin(x) > 0"},
    {"ineq": "abs(x^2 - 3) < 1"}, {"ineq": "x^4 - 5x^2 + 4 <= 0"},
]
EXAMPLES = [
    ({"expr": "[0, 2) U (1, 5]"}, {"normalized": "[0, 5]", "kind": "closed", "integer-count": "6", "integer-sum": "15"}),
    ({"ineq": "x^2 - 5x + 6 <= 0"}, {"normalized": "[2, 3]", "length": "1", "integers": "2, 3"}),
    ({"expr": "R \\ {0}"}, {"normalized": "(-infinity, 0) U (0, +infinity)", "interval-count": "2", "integer-count": "infinity", "length": "+infinity"}),
]


def some(rng):
    def one():
        a = rng.randint(-6, 6)
        b = a + rng.randint(0, 6)
        d = rng.choice(["", "", "/2"])
        if rng.random() < .15:
            return rng.choice([f"(-inf, {b}]", f"({a}, +inf)", f"{{{a}, {b + 1}}}"])
        return f"{rng.choice('[(')}{a}{d}, {b}{d}{rng.choice(')]')}"
    pick = rng.random()
    if pick < .5:
        e = one()
        for _ in range(rng.randint(1, 3)):
            e = f"({e})" if rng.random() < .5 else e
            e += rng.choice([" U ", " & ", " \\ "]) + one()
        return {"expr": e, "at": str(rng.randint(-3, 5))}
    if pick < .6:
        return {"op": rng.choice(["union", "inter", "diff"]), "sets": f"{one()}, {one()}"}
    a, b, c, m = rng.randint(1, 3), rng.randint(-6, 6), rng.randint(-6, 6), rng.choice(["<", ">", "<=", ">="])
    p, q = rng.randint(-4, 4), rng.randint(1, 3)
    return rng.choice([{"ineq": f"{a}x^2 + ({b})x + ({c}) {m} 0"}, {"ineq": f"abs({a}x + ({b})) {m} {abs(c)}"}, {"ineq": f"({a}x + ({b}))/({q}x + ({p})) {m} {c}"},
                       {"ineq": f"{a}x + ({b}) {m} {c} and x^2 <= {q * 9}"}, {"ineq": f"(x - ({p}))*(x + {q})*(x - ({c})) {m} 0"}])


cases = make_cases(EDGE, some, 170)

if __name__ == "__main__":
    cli(sys.modules[__name__])
