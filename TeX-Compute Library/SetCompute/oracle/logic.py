"""Oracle của Logic (fastset). Viết từ định nghĩa toán (luật T11)."""
import sys
import re
from fractions import Fraction as Fr
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from _chung import ALL, INF, NO, bad, close, comp, has, make_cases, meet, real_set, solve_ineq, split, statement, text  # noqa: E402
from _menh_de import cover, names_of, read, rows, true, write  # noqa: E402
from finite import listed, value  # noqa: E402
from oracle import cli  # noqa: E402
from realset import whole_in  # noqa: E402

OBJECT = "Logic"
COMMAND = "SetSolveLogic"
FIELDS = ["result", "is-tautology", "is-contradiction", "is-equiv", "is-valid", "is-necessary", "is-sufficient", "truth-values", "negation",
          "counterexample", "subexpressions", "true-count", "cnf", "dnf", "witness", "condition-kind", "reverse-counterexample", "steps"]
FLIP = {"=": "!=", "!=": "=", "<": ">=", ">=": "<", ">": "<=", "<=": ">"}


def push(t, no):
    """Đưa dấu phủ định vào sát các chữ; `no`: lấy phủ định của cả mệnh đề."""
    kind = t[0]
    if kind == "var":
        return ("not", t) if no else t
    if kind == "const":
        return ("const", t[1] != no)
    if kind == "not":
        return push(t[1], not no)
    if kind in ("and", "or"):
        return ({"and": "or", "or": "and"}[kind] if no else kind, push(t[1], no), push(t[2], no))
    if kind == "imp":
        return ("and", push(t[1], False), push(t[2], True)) if no else ("imp", push(t[1], False), push(t[2], False))
    return ({"iff": "xor", "xor": "iff"}[kind] if no else kind, push(t[1], False), push(t[2], False))


def parts(t, out):
    if t[0] in ("var", "const"):
        return out
    for x in t[1:]:
        parts(x, out)
    if t not in out:
        out.append(t)
    return out


def chain(kind, xs):
    out = xs[0]
    for x in xs[1:]:
        out = (kind, out, x)
    return out


def normal(names, table, want):
    """Dạng chuẩn đầy đủ: hội của các tuyển (want = False) hoặc tuyển của các hội."""
    lit = lambda x, on: ("var", x) if on else ("not", ("var", x))  # noqa: E731
    inner, outer = ("and", "or") if want else ("or", "and")
    got = [chain(inner, [lit(x, at[x] == want) for x in names]) for at, v in table if v == want]
    return write(chain(outer, got)) if got else "0" if want else "1"


def least(names, table):
    ms = [k for k, (_, v) in enumerate(table) if v]
    if len(ms) in (0, len(table)):
        return "1" if ms else "0"
    lit = lambda x, c: ("var", x) if c == "1" else ("not", ("var", x))  # noqa: E731
    return write(chain("or", [chain("and", [lit(x, c) for x, c in zip(names, p) if c != "-"]) for p in cover(ms, len(names))]))


def told(at):
    return ", ".join(f"{k} = {text(v)}" for k, v in at.items())


def column(t, table):
    return f"{write(t)}: {' '.join(str(int(true(t, at))) for at in table)}"


def pick(s, whole, listed_in):
    """Một số trong tập: 0, 1, -1, 2, ... trước, rồi điểm giữa của khoảng đầu tiên."""
    if listed_in is not None:
        return next((x for x in listed_in if has(s, value(x))), None)
    for k in range(51):
        for x in (Fr(k), Fr(-k)):
            if has(s, x):
                return text(x)
    if whole:
        for p in s:
            got = whole_in([p]) if INF not in map(abs, p[:2]) else [int(p[1]) - 1 if p[0] == -INF else int(p[0]) + 1]
            if got:
                return text(Fr(got[0]))
        return None
    if not s:
        return None
    a, b = s[0][:2]
    return text(a if close(a, b) else b - 1 if a == -INF else a + 1 if b == INF else (a + b) / 2)


def space(domain):
    """(tập số thực, chỉ lấy số nguyên, danh sách phần tử)."""
    d = (domain or "R").strip()
    if d in ("Z", "N"):
        return ALL if d == "Z" else [(Fr(0), INF, True, False)], True, None
    if d[0] == "{":
        return ALL, False, listed(d)
    return real_set(d), False, None


def deny(s):
    """Phủ định của một câu: đổi dấu so sánh, and thành or."""
    for word, other in ((" or ", " and "), (" and ", " or ")):
        cut = split(s, word)
        if len(cut) > 1:
            return other.join(f"({deny(x)})" if " and " in deny(x) + " " and other == " or " or " or " in deny(x) and other == " and " else deny(x) for x in cut)
    cut = [x.strip() for x in re.split(r"(<=|>=|!=|<|>|=)", s)]
    return " or ".join(f"{a} {FLIP[m]} {b}" for a, m, b in zip(cut[::2], cut[1::2], cut[2::2]))


def with_quantifier(out, quantifier, var, domain, expr):
    within, whole, only = space(domain)
    yes = solve_ineq(expr, var, within)
    no = meet(comp(yes), within)
    good, wrong = pick(yes, whole, only), pick(no, whole, only)
    truth = wrong is None if quantifier == "forall" else good is not None
    other = "exists" if quantifier == "forall" else "forall"
    out |= {"result": text(truth), "is-valid": text(truth), "negation": f"{other} {var} in {domain.strip()}: {deny(expr)}",
            "witness": good or "none", "counterexample": wrong or "none"}
    out["steps"] = f"{var} = {good}: yes" if quantifier == "exists" and truth else f"{var} = {wrong}: no" if quantifier == "forall" and not truth else \
        "all: yes" if truth else "all: no"
    return out


def with_condition(out, left, right, domain, var):
    within, whole, only = space(domain)
    p, q = solve_ineq(left, var, within), solve_ineq(right, var, within)
    a, b = pick(meet(p, comp(q)), whole, only), pick(meet(q, comp(p)), whole, only)
    kind = {(True, True): "necessary-and-sufficient", (True, False): "sufficient", (False, True): "necessary", (False, False): "neither"}[a is None, b is None]
    out |= {"result": kind, "condition-kind": kind, "is-sufficient": text(a is None), "is-necessary": text(b is None),
            "counterexample": a or "none", "reverse-counterexample": b or "none"}
    out["steps"] = ", ".join(f"{x}: {'yes' if y is None else f'no {var} = {y}'}" for x, y in (("p -> q", a), ("q -> p", b)))
    return out


def solve(expr=None, vars=None, form_of=None, left=None, right=None, premises=None, conclusion=None, quantifier=None, var=None, domain=None):
    out = dict.fromkeys(FIELDS, NO)
    if quantifier:
        return with_quantifier(out, quantifier, var, domain, expr)
    if domain:
        return with_condition(out, left, right, domain, var)
    trees = [read(x) for x in ([expr] if expr else [left, right] if left else [*split(premises), conclusion])]
    used = []
    for t in trees:
        names_of(t, used)
    names = split(vars) if vars else used
    bad(any(x not in names for x in used) or len(names) > 5 or len(set(names)) < len(names))
    table = rows(names)
    steps = list(dict.fromkeys(column(x, table) for t in trees for x in (parts(t, []) or [t])))
    out["steps"] = ", ".join(steps)
    if expr is None:
        a, b = trees[:-1], trees[-1]
        both = [(all(true(t, at) for t in a), true(b, at)) for at in table]
        wrong = [at for at, (x, y) in zip(table, both) if (x != y if left else x and not y)]
        word = "equivalent" if left else "valid"
        out |= {"is-equiv" if left else "is-valid": text(not wrong), "result": word if not wrong else {"equivalent": "not-equivalent", "valid": "invalid"}[word],
                "counterexample": told(wrong[0]) if wrong else "none"}
        good = [at for at, (x, y) in zip(table, both) if x and y]
        out |= {"witness": told(good[0]) if good else "none"}
        return out
    t = trees[0]
    vals = [true(t, at) for at in table]
    full = list(zip(table, vals))
    result = "tautology" if all(vals) else "contradiction" if not any(vals) else "contingent"
    if form_of:
        if form_of in ("converse", "inverse", "contrapositive"):
            bad(t[0] != "imp")
            p, q = t[1], t[2]
            result = write(("imp", *{"converse": (q, p), "inverse": (push(p, True), push(q, True)), "contrapositive": (push(q, True), push(p, True))}[form_of]))
        else:
            result = {"negation": lambda: write(push(t, True)), "de-morgan": lambda: write(push(t, False)), "simplified": lambda: least(names, full),
                      "cnf": lambda: normal(names, full, False), "dnf": lambda: normal(names, full, True)}[form_of]()
    out |= {"result": result, "is-tautology": text(all(vals)), "is-contradiction": text(not any(vals)), "truth-values": ", ".join(map(text, vals)),
            "negation": write(push(t, True)), "subexpressions": ", ".join(write(x) for x in parts(t, [])) or "none", "true-count": str(sum(vals)),
            "cnf": normal(names, full, False), "dnf": normal(names, full, True)}
    for k, want in (("witness", True), ("counterexample", False)):
        out[k] = next((told(at) for at, v in full if v == want), "none")
    return out


def keys(inputs):
    return ", ".join(f"{k.replace('_', '-')} = {{{v}}}" for k, v in inputs.items())


Q = {"var": "x", "domain": "R"}
EDGE = [
    {"expr": "p & q", "vars": "p, q"}, {"expr": "(p -> q) <-> (!p | q)", "vars": "p, q"}, {"expr": "p & !p"}, {"expr": "p => q", "form_of": "contrapositive"},
    {"expr": "p => q", "form_of": "converse"}, {"expr": "(p & q) => !r", "form_of": "inverse"}, {"expr": "not (p and q)", "form_of": "de-morgan"}, {"expr": "p -> (q | r)", "form_of": "negation"},
    {"expr": "(p & q) | (p & !q)", "form_of": "simplified"}, {"expr": "p xor q", "form_of": "dnf"}, {"expr": "p xor q", "form_of": "cnf"}, {"expr": "p & q", "form_of": "converse"},
    {"expr": "p <-> q <-> r"}, {"expr": "!(p <-> q)", "form_of": "de-morgan"}, {"expr": "p | 1"}, {"expr": "p &"}, {"expr": "p & q", "vars": "p"}, {"expr": "p | q | r | s"}, {"expr": "p"},
    {"expr": "p -> q -> r"}, {"expr": "p & (q & r)"},
    {"left": "!(p & q)", "right": "!p | !q"}, {"left": "p -> q", "right": "q -> p"}, {"left": "p", "right": "q", "vars": "q, p"},
    {"premises": "p -> q, p", "conclusion": "q"}, {"premises": "p -> q, q", "conclusion": "p"}, {"premises": "p | q, !p", "conclusion": "q"}, {"premises": "p, !p", "conclusion": "q"},
    {"quantifier": "forall", "expr": "x^2 + 1 > 0", **Q}, {"quantifier": "forall", "expr": "x^2 > x", **Q}, {"quantifier": "exists", "expr": "x^2 = 2", **Q},
    {"quantifier": "exists", "expr": "x^2 = 2", "var": "x", "domain": "Z"}, {"quantifier": "forall", "expr": "n^2 >= n", "var": "n", "domain": "N"},
    {"quantifier": "exists", "expr": "2x = 1", "var": "x", "domain": "Z"}, {"quantifier": "exists", "expr": "x^2 + 1 < 0", **Q}, {"quantifier": "forall", "expr": "1 < x <= 3", "var": "x", "domain": "[2, 3]"},
    {"quantifier": "forall", "expr": "x^2 < 20", "var": "x", "domain": "{1, 3, 5}"}, {"quantifier": "exists", "expr": "x > 100", "var": "x", "domain": "N"},
    {"quantifier": "forall", "expr": "x < 1 or x >= 0 and x < 5", **Q},
    {"left": "x > 2", "right": "x^2 > 4", **Q}, {"left": "x = 2", "right": "x^2 = 4", **Q}, {"left": "x^2 = 1", "right": "abs(x) = 1", **Q}, {"left": "x > 1", "right": "x < 3", **Q},
    {"left": "x > 0", "right": "x >= 1", "var": "x", "domain": "Z"}, {"left": "x > 2", "right": "x^2 > 4", "var": "x", "domain": "[0, +inf)"},
]
EXAMPLES = [
    ({"expr": "p & q", "vars": "p, q"}, {"result": "contingent", "truth-values": "false, false, false, true", "negation": "!p | !q", "cnf": "(p | q) & (p | !q) & (!p | q)", "dnf": "p & q"}),
    ({"expr": "p => q", "form_of": "contrapositive"}, {"result": "!q -> !p"}),
    ({"premises": "p -> q, q", "conclusion": "p"}, {"result": "invalid", "counterexample": "p = false, q = true"}),
    ({"quantifier": "forall", "expr": "x^2 > x", **Q}, {"result": "false", "counterexample": "0", "negation": "exists x in R: x^2 <= x"}),
    ({"left": "x > 2", "right": "x^2 > 4", **Q}, {"condition-kind": "sufficient", "reverse-counterexample": "-3"}),
]


def some(rng):
    def one(d):
        if d == 0:
            return rng.choice(["", "", "!"]) + rng.choice("pqr")
        return f"{rng.choice(['', '', '!'])}({one(d - 1)} {rng.choice(['&', '|', '->', '<->', 'xor'])} {one(rng.randint(0, d - 1))})"
    way = rng.random()
    if way < .6:
        got = {"expr": one(rng.randint(1, 3))}
        return got | ({"form_of": rng.choice(["simplified", "negation", "de-morgan", "cnf", "dnf"])} if rng.random() < .5 else {})
    if way < .7:
        return {"left": one(1), "right": one(1)}
    if way < .8:
        return {"premises": f"{one(1)}, {one(1)}", "conclusion": one(0)}
    a, b, c, m = rng.randint(-4, 4), rng.randint(-4, 4), rng.randint(1, 9), rng.choice(["<", ">", "<=", ">="])
    d = {"var": "x", "domain": rng.choice(["R", "Z", "N", "[-1, 4)", "{-2..3}"])}
    if way < .9:
        return {"quantifier": rng.choice(["forall", "exists"]), "expr": f"x^2 + ({a})x {m} {b}", **d}
    return {"left": f"x {m} {a}", "right": f"x^2 {rng.choice('<>')} {c}", **d}


cases = make_cases(EDGE, some, 120)

if __name__ == "__main__":
    cli(sys.modules[__name__])
