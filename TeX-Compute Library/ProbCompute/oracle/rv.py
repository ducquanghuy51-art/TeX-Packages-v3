"""Oracle của RV (fastprob). Viết từ định nghĩa toán, không từ mã TeX (luật T11)."""
import math
import sys
from fractions import Fraction as Fr
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _chung import NO, bad, holds, keys, make_cases, num, pairs, parts, prob, row, share, system, text, whole  # noqa: E402
from oracle import cli  # noqa: E402

OBJECT = "RV"
COMMAND = "ProbSolveRV"
FIELDS = ["n", "x", "p", "cdf", "mean", "mean-square", "variance", "sd", "median", "modes", "pmf-at", "cdf-at", "sf-at", "query-prob", "markov-bound", "chebyshev-bound"]
OLD = {"p": "0: 1/4, 1: 1/2, 2: 1/4", "q": "-1: 1/3, 2: 2/3"}


def setup(cid, inputs):
    """Hai biến có sẵn; dựng lại trước mỗi ca cần tới."""
    if not {"of", "summands"} & set(inputs):
        return []
    return [f"\\ProbSolveRV{{id = {k}, probabilities = {{{v}}}}}" for k, v in OLD.items()]


def table(s, sums=False):
    lines = parts(s, ";")
    if len(lines) == 2:
        names, vals = parts(lines[0]), parts(lines[1])
        bad(len(names) != len(vals))
    else:
        names, vals = zip(*pairs(s))
    if sums:
        c = [prob(v) for v in vals]
        bad(c[-1] != 1 or any(a > b for a, b in zip(c, c[1:])))
        got = [b - a for a, b in zip([Fr(0)] + c, c)]
    else:
        got = system(list(vals))
    return collect(zip([num(n) for n in names], got))


def collect(items):
    out = {}
    for x, p in items:
        out[x] = out.get(x, 0) + p
    return dict(sorted(out.items()))


def join(a, b):
    return collect((x + y, p * q) for x, p in a.items() for y, q in b.items())


def solve(var="X", at=None, query=None, **a):
    if "probabilities" in a:
        t = table(a["probabilities"])
    elif "cumulative" in a:
        t = table(a["cumulative"], True)
    elif "linear" in a:
        u, v = (num(x) for x in parts(a["linear"]))
        t = collect((u * x + v, p) for x, p in table(OLD[a["of"]]).items())
    else:
        names = [a["of"]] * whole(a["copies"], 1, 20) if "of" in a else parts(a["summands"])
        t = {Fr(0): Fr(1)}
        for n in names:
            t = join(t, table(OLD[n]))
    mean, square = sum(x * p for x, p in t.items()), sum(x * x * p for x, p in t.items())
    xs, ps = list(t), list(t.values())
    c = [sum(ps[: i + 1]) for i in range(len(ps))]
    out = {
        "n": len(t), "x": row(xs), "p": row(ps), "cdf": row(c), "mean": mean, "mean-square": square, "variance": square - mean ** 2, "sd": math.sqrt(square - mean ** 2),
        "median": next(x for x, s in zip(xs, c) if s >= Fr(1, 2)), "modes": row(x for x, p in t.items() if p == max(ps)),
        "pmf-at": NO, "cdf-at": NO, "sf-at": NO, "query-prob": NO, "markov-bound": NO, "chebyshev-bound": NO,
    }
    if at is not None:
        v = num(at)
        out.update({"pmf-at": t.get(v, Fr(0)), "cdf-at": sum((p for x, p in t.items() if x <= v), Fr(0)), "sf-at": sum((p for x, p in t.items() if x > v), Fr(0))})
    if query is not None:
        out["query-prob"] = sum((p for x, p in t.items() if holds(query, {var: x})), Fr(0))
    if "markov-a" in a:
        v = num(a["markov-a"])
        bad(v <= 0 or xs[0] < 0)
        out["markov-bound"] = min(Fr(1), mean / v)
    if "chebyshev-k" in a:
        v = num(a["chebyshev-k"])
        bad(v <= 0)
        out["chebyshev-bound"] = min(Fr(1), 1 / v ** 2)
    return {k: text(v) for k, v in out.items()}


EDGE = [
    {"probabilities": "0: 1/4, 1: 1/2, 2: 1/4", "at": "1", "query": "X >= 1", "markov-a": "2", "chebyshev-k": "2"},
    {"probabilities": "1, 2, 3; 0.2, 0.5, auto"},
    {"probabilities": "2: 1/3, 1: 1/3, 2: 1/3", "var": "Y", "query": "Y = 2"},
    {"probabilities": "1: 1/2, 2: 1/3"},
    {"probabilities": "1: 1/2, 2: 2/3"},
    {"probabilities": "-1: 1/2, 1/2: 1/2", "at": "1/2"},
    {"probabilities": "-1: 1/2, 2: 1/2", "markov-a": "1"},
    {"cumulative": "1: 1/4, 2: 3/4, 3: 1"},
    {"cumulative": "1: 1/2, 2: 1/4, 3: 1"},
    {"cumulative": "1: 1/2, 2: 3/4"},
    {"probabilities": "5: 1", "chebyshev-k": "1/2"},
    {"of": "p", "linear": "2, 1"},
    {"of": "q", "linear": "-1/2, 0", "query": "X < 0"},
    {"of": "p", "copies": "4"},
    {"of": "q", "copies": "1"},
    {"of": "p", "copies": "0"},
    {"summands": "p, q", "at": "1"},
    {"summands": "p, p, q"},
]
EXAMPLES = [
    ({"probabilities": "0: 1/4, 1: 1/2, 2: 1/4", "query": "X >= 1"}, {"n": "3", "x": "0, 1, 2", "p": "1/4, 1/2, 1/4", "cdf": "1/4, 3/4, 1", "mean": "1", "mean-square": "3/2", "variance": "1/2", "sd": "0.7071067812", "median": "1", "modes": "1", "pmf-at": NO, "cdf-at": NO, "sf-at": NO, "query-prob": "3/4", "markov-bound": NO, "chebyshev-bound": NO}),
    ({"probabilities": "1: 1/2, 2: 1/3"}, "bad-input"),
]


def some(rng):
    n = rng.randint(1, 6)
    xs = rng.sample(range(-4, 9), n)
    ps = share(rng, n)
    out = {"probabilities": ", ".join(f"{x}: {p}" for x, p in zip(xs, ps))}
    if rng.random() < .3:
        xs.sort()
        out = {"cumulative": ", ".join(f"{x}: {sum(ps[: i + 1])}" for i, x in enumerate(xs))}
    out["query"] = rng.choice([f"X >= {rng.randint(-2, 5)}", "0 <= X < 4", "X^2 > 4", "abs(X) = 1"])
    if rng.random() < .5:
        out["at"] = str(rng.randint(-3, 7))
    return out


cases = make_cases(EDGE, some, 100)


if __name__ == "__main__":
    cli(sys.modules[__name__])
