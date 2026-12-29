"""Đường bậc hai cho các oracle fastgeo: hệ số từ hàm ẩn, hình dạng từ trị riêng (luật T11)."""
import math
import sys
from fractions import Fraction
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import _geo as g  # noqa: E402


def sample(f):
    """Hệ số A..F của đa thức bậc hai f(z), lấy từ sáu giá trị."""
    c0 = f(0j)
    a, d = (f(1 + 0j) + f(-1 + 0j)) / 2 - c0, (f(1 + 0j) - f(-1 + 0j)) / 2
    c, e = (f(1j) + f(-1j)) / 2 - c0, (f(1j) - f(-1j)) / 2
    return a, f(1 + 1j) - a - c - d - e - c0, c, d, e, c0


def at(q, z):
    a, b, c, d, e, f = q
    x, y = z.real, z.imag
    return a * x * x + b * x * y + c * y * y + d * x + e * y + f


def shape(q):
    """(loại, tâm hoặc đỉnh, hướng trục thứ nhất, p, q); None khi không phải đường conic."""
    top = max(map(abs, q[:3]))
    if top < 1e-9:
        return None
    a, b, c, d, e, f = q = [v / top for v in q]
    det = a * c - b * b / 4
    if abs(4 * det) < 1e-12:
        return _open(q)
    z = complex((b * e - 2 * c * d) / (4 * det), (b * d - 2 * a * e) / (4 * det))
    k = at(q, z)
    if abs(k) < 1e-9 * max(1, abs(f)):
        return None
    if abs(b) < 1e-12:
        ways = [(a, 1 + 0j), (c, 1j)]
    else:  # vectơ riêng của ma trận đối xứng
        half, root = (a + c) / 2, math.hypot((a - c) / 2, b / 2)
        ways = [(s, complex(b / 2, s - a) / abs(complex(b / 2, s - a))) for s in (half - root, half + root)]
    ways = [(-s / k, u if u.real > 1e-12 or abs(u.real) < 1e-12 and u.imag > 0 else -u) for s, u in ways]
    if det > 0:
        if ways[0][0] < 0:
            return None
        if abs(b) >= 1e-12:
            ways.sort(key=lambda w: w[0])  # trục lớn ứng với trị riêng nhỏ
        return "ellipse", z, ways[0][1], ways[0][0] ** -0.5, ways[1][0] ** -0.5
    ways.sort(key=lambda w: -w[0])
    return "hyperbola", z, ways[0][1], ways[0][0] ** -0.5, (-ways[1][0]) ** -0.5


def _open(q):
    a, b, c, d, e, f = q
    # Phần bậc hai là t·(tích vô hướng với n)^2; trục vuông góc với n.
    t = a + c
    n = complex(math.sqrt(a / t), math.copysign(math.sqrt(max(0, c / t)), b * t)) if a / t > 1e-14 else 1j
    if c / t < 1e-14:
        n = 1 + 0j
    u = -1j * n
    along, off = d * u.real + e * u.imag, d * n.real + e * n.imag
    if abs(along) < 1e-9 * max(1, abs(d), abs(e)):
        return None
    if along * t > 0:
        u, along = -u, -along
    s = -off / (2 * t)
    vertex = s * n + u * (t * s * s - f) / along
    return "parabola", vertex, u, -along / (2 * t), 0.0


def _paths(s):
    """Các nhánh của conic: (hàm điểm theo tham số, hai đầu của tham số)."""
    kind, z, u, p, q = s
    if kind == "ellipse":
        return [(lambda t: z + u * complex(p * math.cos(t), q * math.sin(t)), 0.0, 2 * math.pi)]
    if kind == "parabola":
        return [(lambda t: z + u * complex(math.sinh(t) ** 2 / 2 / p, math.sinh(t)), -7.0, 7.0)]
    return [(lambda t, w=w: z + u * complex(w * p * math.cosh(t), q * math.sinh(t)), -7.0, 7.0) for w in (1, -1)]


def common(m, n):
    """Điểm chung của hai conic: đi dọc conic thứ nhất, tìm chỗ hàm của conic thứ hai bằng 0 (kể cả chạm)."""
    f, found, count = lambda z: at(n, z), [], 4096
    for path, a, b in _paths(shape(m)):
        h = (b - a) / count
        t = [a + h * (i - 1) + h * 0.37 for i in range(count + 3)]
        v = [f(path(x)) for x in t]
        for i in range(1, count + 2):
            if v[i] * v[i + 1] < 0:
                lo, hi = t[i], t[i + 1]
                for _ in range(80):
                    mid = (lo + hi) / 2
                    lo, hi = (mid, hi) if f(path(mid)) * v[i] > 0 else (lo, mid)
                found.append(path(lo))
            elif abs(v[i]) <= min(abs(v[i - 1]), abs(v[i + 1])) and v[i] * v[i - 1] > 0:
                lo, hi = t[i - 1], t[i + 1]
                for _ in range(100):
                    x, y = lo + (hi - lo) / 3, hi - (hi - lo) / 3
                    lo, hi = (lo, y) if abs(f(path(x))) < abs(f(path(y))) else (x, hi)
                if abs(f(path(lo))) < 1e-9 * max(map(abs, n)):
                    found.append(path(lo))
    out = []
    for z in found:
        if all(abs(z - w) > 1e-5 for w in out):
            out.append(z)
    return sorted(out, key=lambda z: (round(z.real, 5), round(z.imag, 5)))


def of_shape(kind, z, u, p, q):
    def f(w):
        v = (w - z) * u.conjugate()
        if kind == "parabola":
            return v.imag ** 2 - 2 * p * v.real
        return v.real ** 2 / p ** 2 + (-1 if kind == "hyperbola" else 1) * v.imag ** 2 / q ** 2 - 1
    return sample(f)


def _whole(q):
    top = max(map(abs, q[:3]))
    lead = next(v for v in q if abs(v) > 1e-9 * top)
    q = [v / math.copysign(top, lead) for v in q]
    whole = 1
    for v in q:
        r = Fraction(abs(v) * whole).limit_denominator(2000)
        if abs(abs(v) * whole * r.denominator - r.numerator) >= 1e-7:
            whole = 0
            break
        whole *= r.denominator
        if whole > 20000:
            whole = 0
            break
    return whole, q


def scaled(q):
    """Các hệ số sau khi chia; hệ số nguyên nhỏ nhất nếu có."""
    whole, q = _whole(q)
    return [round(v * (whole or 1), 6) + 0.0 for v in q]


def text(q, names=("x^2", "xy", "y^2", "x", "y", "")):
    """Phương trình với hệ số nguyên nhỏ nhất, hoặc hệ số lớn nhất của phần bậc hai bằng 1."""
    out = ""
    for v, name in zip(scaled(q), names):
        if v == 0:
            continue
        size = "" if name and abs(v) == 1 else g.fmt(abs(v))
        out += ((" - " if v < 0 else " + ") if out else ("-" if v < 0 else "")) + size + name
    return out + " = 0"
