"""Oracle của Triangle (fasttrig). Viết từ định nghĩa toán, không từ mã TeX (luật T11)."""
import cmath
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from oracle import Fail, cli  # noqa: E402

OBJECT = "Triangle"
COMMAND = "TrigSolveTriangle"
FIELDS = ["a", "b", "c", "angle-a", "angle-b", "angle-c", "area", "circumradius", "inradius"]


def _fmt(x):
    v = round(x, 6)
    if v == 0:
        return "0"
    s = f"{v:.6f}".rstrip("0").rstrip(".")
    return "0" if s in ("", "-0") else s


def _three(raw):
    if raw is None or not str(raw).strip():
        return [None] * 3
    vals = [float(x) if x.strip() else None for x in str(raw).split(",")]
    if len(vals) != 3 or any(v is not None and v <= 0 for v in vals):
        raise Fail("bad-input")
    return vals


def _place(sides, angles):
    """Dựng ba đỉnh bằng tọa độ rồi đo lại ba cạnh."""
    known = [i for i in range(3) if sides[i] is not None]
    given = [i for i in range(3) if angles[i] is not None]
    if (len(known), len(given)) == (3, 0):
        return sides
    if (len(known), len(given)) == (2, 1):
        apex = given[0]
        if apex in known or angles[apex] >= 180:
            raise Fail("bad-input")
        p, q = (sides[i] for i in known)
        out = list(sides)
        out[apex] = abs(p - cmath.rect(q, math.radians(angles[apex])))
        return out
    if (len(known), len(given)) == (1, 2):
        full = [180 - sum(angles[i] for i in given) if a is None else a for a in angles]
        if min(full) <= 0:
            raise Fail("bad-input")
        i = known[0]
        j, k = (i + 1) % 3, (i + 2) % 3
        # đỉnh j ở gốc, đỉnh k cách một đoạn sides[i]; hai tia cắt nhau ở đỉnh i
        tj, tk = (math.tan(math.radians(full[n])) if full[n] != 90 else math.inf for n in (j, k))
        base = sides[i]
        if math.isinf(tj):
            top = complex(0, base * tk)
        elif math.isinf(tk):
            top = complex(base, base * tj)
        else:
            x = base * tk / (tj + tk)
            top = complex(x, x * tj)
        out = [0.0] * 3
        out[i], out[k], out[j] = base, abs(top), abs(top - base)
        return out
    raise Fail("bad-input")


def solve(sides=None, angles=None):
    a, b, c = _place(_three(sides), _three(angles))
    if a <= 0 or b <= 0 or c <= 0 or a + b <= c or a + c <= b or b + c <= a:
        raise Fail("bad-input")
    ang_a = math.degrees(math.acos(max(-1.0, min(1.0, (b * b + c * c - a * a) / (2 * b * c)))))
    ang_b = math.degrees(math.acos(max(-1.0, min(1.0, (a * a + c * c - b * b) / (2 * a * c)))))
    ang_c = 180.0 - ang_a - ang_b
    s = (a + b + c) / 2.0
    area = math.sqrt(max(0.0, s * (s - a) * (s - b) * (s - c)))
    big_r = (a * b * c) / (4.0 * area)
    small_r = area / s
    return {
        "a": _fmt(a),
        "b": _fmt(b),
        "c": _fmt(c),
        "angle-a": _fmt(ang_a),
        "angle-b": _fmt(ang_b),
        "angle-c": _fmt(ang_c),
        "area": _fmt(area),
        "circumradius": _fmt(big_r),
        "inradius": _fmt(small_r),
    }


def keys(inputs):
    return ", ".join(f"{k} = {{{v}}}" for k, v in inputs.items())


EDGE = [
    {"sides": "3, 4, 5"},
    {"sides": "5, 5, 5"},
    {"sides": "5, 12, 13"},
    {"sides": "9, 2, 3"},
    {"sides": "2, 9, 3"},
    {"sides": "5, 7, ", "angles": " , , 60"},
    {"sides": " , 3, 4", "angles": "90, , "},
    {"sides": "10, , ", "angles": " , 45, 60"},
    {"sides": " , , 6", "angles": "30, 60, "},
    {"sides": " , 5, ", "angles": "120, 25, "},
    {"sides": "5, 7, ", "angles": "40, , "},
    {"sides": "5, , ", "angles": "100, 80, "},
    {"sides": "5, 7, ", "angles": " , , 180"},
    {"sides": "3, 4, 5", "angles": " , , 90"},
    {"angles": "60, 60, 60"},
    {"sides": "3, 4"},
    {"sides": "3, -4, 5"},
]

EXAMPLES = [
    (
        {"sides": "3, 4, 5"},
        {
            "a": "3",
            "b": "4",
            "c": "5",
            "angle-a": "36.869898",
            "angle-b": "53.130102",
            "angle-c": "90",
            "area": "6",
            "circumradius": "2.5",
            "inradius": "1",
        },
    ),
]


def cases(rng, count):
    out = list(EDGE)
    while len(out) < count:
        a = rng.randint(3, 15)
        b = rng.randint(3, 15)
        lo = abs(a - b) + 1
        hi = a + b - 1
        c = rng.randint(lo, hi)
        sides, angles = [str(a), str(b), str(c)], ["", "", ""]
        shape = rng.choice(["sss", "sas", "asa"])
        if shape == "sas":
            i = rng.randrange(3)
            sides[i], angles[i] = "", str(rng.randint(10, 170))
        elif shape == "asa":
            i = rng.randrange(3)
            sides = [s if n == i else "" for n, s in enumerate(sides)]
            angles[rng.randrange(3)] = "x"
            first = rng.randint(10, 100)
            todo = iter([str(first), str(rng.randint(10, 170 - first))])
            angles = ["" if v == "x" else next(todo) for v in angles]
        case = {"sides": ", ".join(sides)}
        if shape != "sss":
            case["angles"] = ", ".join(angles)
        out.append(case)
    return out


if __name__ == "__main__":
    cli(sys.modules[__name__])
