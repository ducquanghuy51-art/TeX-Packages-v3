"""Oracle của Triangle (fastgeo). Viết từ định nghĩa toán, không từ mã TeX (luật T11)."""
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import _geo as g  # noqa: E402
import _tri as t  # noqa: E402
from _geo import Fail, cli, fmt, keys, num, pair, point  # noqa: E402,F401

OBJECT = "Triangle"
COMMAND = "GeoSolveTriangle"
CENTERS = [
    "centroid", "circumcenter", "incenter", "orthocenter", "nine-point", "excenter-a", "excenter-b", "excenter-c",
    "gergonne", "nagel", "symmedian", "spieker", "mittenpunkt", "bevan", "de-longchamps", "feuerbach", "fermat-1",
    "fermat-2", "isodynamic-1", "isodynamic-2", "brocard-1", "brocard-2", "brocard-center", "brocard-midpoint",
    "schiffler", "kosnita", "taylor", "musselman", "johnson", "soddy-inner", "soddy-outer"]
TRIPLES = {"feuerbach-points": "feuerbach", "contacts": "intouch", "midpoints": "medial", "altitude-feet": "orthic",
           "bisector-feet": "bisectors", "symmedian-feet": "symmedian", "euler-points": "euler"}
FIELDS = ["vertices", "area", "perimeter", "semiperimeter", "sides", "angles", "circumradius", "inradius", "exradii",
          *CENTERS, *TRIPLES, "apollonius-centers"]
WHICH = ["medial", "orthic", "intouch", "extouch", "tangential", "euler", "anticomplementary", "morley", "excentral",
         "symmedian", "macbeath", "napoleon-outer", "napoleon-inner", "johnson"]


def _parts(raw):
    """Số đo viết theo thứ tự, hoặc theo tên cạnh, tên góc."""
    out = {}
    for n, item in enumerate(str(raw or "").split(",") if raw else []):
        name, _, value = item.rpartition(":")
        out[name.strip().lower() or "abc"[n]] = num(value)
    if any(v <= 0 for v in out.values()):
        raise Fail("bad-input")
    return out


def _from_sides(k):
    """Dựng: B ở gốc, C trên trục hoành, A ở phía trên."""
    side, angle = _parts(k["sides"]), _parts(k.get("angles"))
    rad = {n: math.radians(v) for n, v in angle.items()}
    if (len(side), len(angle)) == (1, 2):
        rad[next(n for n in "abc" if n not in rad)] = math.pi - sum(rad.values())
        if min(rad.values()) <= 0:
            raise Fail("bad-input")
        (n, v), = side.items()
        side = {m: v * math.sin(rad[m]) / math.sin(rad[n]) for m in "abc"}
    elif (len(side), len(angle)) == (2, 1):
        (n, w), = rad.items()
        if w >= math.pi:
            raise Fail("bad-input")
        others = [m for m in "abc" if m != n]
        if n not in side:
            u, v = (side[m] for m in others)
            side[n] = abs(u - v * complex(math.cos(w), math.sin(w)))
        else:  # góc đối diện cạnh đã biết: đường tròn tâm C cắt tia, có thể hai điểm
            near = next(m for m in others if m in side)
            far = next(m for m in others if m not in side)
            v, opposite = side[near], side[n]
            left = opposite ** 2 - (v * math.sin(w)) ** 2
            if left < -1e-9:
                raise Fail("no-solution")
            half = math.sqrt(left) if left > 1e-9 else 0.0
            roots = [x for x in ([v * math.cos(w) + half, v * math.cos(w) - half] if half else [v * math.cos(w)]) if x > 1e-9]
            if len(roots) != 1:
                raise Fail("bad-input" if roots else "no-solution")
            side[far] = roots[0]
    elif (len(side), len(angle)) != (3, 0):
        raise Fail("bad-input")
    a, b, c = (side[n] for n in "abc")
    top = g.meet_circles(0j, c, complex(a, 0), b) if a + b > c and b + c > a and c + a > b else []
    if len(top) < 2:
        raise Fail("no-solution")
    return max(top, key=lambda z: z.imag), 0j, complex(a, 0)


def _vertices(k):
    if "sides" in k:
        return _from_sides(k)
    if "points" in k:
        return g.triangle(k["points"])
    ps, which = g.triangle(k["triangle"]), k["which"]
    if (which in ("cevian", "pedal", "antipedal", "cevian-nest")) != ("at" in k) or (which == "polar") != ("circle" in k):
        raise Fail("missing-key")
    ring = (complex(*k["_circle"][:2]), k["_circle"][2]) if "circle" in k else None
    if which == "cevian-nest":
        ats = g.points(k["at"])
        if len(ats) not in (1, 2):
            raise Fail("bad-input")
        out = t.triple("cevian", ps, ats[0])
        if None not in out:
            out = t.triple("cevian", out, ats[-1])
    else:
        out = t.triple(which, ps, point(k["at"]) if "at" in k else None, ring)
    if None in out or abs(g.cross(out[1] - out[0], out[2] - out[0])) < 1e-7:
        raise Fail("no-solution")
    return out


def _show(zs):
    return "undefined" if None in zs else ",".join(map(pair, zs))


def solve(**k):
    ps = a, b, c = _vertices(k)
    x, y, z = t.sizes(ps)
    p = (x + y + z) / 2
    # Góc theo định lí côsin; bán kính là khoảng cách từ tâm tới đỉnh và tới cạnh.
    cos = lambda u, v, w: max(-1.0, min(1.0, (v * v + w * w - u * u) / (2 * v * w)))
    angles = [math.degrees(math.acos(v)) for v in (cos(x, y, z), cos(y, z, x), cos(z, x, y))]
    out = {name: t.center(name, ps) for name in CENTERS}
    same = t.equilateral(ps)
    return {
        "vertices": _show(ps),
        "area": fmt(abs(g.cross(b - a, c - a)) / 2), "perimeter": fmt(2 * p), "semiperimeter": fmt(p),
        "sides": ",".join(map(fmt, (x, y, z))), "angles": ",".join(map(fmt, angles)),
        "circumradius": fmt(abs(out["circumcenter"] - a)), "inradius": fmt(abs(out["incenter"] - g.foot(out["incenter"], b, c))),
        "exradii": ",".join(fmt(abs(e - g.foot(e, b, c))) for e in t.excenters(ps)),
        **{name: _show([value]) for name, value in out.items()},
        **{name: _show(t.triple(which, ps)) for name, which in TRIPLES.items()},
        "apollonius-centers": "undefined" if same else _show(t.apollonius(ps)),
    }


def keys(inputs):  # noqa: F811
    return g.keys({k: v for k, v in inputs.items() if not k.startswith("_")})


def polar(raw, x, y, r):
    return {"triangle": raw, "which": "polar", "circle": f"(x - ({x}))^2 + (y - ({y}))^2 = {r * r}", "_circle": (x, y, r)}


T = "(0,4), (-2,0), (4,0)"
EDGE = [
    {"points": "(0,0), (3,0), (0,4)"}, {"points": "(-2,0), (4,0), (0,1.5)"},
    {"points": "(-3,2), (2,2), (-1/2,-2)"}, {"points": "(0,0), (1,1), (2,2)"},
    {"sides": "3, 4, 5"}, {"sides": "2, 2, 2"}, {"sides": "1, 2, 3"}, {"sides": "a: 3, b: 4", "angles": "C: 90"},
    {"sides": "a: 6", "angles": "B: 60, C: 45"}, {"sides": "a: 7, b: 5", "angles": "A: 60"},
    {"sides": "a: 5, b: 7", "angles": "A: 40"}, {"sides": "a: 3, b: 7", "angles": "A: 60"}, {"sides": "a: 3, b: 4"},
    {"triangle": T, "which": "pedal", "at": "(1,1)"}, {"triangle": T, "which": "cevian"},
    {"triangle": T, "which": "cevian-nest", "at": "(1,1)"}, {"triangle": T, "which": "cevian-nest", "at": "(1,1), (0,1/2)"},
    polar(T, 0, 1, 5), polar(T, 0, 0, 5),
    *({"triangle": T, "which": w} for w in WHICH), {"triangle": "(0,0), (3,0), (0,4)", "which": "tangential"},
]
EXAMPLES = [({"points": "(0,0), (3,0), (0,4)"}, solve(points="(0,0), (3,0), (0,4)") | {
    "area": "6", "perimeter": "12", "semiperimeter": "6", "sides": "5,4,3", "angles": "90,53.130102,36.869898",
    "circumradius": "2.5", "inradius": "1", "exradii": "6,3,2", "circumcenter": "(1.5,2)", "incenter": "(1,1)",
    "orthocenter": "(0,0)", "centroid": "(1,1.333333)", "nine-point": "(0.75,1)"})]


def _sides(rng):
    a, b, c = (rng.randint(3, 9) for _ in range(3))
    return rng.choice([
        {"sides": f"{a}, {b}, {c}"}, {"sides": f"b: {a}, c: {b}", "angles": f"A: {15 * c}"},
        {"sides": f"c: {a}", "angles": f"A: {10 * b}, C: {10 * c}"}, {"sides": f"b: {max(a, b) + 1}, c: {min(a, b)}", "angles": f"B: {15 * c}"}])


def cases(rng, count):
    out = list(EDGE)
    for n in range(max(count - len(out), 100)):
        kind = n % 5
        if kind < 2:
            out.append({"points": g.spots(rng, 3, 8)})
        elif kind == 2:
            out.append(_sides(rng))
        elif kind == 3:
            out.append({"triangle": g.spots(rng, 3), "which": rng.choice(WHICH)})
        else:
            out.append(rng.choice([
                {"triangle": g.spots(rng, 3), "which": rng.choice(["cevian", "pedal", "antipedal", "cevian-nest"]), "at": g.spot(rng)},
                polar(g.spots(rng, 3), rng.randint(-3, 3), rng.randint(-3, 3), rng.randint(1, 5))]))
    return out


if __name__ == "__main__":
    cli(sys.modules[__name__])
