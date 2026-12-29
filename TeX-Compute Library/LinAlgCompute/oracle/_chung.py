"""Phần dùng chung của các oracle fastlinalg: đọc biểu thức bậc nhất, viết số và tổng."""
import re
import sys
from fractions import Fraction as Fr
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from oracle import Fail  # noqa: E402

NO = "undefined"
NAME = r"[A-Za-z](?:_?\d+)?"


def bad(test=True):
    if test:
        raise Fail("bad-input")


def text(v):
    if isinstance(v, bool):
        return "true" if v else "false"
    return str(v)


def row(vs):
    return ", ".join(text(v) for v in vs)


def pt(p):
    return f"({p[0]}, {p[1]})"


def number(s):
    s = str(s).replace(" ", "")
    bad(not re.fullmatch(r"[+-]?\d+(\.\d+)?(/\d+)?", s) or re.search(r"/0+$", s) is not None)
    top, _, low = s.partition("/")
    return Fr(top) / Fr(low or 1)


def items(s):
    out = [x.strip() for x in re.split(r",(?![^()]*\))", str(s))]
    bad(not all(out))
    return out


def names(s, given=None, param=None):
    if given:
        return items(given)
    return sorted({n for n in re.findall(NAME, s)} - {param})


class Poly(dict):
    """Đa thức nhiều ẩn: {(tên, ...): hệ số}."""

    def __add__(self, o):
        out = Poly(self)
        for k, v in o.items():
            out[k] = out.get(k, 0) + v
        return Poly({k: v for k, v in out.items() if v})

    def __neg__(self):
        return Poly({k: -v for k, v in self.items()})

    def __sub__(self, o):
        return self + -o

    def __pos__(self):
        return self

    def __mul__(self, o):
        out = Poly()
        for a, x in self.items():
            for b, y in o.items():
                out = out + Poly({tuple(sorted(a + b)): x * y})
        return out

    def __truediv__(self, o):
        bad(set(o) != {()})
        return Poly({k: v / o[()] for k, v in self.items()})


def linear(s, unknowns, param=None):
    """{ẩn hoặc 1: (hệ số tự do, hệ số của tham số)}."""
    s = re.sub(r"\s", "", s)
    s = re.sub(r"(?<=[\w)])(?=\()|(?<=\))(?=\w)|(?<=\d)(?=[A-Za-z])|(?<=[A-Za-z])(?=[A-Za-z])", "*", s)
    known = {n: Poly({(n,): Fr(1)}) for n in [*unknowns, *([param] if param else [])]}
    code = re.sub(rf"{NAME}|\d+(?:\.\d+)?", lambda m: f"V('{m[0]}')" if m[0] in known else f"N('{m[0]}')", s)
    try:
        got = eval(code, {"V": known.get, "N": lambda t: Poly({(): number(t)} if number(t) else {}), "__builtins__": {}})
    except (SyntaxError, TypeError, ZeroDivisionError):
        bad()
    out = {n: [Fr(0), Fr(0)] for n in [*unknowns, 1]}
    for key, v in got.items():
        rest = [n for n in key if n != param]
        bad(len(rest) > 1 or len(key) - len(rest) > 1)
        out[rest[0] if rest else 1][len(key) - len(rest)] += v
    return out


def total(terms):
    """Tổng các (hệ số, tên): `1 - 2*x + y`."""
    out = ""
    for c, name in terms:
        if c:
            mark = ("-" if c < 0 else "") if not out else (" - " if c < 0 else " + ")
            out += mark + (str(abs(c)) if not name else name if abs(c) == 1 else f"{abs(c)}*{name}")
    return out or "0"


def grid(m, bar=0):
    def line(r):
        cut = [", ".join(map(str, r[:bar])), ", ".join(map(str, r[bar:]))] if 0 < bar < len(r) else [", ".join(map(str, r))]
        return " | ".join(cut)
    return "[" + "; ".join(line(r) for r in m) + "]"


def det(m):
    """Định thức theo hoán vị (khai triển theo hàng đầu)."""
    if not m:
        return Fr(1)
    return sum(((-1) ** j * m[0][j] * det([r[:j] + r[j + 1:] for r in m[1:]]) for j in range(len(m)) if m[0][j]), Fr(0))


def reduce(m, n, back=False):
    """Khử hàng trên n cột đầu; trả (ma trận, các cột trụ, lời ghi)."""
    m, cols, note = [list(r) for r in m], [], grid(m, n)

    def log(ops):
        nonlocal note
        if ops:
            note += f" => {', '.join(ops)} => {grid(m, n)}"

    def take(i, r, c):
        k = m[i][c] / m[r][c]
        if not k:
            return []
        m[i] = [x - k * y for x, y in zip(m[i], m[r])]
        return [f"R{i + 1} {'-' if k > 0 else '+'} {'' if abs(k) == 1 else f'{abs(k)} '}R{r + 1}"]

    for c in range(n):
        r = len(cols)
        good = [i for i in range(r, len(m)) if m[i][c]]
        if not good:
            continue
        cols.append(c)
        if good[0] != r:
            m[r], m[good[0]] = m[good[0]], m[r]
            log([f"R{r + 1} <-> R{good[0] + 1}"])
        log([o for i in range(r + 1, len(m)) for o in take(i, r, c)])
    if back:
        for r, c in reversed(list(enumerate(cols))):
            if m[r][c] != 1:
                k = 1 / m[r][c]
                m[r] = [x * k for x in m[r]]
                log([f"{k} R{r + 1}"])
            log([o for i in range(r) for o in take(i, r, c)])
    return m, cols, note


def keys(inputs):
    return ", ".join(f"{k} = {{{v}}}" for k, v in inputs.items())


def make_cases(edge, some, limit=200):
    def cases(rng, count):
        out = list(edge)
        while len(out) < min(count, limit):
            out.append(some(rng))
        return out
    return cases
