"""Đồ thị cho các oracle: đọc danh sách cạnh, khoảng cách, tên cạnh."""
import math
from fractions import Fraction as Fr

from _chung import text


class Net:
    """Đỉnh đánh số từ 0 theo thứ tự gặp; mỗi cạnh là (u, v, trọng số, trọng số được ghi)."""

    def __init__(self, raw):
        from graph import read_edges
        self.names, es = read_edges(raw, [], False, False)
        self.n = len(self.names)
        self.es = [(a, b, Fr(1) if w is None else w, w) for a, b, w in es]
        self.near = [sorted({b for a, b, *_ in self.es if a == v} | {a for a, b, *_ in self.es if b == v}) for v in range(self.n)]
        self.heavy = any(e[3] is not None for e in self.es)

    def pair(self, a, b):
        return f"{self.names[a]}-{self.names[b]}"

    def edge(self, e):
        return self.pair(*e[:2]) + ("" if e[3] is None else f":{text(e[3])}")

    def row(self, vs):
        return ", ".join(self.names[v] for v in vs)

    def lengths(self):
        D = [[Fr(0) if i == j else math.inf for j in range(self.n)] for i in range(self.n)]
        for _ in range(self.n):
            for a, b, w, _ in self.es:
                for i in range(self.n):
                    D[i][b] = min(D[i][b], D[i][a] + w)
                    D[i][a] = min(D[i][a], D[i][b] + w)
        return D


def some_graph(rng, low=3, high=7, most=12, weights=None):
    n = rng.randint(low, high)
    names = [chr(65 + i) for i in range(n)]
    pairs = [(a, b) for a in names for b in names if a < b]
    es = rng.sample(pairs, rng.randint(2, min(most, len(pairs))))
    return ", ".join(f"{a}-{b}" + (f":{rng.choice(weights)}" if weights else "") for a, b in es)
