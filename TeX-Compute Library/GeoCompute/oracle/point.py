"""Oracle của Point (fastgeo). Viết từ định nghĩa toán, không từ mã TeX (luật T11)."""
import math
import re
import sys
from fractions import Fraction
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from oracle import Fail, cli  # noqa: E402

OBJECT = "Point"
COMMAND = "GeoSolvePoint"
FIELDS = ["x", "y", "distance", "midpoint", "barycentric"]
_PT = re.compile(r"\(([^(),]+),([^(),]+)\)")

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

def solve(coords, refs=None):
    pts = _pts(coords)
    if len(pts) != 1:
        raise Fail("bad-input")
    x, y = pts[0]
    return {
        "x": _fmt(x),
        "y": _fmt(y),
        "distance": _fmt(math.hypot(x, y)),
        "midpoint": f"({_fmt(x / 2)},{_fmt(y / 2)})",
        "barycentric": "",
    }


def keys(inputs):
    return ", ".join(f"{k} = {{{v}}}" for k, v in inputs.items())


EDGE = [{"coords": "(0, 0)"}, {"coords": "(3, 4)"}, {"coords": "(-6, 8)"}, {"coords": "(1/2, -3/4)"}]
EXAMPLES = [({"coords": "(3, 4)"}, {"x": "3", "y": "4", "distance": "5", "midpoint": "(1.5,2)", "barycentric": ""})]


def cases(rng, count):
    out = list(EDGE)
    while len(out) < count:
        out.append({"coords": f"({rng.randint(-10, 10)}, {rng.randint(-10, 10)})"})
    return out


if __name__ == "__main__":
    cli(sys.modules[__name__])
