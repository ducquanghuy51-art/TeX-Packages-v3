"""Oracle của Circuit (fastgraph). Viết từ định nghĩa toán, không từ mã TeX (luật T11).

Euler: đi hết đường, hết thì lùi về đỉnh còn cạnh. Hamilton: thử mọi hoán vị.
"""
import itertools
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _chung import NO, bad, keys, make_cases, row, text, whole  # noqa: E402,F401
from _mang import Net, some_graph  # noqa: E402,F401
from oracle import cli  # noqa: E402

OBJECT = "Circuit"
COMMAND = "GraphSolveCircuit"
FIELDS = ["exists", "path", "weight", "odd-vertices", "duplicate-edges", "extra-weight", "satisfies-dirac", "satisfies-ore", "longest-length", "steps"]


def rounds(es, start):
    """Hierholzer, viết đệ quy: mỗi vòng là một đoạn đi không lùi."""
    used, out, runs = set(), [], []

    def visit(v, run):
        while True:
            e = next((i for i, x in enumerate(es) if i not in used and v in x[:2]), None)
            if e is None:
                break
            used.add(e)
            w = es[e][1] if es[e][0] == v else es[e][0]
            if run is None:
                run = [v]
                runs.append(run)
            run.append(w)
            visit(w, run)
            run = None
        out.insert(0, v)
    visit(start, None)
    return out, runs


def fleury(es, start):
    left, walk = list(range(len(es))), [start]
    while left:
        for e in left:
            if walk[-1] not in es[e][:2]:
                continue
            w = es[e][1] if es[e][0] == walk[-1] else es[e][0]
            rest = [i for i in left if i != e]
            seen = {w}
            for _ in rest:
                seen |= {v for i in rest if set(es[i][:2]) & seen for v in es[i][:2]}
            if all(set(es[i][:2]) <= seen for i in rest):
                left, walk = rest, walk + [w]
                break
        else:
            return walk
    return walk


def longest(g):
    adj = {(a, b): w for x, y, w, _ in g.es for a, b in ((x, y), (y, x))}

    def go(v, seen):
        return max([adj[v, u] + go(u, seen | {u}) for u in range(g.n) if (v, u) in adj and u not in seen], default=0) if True else 0

    def best(v, seen):
        return max([0] + [adj[v, u] + best(u, seen | {u}) for u in range(g.n) if (v, u) in adj and u not in seen])
    return max(best(v, {v}) for v in range(g.n))


def hamilton(g, s, goal, closed):
    out = {"satisfies-dirac": g.n > 2 and all(2 * len(g.near[v]) >= g.n for v in range(g.n)),
           "satisfies-ore": g.n > 2 and all(b in g.near[a] or len(g.near[a]) + len(g.near[b]) >= g.n for a, b in itertools.combinations(range(g.n), 2))}
    bad(closed and (goal == "max" or any(e[2] <= 0 for e in g.es)))
    D = g.lengths() if closed else None
    adj = {(a, b): w for x, y, w, _ in g.es for a, b in ((x, y), (y, x))}
    if not closed:
        out["longest-length"] = longest(g)
    tours = []
    for p in itertools.permutations([v for v in range(g.n) if v != s]):
        tour = (s, *p, s)
        steps = list(zip(tour, tour[1:]))
        if g.n < 3 and not closed and g.n < 2:
            continue
        w = sum(D[a][b] for a, b in steps) if closed else sum(adj[x] for x in steps) if all(x in adj for x in steps) else None
        if w is not None and w != float("inf"):
            tours.append((-w if goal == "max" else w, tour))
    out["exists"] = bool(tours)
    if tours:
        w, tour = min(tours)
        out["weight"] = abs(w) if goal != "max" else -w
        if goal != "max":
            out["weight"] = w
        if closed:
            tour = walk(g, D, tour)
        out["path"] = g.row(tour)
    return out


def hop(g, D, a, b):
    """Cạnh đầu tiên, theo thứ tự của đồ thị, nằm trên một đường ngắn nhất từ a tới b."""
    for e in g.es:
        for u, v in (e[:2], e[1::-1]):
            if u == a and e[2] + D[v][b] == D[a][b]:
                return v, e


def walk(g, D, tour):
    out = [tour[0]]
    for b in tour[1:]:
        while out[-1] != b:
            out.append(hop(g, D, out[-1], b)[0])
    return out


def pairings(vs):
    if not vs:
        yield []
    for i in range(1, len(vs)):
        for rest in pairings(vs[1:i] + vs[i + 1:]):
            yield [(vs[0], vs[i])] + rest


def solve(kind, graph, source=None, method="hierholzer", goal="min", **more):
    g = Net(graph)
    bad(source is not None and source not in g.names)
    s = g.names.index(source) if source else 0
    if kind == "hamilton":
        out = hamilton(g, s, goal, str(more.get("closed-walk", "")) == "true")
        return {f: text(out.get(f, NO)) for f in FIELDS}
    bad(kind == "postman" and any(e[2] <= 0 for e in g.es))
    odd = [v for v in range(g.n) if sum(v in e[:2] for e in g.es) % 2]
    out, es, extra = {"odd-vertices": g.row(odd)}, list(g.es), []
    if kind == "euler":
        fine = not odd or len(odd) == 2
        if len(odd) == 2:
            s = s if source else odd[0]
            fine = s in odd
    else:
        D = g.lengths()
        cost, best = min((sum(D[a][b] for a, b in p), p) for p in pairings(odd))
        fine = cost != float("inf")
        for a, b in best if fine else []:
            while a != b:
                a, e = hop(g, D, a, b)
                extra.append(e)
        es += extra
    path, runs = rounds(es, s) if fine else ([], [])
    out["exists"] = fine and len(path) == len(es) + 1
    if out["exists"]:
        steps = ["-".join(g.names[v] for v in r) for r in runs]
        if kind == "euler" and method == "fleury":
            path = fleury(es, s)
            steps = [g.pair(a, b) for a, b in zip(path, path[1:])]
        assert sorted(map(sorted, zip(path, path[1:]))) == sorted(sorted(e[:2]) for e in es)
        out |= {"path": g.row(path), "steps": ", ".join(steps), "weight": sum(e[2] for e in es)}
        if kind == "postman":
            out |= {"duplicate-edges": ", ".join(map(g.edge, extra)), "extra-weight": sum(e[2] for e in extra)}
    return {f: text(out.get(f, NO)) for f in FIELDS}


HOUSE = "A-B, B-C, C-D, D-A, A-C, B-D, C-E, D-E"
FIVE = "A-B:3, A-C:4, A-D:2, B-C:5, B-D:6, C-D:1, B-E:2, D-E:7, C-E:3"
EDGE = [
    {"kind": "euler", "graph": "A-B, B-C, C-A"},
    {"kind": "euler", "graph": HOUSE},
    {"kind": "euler", "graph": HOUSE, "method": "fleury", "source": "B"},
    {"kind": "euler", "graph": HOUSE, "source": "C"},
    {"kind": "euler", "graph": "A-B, C-D, D-E, E-C, A-F, F-B"},
    {"kind": "hamilton", "graph": FIVE},
    {"kind": "hamilton", "graph": FIVE, "goal": "max", "source": "D"},
    {"kind": "hamilton", "graph": "A-B:1, B-C:2, B-D:3, C-D:1", "closed-walk": "true"},
    {"kind": "hamilton", "graph": "A-B, B-C, B-D"},
    {"kind": "postman", "graph": FIVE},
    {"kind": "postman", "graph": "A-B:2, C-D:3"},
    {"kind": "postman", "graph": "A-B:0, B-C:3"},
    {"kind": "postman", "graph": "A-B:1, B-C:2, C-A:3", "source": "C"},
    {"kind": "euler", "graph": "A-B", "source": "Z"},
]

EXAMPLES = [
    ({"kind": "euler", "graph": HOUSE}, {"exists": "true", "odd-vertices": "A, B"}),
    ({"kind": "hamilton", "graph": "A-B:3, A-C:4, A-D:2, B-C:5, B-D:6, C-D:1"}, {"weight": "11", "path": "A, B, C, D, A"}),
    ({"kind": "postman", "graph": "A-B:1, B-C:2, C-D:3, D-A:4, A-C:5"}, {"extra-weight": "3", "weight": "18", "duplicate-edges": "A-B:1, B-C:2"}),
]


def some(rng):
    kind = rng.choice(["euler", "hamilton", "postman"])
    raw = some_graph(rng, 3, 6, 11, [1, 2, 3, 4, 5, "1/2"] if kind != "euler" or rng.random() < 0.3 else None)
    case = {"kind": kind, "graph": raw}
    if rng.random() < 0.4:
        case["source"] = raw.split("-")[0]
    if kind == "euler" and rng.random() < 0.4:
        case["method"] = "fleury"
    if kind == "hamilton":
        case |= rng.choice([{}, {"goal": "max"}, {"closed-walk": "true"}])
    return case


cases = make_cases(EDGE, some, 90)

if __name__ == "__main__":
    cli(sys.modules[__name__])
