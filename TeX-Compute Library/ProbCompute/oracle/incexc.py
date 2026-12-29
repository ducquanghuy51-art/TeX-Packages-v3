"""Oracle của IncExc (fastprob). Viết từ định nghĩa toán, không từ mã TeX (luật T11)."""
import itertools
import sys
from fractions import Fraction as Fr
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _chung import NO, bad, keys, make_cases, pairs, parts, row, text, whole  # noqa: E402,F401
from oracle import cli  # noqa: E402

OBJECT = "IncExc"
COMMAND = "ProbSolveIncExc"
FIELDS = ["universe", "union", "neither", "prob-union", "prob-neither", "at-least", "exactly", "exactly-zero"]


def solve(counts, universe=None):
    got = pairs(counts)
    names = list(dict.fromkeys(k for k, _ in got if "&" not in k))
    n = len(names)
    bad(not 2 <= n <= 6)
    both = {}
    for k, v in got:
        s = frozenset(parts(k, "&"))
        bad(not s <= set(names))
        both[s] = whole(v, 0, 10 ** 8)
    subs = [frozenset(c) for k in range(1, n + 1) for c in itertools.combinations(names, k)]
    bad(any(s not in both for s in subs))
    only = {s: sum((-1) ** (len(t) - len(s)) * both[t] for t in subs if s <= t) for s in subs}
    bad(min(only.values()) < 0)
    union = sum(only.values())
    level = [sum(v for s, v in only.items() if len(s) == k) for k in range(1, n + 1)]
    out = {"union": union, "exactly": row(level), "at-least": row(sum(level[k:]) for k in range(n))}
    out.update(dict.fromkeys(["universe", "neither", "exactly-zero", "prob-union", "prob-neither"], NO))
    if universe is not None:
        u = whole(universe, max(1, union), 10 ** 8)
        out.update({"universe": u, "neither": u - union, "exactly-zero": u - union, "prob-union": Fr(union, u), "prob-neither": 1 - Fr(union, u)})
    return {k: text(v) for k, v in out.items()}


EDGE = [
    {"counts": "A: 40, B: 30, A&B: 12", "universe": "100"},
    {"counts": "A: 40, B: 30, A&B: 12"},
    {"counts": "A: 40, B: 30", "universe": "100"},
    {"counts": "A: 4, B: 3, A&B: 5"},
    {"counts": "A: 4, B: 3, A&B: 1", "universe": "5"},
    {"counts": "A: 40, A&C: 3"},
    {"counts": "Toan: 20, Van: 15, Anh: 12, Toan&Van: 7, Van&Anh: 5, Toan&Anh: 6, Toan&Van&Anh: 3", "universe": "45"},
]
EXAMPLES = [
    ({"counts": "A: 40, B: 30, A&B: 12", "universe": "100"}, {"union": "58", "exactly": "46, 12", "at-least": "58, 12", "universe": "100", "neither": "42", "exactly-zero": "42", "prob-union": "29/50", "prob-neither": "21/50"}),
    ({"counts": "A: 4, B: 3, A&B: 5"}, "bad-input"),
]


def some(rng):
    names = "ABCDEF"[: rng.randint(2, 4)]
    subs = [c for k in range(1, len(names) + 1) for c in itertools.combinations(names, k)]
    only = {s: rng.randint(0, 9) for s in subs}
    both = {s: sum(v for t, v in only.items() if set(s) <= set(t)) for s in subs}
    out = {"counts": ", ".join(f"{'&'.join(s)}: {v}" for s, v in both.items())}
    if rng.random() < .7:
        out["universe"] = str(max(1, sum(only.values())) + rng.randint(0, 20))
    return out


cases = make_cases(EDGE, some, 100)


if __name__ == "__main__":
    cli(sys.modules[__name__])
