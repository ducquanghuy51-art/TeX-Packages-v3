"""Oracle của Surface (fastfunc). Viết từ định nghĩa toán, không từ mã TeX (luật T11)."""
import math
import sys
from fractions import Fraction
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from oracle import Fail, cli  # noqa: E402

OBJECT = "Surface"
COMMAND = "CalcSolveSurface"
FIELDS = ["points"]
_NAMES = {"sin": math.sin, "cos": math.cos, "exp": math.exp, "sqrt": math.sqrt, "__builtins__": {}}


def _fmt(x):
    s = f"{round(float(x), 6) + 0.0:.6f}".rstrip("0").rstrip(".")
    return "0" if s in ("", "-0") else s


def solve(expr, domain, steps="12"):
    """Lưới (steps + 1) x (steps + 1) điểm của z = f(x, y), đi theo từng hàng y."""
    sides = [[Fraction(v) for v in part.strip().strip("[]").split(",")] for part in domain.split(" x ")]
    (a, b), (c, d) = sides
    n = int(steps)
    if n < 1 or a >= b or c >= d:
        raise Fail("bad-input")
    out = []
    for j in range(n + 1):
        for i in range(n + 1):
            x, y = a + (b - a) * i / n, c + (d - c) * j / n
            try:
                z = eval(expr.replace("^", "**"), dict(_NAMES), {"x": float(x), "y": float(y)})
            except (ValueError, ZeroDivisionError):
                continue
            out.append(f"({_fmt(x)}, {_fmt(y)}, {_fmt(z)})")
    return {"points": ", ".join(out)}


def keys(inputs):
    return ", ".join(f"{k} = {{{v}}}" for k, v in inputs.items())


EDGE = [
    {"expr": "x^2 - y^2", "domain": "[-1, 1] x [-1, 1]", "steps": "2"},
    {"expr": "sqrt(1 - x^2 - y^2)", "domain": "[-1, 1] x [0, 1]", "steps": "4"},
    {"expr": "x*y", "domain": "[1, 0] x [0, 1]", "steps": "2"},
]

EXAMPLES = [
    (
        {"expr": "x*y", "domain": "[0, 1] x [0, 2]", "steps": "1"},
        {"points": "(0, 0, 0), (1, 0, 0), (0, 2, 0), (1, 2, 2)"},
    ),
]


def cases(rng, count):
    out = list(EDGE)
    while len(out) < min(count, 25):
        a, b, c = (rng.randint(-3, 3) for _ in range(3))
        out.append({"expr": f"({a})*x^2 + ({b})*x*y + ({c})*y", "domain": f"[{a}, {a + 2}] x [{b}, {b + 1}]",
                    "steps": str(rng.randint(1, 4))})
    return out


if __name__ == "__main__":
    cli(sys.modules[__name__])
