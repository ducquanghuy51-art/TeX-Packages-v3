"""Oracle của Line trong không gian (fastgeo). Viết từ định nghĩa toán, không từ mã TeX (luật T11)."""
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import _space as s  # noqa: E402
from _geo import cli  # noqa: E402
from _space import E, F, Fail, L, P, S, add, cross, dot, fmt, keys, mul, plane, size, sub, triple, way  # noqa: E402,F401

OBJECT = "Line"
COMMAND = "GeoSolveLine"
FIELDS = ["a", "slope", "direction", "length", "midpoint", "contacts"]


def _find(k):
    """(điểm đầu, điểm cuối, có biết độ dài không)"""
    if "points" in k:
        p, q = (i[2] for i in k["points"])
        if p == q:
            raise Fail("bad-input")
        if k.get("unit-length") == "true":
            q = add(p, mul(sub(q, p), 1 / size(sub(q, p))))
        return p, q, True
    if "common-perp-of" in k:
        found = s.near(*k["common-perp-of"])
        if found is None or size(sub(*found)) < 1e-7:
            raise Fail("bad-input")
        return *found, True
    if "meet" in k:
        found = s.common(*k["meet"])
        if found is None:
            raise Fail("no-solution")
        return found[0], add(*found), False
    p = k["through"][2]
    if "perpendicular-to" in k:
        d = k["perpendicular-to"]
        if d[0] == "L":
            q = s.foot(p, d)
            if size(sub(p, q)) < 1e-9:
                raise Fail("bad-input")
            return p, q, True
        return p, add(p, plane(d)[0]), False
    d = k.get("direction") or k["parallel-to"]
    u = way(d) if d[0] == "L" else d[2] if d[0] == "P" else plane(d)[0]
    if size(u) == 0:
        raise Fail("bad-input")
    return p, add(p, u), False


def solve(**k):
    p, q, known = _find(k)
    out = {"a": "undefined", "slope": "undefined", "contacts": "undefined", "direction": triple(sub(q, p))}
    return {**out, "length": fmt(size(sub(q, p))) if known else "undefined", "midpoint": triple(s.mean([p, q])) if known else "undefined"}


Z = L((0, 0, 0), (0, 0, 1))
EDGE = [
    {"points": [P(1, 2, 3), P(4, 6, 3)]}, {"points": [P(1, 2, 3), P(4, 6, 3)], "unit-length": "true"}, {"points": [P(1, 2, 3), P(1, 2, 3)]},
    {"through": P(1, 0, 2), "parallel-to": Z}, {"through": P(3, 4, 5), "perpendicular-to": Z}, {"through": P(0, 0, 5), "perpendicular-to": Z},
    {"through": P(1, 1, 1), "perpendicular-to": E(1, 2, -2, 4)}, {"through": P(1, 1, 1), "perpendicular-to": F((1, 0, 0), (0, 1, 0), (0, 0, 1))},
    {"through": P(1, 1, 1), "direction": P(1, 2, 2)}, {"through": P(1, 1, 1), "direction": P(0, 0, 0)},
    {"common-perp-of": [Z, L((3, 0, 0), (3, 1, 0))]}, {"common-perp-of": [Z, L((3, 0, 0), (3, 0, 1))]}, {"common-perp-of": [Z, L((3, 0, 0), (0, 0, 2))]},
    {"meet": [E(1, 1, 1, -3), E(0, 0, 1, -1)]}, {"meet": [E(1, 1, 1, -3), E(2, 2, 2, -1)]},
]
EXAMPLES = [({"points": [P(1, 2, 3), P(4, 6, 3)]}, {
    "a": "undefined", "slope": "undefined", "contacts": "undefined", "direction": "(3,4,0)", "length": "5", "midpoint": "(2.5,4,3)"})]


def cases(rng, count):
    out = list(EDGE)
    while len(out) < count:
        out.append(rng.choice([
            lambda: {"points": [s.any_of("P", rng), s.any_of("P", rng)]},
            lambda: {"through": s.any_of("P", rng), "parallel-to": s.any_of("L", rng)},
            lambda: {"through": s.any_of("P", rng), "perpendicular-to": s.any_of(rng.choice("LEF"), rng)},
            lambda: {"through": s.any_of("P", rng), "direction": s.any_of(rng.choice("PL"), rng)},
            lambda: {"common-perp-of": [s.any_of("L", rng), s.any_of("L", rng)]},
            lambda: {"meet": [s.any_of(rng.choice("EF"), rng), s.any_of("E", rng)]},
        ])())
    return out


if __name__ == "__main__":
    cli(sys.modules[__name__])
