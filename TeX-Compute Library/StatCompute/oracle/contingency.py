"""Oracle của Contingency (faststat). Viết từ định nghĩa toán, không từ mã TeX (luật T11)."""
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from oracle import Fail, cli  # noqa: E402

OBJECT = "Contingency"
COMMAND = "StatSolveContingency"
FIELDS = ["total", "row-totals", "col-totals", "mean-x", "mean-y", "sd-x", "sd-y", "corr", "slope", "intercept"]


def _fmt(x):
    v = round(x, 6)
    if v == 0:
        return "0"
    s = f"{v:.6f}".rstrip("0").rstrip(".")
    return "0" if s in ("", "-0") else s


def _parse_floats(raw):
    if isinstance(raw, (list, tuple)):
        return [float(x) for x in raw]
    return [float(x.strip()) for x in str(raw).split(",") if x.strip()]


def solve(x_vals=None, y_vals=None, counts=None, **kwargs):
    if x_vals is None:
        x_vals = kwargs.get("x-vals")
    if y_vals is None:
        y_vals = kwargs.get("y-vals")
    xs = _parse_floats(x_vals) if x_vals is not None else []
    ys = _parse_floats(y_vals) if y_vals is not None else []
    rows, known = [], True
    if counts is not None and str(counts).strip():
        rows = [[int(c) for c in line.split(",")] for line in str(counts).split(";")]
        if len({len(r) for r in rows}) != 1 or min(min(r) for r in rows) < 0:
            raise Fail("bad-input")
        known = bool(xs) and bool(ys)
        xs = xs or [float(i + 1) for i in range(len(rows))]
        ys = ys or [float(j + 1) for j in range(len(rows[0]))]
        if len(xs) != len(rows) or len(ys) != len(rows[0]):
            raise Fail("bad-input")
        pts = [(x, y, w) for x, r in zip(xs, rows) for y, w in zip(ys, r)]
    else:
        if not xs or len(xs) != len(ys):
            raise Fail("bad-input")
        pts = [(x, y, 1) for x, y in zip(xs, ys)]
    n = sum(w for _, _, w in pts)
    if n == 0:
        raise Fail("bad-input")
    mx = sum(w * x for x, _, w in pts) / n
    my = sum(w * y for _, y, w in pts) / n
    sxx = sum(w * (x - mx) ** 2 for x, _, w in pts)
    syy = sum(w * (y - my) ** 2 for _, y, w in pts)
    sxy = sum(w * (x - mx) * (y - my) for x, y, w in pts)
    slope = sxy / sxx if sxx > 1e-12 else None
    root = math.sqrt(sxx * syy)

    def shown(value):
        return _fmt(value) if known and value is not None else "undefined"

    return {
        "total": str(n),
        "row-totals": ",".join(str(sum(r)) for r in rows),
        "col-totals": ",".join(str(sum(c)) for c in zip(*rows)),
        "mean-x": shown(mx),
        "mean-y": shown(my),
        "sd-x": shown(math.sqrt(sxx / n)),
        "sd-y": shown(math.sqrt(syy / n)),
        "corr": shown(sxy / root if root > 1e-12 else None),
        "slope": shown(slope),
        "intercept": shown(my - slope * mx if slope is not None else None),
    }


def keys(inputs):
    names = ("x-vals", "y-vals", "counts")
    return ", ".join(f"{k} = {{{inputs[k]}}}" for k in names if inputs.get(k))


EDGE = [
    {"x-vals": "1, 2, 3", "y-vals": "2, 4, 5"},
    {"x-vals": "1, 2, 3, 4", "y-vals": "2, 4, 6, 8"},
    {"x-vals": "1, 2, 3, 4", "y-vals": "8, 6, 4, 2"},
    {"x-vals": "2, 2, 2", "y-vals": "1, 5, 7"},
    {"x-vals": "1, 2, 3", "y-vals": "4, 4, 4"},
    {"counts": "10, 20; 30, 40"},
    {"x-vals": "1, 2", "y-vals": "1, 3, 5", "counts": "4, 2, 0; 1, 3, 6"},
    {"x-vals": "1, 2, 3", "y-vals": "1, 3", "counts": "4, 2; 1, 3"},
]

EXAMPLES = [
    (
        {"x-vals": "1, 2, 3", "y-vals": "2, 4, 5"},
        {
            "total": "3",
            "row-totals": "",
            "col-totals": "",
            "mean-x": "2",
            "mean-y": "3.666667",
            "sd-x": "0.816497",
            "sd-y": "1.247219",
            "corr": "0.981981",
            "slope": "1.5",
            "intercept": "0.666667",
        },
    ),
]


def cases(rng, count):
    out = list(EDGE)
    while len(out) < count:
        if rng.random() < 0.3:
            r, c = rng.randint(2, 3), rng.randint(2, 4)
            table = [[str(rng.randint(0, 9)) for _ in range(c)] for _ in range(r)]
            case = {"counts": "; ".join(", ".join(line) for line in table)}
            if rng.random() < 0.7:
                case["x-vals"] = ", ".join(str(v) for v in rng.sample(range(-5, 10), r))
                case["y-vals"] = ", ".join(str(v) for v in rng.sample(range(-5, 10), c))
            out.append(case)
            continue
        k = rng.randint(3, 7)
        xs = [rng.randint(-5, 10) for _ in range(k)]
        ys = [rng.randint(-5, 10) for _ in range(k)]
        out.append({"x-vals": ", ".join(map(str, xs)), "y-vals": ", ".join(map(str, ys))})
    return out


if __name__ == "__main__":
    cli(sys.modules[__name__])
