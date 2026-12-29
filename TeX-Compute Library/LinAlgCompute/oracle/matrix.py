"""Oracle của Matrix (fastlinalg). Viết từ định nghĩa toán (luật T11)."""
import sys
from fractions import Fraction as Fr
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from _chung import NO, bad, det, grid, keys, make_cases, number, reduce  # noqa: E402
from oracle import cli  # noqa: E402

OBJECT = "Matrix"
COMMAND = "LPSolveMatrix"
FIELDS = ["rows", "cols", "entries", "rank", "det", "trace", "value", "steps"]


def read(s):
    s = str(s).strip()
    s = s[1:-1] if s[:1] == "[" else s
    m = [[number(x) for x in r.split(",")] for r in s.split(";")]
    bad(len({len(r) for r in m}) != 1)
    return m


def times(a, b):
    bad(len(a[0]) != len(b))
    return [[sum((x * y for x, y in zip(r, c)), Fr(0)) for c in zip(*b)] for r in a]


def one(n):
    return [[Fr(i == j) for j in range(n)] for i in range(n)]


def put(x):
    return f"({x})" if x < 0 else str(x)


def work(op, a, right, scalar, power):
    """(ma trận kết quả, lời ghi, số kết quả)."""
    square = len(a) == len(a[0])
    if op in ("add", "sub"):
        b = read(right)
        bad((len(a), len(a[0])) != (len(b), len(b[0])))
        s = 1 if op == "add" else -1
        c = [[x + s * y for x, y in zip(p, q)] for p, q in zip(a, b)]
        return c, f"{grid(a)} {'+' if s > 0 else '-'} {grid(b)} = {grid(c)}", NO
    if op == "mul":
        b = read(right)
        c = times(a, b)
        return c, f"{grid(a)} * {grid(b)} = {grid(c)}", NO
    if op == "dot":
        u, v = (sum(m, []) if min(len(m), len(m[0])) == 1 else bad() for m in (a, read(right)))
        bad(len(u) != len(v))
        s = sum((x * y for x, y in zip(u, v)), Fr(0))
        return [[s]], " + ".join(f"{put(x)}*{put(y)}" for x, y in zip(u, v)) + f" = {s}", str(s)
    if op == "smul":
        k = number(scalar)
        c = [[k * x for x in r] for r in a]
        return c, f"{put(k)} * {grid(a)} = {grid(c)}", NO
    if op == "transpose":
        c = [list(r) for r in zip(*a)]
        return c, f"A = {grid(a)}, A^T = {grid(c)}", NO
    bad(not square)
    if op == "power":
        power = int(power)
        bad(not 0 <= power <= 50)
        c, notes = one(len(a)), []
        for k in range(1, power + 1):
            c = times(c, a)
            notes.append(f"A{'' if k == 1 else f'^{k}'} = {grid(c)}")
        return c, ", ".join(notes) or f"A^0 = {grid(c)}", NO
    bad(det(a) == 0)
    m, _, note = reduce([r + e for r, e in zip(a, one(len(a)))], len(a), back=True)
    c = [r[len(a):] for r in m]
    assert times(a, c) == one(len(a))
    return c, note, NO


def solve(entries=None, op=None, left=None, right=None, scalar=None, power=None, rows=None, cols=None):
    if op:
        c, note, value = work(op, read(left), right, scalar, power)
    else:
        c, note, value = read(entries), None, NO
        if rows or cols:
            flat = sum(c, [])
            if len(c) == 1:
                r = int(rows or len(flat) // int(cols))
                k = int(cols or len(flat) // r)
                bad(r * k != len(flat))
                c = [flat[i * k:i * k + k] for i in range(r)]
            else:
                bad((int(rows or len(c)), int(cols or len(c[0]))) != (len(c), len(c[0])))
    m, piv, plain = reduce(c, len(c[0]))
    square = len(c) == len(c[0])
    return {
        "rows": str(len(c)), "cols": str(len(c[0])), "entries": grid(c), "rank": str(len(piv)),
        "det": str(det(c)) if square else NO,
        "trace": str(sum((c[i][i] for i in range(len(c))), Fr(0))) if square else NO,
        "value": value, "steps": note or plain,
    }


EDGE = [
    {"entries": "1, 2; 3, 4"},
    {"entries": "0, 1, 2; 1, 0, 3; 4, -3, 8"},
    {"entries": "0, 0; 0, 0"},
    {"entries": "-7/3"},
    {"entries": "1, 2, 3, 4, 5, 6", "rows": "2"},
    {"entries": "1, 2, 3, 4, 5, 6", "cols": "2"},
    {"entries": "1, 2, 3, 4, 5, 6", "rows": "4"},
    {"entries": "1, 2; 3, 4", "rows": "2", "cols": "2"},
    {"entries": "1, 2; 3"},
    {"entries": "1, x; 3, 4"},
    {"op": "inv", "left": "[1, 2; 2, 4]"},
    {"op": "inv", "left": "[0, 1, 2; 1, 0, 3; 4, -3, 8]"},
    {"op": "add", "left": "[1, 2]", "right": "[1; 2]"},
    {"op": "mul", "left": "[1, 2]", "right": "[1, 2]"},
    {"op": "power", "left": "[1, 1; 1, 0]", "power": "0"},
    {"op": "power", "left": "[1, 1; 1, 0]", "power": "30"},
    {"op": "power", "left": "[1, 1]", "power": "2"},
    {"op": "dot", "left": "[1, -2, 3]", "right": "[4; 5; 1/2]"},
]
EXAMPLES = [
    ({"entries": "1, 2; 3, 4"}, {"det": "-2", "rank": "2", "trace": "5", "steps": "[1, 2; 3, 4] => R2 - 3 R1 => [1, 2; 0, -2]"}),
    ({"op": "inv", "left": "[1, 2; 3, 4]"}, {"entries": "[-2, 1; 3/2, -1/2]"}),
    ({"op": "power", "left": "[1, 1; 1, 0]", "power": "2"}, {"entries": "[2, 1; 1, 1]", "steps": "A = [1, 1; 1, 0], A^2 = [2, 1; 1, 1]"}),
]


def some(rng):
    def m(r, c):
        return "[" + "; ".join(", ".join(rng.choice(["0", "1", "2", "3", "-1", "-2", "5", "1/2", "-2/3"]) for _ in range(c)) for _ in range(r)) + "]"
    r, c, k = rng.randint(1, 3), rng.randint(1, 3), rng.randint(1, 3)
    op = rng.choice([None, "add", "sub", "mul", "dot", "smul", "power", "transpose", "inv", "inv"])
    if op is None:
        return {"entries": m(r + 1, c + 1)[1:-1]}
    if op in ("add", "sub"):
        return {"op": op, "left": m(r, c), "right": m(r, c)}
    if op == "mul":
        return {"op": op, "left": m(r, k), "right": m(k, c)}
    if op == "dot":
        return {"op": op, "left": m(1, c), "right": rng.choice([m(1, c), m(c, 1)])}
    if op == "smul":
        return {"op": op, "left": m(r, c), "scalar": rng.choice(["2", "-3/2", "0"])}
    if op == "power":
        return {"op": op, "left": m(r, r), "power": str(rng.randint(0, 5))}
    return {"op": op, "left": m(r, c) if op == "transpose" else m(k, k)}


cases = make_cases(EDGE, some, 150)

if __name__ == "__main__":
    cli(sys.modules[__name__])
