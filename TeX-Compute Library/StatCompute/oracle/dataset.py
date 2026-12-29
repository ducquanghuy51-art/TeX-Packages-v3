"""Oracle của Dataset (faststat). Viết từ định nghĩa toán, không từ mã TeX (luật T11)."""
import math
import sys
from fractions import Fraction as Fr
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from oracle import Fail, cli  # noqa: E402

OBJECT = "Dataset"
COMMAND = "StatSolveDataset"
FIELDS = ["n", "values", "freqs", "relative", "cumulative", "mean", "median", "modes", "variance", "sample-variance", "sd", "cv",
          "quartiles", "deciles", "percentiles", "quantile", "trimmed-mean", "fences", "outliers", "count-at", "freq-at", "sum",
          "sum-squares", "sum-dev-squares", "min", "max", "range", "iqr", "mean-abs-dev", "geometric-mean", "harmonic-mean",
          "skewness", "kurtosis", "standard-error", "quartile-coefficient", "sample-sd", "sample-cv", "outlier-count", "median-abs-dev"]
LIMIT = 90
NO = "undefined"


def text(v):
    if isinstance(v, Fr):
        return str(v)
    return v if isinstance(v, str) else f"{v:.9g}"


def row(vs):
    return ", ".join(text(v) for v in vs)


def nums(s):
    return [Fr(x.strip()) for x in str(s).split(",") if x.strip()]


def middle(xs):
    m = len(xs)
    return (xs[(m - 1) // 2] + xs[m // 2]) / 2


def place(xs, p, how):
    """Phân vị mức p của dãy đã xếp."""
    n = len(xs)
    if how in ("inclusive", "exclusive"):
        at = (n - 1) * p + 1 if how == "inclusive" else min(max((n + 1) * p, 1), n)
        k = math.floor(at)
        return xs[k - 1] + ((at - k) * (xs[k] - xs[k - 1]) if at > k else 0)
    at = n * p
    k = math.ceil(at)
    return (xs[k - 1] + xs[k]) / 2 if at == k else xs[k - 1]


def quarters(xs, how):
    n = len(xs)
    if how in ("inclusive", "exclusive"):
        return [place(xs, Fr(i, 4), how) for i in (1, 2, 3)]
    half = n // 2
    return [middle(xs[:half]) if half else xs[0], middle(xs), middle(xs[n - half:]) if half else xs[0]]


def fences(xs, q, method, k):
    if method == "z-score":
        m = sum(xs) / Fr(len(xs))
        s = math.sqrt(sum((x - m) ** 2 for x in xs) / len(xs))
        k = float(k or 3)
        return float(m) - k * s, float(m) + k * s
    k = Fr(k or "1.5")
    return q[0] - k * (q[2] - q[0]), q[2] + k * (q[2] - q[0])


def derive(xs, op, a):
    n, s = len(xs), sorted(xs)
    if op == "linear":
        p, q = nums(a["linear"])
        return [p * x + q for x in xs]
    if op == "map":
        return [x * x + 1 for x in xs]
    if op == "center":
        return [x - sum(xs) / Fr(n) for x in xs]
    if op == "min-max":
        if s[0] == s[-1]:
            raise Fail("bad-input")
        return [(x - s[0]) / (s[-1] - s[0]) for x in xs]
    if op == "filter":
        found = [x for x in xs if x >= Fr(a["where"].split(">=")[1])]
        if not found:
            raise Fail("bad-input")
        return found
    if op == "slice":
        i, j = map(int, a["where"].split(".."))
        found = xs[i - 1:j]
        if not found:
            raise Fail("bad-input")
        return found
    if op == "trim":
        k = math.floor(n * Fr(a["trim"]))
        return s[k:n - k]
    if op == "trim-outliers":
        lo, hi = fences(s, quarters(s, ""), "", None)
        return [x for x in xs if lo <= x <= hi]
    if op == "append":
        return xs + nums(a["with"])
    if op == "round":
        r = Fr(a["round-to"])
        return [r * (1 if x >= 0 else -1) * math.floor(abs(x) / r + Fr(1, 2)) for x in xs]
    return list(xs)


def solve(data=None, weights=None, op=None, **a):
    """data và weights là dữ liệu gốc; op là phép toán làm trên mẫu đó."""
    xs = nums(data)
    ws = [int(w) for w in str(weights).split(",")] if weights else [1] * len(xs)
    if len(ws) != len(xs) or min(ws) < 0 or sum(ws) == 0:
        raise Fail("bad-input")
    if op:
        xs = derive(xs, op, a)
        ws = [1] * len(xs)
    rows = {}
    for x, w in zip(xs, ws):
        rows[x] = rows.get(x, 0) + w
    vals = sorted(rows)
    all_ = [x for x in vals for _ in range(rows[x])]
    n, how = len(all_), a.get("quantile-method", "")
    run = [sum(rows[y] for y in vals if y <= x) for x in vals]
    mean = sum(all_) / Fr(n)
    dev = sum((x - mean) ** 2 for x in all_)
    var, sd = dev / n, math.sqrt(dev / n)
    q = quarters(all_, how)
    lo, hi = fences(all_, q, a.get("outlier-method", ""), a.get("outlier-threshold"))
    # Giá trị có tần số 0 không có trong mẫu. So lỏng ở mép vì ngưỡng z là số gần đúng.
    slack = Fr(1, 10**10) if a.get("outlier-method") == "z-score" else 0
    odd = [x for x in vals if rows[x] and (x < lo - slack or x > hi + slack)]
    top = max(rows.values())
    modes = [x for x in vals if rows[x] == top]
    svar = dev / (n - 1) if n > 1 else None
    at = Fr(a["at"]) if a.get("at") else None
    plus = all_[0] > 0
    out = {
        "n": n, "values": row(vals), "freqs": row(Fr(rows[x]) for x in vals), "relative": row(Fr(rows[x], n) for x in vals),
        "cumulative": row(Fr(r) for r in run), "mean": mean, "median": q[1], "modes": NO if len(modes) == len(vals) > 1 else row(modes),
        "variance": var, "sample-variance": NO if svar is None else svar, "sd": sd, "cv": sd / abs(mean) if mean else NO,
        "quartiles": row(q), "deciles": row(place(all_, Fr(i, 10), how) for i in range(1, 10)),
        "percentiles": row(place(all_, Fr(i, 100), how) for i in range(1, 100)),
        "quantile": place(all_, at, how) if at is not None and 0 < at < 1 else NO, "trimmed-mean": mean if op == "trim" else NO,
        "fences": row([lo, hi]), "outliers": row(odd), "count-at": NO if at is None else Fr(sum(x <= at for x in all_)),
        "freq-at": NO if at is None else Fr(rows.get(at, 0)), "sum": sum(all_), "sum-squares": sum(x * x for x in all_), "sum-dev-squares": dev,
        "min": all_[0], "max": all_[-1], "range": all_[-1] - all_[0], "iqr": q[2] - q[0], "mean-abs-dev": sum(abs(x - mean) for x in all_) / n,
        "geometric-mean": math.exp(sum(math.log(x) for x in all_) / n) if plus else NO, "harmonic-mean": n / sum(1 / x for x in all_) if plus else NO,
        "skewness": float(sum((x - mean) ** 3 for x in all_) / n) / sd**3 if dev else NO,
        "kurtosis": sum((x - mean) ** 4 for x in all_) / n / var**2 if dev else NO, "standard-error": NO if svar is None else math.sqrt(svar / n),
        "quartile-coefficient": (q[2] - q[0]) / (q[2] + q[0]) if q[2] + q[0] else NO, "sample-sd": NO if svar is None else math.sqrt(svar),
        "sample-cv": NO if svar is None or not mean else math.sqrt(svar) / abs(mean), "outlier-count": Fr(sum(rows[x] for x in odd)),
        "median-abs-dev": middle(sorted(abs(x - q[1]) for x in all_)),
    }
    return {k: text(Fr(v) if isinstance(v, int) else v) for k, v in out.items()}


def keys(inputs):
    if inputs.get("op"):
        rest = {k: v for k, v in inputs.items() if k not in ("data", "weights")}
        rest = {"dataset": "src", **rest, **({"expr": "x^2 + 1"} if inputs["op"] == "map" else {})}
    else:
        rest = inputs
    return ", ".join(f"{k} = {{{v}}}" for k, v in rest.items())


def setup(cid, inputs):
    if not inputs.get("op"):
        return []
    return [f"\\StatSolveDataset{{id = src, data = {{{inputs['data']}}}}}"]


EDGE = [
    {"data": "1, 2, 3, 4, 5"},
    {"data": "7"},
    {"data": "1, 2, 2, 3, 100"},
    {"data": "2, 2, 3, 3"},
    {"data": "2, 4, 6, 8, 10", "weights": "1, 2, 4, 2, 1", "at": "6"},
    {"data": "1, 2, 3", "weights": "1, 2"},
    {"data": "5, 1.5", "weights": "0, 3"},
    {"data": "1/2, 1/3, 5/4, 1/2"},
    {"data": "-3, -1, 1, 3", "quantile-method": "inclusive"},
    {"data": "12, 15, 15, 18, 20, 20, 22, 24, 25, 28, 30, 95", "outlier-method": "z-score", "outlier-threshold": "2"},
    {"data": "4, 9, 1, 7", "op": "sort"},
    {"data": "4, 4, 4", "op": "min-max"},
]

EXAMPLES = [
    ({"data": "4, 6, 6, 8, 11"}, {"n": "5", "mean": "7", "median": "6", "modes": "6", "variance": "28/5", "sample-variance": "7", "quartiles": "5, 6, 19/2", "range": "7", "iqr": "9/2", "sum-squares": "273"}),
]


def some(rng):
    vals = [rng.randint(-10, 20) for _ in range(rng.randint(3, 9))]
    ca = {"data": ", ".join(str(v) for v in vals)}
    pick = rng.random()
    if pick < 0.3:
        ca["weights"] = ", ".join(str(rng.randint(0, 4)) for _ in vals)
    elif pick < 0.7:
        op = rng.choice(["linear", "map", "center", "min-max", "filter", "slice", "trim", "trim-outliers", "append", "round"])
        ca["op"] = op
        ca |= {"linear": {"linear": "3, -2"}, "filter": {"where": "x >= 2"}, "slice": {"where": "2..3"}, "trim": {"trim": "0.2"},
               "append": {"with": "5, 1/2"}, "round": {"round-to": "3"}}.get(op, {})
    if rng.random() < 0.4:
        ca["quantile-method"] = rng.choice(["inclusive", "exclusive", "school"])
    if rng.random() < 0.4:
        ca["at"] = rng.choice(["1/3", "0.25", "3", "0.9"])
    return ca


def cases(rng, count):
    out = list(EDGE)
    while len(out) < min(count, LIMIT):
        out.append(some(rng))
    return out


if __name__ == "__main__":
    cli(sys.modules[__name__])
