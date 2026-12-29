"""Phần chung của các oracle fastgeo: số phức cho điểm, không chép từ mã TeX (luật T11)."""
import math
import re
import sys
from fractions import Fraction
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from oracle import Fail, cli  # noqa: E402,F401

_PT = re.compile(r"\(([^(),]+),([^(),]+)\)")
EPS = 1e-9


def fmt(x):
    v = round(x, 6)
    s = f"{v:.6f}".rstrip("0").rstrip(".")
    return "0" if s in ("", "-0") else s


def pair(z):
    return f"({fmt(z.real)},{fmt(z.imag)})"


def num(t):
    """Số nguyên, thập phân hoặc phân số."""
    try:
        return float(Fraction(str(t).replace(" ", "")))
    except (ValueError, ZeroDivisionError):
        raise Fail("bad-input") from None


def points(raw, count=None):
    out = [complex(num(x), num(y)) for x, y in _PT.findall(str(raw or ""))]
    if count is not None and len(out) != count:
        raise Fail("bad-input")
    return out


def point(raw):
    return points(raw, 1)[0]


def cross(u, v):
    return (u.conjugate() * v).imag


def dot(u, v):
    return (u.conjugate() * v).real


def line(raw):
    """Hai điểm phân biệt của đường thẳng."""
    p, q = points(raw, 2)
    if p == q:
        raise Fail("bad-input")
    return p, q


def triangle(raw):
    a, b, c = points(raw, 3)
    if abs(cross(b - a, c - a)) < EPS:
        raise Fail("bad-input")
    return a, b, c


def foot(p, a, b):
    """Hình chiếu của p lên đường ab."""
    return a + (b - a) * dot(b - a, p - a) / abs(b - a) ** 2


def cut(a, b, c, d):
    """Giao điểm của ab và cd theo tham số trên ab."""
    den = cross(b - a, d - c)
    if abs(den) < EPS:
        return None
    return a + (b - a) * cross(c - a, d - c) / den


def cut_circle(a, b, center, r):
    """Giao điểm của đường ab và đường tròn, xếp theo x rồi theo y."""
    h = foot(center, a, b)
    left = r * r - abs(h - center) ** 2
    if abs(left) < EPS:
        return [h]
    if left < 0:
        return []
    step = (b - a) / abs(b - a) * math.sqrt(left)
    return order([h - step, h + step])


def order(zs):
    return sorted(zs, key=lambda z: (round(z.real, 8), round(z.imag, 8)))


def meet_circles(c1, r1, c2, r2):
    """Hai đường tròn: định lí côsin trong tam giác tạo bởi hai tâm và giao điểm."""
    d = abs(c2 - c1)
    if d < EPS:
        return []
    along = (d * d + r1 * r1 - r2 * r2) / (2 * d)
    unit = (c2 - c1) / d
    return cut_circle(c1 + along * unit, c1 + along * unit + 1j * unit, c1, r1)


def circumcenter(a, b, c):
    """Giao điểm của hai đường trung trực."""
    m, n = (a + b) / 2, (a + c) / 2
    return cut(m, m + 1j * (b - a), n, n + 1j * (c - a))


def bisector(at, p, q, sign=1):
    """Hướng của phân giác trong (1) hoặc ngoài (-1) tại `at`."""
    return (p - at) / abs(p - at) + sign * (q - at) / abs(q - at)


def center(which, a, b, c):
    """Điểm đặc biệt của tam giác, dựng từ định nghĩa."""
    if which == "centroid":
        return cut(a, (b + c) / 2, b, (a + c) / 2)
    if which == "circumcenter":
        return circumcenter(a, b, c)
    if which == "orthocenter":
        return cut(a, a + 1j * (c - b), b, b + 1j * (c - a))
    if which == "nine-point":
        return circumcenter((a + b) / 2, (b + c) / 2, (c + a) / 2)
    if which == "incenter":
        return cut(a, a + bisector(a, b, c), b, b + bisector(b, a, c))
    if which.startswith("excenter-"):
        at, p, q = {"a": (a, b, c), "b": (b, c, a), "c": (c, a, b)}[which[-1]]
        return cut(at, at + bisector(at, p, q), p, p + bisector(p, at, q, -1))
    if which in ("gergonne", "nagel"):
        kind = "incenter" if which == "gergonne" else None
        ta = foot(center(kind or "excenter-a", a, b, c), b, c)
        tb = foot(center(kind or "excenter-b", a, b, c), a, c)
        return cut(a, ta, b, tb)
    if which == "symmedian":  # đối xứng của trung tuyến qua phân giác
        lines = []
        for at, p, q in ((a, b, c), (b, a, c)):
            unit = bisector(at, p, q) / abs(bisector(at, p, q))
            lines += [at, at + unit * ((p + q) / 2 - at).conjugate() * unit]
        return cut(*lines)
    raise Fail("bad-choice")


def coefficients(p, q):
    """Hệ số rút gọn của đường pq: nguyên và nguyên tố cùng nhau khi có thể."""
    d = q - p
    a, b, c = d.imag, -d.real, -(d.imag * p.real - d.real * p.imag)
    big = max(abs(a), abs(b))
    lead = a if abs(a) > EPS * big else b
    k = math.copysign(1 / big, lead)
    a, b, c = a * k, b * k, c * k
    for m in range(1, 61):
        if sum(abs(m * v - round(m * v)) for v in (a, b, c)) < 1e-8:
            return tuple(float(round(m * v)) for v in (a, b, c))
    return a, b, c


def line_text(a, b, c):
    """Phương trình ax + by + c = 0, bỏ hệ số 1 và số hạng 0."""
    out = ""
    for value, name in ((a, "x"), (b, "y"), (c, "")):
        if value == 0:
            continue
        size = "" if fmt(abs(value)) == "1" and name else fmt(abs(value))
        sign = (" - " if value < 0 else " + ") if out else ("-" if value < 0 else "")
        out += sign + size + name
    return out + " = 0"


def circle_text(z, r):
    def square(name, v):
        return f"{name}^2" if fmt(v) == "0" else f"({name} {'+' if v < 0 else '-'} {fmt(abs(v))})^2"

    return f"{square('x', z.real)} + {square('y', z.imag)} = {fmt(r * r)}"


def side(text):
    """Hệ số (x, y, tự do) của một vế bậc nhất viết như 3x - 2y + 6."""
    out = [0.0, 0.0, 0.0]
    text = text.replace(" ", "")
    if not re.fullmatch(r"([+-]?(\d+(\.\d+)?)?[xy]?)+", text):
        raise Fail("bad-input")
    for sign, value, var in re.findall(r"([+-]?)(\d+(?:\.\d+)?)?([xy]?)", text):
        if value or var:
            out[{"x": 0, "y": 1, "": 2}[var]] += float(sign + (value or "1"))
    return out


def keys(inputs):
    return ", ".join(f"{k} = {{{v}}}" for k, v in inputs.items())


def spot(rng, size=6):
    return f"({rng.randint(-size, size)},{rng.randint(-size, size)})"


def spots(rng, count, size=6):
    return ", ".join(spot(rng, size) for _ in range(count))
