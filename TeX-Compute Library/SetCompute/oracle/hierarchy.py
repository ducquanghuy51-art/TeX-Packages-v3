"""Oracle của Hierarchy (fastset). Viết từ định nghĩa toán (luật T11)."""
import sys
from fractions import Fraction as Fr
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from _chung import bad, keys, make_cases, number, split  # noqa: E402
from oracle import cli  # noqa: E402

OBJECT = "Hierarchy"
COMMAND = "SetSolveHierarchy"
FIELDS = ["smallest"]


def place(x):
    v = number(x)
    bad(v in (float("inf"), -float("inf")))
    if isinstance(v, float) and abs(v - round(v)) < 1e-12:
        v = Fr(round(v))
    if not isinstance(v, Fr):
        return "R"
    return "Q" if v.denominator > 1 else "N" if v >= 0 else "Z"


def solve(samples):
    """Tập nhỏ nhất trong N, Z, Q, R chứa từng số."""
    return {"smallest": ", ".join(place(x) for x in split(samples))}


EDGE = [{"samples": s} for s in ("0, 7, -3, 1/2, sqrt(2), pi", "sqrt(9), -sqrt(4), 6/3, 2.5, -0.75", "sqrt(2)*sqrt(2), 1 + sqrt(3), 3^(-1)", "4", "sqrt(-1)", "x", "1/0")]
EXAMPLES = [({"samples": "0, -3, 1/2, sqrt(2), sqrt(9)"}, {"smallest": "N, Z, Q, R, N"})]


def some(rng):
    a = rng.randint(1, 12)
    return {"samples": ", ".join(rng.choice([str(a), str(-a), f"{a}/{rng.randint(2, 6)}", f"sqrt({a})", f"-{a}/7", "2*pi"]) for _ in range(5))}


cases = make_cases(EDGE, some, 24)

if __name__ == "__main__":
    cli(sys.modules[__name__])
