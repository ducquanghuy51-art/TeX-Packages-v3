"""Oracle của Matching (fastgraph). Viết từ định nghĩa toán, không từ mã TeX (luật T11).

Cỡ cặp ghép kiểm bằng cách thử mọi tập cạnh; các đường tăng xét theo thứ tự đỉnh.
"""
import itertools
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _chung import NO, bad, keys, make_cases, row, text, whole  # noqa: E402,F401
from _mang import Net, some_graph  # noqa: E402,F401
from oracle import cli  # noqa: E402

OBJECT = "Matching"
COMMAND = "GraphSolveMatching"
FIELDS = ["size", "edges", "vertex-cover", "hall-violation", "max-independent", "steps"]


def largest(es):
    if not es:
        return 0
    (a, b), rest = es[0], es[1:]
    return max(largest(rest), 1 + largest([e for e in rest if not {a, b} & set(e)]))


def solve(graph, left=None, right=None):
    from extremal import best_group
    g = Net(graph)
    n, es = g.n, [e[:2] for e in g.es]
    side = [0] * n
    for vs, x in ((left, 1), (right, 2)):
        if vs:
            vs = [v.strip() for v in vs.split(",")]
            bad(any(v not in g.names for v in vs))
            for v in vs:
                side[g.names.index(v)] = x
            side = [x or 3 - y for x, y in zip(side, [x] * n)]
    if not (left or right):
        for v in range(n):
            if not side[v]:
                side[v], line = 1, [v]
                for u in line:
                    for w in g.near[u]:
                        if not side[w]:
                            side[w] = 3 - side[u]
                            line.append(w)
    two = all(side[a] != side[b] for a, b in es)
    bad(not two and (left or right))
    mate, steps = {}, []

    def paths(v, used):
        """Đường tăng đầu tiên từ v, theo thứ tự đỉnh."""
        for u in g.near[v]:
            if u in used:
                continue
            if u not in mate:
                return [v, u]
            more = paths(mate[u], used | {u, mate[u]})
            if more:
                return [v, u] + more
        return None
    for v in range(n):
        if v not in mate and (not two or side[v] == 1):
            p = paths(v, {v})
            if p:
                mate.update({a: b for i in range(0, len(p), 2) for a, b in ((p[i], p[i + 1]), (p[i + 1], p[i]))})
                steps.append("-".join(g.names[u] for u in p))
    size = len(mate) // 2
    assert size == largest(es)
    out = {"size": size, "steps": ", ".join(steps), "edges": ", ".join(g.pair(a, b) for a, b in sorted(mate.items()) if a < b)}
    if two:
        seen, hall = set(), None
        for v in range(n):
            if side[v] == 1 and v not in mate and v not in seen:
                line = [v]
                for u in line:
                    seen.add(u)
                    for w in g.near[u]:
                        if w not in seen:
                            seen.add(w)
                            line.append(mate[w])
                hall = hall or sorted(u for u in seen if side[u] == 1)
        cover = [v for v in range(n) if (side[v] == 1) != (v in seen)]
        if hall:
            assert len({w for u in hall for w in g.near[u]}) < len(hall)
        out["hall-violation"] = g.row(hall or [])
        assert len(cover) == size
    else:
        free = best_group(g, False)
        cover = [v for v in range(n) if v not in free]
    assert all(a in cover or b in cover for a, b in es)
    out |= {"vertex-cover": g.row(cover), "max-independent": g.row(v for v in range(n) if v not in cover)}
    return {f: text(out.get(f, NO)) for f in FIELDS}


EDGE = [
    {"graph": "A-X, A-Y, B-X", "left": "A, B"},
    {"graph": "A-X, B-X, C-X, C-Y, C-Z"},
    {"graph": "A-X, B-X, C-X, C-Y, C-Z", "right": "X, Y, Z"},
    {"graph": "A-B, B-C, C-D, D-E, E-A"},
    {"graph": "A-B, B-C, C-A, C-D, D-E, E-F, F-D"},
    {"graph": "A-B, B-C", "left": "A, B"},
    {"graph": "A-B", "left": "Z"},
]

EXAMPLES = [
    ({"graph": "A-X, A-Y, B-X, C-X, C-Y, D-Y, D-Z", "left": "A, B, C, D"}, {"size": "3", "hall-violation": "A, B, C", "vertex-cover": "X, Y, D"}),
    ({"graph": "A-B, B-C, C-D, D-E, E-A"}, {"size": "2", "max-independent": "A, C"}),
]


def some(rng):
    if rng.random() < 0.4:
        return {"graph": some_graph(rng, 3, 7, 9)}
    a, b = [chr(65 + i) for i in range(rng.randint(2, 5))], [chr(80 + i) for i in range(rng.randint(2, 5))]
    pairs = [(x, y) for x in a for y in b]
    es = rng.sample(pairs, rng.randint(2, min(9, len(pairs))))
    case = {"graph": ", ".join(f"{x}-{y}" for x, y in es)}
    if rng.random() < 0.5:
        case["left"] = ", ".join(sorted({x for x, _ in es}))
    return case


cases = make_cases(EDGE, some, 100)

if __name__ == "__main__":
    cli(sys.modules[__name__])
