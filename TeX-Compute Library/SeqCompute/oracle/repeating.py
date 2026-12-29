"""Oracle của Decimal (fastseq). Viết từ định nghĩa toán (luật T11)."""
import re
import sys
from fractions import Fraction as Fr
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from _chung import bad, keys, make_cases  # noqa: E402
from oracle import cli  # noqa: E402

OBJECT = "Decimal"
COMMAND = "SeqSolveDecimal"
FIELDS = ["fraction", "period", "numerator", "denominator", "steps"]


def solve(decimal):
    m = re.fullmatch(r"(-?)(\d+)[.,](\d*)\((\d+)\)", decimal.replace(" ", ""))
    bad(not m or len(m[3]) > 12 or len(m[4]) > 12)
    sign, whole, head, tail = m.groups()
    low, high = 10 ** len(head), 10 ** (len(head) + len(tail))
    # 10^(a+b) x và 10^a x có cùng phần lặp nên hiệu là số nguyên.
    big, small = int(whole + head + tail), int(whole + head)
    x = Fr(big - small, high - low) * (-1 if sign else 1)
    assert abs(float(x) - float(f"{sign}{whole}.{head}{tail * 3}")) < 1e-2
    minus = "-" if sign else ""
    name = "x" if low == 1 else f"{low}*x"
    return {"fraction": str(x), "period": tail, "numerator": str(x.numerator), "denominator": str(x.denominator),
            "steps": f"{high}*x - {name} = {minus}{big - small}, {high - low}*x = {minus}{big - small}, x = {x}"}


EDGE = [{"decimal": d} for d in ("0.(3)", "0,(3)", "-2,1(45)", "0.(9)", "1.(0)", "12.34(567)", "0.0(1)", "0.5", "abc", "3.(142857)")]
EXAMPLES = [({"decimal": "-2,1(45)"}, {"fraction": "-118/55", "period": "45", "steps": "1000*x - 10*x = -2124, 990*x = -2124, x = -118/55"}),
            ({"decimal": "0.(9)"}, {"fraction": "1"})]


def some(rng):
    digits = lambda n: "".join(rng.choice("0123456789") for _ in range(n))  # noqa: E731
    return {"decimal": f"{rng.choice(['', '-'])}{rng.randint(0, 40)}{rng.choice('.,')}{digits(rng.randint(0, 4))}({digits(rng.randint(1, 5))})"}


cases = make_cases(EDGE, some, 60)

if __name__ == "__main__":
    cli(sys.modules[__name__])
