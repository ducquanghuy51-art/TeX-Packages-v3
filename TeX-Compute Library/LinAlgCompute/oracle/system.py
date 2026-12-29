"""Oracle của System (fastlinalg). Viết từ định nghĩa toán (luật T11)."""
import math
import re
import sys
from fractions import Fraction as Fr
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from _chung import NO, bad, det, grid, items, keys, linear, make_cases, names, reduce, row, total  # noqa: E402
from oracle import cli  # noqa: E402

OBJECT = "System"
COMMAND = "LPSolveSystem"
FIELDS = ["status", "rank", "rank-augmented", "det", "solution", "cramer-dets", "inverse", "free-vars", "general-solution", "det-polys", "generic-status", "cases", "steps", "casio-keys"]


def bars(m):
    return str(m[0][0]) if len(m) == 1 else "|" + grid(m)[1:-1] + "|"


def swap(m, j):
    """Ma trận hệ số, cột j (từ 1) thay bằng vế phải; j = 0 thì giữ nguyên."""
    return [[r[-1] if k + 1 == j else x for k, x in enumerate(r[:-1])] for r in m]


def state(m, n):
    r, q = len(reduce(m, n)[1]), len(reduce(m, n + 1)[1])
    return ("none" if q > r else "unique" if r == n else "infinite"), r, q


def numeric(m, v, method):
    n, out = len(v), {k: NO for k in FIELDS}
    status, r, q = state(m, n)
    out |= {"status": status, "rank": str(r), "rank-augmented": str(q), "steps": reduce(m, n)[2]}
    done, piv, _ = reduce(m, n, back=True)
    sol = [done[i][n] for i in range(n)] if status == "unique" else []
    if sol:
        assert all(sum(a * x for a, x in zip(line, sol)) == line[n] for line in m)
        out["solution"] = out["general-solution"] = row(sol)
    if status == "infinite":
        free = [j for j in range(n) if j not in piv]
        out["free-vars"] = row(v[j] for j in free)
        out["general-solution"] = row(v[j] if j in free else total([(done[piv.index(j)][n], "")] + [(-done[piv.index(j)][f], v[f]) for f in free]) for j in range(n))
    if len(m) != n:
        bad(method in ("cramer", "inverse"))
        return out
    dets = [det(swap(m, j)) for j in range(n + 1)]
    out |= {"det": str(dets[0]), "cramer-dets": row(dets[1:])}
    if 1 < n < 5:
        out["casio-keys"] = f"HOME, Equation, Simul Equation, {n} Unknowns, " + ", ".join(f"{x} EXE" for line in m for x in line)
    if method == "cramer":
        label = ["D"] + ["D" + x for x in v]
        notes = [f"{label[j]} = " + (f"{bars(swap(m, j))} = " if n > 1 else "") + str(dets[j]) for j in range(n + 1)]
        out["steps"] = ", ".join(notes + [f"{x} = D{x}/D = {s}" for x, s in zip(v, sol)])
    if status == "unique":
        wide = [line[:n] + [Fr(i == j) for j in range(n)] for i, line in enumerate(m)]
        out["inverse"] = grid([line[n:] for line in reduce(wide, n, back=True)[0]])
    if method == "inverse":
        bad(status != "unique")
        out["steps"] = f"[{'; '.join(v)}] = {out['inverse']} * {grid([[line[n]] for line in m])} = [{'; '.join(map(str, sol))}]"
    return out


# Đa thức của tham số: [p0, p1, p2].
def minor(a, b, c, d):
    """(a0+a1 m)(b0+b1 m) - (c0+c1 m)(d0+d1 m)."""
    return [a[0] * b[0] - c[0] * d[0], a[0] * b[1] + a[1] * b[0] - c[0] * d[1] - c[1] * d[0], a[1] * b[1] - c[1] * d[1]]


def show(p, m):
    out = ""
    for c, name in zip(reversed(p), (f"{m}^2", m, "") if len(p) == 3 else (m, "")):
        if c:
            out += ("-" if c < 0 else "") if not out else (" - " if c < 0 else " + ")
            out += str(abs(c)) if not name else name if abs(c) == 1 else f"{abs(c)}*{name}"
    return out or "0"


def split(k):
    """sqrt(k) = p*sqrt(r), r không có ước chính phương."""
    n, p, d = k.numerator * k.denominator, 1, 2
    while d * d <= n:
        while n % (d * d) == 0:
            n, p = n // (d * d), p * d
        d += 1
    return Fr(p, k.denominator), n


def roots(p):
    """Các nghiệm (phần hữu tỉ, hệ số căn, số dưới căn)."""
    c, b, a = p
    if a == 0:
        return [(-c / b, Fr(0), 1)] if b else []
    disc = b * b - 4 * a * c
    if disc < 0:
        return []
    k, r = split(disc) if disc else (Fr(0), 1)
    k = k / (2 * a)
    mid = -b / (2 * a)
    if r == 1:
        return [(x, Fr(0), 1) for x in {mid - k, mid + k}]
    return [(mid, -abs(k), r), (mid, abs(k), r)]


def value(x):
    return float(x[0]) + float(x[1]) * math.sqrt(x[2])


def root_text(x):
    u, k, r = x
    if not k:
        return str(u)
    n = math.lcm(u.denominator, k.denominator)
    a, b = int(u * n), int(k * n)
    s = ("" if abs(b) == 1 else f"{abs(b)}*") + f"sqrt({r})"
    if not a:
        return ("-" if b < 0 else "") + s + (f"/{n}" if n > 1 else "")
    s = f"{a} {'-' if b < 0 else '+'} {s}"
    return s if n == 1 else f"({s})/{n}"


def quotient(p, d, m):
    """p/d sau khi bỏ nhân tử chung, với hệ số nguyên và mẫu có hệ số đầu dương."""
    def deg(q):
        return max((i for i, c in enumerate(q) if c), default=-1)

    def over(q, r):
        q, out = list(q), [Fr(0)] * 3
        while deg(q) >= deg(r):
            s, k = deg(q) - deg(r), q[deg(q)] / r[deg(r)]
            out[s] = k
            q = [c - (k * r[i - s] if 0 <= i - s < 3 else 0) for i, c in enumerate(q)]
        return out, q

    if deg(p) < 0:
        return "0"
    a, b = p, d
    while deg(b) >= 0:
        a, b = b, over(a, b)[1]
    p, d = over(p, a)[0], over(d, a)[0]
    if deg(d) == 0:
        return show([c / d[0] for c in p], m)
    n = math.lcm(*(c.denominator for c in p + d))
    g = math.gcd(*(int(c * n) for c in p + d)) * (1 if d[deg(d)] > 0 else -1)
    p, d = [c * n / g for c in p], [c * n / g for c in d]
    top = show(p, m)
    return f"({top})/({show(d, m)})" if " " in top else f"{top}/({show(d, m)})"


def parametric(m, v, name, method):
    bad(len(m) != 2 or len(v) != 2 or method not in ("auto", "cramer"))
    (a, b, c), (d, e, f) = m
    polys = [minor(a, e, b, d), minor(c, e, b, f), minor(a, f, c, d)]

    def at(x):
        return state([[p[0] + p[1] * x for p in line] for line in m], 2)

    flat = not any(polys[0])
    found = []
    for p in ([*polys[1:], *([*x, Fr(0)] for line in m for x in line)] if flat else polys[:1]):
        found += [x for x in roots(p) if x not in found]
    usual, rank = "unique", 2
    if flat:
        k = Fr(0)
        while (k, 0, 1) in found:
            k += 1
        usual, rank, _ = at(k)
    special = []
    for x in sorted(found, key=value):
        if x[1]:
            # Nghiệm vô tỉ của D: cả Dx và Dy bằng 0 thì vô số nghiệm, không thì vô nghiệm.
            u, k, r = x
            zero = all(p[0] + p[1] * u + p[2] * (u * u + k * k * r) == 0 and p[1] + 2 * p[2] * u == 0 for p in polys[1:])
            got = ("infinite" if zero else "none", 1)
        else:
            got = at(x[0])[:2]
        if got != (usual, rank):
            special.append(f"{name} = {root_text(x)}: {got[0]}")
    label = ["D"] + ["D" + x for x in v]
    cells = [(a, b, d, e), (c, b, f, e), (a, c, d, f)]
    notes = [f"{t} = |{show(p, name)}, {show(q, name)}; {show(r, name)}, {show(s, name)}| = {show(w, name)}" for t, (p, q, r, s), w in zip(label, cells, polys)]
    out = {k: NO for k in FIELDS} | {
        "status": "parametric", "det-polys": ", ".join(show(p, name) for p in polys),
        "generic-status": usual, "cases": ", ".join(special) or NO}
    if usual == "unique":
        sol = [quotient(p, polys[0], name) for p in polys[1:]]
        out["general-solution"] = ", ".join(sol)
        notes += [f"{x} = D{x}/D = {s}" for x, s in zip(v, sol)]
    return out | {"steps": ", ".join(notes)}


def solve(eq, vars=None, param=None, method="auto"):
    v = names(eq, vars, param)
    bad(not v)
    m = []
    for one in items(eq):
        cut = re.split(r"([<>]=?|=)", one)
        bad(len(cut) != 3 or cut[1] != "=")
        p, q = linear(cut[0], v, param), linear(cut[2], v, param)
        m.append([[p[x][i] - q[x][i] for i in (0, 1)] for x in v] + [[q[1][i] - p[1][i] for i in (0, 1)]])
    return parametric(m, v, param, method) if param else numeric([[x[0] for x in line] for line in m], v, method)


EDGE = [
    {"eq": "2x + y = 5, x - y = 1"},
    {"eq": "2x + y = 5, x - y = 1", "method": "cramer"},
    {"eq": "2x + y = 5, x - y = 1", "method": "inverse"},
    {"eq": "x + y = 2, 2x + 2y = 5", "method": "cramer"},
    {"eq": "x + y = 2, 2x + 2y = 4"},
    {"eq": "x + y = 2, 2x + 2y = 4", "method": "inverse"},
    {"eq": "x + y + z = 6, x - y = 1", "vars": "x, y, z"},
    {"eq": "x + y + z = 6, x - y = 1", "method": "cramer"},
    {"eq": "2x = 3"},
    {"eq": "2x = 3", "method": "cramer"},
    {"eq": "x1 + x2 = 3, x1 - x2 = 1"},
    {"eq": "2x + 3 = y - 1/2, x/3 = y/2"},
    {"eq": "y + z = 1, x + z = 2, x + y = 3"},
    {"eq": "m*x + y = 2, x + m*y = 2", "param": "m"},
    {"eq": "mx + y = 2, x + my = 2", "param": "m"},
    {"eq": "mx + 2y = 1, x + my = 1", "param": "m"},
    {"eq": "mx + y = 1, 2mx + 2y = m", "param": "m"},
    {"eq": "(m+1)x + 2y = 1, x + my = 1", "param": "m"},
    {"eq": "(m-1)x - y = 2, mx + y = m", "param": "m"},
    {"eq": "mx + y = 0, x + my = 0", "param": "m"},
    {"eq": "mx + my = 0, mx + my = m", "param": "m"},
    {"eq": "mx + y = 2, x + my = 2", "param": "m", "method": "inverse"},
    {"eq": "x + y >= 2, x = 1"},
    {"eq": "x*y = 2, x = 1"},
    {"eq": "x + y = 2, x"},
]
EXAMPLES = [
    ({"eq": "2x + y = 5, x - y = 1"}, {
        "solution": "2, 1", "det": "-3", "cramer-dets": "-6, -3", "inverse": "[1/3, 1/3; 1/3, -2/3]",
        "steps": "[2, 1 | 5; 1, -1 | 1] => R2 - 1/2 R1 => [2, 1 | 5; 0, -3/2 | -3/2]"}),
    ({"eq": "mx + y = 2, x + my = 2", "param": "m"}, {
        "det-polys": "m^2 - 1, 2*m - 2, 2*m - 2", "cases": "m = -1: none, m = 1: infinite", "general-solution": "2/(m + 1), 2/(m + 1)"}),
    ({"eq": "x + y = 2, 2x + 2y = 4"}, {"general-solution": "2 - y, y", "free-vars": "y"}),
    ({"eq": "(m+1)x + 2y = 1, x + my = 1", "param": "m"}, {"cases": "m = -2: none, m = 1: none"}),
]


def some(rng):
    if rng.random() < 0.4:
        def c():
            a, b = rng.choice([-1, 0, 0, 1, 2]), rng.randint(-2, 2)
            return "(" + show([Fr(b), Fr(a)], "m").replace(" ", "") + ")"
        return {"eq": f"{c()}x + {c()}y = {c()}, {c()}x + {c()}y = {c()}", "param": "m", "vars": "x, y"}
    n = rng.randint(1, 4)
    k = n if rng.random() < 0.7 else rng.randint(1, 4)
    v = "xyzt"[:n]
    eq = [total([(Fr(rng.randint(-3, 3), rng.choice([1, 1, 2])), x) for x in v]).replace("*", " ") + f" = {rng.randint(-4, 4)}" for _ in range(k)]
    if k > 1 and rng.random() < 0.25:
        eq[-1] = eq[0]
    return {"eq": ", ".join(eq), "vars": ", ".join(v), "method": rng.choice(["auto", "gauss", "cramer", "inverse"] if k == n else ["auto", "gauss"])}


cases = make_cases(EDGE, some, 150)

if __name__ == "__main__":
    cli(sys.modules[__name__])
