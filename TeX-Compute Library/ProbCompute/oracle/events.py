"""Oracle của Events (fastprob). Viết từ định nghĩa toán, không từ mã TeX (luật T11)."""
import itertools
import re
import sys
from fractions import Fraction as Fr
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _chung import NO, bad, holds, keys, make_cases, pairs, parts, prob, row, share, text  # noqa: E402,F401
from oracle import Fail, cli  # noqa: E402

OBJECT = "Events"
COMMAND = "ProbSolveEvents"
FIELDS = ["names", "regions", "region-probs", "is-independent", "is-exclusive", "p-union", "p-neither", "p-given", "query-prob", "query-regions", "p-only"]


def reduce(rows, n):
    """Nghiệm duy nhất của hệ phương trình tuyến tính, hoặc lỗi."""
    rows, pivots = [r[:] for r in rows], []
    for c in range(n):
        i = next((i for i in range(len(pivots), len(rows)) if rows[i][c]), None)
        bad(i is None)
        k = len(pivots)
        rows[k], rows[i] = rows[i], rows[k]
        rows[k] = [x / rows[k][c] for x in rows[k]]
        for j, r in enumerate(rows):
            if j != k and r[c]:
                rows[j] = [x - r[c] * y for x, y in zip(r, rows[k])]
        pivots.append(c)
    bad(any(r[n] for r in rows[n:]))
    return [rows[i][n] for i in range(n)]


def solve(probabilities, names=None, independent="false", exclusive="false", query=None, given=None):
    given_probs = pairs(probabilities)
    if names:
        letters = parts(names)
    else:
        letters = list(dict.fromkeys(w for k, _ in given_probs for w in re.findall(r"\w+", k) if w not in ("and", "or", "not")))
    n = len(letters)
    bad(not 1 <= n <= 3)
    regions = [dict(zip(letters, ((m >> i) & 1 for i in range(n)))) for m in range(2 ** n)]
    line = lambda c: [Fr(holds(c, e)) for e in regions]  # noqa: E731
    rows = [[Fr(1)] * len(regions) + [Fr(1)]]
    single = {}
    for k, v in given_probs:
        v = prob(v)
        side = parts(k, "/")
        if len(side) == 2:
            under = line(side[1])
            rows.append([a * b - v * b for a, b in zip(line(side[0]), under)] + [Fr(0)])
        else:
            rows.append(line(k) + [v])
            if k in letters:
                single[k] = v
    twos = [c for k in range(2, n + 1) for c in itertools.combinations(letters, k)]
    if exclusive == "true":
        rows += [line("&".join(c)) + [Fr(0)] for c in itertools.combinations(letters, 2)]
    if independent == "true":
        bad(len(single) < n)
        for c in twos:
            v = Fr(1)
            for x in c:
                v *= single[x]
            rows.append(line("&".join(c)) + [v])
    p = reduce(rows, len(regions))
    bad(min(p) < 0)
    measure = lambda c: sum(q for q, e in zip(p, regions) if holds(c, e))  # noqa: E731
    one = {x: measure(x) for x in letters}
    alone = [sum(q for q, e in zip(p, regions) if e[x] and sum(e.values()) == 1) for x in letters]
    free = True
    for c in twos:
        v = Fr(1)
        for x in c:
            v *= one[x]
        free = free and measure("&".join(c)) == v
    out = {
        "names": ", ".join(letters), "regions": len(regions), "region-probs": row(p), "is-independent": free,
        "is-exclusive": all(measure("&".join(c)) == 0 for c in itertools.combinations(letters, 2)),
        "p-union": 1 - p[0], "p-neither": p[0], "p-given": NO, "query-prob": NO, "query-regions": NO, "p-only": row(alone),
    }
    if given:
        out["p-given"] = measure(given)
    if query:
        cond = given or f"{letters[0]} or not {letters[0]}"
        if measure(cond) == 0:
            raise Fail("zero-division")
        hit = [i for i, e in enumerate(regions) if holds(query, e) and holds(cond, e)]
        out["query-prob"] = sum(p[i] for i in hit) / measure(cond)
        out["query-regions"] = ", ".join("".join(str(v) for v in regions[i].values()) for i in hit)
    return {k: text(v) for k, v in out.items()}


EDGE = [
    {"probabilities": "A: 1/2, B: 1/3, A&B: 1/6", "query": "A|B"},
    {"probabilities": "A: 1/2, B: 1/3", "independent": "true", "query": "A and not B", "given": "A or B"},
    {"probabilities": "A: 1/2, B: 1/3", "exclusive": "true", "query": "A|B"},
    {"probabilities": "A: 1/2, B: 1/3, A or B: 2/3", "query": "A", "given": "B"},
    {"probabilities": "B: 1/4, A/B: 1/2, A/not B: 1/3", "query": "B", "given": "A"},
    {"probabilities": "A: 0.6, B: 0.5, A&B: 0.3"},
    {"probabilities": "A: 1/2, B: 1/3"},
    {"probabilities": "A: 1/2, B: 1/3, A&B: 1/2"},
    {"probabilities": "A: 3/2"},
    {"probabilities": "A: 1/3", "query": "not A"},
    {"probabilities": "A: 1/2, B: 1/2, C: 1/2", "independent": "true", "query": "A&B&C"},
    {"probabilities": "A: 0, B: 1/2, A&B: 0", "query": "B", "given": "A"},
]
EXAMPLES = [
    ({"probabilities": "A: 1/2, B: 1/3, A&B: 1/6", "query": "A|B"}, {"names": "A, B", "regions": "4", "region-probs": "1/3, 1/3, 1/6, 1/6", "is-independent": "true", "is-exclusive": "false", "p-union": "2/3", "p-neither": "1/3", "p-given": "undefined", "query-prob": "2/3", "query-regions": "10, 01, 11", "p-only": "1/3, 1/6"}),
    ({"probabilities": "A: 1/2, B: 1/3"}, "bad-input"),
]


def some(rng):
    n = rng.randint(2, 3)
    letters = "ABC"[:n]
    p = share(rng, 2 ** n)
    asked = {"query": rng.choice(["A|B", "A and not B", "not (A or B)", "A&B"])}
    if rng.random() < .5:
        asked["given"] = rng.choice(["B", "A or B", "not A"])
    if rng.random() < .3:
        return {"probabilities": ", ".join(f"{x}: {rng.randint(1, 5)}/6" for x in letters), "independent": "true", **asked}
    line = []
    for k in range(1, n + 1):
        for c in itertools.combinations(range(n), k):
            v = sum(q for m, q in enumerate(p) if all((m >> i) & 1 for i in c))
            line.append(f"{'&'.join(letters[i] for i in c)}: {v}")
    return {"probabilities": ", ".join(line), **asked}


cases = make_cases(EDGE, some, 100)


if __name__ == "__main__":
    cli(sys.modules[__name__])
