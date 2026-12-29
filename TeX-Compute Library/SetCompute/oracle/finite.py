"""Oracle của Finite (fastset). Viết từ định nghĩa toán (luật T11)."""
import re
import sys
from fractions import Fraction as Fr
from itertools import combinations, product
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from _chung import NO, bad, close, function, make_cases, number, split, statement, text  # noqa: E402
from oracle import Fail, cli  # noqa: E402

OBJECT = "Finite"
COMMAND = "SetSolveFinite"
FIELDS = ["elements", "size", "subsets", "power-count", "is-empty", "sum", "min", "max", "groups", "steps"]


def value(x):
    """Giá trị số của một phần tử, None nếu là chữ."""
    try:
        v = number(x)
    except Fail:
        return None
    return v if isinstance(v, (Fr, float)) else None


def listed(s):
    """Các phần tử của {1, 2, 5..8}: bỏ trùng, giữ thứ tự viết."""
    s = s.strip()
    if s[:1] == "{" and s[-1:] == "}":
        s = s[1:-1]
    out = []
    for x in split(s) if s.strip() else []:
        ends = x.split("..")
        if len(ends) == 2:
            a, b = map(int, ends)
            out += map(str, range(a, b + 1))
        else:
            v = value(x)
            out.append(text(v) if isinstance(v, Fr) else re.sub(r"\s*,\s*", ", ", x))
    bad("" in out or len(out) > 400)
    return list(dict.fromkeys(out))


def holds(rule, at):
    """Quy tắc đúng với các chữ có giá trị trong `at`; d | n là d chia hết n."""
    names = tuple(at)
    vals = [value(at[k]) for k in names]
    if rule.count("|") == 1:
        d, n = (function(x, names) for x in rule.split("|"))
        bad(None in vals)
        d, n = d(*vals), n(*vals)
        return n == 0 if d == 0 else (n / d).denominator == 1
    if None in vals:
        cut = [x.strip() for x in re.split(r"(!=|=)", rule)]
        bad(len(cut) != 3)
        same = at.get(cut[0], cut[0]) == at.get(cut[2], cut[2])
        return same == (cut[1] == "=")
    return statement(rule, names)[0](*vals)


def order(xs, sort):
    if sort in (None, "none"):
        return xs
    down = sort == "descending"
    nums = sorted([x for x in xs if value(x) is not None], key=lambda x: float(value(x)), reverse=down)
    words = sorted([x for x in xs if value(x) is None], reverse=down)
    return words + nums if down else nums + words


def one_set(s, universe, steps):
    """Biểu thức của các tập viết trong ngoặc nhọn: U, &, \\, phần bù '."""
    s = s.strip()
    for name in (" U ", " & ", " \\ "):
        cut = split(s, name)
        if len(cut) > 1:
            got = one_set(cut[0], universe, steps)
            for x in cut[1:]:
                b = one_set(x, universe, steps)
                a, got = got, combine(name.strip(), got, b)
                steps.append(f"{shown(a)}{name}{shown(b)} = {shown(got)}")
            return got
    if s.endswith("'"):
        bad(universe is None)
        a = one_set(s[:-1], universe, steps)
        bad(any(x not in universe for x in a))
        got = [x for x in universe if x not in a]
        steps.append(f"{shown(a)}' = {shown(got)}")
        return got
    if s[:1] == "(" and s[-1:] == ")":
        return one_set(s[1:-1], universe, steps)
    if s == "empty":
        return []
    bad(s[:1] != "{")
    return listed(s)


def combine(op, a, b):
    if op in ("U", "union"):
        return a + [x for x in b if x not in a]
    if op in ("&", "inter"):
        return [x for x in a if x in b]
    if op in ("\\", "diff"):
        return [x for x in a if x not in b]
    return [x for x in a if x not in b] + [x for x in b if x not in a]


def shown(a):
    return "{" + ", ".join(a) + "}" if a else "empty"


def choose(n, k):
    return sum(1 for _ in combinations(range(n), k))


def family(base, fixed, sizes, proper, drop):
    """Mọi tập gồm `fixed` và vài phần tử của `base`; số tập đếm theo số phần tử."""
    whole, by, steps = len(base) + len(fixed), {}, []
    want = range(whole + 1) if sizes is None else [int(x) for x in listed(sizes)]
    for k in want:
        n = 0 if k < len(fixed) or k > whole else choose(len(base), k - len(fixed))
        if proper and k == whole or "lower" in drop and k == len(fixed) or "upper" in drop and k == whole:
            n = 0
        by[k] = n
    total = sum(by.values())
    sets = None
    if total <= 64:
        sets = [[x for x in whole_order(base, fixed) if x in fixed or x in more]
                for k in want if by[k] for more in combinations(base, k - len(fixed))]
    return by, total, sets


ORDER = []


def whole_order(base, fixed):
    return [x for x in ORDER if x in base or x in fixed]


def solve(elements=None, rule=None, domain=None, op=None, sets=None, where=None, universe=None, powerset_of=None, sizes=None, contains=None,
          avoids=None, proper_only=None, lower_set=None, upper_set=None, open_ends=None, expr=None, sort=None):
    steps, out = [], dict.fromkeys(FIELDS, NO)
    if powerset_of is not None or lower_set is not None:
        if powerset_of is not None:
            top, low = one_set(powerset_of, None, []), listed(contains or "")
            off = listed(avoids or "")
            bad(any(x not in top for x in low + off))
            bad(any(x in off for x in low))
            drop, bare = (), [x for x in top if x not in low and x not in off]
            proper = proper_only == "true" and not off
        else:
            top, low, proper = one_set(upper_set, None, []), one_set(lower_set, None, []), False
            bad(any(x not in top for x in low))
            drop = {"both": ("lower", "upper"), None: (), "none": ()}.get(open_ends, (open_ends,))
            bare = [x for x in top if x not in low]
        ORDER[:] = top
        by, total, got = family(bare, low, sizes, proper, drop)
        out |= {"size": str(total), "power-count": str(total), "is-empty": text(total == 0), "groups": ", ".join(f"{k}: {v}" for k, v in by.items())}
        if got is not None:
            out["elements"] = out["subsets"] = ", ".join("{" + ", ".join(x) + "}" if x else "{}" for x in got) or "empty"
        out["steps"] = ", ".join(f"{k}: C({len(bare)}, {k - len(low)}) = {choose(len(bare), k - len(low))}" for k, v in by.items() if v) or "none"
        return out
    space = None if universe is None else listed(universe)
    if elements is not None:
        got = listed(elements)
    elif rule is not None:
        got, sign = [], re.search(r"[<>=|]", rule.replace("abs", ""))
        names = set(re.findall(r"(?<![A-Za-z])[a-z](?![A-Za-z(])", rule))
        bad(len(names) != 1)
        var = names.pop()
        for x in listed(domain):
            if sign:
                ok = holds(rule, {var: x})
                steps.append(f"{x}: {'yes' if ok else 'no'}")
                got += [x] if ok else []
            else:
                bad(value(x) is None)
                y = text(function(rule, (var,))(value(x)))
                steps.append(f"{x}: {y}")
                got += [y] if y not in got else []
    elif expr is not None:
        got = one_set(expr, space, steps)
    else:
        parts = [one_set(x, None, []) for x in split(sets)]
        if op == "comp":
            bad(len(parts) != 1 or space is None or any(x not in space for x in parts[0]))
            got = [x for x in space if x not in parts[0]]
            steps.append(f"{shown(parts[0])}' = {shown(got)}")
        elif op == "cartesian":
            bad(len(parts) < 2)
            n = 1
            for p in parts:
                n *= len(p)
            bad(n > 400)
            got = [f"({', '.join(p)})" for p in product(*parts)]
            steps.append(f"{'*'.join(str(len(p)) for p in parts)} = {n}")
        else:
            bad(len(parts) < 2)
            got, name = parts[0], {"union": " U ", "inter": " & ", "diff": " \\ ", "symdiff": " + "}[op]
            for b in parts[1:]:
                a, got = got, combine(op, got, b)
                steps.append(f"{shown(a)}{name}{shown(b)} = {shown(got)}")
        if where is not None:
            keep = []
            for x in got:
                if op == "cartesian":
                    cut = split(x[1:-1])
                    ok = holds(where, dict(zip("abcd", cut)))
                else:
                    ok = holds(where, {"x": x})
                keep += [x] if ok else []
            got = keep
    got = order(got, sort)
    n = len(got)
    out |= {"elements": ", ".join(got) or "empty", "size": str(n), "power-count": str(2 ** n), "is-empty": text(n == 0),
            "groups": ", ".join(f"{k}: {choose(n, k)}" for k in range(n + 1)) if n <= 16 else NO, "steps": ", ".join(steps) or "none"}
    if n <= 6:
        out["subsets"] = ", ".join("{" + ", ".join(c) + "}" for k in range(n + 1) for c in combinations(got, k))
    vals = [value(x) for x in got]
    if n and None not in vals:
        out |= {"sum": text(sum(vals)), "min": text(min(vals)), "max": text(max(vals))}
    return out


def keys(inputs):
    return ", ".join(f"{k.replace('_', '-')} = {{{v}}}" for k, v in inputs.items())


EDGE = [
    {"elements": "1, 2, 3"}, {"elements": "3, 1, 2, 3", "sort": "ascending"}, {"elements": "c, a, 5, 2", "sort": "descending"}, {"elements": "2..6"}, {"elements": "1/2, 0.5, 2"},
    {"elements": "{}"}, {"elements": "1..12"}, {"elements": "x, y, z"},
    {"rule": "x^2 < 10", "domain": "-5..5"}, {"rule": "2n + 1", "domain": "0..4"}, {"rule": "3 | n", "domain": "1..20"}, {"rule": "n^2", "domain": "-2..2"},
    {"rule": "x^2 - 3x + 2 = 0", "domain": "0..5"}, {"rule": "a + b", "domain": "0..5"},
    {"op": "union", "sets": "{1, 2}, {2, 3}"}, {"op": "inter", "sets": "{1, 2, 4}, {2, 4, 5}, {4}"}, {"op": "diff", "sets": "{1, 2}, {2, 3}"}, {"op": "symdiff", "sets": "{1, 2}, {2, 3}"},
    {"op": "cartesian", "sets": "{1, 2}, {a, b}"}, {"op": "cartesian", "sets": "{1..4}, {1..4}", "where": "a + b = 5"}, {"op": "union", "sets": "{1, 2}, {5, 8}", "where": "x > 1"},
    {"op": "inter", "sets": "{1}, {2}"}, {"op": "union", "sets": "{1}"}, {"op": "comp", "sets": "{1, 2}", "universe": "{1, 2, 3, 4}"}, {"op": "comp", "sets": "{1, 9}", "universe": "{1, 2, 3, 4}"},
    {"powerset_of": "{a, b, c}"}, {"powerset_of": "{a, b, c, d}", "sizes": "2"}, {"powerset_of": "{1..5}", "contains": "{1}", "avoids": "{2}"}, {"powerset_of": "{1..10}", "sizes": "3, 4"},
    {"powerset_of": "{1, 2, 3}", "proper_only": "true"}, {"powerset_of": "{1, 2}", "contains": "{5}"}, {"powerset_of": "{1..20}"},
    {"lower_set": "{1}", "upper_set": "{1, 2, 3}"}, {"lower_set": "{1}", "upper_set": "{1..5}", "sizes": "3"}, {"lower_set": "{1, 2}", "upper_set": "{1, 2, 3, 4}", "open_ends": "both"},
    {"lower_set": "{1}", "upper_set": "{1, 2, 3}", "open_ends": "upper"}, {"lower_set": "{7}", "upper_set": "{1, 2, 3}"},
    {"expr": "({1, 2} U {3}) \\ {1}"}, {"expr": "{1, 2}' & {2, 3, 4}", "universe": "{1..5}"}, {"expr": "{1, 2}'"}, {"expr": "{1, 2} & {3}"},
]
EXAMPLES = [
    ({"op": "union", "sets": "{1, 2}, {2, 3}"}, {"elements": "1, 2, 3", "size": "3", "power-count": "8", "groups": "0: 1, 1: 3, 2: 3, 3: 1"}),
    ({"powerset_of": "{a, b, c, d}", "sizes": "2"}, {"size": "6", "subsets": "{a, b}, {a, c}, {a, d}, {b, c}, {b, d}, {c, d}"}),
    ({"lower_set": "{1, 2}", "upper_set": "{1, 2, 3, 4}", "open_ends": "both"}, {"subsets": "{1, 2, 3}, {1, 2, 4}", "size": "2"}),
    ({"op": "cartesian", "sets": "{1..4}, {1..4}", "where": "a + b = 5"}, {"elements": "(1, 4), (2, 3), (3, 2), (4, 1)"}),
]


def some(rng):
    def one(n=6):
        return "{" + ", ".join(map(str, rng.sample(range(-2, 9), rng.randint(1, n)))) + "}"
    a = rng.randint(1, 4)
    return rng.choice([
        {"op": rng.choice(["union", "inter", "diff", "symdiff"]), "sets": f"{one()}, {one()}", "sort": rng.choice(["none", "ascending", "descending"])},
        {"expr": f"({one()} {rng.choice('U&')} {one()}) \\ {one(3)}"}, {"op": "cartesian", "sets": f"{one(4)}, {one(4)}", "where": rng.choice(["a < b", "a != b", f"a + b <= {a}"])},
        {"rule": f"x^2 - {a}x <= {rng.randint(0, 9)}", "domain": "-6..6"}, {"powerset_of": f"{{1..{a + 2}}}", "sizes": str(rng.randint(1, 3))},
        {"lower_set": "{1}", "upper_set": f"{{1..{a + 1}}}", "open_ends": rng.choice(["none", "lower", "upper", "both"])}])


cases = make_cases(EDGE, some, 100)

if __name__ == "__main__":
    cli(sys.modules[__name__])
