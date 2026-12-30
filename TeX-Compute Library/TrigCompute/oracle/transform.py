"""Oracle của Transform (fasttrig). Viết từ định nghĩa toán (luật T11): kết quả phải bằng biểu thức đã cho."""
import ast
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from _chung import Expression, bad, keys, make_cases, python_of, split  # noqa: E402
from oracle import cli  # noqa: E402

OBJECT = "Transform"
COMMAND = "TrigSolveTransform"
FIELDS = ["result", "is-valid"]


def solve(expr=None, var="x", target=None, left=None, right=None, **more):
    letters = split(var.strip("{}"))
    bad(not all(len(s) == 1 and s.isalpha() for s in letters))
    if expr:
        used = tuple(sorted({c for c in "abtxy" if c in python_of(expr)} | set(letters)))
        Expression(expr, used)
        bad("x^2" in expr and more.get("form-of") == "single-wave")
        return {"result": python_of(expr).replace("**", "^"), "is-valid": "true"}
    names = ("A", "B", "C") if len(letters) == 3 else tuple("abtxy")
    p, q = Expression(left, names), Expression(right, names)
    ok = True
    for i in range(1, 8):
        v = [math.sqrt(2) * i / 7 % 1.4 + .05, math.sqrt(3) * i / 5 % 1.5 + .04, .3 + .11 * i, .7 + .09 * i, .2 + .13 * i][:len(names)]
        if len(names) == 3:
            v[2] = math.pi - v[0] - v[1]
        ok = ok and abs(p(*v) - q(*v)) < 1e-8 * (1 + abs(p(*v)))
    return {"result": "undefined", "is-valid": "true" if ok else "false"}


def shape(ca, value):
    """Kết quả có đúng dạng của `form-of` không; so giá trị thì không thấy."""
    form = ca.get("form-of")
    if not form or form == "simplified":
        return None
    got = value("result")
    top = ast.parse(python_of(got), mode="eval").body
    calls = [n for n in ast.walk(top) if isinstance(n, ast.Call) and n.func.id in ("sin", "cos", "tan", "cot")]
    has = lambda n: any(isinstance(x, ast.Call) and x in calls for x in ast.walk(n))
    pairs = [n for n in ast.walk(top) if isinstance(n, ast.BinOp)]
    names = lambda n: sum(isinstance(x, ast.Name) for x in ast.walk(n))

    def whole(n):
        numbers = [x.value for x in ast.walk(n) if isinstance(x, ast.Constant) and isinstance(x.value, int)]
        return names(n) > 1 or max(numbers, default=1) > 1 and "/" not in ast.unparse(n)
    ok = {
        "expanded": lambda: ca.get("target") == "tan" or not any(whole(n.args[0]) for n in calls),
        "product": lambda: not (isinstance(top, ast.BinOp) and isinstance(top.op, (ast.Add, ast.Sub))),
        "sum": lambda: not any(isinstance(n.op, ast.Pow) and has(n) or isinstance(n.op, ast.Mult) and has(n.left) and has(n.right) for n in pairs),
        "reduced": lambda: not any("pi" in ast.unparse(n) for n in calls),
        "single-wave": lambda: len(calls) == 1,
    }
    return None if ok["sum" if form == "lowered-power" else form]() else f"không đúng dạng {form}: {got}"


REWRITE = {
    "simplified": ["sin(x)^2 + cos(x)^2", "2sin(x)cos(x)", "1 - 2sin(x)^2", "sin(2x)/(1 + cos(2x))", "(1 - cos(2x))/2", "1 + tan(x)^2", "sin(x)^4 - cos(x)^4", "tan(x)cot(x)", "sin(x + pi/3) + sin(x - pi/3)", "(sin(x) + sin(3x))/(cos(x) + cos(3x))"],
    "expanded": ["sin(2x)", "cos(3x)", "sin(3x)", "sin(x + pi/6)", "cos(a - b)", "tan(a + b)", "cos(4x)", "tan(2x)"],
    "product": ["sin(3x) + sin(x)", "cos(3x) - cos(x)", "sin(x) + sin(2x) + sin(3x)", "1 + 2cos(x)", "sin(x) + cos(x)", "1 + cos(x)", "cos(x) + cos(5x)"],
    "sum": ["sin(3x)cos(x)", "cos(2x)cos(3x)", "sin(x)sin(5x)", "sin(x)cos(x)cos(2x)", "4sin(x)cos(2x)"],
    "reduced": ["cos(pi - x)", "sin(pi/2 + x)", "tan(3pi/2 - x)", "sin(x + 5pi) + cos(x - pi/2)", "cot(x + pi)"],
    "single-wave": ["sin(x) + sqrt(3)cos(x)", "3sin(x) + 4cos(x)", "sin(2x) - cos(2x)", "sin(x)^2", "sin(x) - cos(x) + 2"],
    "lowered-power": ["sin(x)^2", "cos(x)^4", "sin(x)^3", "sin(x)^2cos(x)^2", "cos(x)^3"],
}
TRUE = [("sin(2x)", "2sin(x)cos(x)"), ("cos(2x)", "1 - 2sin(x)^2"), ("sin(a + b)", "sin(a)cos(b) + cos(a)sin(b)"), ("1 + tan(x)^2", "1/cos(x)^2"), ("sin(3x)", "3sin(x) - 4sin(x)^3"), ("sin(x)^4 + cos(x)^4", "1 - sin(2x)^2/2")]
FALSE = [("sin(2x)", "2sin(x)"), ("cos(x)^2", "1 + sin(x)^2"), ("sin(a + b)", "sin(a) + sin(b)"), ("tan(2x)", "2tan(x)"), ("cos(3x)", "3cos(x) - 4cos(x)^3")]
ANGLES = [("sin(A) + sin(B) + sin(C)", "4cos(A/2)cos(B/2)cos(C/2)"), ("tan(A) + tan(B) + tan(C)", "tan(A)tan(B)tan(C)"), ("cos(A) + cos(B) + cos(C)", "1"), ("sin(A + B)", "sin(C)"), ("cos(A + B)", "cos(C)")]
EDGE = [
    *({"expr": e, "form-of": form} for form, es in REWRITE.items() for e in es), {"expr": "sin(x)^2 + cos(x)^2"}, {"expr": "sin(x"}, {"expr": "cos(2x)", "form-of": "expanded", "target": "sin"},
    {"expr": "cos(2x)", "form-of": "expanded", "target": "cos"}, {"expr": "sin(x)", "form-of": "expanded", "target": "tan"}, {"expr": "cos(x)", "form-of": "expanded", "target": "tan"},
    {"expr": "sin(x) + cos(x)", "form-of": "single-wave", "target": "cos"}, {"expr": "sin(x) + x^2", "form-of": "single-wave"}, *({"left": p, "right": q} for p, q in TRUE + FALSE),
    *({"left": p, "right": q, "var": "{A, B, C}"} for p, q in ANGLES),
]
EXAMPLES = [
    ({"left": "sin(2x)", "right": "2sin(x)cos(x)"}, {"is-valid": "true"}),
    ({"left": "cos(A + B)", "right": "cos(C)", "var": "{A, B, C}"}, {"is-valid": "false"}),
    ({"expr": "sin(x)^2 + cos(x)^2"}, {"is-valid": "true"}),
]


def some(rng):
    n, m = rng.randint(1, 4), rng.randint(1, 4)
    f, g = rng.choice(["sin", "cos"]), rng.choice(["sin", "cos"])
    if rng.random() < .3:
        return {"left": f"{f}({n}x){g}({m}x)", "right": f"({f}({n + m}x) + {g}({n - m}x))/2" if rng.random() < .5 else f"{g}({m}x){f}({n}x)"}
    return {"expr": f"{rng.choice([1, 2, -3])}{f}({n}x){g}({m}x)", "form-of": rng.choice(["sum", "expanded", "simplified", "lowered-power"])}


cases = make_cases(EDGE, some, 110)

if __name__ == "__main__":
    cli(sys.modules[__name__])
