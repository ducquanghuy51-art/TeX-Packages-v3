"""Oracle của ODE (fastfunc). Viết từ định nghĩa toán, không từ mã TeX (luật T11)."""
import math
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from oracle import Fail, cli  # noqa: E402

OBJECT = "ODE"
COMMAND = "CalcSolveODE"
FIELDS = ["points", "final-value", "status"]

_PT_RE = re.compile(r"\(\s*([+-]?\d+(?:\.\d+)?)\s*,\s*([+-]?\d+(?:\.\d+)?)\s*\)")


def _fmt(x):
    v = round(x, 6)
    if v == 0:
        return "0"
    s = f"{v:.6f}".rstrip("0").rstrip(".")
    return "0" if s in ("", "-0") else s


def _rhs(eq, x, y):
    s = str(eq).split("=")[-1].strip()
    ns = {"x": x, "y": y, "sin": math.sin, "cos": math.cos, "exp": math.exp, "__builtins__": {}}
    try:
        return float(eval(s.replace("^", "**"), ns, {}))
    except Exception as exc:
        raise Fail("bad-input") from exc


def solve(eq, initial, upper, **kwargs):
    m = _PT_RE.match(str(initial).strip())
    if not m:
        raise Fail("bad-input")
    x, y = float(m.group(1)), float(m.group(2))
    wide = float(upper) - x
    raw = kwargs.get("step-size")
    if raw is not None and float(raw) <= 0:
        raise Fail("bad-input")
    steps = 10 if raw is None else max(1, round(abs(wide) / float(raw)))
    h = wide / steps
    pts = [f"({_fmt(x)}, {_fmt(y)})"]
    for _ in range(steps):
        k1 = _rhs(eq, x, y)
        if kwargs.get("method") == "euler":
            y += h * k1
        else:
            k2 = _rhs(eq, x + h / 2, y + h * k1 / 2)
            k3 = _rhs(eq, x + h / 2, y + h * k2 / 2)
            k4 = _rhs(eq, x + h, y + h * k3)
            y += h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
        x += h
        pts.append(f"({_fmt(x)}, {_fmt(y)})")
    return {"points": ", ".join(pts), "final-value": _fmt(y), "status": "ok"}


def keys(inputs):
    return ", ".join(f"{k} = {{{v}}}" for k, v in inputs.items()) + ", decimals = 6"


EDGE = [
    {"eq": "y' = y", "initial": "(0, 1)", "upper": "1", "step-size": "0.5"},
    {"eq": "y' = x", "initial": "(0, 0)", "upper": "1"},
    {"eq": "y' = x", "initial": "(1, 2)", "upper": "2", "step-size": "0.25", "method": "euler"},
    {"eq": "y' = x - y", "initial": "(1, 2)", "upper": "0", "step-size": "0.25", "method": "rk4"},
    {"eq": "y' = x", "initial": "(1, 2)", "upper": "2", "step-size": "-1"},
]

EXAMPLES = [
    (
        {"eq": "y' = y", "initial": "(0, 1)", "upper": "1", "step-size": "0.5"},
        {"points": "(0, 1), (0.5, 1.648438), (1, 2.717346)", "final-value": "2.717346", "status": "ok"},
    ),
]


def cases(rng, count):
    out = list(EDGE)
    while len(out) < min(count, 60):
        a, b = rng.randint(-1, 2), rng.randint(-1, 1)
        case = {"eq": f"y' = ({a})*x + ({b})*y", "initial": f"(0, {rng.randint(0, 3)})", "upper": str(rng.randint(1, 2)),
                "step-size": "0.5", "method": rng.choice(["rk4", "euler"])}
        out.append(case)
    return out


if __name__ == "__main__":
    cli(sys.modules[__name__])
