"""Oracle của Relation (fastset). Viết từ định nghĩa toán (luật T11)."""
import sys
from itertools import product
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from _chung import NO, bad, comp, keys, make_cases, meet, real_set, split, statement, text  # noqa: E402
from finite import holds, listed  # noqa: E402
from oracle import cli  # noqa: E402

OBJECT = "Relation"
COMMAND = "SetSolveRelation"
COMPARE = ["is-equal", "is-subset", "is-superset", "is-proper-subset", "is-disjoint"]
KIND = ["is-reflexive", "is-symmetric", "is-antisymmetric", "is-transitive", "is-equivalence", "is-partial-order"]
FIELDS = [*COMPARE, *KIND, "pairs", "size", "steps"]


def solve(sets=None, pairs=None, base_set=None, rule=None):
    out = dict.fromkeys(FIELDS, NO)
    if pairs is None and rule is None:
        a, b = two = split(sets)
        if all(x[0] == "{" for x in two):
            a, b = map(listed, two)
            sub, sup, off = all(x in b for x in a), all(x in a for x in b), not any(x in b for x in a)
            only = [(f"{t} \\ {s}", [x for x in p if x not in q]) for s, t, p, q in (("B", "A", a, b), ("A", "B", b, a))]
            common = [x for x in a if x in b]
            show = lambda v: "{" + ", ".join(v) + "}" if v else "empty"  # noqa: E731
        else:
            from _chung import show
            a, b = map(real_set, two)
            common = meet(a, b)
            only = [("A \\ B", meet(a, comp(b))), ("B \\ A", meet(b, comp(a)))]
            sub, sup, off = not only[0][1], not only[1][1], not common
        out |= {k: text(v) for k, v in zip(COMPARE, (sub and sup, sub, sup, sub and not sup, off))}
        out["steps"] = ", ".join([f"A & B = {show(common)}", *(f"{n} = {show(v)}" for n, v in only)])
        return out
    if pairs is not None:
        base = listed(base_set)
        rel = [tuple(split(p.strip()[1:-1])) for p in split(pairs)]
        bad(any(len(p) != 2 or p[0] not in base or p[1] not in base for p in rel))
        rel = list(dict.fromkeys(rel))
    else:
        cut = split(sets)
        bad(len(cut) > 2)
        base, other = listed(cut[0]), listed(cut[-1])
        bad(len(base) * len(other) > 400)
        rel = [(a, b) for a, b in product(base, other) if holds(rule, {"a": a, "b": b})]
        if len(cut) == 2 and sorted(base) != sorted(other):
            base = None
    out |= {"pairs": ", ".join(f"({a}, {b})" for a, b in rel) or "empty", "size": str(len(rel))}
    if base is None:
        return out
    has = set(rel)
    miss = {
        "reflexive": next((f"({a}, {a})" for a in base if (a, a) not in has), None),
        "symmetric": next((f"({b}, {a})" for a, b in rel if (b, a) not in has), None),
        "antisymmetric": next((f"({a}, {b}), ({b}, {a})" for a, b in rel if a != b and (b, a) in has), None),
        "transitive": next((f"({a}, {d})" for (a, b), (c, d) in product(rel, rel) if b == c and (a, d) not in has), None)}
    good = {k: v is None for k, v in miss.items()}
    good["equivalence"] = good["reflexive"] and good["symmetric"] and good["transitive"]
    good["partial-order"] = good["reflexive"] and good["antisymmetric"] and good["transitive"]
    out |= {f"is-{k}": text(v) for k, v in good.items()}
    out["steps"] = ", ".join(f"{k}: {'yes' if v is None else ('has ' if k == 'antisymmetric' else 'no ') + v}" for k, v in miss.items())
    return out


def keys(inputs):  # noqa: F811
    return ", ".join(f"{k.replace('_', '-')} = {{{v}}}" for k, v in inputs.items())


EDGE = [
    {"sets": "{1, 2}, {1, 2, 3}"}, {"sets": "{1, 2}, {2, 1}"}, {"sets": "{1, 2}, {3}"}, {"sets": "{a, b}, {b, c}"}, {"sets": "[0, 2], (-1, 3)"},
    {"sets": "[0, 2], [0, 2)"}, {"sets": "(0, 1), [1, 2]"}, {"sets": "{1, 2}, [0, 3]"}, {"sets": "{}, {1}"},
    {"pairs": "(1, 1), (2, 2), (3, 3), (1, 2), (2, 1)", "base_set": "{1, 2, 3}"}, {"pairs": "(1, 2), (2, 3)", "base_set": "{1, 2, 3}"},
    {"pairs": "(a, a), (b, b)", "base_set": "{a, b}"}, {"pairs": "(1, 4)", "base_set": "{1, 2, 3}"},
    {"sets": "{1, 2, 3, 4, 6, 12}", "rule": "a | b"}, {"sets": "{1..5}", "rule": "a < b"}, {"sets": "{1..4}, {2, 3}", "rule": "a >= b"},
    {"sets": "{1..6}", "rule": "abs(a - b) <= 1"}, {"sets": "{1, 2, 3}, {3, 2, 1}", "rule": "a + b = 4"}, {"sets": "{0..5}", "rule": "2 | a - b"},
]
EXAMPLES = [
    ({"sets": "{1, 2}, {1, 2, 3}"}, {"is-subset": "true", "is-proper-subset": "true", "is-equal": "false", "is-disjoint": "false"}),
    ({"sets": "{0..5}", "rule": "2 | a - b"}, {"is-equivalence": "true", "is-partial-order": "false", "size": "18"}),
    ({"sets": "{1, 2, 3, 4, 6, 12}", "rule": "a | b"}, {"is-partial-order": "true", "is-symmetric": "false", "size": "18"}),
]


def some(rng):
    n = rng.randint(2, 5)
    if rng.random() < .3:
        a, b = (sorted(rng.sample(range(1, 7), rng.randint(1, 4))) for _ in "ab")
        return {"sets": "{%s}, {%s}" % (", ".join(map(str, a)), ", ".join(map(str, b)))}
    if rng.random() < .5:
        got = [f"({a}, {b})" for a in range(1, n + 1) for b in range(1, n + 1) if rng.random() < (.9 if a == b else .3)]
        return {"pairs": ", ".join(got or ["(1, 1)"]), "base_set": "{%s}" % ", ".join(map(str, range(1, n + 1)))}
    return {"sets": "{1..%d}" % n, "rule": rng.choice(["a <= b", "a != b", f"a + b >= {n}", f"{rng.randint(2, 3)} | a + b", "a^2 < b + 3"])}


cases = make_cases(EDGE, some, 70)

if __name__ == "__main__":
    cli(sys.modules[__name__])
