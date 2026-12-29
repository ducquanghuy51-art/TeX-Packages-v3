"""Oracle của Extremal (fastgraph). Viết từ định nghĩa toán, không từ mã TeX (luật T11).

Thử mọi tập đỉnh, mọi cách chia hai phía, mọi cách đặt đồ thị con.
"""
import itertools
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _chung import NO, bad, keys, make_cases, row, text, whole  # noqa: E402,F401
from _mang import Net, some_graph  # noqa: E402,F401
from oracle import cli  # noqa: E402

OBJECT = "Extremal"
COMMAND = "GraphSolveExtremal"
FIELDS = ["value", "vertices", "edges", "is-free", "witness", "turan-bound", "mantel-bound", "zarankiewicz-bound"]


def best_group(g, joined):
    """Tập lớn nhất; bằng nhau thì đỉnh cuối nhỏ nhất, rồi các đỉnh kề cuối lớn nhất."""
    for size in range(g.n, 0, -1):
        found = [c for c in itertools.combinations(range(g.n), size) if all((b in g.near[a]) == joined for a, b in itertools.combinations(c, 2))]
        if found:
            return min(found, key=lambda c: (c[-1], [-v for v in reversed(c)]))
    return ()


def turan(n, r):
    """Số cạnh nhiều nhất khi chia n đỉnh thành r nhóm."""
    sizes = [n // r + (i < n % r) for i in range(r)]
    return sum(a * b for a, b in itertools.combinations(sizes, 2))


def small(name):
    k = [int(x) for x in name[1:].split(",")]
    if name[0] == "K" and len(k) == 2:
        bad(min(k) < 1)
        return sum(k), [(i, k[0] + j) for j in range(k[1]) for i in range(k[0])]
    n = k[0]
    bad(len(k) > 1 or n < (3 if name[0] == "C" else 2) or n > 8)
    path = [(i, i + 1) for i in range(n - 1)]
    return n, {"K": [(i, j) for j in range(n) for i in range(j)], "P": path, "C": path + [(0, n - 1)]}[name[0]]


def solve(kind, graph, subgraph=None):
    g = Net(graph)
    n, out = g.n, {}
    if kind in ("clique", "independent"):
        c = best_group(g, kind == "clique")
        out = {"value": len(c), "vertices": g.row(c), "edges": ", ".join(g.edge(e) for e in g.es if e[0] in c and e[1] in c)}
        if kind == "clique":
            out |= {"turan-bound": turan(n, len(c)), "mantel-bound": n * n // 4}
    elif kind == "max-cut":
        best = None
        for sides in itertools.product((1, 2), repeat=n - 1):
            sides = (1, *sides)
            w = sum(e[2] for e in g.es if sides[e[0]] != sides[e[1]])
            if best is None or w > best[0]:
                best = w, sides
        w, sides = best
        out = {"value": w, "vertices": g.row(v for v in range(n) if sides[v] == 1), "edges": ", ".join(g.edge(e) for e in g.es if sides[e[0]] != sides[e[1]])}
    else:
        k, pairs = small(subgraph)
        out = {"value": len(g.es), "mantel-bound": n * n // 4, "is-free": True, "witness": "", "edges": ""}
        for p in itertools.permutations(range(n), k):
            if all(p[b] in g.near[p[a]] for a, b in pairs):
                out |= {"is-free": False, "witness": g.row(p), "edges": ", ".join(g.pair(p[a], p[b]) for a, b in pairs)}
                break
        if subgraph[0] == "K" and "," not in subgraph or subgraph == "C3":
            out["turan-bound"] = turan(n, k - 1)
        if "," in subgraph or subgraph == "C4":
            s, t = (2, 2) if subgraph == "C4" else sorted(int(x) for x in subgraph[1:].split(","))
            z = n / 4 * (1 + (4 * (t - 1) * (n - 1) + 1) ** 0.5) if s == 2 else ((t - 1) ** (1 / s) * max(0, n - s + 1) * n ** (1 - 1 / s) + (s - 1) * n) / 2
            out["zarankiewicz-bound"] = f"{z:.6f}"
            assert s != 2 or not out["is-free"] or len(g.es) <= z
    return {f: text(out.get(f, NO)) for f in FIELDS}


EDGE = [
    {"kind": "clique", "graph": "A-B, B-C, C-A"},
    {"kind": "independent", "graph": "A-B, B-C, C-D, D-E, E-A"},
    {"kind": "max-cut", "graph": "A-B:2, B-C:3, C-A:4, C-D:1/2"},
    {"kind": "forbidden", "graph": "A-B, B-C, C-D, D-A", "subgraph": "C4"},
    {"kind": "forbidden", "graph": "A-B, B-C, C-D, D-A", "subgraph": "K3"},
    {"kind": "forbidden", "graph": "A-X, A-Y, A-Z, B-X, B-Y, B-Z", "subgraph": "K2,3"},
    {"kind": "forbidden", "graph": "A-B, B-C", "subgraph": "C2"},
    {"kind": "forbidden", "graph": "A-B, B-C", "subgraph": "K9"},
]

EXAMPLES = [
    ({"kind": "clique", "graph": "A-B, A-C, A-D, B-C, B-D, C-D, D-E, E-A"}, {"value": "4", "vertices": "A, B, C, D", "turan-bound": "9", "mantel-bound": "6"}),
    ({"kind": "max-cut", "graph": "A-B, B-C, C-D, D-E, E-A"}, {"value": "4"}),
    ({"kind": "forbidden", "graph": "A-B, B-C, C-D, D-E, E-A", "subgraph": "K3"}, {"is-free": "true", "value": "5", "mantel-bound": "6", "turan-bound": "6"}),
]


def some(rng):
    kind = rng.choice(["clique", "independent", "max-cut", "forbidden"])
    case = {"kind": kind, "graph": some_graph(rng, 3, 7, 15, [1, 2, 3, "-1", "1/2"] if kind == "max-cut" else None)}
    if kind == "forbidden":
        case["subgraph"] = rng.choice(["K3", "K4", "C3", "C4", "C5", "P3", "P4", "K2,2", "K2,3", "K1,3", "K3,3"])
    return case


cases = make_cases(EDGE, some, 100)

if __name__ == "__main__":
    cli(sys.modules[__name__])
