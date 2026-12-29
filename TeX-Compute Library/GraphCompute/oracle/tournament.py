"""Oracle của Tournament (fastgraph). Viết từ định nghĩa toán, không từ mã TeX (luật T11).

Đội được xếp vào đường đi ngay trước đội đầu tiên mà nó thắng.
"""
import itertools
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _chung import NO, bad, keys, make_cases, row, text, whole  # noqa: E402,F401
from _mang import Net, some_graph  # noqa: E402,F401
from oracle import cli  # noqa: E402

OBJECT = "Tournament"
COMMAND = "GraphSolveTournament"
FIELDS = ["scores", "is-valid-scores", "kings", "cyclic-triples", "max-cyclic-triples", "path", "circuit"]


def build(scores):
    """Đội ít điểm nhất thắng các đội ít điểm nhất còn lại."""
    left, wins = [(s, i) for i, s in enumerate(scores)], set()
    while len(left) > 1:
        left.sort()
        (s, v), left = left[0], left[1:]
        for k, (r, u) in enumerate(left):
            wins.add((v, u) if k < s else (u, v))
            left[k] = (r if k < s else r - 1, u)
    return wins


def ring(n, wins):
    c = [0]
    while True:
        grown = False
        for v in range(n):
            if v not in c:
                i = next((i for i in range(len(c)) if (c[i], v) in wins and (v, c[(i + 1) % len(c)]) in wins), None)
                if i is not None:
                    c.insert(i + 1, v)
                    grown = True
        if not grown:
            two = next(((a, b) for a in range(n) for b in range(n) if a not in c and b not in c and (c[0], a) in wins and (a, b) in wins and (b, c[0]) in wins), None)
            if two is None:
                return c
            c += two


def solve(edges=None, scores=None, vertices=None):
    if scores is not None:
        score = [whole(s, 0, 100) for s in scores.split(",")]
        n = len(score)
        names = [chr(65 + i) for i in range(n)]
        good = sum(score) == n * (n - 1) // 2 and all(sum(c) >= k * (k - 1) // 2 for k in range(n + 1) for c in itertools.combinations(score, k))
        wins = build(score) if good else set()
    else:
        from graph import read_edges
        names, es = read_edges(edges, [v.strip() for v in vertices.split(",")] if vertices else [], True, False)
        n, wins, good = len(names), {e[:2] for e in es}, True
        bad(any(((a, b) in wins) + ((b, a) in wins) != 1 for a, b in itertools.combinations(range(n), 2)))
        score = [sum((v, u) in wins for u in range(n)) for v in range(n)]
    out = {"scores": row(score), "is-valid-scores": good, "max-cyclic-triples": n * (n * n - (1 if n % 2 else 4)) // 24}
    if good:
        assert score == [sum((v, u) in wins for u in range(n)) for v in range(n)]
        out["kings"] = row(names[v] for v in range(n) if all(u == v or (v, u) in wins or any((v, w) in wins and (w, u) in wins for w in range(n)) for u in range(n)))
        out["cyclic-triples"] = sum(len({a for a, b in wins if {a, b} <= set(t)}) == 3 for t in itertools.combinations(range(n), 3))
        path = []
        for v in range(n):
            path.insert(next((i for i, u in enumerate(path) if (v, u) in wins), len(path)), v)
        assert all(x in wins for x in zip(path, path[1:]))
        out["path"] = row(names[v] for v in path)
        c = ring(n, wins)
        whole_ring = len(c) == n > 2
        assert whole_ring == any(all(x in wins for x in zip((0, *p), (*p, 0))) for p in itertools.permutations(range(1, n))) or n < 3
        if whole_ring:
            assert all(x in wins for x in zip(c, c[1:] + c[:1]))
            out["circuit"] = row(names[v] for v in c + c[:1])
    return {f: text(out.get(f, NO)) for f in FIELDS}


EDGE = [
    {"edges": "A-B, B-C, C-A"},
    {"edges": "A-B, B-C, A-C"},
    {"scores": "1, 1, 2, 2"},
    {"scores": "0, 0, 3, 3"},
    {"scores": "2, 2, 2, 2, 2"},
    {"edges": "A-B, B-C"},
    {"edges": "A-B, B-C, C-A", "vertices": "C, B, A"},
    {"scores": "1, x"},
]

EXAMPLES = [
    ({"edges": "A-B, B-C, C-A, A-D, B-D, D-C"}, {"scores": "2, 2, 1, 1", "kings": "A, B, C", "cyclic-triples": "2", "max-cyclic-triples": "2", "path": "D, C, A, B", "circuit": "A, B, D, C, A"}),
    ({"scores": "0, 1, 2, 3"}, {"kings": "D", "cyclic-triples": "0", "path": "D, C, B, A", "circuit": NO}),
]


def some(rng):
    n = rng.randint(3, 6)
    if rng.random() < 0.3:
        score = [0] * n
        for a, b in itertools.combinations(range(n), 2):
            score[rng.choice([a, b])] += 1
        if rng.random() < 0.3:
            score[0] += 1
        return {"scores": row(score)}
    es = [rng.choice([(a, b), (b, a)]) for a, b in itertools.combinations([chr(65 + i) for i in range(n)], 2)]
    rng.shuffle(es)
    return {"edges": ", ".join(f"{a}-{b}" for a, b in es)}


cases = make_cases(EDGE, some, 100)

if __name__ == "__main__":
    cli(sys.modules[__name__])
