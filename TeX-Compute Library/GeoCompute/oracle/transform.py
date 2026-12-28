"""Oracle của Transform (fastgeo). Viết từ định nghĩa toán, không từ mã TeX (luật T11)."""
import cmath
import math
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

def solve(**inputs):
    """Mọi phép đều tính bằng số phức quanh tâm c."""
    pts = _pts(inputs["target-obj"])
    if len(pts) != 1:
        raise Fail("bad-input")
    z = complex(*pts[0])
    kind = inputs.get("kind") or "translate"
    ps = [_num(v) for v in str(inputs.get("geo-params") or "").split(",") if v.strip()]
    c = complex(*(_pts(inputs.get("center")) or [(0.0, 0.0)])[0])
    if kind == "translate":
        ps += [0.0, 0.0]
        image, act = z + complex(ps[0], ps[1]), lambda w: w
    elif kind in ("rotate", "homothety") and len(ps) == 1 and (kind == "rotate" or ps[0]):
        turn = cmath.rect(1, math.radians(ps[0])) if kind == "rotate" else ps[0]
        act = lambda w: w * turn
        image = c + act(z - c)
    elif kind == "reflect" and not ps:
        image, act = 2 * c - z, lambda w: -w
    elif kind == "reflect" and len(ps) == 3 and (ps[0] or ps[1]):
        normal = complex(ps[0], ps[1])
        along = 1j * normal / abs(normal)
        base = -ps[2] * normal / abs(normal) ** 2  # điểm của đường thẳng gần gốc nhất
        act = lambda w: along * (w / along).conjugate()
        image = base + act(z - base)
    else:
        raise Fail("bad-input")
    e1, e2 = act(1 + 0j), act(1j)  # ảnh của hai vectơ đơn vị là hai cột của ma trận
    return {
        "image": f"({_fmt(image.real)},{_fmt(image.imag)})",
        "matrix": ",".join(map(_fmt, (e1.real, e2.real, e1.imag, e2.imag))),
    }


def keys(inputs):
    return ", ".join(f"{k} = {{{v}}}" for k, v in inputs.items())


EDGE = [
    {"target-obj": "(1, 2)", "geo-params": "2, 3"},
    {"target-obj": "(1/2, 2)", "geo-params": "-2, 1/4"},
    {"target-obj": "(3, 1)", "kind": "rotate", "geo-params": "90"},
    {"target-obj": "(3, 1)", "kind": "rotate", "geo-params": "-60", "center": "(1, 1)"},
    {"target-obj": "(3, 1)", "kind": "homothety", "geo-params": "-1/2", "center": "(1, 5)"},
    {"target-obj": "(3, 1)", "kind": "homothety", "geo-params": "0"},
    {"target-obj": "(3, 1)", "kind": "reflect"},
    {"target-obj": "(3, 1)", "kind": "reflect", "center": "(1, -2)"},
    {"target-obj": "(3, 1)", "kind": "reflect", "geo-params": "1, -1, 0"},
    {"target-obj": "(3, 1)", "kind": "reflect", "geo-params": "0, 0, 2"},
    {"target-obj": "(3, 1)", "kind": "reflect", "geo-params": "1, 2"},
    {"target-obj": "(3, 1)", "kind": "rotate"},
    {"target-obj": "(3, 1)", "kind": "binomial"},
]
EXAMPLES = [
    ({"target-obj": "(1, 2)", "geo-params": "2, 3"}, {"image": "(3,5)", "matrix": "1,0,0,1"}),
    ({"target-obj": "(3, 1)", "kind": "rotate", "geo-params": "90"}, {"image": "(-1,3)", "matrix": "0,-1,1,0"}),
    ({"target-obj": "(3, 1)", "kind": "reflect", "geo-params": "1, -1, 0"}, {"image": "(1,3)", "matrix": "0,1,1,0"}),
]


def cases(rng, count):
    out = list(EDGE)

    def num():
        return str(rng.randint(-5, 5))

    while len(out) < count:
        kind = rng.choice(["translate", "rotate", "homothety", "reflect"])
        size = {"translate": 2, "rotate": 1, "homothety": 1, "reflect": rng.choice([0, 3])}[kind]
        case = {"target-obj": f"({num()}, {num()})", "kind": kind}
        if size:
            case["geo-params"] = ", ".join(num() for _ in range(size))
        if kind == "rotate":
            case["geo-params"] = str(15 * rng.randint(-24, 24))
        if kind != "translate" and size < 3 and rng.random() < 0.7:
            case["center"] = f"({num()}, {num()})"
        out.append(case)
    return out


if __name__ == "__main__":
    cli(sys.modules[__name__])
