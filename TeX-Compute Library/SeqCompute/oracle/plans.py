"""Oracle của Plans (fastseq): so sánh các phương án tài chính."""
import sys
from fractions import Fraction as Fr
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
sys.path.insert(0, str(Path(__file__).resolve().parent))
import finance  # noqa: E402
from _chung import NO, bad, num, row, text  # noqa: E402
from oracle import cli, parse_kv  # noqa: E402

OBJECT = "Plans"
COMMAND = "SeqSolvePlans"
FIELDS = ["best", "totals", "interests", "difference", "steps"]
LOANS = ("loan", "loan-by-payment")


def setup(cid, inputs):
    """Các phương án p1, p2, … là đối tượng Finance dựng lại trước mỗi ca."""
    lines = [f"\\SeqSolveFinance{{id = p{k}, {p}}}" for k, p in enumerate(inputs["plans"], 1)]
    return [line.replace("%", r"\%") for line in lines]


def keys(inputs):
    named = [f"names = {{{inputs['names']}}}"] if "names" in inputs else []
    return ", ".join(["plans = {" + ", ".join(f"p{k}" for k in range(1, len(inputs["plans"]) + 1)) + "}", *named])


def solve(plans, names=None):
    bad(len(plans) < 2)
    kinds = [parse_kv(p)["kind"] in LOANS for p in plans]
    bad(len(set(kinds)) != 1)
    got = [finance.solve(**parse_kv(p)) for p in plans]
    field = "total-paid" if kinds[0] else "future-value"
    bad(any(g[field] == NO for g in got))
    totals = [as_number(g[field]) for g in got]
    label = [x.strip() for x in names.split(",")] if names else [f"p{k}" for k in range(1, len(plans) + 1)]
    bad(len(label) != len(plans))
    interests = [as_number(g["interest"]) for g in got]
    # Vay: trả ít nhất là hơn. Gửi: lãi nhiều nhất là hơn.
    top = min(totals) if kinds[0] else max(interests)
    k = (totals if kinds[0] else interests).index(top)
    return {"best": label[k], "totals": row(totals), "interests": row(interests),
            "difference": text(max(interests) - min(interests)),
            "steps": ", ".join(f"{a}: {text(t)} - {text(t - i)} = {text(i)}" for a, t, i in zip(label, totals, interests))}


def as_number(s):
    return num(s) if "." not in s else float(s)


EDGE = [
    {"plans": ["kind = loan, principal = 1200, rate = 1/10, periods = 4", "kind = loan, principal = 1200, rate = 1/10, periods = 4, method = equal-principal"]},
    {"plans": ["kind = compound, principal = 100, rate = 1/10, periods = 3", "kind = simple, principal = 100, rate = 12%, periods = 3"], "names": "A, B"},
    {"plans": ["kind = savings, payment = 10, rate = 1/10, periods = 3", "kind = simple, principal = 100, rate = 1/20, periods = 2", "kind = simple, principal = 10, rate = 1/2, periods = 2"], "names": "P, Q, R"},
    {"plans": ["kind = loan, principal = 100, rate = 1/10, periods = 3", "kind = simple, principal = 100, rate = 1/10, periods = 3"]},
]
EXAMPLES = [(EDGE[1], {"best": "B", "totals": "1331/10, 136", "interests": "331/10, 36", "difference": "29/10"})]


def cases(rng, count):
    out = list(EDGE)
    while len(out) < min(count, 25):
        loan = rng.random() < 0.5
        plan = lambda: (f"kind = {rng.choice(['loan'] if loan else ['simple', 'compound'])}, principal = {rng.randint(1, 9) * 100}, "  # noqa: E731
                        f"rate = {rng.randint(1, 12)}%, periods = {rng.randint(1, 5)}")
        out.append({"plans": [plan() for _ in range(rng.randint(2, 3))]})
    return out


if __name__ == "__main__":
    cli(sys.modules[__name__])
