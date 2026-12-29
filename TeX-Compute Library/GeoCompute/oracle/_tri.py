"""Các điểm, tam giác, đường gắn với tam giác, dựng từ định nghĩa hình học (luật T11)."""
import cmath
import math

import _geo as g
from _geo import Fail, circumcenter, cross, cut, dot, foot


def mirror(p, a, b):
    return 2 * foot(p, a, b) - p


def best(lines):
    """Giao của hai đường cắt nhau rõ nhất trong một chùm đường đồng quy."""
    pick, size = None, 1e-9
    for i, (a, b) in enumerate(lines):
        for c, d in lines[i + 1:]:
            if abs(b - a) < 1e-9 or abs(d - c) < 1e-9:
                continue
            s = abs(cross(b - a, d - c)) / abs(b - a) / abs(d - c)
            if s > size + 1e-6:
                pick, size = cut(a, a + (b - a) / abs(b - a), c, c + (d - c) / abs(d - c)), s
    return pick


def turns(ps):
    a, b, c = ps
    return (a, b, c), (b, c, a), (c, a, b)


def sizes(ps):
    return [abs(q - r) for _, q, r in turns(ps)]


def equilateral(ps):
    s = sizes(ps)
    return max(s) - min(s) < 1e-9


def isogonal(p, ps):
    """Đối xứng ba đường nối tới p qua ba phân giác."""
    lines = []
    for at, q, r in turns(ps):
        unit = g.bisector(at, q, r)
        unit /= abs(unit)
        lines.append((at, at + unit * ((p - at) / unit).conjugate()))
    return best(lines)


def trace(p, at, q, r):
    """Chân đường nối đỉnh với p trên cạnh đối; None nếu song song."""
    return None if abs(p - at) < 1e-9 else cut(at, p, q, r)


def isotomic(p, ps):
    lines = []
    for at, q, r in turns(ps):
        if abs(p - at) < 1e-9:
            continue
        d = trace(p, at, q, r)
        lines.append((at, at + q - r if d is None else q + r - d))
    return best(lines)


def cyclocevian(p, ps):
    """Đường tròn qua ba chân cắt ba cạnh lần nữa; ba đường nối mới đồng quy."""
    feet = [trace(p, *t) for t in turns(ps)]
    if None in feet or abs(cross(feet[1] - feet[0], feet[2] - feet[0])) < 1e-9:
        return None
    o = circumcenter(*feet)
    return best([(at, 2 * foot(o, q, r) - d) for (at, q, r), d in zip(turns(ps), feet)])


CONJUGATES = {"isogonal": isogonal, "isotomic": isotomic, "cyclocevian": cyclocevian}


def excenters(ps):
    return [g.center("excenter-" + n, *ps) for n in "abc"]


def middles(ps):
    return [(q + r) / 2 for _, q, r in turns(ps)]


def equal_corner(at, q, r, sign):
    """Đỉnh tam giác đều dựng trên cạnh qr, ra ngoài (1) hoặc vào trong (-1)."""
    w = cmath.exp(1j * math.pi / 3)
    away = 1 if cross(r - q, at - q) > 0 else -1
    return q + (r - q) * (w.conjugate() if away * sign > 0 else w)


def fermat(ps, sign):
    return best([(at, equal_corner(at, q, r, sign)) for at, q, r in turns(ps)])


def apollonius(ps):
    """Tâm các đường tròn Apollonius: tiếp tuyến tại đỉnh cắt cạnh đối."""
    o = circumcenter(*ps)
    return [cut(at, at + 1j * (at - o), q, r) for at, q, r in turns(ps)]


def isodynamic(ps, inside):
    """Điểm chung của ba đường tròn Apollonius trên đường nối tâm ngoại tiếp và điểm Lemoine."""
    if equilateral(ps):
        return ps[0] / 3 + ps[1] / 3 + ps[2] / 3 if inside else None
    o, k = circumcenter(*ps), g.center("symmedian", *ps)
    i = min((i for i, x in enumerate(apollonius(ps)) if x is not None), key=lambda i: abs(apollonius(ps)[i] - o))
    x = apollonius(ps)[i]
    both = g.cut_circle(o, o + (k - o) / abs(k - o), x, abs(x - ps[i]))
    big = abs(o - ps[0])
    return next(z for z in both if (abs(z - o) < big) == inside)


def brocard(a, b, c):
    """Điểm P có góc PAB = PBC = PCA: giao thứ hai của hai đường tròn tiếp xúc cạnh."""
    m, n = (a + b) / 2, (b + c) / 2
    x = cut(m, m + 1j * (b - a), b, b + 1j * (c - b))
    y = cut(n, n + 1j * (c - b), c, c + 1j * (a - c))
    return mirror(b, x, y)


def soddy(ps, inner):
    """Định lí Descartes cho độ cong, rồi tìm tâm từ ba khoảng cách."""
    s = sizes(ps)
    r = [sum(s) / 2 - x for x in s]
    k = [1 / x for x in r]
    bend = sum(k) + (2 if inner else -2) * math.sqrt(k[0] * k[1] + k[1] * k[2] + k[2] * k[0])
    if abs(bend) * sum(s) < 1e-7:
        return None
    d = [abs(x + 1 / bend) for x in r]
    a = ps[0]
    rows = [(p - a, (abs(p - a) ** 2 + d[0] ** 2 - e ** 2) / 2) for p, e in zip(ps[1:], d[1:])]
    (u, m), (v, n) = rows
    w = cross(u, v)
    return a + complex((m * v.imag - n * u.imag) / w, (n * u.real - m * v.real) / w)


def around(points):
    """Đường tròn qua một nhóm điểm đồng viên, lấy từ ba điểm cách xa nhau nhất."""
    sets = [(p, q, r) for p in points for q in points for r in points]
    return circumcenter(*max(sets, key=lambda t: abs(cross(t[1] - t[0], t[2] - t[0]))))


def taylor(ps):
    feet = [foot(at, q, r) for at, q, r in turns(ps)]
    six = []
    for f, (at, q, r) in zip(feet, turns(ps)):
        six += [foot(f, at, q), foot(f, at, r)]
    return around(six), six


def euler_line(p, q, r):
    return (p + q + r) / 3, circumcenter(p, q, r)


def inverse(p, o, r):
    return None if p is None or abs(p - o) < 1e-6 * r else o + (p - o) * r * r / abs(p - o) ** 2


def center(which, ps):
    """Một tâm bất kì, hoặc None nếu tâm ấy ở vô cực hay không xác định."""
    if which in ("circumcenter", "orthocenter", "incenter", "centroid", "nine-point", "gergonne", "nagel",
                 "symmedian") or which.startswith("excenter"):
        return g.center(which, *ps)
    o = circumcenter(*ps)
    big = abs(o - ps[0])
    if which == "spieker":
        return g.center("incenter", *middles(ps))
    if which == "mittenpunkt":
        return best(list(zip(excenters(ps), middles(ps))))
    if which == "bevan":
        return circumcenter(*excenters(ps))
    if which == "de-longchamps":
        return 2 * o - g.center("orthocenter", *ps)
    if which == "feuerbach":
        if equilateral(ps):
            return None
        n, i = g.center("nine-point", *ps), g.center("incenter", *ps)
        return n + (i - n) / abs(i - n) * big / 2
    if which.startswith("fermat"):
        return None if which[-1] == "2" and equilateral(ps) else fermat(ps, 1 if which[-1] == "1" else -1)
    if which.startswith("isodynamic"):
        return isodynamic(ps, which[-1] == "1")
    if which == "brocard-1":
        return brocard(*ps)
    if which == "brocard-2":
        return brocard(ps[0], ps[2], ps[1])
    if which == "brocard-midpoint":
        return (center("brocard-1", ps) + center("brocard-2", ps)) / 2
    if which == "brocard-center":
        return (o + g.center("symmedian", *ps)) / 2
    if which == "schiffler":
        i = g.center("incenter", *ps)
        return best([euler_line(*ps)] + [euler_line(i, q, r) for _, q, r in turns(ps)])
    if which == "kosnita":
        return isogonal(g.center("nine-point", *ps), ps)
    if which == "musselman":
        return inverse(center("kosnita", ps), o, big)
    if which == "taylor":
        return taylor(ps)[0]
    if which == "johnson":  # chia đoạn từ tâm nội tiếp tới tâm Euler theo tỉ số r : R
        i, n = g.center("incenter", *ps), g.center("nine-point", *ps)
        small = abs(i - foot(i, ps[1], ps[2]))
        return (big * i + small * n) / (big + small)
    if which.startswith("soddy"):
        return soddy(ps, which == "soddy-inner")
    raise Fail("bad-choice")


def morley(at, q, r):
    """Giao của hai tia chia ba góc kề cạnh qr."""
    part = lambda x, y, z: cmath.phase((z - x) / (y - x)) / 3
    return cut(q, q + (r - q) * cmath.rect(1, part(q, r, at)), r, r + (q - r) * cmath.rect(1, part(r, q, at)))


def triple(which, ps, at=None, circle=None):
    """Ba điểm của một tam giác dẫn xuất, theo thứ tự đỉnh."""
    o, h = circumcenter(*ps), g.center("orthocenter", *ps)
    i, k = g.center("incenter", *ps), g.center("symmedian", *ps)
    ex = excenters(ps)
    out = []
    for n, (p, q, r) in enumerate(turns(ps)):
        if which == "medial":
            z = (q + r) / 2
        elif which == "orthic":
            z = foot(p, q, r)
        elif which == "intouch":
            z = foot(i, q, r)
        elif which == "extouch":
            z = foot(ex[n], q, r)
        elif which == "tangential":
            z = cut(q, q + 1j * (q - o), r, r + 1j * (r - o))
        elif which == "euler":
            z = (p + h) / 2
        elif which == "anticomplementary":
            z = q + r - p
        elif which == "excentral":
            z = ex[n]
        elif which == "symmedian":
            z = cut(p, k, q, r)
        elif which == "bisectors":
            z = cut(p, i, q, r)
        elif which == "macbeath":  # tiếp điểm của conic nội tiếp có hai tiêu điểm O, H
            z = cut(mirror(h, q, r), o, q, r)
        elif which.startswith("napoleon"):
            z = (q + r + equal_corner(p, q, r, 1 if which.endswith("outer") else -1)) / 3
        elif which == "johnson":
            z = mirror(o, q, r)
        elif which == "morley":
            z = morley(p, q, r)
        elif which == "feuerbach":
            nine = g.center("nine-point", *ps)
            z = nine + (ex[n] - nine) / abs(ex[n] - nine) * abs(o - p) / 2
        elif which == "cevian":
            z = trace(at, p, q, r)
        elif which == "pedal":
            z = foot(at, q, r)
        elif which == "antipedal":
            z = cut(q, q + 1j * (q - at), r, r + 1j * (r - at)) if at not in (q, r) else None
        elif which == "polar":
            c, big = circle
            f = foot(c, q, r)
            z = inverse(f, c, big)
        else:
            raise Fail("bad-choice")
        out.append(z)
    return out
