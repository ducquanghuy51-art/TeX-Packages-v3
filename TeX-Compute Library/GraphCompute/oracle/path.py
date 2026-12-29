"""Oracle của Path (fastgraph). Viết từ định nghĩa toán, không từ mã TeX (luật T11).

Khoảng cách tính bằng cách lặp công thức Bellman tới khi ổn định. Khi có nhiều
đường ngắn nhất thì lấy cha gặp trước, theo thứ tự đỉnh và cạnh của đồ thị.
"""
import math
import sys
from fractions import Fraction as Fr
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _chung import NO, bad, keys, make_cases, row, text  # noqa: E402,F401
from oracle import cli  # noqa: E402

OBJECT = "Path"
COMMAND = "GraphSolvePath"
FIELDS = ["distance", "path", "distances", "order", "parents", "steps", "has-negative-cycle", "diameter", "radius", "centers"]
FAR = math.inf


def far(x):
    return "infinity" if x == FAR else text(x)


def study_all(n, arcs):
    """Khoảng cách mọi cặp và có chu trình âm hay không."""
    D = [[0 if i == j else FAR for j in range(n)] for i in range(n)]
    for turn in range(n + 1):
        change = False
        for s in range(n):
            for a, b, w in arcs:
                if D[s][a] + w < D[s][b]:
                    D[s][b], change = D[s][a] + w, True
        if not change:
            return D, False
    return D, True


def solve(graph, source=None, target=None, method="auto", **draw):
    from graph import read_edges
    way = str(draw.get("_directed", "")) == "true"
    names, es = read_edges(graph, [], way, False)
    n = len(names)
    bad(source is not None and source not in names or target is not None and target not in names)
    s = names.index(source) if source else 0
    t = names.index(target) if target else n - 1
    es = [(a, b, Fr(1) if w is None else w) for a, b, w in es]
    arcs = [x for a, b, w in es for x in ([(a, b, w)] if way else [(a, b, w), (b, a, w)])]
    low = min([w for *_, w in es], default=0)
    if method == "auto":
        method = "floyd-warshall" if low < 0 else "dijkstra"
    bad(method == "dijkstra" and low < 0)
    D, negative = study_all(n, arcs)
    ecc = [max(r) for r in D]
    out = {"has-negative-cycle": negative}
    if negative:
        out |= {"diameter": NO, "radius": NO, "centers": NO}
    else:
        out |= {"diameter": far(max(ecc)), "radius": far(min(ecc)),
                "centers": NO if min(ecc) == FAR else row(names[v] for v in range(n) if ecc[v] == min(ecc))}
    up, d, order, steps = {}, {s: Fr(0)}, [], []
    near = [sorted({b for a, b, _ in arcs if a == v}) for v in range(n)]
    if method == "floyd-warshall":
        if negative:
            return {f: text(out.get(f, NO)) for f in FIELDS}
        while True:
            change = False
            for a, b, w in arcs:
                if a in d and d[a] + w < d.get(b, FAR):
                    d[b], up[b], change = d[a] + w, a, True
            if not change:
                break
        B = [[0 if i == j else min([w for a, b, w in arcs if (a, b) == (i, j)], default=FAR) for j in range(n)] for i in range(n)]
        for k in range(n if n < 7 else 0):
            B = [[min(B[i][j], B[i][k] + B[k][j]) for j in range(n)] for i in range(n)]
            steps.append(f"{names[k]}: [" + "; ".join(", ".join(map(far, r)) for r in B) + "]")
    elif method == "dijkstra":
        while len(order) < len(d):
            v = min((x for x in d if x not in order), key=lambda x: (d[x], x))
            order.append(v)
            for a, b, w in arcs:
                if a == v and d[v] + w < d.get(b, FAR):
                    d[b], up[b] = d[v] + w, v
            steps.append(f"{names[v]}: [" + ", ".join(far(d.get(x, FAR)) for x in range(n)) + "]")
    elif method == "bfs":
        order = [s]
        for v in order:
            fresh = [b for b in near[v] if b not in d]
            for b in fresh:
                d[b], up[b] = d[v] + 1, v
            order += fresh
            if fresh:
                steps.append(f"{names[v]}: (" + row(names[b] for b in fresh) + ")")
    else:
        def visit(v):
            order.append(v)
            for b in near[v]:
                if b not in d:
                    d[b], up[b] = d[v] + 1, v
                    steps.append(f"{names[v]}-{names[b]}")
                    visit(b)
        visit(s)
    out["order"] = row(names[v] for v in order) if order else NO
    out["steps"] = ", ".join(steps) if steps else NO
    out["parents"] = ", ".join(f"{names[v]}: {names[up[v]]}" for v in sorted(up))
    if method != "dfs":
        out["distance"], out["distances"] = far(d.get(t, FAR)), ", ".join(far(d.get(v, FAR)) for v in range(n))
    if t in d:
        walk = [t]
        while walk[-1] != s:
            walk.append(up[walk[-1]])
        out["path"] = row(names[v] for v in reversed(walk))
    return {f: text(out.get(f, NO)) for f in FIELDS}


EDGE = [
    {"graph": "A-B:2, B-C:3", "source": "A", "target": "C"},
    {"graph": "A-B:4, A-C:1, C-B:2, B-D:5, C-D:8", "source": "A", "target": "D"},
    {"graph": "A-B:4, A-C:1, C-B:2, B-D:5, C-D:8", "method": "floyd-warshall"},
    {"graph": "A-B:4, A-C:1, C-B:2, B-D:5, C-D:8", "method": "bfs", "source": "C"},
    {"graph": "A-B:4, A-C:1, C-B:2, B-D:5, C-D:8", "method": "dfs"},
    {"graph": "A-B, C-D", "source": "A", "target": "D"},
    {"graph": "A-B, C-D", "source": "A", "target": "D", "method": "dfs"},
    {"graph": "A-B:-1, B-C:2"},
    {"graph": "A-B:-1, B-C:2", "method": "dijkstra"},
    {"graph": "A-B:1/2, B-C:1/3, A-C:1"},
    {"graph": "A-B", "source": "Z"},
    {"graph": "A-A"},
]

EXAMPLES = [
    ({"graph": "A-B:4, A-C:1, C-B:2, B-D:5, C-D:8", "source": "A", "target": "D"}, {"distance": "8", "path": "A, C, B, D", "order": "A, C, B, D", "distances": "0, 3, 1, 8"}),
    ({"graph": "A-B, B-C, A-D, D-C, C-E", "method": "bfs", "source": "A", "target": "E"}, {"distance": "3", "order": "A, B, D, C, E", "path": "A, B, C, E"}),
    ({"graph": "A-B, A-C, B-D, C-D", "method": "dfs"}, {"order": "A, B, D, C", "steps": "A-B, B-D, D-C"}),
]


def some(rng):
    n = rng.randint(3, 7)
    names = [chr(65 + i) for i in range(n)]
    pairs = [(a, b) for a in names for b in names if a < b]
    es = rng.sample(pairs, rng.randint(2, len(pairs)))
    heavy = rng.random() < 0.8
    raw = ", ".join(f"{a}-{b}" + (f":{rng.choice([1, 2, 3, 4, 5, 6, 7, '1/2', '5/3'])}" if heavy else "") for a, b in es)
    used = sorted({v for e in es for v in e})
    return {"graph": raw, "source": rng.choice(used), "target": rng.choice(used), "method": rng.choice(["auto", "dijkstra", "floyd-warshall", "bfs", "dfs"])}


cases = make_cases(EDGE, some, 100)

if __name__ == "__main__":
    cli(sys.modules[__name__])
