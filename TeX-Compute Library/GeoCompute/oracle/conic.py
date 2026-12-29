"""Oracle của Conic (fastgeo). Viết từ định nghĩa toán, không từ mã TeX (luật T11)."""
import cmath
import math
import re
import sys
from fractions import Fraction
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import _conic as c2  # noqa: E402
import _geo as g  # noqa: E402
from _geo import Fail, cli, fmt, keys, num, pair, point  # noqa: E402,F401

OBJECT = "Conic"
COMMAND = "GeoSolveConic"
FIELDS = ["kind", "center", "foci", "vertices", "directrices", "asymptotes", "eccentricity", "area", "arc-length", "eq",
          "canonical-eq"]


def _reals(raw, count):
    out = [num(v) for v in str(raw).split(",")]
    if len(out) != count:
        raise Fail("bad-input")
    return out


def _turn(k):
    return cmath.rect(1, math.radians(num(k.get("angle", "0"))))


def _axes(k):
    p, q = _reals(k["semi-axes"], 2)
    if min(p, q) <= 0:
        raise Fail("bad-input")
    return k["kind"], point(k.get("center", "(0,0)")), _turn(k), p, q


def _vertex(k):
    p = num(k["focal-parameter"])
    if p <= 0:
        raise Fail("bad-input")
    return "parabola", point(k["vertex"]), _turn(k), p, 0.0


def _foci(k):
    f, h = g.points(k["foci"], 2)
    a, c = num(k["semi-major"]), abs(h - f) / 2
    if a <= 0 or abs(a * a - c * c) < 1e-15:
        raise Fail("bad-input")
    u = (h - f) / (2 * c) if c else 1 + 0j
    return "ellipse" if a > c else "hyperbola", (f + h) / 2, u, a, math.sqrt(abs(a * a - c * c))


def _focus(k):
    """Tập hợp điểm có tỉ số khoảng cách tới tiêu điểm và đường chuẩn bằng tâm sai."""
    f, e = point(k["focus"]), num(k.get("eccentricity", "1"))
    a, b = g.line(k["directrix"])
    if e <= 0:
        raise Fail("bad-input")
    return c2.sample(lambda z: abs(z - f) ** 2 - (e * g.cross(b - a, z - a) / abs(b - a)) ** 2)


def _det(m):
    """Định thức bằng khử Gauss trên phân số."""
    m, sign = [r[:] for r in m], Fraction(1)
    for i in range(len(m)):
        j = next((r for r in range(i, len(m)) if m[r][i]), None)
        if j is None:
            return Fraction(0)
        if j != i:
            m[i], m[j], sign = m[j], m[i], -sign
        sign *= m[i][i]
        for r in range(i + 1, len(m)):
            t = m[r][i] / m[i][i]
            m[r] = [x - t * y for x, y in zip(m[r], m[i])]
    return sign


def _five(k):
    """Hệ năm phương trình thuần nhất: nghiệm là các phần phụ đại số."""
    zs = g.points(k["points"], 5)
    rows = [[Fraction(v) for v in (x * x, x * y, y * y, x, y, 1)] for x, y in ((Fraction(z.real), Fraction(z.imag)) for z in zs)]
    q = [(-1) ** n * _det([r[:n] + r[n + 1:] for r in rows]) for n in range(6)]
    if not any(q):
        raise Fail("bad-input")
    top = max(map(abs, q))
    return [float(v / top) for v in q]


def _side(t):
    out = [0.0] * 6
    for sign, value, name in re.findall(r"([+-]?)(\d+(?:\.\d+)?)?(x\^2|y\^2|xy|x|y|)", t.replace(" ", "")):
        if value or name:
            out[("x^2", "xy", "y^2", "x", "y", "").index(name)] += float(sign + (value or "1"))
    return out


def _equation(k):
    left, right = map(_side, k["eq"].split("="))
    return [a - b for a, b in zip(left, right)]


def _line(z, u):
    return g.line_text(*g.coefficients(z, z + u))


def solve(**k):
    if "semi-axes" in k:
        form = _axes(k)
    elif "vertex" in k:
        form = _vertex(k)
    elif "foci" in k:
        form = _foci(k)
    else:
        q = _focus(k) if "focus" in k else _equation(k) if "eq" in k else _five(k)
        form = c2.shape(q)
        if form is None:
            raise Fail("bad-input")
    kind, z, u, p, q = form
    eq = k["eq"] if "eq" in k else c2.text(c2.of_shape(*form))
    none = {f: "undefined" for f in FIELDS}
    if kind == "parabola":
        two = "" if fmt(2 * p) == "1" else fmt(2 * p)
        return {**none, "kind": kind, "foci": pair(z + u * p / 2), "vertices": pair(z), "eccentricity": "1",
                "directrices": _line(z - u * p / 2, 1j * u), "eq": eq, "canonical-eq": f"y^2 = {two}x"}
    sign = "+" if kind == "ellipse" else "-"

    def share(name, v):
        return name + "^2" + ("" if fmt(v * v) == "1" else "/" + fmt(v * v))

    out = {**none, "center": pair(z), "eq": eq, "canonical-eq": f"{share('x', p)} {sign} {share('y', q)} = 1"}
    ends = [z - p * u, z + p * u]
    if kind == "hyperbola":
        c = math.hypot(p, q)
        out["asymptotes"] = ", ".join(_line(z, u * complex(p, s * q)) for s in (1, -1))
        return {**out, "kind": kind, "foci": f"{pair(z - c * u)},{pair(z + c * u)}", "vertices": ",".join(map(pair, ends)),
                "directrices": ", ".join(_line(z + s * u * p * p / c, 1j * u) for s in (-1, 1)), "eccentricity": fmt(c / p)}
    big, small, way = (p, q, u) if p >= q else (q, p, 1j * u)
    c = math.sqrt(big * big - small * small)
    # Chu vi: tổng hình thang của tốc độ theo tham số; hàm tuần hoàn nên hội tụ rất nhanh.
    n = 4000
    arc = 2 * math.pi / n * sum(math.hypot(p * math.sin(t), q * math.cos(t)) for t in (2 * math.pi * i / n for i in range(n)))
    out |= {"kind": "ellipse", "foci": f"{pair(z - c * way)},{pair(z + c * way)}", "eccentricity": fmt(c / big),
            "vertices": ",".join(map(pair, ends + [z - 1j * q * u, z + 1j * q * u])), "area": fmt(math.pi * p * q), "arc-length": fmt(arc)}
    if c < 1e-6 * big:
        return {**out, "kind": "circle", "foci": pair(z), "eccentricity": "0", "canonical-eq": f"x^2 + y^2 = {fmt(p * p)}"}
    out["directrices"] = ", ".join(_line(z + s * way * big * big / c, 1j * way) for s in (-1, 1))
    return out


EDGE = [
    {"kind": "ellipse", "center": "(0, 0)", "semi-axes": "5, 3"}, {"kind": "ellipse", "semi-axes": "4, 4"},
    {"kind": "ellipse", "center": "(1, -1)", "semi-axes": "3, 5"}, {"kind": "ellipse", "semi-axes": "2, 1/2", "angle": "30"},
    {"kind": "ellipse", "semi-axes": "2, 0"}, {"kind": "hyperbola", "semi-axes": "3, 4"},
    {"kind": "hyperbola", "semi-axes": "3, 4", "angle": "90", "center": "(1, 2)"},
    {"vertex": "(0, 0)", "focal-parameter": "2"}, {"vertex": "(1, 2)", "focal-parameter": "1", "angle": "-90"},
    {"vertex": "(1, 2)", "focal-parameter": "1/2", "angle": "45"}, {"vertex": "(1, 2)", "focal-parameter": "-1"},
    {"focus": "(1, 0)", "directrix": "(-1, 0), (-1, 1)"}, {"focus": "(1, 1)", "directrix": "(0, -1), (1, -2)"},
    {"focus": "(1, 0)", "directrix": "(4, 0), (4, 1)", "eccentricity": "1/2"},
    {"focus": "(4, 0)", "directrix": "(1, 0), (1, 1)", "eccentricity": "2"},
    {"focus": "(1, 0)", "directrix": "(1, 0), (1, 1)", "eccentricity": "1"},
    {"foci": "(-3, 0), (3, 0)", "semi-major": "5"}, {"foci": "(-5, 0), (5, 0)", "semi-major": "3"},
    {"foci": "(0, 0), (4, 4)", "semi-major": "4"}, {"foci": "(0, 0), (4, 0)", "semi-major": "2"},
    {"foci": "(1, 1), (1, 1)", "semi-major": "2"},
    {"eq": "x^2 + 4y^2 = 4"}, {"eq": "x^2 - y^2 = 1"}, {"eq": "y^2 = 4x"}, {"eq": "xy = 1"}, {"eq": "x^2 = 2y"},
    {"eq": "x^2 + y^2 - 2x = 3"}, {"eq": "5x^2 - 6xy + 5y^2 = 8"}, {"eq": "x^2 - 2xy + y^2 - 4x = 0"},
    {"eq": "x^2 - y^2 = 0"}, {"eq": "x^2 + y^2 + 1 = 0"}, {"eq": "x^2 = 1"}, {"eq": "x + y = 1"},
    {"points": "(5, 0), (-5, 0), (0, 3), (0, -3), (4, 9/5)"}, {"points": "(0, 0), (1, 1), (-1, 1), (2, 4), (-2, 4)"},
    {"points": "(1, 1), (2, 1/2), (-1, -1), (-2, -1/2), (1/2, 2)"}, {"points": "(0, 0), (1, 0), (2, 0), (3, 0), (1, 1)"},
    {"points": "(0, 0), (1, 0), (0, 1), (1, 1)"},
]
EXAMPLES = [(
    {"kind": "ellipse", "center": "(0, 0)", "semi-axes": "5, 3"},
    {"kind": "ellipse", "center": "(0,0)", "foci": "(-4,0),(4,0)", "vertices": "(-5,0),(5,0),(0,-3),(0,3)",
     "directrices": "4x + 25 = 0, 4x - 25 = 0", "asymptotes": "undefined", "eccentricity": "0.8", "area": "47.12389",
     "arc-length": "25.526999", "eq": "9x^2 + 25y^2 - 225 = 0", "canonical-eq": "x^2/25 + y^2/9 = 1"}),
]


def _random(kind, rng):
    if kind < 3:
        return {"kind": ("ellipse", "hyperbola", "ellipse")[kind], "center": g.spot(rng), "semi-axes": f"{rng.randint(1, 9)}, {rng.randint(1, 9)}",
                "angle": str(rng.choice([0, 0, 30, 45, 90, -60]))}
    if kind == 3:
        return {"vertex": g.spot(rng), "focal-parameter": str(rng.randint(1, 5)), "angle": str(rng.choice([0, 90, 180, 45, -120]))}
    if kind == 4:
        return {"focus": g.spot(rng), "directrix": g.spots(rng, 2), "eccentricity": rng.choice(["1", "1/2", "2", "3/4"])}
    if kind == 5:
        return {"foci": g.spots(rng, 2), "semi-major": str(rng.randint(1, 9))}
    if kind == 6:
        a, c = rng.randint(1, 5), rng.choice([-1, 1]) * rng.randint(1, 5)
        rest = "".join(f" {rng.choice('+-')} {rng.randint(1, 6)}{name}" for name in ("xy", "x", "y") if rng.random() < 0.6)
        return {"eq": f"{a}x^2 {'+' if c > 0 else '-'} {abs(c)}y^2{rest} = {rng.randint(0, 9)}"}
    return {"points": g.spots(rng, 5)}


def cases(rng, count):
    out = list(EDGE)
    while len(out) < count:
        out.append(_random(len(out) % 8, rng))
    return out


if __name__ == "__main__":
    cli(sys.modules[__name__])
