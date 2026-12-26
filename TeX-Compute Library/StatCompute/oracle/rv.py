"""Oracle của RV (faststat). Viết từ định nghĩa toán, không từ mã TeX (luật T11)."""
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from oracle import Fail, cli  # noqa: E402

OBJECT = "RV"
COMMAND = "StatSolveRV"
FIELDS = ["mean", "variance", "sd", "cdf", "query-prob"]


def _fmt(x):
    v = round(x, 6)
    if v == 0:
        return "0"
    s = f"{v:.6f}".rstrip("0").rstrip(".")
    return "0" if s in ("", "-0") else s


def solve(kind, x_vals=None, y_vals=None, n=None, prob=None, **kwargs):
    x_vals = x_vals if x_vals is not None else kwargs.get("x-vals")
    y_vals = y_vals if y_vals is not None else kwargs.get("y-vals")
    xs = [float(v) for v in str(x_vals or "").split(",") if v.strip()]
    ask = None
    k = str(kind).strip().lower()
    if k == "binomial":
        nn = int(str(n).strip()) if n is not None else 1
        p = float(str(prob).strip()) if prob is not None else 0.5
        if nn < 1 or p < 0 or p > 1 or len(xs) > 2:
            raise Fail("bad-input")
        law = [(i, math.comb(nn, i) * p**i * (1.0 - p) ** (nn - i)) for i in range(nn + 1)]
        if xs:
            ask = sum(q for v, q in law if xs[0] <= v <= xs[-1])
    elif k == "discrete":
        qs = [float(v) for v in str(y_vals or "").split(",") if v.strip()]
        if not xs or len(xs) != len(qs) or min(qs) < 0 or abs(sum(qs) - 1) > 1e-6:
            raise Fail("bad-input")
        if any(b <= a for a, b in zip(xs, xs[1:])):
            raise Fail("bad-input")
        law = list(zip(xs, qs))
    else:
        raise Fail("bad-input")
    mean = sum(v * q for v, q in law)
    var = sum((v - mean) ** 2 * q for v, q in law)
    cdf, acc = [], 0.0
    for _, q in law:
        acc += q
        cdf.append(_fmt(min(1.0, acc)))
    return {
        "mean": _fmt(mean),
        "variance": _fmt(var),
        "sd": _fmt(math.sqrt(var)),
        "cdf": ",".join(cdf),
        "query-prob": "undefined" if ask is None else _fmt(ask),
    }


def keys(inputs):
    parts = [f"kind = {inputs['kind']}"]
    parts += [f"{k} = {inputs[k]}" for k in ("n", "prob") if inputs.get(k)]
    parts += [f"{k} = {{{inputs[k]}}}" for k in ("x-vals", "y-vals") if inputs.get(k)]
    return ", ".join(parts)


EDGE = [
    {"kind": "binomial", "n": "5", "prob": "0.5"},
    {"kind": "binomial", "n": "1", "prob": "0.3"},
    {"kind": "binomial", "n": "4", "prob": "0"},
    {"kind": "binomial", "n": "4", "prob": "1"},
    {"kind": "binomial", "n": "10", "prob": "0.35", "x-vals": "3"},
    {"kind": "binomial", "n": "12", "prob": "0.5", "x-vals": "4, 7"},
    {"kind": "discrete", "x-vals": "0, 1, 3", "y-vals": "0.5, 0.3, 0.2"},
    {"kind": "discrete", "x-vals": "0, 1, 3", "y-vals": "0.5, 0.3, 0.3"},
    {"kind": "discrete", "x-vals": "1, 0", "y-vals": "0.5, 0.5"},
]

EXAMPLES = [
    (
        {"kind": "binomial", "n": "5", "prob": "0.5"},
        {
            "mean": "2.5",
            "variance": "1.25",
            "sd": "1.118034",
            "cdf": "0.03125,0.1875,0.5,0.8125,0.96875,1",
            "query-prob": "undefined",
        },
    ),
]


def cases(rng, count):
    out = list(EDGE)
    while len(out) < count:
        nn = rng.randint(1, 8)
        p = round(rng.randint(1, 9) / 10.0, 2)
        case = {"kind": "binomial", "n": str(nn), "prob": str(p)}
        if rng.random() < 0.4:
            case["x-vals"] = ", ".join(map(str, sorted(rng.sample(range(nn + 1), rng.randint(1, 2)))))
        out.append(case)
    return out


if __name__ == "__main__":
    cli(sys.modules[__name__])
