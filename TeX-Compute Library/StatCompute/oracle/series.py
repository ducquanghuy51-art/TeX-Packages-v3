"""Oracle của Series (faststat). Viết từ định nghĩa toán, không từ mã TeX (luật T11)."""
import sys
from fractions import Fraction as Fr
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from oracle import Fail, cli  # noqa: E402

OBJECT = "Series"
COMMAND = "StatSolveSeries"
FIELDS = ["values", "labels", "growth", "growth-rate", "mean", "total", "average-growth-rate"]
LIMIT = 80
NO = "undefined"


def text(v):
    if isinstance(v, (Fr, int)):
        return str(Fr(v))
    return v if isinstance(v, str) else f"{v:.9g}"


def row(vs):
    return ", ".join(text(v) for v in vs)


def solve(columns, labels, op=None, **a):
    t = [[Fr(c.strip()) for c in line.split(",")] for line in columns.split(";")]
    names = [x.strip() for x in labels.split(",")]
    if any(len(r) != len(names) for r in t):
        raise Fail("bad-input")
    if op == "pick":
        i = int(a["with"])
        if i > len(t):
            raise Fail("bad-input")
        t = [t[i - 1]]
    if op == "slice":
        keep = [names.index(x.strip()) for x in a["with"].split(",")]
        t, names = [[r[i] for i in keep] for r in t], [names[i] for i in keep]

    def rows(f):
        return "; ".join(row(f(r)) for r in t)

    k = len(names)
    return {
        "values": rows(lambda r: r), "labels": ", ".join(names), "growth": rows(lambda r: [q - p for p, q in zip(r, r[1:])]),
        "growth-rate": rows(lambda r: [(q - p) / p if p else NO for p, q in zip(r, r[1:])]), "mean": rows(lambda r: [sum(r) / k]),
        "total": rows(lambda r: [sum(r)]),
        "average-growth-rate": rows(lambda r: [float(r[-1] / r[0]) ** (1 / (k - 1)) - 1 if k > 1 and r[0] > 0 and r[-1] > 0 else NO]),
    }


def keys(inputs):
    if inputs.get("op"):
        return f"series = src, op = {inputs['op']}, with = {{{inputs['with']}}}"
    return ", ".join(f"{k} = {{{v}}}" for k, v in inputs.items())


def setup(cid, inputs):
    if not inputs.get("op"):
        return []
    return [f"\\StatSolveSeries{{id = src, columns = {{{inputs['columns']}}}, labels = {{{inputs['labels']}}}}}"]


EDGE = [
    {"columns": "3, 5, 8", "labels": "2021, 2022, 2023"},
    {"columns": "3, 5, 8; 4, 0, 6", "labels": "2021, 2022, 2023"},
    {"columns": "3, 5", "labels": "A, B, C"},
    {"columns": "7", "labels": "A"},
    {"columns": "3, 5, 8; 4, 0, 6", "labels": "A, B, C", "op": "pick", "with": "2"},
    {"columns": "3, 5, 8; 4, 0, 6", "labels": "A, B, C", "op": "pick", "with": "3"},
    {"columns": "3, 5, 8; 4, 0, 6", "labels": "A, B, C", "op": "slice", "with": "C, A"},
]

EXAMPLES = [
    ({"columns": "3, 5, 8", "labels": "2021, 2022, 2023"}, {"total": "16", "mean": "16/3", "growth": "2, 3", "growth-rate": "2/3, 3/5"}),
]


def some(rng):
    r, c = rng.randint(1, 3), rng.randint(2, 6)
    return {"columns": "; ".join(", ".join(str(rng.randint(-3, 20)) for _ in range(c)) for _ in range(r)), "labels": ", ".join(str(2015 + i) for i in range(c))}


def cases(rng, count):
    out = list(EDGE)
    while len(out) < min(count, LIMIT):
        out.append(some(rng))
    return out


if __name__ == "__main__":
    cli(sys.modules[__name__])
