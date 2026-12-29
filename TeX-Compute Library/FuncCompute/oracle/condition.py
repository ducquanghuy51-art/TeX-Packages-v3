"""Oracle của Condition (fastfunc). Viết từ định nghĩa toán, không từ mã TeX (luật T11).

Với mỗi giá trị hữu tỉ của tham số, số nghiệm phân biệt của một đa thức được
đếm bằng dãy Sturm chính xác. Chỗ số nghiệm đổi được chia đôi tới khi hẹp, rồi
nhận lại thành phân số; giá trị ngay tại chỗ đổi được đếm riêng.
"""
import sys
from fractions import Fraction
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from oracle import Fail, cli, rat_val  # noqa: E402

OBJECT = "Condition"
COMMAND = "CalcSolveCondition"
FIELDS = ["condition", "intervals"]
REACH = 40


def _trim(p):
    while p and p[-1] == 0:
        p = p[:-1]
    return p


def _rest(p, q):
    p = list(p)
    while len(p) >= len(q):
        k = p[-1] / q[-1]
        for i, c in enumerate(q):
            p[len(p) - len(q) + i] -= k * c
        p.pop()
    return _trim(p)


def _count(p):
    """Số nghiệm thực phân biệt theo Sturm."""
    p = _trim([Fraction(c) for c in p])
    if len(p) < 2:
        return 0
    chain = [p, [i * c for i, c in enumerate(p)][1:]]
    while chain[-1]:
        chain.append([-c for c in _rest(chain[-2], chain[-1])])
    chain.pop()

    def changes(left):
        signs = [(q[-1] > 0) != (left and len(q) % 2 == 0) for q in chain]
        return sum(a != b for a, b in zip(signs, signs[1:]))

    return changes(True) - changes(False)


class _Two(dict):
    """Đa thức theo x và tham số: {(bậc x, bậc tham số): hệ số}."""

    @staticmethod
    def of(v):
        return v if isinstance(v, _Two) else _Two({(0, 0): Fraction(v)})

    def __add__(self, o, k=1):
        out = _Two(self)
        for key, c in _Two.of(o).items():
            out[key] = out.get(key, 0) + k * c
        return out

    def __sub__(self, o):
        return self.__add__(o, -1)

    def __mul__(self, o):
        out = _Two()
        for (i, j), c in self.items():
            for (p, q), d in _Two.of(o).items():
                out[i + p, j + q] = out.get((i + p, j + q), 0) + c * d
        return out

    def __truediv__(self, o):
        return self * (1 / Fraction(_Two.of(o)[0, 0]))

    def __pow__(self, n):
        out = _Two.of(1)
        for _ in range(n):
            out = out * self
        return out

    def __neg__(self):
        return self * -1

    __radd__, __rmul__ = __add__, __mul__

    def __rsub__(self, o):
        return _Two.of(o) - self

    def at(self, m):
        out = [Fraction(0)] * 9
        for (i, j), c in self.items():
            out[i] += c * m ** j
        return out


def _read(text, name):
    names = {"x": _Two({(1, 0): Fraction(1)}), name: _Two({(0, 1): Fraction(1)}), "__builtins__": {}}
    try:
        return _Two.of(eval(str(text).replace("^", "**"), names))
    except Exception as exc:
        raise Fail("bad-input") from exc


def _breaks(value):
    """Các chỗ giá trị đổi trên [-REACH, REACH], và giá trị trên từng phần."""
    spots, parts = [], []
    grid = [Fraction(i, 7) + Fraction(1, 1000) for i in range(-7 * REACH, 7 * REACH)]
    last = value(grid[0])
    parts.append(last)
    for a, b in zip(grid, grid[1:]):
        if value(b) == value(a):
            continue
        while b - a > Fraction(1, 10**9):
            mid = (a + b) / 2
            a, b = (mid, b) if value(mid) == value(a) else (a, mid)
        spots.append(((a + b) / 2).limit_denominator(500))
        parts.append(value(b + Fraction(1, 1000)))
    return spots, parts


def solve(kind, function, param, rhs="0", count="0", **_):
    f = _read(function, param) - _read(rhs, param)
    if kind == "extrema":
        f = _Two({(i - 1, j): i * c for (i, j), c in f.items() if i})
    want = int(count)

    def number(m):
        return _count(f.at(m))

    spots, parts = _breaks(number)
    good, parts = (lambda m: number(m) == want), [n == want for n in parts]
    sets, open_from = [], (None, False) if parts[0] else None
    for spot, after in zip(spots, parts[1:]):
        at = good(spot)
        if open_from is not None and at and after:
            continue
        if open_from is not None:
            sets.append((*open_from, spot, at))
        elif at and not after:
            sets.append((spot, True, spot, True))
        open_from = (spot, at) if after else None
    if open_from is not None:
        sets.append((*open_from, None, False))
    span, rule = [], []
    for a, ina, b, inb in sets:
        if a is not None and a == b:
            span.append("{" + rat_val(a) + "}")
            rule.append(f"{param} = {rat_val(a)}")
            continue
        low = "-infinity" if a is None else rat_val(a)
        high = "+infinity" if b is None else rat_val(b)
        span.append(f"{'[' if ina else '('}{low}, {high}{']' if inb else ')'}")
        less, more = "<=" if inb else "<", "<=" if ina else "<"
        if a is None and b is None:
            rule.append("all")
        elif a is None:
            rule.append(f"{param} {less} {high}")
        elif b is None:
            rule.append(f"{param} {'>=' if ina else '>'} {low}")
        else:
            rule.append(f"{low} {more} {param} {less} {high}")
    return {"condition": " or ".join(rule) or "none", "intervals": " U ".join(span) or "empty"}


def keys(inputs):
    return ", ".join(f"{k} = {{{v}}}" for k, v in inputs.items())


EDGE = [
    {"kind": "roots", "function": "x^3 - 3*x", "param": "m", "rhs": "m", "count": "3"},
    {"kind": "roots", "function": "x^3 - 3*x", "param": "m", "rhs": "m", "count": "2"},
    {"kind": "roots", "function": "x^4 - 2*x^2", "param": "m", "rhs": "m", "count": "4"},
    {"kind": "roots", "function": "x^4 - 2*x^2", "param": "m", "rhs": "m", "count": "2"},
    {"kind": "roots", "function": "x^2 - 2*m*x + m + 2", "param": "m", "count": "0"},
    {"kind": "extrema", "function": "x^3 - 3*x^2 + m*x", "param": "m", "count": "2"},
    {"kind": "extrema", "function": "x^4 + m*x^2 + 1", "param": "m", "count": "3"},
    {"kind": "roots", "function": "x^2 + 1", "param": "m", "count": "2"},
]

EXAMPLES = [
    (
        {"kind": "roots", "function": "x^3 - 3*x", "param": "m", "rhs": "m", "count": "3"},
        {"condition": "-2 < m < 2", "intervals": "(-2, 2)"},
    ),
    (
        {"kind": "extrema", "function": "x^4 + m*x^2 + 1", "param": "m", "count": "3"},
        {"condition": "m < 0", "intervals": "(-infinity, 0)"},
    ),
]


def cases(rng, count):
    out = list(EDGE)
    while len(out) < min(count, 40):
        a, b = rng.randint(-3, 3), rng.randint(-3, 3)
        kind = rng.randrange(3)
        if kind == 0:
            out.append({"kind": "roots", "function": f"x^2 + ({2 * a})*x", "param": "m", "rhs": f"m + ({b})",
                        "count": str(rng.randint(0, 2))})
        elif kind == 1:
            t = rng.randint(1, 2)
            out.append({"kind": "roots", "function": f"x^3 - {3 * t * t}*x + ({b})", "param": "m", "rhs": "m",
                        "count": str(rng.randint(1, 3))})
        else:
            out.append({"kind": "extrema", "function": f"x^3 + ({3 * a})*x^2 + m*x", "param": "m", "count": "2"})
    return out


if __name__ == "__main__":
    cli(sys.modules[__name__])
