"""Oracle của Urn (fastprob). Viết từ định nghĩa toán, không từ mã TeX (luật T11)."""
import itertools
import math
import re
import sys
from fractions import Fraction as Fr
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _chung import bad, holds, keys, make_cases, pairs, text, whole  # noqa: E402,F401
from oracle import cli  # noqa: E402

OBJECT = "Urn"
COMMAND = "ProbSolveUrn"
FIELDS = ["n-a", "n-omega", "prob", "complement-count", "complement-prob"]


def solve(items, draws, event, replace="false", ordered="false"):
    got = pairs(items)
    size = [whole(v, 1, 100000) for _, v in got]
    names = [n for n, _ in got]
    bad(len(names) > 8 or len(set(names)) < len(names))
    known = {*names, "all-same", "all-different", "and", "or", "not"}
    bad(any(w not in known for w in re.findall(r"[^\W\d][\w-]*", event)))
    k = whole(draws, 0, 100 if replace == "true" else sum(size))
    good = 0
    for c in itertools.product(range(k + 1), repeat=len(names)):
        if sum(c) != k or (replace != "true" and any(x > s for x, s in zip(c, size))):
            continue
        env = {**dict(zip(names, c)), "all-same": int(max(c) == k), "all-different": int(max(c) <= 1)}
        if holds(event, env):
            if replace == "true":
                ways, left = 1, k
                for x, s in zip(c, size):
                    ways *= math.comb(left, x) * s ** x
                    left -= x
            else:
                ways = math.prod(math.comb(s, x) for x, s in zip(c, size))
            good += ways
    n = sum(size) ** k if replace == "true" else math.comb(sum(size), k)
    if replace != "true" and ordered == "true":
        good, n = good * math.factorial(k), n * math.factorial(k)
    return {"n-a": str(good), "n-omega": str(n), "prob": text(Fr(good, n)), "complement-count": str(n - good), "complement-prob": text(1 - Fr(good, n))}


EDGE = [
    {"items": "red: 5, blue: 4", "draws": "3", "event": "red = 2"},
    {"items": "red: 5, blue: 4", "draws": "3", "event": "red >= 1 and blue >= 1"},
    {"items": "red: 5, blue: 4, green: 3", "draws": "3", "event": "all-same"},
    {"items": "red: 5, blue: 4, green: 3", "draws": "3", "event": "all-different", "ordered": "true"},
    {"items": "red: 5, blue: 4", "draws": "4", "event": "red > blue", "replace": "true"},
    {"items": "red: 2, blue: 1", "draws": "4", "event": "red = 2"},
    {"items": "red: 2, blue: 1", "draws": "2", "event": "green = 2"},
    {"items": "red: 0, blue: 1", "draws": "1", "event": "red = 1"},
    {"items": "red, blue: 1", "draws": "1", "event": "red = 1"},
    {"items": "red: 3, blue: 2", "draws": "2", "event": "not (red = 1 or blue = 2)"},
]
EXAMPLES = [
    ({"items": "red: 5, blue: 4", "draws": "3", "event": "red = 2"}, {"n-a": "40", "n-omega": "84", "prob": "10/21", "complement-count": "44", "complement-prob": "11/21"}),
]


def some(rng):
    names = ["red", "blue", "green", "white"][: rng.randint(1, 4)]
    size = [rng.randint(1, 6) for _ in names]
    a, b = rng.choice(names), rng.choice(names)
    out = {"items": ", ".join(f"{n}: {s}" for n, s in zip(names, size)), "draws": str(rng.randint(0, min(6, sum(size))))}
    out["event"] = rng.choice([f"{a} {rng.choice(['=', '>=', '<=', '!='])} {rng.randint(0, 3)}", f"{a} >= {b}", f"{a} + {b} = 2", f"{a} = 1 or not {b} > 1", "all-same", "all-different"])
    if rng.random() < .3:
        out["replace"] = "true"
    if rng.random() < .3:
        out["ordered"] = "true"
    return out


cases = make_cases(EDGE, some, 150)


if __name__ == "__main__":
    cli(sys.modules[__name__])
