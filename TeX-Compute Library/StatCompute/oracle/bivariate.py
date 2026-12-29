"""Oracle của Bivariate (faststat). Viết từ định nghĩa toán, không từ mã TeX (luật T11)."""
import math
import sys
from fractions import Fraction as Fr
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from oracle import Fail, cli  # noqa: E402

OBJECT = "Bivariate"
COMMAND = "StatSolveBivariate"
FIELDS = ["n", "mean-x", "mean-y", "var-x", "var-y", "sd-x", "sd-y", "covariance", "corr", "slope", "intercept", "predicted", "residuals",
          "x-vals", "y-vals", "sum-x", "sum-squares-x", "sample-covariance", "r-squared", "equation", "sample-var-x", "sample-var-y",
          "sample-sd-x", "sample-sd-y"]
LIMIT = 120
NO = "undefined"


def text(v):
    if isinstance(v, (Fr, int)):
        return str(Fr(v))
    return v if isinstance(v, str) else f"{v:.9g}"


def row(vs):
    return ", ".join(text(v) for v in vs)


def nums(s):
    return [Fr(x.strip()) for x in str(s).split(",") if x.strip()]


def line(m, b):
    """Phương trình y = mx + b viết gọn."""
    if not m:
        return f"y = {b}"
    head = "" if m == 1 else "-" if m == -1 else str(m) if m.denominator == 1 else f"-({-m})" if m < 0 else f"({m})"
    return f"y = {head}x" + (f" {'+' if b > 0 else '-'} {abs(b)}" if b else "")


def solve(**a):
    xs, ys = nums(a.get("x-vals", "")), nums(a.get("y-vals", ""))
    ws = nums(a["weights"]) if a.get("weights") else [Fr(1)] * len(xs)
    if not xs or len(xs) != len(ys) or len(ws) != len(xs) or min(ws) < 0 or sum(ws) == 0:
        raise Fail("bad-input")
    n = sum(ws)
    mx, my = sum(w * x for w, x in zip(ws, xs)) / n, sum(w * y for w, y in zip(ws, ys)) / n
    vx = sum(w * (x - mx) ** 2 for w, x in zip(ws, xs)) / n
    vy = sum(w * (y - my) ** 2 for w, y in zip(ws, ys)) / n
    cov = sum(w * (x - mx) * (y - my) for w, x, y in zip(ws, xs, ys)) / n
    m = cov / vx if vx else None
    b = my - m * mx if vx else None
    both = vx and vy
    up = n / (n - 1) if n > 1 else None
    out = {
        "n": n, "mean-x": mx, "mean-y": my, "var-x": vx, "var-y": vy, "sd-x": math.sqrt(vx), "sd-y": math.sqrt(vy), "covariance": cov,
        "corr": float(cov) / math.sqrt(vx * vy) if both else NO, "slope": m if vx else NO, "intercept": b if vx else NO,
        "predicted": row(m * x + b for x in nums(a["at"])) if vx and a.get("at") else NO,
        "residuals": row(y - m * x - b for x, y in zip(xs, ys)) if vx else NO, "x-vals": row(xs), "y-vals": row(ys),
        "sum-x": sum(w * x for w, x in zip(ws, xs)), "sum-squares-x": sum(w * x * x for w, x in zip(ws, xs)),
        "sample-covariance": cov * up if up else NO, "r-squared": cov**2 / (vx * vy) if both else NO, "equation": line(m, b) if vx else NO,
        "sample-var-x": vx * up if up else NO, "sample-var-y": vy * up if up else NO,
        "sample-sd-x": math.sqrt(vx * up) if up else NO, "sample-sd-y": math.sqrt(vy * up) if up else NO,
    }
    return {k: text(v) for k, v in out.items()}


def keys(inputs):
    return ", ".join(f"{k} = {{{v}}}" for k, v in inputs.items())


EDGE = [
    {"x-vals": "1, 2, 3, 4, 5", "y-vals": "2, 4, 5, 4, 5", "at": "6"},
    {"x-vals": "1, 2, 3", "y-vals": "2, 4, 6"},
    {"x-vals": "1, 2, 3", "y-vals": "3, 2, 1"},
    {"x-vals": "2, 2, 2", "y-vals": "1, 2, 3"},
    {"x-vals": "1, 2, 3", "y-vals": "4, 4, 4"},
    {"x-vals": "1, 2", "y-vals": "4"},
    {"x-vals": "1, 2, 3", "y-vals": "1, 3, 2", "weights": "2, 0, 5"},
    {"x-vals": "5", "y-vals": "3"},
]

EXAMPLES = [
    ({"x-vals": "1, 2, 3, 4", "y-vals": "2, 4, 5, 9"}, {"mean-x": "5/2", "mean-y": "5", "covariance": "11/4", "slope": "11/5", "intercept": "-1/2", "r-squared": "121/130"}),
]


def some(rng):
    k = rng.randint(2, 7)
    ca = {"x-vals": ", ".join(str(rng.randint(-6, 9)) for _ in range(k)), "y-vals": ", ".join(str(rng.randint(-6, 9)) for _ in range(k))}
    if rng.random() < 0.3:
        ca["weights"] = ", ".join(str(rng.randint(0, 3)) for _ in range(k))
    if rng.random() < 0.4:
        ca["at"] = "1/2, 7"
    return ca


def cases(rng, count):
    out = list(EDGE)
    while len(out) < min(count, LIMIT):
        out.append(some(rng))
    return out


if __name__ == "__main__":
    cli(sys.modules[__name__])
