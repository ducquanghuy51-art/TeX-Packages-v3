"""Oracle của Triangle (fastgeo). Viết từ định nghĩa toán, không từ mã TeX (luật T11)."""
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import _geo as g  # noqa: E402
from _geo import Fail, cli, fmt, keys, num, pair, point  # noqa: E402,F401

OBJECT = "Triangle"
COMMAND = "GeoSolveTriangle"
CENTERS = ["circumcenter", "incenter", "orthocenter", "centroid", "nine-point"]
FIELDS = ["area", "perimeter", "semiperimeter", "sides", "angles", "circumradius", "inradius", *CENTERS]


def solve(points):
    a, b, c = ps = g.triangle(points)
    x, y, z = abs(b - c), abs(a - c), abs(a - b)
    p = (x + y + z) / 2
    # Góc theo định lí côsin; bán kính là khoảng cách từ tâm tới đỉnh và tới cạnh.
    cos = lambda u, v, w: max(-1.0, min(1.0, (v * v + w * w - u * u) / (2 * v * w)))
    angles = [math.degrees(math.acos(t)) for t in (cos(x, y, z), cos(y, z, x), cos(z, x, y))]
    out = {name: g.center(name, *ps) for name in CENTERS}
    inner = out["incenter"]
    return {
        "area": fmt(abs(g.cross(b - a, c - a)) / 2), "perimeter": fmt(2 * p), "semiperimeter": fmt(p),
        "sides": ",".join(map(fmt, (x, y, z))), "angles": ",".join(map(fmt, angles)),
        "circumradius": fmt(abs(out["circumcenter"] - a)), "inradius": fmt(abs(inner - g.foot(inner, b, c))),
        **{name: pair(value) for name, value in out.items()},
    }


EDGE = [
    {"points": "(0,0), (3,0), (0,4)"}, {"points": "(-2,0), (4,0), (0,1.5)"},
    {"points": "(-3,2), (2,2), (-1/2,-2)"}, {"points": "(0,0), (1,1), (2,2)"},
]
EXAMPLES = [({"points": "(0,0), (3,0), (0,4)"}, {
    "area": "6", "perimeter": "12", "semiperimeter": "6", "sides": "5,4,3", "angles": "90,53.130102,36.869898",
    "circumradius": "2.5", "inradius": "1", "circumcenter": "(1.5,2)", "incenter": "(1,1)", "orthocenter": "(0,0)",
    "centroid": "(1,1.333333)", "nine-point": "(0.75,1)"})]


def cases(rng, count):
    out = list(EDGE)
    while len(out) < count:
        out.append({"points": g.spots(rng, 3, 8)})
    return out


if __name__ == "__main__":
    cli(sys.modules[__name__])
