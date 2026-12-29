"""Oracle của SampleSpace (fastprob). Viết từ định nghĩa toán, không từ mã TeX (luật T11)."""
import re
import sys
from fractions import Fraction as Fr
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _chung import NO, bad, holds, keys, make_cases, parts, text  # noqa: E402,F401
from oracle import cli  # noqa: E402

OBJECT = "SampleSpace"
COMMAND = "ProbSolveSampleSpace"
FIELDS = ["n-a", "n-omega", "prob", "elements"]


def value(x):
    return Fr(x) if re.fullmatch(r"-?\d+(\.\d+)?", x) else x


def solve(event=None, **a):
    r, c = parts(a["row-labels"]), parts(a["col-labels"])
    bad(len(r) > 20 or len(c) > 20)
    words = [n for n, v in (("x", r), ("y", c)) if any(isinstance(value(z), str) for z in v)]
    hit = []
    for x in r:
        for y in c:
            env = {n: v if n in words else value(v) for n, v in (("x", x), ("y", y))}
            if event is None or holds(event, env):
                hit.append(f"({x}, {y})")
    n = len(r) * len(c)
    out = {"n-omega": n, "elements": ", ".join(hit), "n-a": NO, "prob": NO}
    if event is not None:
        out.update({"n-a": len(hit), "prob": Fr(len(hit), n)})
    return {k: text(v) for k, v in out.items()}


DIE = "1, 2, 3, 4, 5, 6"
EDGE = [
    {"row-labels": DIE, "col-labels": DIE, "event": "x + y >= 10"},
    {"row-labels": DIE, "col-labels": DIE, "event": "x = y"},
    {"row-labels": DIE, "col-labels": DIE, "event": "mod(x + y, 3) = 0 and x < y"},
    {"row-labels": DIE, "col-labels": DIE, "event": "abs(x - y) <= 1 or max(x, y) = 6"},
    {"row-labels": "H, T", "col-labels": "H, T", "event": "x = H or y = H"},
    {"row-labels": "H, T", "col-labels": "1, 2, 3", "event": "x = H and y >= 2"},
    {"row-labels": "1, 2", "col-labels": "1, 2"},
    {"row-labels": "1, 2", "col-labels": "1, 2", "event": "x +"},
]
EDGE.pop()
EXAMPLES = [({"row-labels": "1, 2", "col-labels": "1, 2", "event": "x < y"}, {"n-omega": "4", "elements": "(1, 2)", "n-a": "1", "prob": "1/4"})]


def some(rng):
    r, c = (", ".join(str(i) for i in range(1, rng.randint(1, 6) + 1)) for _ in range(2))
    return {"row-labels": r, "col-labels": c, "event": rng.choice([f"x + y {rng.choice(['=', '<', '>=', '!='])} {rng.randint(1, 9)}", f"{rng.randint(1, 3)} <= x < 5", "x*y > 4 and not x = y", "min(x, y) = 2", "x^2 >= y + 1"])}


cases = make_cases(EDGE, some, 60)


if __name__ == "__main__":
    cli(sys.modules[__name__])
