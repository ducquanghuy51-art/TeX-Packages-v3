"""Oracle của Farey (fastgraph). Viết từ định nghĩa toán, không từ mã TeX (luật T11)."""
import math
import sys
from fractions import Fraction as Fr
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _chung import NO, bad, keys, make_cases, parts, row, text, whole  # noqa: E402,F401
from oracle import cli  # noqa: E402

OBJECT = "Farey"
COMMAND = "GraphSolveFarey"
FIELDS = ["terms", "count", "tree", "frobenius", "representable-count"]


def level(x):
    """Tầng của x trong cây Stern-Brocot là tổng các thương của liên phân số."""
    p, q, total = x.numerator, x.denominator, 0
    while q:
        total += p // q
        p, q = q, p % q
    return total


def solve(order=None, depth="3", coins=None):
    out = dict.fromkeys(FIELDS, NO)
    if coins is not None:
        cs = [whole(c, 1, 1000) for c in parts(coins)]
        bad(len(cs) > 10)
        if math.gcd(*cs) == 1 and 1 not in cs:
            top = 2 * max(cs) ** 2  # chặn trên của Schur
            can = [True] + [False] * top
            for n in range(1, top + 1):
                can[n] = any(c <= n and can[n - c] for c in cs)
            g = max(n for n in range(top + 1) if not can[n])
            out.update({"frobenius": g, "representable-count": sum(can[:g + 1])})
    else:
        n, d = whole(order, 1, 40), whole(depth, 1, 6)
        terms = sorted({Fr(a, b) for b in range(1, n + 1) for a in range(b + 1)})
        near = {Fr(a, b) for a in range(1, 14) for b in range(1, 14)}
        rows = [row(sorted(x for x in near if level(x) == k)) for k in range(1, d + 1)]
        out.update({"terms": row(terms), "count": len(terms), "tree": "; ".join(rows)})
    return {k: text(v) for k, v in out.items()}


EDGE = [
    {"order": "5"},
    {"order": "1", "depth": "1"},
    {"order": "12", "depth": "6"},
    {"order": "0"},
    {"order": "4", "depth": "7"},
    {"order": "x"},
    {"coins": "6, 9, 20"},
    {"coins": "4, 6"},
    {"coins": "1, 5"},
    {"coins": "7"},
    {"coins": "3, 0"},
    {"coins": "97, 89"},
]
EXAMPLES = [
    ({"order": "4", "depth": "3"}, {"terms": "0, 1/4, 1/3, 1/2, 2/3, 3/4, 1", "count": "7", "tree": "1; 1/2, 2; 1/3, 2/3, 3/2, 3", "frobenius": "undefined"}),
    ({"coins": "3, 5"}, {"frobenius": "7", "representable-count": "4", "terms": "undefined"}),
    ({"coins": "6, 9, 20"}, {"frobenius": "43"}),
    ({"order": "0"}, "bad-input"),
]


def some(rng):
    if rng.random() < .3:
        return {"order": str(rng.randint(1, 15)), "depth": str(rng.randint(1, 6))}
    return {"coins": ", ".join(str(rng.randint(2, 60)) for _ in range(rng.randint(2, 5)))}


cases = make_cases(EDGE, some, 100)


if __name__ == "__main__":
    cli(sys.modules[__name__])
