"""Oracle của Graph (fastgraph). Viết từ định nghĩa toán, không từ mã TeX (luật T11).

Liên thông, cầu, đỉnh khớp, κ, λ tìm bằng cách xóa thử; cây khung đếm bằng
định thức phân số; tính phẳng theo định lý Wagner (không có định thức con K5, K3,3).
Các trường có nhiều đáp án đúng (odd-cycle, faces, kuratowski) không so ở đây.
"""
import itertools
import math
import re
import sys
from fractions import Fraction as Fr
from functools import lru_cache
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _chung import NO, bad, keys, make_cases, parts, row, text, whole  # noqa: E402,F401
from oracle import cli  # noqa: E402

OBJECT = "Graph"
COMMAND = "GraphSolveGraph"
FIELDS = """num-v num-e degrees vertices edges components is-connected is-tree has-cycle is-bipartite odd-vertices
bridges articulation-points is-strongly-connected strong-components vertex-connectivity edge-connectivity diameter radius
centers adjacency incidence laplacian weight-matrix distance-matrix walks spectrum spanning-trees prufer triangles
is-friendship is-planar is-graphical""".split()
FAR = math.inf


def edge_text(s):
    m = re.fullmatch(r"([^-:]+)-([^-:]+)(?::(.+))?", s)
    bad(not m)
    return m[1].strip(), m[2].strip(), m[3] and Fr(m[3].strip())


def read_edges(raw, names, directed, multiple):
    names, es, pairs = list(names), [], set()
    for s in parts(raw):
        a, b, w = edge_text(s)
        bad(a == b)
        for v in (a, b):
            if v not in names:
                names.append(v)
        key = (a, b) if directed else frozenset((a, b))
        bad(key in pairs and not multiple)
        pairs.add(key)
        es.append((names.index(a), names.index(b), w))
    return names, es


def label(n, given):
    if given:
        bad(len(given) != n)
        return given
    return [chr(65 + i) for i in range(n)] if n <= 26 else [str(i + 1) for i in range(n)]


def ring(step, base, n):
    return [(base + i, base + (i + step) % n) for i in range(n)]


def from_family(family, n, k, sizes):
    """Số đỉnh, các cạnh, có hướng."""
    if family in ("complete", "path", "cycle"):
        n = whole(n, 3 if family == "cycle" else 1, 30)
        return n, {"complete": list(itertools.combinations(range(n), 2)), "path": [(i, i + 1) for i in range(n - 1)], "cycle": ring(1, 0, n)}[family], False
    if family in ("star", "wheel", "windmill"):
        n = whole(n, 3 if family == "wheel" else 1, 29 if family != "windmill" else 14)
        if family == "windmill":
            return 2 * n + 1, [(0, i + 1) for i in range(2 * n)] + [(2 * i + 1, 2 * i + 2) for i in range(n)], False
        return n + 1, [(0, i + 1) for i in range(n)] + (ring(1, 1, n) if family == "wheel" else []), False
    if family == "petersen":
        return 10, ring(1, 0, 5) + ring(2, 5, 5) + [(i, i + 5) for i in range(5)], False
    if family == "tournament":
        n = whole(n, 2, 30)
        es = [e for s in range(1, (n - 1) // 2 + 1) for e in ring(s, 0, n)]
        return n, es + ([] if n % 2 else [(i, i + n // 2) for i in range(n // 2)]), True
    if family == "regular":
        n, k = whole(n, 1, 30), whole(k, 0, 30)
        bad(k >= n or n * k % 2)
        es = [e for s in range(1, k // 2 + 1) for e in ring(s, 0, n)]
        return n, es + ([(i, i + n // 2) for i in range(n // 2)] if k % 2 else []), False
    if family == "turan":
        n, k = whole(n, 1, 30), whole(k, 1, 30)
        bad(k > n)
        sizes = [n // k + (i < n % k) for i in range(k)]
    else:
        sizes = [whole(s, 1, 30) for s in parts(sizes)]
        bad(len(sizes) < 2)
    if family == "grid":
        bad(len(sizes) != 2)
        r, c = sizes
        es = []
        for v in range(r * c):
            es += [(v, v + 1)] * ((v + 1) % c > 0) + [(v, v + c)] * (v + c < r * c)
        return r * c, es, False
    group = [g for g, s in enumerate(sizes) for _ in range(s)]
    return len(group), [(i, j) for i, j in itertools.combinations(range(len(group)), 2) if group[i] != group[j]], False


def from_code(code):
    """Cây có mã Prüfer: n - 1 cạnh, thứ tự như khi giải mã."""
    n = len(code) + 2
    code = [whole(c, 1, n) for c in code]
    left, es = list(range(1, n + 1)), []
    for i, c in enumerate(code):
        leaf = min(v for v in left if v not in code[i:])
        left.remove(leaf)
        es.append((leaf - 1, c - 1))
    return n, es + [(left[0] - 1, left[1] - 1)]


def from_points(raw, join, threshold):
    ps = [tuple(Fr(x) for x in p.split(",")) for p in re.findall(r"\(([^()]*)\)", raw)]
    bad(len(set(ps)) != len(ps))
    n = len(ps)

    def far(i, j):
        return (ps[i][0] - ps[j][0]) ** 2 + (ps[i][1] - ps[j][1]) ** 2

    def turn(i, j, k):
        v = (ps[j][0] - ps[i][0]) * (ps[k][1] - ps[i][1]) - (ps[j][1] - ps[i][1]) * (ps[k][0] - ps[i][0])
        return (v > 0) - (v < 0)
    pairs = list(itertools.combinations(range(n), 2))
    if join == "within-distance":
        return n, [p for p in pairs if far(*p) <= Fr(threshold or 1) ** 2]
    if join in ("unit-distance", "diameter"):
        size = 1 if join == "unit-distance" else max((far(*p) for p in pairs), default=0)
        return n, [p for p in pairs if far(*p) == size]
    if join == "hull":
        es = []
        for i, j in itertools.permutations(range(n), 2):
            rest = [k for k in range(n) if k not in (i, j)]
            if all(turn(i, j, k) > 0 or turn(i, j, k) == 0 and max(far(i, k), far(j, k)) < far(i, j) for k in rest) and any(turn(i, j, k) for k in rest):
                es.append((i, j))
        bad(not es)
        first = min(range(n), key=lambda i: ps[i])
        nxt = dict(es)
        prev = {j: i for i, j in es}
        out, v = [(prev[first], first)], first
        while nxt[v] != first:
            out.append((v, nxt[v]))
            v = nxt[v]
        return n, out
    es = []
    for i, j in sorted(pairs, key=lambda p: far(*p)):
        if any(turn(i, j, k) == 0 and max(far(i, k), far(j, k)) < far(i, j) for k in range(n) if k not in (i, j)):
            continue
        if any(turn(i, j, a) * turn(i, j, b) < 0 and turn(a, b, i) * turn(a, b, j) < 0 for a, b in es):
            continue
        es.append((i, j))
    return n, es


def from_op(raw, op, vertices, edges):
    names, es = read_edges(raw, [], False, False)
    n = len(names)
    bad(vertices and any(v not in names for v in parts(vertices)))
    chosen = parts(vertices) if vertices else []
    have = {frozenset(e[:2]) for e in es}
    pick = set()
    for s in parts(edges) if edges else []:
        a, b, _ = edge_text(s)
        bad(a not in names or b not in names)
        e = frozenset((names.index(a), names.index(b)))
        bad(e not in have)
        pick.add(e)

    def keep(new, some):
        return new, [(new.index(names[a]), new.index(names[b]), w) for a, b, w in some if names[a] in new and names[b] in new]
    pairs = list(itertools.combinations(range(n), 2))
    if op == "complement":
        return names, [(*p, None) for p in pairs if frozenset(p) not in have]
    if op == "subgraph":
        return keep(chosen or names, [e for e in es if not pick or frozenset(e[:2]) in pick])
    if op == "remove":
        return keep([v for v in names if v not in chosen], [e for e in es if frozenset(e[:2]) not in pick])
    short = all(len(v) == 1 for v in names)
    call = [names[a] + ("" if short else "/") + names[b] for a, b, _ in es]
    if op == "line-graph":
        return call, [(i, j, None) for i, j in itertools.combinations(range(len(es)), 2) if set(es[i][:2]) & set(es[j][:2])]
    if op == "subdivide":
        out = []
        for (a, b, w), name in zip(es, call):
            if pick and frozenset((a, b)) not in pick:
                out.append((a, b, w))
            else:
                names = names + [name]
                out += [(a, len(names) - 1, None), (len(names) - 1, b, None)]
        return names, out
    if op == "closure":
        have = set(have)
        while True:
            deg = [sum(v in e for e in have) for v in range(n)]
            more = [frozenset(p) for p in pairs if frozenset(p) not in have and deg[p[0]] + deg[p[1]] >= n]
            if not more:
                return names, [(*p, None) for p in pairs if frozenset(p) in have]
            have.add(more[0])
    root = list(range(n))  # contract
    for a, b in map(sorted, pick):
        a, b = sorted((root[a], root[b]))
        root = [a if r == b else r for r in root]
    tops = sorted(set(root))
    new, seen = ["".join(names[v] for v in range(n) if root[v] == t) for t in tops], []
    for a, b, _ in es:
        p = tops.index(root[a]), tops.index(root[b])
        if p[0] != p[1] and set(p) not in [set(q) for q in seen]:
            seen.append(p)
    return new, [(*p, None) for p in seen]


def groups(n, es, out=()):
    """Các thành phần khi bỏ các đỉnh `out`."""
    left, found = [v for v in range(n) if v not in out], []
    while left:
        part = {left[0]}
        while True:
            more = {b for a, b in es if a in part and b in left} | {a for a, b in es if b in part and a in left}
            if more <= part:
                break
            part |= more
        found.append(part)
        left = [v for v in left if v not in part]
    return found


@lru_cache(None)
def has_minor(edges):
    """Đỉnh bậc 1 bỏ được, đỉnh bậc 2 rút gọn được mà không đổi tính phẳng."""
    vs = sorted({v for e in edges for v in e})
    for v in vs:
        mine = [e for e in edges if v in e]
        if len(mine) < 3:
            ends = {x for e in mine for x in e if x != v}
            return has_minor(tuple(sorted({e for e in edges if v not in e} | ({tuple(sorted(ends))} if len(ends) == 2 else set()))))
    if len(vs) > 4 and len(edges) > 3 * len(vs) - 6:
        return True
    if len(vs) < 5 or len(edges) < 9:
        return False
    joined = {frozenset(e) for e in edges}
    for five in itertools.combinations(vs, 5):
        if all(frozenset(p) in joined for p in itertools.combinations(five, 2)):
            return True
    for six in itertools.combinations(vs, 6):
        for a in itertools.combinations(six[1:], 2):
            one = {six[0], *a}
            if all(frozenset((x, y)) in joined for x in one for y in set(six) - one):
                return True
    for a, b in edges:
        rest = {tuple(sorted((a if x == b else x, a if y == b else y))) for x, y in edges}
        if has_minor(tuple(sorted(e for e in rest if e[0] != e[1]))):
            return True
    return False


def eigenvalues(m):
    """Jacobi: quay cho tới khi ma trận chéo."""
    n, m = len(m), [list(map(float, r)) for r in m]
    for _ in range(60):
        for p, q in itertools.combinations(range(n), 2):
            if abs(m[p][q]) < 1e-18:
                continue
            t = 0.5 * math.atan2(2 * m[p][q], m[q][q] - m[p][p])
            c, s = math.cos(t), math.sin(t)
            for k in range(n):
                m[k][p], m[k][q] = c * m[k][p] - s * m[k][q], s * m[k][p] + c * m[k][q]
            for k in range(n):
                m[p][k], m[q][k] = c * m[p][k] - s * m[q][k], s * m[p][k] + c * m[q][k]
    return sorted((m[i][i] for i in range(n)), reverse=True)


def det(m):
    m, d = [[Fr(x) for x in r] for r in m], Fr(1)
    for i in range(len(m)):
        p = next((r for r in range(i, len(m)) if m[r][i]), None)
        if p is None:
            return 0
        if p != i:
            m[i], m[p], d = m[p], m[i], -d
        d *= m[i][i]
        for r in range(i + 1, len(m)):
            f = m[r][i] / m[i][i]
            m[r] = [x - f * y for x, y in zip(m[r], m[i])]
    return d


def table(m):
    return "[" + "; ".join(row("infinity" if x == FAR else x for x in r) for r in m) + "]" if m and m[0] else NO


def graphical(ds):
    """Erdős–Gallai."""
    ds = sorted(ds, reverse=True)
    return sum(ds) % 2 == 0 and all(sum(ds[:k]) <= k * (k - 1) + sum(min(d, k) for d in ds[k:]) for k in range(1, len(ds) + 1))


def solve(edges=None, matrix=None, family=None, prufer=None, points=None, graph=None, op=None, vertices=None, directed="false",
          multiple="false", n=None, k=None, sizes=None, join=None, threshold=None, **more):
    way, given = directed == "true", parts(vertices) if vertices else []
    bad(len(set(given)) != len(given) or any("-" in v for v in given))
    if op:
        names, es = from_op(graph, op, vertices, edges)
    elif family:
        size, es, way = from_family(family, n, k, sizes)
        names = label(size, given)
    elif matrix:
        m = [[Fr(x) for x in parts(r)] for r in parts(matrix, ";")]
        bad(any(len(r) != len(m) for r in m) or any(m[i][i] for i in range(len(m))))
        bad(not way and any(m[i][j] != m[j][i] for i in range(len(m)) for j in range(i)))
        names = label(len(m), given)
        es = [(i, j, None if m[i][j] == 1 else m[i][j]) for i in range(len(m)) for j in range(len(m)) if m[i][j] and (way or i < j)]
    elif prufer:
        size, es = from_code(parts(prufer))
        names = [str(i + 1) for i in range(size)]
    elif points:
        size, es = from_points(points, join, threshold)
        names = label(size, given)
    elif "degree-sequence" in more:
        ds = [whole(d, 0, 29) for d in parts(more["degree-sequence"])]
        names = label(len(ds), given)
        if not graphical(ds):
            return {f: NO for f in FIELDS} | {"is-graphical": "false"}
        es = realise(ds)
    else:
        names, es = read_edges(edges, given, way, multiple == "true")
    bad(not 1 <= len(names) <= 30)
    return study(names, [(*e, None)[:3] for e in es], way, whole(more.get("max-power", 2), 1, 20))


def realise(ds):
    """Havel–Hakimi: bậc lớn nhất nối với các bậc lớn tiếp theo, giữ thứ tự khi bằng nhau."""
    left, es = [[d, i] for i, d in enumerate(ds)], []
    while left:
        left.sort(key=lambda p: -p[0])
        d, i = left.pop(0)
        for p in left[:d]:
            p[0] -= 1
            es.append((i, p[1]))
    return es


def study(names, es, way, power):
    n, m = len(names), len(es)
    V = range(n)
    ends = [e[:2] for e in es]
    A = [[0] * n for _ in V]
    B = [[0 if i == j else FAR for j in V] for i in V]
    for a, b, w in es:
        w = Fr(1) if w is None else w
        for i, j in [(a, b)] if way else [(a, b), (b, a)]:
            A[i][j] += 1
            B[i][j] = min(B[i][j], w)
    deg = [sum(v in e for e in ends) for v in V]
    near = [{j for j in V if A[i][j] or A[j][i]} for i in V]
    base = groups(n, ends)
    whole_one, reach = len(base) == 1, [[i == j or A[i][j] > 0 for j in V] for i in V]
    for _ in V:
        reach = [[any(reach[i][x] and reach[x][j] for x in V) for j in V] for i in V]
    strong = [[j for j in V if reach[i][j] and reach[j][i]] for i in V]
    strong = [s for i, s in enumerate(strong) if s[0] == i]
    D = [r[:] for r in B]
    for _ in range(n):
        D = [[min(D[i][j], min(D[i][x] + B[x][j] for x in V)) for j in V] for i in V]
    more = [[min(D[i][j], min(D[i][x] + B[x][j] for x in V)) for j in V] for i in V]
    stable = more == D and all(D[i][i] == 0 for i in V)
    W = A
    for _ in range(power - 1):
        W = [[sum(W[i][x] * A[x][j] for x in V) for j in V] for i in V]
    L = [[sum(A[i]) - A[i][i] if i == j else -A[i][j] for j in V] for i in V]
    U = [[(deg[i] if i == j else -A[i][j] - (A[j][i] if way else 0)) for j in V] for i in V]
    small = n <= 12
    kappa = lam = NO
    if small:
        kappa = next((s for s in range(n - 1) for c in itertools.combinations(V, s) if len(groups(n, ends, c)) > 1), n - 1)
        lam = 0 if n == 1 else min(sum((a in c) != (b in c) for a, b in ends) for s in range(1, n // 2 + 1) for c in itertools.combinations(V, s))
    ecc = [max(r) for r in D]
    cyclic = m > n - len(base)
    if way:
        cyclic = len(strong) < n
    simple = tuple(sorted({tuple(sorted(e)) for e in ends}))
    tree = whole_one and m == n - 1
    two = any(all(c[a] != c[b] for a, b in ends) for c in colourings(n, near))
    shared = [len(near[a] & near[b]) for a, b in itertools.combinations(V, 2)]
    out = {
        "num-v": n, "num-e": m, "degrees": row(deg), "vertices": row(names),
        "edges": row(f"{names[a]}-{names[b]}" + ("" if w is None else f":{w}") for a, b, w in es),
        "components": len(base), "is-connected": whole_one, "is-tree": tree, "has-cycle": cyclic, "is-bipartite": two,
        "odd-vertices": row(names[v] for v in V if deg[v] % 2),
        "bridges": row(f"{names[a]}-{names[b]}" for i, (a, b) in enumerate(ends) if len(groups(n, ends[:i] + ends[i + 1:])) > len(base)),
        "articulation-points": row(names[v] for v in V if len(groups(n, ends, (v,))) > len(base)),
        "is-strongly-connected": len(strong) == 1,
        "strong-components": row("(" + row(names[v] for v in s) + ")" for s in strong),
        "vertex-connectivity": kappa, "edge-connectivity": lam,
        "adjacency": table(A), "laplacian": table(L), "weight-matrix": table(B), "walks": table(W),
        "incidence": table([[(1 if v == a else (-1 if way else 1) if v == b else 0) for a, b in ends] for v in V]) if m else NO,
        "distance-matrix": table(D) if stable else NO,
        "diameter": NO if not stable else "infinity" if max(ecc) == FAR else max(ecc),
        "radius": NO if not stable else "infinity" if min(ecc) == FAR else min(ecc),
        "centers": NO if not stable or min(ecc) == FAR else row(names[v] for v in V if ecc[v] == min(ecc)),
        "spectrum": NO if way or not small or max(map(sum, A)) > 11 else row(f"{x + 0:.11f}" for x in eigenvalues(A)),
        "spanning-trees": det([r[:-1] for r in U[:-1]]) if whole_one else 0,
        "prufer": NO, "triangles": sum(near[a] >= {b, c} and c in near[b] for a, b, c in itertools.combinations(V, 3)),
        "is-friendship": n > 2 and all(s == 1 for s in shared),
        "is-planar": not has_minor(simple), "is-graphical": True,
    }
    if tree and n > 2:
        left, code = {v: set(near[v]) for v in V}, []
        for _ in range(n - 2):
            leaf = min(v for v in left if len(left[v]) == 1)
            up = left.pop(leaf).pop()
            left[up].discard(leaf)
            code.append(names[up])
        out["prufer"] = row(code)
    return {f: text(v) if not isinstance(v, str) else v for f, v in out.items()}


def colourings(n, near):
    """Các cách tô hai màu có thể đúng: mỗi thành phần chỉ cần thử một cách."""
    c = [None] * n
    for v in range(n):
        if c[v] is None:
            c[v], todo = 0, [v]
            while todo:
                a = todo.pop()
                for b in near[a]:
                    if c[b] is None:
                        c[b] = 1 - c[a]
                        todo.append(b)
    return [c]


EDGE = [
    {"edges": "A-B:2, B-C:3", "vertices": "A, B, C, D"},
    {"edges": "A-B, B-C, C-A, A-D", "max-power": "3"},
    {"edges": "1-2:1/2, 2-3:3/4, 3-1:-1", "directed": "true"},
    {"edges": "1-2:1, 2-3:-3, 3-1:1", "directed": "true"},
    {"edges": "A-B, A-B, B-C", "multiple": "true"},
    {"edges": "A-B, B-A"},
    {"edges": "A-A"},
    {"matrix": "0, 1, 1; 1, 0, 0; 1, 0, 0"},
    {"matrix": "0, 2, 0; 0, 0, 5; 1, 0, 0", "directed": "true"},
    {"matrix": "0, 1; 0, 0"},
    {"family": "complete", "n": "5"},
    {"family": "complete", "n": "1"},
    {"family": "bipartite", "sizes": "3, 3"},
    {"family": "bipartite", "sizes": "2, 2, 2"},
    {"family": "cycle", "n": "5"},
    {"family": "path", "n": "4"},
    {"family": "path", "n": "7"},
    {"family": "wheel", "n": "5"},
    {"family": "star", "n": "4"},
    {"family": "grid", "sizes": "2, 4"},
    {"family": "regular", "n": "6", "k": "3"},
    {"family": "regular", "n": "5", "k": "3"},
    {"family": "turan", "n": "7", "k": "3"},
    {"family": "petersen"},
    {"family": "windmill", "n": "3"},
    {"family": "tournament", "n": "5"},
    {"family": "tournament", "n": "4"},
    {"prufer": "4, 4, 5"},
    {"prufer": "1, 7"},
    {"degree-sequence": "3, 3, 2, 2, 2"},
    {"degree-sequence": "3, 3, 3, 1"},
    {"points": "(0,0), (1,0), (1,1), (0,1), (3,1)", "join": "unit-distance"},
    {"points": "(0,0), (1,0), (1,1), (0,1), (3,1)", "join": "within-distance", "threshold": "2"},
    {"points": "(0,0), (4,0), (4,3), (1,1), (0,3)", "join": "hull"},
    {"points": "(0,0), (4,0), (4,3), (1,1), (0,3)", "join": "diameter"},
    {"points": "(0,0), (4,0), (5,3), (1,1), (0,3)", "join": "triangulation"},
    {"graph": "A-B:2, B-C, C-D, D-A, A-C", "op": "contract", "edges": "A-C"},
    {"graph": "A-B:2, B-C, C-D, D-A, A-C", "op": "subgraph", "vertices": "A, B, C"},
]

EXAMPLES = [
    ({"edges": "A-B:2, B-C:3"}, {"num-v": "3", "degrees": "1, 2, 1", "diameter": "5", "centers": "B", "spanning-trees": "1", "prufer": "B", "distance-matrix": "[0, 2, 5; 2, 0, 3; 5, 3, 0]"}),
    ({"family": "petersen"}, {"spanning-trees": "2000", "is-planar": "false", "vertex-connectivity": "3", "triangles": "0", "diameter": "2"}),
    ({"family": "complete", "n": "4"}, {"spanning-trees": "16", "is-planar": "true", "edge-connectivity": "3", "triangles": "4"}),
    ({"family": "bipartite", "sizes": "2, 3"}, {"spanning-trees": "12", "is-bipartite": "true"}),
]


def some(rng):
    kind = rng.randrange(6)
    n = rng.randint(2, 7)
    names = [chr(65 + i) for i in range(n)]
    if kind == 4:
        return {"prufer": ", ".join(str(rng.randint(1, n + 1)) for _ in range(n - 1))}
    if kind == 5:
        return {"degree-sequence": ", ".join(str(rng.randint(0, n - 1)) for _ in names)}
    way = kind == 1
    pairs = [p for p in itertools.permutations(names, 2) if way or p[0] < p[1]]
    es = rng.sample(pairs, rng.randint(1, len(pairs) if not way else min(len(pairs), 2 * n)))
    chance = rng.choice([0, 0.8])
    raw = ", ".join(f"{a}-{b}" + (f":{rng.choice(['2', '3', '5', '1/2', '7/3', '1.5'])}" if rng.random() < chance else "") for a, b in es)
    if kind == 3:
        case = {"graph": raw, "op": rng.choice(["complement", "line-graph", "subgraph", "remove", "contract", "subdivide", "closure"])}
        if case["op"] in ("line-graph", "subdivide"):
            case["graph"] = ", ".join(parts(raw)[:7])
        used = sorted({v for e in es for v in e})
        if case["op"] in ("subgraph", "remove") and len(used) > 2:
            case["vertices"] = ", ".join(rng.sample(used, rng.randint(1, len(used) - 1)))
        elif case["op"] in ("subgraph", "remove", "contract"):
            case["edges"] = ", ".join("-".join(e) for e in rng.sample(es, min(len(es), 2)))
        return case
    case = {"edges": raw, "vertices": ", ".join(names)}
    if way:
        case["directed"] = "true"
    if rng.random() < 0.3:
        case["max-power"] = str(rng.randint(1, 4))
    return case


cases = make_cases(EDGE, some, 120)

if __name__ == "__main__":
    cli(sys.modules[__name__])
