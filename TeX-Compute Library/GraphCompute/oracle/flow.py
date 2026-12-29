"""Oracle của Flow (fastgraph). Viết từ định nghĩa toán, không từ mã TeX (luật T11).

Mỗi bước tìm đường tăng ít cạnh nhất, xét cạnh theo thứ tự của đồ thị.
"""
import itertools
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _chung import NO, bad, keys, make_cases, row, text, whole  # noqa: E402,F401
from _mang import Net, some_graph  # noqa: E402,F401
from oracle import cli  # noqa: E402

OBJECT = "Flow"
COMMAND = "GraphSolveFlow"
FIELDS = ["value", "min-cut", "min-cut-edges", "flows", "disjoint-paths", "steps"]


def solve(graph, source, target, disjoint=None):
    g = Net(graph)
    bad(source not in g.names or target not in g.names or source == target)
    bad(any(e[2] < 0 for e in g.es))
    s, t = g.names.index(source), g.names.index(target)
    split = disjoint == "vertex"
    arcs = []

    def add(u, v, there, back):
        arcs.extend([[u, v, there], [v, u, back]])
    first = {}
    for i, (a, b, w, _) in enumerate(g.es):
        first[i] = len(arcs)
        w = 1 if disjoint else w
        if split:
            w = 1 if {a, b} == {s, t} else 10**9
            add((a, 1), (b, 0), w, 0)
            add((b, 1), (a, 0), w, 0)
        else:
            add((a, 0), (b, 0), w, w)
    start, end = (s, 1 if split else 0), (t, 0)
    for v in range(g.n if split else 0):
        add((v, 0), (v, 1), 1, 0)
    value, steps = 0, []
    while True:
        came, line = {start: None}, [start]
        for v in line:
            for i, (a, b, room) in enumerate(arcs):
                if a == v and room > 0 and b not in came:
                    came[b] = i
                    line.append(b)
        if end not in came:
            break
        path, v = [], end
        while came[v] is not None:
            path.insert(0, came[v])
            v = arcs[came[v]][0]
        push = min(arcs[i][2] for i in path)
        for i in path:
            arcs[i][2] -= push
            arcs[i ^ 1][2] += push
        value += push
        names = [g.names[s]]
        for i in path:
            if g.names[arcs[i][1][0]] != names[-1]:
                names.append(g.names[arcs[i][1][0]])
        steps.append("-".join(names) + f": {text(push)}")
    flows, cut, out = [], [], {v: [] for v in range(g.n)}
    for i, e in enumerate(g.es):
        k = first[i]
        f = arcs[k + 1][2] - arcs[k + 3][2] if split else (1 if disjoint else e[2]) - arcs[k][2]
        a, b = e[:2] if f > 0 else e[1::-1]
        if f:
            flows.append(f"{g.pair(a, b)}:{text(abs(f))}")
            out[a].append(b)
        o = 1 if split else 0
        if any((x, o) in came and (y, 0) not in came for x, y in (e[:2], e[1::-1])):
            cut.append(e)
    # Lát cắt có đúng giá trị của luồng: chứng minh luồng cực đại.
    side = [v for v in range(g.n) if ((v, 0) in came and (v, 1) not in came if split else (v, 0) in came)]
    assert value == (len(side) + len(cut) if split else sum(1 if disjoint else e[2] for e in cut))
    paths = []
    for _ in range(int(value) if disjoint else 0):
        p = [s]
        while p[-1] != t:
            v = out[p[-1]].pop(0)
            p = p[:p.index(v)] if v in p else p
            p.append(v)
        paths.append("-".join(g.names[v] for v in p))
    return {"value": text(value), "min-cut": g.row(side), "min-cut-edges": ", ".join(map(g.edge, cut)), "flows": ", ".join(flows),
            "disjoint-paths": ", ".join(paths) if disjoint else NO, "steps": ", ".join(steps)}


PIPES = "S-A:10, S-B:5, A-B:15, A-C:9, B-C:8, A-D:4, C-D:15, C-T:10, D-T:10"
EDGE = [
    {"graph": "S-A:3, A-T:2", "source": "S", "target": "T"},
    {"graph": PIPES, "source": "S", "target": "T"},
    {"graph": PIPES, "source": "S", "target": "T", "disjoint": "edge"},
    {"graph": PIPES, "source": "S", "target": "T", "disjoint": "vertex"},
    {"graph": "A-B:2, C-D:3", "source": "A", "target": "D"},
    {"graph": "A-B:1/2, B-C:1/3, A-C:1", "source": "A", "target": "C"},
    {"graph": "A-B:-1, B-C:2", "source": "A", "target": "C"},
    {"graph": "A-B, B-C", "source": "A", "target": "A"},
]

EXAMPLES = [
    ({"graph": PIPES, "source": "S", "target": "T"}, {"value": "15", "min-cut": "S", "min-cut-edges": "S-A:10, S-B:5"}),
    ({"graph": "A-B, B-C, A-D, D-C, A-C", "source": "A", "target": "C", "disjoint": "vertex"}, {"value": "3", "min-cut": "B, D", "disjoint-paths": "A-B-C, A-D-C, A-C"}),
]


def some(rng):
    raw = some_graph(rng, 3, 7, 14, [1, 2, 3, 4, 5, 6, "1/2", 0])
    used = sorted({v for e in raw.split(", ") for v in e.split(":")[0].split("-")})
    a, b = rng.sample(used, 2)
    case = {"graph": raw, "source": a, "target": b}
    if rng.random() < 0.5:
        case["disjoint"] = rng.choice(["edge", "vertex"])
    return case


cases = make_cases(EDGE, some, 100)

if __name__ == "__main__":
    cli(sys.modules[__name__])
