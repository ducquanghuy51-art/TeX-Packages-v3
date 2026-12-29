"""Oracle của Distribution (fastprob). Viết từ định nghĩa toán, không từ mã TeX (luật T11)."""
import math
import sys
from fractions import Fraction as Fr
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _chung import NO, bad, holds, keys, make_cases, num, prob, row, text, whole  # noqa: E402,F401
from oracle import cli  # noqa: E402

OBJECT = "Distribution"
COMMAND = "ProbSolveDistribution"
FIELDS = ["support", "pmf", "cdf", "mass", "tail", "mean", "variance", "median", "mode", "pmf-at", "cdf-at", "sf-at", "query-prob", "mean-square", "sd"]


def law(kind, a):
    """(giá trị đầu, giá trị cuối hoặc None, hàm xác suất, kì vọng, phương sai)."""
    if kind in ("binomial", "bernoulli"):
        n, p = (whole(a["n"], 1, 200) if kind == "binomial" else 1), prob(a["p"])
        return 0, n, lambda k: math.comb(n, k) * p ** k * (1 - p) ** (n - k), n * p, n * p * (1 - p)
    if kind == "geometric":
        p = prob(a["p"])
        bad(p == 0)
        return 1, None, lambda k: p * (1 - p) ** (k - 1), 1 / p, (1 - p) / p ** 2
    if kind == "poisson":
        m = num(a["lambda"])
        bad(not 0 < m <= 100)
        return 0, None, lambda k: math.exp(k * math.log(m) - float(m) - math.lgamma(k + 1)), m, m
    if kind == "hypergeom":
        size = whole(a["population"], 1, 99999)
        good, n = whole(a["successes"], 0, size), whole(a["draws"], 0, size)
        p = Fr(good, size)
        spread = n * p * (1 - p) * Fr(size - n, size - 1) if size > 1 else Fr(0)
        return max(0, n - size + good), min(n, good), lambda k: Fr(math.comb(good, k) * math.comb(size - good, n - k), math.comb(size, n)), n * p, spread
    lo = whole(a["lower"], -100000, 100000)
    hi = whole(a["upper"], lo, lo + 200)
    n = hi - lo + 1
    return lo, hi, lambda k: Fr(1, n), Fr(lo + hi, 2), Fr(n * n - 1, 12)


def solve(kind, at=None, query=None, var="X", **a):
    lo, hi, f, mean, spread = law(kind, a)
    last = {"geometric": 10, "poisson": 12}.get(kind, hi)
    if "max-k" in a:
        last = whole(a["max-k"], lo, min(200, hi if hi is not None else 200))
    xs = list(range(lo, last + 1))
    p = [f(k) for k in xs]
    c = [sum(p[: i + 1]) for i in range(len(p))]
    top = max(p)
    out = {
        "support": row(xs), "pmf": row(p), "cdf": row(c), "mass": c[-1], "tail": 1 - c[-1], "mean": mean, "variance": spread, "mean-square": spread + mean ** 2,
        "sd": math.sqrt(spread), "median": next((x for x, s in zip(xs, c) if s >= Fr(1, 2) - Fr(1, 10 ** 12)), NO),
        "mode": row(x for x, q in zip(xs, p) if abs(q - top) < 1e-12), "pmf-at": NO, "cdf-at": NO, "sf-at": NO, "query-prob": NO,
    }

    def chance(true):
        """Cộng các giá trị thỏa; phần vô hạn sau cùng tính bằng phần bù."""
        far = 200 if hi is None else hi
        got = [(k, f(k)) for k in range(lo, far + 1)]
        if hi is None and true(far + 1):
            return 1 - sum(q for k, q in got if not true(k))
        return sum(q for k, q in got if true(k))

    if at is not None:
        v = whole(at, -100000, 100000)
        out.update({"pmf-at": chance(lambda k: k == v), "cdf-at": chance(lambda k: k <= v), "sf-at": chance(lambda k: k > v)})
    if query is not None:
        out["query-prob"] = chance(lambda k: holds(query, {var: Fr(k)}))
    return {k: text(v) for k, v in out.items()}


EDGE = [
    {"kind": "binomial", "n": "4", "p": "1/2", "at": "2", "query": "X >= 3"},
    {"kind": "binomial", "n": "10", "p": "0.3", "query": "2 <= X <= 4"},
    {"kind": "bernoulli", "p": "2/3"},
    {"kind": "geometric", "p": "1/3", "at": "3", "query": "X > 2"},
    {"kind": "geometric", "p": "1/3", "max-k": "4", "query": "X <= 6"},
    {"kind": "poisson", "lambda": "2", "at": "14", "query": "X >= 1"},
    {"kind": "hypergeom", "population": "20", "successes": "8", "draws": "5", "query": "X != 2"},
    {"kind": "uniform", "lower": "1", "upper": "6", "at": "7", "query": "X = 1 or X = 6"},
    {"kind": "uniform", "lower": "-2", "upper": "2", "var": "Y", "query": "Y^2 = 4"},
    {"kind": "binomial", "n": "0", "p": "1/2"},
    {"kind": "geometric", "p": "0"},
    {"kind": "hypergeom", "population": "5", "successes": "8", "draws": "2"},
    {"kind": "uniform", "lower": "3", "upper": "1"},
]
EXAMPLES = [
    ({"kind": "binomial", "n": "4", "p": "1/2", "at": "1"}, {"support": "0, 1, 2, 3, 4", "pmf": "1/16, 1/4, 3/8, 1/4, 1/16", "cdf": "1/16, 5/16, 11/16, 15/16, 1", "mass": "1", "tail": "0", "mean": "2", "variance": "1", "median": "2", "mode": "2", "pmf-at": "1/4", "cdf-at": "5/16", "sf-at": "11/16", "query-prob": NO, "mean-square": "5", "sd": "1"}),
    ({"kind": "geometric", "p": "0"}, "bad-input"),
]


def some(rng):
    kind = rng.choice(["binomial", "bernoulli", "geometric", "poisson", "hypergeom", "uniform"])
    size = rng.randint(2, 25)
    p = f"{rng.randint(1, 5)}/6"
    a = {
        "binomial": {"n": str(rng.randint(1, 12)), "p": p}, "bernoulli": {"p": p}, "geometric": {"p": p}, "poisson": {"lambda": str(Fr(rng.randint(1, 12), 2))},
        "hypergeom": {"population": str(size), "successes": str(rng.randint(0, size)), "draws": str(rng.randint(1, min(size, 9)))},
        "uniform": {"lower": str(rng.randint(-3, 3)), "upper": str(rng.randint(4, 9))},
    }[kind]
    if rng.random() < .5:
        a["at"] = str(rng.randint(0, 8))
    a["query"] = rng.choice([f"X >= {rng.randint(0, 5)}", f"X = {rng.randint(0, 5)}", "1 < X <= 4", "X < 2 or X > 5", "mod(X, 2) = 0" if kind not in ("geometric", "poisson") else "X != 3"])
    return {"kind": kind, **a}


cases = make_cases(EDGE, some, 100)


if __name__ == "__main__":
    cli(sys.modules[__name__])
