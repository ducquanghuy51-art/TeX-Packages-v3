"""Oracle của Objective (fastlinalg). Viết từ định nghĩa toán (luật T11)."""
import sys
from fractions import Fraction as Fr
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from _chung import NO, bad, keys, linear, make_cases, pt, row, text  # noqa: E402
from oracle import cli  # noqa: E402
from region import corners, directions, grid_points, half, inside, plane, read, shadow, some_region  # noqa: E402

OBJECT = "Objective"
COMMAND = "LPSolveObjective"
FIELDS = ["coeffs", "max-status", "max-value", "max-point", "max-unique", "min-status", "min-value", "min-point", "min-unique", "vertex-values", "steps"]


def feet(rows):
    """Miền không có đỉnh: chân đường vuông góc từ gốc tới các bờ, hoặc gốc."""
    out = []
    a, b = next(((a, b) for a, b, *_ in rows if a or b), (0, 0))
    if not (a or b):
        return [(Fr(0), Fr(0))]
    ends = shadow([((p * a + q * b) / (a * a + b * b), Fr(0), c, s) for p, q, c, s in rows], 0)
    for t in (ends[0], ends[2]):
        if t is not None and (t * a / (a * a + b * b), t * b / (a * a + b * b)) not in out:
            out.append((t * a / (a * a + b * b), t * b / (a * a + b * b)))
    return out


def best(rows, f, sign, integer):
    """(tình trạng, giá trị, điểm, một điểm duy nhất?)."""
    if shadow(rows, 0) is None or shadow(rows, 1) is None:
        return "infeasible", NO, NO, NO
    rays = directions(rows)
    if integer:
        bad(None in (*shadow(rows, 0)[::2], *shadow(rows, 1)[::2]))
        pts = grid_points(rows)
        if not pts:
            return "infeasible", NO, NO, NO
        top = max(sign * f(p) for p in pts)
        good = [p for p in pts if sign * f(p) == top]
        same = [p for p in good if p[0] == good[0][0]]
        up = sign * (f((0, 1)) - f((0, 0))) > 0
        return "attained", str(sign * top), pt(same[-1] if up else same[0]), text(len(good) == 1)
    zero = f((0, 0))
    if any(sign * (f(d) - zero) > 0 for d in rays):
        return "unbounded", NO, NO, NO
    verts = corners(rows)
    base = verts or feet(rows)
    top = max(sign * f(p) for p in base)
    good = [p for p in base if sign * f(p) == top]
    flat = [d for d in rays if f(d) == zero] if None in (*shadow(rows, 0)[::2], *shadow(rows, 1)[::2]) else []
    # Tập đạt giá trị tốt nhất: miền cắt đường mức.
    a, b = f((1, 0)) - zero, f((0, 1)) - zero
    face = [*rows, (a, b, sign * top - zero, False), (-a, -b, zero - sign * top, False)]
    x, y = shadow(face, 0), shadow(face, 1)
    if x is None or y is None:
        return "unattained", str(sign * top), NO, NO
    single = None not in (x[0], x[2], y[0], y[2]) and x[0] == x[2] and y[0] == y[2]
    here = [p for p in good if p in verts and inside(p, rows)]
    mid = tuple(sum(p[i] for p in good) / Fr(len(good)) + sum(d[i] for d in flat) for i in (0, 1))
    assert inside(here[0] if here else mid, rows)
    return "attained", str(sign * top), pt(here[0] if here else mid), text(single)


def put(x):
    return f"({x})" if x < 0 else str(x)


def solve(expr, region=None, vars=None, goal="both", integer="false"):
    v = plane(region if region and not vars else expr, vars)
    form = linear(expr, v)
    a, b, c = form[v[0]][0], form[v[1]][0], form[1][0]
    out = {k: NO for k in FIELDS} | {"coeffs": row([a, b, c])}
    if not region:
        return out

    def f(p):
        return a * p[0] + b * p[1] + c

    rows = half(read(region, v))
    empty = shadow(rows, 0) is None or shadow(rows, 1) is None
    verts = [] if empty else corners(rows)
    if verts:
        out["vertex-values"] = row(map(f, verts))
        tail = f" + {put(c)}" if c else ""
        out["steps"] = ", ".join(f"{pt(p)}: {a}*{put(p[0])} + {put(b)}*{put(p[1])}{tail} = {f(p)}" for p in verts)
    for side, sign in (("max", 1), ("min", -1)):
        if goal in (side, "both"):
            out.update(zip([f"{side}-{k}" for k in ("status", "value", "point", "unique")], best(rows, f, sign, integer == "true")))
    return out


EDGE = [
    {"expr": "3x + 2y", "region": "x >= 0, y >= 0, x + y <= 4"},
    {"expr": "2x + 2y", "region": "x >= 0, y >= 0, x + y <= 4"},
    {"expr": "5", "region": "0 <= x <= 2, 0 <= y <= 3"},
    {"expr": "x + y", "region": "x <= 0, x >= 2, y >= 0"},
    {"expr": "x + y", "region": "x >= 0, y >= 0"},
    {"expr": "x", "region": "x > 0, x < 3, 0 <= y <= 2"},
    {"expr": "x + y", "region": "x >= 0, y >= 0, 2x + 3y <= 7", "integer": "true"},
    {"expr": "x + y", "region": "x >= 0, y >= 0", "integer": "true"},
    {"expr": "4a - b + 2", "region": "a >= 0, b >= 0, a + b <= 3", "vars": "a, b", "goal": "max"},
    {"expr": "x + y", "region": "1 <= x + y <= 3"},
    {"expr": "x - y", "region": "1 <= x + y <= 3"},
    {"expr": "x", "region": "x >= 1, 0 < y < 2", "goal": "min"},
    {"expr": "3x - 2y + 1"},
    {"expr": "x*y"},
    {"expr": "x + z", "region": "x >= 0, y >= 0"},
]
EXAMPLES = [
    ({"expr": "3x + 2y", "region": "x >= 0, y >= 0, x + y <= 4"}, {"max-value": "12", "max-point": "(4, 0)", "min-value": "0", "vertex-values": "0, 12, 8"}),
    ({"expr": "x", "region": "x > 0, x < 3, 0 <= y <= 2"}, {"max-status": "unattained", "max-value": "3"}),
    ({"expr": "x + y", "region": "x >= 0, y >= 0, 2x + 3y <= 7", "integer": "true"}, {"max-value": "3", "max-point": "(2, 1)", "max-unique": "false"}),
]


def some(rng):
    expr = f"{rng.randint(-4, 4)}x + {rng.randint(0, 4)}y" + rng.choice(["", " + 3", " - 1/2"])
    return {"expr": expr, "region": some_region(rng), "integer": rng.choice(["false", "false", "true"])}


cases = make_cases(EDGE, some, 120)

if __name__ == "__main__":
    cli(sys.modules[__name__])
