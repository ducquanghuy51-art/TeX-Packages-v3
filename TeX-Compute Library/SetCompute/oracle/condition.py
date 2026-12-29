"""Oracle của Condition (fastset). Viết từ định nghĩa toán (luật T11)."""
import math
import re
import sys
from fractions import Fraction as Fr
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from _chung import ALL, INF, NO, bad, function, join, keys, make_cases, meet, number, real_set, row, scan, show, split, text, has, trail, ends_in  # noqa: E402
from oracle import Fail, cli  # noqa: E402
from realset import whole_in  # noqa: E402

OBJECT = "Condition"
COMMAND = "SetSolveCondition"
FIELDS = ["condition", "intervals", "integers", "integer-count", "steps"]


def ends_of(s, param):
    """Hai đầu của mọi khoảng viết trong tập, mỗi đầu là (a, b) của a*m + b; vô cực thì bỏ."""
    out = []
    for body in re.findall(r"[\[(]([^\[\](){}]*[,;][^\[\]{}]*?)[\])]", s):
        for x in split(body, ";" if ";" in body else ","):
            if "inf" in x:
                continue
            f = function(x, (param,))
            b, a = f(Fr(0)), f(Fr(1)) - f(Fr(0))
            bad(f(Fr(2)) != 2 * a + b or f(Fr(5)) != 5 * a + b or not isinstance(a + b, Fr))
            out.append((a, b))
    bad(not out)
    return out


def at_value(s, param, m):
    """Tập khi tham số bằng m; đầu trái vượt đầu phải thì tập rỗng."""
    put = re.sub(rf"(?<![A-Za-z]){param}(?![A-Za-z])", f"({m})", re.sub(r"(\d)(?=[A-Za-z(])", r"\1*", s))

    def fix(got):
        cut = split(got[1], ";" if ";" in got[1] else ",")
        a, b = map(number, cut)
        return f"{got[0][0]}{text(a)}, {text(b)}{got[0][-1]}".replace("infinity", "inf") if a <= b else "empty"
    return real_set(re.sub(r"[\[(]([^\[\](){}]*(?:\([^()]*\)[^\[\](){}]*)*[,;](?:[^\[\](){}]*(?:\([^()]*\)[^\[\](){}]*)*))[\])]",
                           lambda g: fix((g[0], g[1])), put))


def rule(s, param):
    out = []
    for a, b, la, lb in s:
        if a == b:
            out.append(f"{param} = {text(a)}")
        elif -a == b == INF:
            out.append("all")
        elif a == -INF:
            out.append(f"{param} {'<=' if lb else '<'} {text(b)}")
        elif b == INF:
            out.append(f"{param} {'>=' if la else '>'} {text(a)}")
        else:
            out.append(f"{text(a)} {'<=' if la else '<'} {param} {'<=' if lb else '<'} {text(b)}")
    return " or ".join(out) or "none"


def solve(kind, sets, param, op=None, value=None, count=None, domain=None):
    parts = split(sets)
    bad(len(parts) > 2 or len(parts) < 2 and kind in ("subset", "disjoint", "equal", "meets"))
    ends = [e for s in parts for e in ends_of(s, param)]
    within = real_set(domain) if domain else ALL
    size = lambda s: sum((b - a for a, b, _, _ in s), Fr(0))  # noqa: E731

    def both(m):
        s = [at_value(x, param, m) for x in parts]
        return s[0] if len(s) == 1 else (join if op == "union" else meet)(*s)
    if kind == "length":
        value = number(value)
        bad(value < 0)
    if kind == "integer-count":
        count = number(count)
        bad(count != int(count) or count < 0)
    test = {
        "subset": lambda m: meet(*(at_value(x, param, m) for x in parts)) == at_value(parts[0], param, m),
        "disjoint": lambda m: not meet(*(at_value(x, param, m) for x in parts)),
        "meets": lambda m: bool(meet(*(at_value(x, param, m) for x in parts))),
        "equal": lambda m: at_value(parts[0], param, m) == at_value(parts[1], param, m),
        "nonempty": lambda m: all(at_value(x, param, m) for x in parts),
        "interval": lambda m: len(both(m)) == 1,
        "length": lambda m: size(both(m)) == value,
        "integer-count": lambda m: (whole_in(both(m)) is not None) and len(whole_in(both(m))) == count}[kind]
    turns = {(d - b) / (a - c) for a, b in ends for c, d in ends if a != c}
    if kind == "integer-count":
        limits = [x for p in within for x in p[:2]] if within != ALL and within else []
        fixed = [b for a, b in ends if a == 0]
        if limits and INF not in map(abs, limits):
            low, high = [min(limits), max(limits)], None
            for a, b in ends:
                if a:
                    u, v = sorted((a * low[0] + b, a * low[1] + b))
                    turns |= {(k - b) / a for k in range(math.ceil(u), math.floor(v) + 1)}
        else:
            bad(not fixed or op == "union" or len(parts) < 2)
            turns |= {(k - b) / a for a, b in ends if a for k in range(math.ceil(min(fixed)), math.floor(max(fixed)) + 1)}
    if kind == "length":
        # độ dài là đường gấp khúc theo m: tìm chỗ bằng value trên từng đoạn thẳng
        marks = sorted(turns)
        spots = [marks[0] - 1, *marks, marks[-1] + 1] if marks else [Fr(0), Fr(1)]
        for a, b in zip(spots, spots[1:]):
            p, q = a + (b - a) / 3, a + 2 * (b - a) / 3
            u, v = size(both(p)), size(both(q))
            if u != v and not math.isinf(u + v):
                turns.add(p + (value - u) * (q - p) / (v - u))
    bad(kind == "integer-count" and len(turns) > 400)
    got = scan(turns, test, within)
    z = whole_in(got)
    bad(z is not None and len(z) > 1000)
    return {"condition": rule(got, param), "intervals": show(got), "integers": NO if z is None else row(z) or "empty",
            "integer-count": "infinity" if z is None else str(len(z)),
            "steps": trail(turns | ends_in(within), lambda m: has(within, m) and test(m), param)}


M = {"param": "m"}
EDGE = [
    {"kind": "subset", "sets": "[m-1, m+3], [0, 10]", **M}, {"kind": "subset", "sets": "(m, m+2), [0, 5)", **M}, {"kind": "subset", "sets": "[m, 2m-1], (1, 6)", **M},
    {"kind": "disjoint", "sets": "[m-1, m+3], [0, 5]", **M}, {"kind": "disjoint", "sets": "(m, m+1), (2, 5)", **M}, {"kind": "disjoint", "sets": "(-inf, m), [3m-2, +inf)", **M},
    {"kind": "nonempty", "sets": "[2m-1, m+3]", **M}, {"kind": "nonempty", "sets": "(2m-1, m+3)", **M}, {"kind": "nonempty", "sets": "[2m-1, m+3), (m, 4]", **M},
    {"kind": "equal", "sets": "[m, 2m+1], [3, 7]", **M}, {"kind": "equal", "sets": "[m, 2m], [3, 7]", **M}, {"kind": "meets", "sets": "[m, m+2], (1, 4) U [8, 9]", **M},
    {"kind": "meets", "sets": "[m, m+2], (1, 4)", "domain": "[0, 10]", **M}, {"kind": "interval", "sets": "[m, m+2], (1, 4)", "op": "union", **M},
    {"kind": "interval", "sets": "[m, m+2], (1, 4)", "op": "inter", **M}, {"kind": "length", "sets": "[m, m+4], [0, 5]", "value": "3", **M},
    {"kind": "length", "sets": "[m, m+4], [0, 5]", "value": "7", "op": "union", **M}, {"kind": "length", "sets": "[m, 2m+1]", "value": "5", **M},
    {"kind": "length", "sets": "[m, m+4], [0, 5]", "value": "4", **M}, {"kind": "integer-count", "sets": "[m, m+4], [0, 5]", "count": "3", **M},
    {"kind": "integer-count", "sets": "[m, 7/2)", "count": "4", "domain": "[-5, 5]", **M}, {"kind": "integer-count", "sets": "[m, 2m]", "count": "3", **M},
    {"kind": "subset", "sets": "[m^2, 5], [0, 9]", **M}, {"kind": "subset", "sets": "[m, 5]", **M}, {"kind": "subset", "sets": "[a/2, a], [1, 4]", "param": "a"},
    {"kind": "subset", "sets": "[1, 2], [m, m+5]", "domain": "[-10, 10]", **M},
]
EXAMPLES = [
    ({"kind": "subset", "sets": "[m-1, m+3], [0, 10]", **M}, {"condition": "1 <= m <= 7", "integer-count": "7"}),
    ({"kind": "disjoint", "sets": "[m-1, m+3], [0, 5]", **M}, {"condition": "m < -3 or m > 6", "intervals": "(-infinity, -3) U (6, +infinity)"}),
    ({"kind": "nonempty", "sets": "[2m-1, m+3]", **M}, {"condition": "m <= 4"}),
    ({"kind": "integer-count", "sets": "[m, m+4], [0, 5]", "count": "3", **M}, {"condition": "-3 <= m < 0 and more"[:0] or "-2 <= m < -1 or 2 < m <= 3"}),
]


def some(rng):
    a, w, b, c = rng.randint(1, 2), rng.randint(1, 5), rng.randint(-4, 3), rng.randint(1, 6)
    s = f"{rng.choice('[(')}{a}m + ({b}), {rng.choice([a, a, a + 1])}m + ({b + w}){rng.choice(')]')}, {rng.choice('[(')}{b}, {b + c}{rng.choice(')]')}"
    kind = rng.choice(["subset", "disjoint", "equal", "meets", "nonempty", "interval", "length", "integer-count"])
    more = {"interval": {"op": rng.choice(["inter", "union"])}, "length": {"value": str(rng.randint(1, 4))},
            "integer-count": {"count": str(rng.randint(0, 3))}}.get(kind, {})
    return {"kind": kind, "sets": s, **M, **more, **({"domain": "[-8, 8]"} if rng.random() < .3 else {})}


cases = make_cases(EDGE, some, 100)

if __name__ == "__main__":
    cli(sys.modules[__name__])
