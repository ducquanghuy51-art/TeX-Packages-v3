"""Oracle của Grouped (faststat). Viết từ định nghĩa toán, không từ mã TeX (luật T11)."""
import math
import sys
from fractions import Fraction as Fr
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from oracle import Fail, cli  # noqa: E402

OBJECT = "Grouped"
COMMAND = "StatSolveGrouped"
FIELDS = ["n", "lowers", "uppers", "midpoints", "widths", "freqs", "relative", "cumulative", "densities", "percents", "mean", "median",
          "mode", "modal-class", "variance", "sd", "quartiles", "deciles", "percentiles", "quantile", "quartile-class", "range", "iqr", "cv",
          "sample-variance", "sample-sd", "is-contiguous", "is-equal-width", "min", "max"]
LIMIT = 80
NO = "undefined"


def text(v):
    if isinstance(v, (Fr, int)):
        return str(Fr(v))
    return v if isinstance(v, str) else f"{v:.9g}"


def row(vs):
    return ", ".join(text(v) for v in vs)


def nums(s):
    return [Fr(x.strip()) for x in str(s).split(",") if x.strip()]


def classes(ends, a):
    """Các nhóm [thấp, cao) và tần số, theo cách nhập."""
    if "midpoints" in a:
        mid = nums(a["midpoints"])
        lo = [mid[0] - (mid[1] - mid[0]) / 2]
        for m in mid:
            lo.append(2 * m - lo[-1])
        return lo[:-1], lo[1:], nums(a["freqs"])
    if "start" in a and "data" not in a:
        fs = nums(a["freqs"])
        s, w = Fr(a["start"]), Fr(a["width"])
        return [s + w * i for i in range(len(fs))], [s + w * (i + 1) for i in range(len(fs))], fs
    if "data" in a:
        xs = nums(a["data"])
        if "count" in a:
            k = int(a["count"])
            w = (max(xs) - min(xs)) / k
            if not w:
                raise Fail("bad-input")
            lo = [min(xs) + w * i for i in range(k)]
        else:
            s, w = Fr(a["start"]), Fr(a["width"])
            k = max(1, math.floor((max(xs) - s) / w) + 1)
            lo = [s + w * i for i in range(k)]
        up = [x + w for x in lo]
        if min(xs) < lo[0]:
            raise Fail("bad-input")
        last = "count" in a
        return lo, up, [Fr(sum(p <= x < q or (last and i == k - 1 and x == q) for x in xs)) for i, (p, q) in enumerate(zip(lo, up))]
    ends = nums(ends)
    lo, up = ends[:-1], ends[1:]
    if any(p >= q for p, q in zip(lo, up)):
        raise Fail("bad-input")
    if "cumulative-freqs" in a:
        cs = nums(a["cumulative-freqs"])
        fs = [c - p for c, p in zip(cs, [0, *cs])]
    elif "densities" in a:
        fs = [d * (q - p) for d, p, q in zip(nums(a["densities"]), lo, up)]
    else:
        fs = nums(a["freqs"])
    if len(fs) != len(lo):
        raise Fail("bad-input")
    return lo, up, fs


def solve(ends="", **a):
    lo, up, fs = classes(ends, a)
    if min(fs) < 0 or sum(fs) == 0:
        raise Fail("bad-input")
    n, k = sum(fs), len(fs)
    wd = [q - p for p, q in zip(lo, up)]
    mid = [(p + q) / 2 for p, q in zip(lo, up)]
    run = [sum(fs[:i + 1]) for i in range(k)]
    den = [f / w for f, w in zip(fs, wd)]
    last = "count" in a

    def named(i):
        return f"[{text(lo[i])},{text(up[i])}" + ("]" if last and i == k - 1 else ")")

    def level(p):
        i = next(i for i in range(k) if run[i] >= n * p and fs[i] > 0)
        return lo[i] + (n * p - run[i] + fs[i]) / fs[i] * wd[i], i

    mean = sum(f * m for f, m in zip(fs, mid)) / n
    dev = sum(f * (m - mean) ** 2 for f, m in zip(fs, mid))
    q = [level(Fr(i, 4)) for i in (1, 2, 3)]
    j = den.index(max(den))
    d1, d2 = den[j] - (den[j - 1] if j else 0), den[j] - (den[j + 1] if j + 1 < k else 0)
    whole = n > 1 and n.denominator == 1
    at = Fr(a["at"]) if a.get("at") else None
    sd = math.sqrt(dev / n)
    out = {
        "n": n, "lowers": row(lo), "uppers": row(up), "midpoints": row(mid), "widths": row(wd), "freqs": row(fs), "relative": row(f / n for f in fs),
        "cumulative": row(run), "densities": row(den), "percents": row(100 * f / n for f in fs), "mean": mean, "median": q[1][0],
        "mode": lo[j] + d1 / (d1 + d2) * wd[j], "modal-class": named(j), "variance": dev / n, "sd": sd, "quartiles": row(v for v, _ in q),
        "deciles": row(level(Fr(i, 10))[0] for i in range(1, 10)), "percentiles": row(level(Fr(i, 100))[0] for i in range(1, 100)),
        "quantile": level(at)[0] if at else NO, "quartile-class": ", ".join(named(i) for _, i in q), "range": up[-1] - lo[0], "iqr": q[2][0] - q[0][0],
        "cv": sd / abs(mean) if mean else NO, "sample-variance": dev / (n - 1) if whole else NO, "sample-sd": math.sqrt(dev / (n - 1)) if whole else NO,
        "is-contiguous": "true", "is-equal-width": "true" if len(set(wd)) == 1 else "false", "min": lo[0], "max": up[-1],
    }
    return {key: text(v) for key, v in out.items()}


def keys(inputs):
    rest = {k: v for k, v in inputs.items() if k not in ("ends", "data")}
    if "data" in inputs:
        rest["dataset"] = "src"
    if "ends" in inputs:
        e = [x.strip() for x in inputs["ends"].split(",")]
        rest["bins"] = ", ".join(f"[{p},{q})" for p, q in zip(e, e[1:]))
    return ", ".join(f"{k} = {{{v}}}" for k, v in rest.items())


def setup(cid, inputs):
    return [f"\\StatSolveDataset{{id = src, data = {{{inputs['data']}}}}}"] if "data" in inputs else []


EDGE = [
    {"ends": "0, 10, 20, 30", "freqs": "5, 8, 7"},
    {"ends": "0, 10, 20, 35, 50, 80", "freqs": "6, 14, 18, 9, 3"},
    {"ends": "0, 10, 5", "freqs": "2, 3"},
    {"ends": "0, 10, 20", "freqs": "2"},
    {"ends": "0, 10, 20", "freqs": "0, 0"},
    {"ends": "0, 5, 10, 15", "freqs": "0, 4, 0"},
    {"ends": "1.5, 2.5, 3.5", "freqs": "3, 1", "at": "0.9"},
    {"midpoints": "5, 15, 25", "freqs": "2, 6, 1"},
    {"start": "10", "width": "5", "freqs": "3, 9, 4, 2"},
    {"data": "3, 7, 8, 12, 14, 15, 21, 22, 29", "start": "0", "width": "10"},
    {"data": "3, 7, 8, 12, 14, 15, 21, 22, 30", "count": "3"},
]

EXAMPLES = [
    ({"ends": "0, 10, 20, 30", "freqs": "5, 8, 7"}, {"n": "20", "mean": "16", "median": "65/4", "mode": "35/2", "modal-class": "[10,20)", "variance": "59", "cumulative": "5, 13, 20"}),
]


def some(rng):
    k = rng.randint(2, 6)
    e = [rng.randint(-10, 10)]
    for _ in range(k):
        e.append(e[-1] + rng.randint(1, 8))
    fs = [rng.randint(0, 9) for _ in range(k)]
    ca = {"ends": ", ".join(map(str, e))}
    pick = rng.random()
    if pick < 0.2:
        ca["cumulative-freqs"] = ", ".join(str(sum(fs[:i + 1])) for i in range(k))
    elif pick < 0.35:
        ca["densities"] = ", ".join(map(str, fs))
    elif pick < 0.55:
        ca = {"data": ", ".join(str(rng.randint(0, 40)) for _ in range(rng.randint(4, 12))), "start": "0", "width": str(rng.choice([4, 5, 8]))}
    else:
        ca["freqs"] = ", ".join(map(str, fs))
    if rng.random() < 0.4:
        ca["at"] = rng.choice(["0.15", "2/3"])
    return ca


def cases(rng, count):
    out = list(EDGE)
    while len(out) < min(count, LIMIT):
        out.append(some(rng))
    return out


if __name__ == "__main__":
    cli(sys.modules[__name__])
