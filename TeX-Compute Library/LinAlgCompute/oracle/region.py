"""Oracle của Region (fastlinalg). Viết từ định nghĩa toán (luật T11)."""
import math
import re
from functools import cmp_to_key
import sys
from fractions import Fraction as Fr
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from _chung import NO, bad, items, keys as write, linear, make_cases, names, number, pt, row, total  # noqa: E402
from oracle import cli  # noqa: E402

OBJECT = "Region"
COMMAND = "LPSolveRegion"
FIELDS = ["status", "is-empty", "is-bounded", "vertex-count", "vertices", "vertex-names", "vertex-in", "area", "lattice", "points-inside", "recession", "steps"]


def plane(s, given=None):
    """Hai ẩn của một văn bản; x, y thế chỗ ẩn không có mặt."""
    v = names(s, given)
    for n in "xy":
        if len(v) < 2 and n not in v:
            v.append(n)
    bad(len(v) != 2)
    return ["x", "y"] if v == ["y", "x"] else v


def read(ineq, v):
    """Các dòng (a, b, c, dấu) nghĩa là a*x + b*y dấu c."""
    out = []
    for one in items(ineq):
        cut = re.split(r"([<>]=?|=)", one)
        bad(len(cut) not in (3, 5) or not all(x.strip() for x in cut))
        bad(len(cut) == 5 and "=" in cut[1::2])
        for k in range(0, len(cut) - 2, 2):
            left, mark, right = cut[k:k + 3]
            if len(cut) == 5 and k == 0:        # a <= e: viết lại thành e >= a
                left, mark, right = right, mark.translate({60: 62, 62: 60}), left
            p, q = linear(left, v), linear(right, v)
            out.append((p[v[0]][0] - q[v[0]][0], p[v[1]][0] - q[v[1]][0], q[1][0] - p[1][0], mark))
    return out


def half(lines):
    """Mọi dòng thành a*x + b*y <= c, hoặc < c khi số cuối là 1."""
    out = []
    for a, b, c, s in lines:
        if s != ">" and s != ">=":
            out.append((a, b, c, s == "<"))
        if s[0] in ">=":
            out.append((-a, -b, -c, s == ">"))
    return out


def shadow(rows, k):
    """Khoảng (dưới, hở, trên, hở) của tọa độ thứ k, hoặc None nếu miền rỗng (khử Fourier-Motzkin)."""
    flat = [(r[k], r[2], r[3]) for r in rows if r[1 - k] == 0]
    for p in rows:
        for q in rows:
            if p[1 - k] > 0 > q[1 - k]:
                u, w = -q[1 - k], p[1 - k]
                flat.append((u * p[k] + w * q[k], u * p[2] + w * q[2], p[3] or q[3]))
    lo, hi = [], []
    for a, c, s in flat:
        if a == 0 and (c < 0 or (c == 0 and s)):
            return None
        if a > 0:
            hi.append((c / a, not s))
        if a < 0:
            lo.append((c / a, s))
    low, high = max(lo, default=None), min(hi, default=None)
    if low and high and (low[0] > high[0] or (low[0] == high[0] and (low[1] or not high[1]))):
        return None
    return (low and low[0], bool(low and low[1]), high and high[0], bool(high and not high[1]))


def inside(p, rows, closed=False):
    vals = [(a * p[0] + b * p[1], c, s and not closed) for a, b, c, s in rows]
    return all(v < c or (v == c and not s) for v, c, s in vals)


def corners(rows):
    out = set()
    for i, (a, b, c, _) in enumerate(rows):
        for d, e, f, _ in rows[i + 1:]:
            w = a * e - b * d
            if w:
                p = ((c * e - b * f) / w, (a * f - c * d) / w)
                if inside(p, rows, True):
                    out.add(p)
    out = sorted(out)
    if len(out) > 2:
        o = out[0]

        def turn(p, q):
            w = (p[0] - o[0]) * (q[1] - o[1]) - (q[0] - o[0]) * (p[1] - o[1])
            return -1 if w > 0 else 1 if w < 0 else 0
        out = [o, *sorted(out[1:], key=cmp_to_key(turn))]
    if (0, 0) in out:
        i = out.index((0, 0))
        out = out[i:] + out[:i]
    return out


def called(verts):
    letters = iter("ABCDEFGHIJKLMNPQRSTUVWXYZ")
    return ["O" if v == (0, 0) else next(letters) for v in verts]


def whole(lo, lo_open, hi, hi_open):
    return range(math.floor(lo) + 1 if lo_open else math.ceil(lo), (math.ceil(hi) - 1 if hi_open else math.floor(hi)) + 1)


def grid_points(rows):
    """Mọi điểm nguyên của miền bị chặn, theo từng cột."""
    x, y = shadow(rows, 0), shadow(rows, 1)
    return [(i, j) for i in whole(*x) for j in whole(*y) if inside((i, j), rows)]


def directions(rows):
    """Các hướng đi mãi không ra khỏi miền: hướng của bờ, và phía trong khi miền là một phía của một đường."""
    out = []
    for a, b, *_ in rows:
        if a or b:
            both = [d for d in ((b, -a), (-b, a)) if all(p * d[0] + q * d[1] <= 0 for p, q, *_ in rows)]
            if len(both) == 2 and all(-p * a - q * b <= 0 for p, q, *_ in rows):
                both.append((-a, -b))
            for d in both:
                n = math.lcm(d[0].denominator, d[1].denominator)
                u = [int(x * n) for x in d]
                g = math.gcd(*u)
                u = (u[0] // g, u[1] // g)
                if u not in out:
                    out.append(u)
    if not any(a or b for a, b, *_ in rows):
        out = [(1, 0), (0, 1), (-1, 0), (0, -1)]
    return out


OPS = {"<": lambda a, b: a < b, "<=": lambda a, b: a <= b, ">": lambda a, b: a > b, ">=": lambda a, b: a >= b, "=": lambda a, b: a == b}


def step(line, v):
    a, b, c, s = line
    cut = ([(c / a, Fr(0))] if a else []) + ([(Fr(0), c / b)] if b and (c or not a) else [])
    o = (0, 0) if c else (1, 0) if a else (0, 1)
    w = a * o[0] + b * o[1]
    return f"{total([(a, v[0]), (b, v[1])])} = {c}: [{', '.join(map(pt, cut))}], {pt(o)}: {w} {s} {c} => {'true' if OPS[s](w, c) else 'false'}"


def solve(ineq, vars=None, test_points=None):
    v = plane(ineq, vars)
    lines = read(ineq, v)
    rows = half(lines)
    tests = [tuple(map(number, p.strip()[1:-1].split(","))) for p in items(test_points)] if test_points else []
    x, y = shadow(rows, 0), shadow(rows, 1)
    empty = x is None or y is None
    bounded = not empty and None not in (x[0], x[2], y[0], y[2])
    verts = [] if empty else corners(rows)
    area = sum((p[0] * q[1] - q[0] * p[1] for p, q in zip(verts, verts[1:] + verts[:1])), Fr(0)) / 2
    wide = bounded and max(p[0] for p in verts) - min(p[0] for p in verts) > 1000
    return {
        "status": "empty" if empty else "bounded" if bounded else "unbounded",
        "is-empty": "true" if empty else "false", "is-bounded": "true" if empty or bounded else "false",
        "vertex-count": str(len(verts)), "vertices": ", ".join(map(pt, verts)) or NO,
        "vertex-names": row(called(verts)) or NO, "vertex-in": row(inside(p, rows) for p in verts) or NO,
        "area": "0" if empty else str(area) if bounded else NO,
        "lattice": "0" if empty else str(len(grid_points(rows))) if bounded and not wide else NO,
        "points-inside": row(inside(p, rows) for p in tests) or NO,
        "recession": NO if empty or bounded else ", ".join(map(pt, directions(rows))),
        "steps": ", ".join(step(q, v) for q in lines),
    }


def keys(inputs):
    return write({k.replace("_", "-"): v for k, v in inputs.items()})


EDGE = [
    {"ineq": "x >= 2, x <= 1", "test_points": "(0, 0)"},
    {"ineq": "x >= 0, x <= 0, x < 0"},
    {"ineq": "x >= 0, y >= 0, x + y <= 4", "test_points": "(1, 1), (4, 0), (3, 3)"},
    {"ineq": "x > 0, y > 0, x + y < 4"},
    {"ineq": "0 <= x <= 3, 0 <= y < 2, x + 2y <= 5"},
    {"ineq": "x >= 0, y >= 0"},
    {"ineq": "x + y <= 3"},
    {"ineq": "1 <= x + y <= 3"},
    {"ineq": "x + y = 3, x >= 0"},
    {"ineq": "x + y = 3, 0 <= x <= 2"},
    {"ineq": "x >= 1, x <= 1, y >= 2, y <= 2"},
    {"ineq": "u >= 0, v >= 0, u + v <= 2", "vars": "u, v", "test_points": "(1, 1), (2, 1)"},
    {"ineq": "2a + 3b <= 7/2, a >= 1/3, 2b + 1 >= a"},
    {"ineq": "x >= 0, y >= 0, z >= 0"},
    {"ineq": "x + y"},
    {"ineq": "x*y >= 0"},
    {"ineq": "x >= 0, y >= 0, x + y <= 4", "test_points": "(1, a)"},
]
EXAMPLES = [
    ({"ineq": "x >= 0, y >= 0, x + y <= 4"}, {
        "status": "bounded", "vertices": "(0, 0), (4, 0), (0, 4)", "vertex-names": "O, A, B", "area": "8", "lattice": "15",
        "steps": "x = 0: [(0, 0)], (1, 0): 1 >= 0 => true, y = 0: [(0, 0)], (0, 1): 1 >= 0 => true, x + y = 4: [(4, 0), (0, 4)], (0, 0): 0 <= 4 => true"}),
    ({"ineq": "x >= 0, y >= 0"}, {"status": "unbounded", "area": NO, "recession": "(0, 1), (1, 0)"}),
]


def one_line(rng, strict=0.25):
    a, b = rng.randint(-3, 3), rng.randint(-3, 3)
    a = a or (0 if b else 1)
    return f"{total([(a, 'x'), (b, 'y')]).replace('*', '')} {rng.choice(['<', '>'] if rng.random() < strict else ['<=', '>='])} {rng.randint(-6, 6)}"


def some_region(rng):
    kind = rng.randint(0, 2)
    if kind == 0:
        a, b = rng.randint(-2, 1), rng.randint(-2, 1)
        out = [f"{a} <= x <= {a + rng.randint(1, 5)}", f"{b} <= y {rng.choice(['<', '<='])} {b + rng.randint(1, 5)}"]
        out += [one_line(rng)] * (rng.random() < 0.7)
    elif kind == 1:
        out = [one_line(rng) for _ in range(rng.randint(2, 4))]
    else:
        out = [f"x >= {rng.randint(0, 2)}", f"y >= {rng.randint(0, 2)}", one_line(rng, 0.2)]
    return ", ".join(out)


def some(rng):
    case = {"ineq": some_region(rng)}
    if rng.random() < 0.5:
        case["test_points"] = ", ".join(pt((Fr(rng.randint(-3, 5), rng.choice([1, 2])), rng.randint(-3, 5))) for _ in range(rng.randint(1, 3)))
    return case


cases = make_cases(EDGE, some, 120)

if __name__ == "__main__":
    cli(sys.modules[__name__])
