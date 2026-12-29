"""Oracle của Transform trong không gian (fastgeo). Viết từ định nghĩa toán, không từ mã TeX (luật T11)."""
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import _space as s  # noqa: E402
from _geo import cli  # noqa: E402
from _space import E, F, Fail, L, P, S, add, cross, dot, fmt, keys, mul, plane, size, sub, triple, way  # noqa: E402,F401

OBJECT = "Transform"
COMMAND = "GeoSolveTransform"
FIELDS = ["image", "matrix", "center", "angle", "ratio"]


def _map(k):
    """(ánh xạ, góc, tỉ số)"""
    kind = k["kind"]
    if kind == "translation":
        v = way(k["vector"]) if k["vector"][0] == "L" else k["vector"][2]
        if size(v) == 0:
            raise Fail("bad-input")
        return (lambda p: add(p, v)), 0, 1
    if kind == "homothety":
        o, n = k["center"][2], float(k["ratio"])
        if n == 0:
            raise Fail("bad-input")
        return (lambda p: add(o, sub(p, o), n)), 0 if n > 0 else None, abs(n)
    if kind == "point-reflection":
        o = k["center"][2]
        return (lambda p: sub(mul(o, 2), p)), None, 1
    if kind == "plane-reflection":
        plane(k["plane"])
        return (lambda p: sub(mul(s.foot(p, k["plane"]), 2), p)), None, 1
    if kind == "spiral":
        o, n, u = k["center"][2], float(k["ratio"]), k["axis"][2] if "axis" in k else (0, 0, 1)
        if n == 0 or size(u) == 0:
            raise Fail("bad-input")
        t = math.radians(float(k["angle"]))
        f = _turn(("L", "", (o, add(o, u))), t)
        return (lambda p: add(o, sub(f(p), o), n)), _shown(t) if n > 0 else None, abs(n)
    if kind == "glide-reflection":
        v = k["vector"][2]
        flat = k["axis"][0] != "L"
        off = abs(dot(v, plane(k["axis"])[0])) if flat else size(cross(v, way(k["axis"])))
        if size(v) == 0 or off > 1e-9:
            raise Fail("bad-input")
        return (lambda p: add(sub(mul(s.foot(p, k["axis"]), 2), p), v)), None if flat else 180, 1
    m = k["axis"]
    way(m)
    if kind == "line-reflection":
        return (lambda p: sub(mul(s.foot(p, m), 2), p)), 180, 1
    t = math.radians(float(k["angle"]))
    return _turn(m, t), _shown(t), 1


def _shown(t):
    return math.degrees(math.atan2(round(math.sin(t), 12) + 0.0, math.cos(t)))


def _turn(m, t):
    u = way(m)
    u = mul(u, 1 / size(u))

    def turn(p):
        f = s.foot(p, m)
        v = sub(p, f)
        return add(add(f, v, math.cos(t)), cross(u, v), math.sin(t))
    return turn


def _inverse(k):
    """Ảnh của bốn điểm trên hình xác định mặt cầu hoặc mặt phẳng ảnh."""
    s.want(k["circle"], "S")
    (o, r), item = k["circle"][2], k["object"]
    act = lambda p: add(o, sub(p, o), r * r / dot(sub(p, o), sub(p, o)))  # noqa: E731
    if item[0] == "P":
        if item[2] == o:
            raise Fail("no-solution")
        return triple(act(item[2]))
    if item[0] == "L":
        way(item)
        return ", ".join(map(triple, item[2])) if size(sub(s.foot(o, item), o)) < 1e-9 else "undefined"
    if item[0] == "S":
        c, t = item[2]
        ps = [add(c, u, t / size(u)) for u in ((1, 2, 3), (-2, 1, 0.5), (0.3, -1, 1), (0.7, 0.2, -1.9))]
        straight = abs(size(sub(c, o)) - t) < 1e-9
    else:
        n, d = plane(item)
        u = cross(n, (1, 0, 0) if abs(n[0]) < abs(n[1]) + abs(n[2]) else (0, 1, 0))
        v, f = cross(n, u), mul(n, -d / dot(n, n))
        ps = [add(add(f, u, a), v, b) for a, b in ((1.3, 0.4), (-0.7, 1.1), (0.2, -1.7), (-1.1, -0.6))]
        straight = abs(dot(n, o) + d) < 1e-9
    a, b, c, d = map(act, ps)
    if straight:
        n = cross(sub(b, a), sub(c, a))
        return s.plane_text(n, -dot(n, a))
    # tâm cách đều bốn điểm: quy tắc Cramer
    rows = [sub(p, a) for p in (b, c, d)]
    rhs = [dot(p, p) / 2 for p in rows]
    det = dot(rows[0], cross(rows[1], rows[2]))
    v = add(add(mul(cross(rows[1], rows[2]), rhs[0]), cross(rows[2], rows[0]), rhs[1]), cross(rows[0], rows[1]), rhs[2])
    m = mul(v, 1 / det)
    return s.sphere_text(add(a, m), size(m))


def _image(f, item, ratio):
    kind, _, v = item
    if kind == "P":
        return triple(f(v))
    if kind == "L":
        way(item)
        return ", ".join(triple(f(p)) for p in v)
    if kind == "S":
        return s.sphere_text(f(v[0]), v[1] * ratio)
    n, d = plane(item)
    if kind == "F":
        return ", ".join(triple(f(p)) for p in v)
    p = mul(n, -d / dot(n, n))
    m = sub(f(add(p, n)), f(p))
    return s.plane_text(m, -dot(m, f(p)))


def solve(**k):
    if k["kind"] == "inversion":
        return {"image": _inverse(k), "matrix": "undefined", "center": triple(k["circle"][2][0]), "angle": "undefined", "ratio": "undefined"}
    f, angle, ratio = _map(k)
    o = f((0, 0, 0))
    cols = [sub(f(e), o) for e in ((1, 0, 0), (0, 1, 0), (0, 0, 1))]
    return {"image": _image(f, k["object"], ratio), "matrix": ", ".join(fmt(c[i]) for i in range(3) for c in cols),
            "center": triple(k["center"][2]) if "center" in k else "undefined", "angle": "undefined" if angle is None else fmt(angle), "ratio": fmt(ratio)}


A, Z, XY = P(1, 2, 3), L((0, 0, 0), (0, 0, 1)), E(0, 0, 1, 0)
EDGE = [
    {"kind": "translation", "object": A, "vector": P(1, -1, 2)}, {"kind": "translation", "object": A, "vector": L((1, 0, 0), (0, 0, 1))}, {"kind": "translation", "object": A, "vector": P(0, 0, 0)},
    {"kind": "axis-rotation", "object": A, "axis": Z, "angle": "90"}, {"kind": "axis-rotation", "object": E(1, 0, 0, -2), "axis": Z, "angle": "180"},
    {"kind": "line-reflection", "object": A, "axis": Z}, {"kind": "plane-reflection", "object": A, "plane": XY}, {"kind": "plane-reflection", "object": S((1, 0, 2), 1), "plane": XY},
    {"kind": "plane-reflection", "object": A, "plane": F((1, 0, 0), (0, 1, 0), (0, 0, 1))}, {"kind": "point-reflection", "object": F((0, 0, 0), (1, 0, 0), (0, 2, 1)), "center": P(1, 1, 1)},
    {"kind": "homothety", "object": S((1, 0, 2), 3), "center": P(0, 0, 0), "ratio": "-2"}, {"kind": "homothety", "object": XY, "center": P(0, 0, 1), "ratio": "3"},
    {"kind": "homothety", "object": A, "center": P(0, 0, 0), "ratio": "0"}, {"kind": "translation", "object": L((0, 0, 0), (1, 1, 1)), "vector": P(0, 0, 2)},
    {"kind": "glide-reflection", "object": A, "axis": XY, "vector": P(1, 2, 0)}, {"kind": "glide-reflection", "object": A, "axis": XY, "vector": P(1, 2, 1)},
    {"kind": "glide-reflection", "object": A, "axis": Z, "vector": P(0, 0, 3)}, {"kind": "glide-reflection", "object": A, "axis": Z, "vector": P(1, 0, 3)},
    {"kind": "spiral", "object": A, "center": P(0, 0, 0), "angle": "90", "ratio": "2"}, {"kind": "spiral", "object": A, "center": P(0, 0, 1), "angle": "120", "ratio": "-1", "axis": P(1, 1, 1)},
    *({"kind": "inversion", "circle": S((0, 0, 0), 2), "object": x} for x in (
        A, P(0, 0, 0), E(0, 0, 1, -1), E(1, 1, 1, 0), S((0, 0, 3), 1), S((0, 0, 3), 3), L((0, 0, 1), (1, 0, 1)), L((0, 0, 0), (1, 0, 1)), F((1, 0, 0), (0, 1, 0), (0, 0, 1)))),
]
EXAMPLES = [({"kind": "plane-reflection", "object": P(1, 2, 3), "plane": E(0, 0, 1, 0)}, {
    "image": "(1,2,-3)", "matrix": "1, 0, 0, 0, 1, 0, 0, 0, -1", "center": "undefined", "angle": "undefined", "ratio": "1"})]


def cases(rng, count):
    out = list(EDGE)
    a = lambda t: s.any_of(t, rng)  # noqa: E731
    while len(out) < count:
        kind = rng.choice(["translation", "homothety", "point-reflection", "plane-reflection", "line-reflection", "axis-rotation", "spiral", "inversion"])
        k = {"kind": kind, "object": a(rng.choice("PLEFS"))}
        if kind == "inversion":
            k |= {"circle": a("S"), "object": a(rng.choice("PLES"))}
        elif kind == "translation":
            k["vector"] = a("P")
        elif kind in ("homothety", "point-reflection", "spiral"):
            k["center"] = a("P")
        elif kind == "plane-reflection":
            k["plane"] = a(rng.choice("EF"))
        else:
            k["axis"] = a("L")
        if kind in ("homothety", "spiral"):
            k["ratio"] = rng.choice(["2", "-1", "0.5", "-3"])
        if kind in ("axis-rotation", "spiral"):
            k["angle"] = str(15 * rng.randint(-12, 12))
        out.append(k)
    return out


if __name__ == "__main__":
    cli(sys.modules[__name__])
