"""Oracle của Triangle (fasttrig). Viết từ định nghĩa toán (luật T11): dựng tọa độ rồi đo lại."""
import math
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from _chung import NO, bad, keys, make_cases, number, row, split, text  # noqa: E402
from oracle import cli  # noqa: E402

OBJECT = "Triangle"
COMMAND = "TrigSolveTriangle"
FIELDS = ["a", "b", "c", "angle-a", "angle-b", "angle-c", "area", "circumradius", "inradius", "heights", "medians", "status", "perimeter", "semiperimeter", "is-right", "solution-count", "vertices"]


def read(s):
    """Danh sách ba chỗ, chỗ trống là chưa biết; hoặc a: 3, b: 4."""
    out = [None] * 3
    for i, item in enumerate((s or "").strip("{}").split(",")):
        if not item.strip():
            continue
        m = re.fullmatch(r"\s*([A-Za-z])\s*[:=](.*)", item)
        at = "abc".find(m[1].lower()) if m else i
        bad(not 0 <= at < 3)
        v = number(m[2] if m else item)
        bad(v <= 0)
        out[at] = v
    return out


def measure(A, B, C):
    a, b, c = math.dist(B, C), math.dist(C, A), math.dist(A, B)
    S = abs((B[0] - A[0]) * (C[1] - A[1]) - (B[1] - A[1]) * (C[0] - A[0])) / 2

    def corner(P, Q, R):
        u, v = (Q[0] - P[0], Q[1] - P[1]), (R[0] - P[0], R[1] - P[1])
        return math.degrees(math.atan2(2 * S, u[0] * v[0] + u[1] * v[1]))
    angles = [corner(A, B, C), corner(B, C, A), corner(C, A, B)]
    p = a + b + c
    half = [math.dist(P, ((Q[0] + R[0]) / 2, (Q[1] + R[1]) / 2)) for P, Q, R in ((A, B, C), (B, C, A), (C, A, B))]
    return {"a": text(a), "b": text(b), "c": text(c), **{f"angle-{n}": text(v) for n, v in zip("abc", angles)}, "area": text(S), "circumradius": text(a * b * c / 4 / S), "inradius": text(2 * S / p),
            "heights": row([2 * S / a, 2 * S / b, 2 * S / c]), "medians": row(half), "perimeter": text(p), "semiperimeter": text(p / 2), "is-right": text(any(abs(v - 90) < 1e-7 for v in angles)),
            "vertices": ", ".join(f"({text(x)}, {text(y)})" for x, y in (A, B, C))}


def none():
    return {k: NO for k in FIELDS} | {"status": "none", "solution-count": "0"}


def solve(sides=None, angles=None, branch="acute", points=None):
    if points:
        ps = []
        for s in split(points):
            m = re.fullmatch(r"\(([^,;]*)[,;]([^,;]*)\)", s)
            bad(not m)
            ps.append((number(m[1]), number(m[2])))
        bad(len(ps) != 3)
        A, B, C = ps
        if abs((B[0] - A[0]) * (C[1] - A[1]) - (B[1] - A[1]) * (C[0] - A[0])) < 1e-9:
            return none()
        return measure(A, B, C) | {"status": "unique", "solution-count": "1"}
    L, W = read(sides), read(angles)
    known, turned = [i for i in range(3) if L[i]], [i for i in range(3) if W[i]]
    bad((len(known), len(turned)) not in ((3, 0), (2, 1), (1, 2)))
    cases = 1
    if len(known) == 3:
        if 2 * max(L) >= sum(L) - 1e-9:
            return none()
    elif len(known) == 1:
        rest = ({0, 1, 2} - set(turned)).pop()
        W[rest] = 180 - sum(W[i] for i in turned)
        if W[rest] <= 1e-9:
            return none()
        r = L[known[0]] / math.sin(math.radians(W[known[0]]))
        L = [r * math.sin(math.radians(w)) for w in W]
    else:
        k = turned[0]
        w = math.radians(W[k])
        if W[k] >= 180:
            return none()
        i, j = (k + 1) % 3, (k + 2) % 3
        if not L[k]:
            L[k] = math.sqrt(L[i] ** 2 + L[j] ** 2 - 2 * L[i] * L[j] * math.cos(w))
        else:
            if not L[i]:
                i, j = j, i
            # cạnh còn lại t: t^2 - 2 t L[i] cos w + L[i]^2 = L[k]^2
            half, d = L[i] * math.cos(w), L[k] ** 2 - (L[i] * math.sin(w)) ** 2
            if d < -1e-9:
                return none()
            d = 0 if d < 1e-9 else d
            roots = [half + math.sqrt(d), half - math.sqrt(d)]
            if d < 1e-9:
                roots.pop()
            roots = [t for t in roots if t > 1e-9]
            if not roots:
                return none()
            cases = len(roots)
            L[j] = roots[-1 if branch == "obtuse" else 0]
    a, b, c = L
    x = (a * a + c * c - b * b) / 2 / a
    return measure((x, math.sqrt(max(c * c - x * x, 0))), (0, 0), (a, 0)) | {"status": "unique" if cases == 1 else "ambiguous", "solution-count": str(cases)}


EDGE = [
    {"sides": "3, 4, 5"}, {"sides": "5, 5, 5"}, {"sides": "5, 12, 13"}, {"sides": "9, 2, 3"}, {"sides": "2, 9, 3"}, {"sides": "5, 7, ", "angles": " , , 60"}, {"sides": " , 3, 4", "angles": "90, , "},
    {"sides": "10, , ", "angles": " , 45, 60"}, {"sides": " , , 6", "angles": "30, 60, "}, {"sides": " , 5, ", "angles": "120, 25, "}, {"sides": "5, 7, ", "angles": "40, , "},
    {"sides": "5, 7, ", "angles": "40, , ", "branch": "obtuse"}, {"sides": "5, , ", "angles": "100, 80, "}, {"sides": "5, 7, ", "angles": " , , 180"}, {"sides": "3, 4, 5", "angles": " , , 90"},
    {"sides": "3, 4"}, {"sides": "3, -4, 5"}, {"sides": "a: 7, b: 5", "angles": "C: 60"}, {"sides": "sqrt(3), 1, ", "angles": " , 30, "}, {"sides": "sqrt(3), 1, ", "angles": " , 30, ", "branch": "obtuse"},
    {"sides": "2, 1, ", "angles": " , 30, "}, {"sides": "3, 1, ", "angles": " , 30, "}, {"sides": "4, 6, ", "angles": " , 100, "}, {"sides": "6, 4, ", "angles": " , 100, "},
    {"points": "(0, 0), (4, 0), (1, 3)"}, {"points": "(0, 0), (1, 1), (2, 2)"}, {"points": "(0, 0), (1, 1)"}, {"points": "(-1, 2), (3, 5), (sqrt(2), -1)"},
]
EXAMPLES = [
    ({"sides": "3, 4, 5"}, {"angle-c": "90", "area": "6", "circumradius": "2.5", "inradius": "1", "is-right": "true", "heights": "4, 3, 2.4"}),
    ({"sides": "sqrt(3), 1, ", "angles": " , 30, ", "branch": "obtuse"}, {"angle-a": "120", "c": "1", "status": "ambiguous", "solution-count": "2"}),
    ({"sides": "9, 2, 3"}, {"status": "none", "solution-count": "0", "a": "undefined"}),
]


def some(rng):
    a, b = rng.randint(3, 15), rng.randint(3, 15)
    kind = rng.choice(["sides", "between", "facing", "turned", "points"])
    if kind == "sides":
        return {"sides": f"{a}, {b}, {rng.randint(abs(a - b) + 1, a + b - 1)}"}
    if kind == "points":
        return {"points": f"({rng.randint(-5, 0)}, {rng.randint(-5, 5)}), ({rng.randint(1, 6)}, {rng.randint(-5, 5)}), ({rng.randint(-3, 3)}, {rng.randint(6, 9)})"}
    sides, angles = [""] * 3, [""] * 3
    i = rng.randrange(3)
    if kind == "turned":
        sides[i], angles[i - 1], angles[i - 2] = str(a), str(rng.randint(20, 80)), str(rng.choice([30, 45, 60, 71]))
    else:
        sides[i], sides[i - 1] = str(a), str(b)
        angles[i - 2 if kind == "between" else i] = str(rng.choice([30, 45, 60, 90, 120, rng.randint(20, 150)]))
    ca = {"sides": ", ".join(sides), "angles": ", ".join(angles)}
    return ca | ({"branch": "obtuse"} if kind == "facing" and rng.random() < .4 else {})


cases = make_cases(EDGE, some, 150)

if __name__ == "__main__":
    cli(sys.modules[__name__])
