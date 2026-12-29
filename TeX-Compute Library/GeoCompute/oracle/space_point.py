"""Oracle của Point trong không gian (fastgeo). Viết từ định nghĩa toán, không từ mã TeX (luật T11)."""
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import _space as s  # noqa: E402
from _geo import cli  # noqa: E402
from point import _stream  # noqa: E402
from _space import E, F, Fail, L, P, S, add, cross, dot, fmt, keys, mul, plane, size, sub, triple, way  # noqa: E402,F401

OBJECT = "Point"
COMMAND = "GeoSolvePoint"
FIELDS = ["x", "y", "z", "coords", "barycentric"]


def _index(k, found):
    i = int(k.get("index", 1))
    if i > len(found):
        raise Fail("no-solution")
    return found[i - 1]


def _on_plane(p, u, n, d):
    if abs(dot(n, u)) < 1e-9 * size(n) * size(u):
        raise Fail("no-solution")
    return add(p, u, -(dot(n, p) + d) / dot(n, u))


def _meet(k):
    items = sorted(k["meet"], key=lambda i: "LEFS".index(i[0]))
    kinds = "".join("E" if i[0] == "F" else i[0] for i in items)
    if kinds == "LL":
        found = s.near(*items)
        if found is None or size(sub(*found)) > 1e-7 * (1 + size(found[0])):
            raise Fail("no-solution")
        return found[0]
    if kinds == "LE":
        return _on_plane(items[0][2][0], way(items[0]), *plane(items[1]))
    if kinds == "LS":
        o, r = items[1][2]
        m, u = s.foot(o, items[0]), way(items[0])
        gap = r * r - dot(sub(m, o), sub(m, o))
        if gap < -1e-9:
            raise Fail("no-solution")
        if gap < 1e-9:
            return _index(k, [m])
        u = mul(u, math.sqrt(gap) / size(u))
        return _index(k, sorted([add(m, u), sub(m, u)], key=lambda p: [round(t, 7) for t in p]))
    if kinds == "EEE":
        found = s.common(*items[:2])
        if found is None:
            raise Fail("no-solution")
        return _on_plane(*found, *plane(items[2]))
    raise Fail("bad-input")


def _find(k):
    if "coords" in k:
        return k["coords"][2]
    if "cylindrical" in k:
        r, a, z = k["cylindrical"][2]
        return r * math.cos(math.radians(a)), r * math.sin(math.radians(a)), z
    if "spherical" in k:
        r, a, b = k["spherical"][2]
        a, b = math.radians(a), math.radians(b)
        return r * math.cos(b) * math.cos(a), r * math.cos(b) * math.sin(a), r * math.sin(b)
    if "midpoint-of" in k:
        return s.mean([p[2] for p in k["midpoint-of"]])
    if "parallelogram-of" in k:
        a, b, c = (p[2] for p in k["parallelogram-of"])
        return add(a, sub(c, b))
    if "divides" in k:
        (a, b), t = (p[2] for p in k["divides"]), float(k["ratio"])
        if t == 1:
            raise Fail("bad-input")
        return mul(sub(a, mul(b, t)), 1 / (1 - t))  # MA = t.MB (vectơ)
    if "centroid-of" in k:
        ps = [p[2] for p in k["centroid-of"]]
        ws = k.get("_weights", [1] * len(ps))
        if len(ws) != len(ps) or sum(ws) == 0:
            raise Fail("bad-input")
        return mul(tuple(sum(w * p[i] for w, p in zip(ws, ps)) for i in range(3)), 1 / sum(ws))
    if "foot-of" in k:
        s.want(k["onto"], "L", "E", "F")
        return s.foot(k["foot-of"][2], k["onto"])
    if "on" in k:
        return add(k["on"][2][0], way(k["on"]), float(k["position"]))
    if "seed" in k:
        return _random(k, _stream(int(k["seed"])))
    return _meet(k)


def _random(k, rng):
    if "random-on" in k:
        item, u, v = k["random-on"], next(rng), next(rng)
        if item[0] == "L":
            a, b = k.get("_domain", (0, 1))
            return add(item[2][0], way(item), a + u * (b - a))
        if item[0] != "S" or "domain" in k:
            raise Fail("bad-input")
        o, r = item[2]
        h, w = 2 * u - 1, 2 * math.pi * v  # Archimedes: độ cao phân bố đều
        return add(o, (math.sqrt(1 - h * h) * math.cos(w), math.sqrt(1 - h * h) * math.sin(w), h), r)
    if k["random-in"][0] != "S":
        raise Fail("bad-input")
    o, r = k["random-in"][2]
    while True:
        v = tuple(r * (2 * next(rng) - 1) for _ in range(3))
        if size(v) < r:
            return add(o, v)


def solve(**k):
    p = _find(k)
    x, y, z = map(fmt, p)
    return {"x": x, "y": y, "z": z, "coords": triple(p), "barycentric": "undefined"}


A, B, C, D = P(1, 2, 3), P(0, 0, 4), P(3, 0, 0), P(0, -2, 1)
EDGE = [
    {"coords": A}, {"cylindrical": P(2, 90, 3)}, {"spherical": P(2, 90, 30)}, {"midpoint-of": [A, B]},
    {"centroid-of": [A, B, C, D]}, {"centroid-of": [A, B], "weights": "1, 3", "_weights": [1, 3]},
    {"centroid-of": [A, B], "weights": "1, -1", "_weights": [1, -1]}, {"divides": [A, B], "ratio": "-2"}, {"divides": [A, B], "ratio": "1"},
    {"parallelogram-of": [A, B, C]}, {"foot-of": A, "onto": L((0, 0, 0), (0, 0, 1))}, {"foot-of": A, "onto": E(1, 1, 1, 0)},
    {"foot-of": A, "onto": F((1, 0, 0), (0, 1, 0), (0, 0, 1))}, {"on": L((1, 2, 3), (3, 2, 1)), "position": "0.5"},
    {"meet": [L((0, 0, 0), (1, 1, 1)), L((1, 0, 0), (0, 1, 1))]}, {"meet": [L((0, 0, 0), (1, 1, 1)), L((1, 0, 0), (1, 1, 0))]},
    {"meet": [L((0, 0, 0), (1, 1, 1)), L((1, 0, 0), (2, 1, 1))]}, {"meet": [L((1, 1, 0), (1, 1, 5)), E(1, 1, 1, -6)]},
    {"meet": [E(0, 0, 1, -6), L((1, 1, 0), (2, 1, 0))]}, {"meet": [L((0, 0, 0), (0, 0, 1)), S((0, 0, 0), 2)], "index": "2"},
    {"meet": [S((0, 0, 0), 2), L((2, 0, 0), (2, 0, 1))]}, {"meet": [L((3, 0, 0), (3, 0, 1)), S((0, 0, 0), 2)]},
    {"meet": [E(1, 0, 0, -1), E(0, 1, 0, -2), E(0, 0, 1, -3)]}, {"meet": [E(1, 0, 0, -1), E(1, 0, 0, -2), E(0, 0, 1, -3)]},
    {"meet": [E(1, 0, 0, -1), S((0, 0, 0), 2)]},
    {"random-on": S((1, 2, 3), 2), "seed": "5"}, {"random-in": S((1, 2, 3), 2), "seed": "5"}, {"random-on": L((0, 0, 1), (1, 1, 1)), "seed": "5"},
    {"random-on": L((0, 0, 1), (1, 1, 1)), "seed": "5", "domain": "2, 3", "_domain": (2, 3)}, {"random-on": S((1, 2, 3), 2), "seed": "5", "domain": "0, 1"},
    {"random-in": L((0, 0, 1), (1, 1, 1)), "seed": "5"},
]
EXAMPLES = [
    ({"midpoint-of": [P(1, 2, 3), P(3, 2, 1)]}, {"x": "2", "y": "2", "z": "2", "coords": "(2,2,2)", "barycentric": "undefined"}),
    ({"meet": [E(1, 0, 0, -1), E(0, 1, 0, -2), E(0, 0, 1, -3)]}, {"x": "1", "y": "2", "z": "3", "coords": "(1,2,3)", "barycentric": "undefined"}),
]


def _solid(rng):
    """Một điểm chắc chắn không nằm trong mặt phẳng Oxy của bộ đọc hai tọa độ."""
    return s.any_of("P", rng)


def cases(rng, count):
    out = list(EDGE)
    while len(out) < count:
        kind = rng.choice(["mid", "cen", "div", "par", "foot", "on", "LL", "LE", "LS", "EEE", "cyl", "sph", "rnd"])
        if kind == "mid":
            out.append({"midpoint-of": [_solid(rng), _solid(rng)]})
        elif kind == "cen":
            ws = [rng.randint(-2, 4) for _ in range(3)]
            out.append({"centroid-of": [_solid(rng) for _ in ws], "weights": ", ".join(map(str, ws)), "_weights": ws})
        elif kind == "div":
            out.append({"divides": [_solid(rng), _solid(rng)], "ratio": rng.choice(["-1", "2", "-0.5", "3", "0"])})
        elif kind == "par":
            out.append({"parallelogram-of": [_solid(rng) for _ in range(3)]})
        elif kind == "foot":
            out.append({"foot-of": _solid(rng), "onto": s.any_of(rng.choice("LEF"), rng)})
        elif kind == "on":
            out.append({"on": s.any_of("L", rng), "position": str(rng.randint(-3, 3))})
        elif kind == "cyl":
            out.append({"cylindrical": P(rng.randint(1, 5), rng.randint(-180, 180), rng.randint(-4, 4))})
        elif kind == "rnd":
            out.append({rng.choice(["random-on", "random-in"]): s.any_of("S", rng), "seed": str(rng.randint(0, 10 ** 6))})
        elif kind == "sph":
            out.append({"spherical": P(rng.randint(1, 5), rng.randint(-180, 180), rng.randint(-90, 90))})
        elif kind == "LL":
            m, p = s.spot(rng), [s.spot(rng), s.spot(rng)]
            out.append({"meet": [L(m, p[0]), L(tuple(2 * a - b for a, b in zip(m, p[1])), p[1])] if m not in p else [L(*p), L(m, p[0])]})
        else:
            out.append({"meet": [s.any_of(t, rng) for t in kind], **({"index": "2"} if kind == "LS" and rng.random() < 0.5 else {})})
    return [k for k in out if _clean(k)]


def _clean(k):
    """Đường suy biến báo `bad-input`; còn lại mọi ca đều giữ."""
    return True


if __name__ == "__main__":
    cli(sys.modules[__name__])
