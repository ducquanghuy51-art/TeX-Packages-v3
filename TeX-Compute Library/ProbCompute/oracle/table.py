"""Oracle của Table (fastprob). Viết từ định nghĩa toán, không từ mã TeX (luật T11)."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _chung import NO, bad, keys, make_cases, num, parts, row, share, text  # noqa: E402,F401
from oracle import cli  # noqa: E402

OBJECT = "Table"
COMMAND = "ProbSolveTable"
FIELDS = ["nrows", "ncols", "total", "independent", "row-sums", "col-sums", "cells", "branch-names", "branch-probs", "joint-probs", "cond-probs"]


def solve(counts=None, probabilities=None, first="row", **a):
    t = [[num(c) for c in parts(line)] for line in parts(counts or probabilities, ";")]
    bad(len({len(r) for r in t}) != 1 or min(min(r) for r in t) < 0)
    n, m = len(t), len(t[0])
    names = [parts(a[k]) if k in a else [f"{x}{i + 1}" for i in range(c)] for k, x, c in (("row-labels", "A", n), ("col-labels", "B", m))]
    bad(len(names[0]) != n or len(names[1]) != m)
    rows, cols = [sum(r) for r in t], [sum(c) for c in zip(*t)]
    total = sum(rows)
    bad(not total or (probabilities is not None and total != 1))
    side = cols if first == "col" else rows
    cond = [(t[i][j] / d if (d := side[j if first == "col" else i]) else NO) for i in range(n) for j in range(m)]
    out = {
        "nrows": n, "ncols": m, "total": total, "row-sums": row(rows), "col-sums": row(cols), "cells": row(x for r in t for x in r),
        "independent": all(t[i][j] * total == rows[i] * cols[j] for i in range(n) for j in range(m)),
        "branch-names": ", ".join(names[first == "col"]), "branch-probs": row(x / total for x in side),
        "joint-probs": row(x / total for r in t for x in r), "cond-probs": row(cond),
    }
    return {k: text(v) for k, v in out.items()}


EDGE = [
    {"counts": "10, 20; 30, 40"},
    {"counts": "10, 20; 30, 40", "row-labels": "Nam, Nu", "col-labels": "Dat, Hong", "first": "col"},
    {"counts": "1, 2; 2, 4"},
    {"probabilities": "1/4, 1/4; 1/4, 1/4"},
    {"probabilities": "0.1, 0.2; 0.3, 0.4", "first": "col"},
    {"probabilities": "1/4, 1/4; 1/4, 1/2"},
    {"counts": "0, 0; 3, 4"},
    {"counts": "0, 0"},
    {"counts": "1, 2; 3"},
    {"counts": "1, -2"},
    {"counts": "1, 2", "row-labels": "A, B"},
]
EXAMPLES = [
    ({"counts": "10, 20; 30, 40"}, {"nrows": "2", "ncols": "2", "total": "100", "independent": "false", "row-sums": "30, 70", "col-sums": "40, 60", "cells": "10, 20, 30, 40", "branch-names": "A1, A2", "branch-probs": "3/10, 7/10", "joint-probs": "1/10, 1/5, 3/10, 2/5", "cond-probs": "1/3, 2/3, 3/7, 4/7"}),
    ({"counts": "1, 2; 3"}, "bad-input"),
]


def some(rng):
    n, m = rng.randint(1, 4), rng.randint(1, 4)
    side = {"first": rng.choice(["row", "col"])}
    if rng.random() < .4:
        p = share(rng, n * m)
        return {"probabilities": "; ".join(row(p[i * m: i * m + m]) for i in range(n)), **side}
    return {"counts": "; ".join(row(rng.randint(1, 12) for _ in range(m)) for _ in range(n)), **side}


cases = make_cases(EDGE, some, 100)


if __name__ == "__main__":
    cli(sys.modules[__name__])
