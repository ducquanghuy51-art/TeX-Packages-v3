"""Oracle của Tree (fastprob). Viết từ định nghĩa toán, không từ mã TeX (luật T11)."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _chung import NO, bad, holds, keys, make_cases, pairs, parts, row, share, system, text  # noqa: E402,F401
from oracle import Fail, cli  # noqa: E402

OBJECT = "Tree"
COMMAND = "ProbSolveTree"
FIELDS = ["prob", "complement", "numerator", "denominator", "posterior", "branch-names", "branch-probs", "child-parents", "child-names", "child-probs", "node-probs", "leaf-probs", "joint-probs", "cond-probs"]


def solve(branches, children, event=None, hypothesis=None, evidence=None, **_):
    got = pairs(branches)
    bad(len({k for k, _ in got}) < len(got))
    nodes = [((k,), p, p) for (k, _), p in zip(got, system([v for _, v in got]))]
    top = len(nodes)
    kids = [(tuple(parts(k, "/")), v) for k, v in pairs(children)]
    for up in dict.fromkeys(k[:-1] for k, _ in kids):
        over = next((n for n in nodes if n[0] == up), None)
        bad(over is None)
        mine = [(k, v) for k, v in kids if k[:-1] == up]
        for (k, _), p in zip(mine, system([v for _, v in mine])):
            bad(any(k == n[0] for n in nodes))
            nodes.append((k, p, over[2] * p))
    leaves = [n for n in nodes if not any(m[0][:-1] == n[0] for m in nodes)]
    names = {x for n in nodes for x in n[0]}
    true = lambda c, n: holds(str(c).replace("/", "&"), {x: int(x in n[0]) for x in names})  # noqa: E731
    out = dict.fromkeys(FIELDS, NO)
    out.update({
        "branch-names": ", ".join(n[0][0] for n in nodes[:top]), "branch-probs": row(n[1] for n in nodes[:top]),
        "child-parents": ", ".join("/".join(n[0][:-1]) for n in nodes[top:]), "child-names": ", ".join(n[0][-1] for n in nodes[top:]),
        "child-probs": row(n[1] for n in nodes[top:]), "node-probs": row(n[2] for n in nodes), "leaf-probs": row(n[2] for n in leaves),
    })
    seen = event or evidence
    if seen:
        hit = [n for n in leaves if true(seen, n)]
        total = sum(n[2] for n in hit)
        if evidence and not total:
            raise Fail("zero-division")
        out["joint-probs"] = row(n[2] for n in hit)
        if total:
            out["cond-probs"] = row(sum(n[2] for n in hit if n[0][:1] == m[0]) / total for m in nodes[:top])
        if event:
            out.update({"prob": total, "complement": 1 - total})
        else:
            good = sum(n[2] for n in hit if true(hypothesis, n))
            out.update({"numerator": good, "denominator": total, "posterior": good / total, "prob": good / total, "complement": 1 - good / total})
    return {k: text(v) for k, v in out.items()}


TWO = {"branches": "A: 1/3, B: 2/3", "children": "A/T: 1/2, A/F: 1/2, B/T: 1/4, B/F: 3/4"}
EDGE = [
    {**TWO, "event": "T"},
    {**TWO, "hypothesis": "A", "evidence": "T"},
    {**TWO, "event": "A and not T"},
    {**TWO, "event": "B/T"},
    {"branches": "A: 0.6, B: auto", "children": "A/X: 0.2, A/Y: auto, B/X: 0.5, B/Y: 0.5", "event": "X"},
    {"branches": "A: 1/2, B: 1/2", "children": "A/X: 1/3, A/Y: 2/3, A/X/P: 1/4, A/X/Q: 3/4", "event": "P or B"},
    {"branches": "A: 1/2, B: 1/3", "children": "A/X: 1", "event": "X"},
    {"branches": "A: 1/2, B: 1/2", "children": "C/X: 1", "event": "X"},
    {"branches": "A: 1/2, B: 1/2", "children": "A/X: 1", "event": "Z"},
    {"branches": "A: 1, B: 0", "children": "A/X: 1, B/Y: 1", "hypothesis": "A", "evidence": "Y"},
    {"branches": "A: 1/2, A: 1/2", "children": "A/X: 1", "event": "X"},
]
EXAMPLES = [
    ({"branches": "A: 1/3, B: 2/3", "children": "A/T: 1/2, A/F: 1/2, B/T: 1/4, B/F: 3/4", "event": "T"}, {"prob": "1/3", "complement": "2/3", "numerator": NO, "denominator": NO, "posterior": NO, "branch-names": "A, B", "branch-probs": "1/3, 2/3", "child-parents": "A, A, B, B", "child-names": "T, F, T, F", "child-probs": "1/2, 1/2, 1/4, 3/4", "node-probs": "1/3, 2/3, 1/6, 1/6, 1/6, 1/2", "leaf-probs": "1/6, 1/6, 1/6, 1/2", "joint-probs": "1/6, 1/6", "cond-probs": "1/2, 1/2"}),
    ({"branches": "A: 1/2, B: 1/3", "children": "A/X: 1", "event": "X"}, "bad-input"),
]


def some(rng):
    top = "ABC"[: rng.randint(2, 3)]
    low = ["X", "Y", "Z"][: rng.randint(2, 3)]
    line = [f"{t}/{x}: {p}" for t in top for x, p in zip(low, share(rng, len(low)))]
    out = {"branches": ", ".join(f"{t}: {p}" for t, p in zip(top, share(rng, len(top)))), "children": ", ".join(line)}
    if rng.random() < .5:
        return {**out, "event": rng.choice(["X", "X or Y", "A and X", "not X", "B or X"])}
    return {**out, "hypothesis": rng.choice(["A", "B", "not A"]), "evidence": rng.choice(["X", "X or Y"])}


cases = make_cases(EDGE, some, 100)


if __name__ == "__main__":
    cli(sys.modules[__name__])
