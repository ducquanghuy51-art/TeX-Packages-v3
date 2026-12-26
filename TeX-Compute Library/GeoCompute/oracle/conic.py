"""Oracle của Conic (fastgeo). Viết từ định nghĩa toán, không từ mã TeX (luật T11)."""
import math
import re
import sys
from fractions import Fraction
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from oracle import Fail, cli  # noqa: E402

OBJECT = "Conic"
COMMAND = "GeoSolveConic"
_PT = re.compile(r"\(([^(),]+),([^(),]+)\)")
FIELDS = ["eccentricity", "foci", "area", "arc-length"]

def _fmt(x):
    v = round(x, 6)
    if v == 0:
        return "0"
    s = f"{v:.6f}".rstrip("0").rstrip(".")
    return "0" if s in ("", "-0") else s

def _num(t):
    """Số nguyên, thập phân hoặc phân số."""
    try:
        return float(Fraction(str(t).replace(" ", "")))
    except (ValueError, ZeroDivisionError):
        raise Fail("bad-input")

def _pts(raw):
    return [(_num(x), _num(y)) for x, y in _PT.findall(str(raw or ""))]

def solve(center=None, geo_params=None, **kwargs):
    if geo_params is None:
        geo_params = kwargs.get("geo-params", "")
    cen = _pts(center) if center is not None else [(0.0, 0.0)]
    ps = [_num(v) for v in str(geo_params).split(",")]
    if len(cen) != 1 or len(ps) != 2 or min(ps) <= 0:
        raise Fail("bad-input")
    (h, k), (p, q) = cen[0], ps
    c = math.sqrt(abs(p * p - q * q))
    f1, f2 = ((h - c, k), (h + c, k)) if p >= q else ((h, k - c), (h, k + c))
    # Chu vi: tích phân tốc độ theo tham số; tổng hình thang của hàm tuần hoàn hội tụ rất nhanh.
    n = 4000
    arc = 2 * math.pi / n * sum(math.hypot(p * math.sin(t), q * math.cos(t)) for t in (2 * math.pi * i / n for i in range(n)))
    return {
        "eccentricity": _fmt(c / max(p, q)),
        "foci": f"({_fmt(f1[0])},{_fmt(f1[1])}),({_fmt(f2[0])},{_fmt(f2[1])})",
        "area": _fmt(math.pi * p * q),
        "arc-length": _fmt(arc),
    }


def keys(inputs):
    return ", ".join(f"{k} = {{{v}}}" for k, v in inputs.items())


EDGE = [
    {"center": "(0, 0)", "geo-params": "5, 3"}, {"center": "(0, 0)", "geo-params": "4, 4"},
    {"center": "(1, -1)", "geo-params": "3, 5"}, {"geo-params": "2, 1/2"},
    {"center": "(0, 0)", "geo-params": "2, 0"},
]
EXAMPLES = [({"center": "(0, 0)", "geo-params": "5, 3"}, {"eccentricity": "0.8", "foci": "(-4,0),(4,0)", "area": "47.12389", "arc-length": "25.526999"})]


def cases(rng, count):
    out = list(EDGE)
    while len(out) < count:
        out.append({
            "center": f"({rng.randint(-5, 5)}, {rng.randint(-5, 5)})",
            "geo-params": f"{rng.randint(1, 10)}, {rng.randint(1, 10)}",
        })
    return out


if __name__ == "__main__":
    cli(sys.modules[__name__])
