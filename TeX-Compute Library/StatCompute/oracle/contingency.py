"""Oracle của Contingency (faststat). Viết từ định nghĩa toán, không từ mã TeX (luật T11)."""
import math
import sys
from fractions import Fraction as Fr
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from oracle import Fail, cli  # noqa: E402

OBJECT = "Contingency"
COMMAND = "StatSolveContingency"
FIELDS = ["total", "cells", "row-totals", "col-totals", "expected", "row-profile", "col-profile", "slice", "chi-square", "cramers-v", "cell-probs"]
LIMIT = 100
NO = "undefined"


def text(v):
    if isinstance(v, (Fr, int)):
        return str(Fr(v))
    return v if isinstance(v, str) else f"{v:.9g}"


def row(vs):
    return ", ".join(text(v) for v in vs)


def part(a, b):
    return a / b if b else NO


def solve(counts, **a):
    t = [[Fr(c.strip()) for c in line.split(",")] for line in counts.split(";")]
    if len({len(r) for r in t}) != 1 or min(min(r) for r in t) < 0:
        raise Fail("bad-input")
    rows, cols = [sum(r) for r in t], [sum(c) for c in zip(*t)]
    n = sum(rows)
    if not n:
        raise Fail("bad-input")
    want = [[r * c / n for c in cols] for r in rows]
    test = min(len(rows), len(cols)) > 1 and all(rows) and all(cols)
    chi = sum((x - e) ** 2 / e for r, s in zip(t, want) for x, e in zip(r, s)) if test else NO
    given, cut = a.get("given"), NO
    if given:
        names = [x.strip() for x in a["row-labels"].split(",")]
        if len(names) != len(rows) or given not in names:
            raise Fail("bad-input")
        i = names.index(given)
        cut = row(part(x, rows[i]) for x in t[i])

    def table(f):
        return "; ".join(row(f(i, j) for j in range(len(cols))) for i in range(len(rows)))

    out = {
        "total": n, "cells": table(lambda i, j: t[i][j]), "row-totals": row(rows), "col-totals": row(cols), "expected": table(lambda i, j: want[i][j]),
        "row-profile": table(lambda i, j: part(t[i][j], rows[i])), "col-profile": table(lambda i, j: part(t[i][j], cols[j])), "slice": cut,
        "chi-square": chi, "cramers-v": math.sqrt(chi / n / (min(len(rows), len(cols)) - 1)) if test else NO, "cell-probs": table(lambda i, j: t[i][j] / n),
    }
    return {k: text(v) for k, v in out.items()}


def keys(inputs):
    return ", ".join(f"{k} = {{{v}}}" for k, v in inputs.items())


EDGE = [
    {"counts": "10, 20; 30, 40"},
    {"counts": "10, 20; 30, 40", "row-labels": "Nam, Nu", "given": "Nu"},
    {"counts": "10, 20; 30, 40", "row-labels": "Nam, Nu", "given": "Khac"},
    {"counts": "5"},
    {"counts": "0, 0; 3, 4"},
    {"counts": "1, 2; 3"},
    {"counts": "0, 0"},
]

EXAMPLES = [
    ({"counts": "10, 20; 30, 40"}, {"total": "100", "row-totals": "30, 70", "col-totals": "40, 60", "expected": "12, 18; 28, 42", "chi-square": "50/63"}),
]


def some(rng):
    r, c = rng.randint(1, 4), rng.randint(1, 4)
    return {"counts": "; ".join(", ".join(str(rng.randint(0, 12)) for _ in range(c)) for _ in range(r))}


def cases(rng, count):
    out = list(EDGE)
    while len(out) < min(count, LIMIT):
        out.append(some(rng))
    return out


if __name__ == "__main__":
    cli(sys.modules[__name__])
