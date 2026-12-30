"""Miền giá trị của một hàm lượng giác: giá trị ở các mốc và các khoảng đơn điệu."""
from _chung import INF, cross, slope, text


def limit(f, x, side, w):
    """Giới hạn một bên bằng ngoại suy Richardson; vô cực nếu giá trị tăng không ngừng."""
    far, near = f(x + side * 1e-3 * w).real, f(x + side * 1e-6 * w).real
    if abs(near) > 100 * (1 + abs(far)):
        return INF if near > 0 else -INF
    vs = [f(x + side * 4e-3 * w / 2 ** i).real for i in range(7)]
    for k in range(1, 7):
        vs = [(2 ** k * b - a) / (2 ** k - 1) for a, b in zip(vs, vs[1:])]
    return vs[0]


def turns(f, lo, hi, count=1500):
    """Chỗ đạo hàm đổi dấu, không kể chỗ hàm nhảy qua vô cực."""
    d, w = slope(f), (hi - lo) / count
    xs = [lo - w * .37 + w * i * 1.0007 for i in range(count + 2)]
    out = []
    for a, b in zip(xs, xs[1:]):
        u, v = d(a), d(b)
        if u * v < 0:
            x = cross(d, a, b)
            if abs(d(x)) < 1e-6 and lo < x < hi:
                out.append(x)
    return out


def same(v, levels):
    for u in levels:
        if u == v or abs(u) < INF and abs(v) < INF and abs(u - v) < 1e-7 * (1 + abs(v)):
            return u
    levels.append(v)
    return v


def image(f, lo, hi, holes, where=None):
    """(giá trị, chỗ) ở các mốc được tính, và cặp giới hạn trên từng khoảng."""
    w, levels = hi - lo, []
    marks = [(x, True) for x in turns(f, lo, hi) if not any(abs(x - h) < 1e-6 for h in holes)] + [(h, False) for h in holes]
    if where is None:
        marks = marks or [(0.0, True)]
    else:
        marks = [(x, on and x in where) for x, on in marks]
        for x in (lo, hi):
            if not any(abs(x - y) < 1e-6 for y, _ in marks):
                marks.append((x, x in where))
    marks.sort()
    values = [(same(f(x).real, levels), x) for x, on in marks if on]
    if where is None:
        marks.append((marks[0][0] + w, False))
    runs = [(same(limit(f, a, 1, w), levels), same(limit(f, b, -1, w), levels)) for (a, _), (b, _) in zip(marks, marks[1:]) if b - a > 1e-6]
    return values, runs


def taken(m, values, runs):
    n = sum(v == m for v, _ in values)
    for a, b in runs:
        n += 10 ** 5 if a == b == m else min(a, b) < m < max(a, b)
    return n


def pieces_of(values, runs, holds=lambda n: n > 0):
    """Các khoảng (đầu, cuối, đóng trái, đóng phải) của m mà số lần nhận m thỏa `holds`."""
    levels = sorted({v for v, _ in values} | {v for r in runs for v in r} - {INF, -INF})
    edges = [-INF, *levels, INF]
    cells = []
    for a, b in zip(edges, edges[1:]):
        if a > -INF:
            cells.append((a, a, holds(taken(a, values, runs))))
        mid = 0.0 if a == -INF and b == INF else b - 1 if a == -INF else a + 1 if b == INF else (a + b) / 2
        cells.append((a, b, holds(taken(mid, values, runs))))
    out, now = [], None
    for a, b, ok in cells:
        if ok:
            now = (now[0], b, now[2], a == b) if now else (a, b, a == b, a == b)
        elif now:
            out.append(now)
            now = None
    return out + ([now] if now else [])


def write_pieces(pieces):
    def one(a, b, p, q):
        if a == b:
            return f"{{{text(a)}}}"
        if (a, b) == (-INF, INF):
            return "R"
        return f"{'(['[p]}{text(a)}, {text(b)}{')]'[q]}"
    return " U ".join(one(*s) for s in pieces) or "empty"


def bounds(values, runs):
    vs = [v for v, _ in values] + [v for r in runs for v in r]
    low, high = min(vs), max(vs)
    return low, high, abs(low) < INF and taken(low, values, runs) > 0, abs(high) < INF and taken(high, values, runs) > 0


__all__ = ["bounds", "image", "limit", "pieces_of", "taken", "write_pieces"]
