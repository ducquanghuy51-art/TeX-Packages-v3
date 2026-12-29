"""Oracle của Karnaugh (fastset). Viết từ định nghĩa toán (luật T11)."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from _chung import bad, keys, make_cases, number, split  # noqa: E402
from _menh_de import cover, holds, names_of, read, rows, true  # noqa: E402
from oracle import cli  # noqa: E402

OBJECT = "Karnaugh"
COMMAND = "SetSolveKarnaugh"
FIELDS = ["simplified", "implicants", "literal-count", "minterms", "maxterms", "groups", "product-of-sums", "steps"]


def solve(minterms=None, expr=None, vars=None):
    names = split(vars) if vars else None
    if expr is not None:
        tree = read(expr, True)
        used = names_of(tree)
        names = names or sorted(used)
        bad(any(x not in names for x in used) or not 1 <= len(names) <= 4)
        ms = [m for m, at in enumerate(rows(names)) if true(tree, at)]
    else:
        ms = [number(x) for x in split(minterms)] if minterms.strip() else []
        bad(any(m != int(m) or not 0 <= m < 16 for m in ms))
        ms = sorted({int(m) for m in ms})
        most = max(ms, default=0)
        names = names or list("abcd"[:2 if most < 4 else 3 if most < 8 else 4])
    n = len(names)
    bad(not (1 if expr else 2) <= n <= 4 or any(m >> n for m in ms) or len(set(names)) < n)
    off = [m for m in range(1 << n) if m not in ms]
    chosen = cover(ms, n)
    term = lambda p: "".join(x + "'" * (c == "0") for x, c in zip(names, p) if c != "-") or "1"  # noqa: E731
    factor = lambda p: " + ".join(x + "'" * (c == "1") for x, c in zip(names, p) if c != "-") or "0"  # noqa: E731
    sums = [factor(p) for p in cover(off, n)]
    show = lambda p: "{" + ", ".join(map(str, holds(p, n))) + "}"  # noqa: E731
    return {
        "simplified": " + ".join(map(term, chosen)) or "0", "implicants": ", ".join(map(term, chosen)) or "none",
        "literal-count": str(sum(n - p.count("-") for p in chosen)), "minterms": ", ".join(map(str, ms)) or "none",
        "maxterms": ", ".join(map(str, off)) or "none", "groups": ", ".join(map(show, chosen)) or "none",
        "product-of-sums": "1" if not sums else sums[0] if len(sums) == 1 else "".join(f"({s})" if "+" in s else s for s in sums),
        "steps": ", ".join(f"{show(p)}: {term(p)}" for p in chosen) or "none"}


EDGE = [
    {"minterms": "0, 1, 2", "vars": "a, b"}, {"minterms": "0, 2, 8, 10", "vars": "A, B, C, D"}, {"minterms": "1, 3, 5, 7"}, {"minterms": "0, 1, 2, 3"}, {"expr": "0", "vars": "a, b"},
    {"minterms": "0, 1, 5, 7, 6, 2"}, {"minterms": "4", "vars": "a, b"}, {"minterms": "1, 1, 3"}, {"minterms": "-1"}, {"minterms": "20"}, {"minterms": "5", "vars": "x, y, z"},
    {"expr": "ab + a'c + bc"}, {"expr": "(a | b) & !c"}, {"expr": "xy' + x'y"}, {"expr": "a + a'"}, {"expr": "ab(c + d)'"}, {"expr": "a +"}, {"expr": "abcde"},
]
EXAMPLES = [
    ({"minterms": "0, 1, 2", "vars": "a, b"}, {"simplified": "b' + a'", "literal-count": "2", "maxterms": "3", "product-of-sums": "a' + b'"}),
    ({"minterms": "0, 2, 8, 10", "vars": "A, B, C, D"}, {"simplified": "B'D'", "groups": "{0, 2, 8, 10}", "product-of-sums": "D'B'"}),
    ({"expr": "ab + a'c + bc"}, {"simplified": "a'c + ab", "minterms": "1, 3, 6, 7"}),
]


def some(rng):
    n = rng.randint(2, 4)
    if rng.random() < .3:
        one = lambda: "".join(x + rng.choice(["", "'"]) for x in rng.sample("abcd"[:n], rng.randint(1, n)))  # noqa: E731
        return {"expr": " + ".join(one() for _ in range(rng.randint(1, 4)))}
    return {"minterms": ", ".join(map(str, sorted(rng.sample(range(1 << n), rng.randint(1, (1 << n) - 1))))), "vars": ", ".join("wxyz"[:n])}


cases = make_cases(EDGE, some, 60)

if __name__ == "__main__":
    cli(sys.modules[__name__])
