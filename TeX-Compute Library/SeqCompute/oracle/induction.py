"""Oracle của Induction (fastseq). Viết từ định nghĩa toán (luật T11)."""
import re
import sys
from fractions import Fraction as Fr
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from _chung import NO, bad, function, keys, make_cases, num, recurrence_of, run, text, whole  # noqa: E402
from oracle import cli  # noqa: E402

OBJECT = "Induction"
COMMAND = "SeqSolveInduction"
FIELDS = ["holds", "base-holds", "step-holds", "base-left", "base-right", "first-failure", "steps"]


def compare(a, mark, b):
    if not (isinstance(a, Fr) and isinstance(b, Fr)) and abs(a - b) <= 1e-9 * max(1, abs(a), abs(b)):
        a = b
    return {"=": a == b, "<": a < b, ">": a > b, "<=": a <= b, ">=": a >= b}[mark]


def solve(kind, start="1", n="20", var="n", **k):
    """Mệnh đề được kiểm với mọi số từ start tới start + n; bước chuyển: đúng ở k thì đúng ở k + 1."""
    lo, most = whole(start, 0, 9999), whole(n, 1, 100)
    names = (var,)
    if kind == "sum":
        f, g = function(k["expr"], names), function(k["rhs"], names)
        sums, s = [], Fr(0)
        for j in range(most + 1):
            s += f(Fr(lo + j))
            sums.append(s)
        sides = [(sums[j], "=", g(Fr(lo + j))) for j in range(most + 1)]
    elif kind == "divisibility":
        f, d = function(k["expr"], names), num(k["divisor"])
        bad(d.denominator != 1 or d < 1)
        sides = []
        for j in range(most + 1):
            v = f(Fr(lo + j))
            bad(not isinstance(v, Fr) or v.denominator != 1)
            sides.append((v % d, "=", Fr(0)))
        first = f(Fr(lo))
    elif kind == "inequality":
        cut = re.split(r"([<>]=?)", k["ineq"])
        bad(len(cut) != 3)
        f, g = function(cut[0], names), function(cut[2], names)
        sides = [(f(Fr(lo + j)), cut[1], g(Fr(lo + j))) for j in range(most + 1)]
    else:
        step, order, _ = recurrence_of(k["recurrence"])
        seq = run(step, order, k["init"], lo, most + 1)
        g = function(k["rhs"], ("n",))
        sides = [(seq[j], "=", g(Fr(lo + j))) for j in range(most + 1)]
    good = [compare(*x) for x in sides]
    fail = next((lo + j for j, ok in enumerate(good) if not ok), None)
    step_ok = all(b or not a for a, b in zip(good, good[1:]))
    a, mark, b = sides[0]
    if kind == "divisibility":
        a = first
        base = f"{text(first)} = {k['divisor']}*{first // num(k['divisor'])}" + (f" + {text(sides[0][0])}" if sides[0][0] else "")
    else:
        base = f"{text(a)} {mark} {text(b)}"
    name = var if kind != "strong" else "n"
    out = {"holds": text(fail is None), "base-holds": text(good[0]), "step-holds": text(step_ok), "base-left": text(a),
           "base-right": NO if kind == "divisibility" else text(b), "first-failure": NO if fail is None else str(fail)}
    out["steps"] = ", ".join([f"{name} = {lo}: {base}", *walk(kind, name, k)])
    return out


def walk(kind, name, k):
    """Giả thiết quy nạp ở k và điều phải chứng minh ở k + 1."""
    def put(expr, value):
        return re.sub(rf"(?<![A-Za-z]){name}(?![A-Za-z])", f"({value})", expr)

    m = "m" if name == "k" else "k"
    at, go = f"{name} = {m}: ", f"{name} = {m} + 1: "
    if kind == "sum":
        g, f = k["rhs"], k["expr"]
        return [at + f"S_{m} = {put(g, m)}", go + f"S_{m} + {put(f, f"{m}+1")} = {put(g, f"{m}+1")}"]
    if kind == "divisibility":
        f, d = k["expr"], k["divisor"]
        return [at + f"{put(f, m)} = {d}*t", go + f"{put(f, f"{m}+1")} = {d}*t + {put(f, f"{m}+1")} - ({put(f, m)})"]
    if kind == "inequality":
        return [at + f"{put(k['ineq'], m)}", go + f"{put(k['ineq'], f"{m}+1")}"]
    return [at + f"u_k = {put(k['rhs'], m)}", go + f"u_(k + 1) = {put(k['rhs'], 'k+1')}"]


EDGE = [
    {"kind": "sum", "expr": "n^2", "rhs": "n*(n+1)*(2*n+1)/6"}, {"kind": "sum", "expr": "n", "rhs": "n^2"},
    {"kind": "sum", "expr": "1/(n*(n+1))", "rhs": "n/(n+1)", "n": "10"}, {"kind": "sum", "expr": "2^k", "rhs": "2^(k+1)-1", "start": "0", "var": "k"},
    {"kind": "divisibility", "expr": "4^n - 1", "divisor": "3"}, {"kind": "divisibility", "expr": "n^3 + 2n", "divisor": "3", "start": "0"},
    {"kind": "divisibility", "expr": "n^2 + n + 1", "divisor": "3"}, {"kind": "divisibility", "expr": "n/2", "divisor": "3"},
    {"kind": "inequality", "ineq": "2^n > n^2", "start": "5"}, {"kind": "inequality", "ineq": "2^n > n^2", "start": "1"},
    {"kind": "inequality", "ineq": "3^n >= 2n + 1", "start": "0"}, {"kind": "inequality", "ineq": "n + 1"},
    {"kind": "strong", "recurrence": "u_n + u_(n-1)", "init": "1, 3", "rhs": "2^n"}, {"kind": "strong", "recurrence": "u_(n+2) = 3u_(n+1) - 2u_n", "init": "3, 5", "rhs": "2^n + 1"},
    {"kind": "strong", "recurrence": "u_{n+1} = 2u_n + 1", "init": "1", "rhs": "2^n - 1", "n": "12"},
]
EXAMPLES = [
    ({"kind": "sum", "expr": "n^2", "rhs": "n*(n+1)*(2*n+1)/6"}, {"holds": "true", "base-left": "1", "base-right": "1"}),
    ({"kind": "inequality", "ineq": "2^n > n^2", "start": "1"}, {"holds": "false", "base-holds": "true", "step-holds": "false", "first-failure": "2"}),
    ({"kind": "divisibility", "expr": "n^2 + n + 1", "divisor": "3"}, {"first-failure": "2", "step-holds": "false"}),
]


def some(rng):
    a, b, c = rng.randint(1, 4), rng.randint(-3, 5), rng.randint(2, 5)
    return rng.choice([
        {"kind": "sum", "expr": f"{a}*n + ({b})", "rhs": f"{a}*n*(n+1)/2 + ({b})*n + {rng.choice([0, 0, 1])}"},
        {"kind": "divisibility", "expr": f"{c}^n + ({b})", "divisor": str(rng.randint(2, 7)), "n": str(rng.randint(3, 20))},
        {"kind": "inequality", "ineq": f"{c}^n >= {a}*n + ({b})", "start": str(rng.randint(0, 3))}])


cases = make_cases(EDGE, some, 80)

if __name__ == "__main__":
    cli(sys.modules[__name__])
