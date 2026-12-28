"""Oracle của Function (fastfunc). Viết từ định nghĩa toán, không từ mã TeX (luật T11).

Biểu thức được đọc thành phân thức P/Q hệ số hữu tỉ chính xác; nghiệm, cực trị
và tiệm cận suy từ P, Q và đạo hàm, không quét lưới như bộ giải TeX.
"""
from fractions import Fraction
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from oracle import Fail, cli  # noqa: E402

OBJECT = "Function"
COMMAND = "CalcSolveFunction"
FIELDS = [
    "value", "domain", "symmetry", "inverse", "continuity",
    "differentiability", "roots", "extrema", "asymptotes", "param-condition",
]


def _fmt(x):
    v = round(float(x), 6)
    if v == 0:
        return "0"
    return f"{v:.6f}".rstrip("0").rstrip(".")


def _line(m, b):
    if float(_fmt(m)) == 0:
        return f"y = {_fmt(b)}"
    head = {"1": "x", "-1": "-x"}.get(_fmt(m), f"{_fmt(m)}*x")
    if float(_fmt(b)) == 0:
        return f"y = {head}"
    return f"y = {head} {'-' if b < 0 else '+'} {_fmt(abs(b))}"


def _trim(p):
    p = list(p)
    while p and p[-1] == 0:
        p.pop()
    return p


def _mul(p, q):
    out = [Fraction(0)] * max(0, len(p) + len(q) - 1)
    for i, a in enumerate(p):
        for j, b in enumerate(q):
            out[i + j] += a * b
    return _trim(out)


def _add(p, q, k=1):
    n = max(len(p), len(q))
    p, q = list(p) + [0] * (n - len(p)), list(q) + [0] * (n - len(q))
    return _trim(Fraction(a) + k * b for a, b in zip(p, q))


def _divmod(p, q):
    quo, rem = [Fraction(0)] * max(0, len(p) - len(q) + 1), list(p)
    while len(rem) >= len(q):
        k, c = len(rem) - len(q), rem[-1] / q[-1]
        quo[k] = c
        rem = _add(rem, [Fraction(0)] * k + [c * b for b in q], -1)
    return _trim(quo), rem


def _gcd(p, q):
    while q:
        p, q = q, _divmod(p, q)[1]
    return [c / p[-1] for c in p]


def _der(p):
    return _trim(i * c for i, c in enumerate(p) if i)


def _at(p, x):
    out = 0
    for c in reversed(p):
        out = out * x + c
    return out


def _zeros(p, lo=-5, hi=5):
    """Nghiệm thực khác nhau trên [lo, hi]: chặn bằng nghiệm của đạo hàm."""
    p = _trim(p)
    if len(p) < 2:
        return []
    p = _divmod(p, _gcd(p, _der(p)))[0]
    marks = [Fraction(lo), *_zeros(_der(p), lo, hi), Fraction(hi)]
    out = [m for m in (Fraction(lo), Fraction(hi)) if _at(p, m) == 0]
    for a, b in zip(marks, marks[1:]):
        if _at(p, a) * _at(p, b) < 0:
            for _ in range(60):
                m = (a + b) / 2
                if _at(p, a) * _at(p, m) <= 0:
                    b = m
                else:
                    a = m
            m = ((a + b) / 2).limit_denominator(10**14)
            near = m.limit_denominator(1000)
            out.append(near if _at(p, near) == 0 else m)
    return sorted(set(out))


class _Ratio:
    """Phân thức num/den chưa rút gọn, để giữ các điểm bị thủng."""

    def __init__(self, num, den=(1,)):
        self.num = _trim(Fraction(c) for c in num)
        self.den = _trim(Fraction(c) for c in den)

    @staticmethod
    def _of(v):
        return v if isinstance(v, _Ratio) else _Ratio([Fraction(v)])

    def __add__(self, o, k=1):
        o = self._of(o)
        if self.den == o.den:
            return _Ratio(_add(self.num, o.num, k), self.den)
        return _Ratio(_add(_mul(self.num, o.den), _mul(o.num, self.den), k), _mul(self.den, o.den))

    def __sub__(self, o):
        return self.__add__(o, -1)

    def __mul__(self, o):
        o = self._of(o)
        return _Ratio(_mul(self.num, o.num), _mul(self.den, o.den))

    def __truediv__(self, o):
        o = self._of(o)
        if not o.num:
            raise Fail("bad-input")
        return _Ratio(_mul(self.num, o.den), _mul(self.den, o.num))

    def __neg__(self):
        return self * -1

    def __pos__(self):
        return self

    def __pow__(self, n):
        out = _Ratio([1])
        for _ in range(int(n.num[0]) if isinstance(n, _Ratio) else int(n)):
            out = out * self
        return out

    __radd__ = __add__
    __rmul__ = __mul__

    def __rsub__(self, o):
        return self._of(o) - self

    def __rtruediv__(self, o):
        return self._of(o) / self


def _read(expr):
    try:
        got = eval(str(expr).replace("^", "**"), {"x": _Ratio([0, 1]), "__builtins__": {}})
    except Exception as exc:
        raise Fail("bad-input") from exc
    return _Ratio._of(got)


def solve(expr, range_spec=None, param=None):
    f = _read(expr)
    x0 = Fraction(str(param).strip()) if str(param or "").strip() else Fraction(0)
    den0 = _at(f.den, x0)
    common = _gcd(f.num, f.den) if f.num else [Fraction(1)]
    num, den = _divmod(f.num, common)[0], _divmod(f.den, common)[0]
    gaps, poles = _zeros(f.den), _zeros(den)

    def value(x):
        return _at(num, x) / _at(den, x)

    def mirror(sign):
        if any(-g not in gaps for g in gaps):
            return False
        flip = [c * (-1) ** i for i, c in enumerate(num)], [c * (-1) ** i for i, c in enumerate(den)]
        return _mul(num, flip[1]) == _mul([sign * c for c in flip[0]], den)

    slope = _add(_mul(_der(num), den), _mul(num, _der(den)), -1)
    extrema = []
    for r in _zeros(slope, -4, 4):
        step = Fraction(1, 10**6)
        if r not in gaps and _at(slope, r - step) * _at(slope, r + step) < 0:
            extrema.append(f"({_fmt(r)}, {_fmt(value(r))})")
    asym = [f"x = {_fmt(p)}" for p in poles]
    if len(den) > 1 and len(num) <= len(den) + 1:
        quo = [*_divmod(num, den)[0], 0, 0]
        asym.append(_line(quo[1], quo[0]))
    return {
        "value": _fmt(_at(f.num, x0) / den0) if den0 else "undefined",
        "domain": ", ".join(f"x != {_fmt(g)}" for g in gaps) or "R",
        "symmetry": "even" if mirror(1) else "odd" if mirror(-1) else "none",
        "inverse": "",
        "continuity": "discontinuous" if gaps else "continuous",
        "differentiability": "smooth",
        "roots": ", ".join(_fmt(r) for r in _zeros(num) if r not in gaps),
        "extrema": ", ".join(extrema),
        "asymptotes": ", ".join(asym),
        "param-condition": "",
    }


def keys(inputs):
    parts = [f"expr = {{{inputs['expr']}}}"]
    if inputs.get("param") is not None:
        parts.append(f"param = {inputs['param']}")
    return ", ".join(parts)


EDGE = [
    {"expr": "x^2 - 2*x", "param": "3"},
    {"expr": "x^2", "param": "2"},
    {"expr": "x^3", "param": "2"},
    {"expr": "x^3 - 3*x^2 - x + 3", "param": "1"},
    {"expr": "x^4 - 2*x^2", "param": "1"},
    {"expr": "(2*x - 1)/(x + 1)", "param": "0"},
    {"expr": "x + 1/x", "param": "0"},
    {"expr": "(x^2 - 1)/(x - 1)", "param": "0"},
    {"expr": "1/(x^2 + 1)", "param": "0"},
    {"expr": "1/(x^2 - 4)", "param": "2"},
    {"expr": "x/3", "param": "2"},
    {"expr": "7", "param": "2"},
]

EXAMPLES = [
    (
        {"expr": "x^2 - 2*x", "param": "3"},
        {
            "value": "3",
            "domain": "R",
            "symmetry": "none",
            "inverse": "",
            "continuity": "continuous",
            "differentiability": "smooth",
            "roots": "0, 2",
            "extrema": "(1, -1)",
            "asymptotes": "",
            "param-condition": "",
        },
    ),
    (
        {"expr": "(2*x - 1)/(x + 1)", "param": "0"},
        {
            "value": "-1",
            "domain": "x != -1",
            "symmetry": "none",
            "inverse": "",
            "continuity": "discontinuous",
            "differentiability": "smooth",
            "roots": "0.5",
            "extrema": "",
            "asymptotes": "x = -1, y = 2",
            "param-condition": "",
        },
    ),
]


def cases(rng, count):
    out = list(EDGE)
    while len(out) < count:
        a = rng.randint(-3, 3)
        b = rng.randint(-3, 3)
        c = rng.randint(-3, 3)
        x0 = rng.randint(-4, 4)
        if rng.random() < 0.25 and (a or b):
            d = rng.randint(-3, 3)
            e = f"(({a})*x + ({b}))/(x - ({d}))"
        else:
            e = f"({a})*x^2 + ({b})*x + ({c})"
        out.append({"expr": e, "param": str(x0)})
    return out


if __name__ == "__main__":
    cli(sys.modules[__name__])
