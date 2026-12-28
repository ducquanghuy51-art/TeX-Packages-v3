"""Oracle của Equation (fasttrig). Viết từ định nghĩa toán, không từ mã TeX (luật T11)."""
import math
import re
import sys
from fractions import Fraction
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from oracle import Fail, cli  # noqa: E402

OBJECT = "Equation"
COMMAND = "TrigSolveEquation"
FIELDS = ["status", "roots", "count", "general"]

_EQ_RE = re.compile(r"^\s*(sin|cos|tan)\(\s*x\s*\)\s*=\s*([+-]?\d+(?:/\d+)?)\s*$")


def _fmt(x):
    v = round(x, 6)
    if v == 0:
        return "0"
    s = f"{v:.6f}".rstrip("0").rstrip(".")
    return "0" if s in ("", "-0") else s


def _end(text):
    """Đầu mút như 2pi, -pi/2, 3*pi/4."""
    t = text.replace(" ", "").replace("*", "")
    t = re.sub(r"(?<=\d)pi", "*pi", t)
    if not re.fullmatch(r"[-+*/().\dpi]+", t):
        raise Fail("bad-input")
    return float(eval(t, {"pi": math.pi, "__builtins__": {}}))


def _range(spec):
    m = re.fullmatch(r"\s*([\[(])([^,;]+)[,;]([^,;]+)([\])])\s*", spec)
    if not m:
        raise Fail("bad-input")
    lo, hi = _end(m[2]), _end(m[3])
    if lo > hi:
        raise Fail("bad-input")
    return lo, hi, m[1] == "[", m[4] == "]"


def solve(**inputs):
    m = _EQ_RE.match(str(inputs["eq"]))
    if not m:
        raise Fail("bad-input")
    lo, hi, with_lo, with_hi = _range(str(inputs.get("range-spec") or "[0, 2pi)"))
    fn, val_s = m.groups()
    v = float(Fraction(val_s))
    if fn != "tan" and abs(v) > 1.0:
        return {"status": "none", "roots": "", "count": "0", "general": "none"}
    base = {"sin": math.asin, "cos": math.acos, "tan": math.atan}[fn](v)
    if fn == "sin":
        starts, gen = (base, math.pi - base), f"x={_fmt(base)}+2k*pi"
    elif fn == "cos":
        starts, gen = (base, -base), f"x=+-{_fmt(base)}+2k*pi"
    else:
        starts, gen = (base, base + math.pi), f"x={_fmt(base)}+k*pi"

    def inside(x):
        if abs(x - lo) < 1e-9:
            return with_lo and (with_hi or hi - lo > 1e-8)
        if abs(x - hi) < 1e-9:
            return with_hi
        return lo < x < hi

    turns = int(max(abs(lo), abs(hi)) / (2 * math.pi)) + 3
    roots = {round(s + 2 * math.pi * k, 6) + 0.0 for s in starts for k in range(-turns, turns + 1)
             if inside(s + 2 * math.pi * k)}
    return {
        "status": "ok",
        "roots": ",".join(_fmt(r) for r in sorted(roots)),
        "count": str(len(roots)),
        "general": gen,
    }


def keys(inputs):
    return ", ".join(f"{k} = {{{v}}}" for k, v in inputs.items())


EDGE = [
    {"eq": "sin(x) = 1/2"},
    {"eq": "cos(x) = 1"},
    {"eq": "sin(x) = 2"},
    {"eq": "tan(x) = 1"},
    {"eq": "sin(x) = 0", "range-spec": "[0, 2pi]"},
    {"eq": "sin(x) = 0", "range-spec": "(0, 2pi)"},
    {"eq": "cos(x) = 1/2", "range-spec": "[-pi; 3*pi]"},
    {"eq": "sin(x) = 1", "range-spec": "[0, 1]"},
    {"eq": "tan(x) = -1", "range-spec": "(-pi/4, 7pi/4]"},
    {"eq": "sin(x) = 0", "range-spec": "[pi, pi]"},
    {"eq": "sin(x) = 0", "range-spec": "[2pi, 0]"},
    {"eq": "sin(x) = 0", "range-spec": "0..pi"},
]

EXAMPLES = [
    (
        {"eq": "sin(x) = 1/2"},
        {"status": "ok", "roots": "0.523599,2.617994", "count": "2", "general": "x=0.523599+2k*pi"},
    ),
    (
        {"eq": "sin(x) = 0", "range-spec": "[-pi, pi)"},
        {"status": "ok", "roots": "-3.141593,0", "count": "2", "general": "x=0+2k*pi"},
    ),
]


def cases(rng, count):
    out = list(EDGE)
    while len(out) < count:
        fn = rng.choice(["sin", "cos", "tan"])
        num = rng.randint(-3, 3)
        den = rng.choice([1, 2, 4])
        f = Fraction(num, den)
        v_s = str(f.numerator) if f.denominator == 1 else f"{f.numerator}/{f.denominator}"
        case = {"eq": f"{fn}(x) = {v_s}"}
        if rng.random() < 0.7:
            lo = rng.randint(-6, 4)
            hi = lo + rng.randint(1, 8)
            case["range-spec"] = f"{rng.choice('[(')}{lo}pi/2, {hi}pi/2{rng.choice('])')}"
        out.append(case)
    return out


if __name__ == "__main__":
    cli(sys.modules[__name__])
