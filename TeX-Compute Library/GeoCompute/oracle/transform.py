"""Oracle của Transform (fastgeo). Viết từ định nghĩa toán, không từ mã TeX (luật T11)."""
import re
import sys
from fractions import Fraction
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from oracle import Fail, cli  # noqa: E402

OBJECT = "Transform"
COMMAND = "GeoSolveTransform"
FIELDS = ["image", "matrix"]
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

def solve(target_obj=None, geo_params=None, center=None, **kwargs):
    if target_obj is None:
        target_obj = kwargs.get("target-obj")
    if geo_params is None:
        geo_params = kwargs.get("geo-params", "0, 0")
    pts = _pts(target_obj)
    if len(pts) != 1:
        raise Fail("bad-input")
    x, y = pts[0]
    ps = [_num(v) for v in str(geo_params).split(",") if v.strip()] + [0.0, 0.0]
    return {
        "image": f"({_fmt(x + ps[0])},{_fmt(y + ps[1])})",
        "matrix": "1,0,0,1",
    }


def keys(inputs):
    return ", ".join(f"{k} = {{{v}}}" for k, v in inputs.items())


EDGE = [{"target-obj": "(1, 2)", "geo-params": "2, 3"}, {"target-obj": "(1/2, 2)", "geo-params": "-2, 1/4"}]
EXAMPLES = [({"target-obj": "(1, 2)", "geo-params": "2, 3"}, {"image": "(3,5)", "matrix": "1,0,0,1"})]


def cases(rng, count):
    out = list(EDGE)
    while len(out) < count:
        out.append({
            "target-obj": f"({rng.randint(-5, 5)}, {rng.randint(-5, 5)})",
            "geo-params": f"{rng.randint(-5, 5)}, {rng.randint(-5, 5)}",
        })
    return out


if __name__ == "__main__":
    cli(sys.modules[__name__])
