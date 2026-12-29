"""Phần chung của các oracle trong không gian: vectơ là bộ ba số, không chép từ mã TeX (luật T11)."""
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import _conic as c  # noqa: E402
import _geo as g  # noqa: E402
from _geo import Fail, fmt  # noqa: E402,F401

EPS = 1e-9
AXES = ("x", "y", "z", "")


def add(u, v, k=1):
    return tuple(a + k * b for a, b in zip(u, v))


def sub(u, v):
    return add(u, v, -1)


def mul(u, k):
    return tuple(a * k for a in u)


def dot(u, v):
    return sum(a * b for a, b in zip(u, v))


def cross(u, v):
    return u[1] * v[2] - u[2] * v[1], u[2] * v[0] - u[0] * v[2], u[0] * v[1] - u[1] * v[0]


def size(u):
    return math.sqrt(dot(u, u))


def mean(ps):
    return tuple(sum(t) / len(ps) for t in zip(*ps))


def triple(p):
    return "(" + ",".join(fmt(t) for t in p) + ")"


def newell(ps):
    """Vectơ pháp tuyến dài gấp đôi diện tích đa giác."""
    n = (0.0, 0.0, 0.0)
    for p, q in zip(ps, ps[1:] + ps[:1]):
        n = add(n, cross(sub(p, ps[0]), sub(q, ps[0])))
    return n


def plane_text(n, d):
    return c.text([*n, d], AXES)


def sphere_text(o, r):
    def part(name, v):
        return f"{name}^2" if round(v, 6) == 0 else f"({name} {'-' if v > 0 else '+'} {fmt(abs(v))})^2"
    return " + ".join(part(a, v) for a, v in zip(AXES, o)) + f" = {fmt(r * r)}"


# Đối tượng: (loại, chữ viết vào khóa, giá trị)
def P(*p):
    return "P", "(" + ", ".join(map(str, p)) + ")", tuple(map(float, (*p, 0)[:3]))


def L(p, q):
    return "L", f"{{{P(*p)[1]}, {P(*q)[1]}}}", (P(*p)[2], P(*q)[2])


def F(*ps):
    """Mặt cho bằng các đỉnh."""
    return "F", "{" + ", ".join(P(*p)[1] for p in ps) + "}", [P(*p)[2] for p in ps]


def E(a, b, cc, d):
    """Mặt phẳng cho bằng phương trình; pháp tuyến và số hạng tự do."""
    return "E", f"{a}x + ({b})y + ({cc})z + ({d}) = 0", ((float(a), float(b), float(cc)), float(d))


def S(p, r):
    x, y, z = p
    return "S", f"(x - ({x}))^2 + (y - ({y}))^2 + (z - ({z}))^2 = {r * r}", (P(*p)[2], r)


def spot(rng, n=4):
    return tuple(rng.randint(-n, n) for _ in range(3))


def any_of(kind, rng):
    if kind == "P":
        return P(*spot(rng))
    if kind == "L":
        return L(spot(rng), spot(rng))
    if kind == "F":
        return F(spot(rng), spot(rng), spot(rng))
    if kind == "E":
        n = (0, 0, 0)
        while n == (0, 0, 0):
            n = spot(rng, 3)
        return E(*n, rng.randint(-6, 6))
    return S(spot(rng), rng.randint(1, 4))


def way(item):
    """Hướng của đường thẳng, khác 0."""
    p, q = item[2]
    if p == q:
        raise Fail("bad-input")
    return sub(q, p)


def plane(item):
    """(pháp tuyến, số hạng tự do) của một mặt cho bằng phương trình hoặc bằng các đỉnh."""
    if item[0] == "E":
        return item[2]
    if item[0] != "F":
        raise Fail("bad-input")
    n = newell(item[2])
    if size(n) < EPS:
        raise Fail("bad-input")
    return n, -dot(n, item[2][0])


def want(item, *kinds):
    if item[0] not in kinds:
        raise Fail("bad-input")
    if item[0] == "L":
        way(item)
    return item[2]


def foot(p, item):
    """Hình chiếu vuông góc lên đường thẳng hoặc mặt phẳng."""
    if item[0] == "L":
        u = way(item)
        return add(item[2][0], u, dot(sub(p, item[2][0]), u) / dot(u, u))
    n, d = plane(item)
    return add(p, n, -(dot(n, p) + d) / dot(n, n))


def near(m, n):
    """Hai điểm gần nhau nhất của hai đường không song song; None nếu song song."""
    u, v, w = way(m), way(n), sub(n[2][0], m[2][0])
    k = cross(u, v)
    if size(k) < 1e-9 * size(u) * size(v):
        return None
    kk = dot(k, k)
    return add(m[2][0], u, dot(cross(w, v), k) / kk), add(n[2][0], v, dot(cross(w, u), k) / kk)


def common(e, f):
    """Điểm gần gốc nhất và hướng của giao tuyến hai mặt phẳng."""
    (a, h), (b, k) = plane(e), plane(f)
    u = cross(a, b)
    if size(u) < 1e-9 * size(a) * size(b):
        return None
    uu = dot(u, u)
    return mul(add(mul(cross(b, u), h), cross(u, a), k), -1 / uu), u


def text(item):
    return item if isinstance(item, str) else item[1]


def keys(inputs):
    """Khóa bắt đầu bằng `_` chỉ dành cho oracle; bộ đối tượng ghi thành danh sách."""
    out = {}
    for k, v in inputs.items():
        if k.startswith("_"):
            continue
        out[k] = v if isinstance(v, str) else ", ".join(text(i) for i in v) if isinstance(v, list) else text(v)
    return g.keys(out)
