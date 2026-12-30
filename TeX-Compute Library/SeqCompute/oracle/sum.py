"""Oracle của Sum (fastseq). Viết từ định nghĩa toán (luật T11)."""
import sys
from fractions import Fraction as Fr
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from _chung import NO, bad, function, keys, make_cases, num, poly_text, row, text, through, whole  # noqa: E402
from oracle import cli  # noqa: E402

OBJECT = "Sum"
COMMAND = "SeqSolveSum"
FIELDS = ["total", "partials", "closed-form", "found-index", "infinite-sum", "sum-kind"]
MOST = 1000
BATCH = 10   # mỗi ca cộng phân số lớn, chia nhỏ để không quá giờ


def exact(vals):
    return all(isinstance(v, Fr) for v in vals)


def kind_of(f, lo):
    """Dạng của số hạng: đa thức, cấp số nhân, hiệu của hai số hạng, hoặc dạng khác."""
    try:
        a = [f(Fr(lo + k)) for k in range(14)]
    except Exception:
        return "other", None
    if not exact(a):
        return "other", None
    p = through(a, lo)
    if len(p) <= 8:
        sums = [sum(a[:k + 1]) for k in range(14)]
        return "polynomial", poly_text(through(sums, lo))
    if all(a) and len({y / x for x, y in zip(a, a[1:])}) == 1:
        r = a[1] / a[0]
        return "geometric", f"({a[0]})*(({r})^(n - {lo} + 1) - 1)/({r} - 1)"
    return split(f, lo, a)


def split(f, lo, a):
    """a_k = A/(k + u) - A/(k + v), với v - u là số nguyên dương nhỏ."""
    inverse = through([1 / x if x else Fr(0) for x in a], lo)
    if len(inverse) != 3:
        return "other", None
    c, b, lead = inverse
    disc = b * b - 4 * lead * c
    gap = None
    for m in range(1, 13):
        if disc == (lead * m) ** 2:
            gap = m
    if gap is None:
        return "other", None
    # 1/a_k = lead (k + u)(k + v)
    u = (b / lead - gap) / 2
    scale = 1 / (lead * gap)
    head = sum(scale / (lo + j + u) for j in range(gap))
    return "telescoping", str(head) + "".join(f" - ({scale})/(n + {j + 1} + ({u}))" for j in range(gap))


def solve(expr, lower="1", upper=None, var="n", threshold=None):
    lo, hi = whole(lower, -9999, 9999), whole(upper, -9999, 9999)
    bad(hi < lo or hi - lo >= MOST)
    f = function(expr, (var,))
    vals = [f(Fr(k)) for k in range(lo, hi + 1)]
    kind, closed = kind_of(f, lo)
    parts, s = [], Fr(0)
    if kind == "other" and hi - lo >= 200:      # quá dài để giữ phân số
        s = 0.0
    for v in vals:
        s += v
        parts.append(s)
    out = {"total": text(s), "partials": row(parts[:30]), "closed-form": closed or NO, "sum-kind": kind,
           "found-index": NO, "infinite-sum": NO}
    if kind == "geometric":
        r = f(Fr(lo + 1)) / f(Fr(lo))
        if abs(r) < 1:
            out["infinite-sum"] = text(f(Fr(lo)) / (1 - r))
    if kind == "telescoping":
        out["infinite-sum"] = closed.split(" - (")[0]
    if kind == "polynomial" and closed == "0":
        out["infinite-sum"] = "0"
    if threshold is not None:
        goal, s, k = num(threshold), Fr(0), lo
        while k < lo + MOST:
            s = (float(s) if k - lo == 200 and kind == "other" else s) + f(Fr(k))
            if s >= goal:
                out["found-index"] = str(k)
                break
            k += 1
    return out


EDGE = [
    {"expr": "n", "lower": "1", "upper": "10"}, {"expr": "k^2", "var": "k", "lower": "1", "upper": "20"},
    {"expr": "1/(k*(k+1))", "var": "k", "lower": "1", "upper": "99"}, {"expr": "3*2^n", "lower": "0", "upper": "8", "threshold": "1000"},
    {"expr": "1/(k*(k+2))", "var": "k", "lower": "1", "upper": "10"}, {"expr": "(1/2)^k", "var": "k", "lower": "1", "upper": "10"},
    {"expr": "1/n", "lower": "1", "upper": "10", "threshold": "3"}, {"expr": "1/((2k-1)*(2k+1))", "var": "k", "lower": "1", "upper": "12"},
    {"expr": "(-1)^n*n", "lower": "1", "upper": "9"}, {"expr": "5", "lower": "3", "upper": "7"}, {"expr": "n", "lower": "5", "upper": "3"},
    {"expr": "1/(n-3)", "lower": "1", "upper": "5"}, {"expr": "0", "lower": "1", "upper": "5"}, {"expr": "(-2/3)^n", "lower": "2", "upper": "6"},
]
EXAMPLES = [
    ({"expr": "1/(k*(k+1))", "var": "k", "lower": "1", "upper": "99"}, {"total": "99/100", "infinite-sum": "1", "sum-kind": "telescoping"}),
    ({"expr": "n^2", "lower": "1", "upper": "3"}, {"partials": "1, 5, 14", "closed-form": "1/3*n^3 + 1/2*n^2 + 1/6*n"}),
    ({"expr": "3*2^n", "lower": "0", "upper": "8", "threshold": "1000"}, {"found-index": "8", "total": "1533"}),
]


def some(rng):
    lo = rng.randint(0, 3)
    pick = rng.randint(0, 3)
    a, b, c = rng.randint(1, 5), rng.randint(-4, 4), rng.randint(1, 4)
    expr = [f"{a}*n^2 + ({b})*n + {c}", f"{a}*({b or 2}/{c})^n", f"{a}/((n+{c})*(n+{c + rng.randint(1, 3)}))", f"({a}*n + {b})/(n + {c})"][pick]
    return {"expr": expr, "lower": str(lo), "upper": str(lo + rng.randint(0, 11))} | ({"threshold": str(rng.randint(1, 60))} if rng.random() < 0.4 else {})


cases = make_cases(EDGE, some, 120)

if __name__ == "__main__":
    cli(sys.modules[__name__])
