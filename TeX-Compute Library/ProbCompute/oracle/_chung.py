"""Phần dùng chung của các oracle fastprob: đọc số, danh sách, điều kiện."""
import re
import sys
from fractions import Fraction as Fr
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from oracle import Fail  # noqa: E402

NO = "undefined"


def bad(test=True):
    if test:
        raise Fail("bad-input")


def text(v):
    if isinstance(v, bool):
        return "true" if v else "false"
    if isinstance(v, (Fr, int)):
        return str(Fr(v))
    return v if isinstance(v, str) else f"{v:.10g}"


def row(vs):
    return ", ".join(text(v) for v in vs)


def parts(s, mark=","):
    return [x.strip() for x in str(s).split(mark)]


def num(s):
    try:
        return Fr(str(s).replace(" ", ""))
    except (ValueError, ZeroDivisionError):
        raise Fail("bad-input") from None


def whole(s, lo, hi):
    bad(not re.fullmatch(r"-?\d{1,8}", str(s).strip()))
    bad(not lo <= int(s) <= hi)
    return int(s)


def pairs(s):
    out = [parts(x, ":") for x in parts(s)]
    bad(any(len(x) != 2 for x in out))
    return out


def prob(s):
    v = num(s)
    bad(not 0 <= v <= 1)
    return v


def system(vals):
    """Các xác suất có tổng bằng 1; auto là phần còn lại."""
    bad(vals.count("auto") > 1)
    got = [None if v == "auto" else prob(v) for v in vals]
    rest = 1 - sum(v for v in got if v is not None)
    bad(rest < 0 or (None not in got and rest != 0))
    return [rest if v is None else v for v in got]


def split(s, word):
    out, depth, last, i = [], 0, 0, 0
    while i < len(s):
        depth += {"(": 1, ")": -1}.get(s[i], 0)
        if depth == 0 and s.startswith(word, i):
            out.append(s[last:i])
            last = i = i + len(word)
            continue
        i += 1
    return out + [s[last:]]


def holds(cond, env):
    """Điều kiện cond với giá trị env của các chữ; tên không có trong env là một từ."""
    s = re.sub(r"\s+or\s+|\|+", ";", str(cond))
    s = re.sub(r"\s+and\s+|&+", ",", s)
    return _any(re.sub(r"\bnot\b", "@", s), env)


def _any(s, env):
    got = split(s, ";")
    if len(got) > 1:
        return any([_any(x, env) for x in got])
    got = split(s, ",")
    if len(got) > 1:
        return all([_any(x, env) for x in got])
    s = s.strip()
    bad(not s)
    if s[0] == "@":
        return not _any(s[1:], env)
    if s[0] == "(" and s[-1] == ")" and all(s[:i].count("(") > s[:i].count(")") for i in range(1, len(s))):
        return _any(s[1:-1], env)
    side = re.split(r"(<=|>=|!=|==|=|<|>)", s)
    if len(side) == 1:
        bad(s not in env)
        return env[s] == 1
    return all([_relation(side[i], side[i + 1], side[i + 2], env) for i in range(0, len(side) - 2, 2)])


def _relation(a, op, b, env):
    a, b = a.strip(), b.strip()
    op = "==" if op == "=" else op
    known = {"abs", "min", "max", "mod"}
    names = re.findall(r"[^\W\d][\w-]*", a + " " + b) if not (a in env and b in env) else []
    if any(n not in env and n not in known for n in names) or any(isinstance(env.get(x), str) for x in (a, b)):
        x, y = str(env.get(a, a)), str(env.get(b, b))
        return {"==": x == y, "!=": x != y}[op]
    calc = {**env, "abs": abs, "min": min, "max": max, "mod": lambda x, y: x - y * (x // y)}
    ready = [re.sub(r"(\d+(?:\.\d+)?)", r"Fr('\1')", x.replace("^", "**")) for x in (a, b)]
    return eval(f"({ready[0]}) {op} ({ready[1]})", {"__builtins__": {}, "Fr": Fr}, calc)  # noqa: S307


def keys(inputs):
    return ", ".join(f"{k} = {{{v}}}" for k, v in inputs.items())


def make_cases(edge, some, limit=200):
    def cases(rng, count):
        out = list(edge)
        while len(out) < min(count, limit):
            out.append(some(rng))
        return out
    return cases


def share(rng, n):
    """n xác suất hữu tỉ dương có tổng bằng 1."""
    w = [rng.randint(1, 9) for _ in range(n)]
    return [Fr(x, sum(w)) for x in w]
