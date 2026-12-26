"""Oracle của Path (fastgraph). Viết từ định nghĩa toán, không từ mã TeX (luật T11)."""
import heapq
import re
import sys
from itertools import combinations
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from oracle import Fail, cli  # noqa: E402

OBJECT = "Path"
COMMAND = "GraphSolvePath"
FIELDS = ["distance", "path", "max-flow", "matching-size"]


def _parse_graph(raw):
    adj = {}
    for item in str(raw).split(","):
        t = item.strip()
        if not t:
            continue
        if ":" in t:
            edge_s, w_s = t.split(":", 1)
            if not re.fullmatch(r"\+?\d+", w_s.strip()):
                raise Fail("bad-input")
            w = int(w_s.strip())
        else:
            edge_s, w = t, 1
        if "-" not in edge_s:
            raise Fail("bad-input")
        u, v = [p.strip() for p in edge_s.split("-", 1)]
        if not u or not v or u == v or "-" in v:
            raise Fail("bad-input")
        adj.setdefault(u, []).append((v, w))
        adj.setdefault(v, []).append((u, w))
    return adj


def _max_flow(adj, src, dst):
    """Luồng cực đại = lát cắt nhỏ nhất: duyệt mọi tập chứa src, không chứa dst."""
    if src == dst:
        return 0
    rest = [v for v in adj if v not in (src, dst)]
    best = None
    for k in range(len(rest) + 1):
        for part in combinations(rest, k):
            side = {src, *part}
            cut = sum(w for u in side for v, w in adj[u] if v not in side)
            best = cut if best is None else min(best, cut)
    return best


def _matching(adj):
    """Thử mọi tập cạnh đôi một không chung đỉnh, từ lớn xuống nhỏ."""
    es = sorted({tuple(sorted((u, v))) for u in adj for v, _ in adj[u]})
    for k in range(len(adj) // 2, 0, -1):
        if any(len({x for e in pick for x in e}) == 2 * k for pick in combinations(es, k)):
            return k
    return 0


def solve(graph, source=None, target_node=None, op=None, **kwargs):
    if target_node is None:
        target_node = kwargs.get("target-node")
    adj = _parse_graph(graph)
    if not adj:
        raise Fail("bad-input")
    names = []
    for e in str(graph).split(","):
        names += [p.strip() for p in e.split(":")[0].split("-") if p.strip() and p.strip() not in names]
    src = str(source).strip() if source else names[0]
    dst = str(target_node).strip() if target_node else names[-1]
    pairs = str(_matching(adj))
    if src not in adj or dst not in adj:
        return {"distance": "-1", "path": "", "max-flow": "0", "matching-size": pairs}

    dist = {src: 0}
    prev = {}
    pq = [(0, src)]
    while pq:
        d, u = heapq.heappop(pq)
        if d > dist.get(u, 10**18):
            continue
        if u == dst:
            break
        for v, w in sorted(adj[u]):
            nd = d + w
            if nd < dist.get(v, 10**18):
                dist[v] = nd
                prev[v] = u
                heapq.heappush(pq, (nd, v))

    if dst not in dist:
        return {"distance": "-1", "path": "", "max-flow": "0", "matching-size": pairs}
    path = []
    cur = dst
    while cur in prev:
        path.append(cur)
        cur = prev[cur]
    path.append(src)
    path.reverse()
    return {
        "distance": str(dist[dst]),
        "path": ",".join(path),
        "max-flow": str(_max_flow(adj, src, dst)),
        "matching-size": pairs,
    }


def keys(inputs):
    parts = [f"graph = {{{inputs['graph']}}}"]
    if inputs.get("source"):
        parts.append(f"source = {inputs['source']}")
    if inputs.get("target-node"):
        parts.append(f"target-node = {inputs['target-node']}")
    return ", ".join(parts)


EDGE = [
    {"graph": "A-B:2, B-C:3", "source": "A", "target-node": "C"},
    {"graph": "A-B:1, B-C:1, A-C:5", "source": "A", "target-node": "C"},
    {"graph": "A-B:2, C-D:3", "source": "A", "target-node": "D"},
    {"graph": "S-A:6, S-B:3, A-C:4, B-C:6, C-T:7", "source": "S", "target-node": "T"},
    {"graph": "A-B:x, B-C:1", "source": "A", "target-node": "C"},
]

EXAMPLES = [
    (
        {"graph": "A-B:2, B-C:3", "source": "A", "target-node": "C"},
        {"distance": "5", "path": "A,B,C", "max-flow": "2", "matching-size": "1"},
    ),
]


def cases(rng, count):
    out = list(EDGE)
    names = ["A", "B", "C", "D", "E"]
    while len(out) < count:
        nv = rng.randint(3, 5)
        vs = names[:nv]
        es = []
        for i in range(nv):
            for j in range(i + 1, nv):
                if rng.random() < 0.5:
                    w = rng.randint(1, 9)
                    es.append(f"{vs[i]}-{vs[j]}:{w}")
        if not es:
            es.append("A-B:1")
        out.append({"graph": ", ".join(es), "source": vs[0], "target-node": vs[-1]})
    return out


if __name__ == "__main__":
    cli(sys.modules[__name__])
