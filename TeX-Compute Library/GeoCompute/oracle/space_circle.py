"""Oracle của Circle trong không gian (fastgeo): giao của mặt cầu với mặt phẳng hay mặt cầu khác (luật T11)."""
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import _space as s  # noqa: E402
from _geo import cli  # noqa: E402
from _space import E, F, Fail, L, S, add, dot, fmt, keys, size, sub, triple  # noqa: E402,F401

OBJECT = "Circle"
COMMAND = "GeoSolveCircle"
FIELDS = ["center", "radius", "area", "circumference", "eq", "contacts"]


def _center(items):
    """(tâm đường tròn, tâm mặt cầu, bán kính mặt cầu)"""
    items = sorted(items, key=lambda i: i[0] != "S")
    if len(items) != 2 or items[0][0] != "S" or items[1][0] not in "SEF":
        raise Fail("bad-input")
    o, r = items[0][2]
    if items[1][0] != "S":
        return s.foot(o, items[1]), o, r
    q, t = items[1][2]
    d = size(sub(q, o))
    if d == 0:
        raise Fail("no-solution")
    along = (d * d + r * r - t * t) / 2 / d  # định lí côsin trong tam giác hai tâm và một điểm chung
    return add(o, sub(q, o), along / d), o, r


def solve(**k):
    c, o, r = _center(k["meet"])
    left = r * r - dot(sub(c, o), sub(c, o))
    if left < 1e-8:
        raise Fail("no-solution")
    t = math.sqrt(left)
    return {"center": triple(c), "radius": fmt(t), "area": fmt(math.pi * left), "circumference": fmt(2 * math.pi * t), "eq": "undefined", "contacts": "undefined"}


BALL = S((0, 0, 0), 5)
EDGE = [
    {"meet": [BALL, E(0, 0, 1, -3)]}, {"meet": [E(0, 0, 1, -3), BALL]}, {"meet": [BALL, E(0, 0, 1, -5)]}, {"meet": [BALL, E(0, 0, 1, -6)]},
    {"meet": [BALL, F((3, 0, 0), (0, 3, 0), (0, 0, 3))]}, {"meet": [BALL, S((0, 0, 6), 5)]}, {"meet": [BALL, S((0, 0, 0), 3)]}, {"meet": [BALL, S((0, 0, 9), 3)]},
    {"meet": [BALL, L((0, 0, 0), (1, 1, 1))]}, {"meet": [BALL, E(0, 0, 1, 0), E(1, 0, 0, 0)]},
]
EXAMPLES = [({"meet": [BALL, E(0, 0, 1, -3)]}, {
    "center": "(0,0,3)", "radius": "4", "area": "50.265482", "circumference": "25.132741", "eq": "undefined", "contacts": "undefined"})]


def cases(rng, count):
    out = list(EDGE)
    while len(out) < count:
        out.append({"meet": [s.any_of("S", rng), s.any_of(rng.choice("EFS"), rng)]})
    return out


if __name__ == "__main__":
    cli(sys.modules[__name__])
