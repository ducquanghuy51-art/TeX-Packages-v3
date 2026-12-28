"""Oracle của Formula (fastseq). Viết từ định nghĩa toán, không từ mã TeX (luật T11)."""
import re
import sys
from fractions import Fraction
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from oracle import Fail, cli, rat_text  # noqa: E402

OBJECT = "Formula"
COMMAND = "SeqSolveFormula"
FIELDS = ["terms", "diffs", "limit", "converges", "closed-form"]


def _limit(expr):
    """Giới hạn đọc từ giá trị chính xác ở chỉ số rất lớn."""
    big = 400 if "^n" in str(expr) and "(-1)^n" not in str(expr) else 10**9
    a, b, c = (_eval_expr(expr, k) for k in (big, big + 1, 2 * big))
    if max(abs(b - a), abs(c - a)) > Fraction(1, 1000):
        return None
    near = c.limit_denominator(100)
    if abs(c - near) > Fraction(1, 10**7):
        raise ValueError("ca kiểm phải có giới hạn hữu tỉ mẫu nhỏ")
    return near


def _eval_expr(expr, n, **more):
    n = int(n) if "^n" in str(expr) else Fraction(n)
    ns = {"n": n, "__builtins__": {}, "_q": Fraction, **more}
    try:
        val = eval(re.sub(r"(?<![\w])(\d+)", r"_q(\1)", str(expr)).replace("^", "**"), ns, {})
        return val if isinstance(val, Fraction) else Fraction(val)
    except Exception as exc:
        raise Fail("bad-input") from exc


def solve(expr=None, init=None, n=None, op=None):
    nn = int(str(n).strip()) if (n is not None and str(n).strip() != "") else 5
    if nn < 1:
        raise Fail("bad-input")
    if expr is None or str(expr).strip() == "":
        raise Fail("missing-key")
    first = [Fraction(x.strip()) for x in str(init or "").split(",") if x.strip()]
    ts = first[:nn]
    while len(ts) < nn:
        more = {"u": ts[-1]} if first else {}
        if len(ts) > 1 and first:
            more["v"] = ts[-2]
        ts.append(_eval_expr(expr, len(ts) + 1, **more))
    diffs = [ts[i + 1] - ts[i] for i in range(len(ts) - 1)]
    limit = None if first else _limit(expr)
    return {
        "terms": ",".join(rat_text(x) for x in ts),
        "diffs": ",".join(rat_text(x) for x in diffs),
        "limit": "undefined" if limit is None else rat_text(limit),
        "converges": "undefined" if first else ("false" if limit is None else "true"),
        "closed-form": "undefined" if first else str(expr).strip(),
    }


def keys(inputs):
    parts = [f"expr = {{{inputs['expr']}}}"]
    if inputs.get("init"):
        parts.append(f"init = {{{inputs['init']}}}")
    if inputs.get("n") is not None:
        parts.append(f"n = {inputs['n']}")
    return ", ".join(parts)


EDGE = [
    {"expr": "1/n", "n": "8"},
    {"expr": "(-1)^n/n", "n": "7"},
    {"expr": "(-1)^n", "n": "4"},
    {"expr": "2^n", "n": "6"},
    {"expr": "n/(n+1)", "n": "8"},
    {"expr": "u+v", "init": "1, 1", "n": "10"},
    {"expr": "u/2+1/2", "init": "3", "n": "5"},
    {"expr": "2*n+1", "n": "5"},
    {"expr": "n^2", "n": "4"},
    {"expr": "3*n-2", "n": "1"},
]

EXAMPLES = [
    (
        {"expr": "2*n+1", "n": "5"},
        {
            "terms": "3,5,7,9,11",
            "diffs": "2,2,2,2",
            "limit": "undefined",
            "converges": "false",
            "closed-form": "2*n+1",
        },
    ),
]


def cases(rng, count):
    out = list(EDGE)
    while len(out) < count:
        c = rng.randint(-5, 5)
        d = rng.randint(-5, 5)
        nn = rng.randint(1, 6)
        sgn = "+" if d >= 0 else "-"
        kind = rng.randint(0, 3)
        if kind == 0:
            expr = f"{c}*n{sgn}{abs(d)}"
        elif kind == 1:
            expr = f"({c}*n{sgn}{abs(d)})/({rng.randint(1, 6)}*n+{rng.randint(1, 5)})"
        elif kind == 2:
            expr = f"{c}*(-1/{rng.randint(2, 4)})^n{sgn}{abs(d)}"
        else:
            expr = f"{rng.choice([2, 3])}*u{sgn}{abs(d)}"
            out.append({"expr": expr, "init": str(c), "n": str(nn)})
            continue
        out.append({"expr": expr, "n": str(nn)})
    return out


if __name__ == "__main__":
    cli(sys.modules[__name__])
