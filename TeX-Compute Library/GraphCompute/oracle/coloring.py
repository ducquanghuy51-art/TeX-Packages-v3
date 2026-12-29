"""Oracle của Coloring (fastgraph). Viết từ định nghĩa toán, không từ mã TeX (luật T11).

Cách tô chính xác: trong các cách tô ít màu nhất, lấy cách có dãy màu nhỏ nhất.
"""
import itertools
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _chung import NO, bad, keys, make_cases, row, text, whole  # noqa: E402,F401
from _mang import Net, some_graph  # noqa: E402,F401
from oracle import cli  # noqa: E402

OBJECT = "Coloring"
COMMAND = "GraphSolveColoring"
FIELDS = ["chromatic", "colors", "exists", "classes", "mono-clique", "steps"]


def least(n, clash, start=1):
    """Số màu ít nhất và dãy màu nhỏ nhất; clash(i, j) với j < i là hai chỗ phải khác màu."""
    def go(c, k):
        if len(c) == n:
            return c
        for x in range(1, min(k, max(c, default=0) + 1) + 1):
            if all(c[j] != x for j in range(len(c)) if clash(len(c), j)):
                found = go(c + [x], k)
                if found:
                    return found
        return None
    k = start
    while True:
        found = go([], k)
        if found:
            return k, found
        k += 1


def free(g, c, v):
    x = 1
    while any(c[u] == x for u in g.near[v]):
        x += 1
    return x


def five(g):
    from graph import has_minor
    bad(has_minor(tuple(sorted(tuple(sorted(e[:2])) for e in g.es))))
    left, order = list(range(g.n)), []
    while left:
        v = next(v for v in left if sum(u in left for u in g.near[v]) < 6)
        left.remove(v)
        order.insert(0, v)
    c, steps = [0] * g.n, []
    for v in order:
        c[v] = free(g, c, v)
        assert c[v] < 6
        steps.append(f"{g.names[v]}: {c[v]}")
    return c, steps


def classes(c, names):
    return ", ".join("(" + ", ".join(n for n, x in zip(names, c) if x == k) + ")" for k in range(1, max(c) + 1) if k in c)


def mono(n, es, c, size, last):
    """Nhóm một màu đầu tiên có cạnh cuối là `last`."""
    col = {frozenset(e[:2]): x for e, x in zip(es[:last + 1], c)}
    a, b = es[last][:2]
    x = c[last]
    for more in itertools.combinations([v for v in range(n) if v not in (a, b)], size[x - 1] - 2):
        s = (a, b, *more)
        if all(col.get(frozenset(p)) == x for p in itertools.combinations(s, 2)):
            return sorted(s)
    return None


def ramsey(g, colors, sizes):
    size = [whole(s, 2, 9) for s in sizes.split(",")]
    given = [s.strip() for s in colors.split(",")]
    names = [g.pair(*e[:2]) for e in g.es]
    if len(given) > 1:
        bad(len(given) != len(g.es))
        c = [whole(s, 1, len(size)) for s in given]
        hit = next((m for m in (mono(g.n, g.es, c, size, i) for i in range(len(c))) if m), None)
        return {"colors": row(c), "classes": classes(c, names), "exists": hit is None, "mono-clique": g.row(hit or [])}
    k = whole(colors, len(size), len(size))

    def go(c):
        if len(c) == len(g.es):
            return c
        for x in range(1, (min(k, max(c, default=0) + 1) if len(set(size)) == 1 else k) + 1):
            if mono(g.n, g.es, c + [x], size, len(c)) is None:
                found = go(c + [x])
                if found:
                    return found
        return None
    c = go([])
    return {"exists": bool(c)} | ({"colors": row(c), "classes": classes(c, names)} if c else {})


def solve(kind, graph, colors=None, method="exact", sizes=None):
    g = Net(graph)
    if kind == "ramsey":
        out = ramsey(g, colors, sizes)
    elif kind == "five-color":
        c, steps = five(g)
        out = {"exists": True, "colors": row(c), "classes": classes(c, g.names), "steps": ", ".join(steps)}
    else:
        most = whole(colors, 1, 30) if colors else 30
        if kind == "edge":
            es, names, steps = [e[:2] for e in g.es], [g.pair(*e[:2]) for e in g.es], None
            k, c = least(len(es), lambda i, j: bool(set(es[i]) & set(es[j])), max(len(v) for v in g.near))
        else:
            names = g.names
            k, c = least(g.n, lambda i, j: j in g.near[i])
            order = list(range(g.n))
            if method != "exact":
                c, order = [0] * g.n, []
                while len(order) < g.n:
                    rest = [v for v in range(g.n) if not c[v]]
                    v = rest[0] if method == "greedy" else max(rest, key=lambda v: (len({c[u] for u in g.near[v]} - {0}), len(g.near[v]), -v))
                    c[v] = free(g, c, v)
                    order.append(v)
            steps = [f"{names[v]}: {c[v]}" for v in order]
        out = {"chromatic": k, "exists": k <= most}
        if k <= most:
            out |= {"colors": row(c), "classes": classes(c, names)} | ({"steps": ", ".join(steps)} if steps else {})
    return {f: text(out.get(f, NO)) for f in FIELDS}


K = {n: ", ".join(f"{chr(65 + i)}-{chr(65 + j)}" for i, j in itertools.combinations(range(n), 2)) for n in (4, 5, 6)}
CROWN = "A-Y, B-X, A-Z, C-X, B-Z, C-Y"
EDGE = [
    {"kind": "vertex", "graph": "A-B, B-C"},
    {"kind": "vertex", "graph": "A-B, B-C, C-D, D-E, E-A"},
    {"kind": "vertex", "graph": "A-B, B-C, C-D, D-E, E-A", "colors": "2"},
    {"kind": "vertex", "graph": CROWN, "method": "greedy"},
    {"kind": "vertex", "graph": CROWN, "method": "dsatur"},
    {"kind": "edge", "graph": K[4]},
    {"kind": "edge", "graph": K[5]},
    {"kind": "edge", "graph": K[5], "colors": "4"},
    {"kind": "ramsey", "graph": K[5], "colors": "2", "sizes": "3, 3"},
    {"kind": "ramsey", "graph": K[6], "colors": "2", "sizes": "3, 3"},
    {"kind": "ramsey", "graph": K[4], "colors": "1, 1, 2, 1, 2, 2", "sizes": "3, 3"},
    {"kind": "ramsey", "graph": K[4], "colors": "1, 2", "sizes": "3, 3"},
    {"kind": "five-color", "graph": K[4] + ", D-E, E-A"},
    {"kind": "five-color", "graph": K[5]},
    {"kind": "vertex", "graph": "A-B", "colors": "0"},
]

EXAMPLES = [
    ({"kind": "vertex", "graph": "A-B, B-C, C-D, D-E, E-A"}, {"chromatic": "3", "colors": "1, 2, 1, 2, 3", "classes": "(A, C), (B, D), (E)"}),
    ({"kind": "edge", "graph": K[4]}, {"chromatic": "3", "colors": "1, 2, 3, 3, 2, 1"}),
    ({"kind": "ramsey", "graph": K[6], "colors": "2", "sizes": "3, 3"}, {"exists": "false"}),
    ({"kind": "ramsey", "graph": K[5], "colors": "2", "sizes": "3, 3"}, {"exists": "true"}),
]


def some(rng):
    kind = rng.choice(["vertex", "vertex", "edge", "ramsey", "five-color"])
    case = {"kind": kind, "graph": some_graph(rng, 3, 7, 10 if kind == "edge" else 13)}
    if kind == "vertex":
        case["method"] = rng.choice(["greedy", "dsatur", "exact"])
    if kind in ("vertex", "edge") and rng.random() < 0.3:
        case["colors"] = str(rng.randint(2, 4))
    if kind == "ramsey":
        case["sizes"] = rng.choice(["3, 3", "3, 4", "2, 3"])
        case["colors"] = "2" if rng.random() < 0.5 else ", ".join(rng.choice("12") for _ in case["graph"].split(","))
    return case


cases = make_cases(EDGE, some, 100)

if __name__ == "__main__":
    cli(sys.modules[__name__])
