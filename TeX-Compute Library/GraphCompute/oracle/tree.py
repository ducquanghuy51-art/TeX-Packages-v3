"""Oracle của Tree (fastgraph). Viết từ định nghĩa toán, không từ mã TeX (luật T11).

Trọng số nhỏ nhất kiểm bằng cách thử mọi tập cạnh; thứ tự lấy cạnh theo đúng lời
thuật toán: cạnh nhẹ nhất trước, bằng nhau thì theo thứ tự của đồ thị.
"""
import itertools
import sys
from fractions import Fraction as Fr
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _chung import bad, keys, make_cases, row, text  # noqa: E402,F401
from oracle import cli  # noqa: E402

OBJECT = "Tree"
COMMAND = "GraphSolveTree"
FIELDS = ["weight", "edges", "components", "steps"]


def solve(graph, source=None, method="kruskal", goal="min"):
    from graph import groups, read_edges
    names, raw = read_edges(graph, [], False, False)
    n = len(names)
    bad(source is not None and source not in names)
    es = [(a, b, Fr(1) if w is None else w, w) for a, b, w in raw]
    sign = -1 if goal == "max" else 1
    line = sorted(es, key=lambda e: sign * e[2])
    size = len(groups(n, [e[:2] for e in es]))

    def show(e):
        return f"{names[e[0]]}-{names[e[1]]}" + ("" if e[3] is None else f":{e[3]}")
    took, steps = [], []
    if method == "kruskal":
        for e in line:
            more = [x[:2] for x in took + [e]]
            good = len(groups(n, more)) == n - len(more)
            steps.append(("take " if good else "skip ") + show(e))
            if good:
                took.append(e)
    else:
        inside = {names.index(source) if source else 0}
        while len(inside) < n:
            e = next((x for x in line if (x[0] in inside) != (x[1] in inside)), None)
            if e is None:
                inside.add(min(set(range(n)) - inside))
                continue
            took.append(e)
            steps.append("take " + show(e))
            inside |= set(e[:2])
    total = sum(e[2] for e in took)
    if len(es) <= 9:
        best = [sum(e[2] for e in c) for c in itertools.combinations(es, n - size) if len(groups(n, [e[:2] for e in c])) == size]
        assert total == (max(best) if goal == "max" else min(best))
    return {"weight": text(total), "edges": row(map(show, took)), "components": str(size), "steps": ", ".join(steps)}


EDGE = [
    {"graph": "A-B:2, B-C:3"},
    {"graph": "A-B:4, A-C:1, C-B:2, B-D:5, C-D:8"},
    {"graph": "A-B:4, A-C:1, C-B:2, B-D:5, C-D:8", "goal": "max"},
    {"graph": "A-B:4, A-C:1, C-B:2, B-D:5, C-D:8", "method": "prim", "source": "D"},
    {"graph": "A-B:1, C-D:2, D-E:-1/2", "method": "prim"},
    {"graph": "A-B, B-C, C-A"},
    {"graph": "A-B", "source": "Z"},
]

EXAMPLES = [
    ({"graph": "A-B:4, A-C:1, C-B:2, B-D:5, C-D:8"}, {"weight": "8", "edges": "A-C:1, C-B:2, B-D:5"}),
    ({"graph": "A-B:4, A-C:1, C-B:2, B-D:5, C-D:8", "goal": "max"}, {"weight": "17", "edges": "C-D:8, B-D:5, A-B:4"}),
]


def some(rng):
    n = rng.randint(3, 7)
    names = [chr(65 + i) for i in range(n)]
    pairs = [(a, b) for a in names for b in names if a < b]
    es = rng.sample(pairs, rng.randint(2, min(12, len(pairs))))
    case = {"graph": ", ".join(f"{a}-{b}:{rng.choice([1, 2, 3, 4, 5, '-1', '1/2', '7/3'])}" for a, b in es), "method": rng.choice(["kruskal", "prim"]), "goal": rng.choice(["min", "max"])}
    if rng.random() < 0.5:
        case["source"] = es[0][1]
    return case


cases = make_cases(EDGE, some, 80)

if __name__ == "__main__":
    cli(sys.modules[__name__])
