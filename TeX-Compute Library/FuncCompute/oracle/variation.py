"""Oracle của Variation (fastfunc). Viết từ định nghĩa toán, không từ mã TeX (luật T11).

Bảng được đổi thành các khoảng mở, mỗi khoảng có chiều, giới hạn ở đầu trái và
ở đầu phải, cùng tập giá trị đạt được tại các mốc. Hàm đơn điệu thực sự trên
từng khoảng nên mọi trường suy ra từ các giới hạn và các giá trị ấy.
Số hữu tỉ tính đúng bằng phân số, số còn lại tính với 60 chữ số.
"""
import re
import sys
from decimal import Decimal, InvalidOperation, getcontext
from fractions import Fraction
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from oracle import Fail, cli, rat_val  # noqa: E402

OBJECT = "Variation"
COMMAND = "CalcSolveVariation"
FIELDS = ["monotonic", "extrema", "asymptotes", "range-min", "range-max"]
NONE = "undefined"
SAME = Decimal("1e-40")
REAL = {"sqrt": lambda v: Decimal(v).sqrt(), "exp": lambda v: Decimal(v).exp(), "ln": lambda v: Decimal(v).ln(),
        "e": Decimal(1).exp(), "pi": Decimal("3.14159265358979323846264338327950288419716939937510582097494")}
getcontext().prec = 60


class _Num:
    """Một số đã nhập: giá trị để so sánh và chữ để in."""

    def __init__(self, text):
        text = text.strip()
        self.end = {"+inf": 1, "+infinity": 1, "-inf": -1, "-infinity": -1}.get(text, 0)
        if self.end:
            self.worth, self.text = Decimal("Infinity") * self.end, "+infinity" if self.end > 0 else "-infinity"
            return
        code = re.sub(r"(?<![\w.])(\d+(?:\.\d+)?)(?=[a-z(])", r"\1*", text).replace("^", "**")
        names = set(re.findall(r"[A-Za-z_]+", code))
        if not text or names - set(REAL) or not re.fullmatch(r"[\w\s.+*/()-]+", code):
            raise Fail("bad-input")
        try:
            if not names:
                exact = self._eval(code, Fraction)
                if isinstance(exact, (int, Fraction)):
                    self.worth, self.text = Decimal(exact.numerator) / exact.denominator, rat_val(exact)
                    return
            self.worth, self.text = Decimal(self._eval(code, Decimal)), text
        except (ArithmeticError, InvalidOperation, SyntaxError, TypeError, ValueError) as exc:
            raise Fail("bad-input") from exc

    @staticmethod
    def _eval(code, kind):
        code = re.sub(r"\d+(?:\.\d+)?", lambda m: f"N('{m[0]}')", code)
        return eval(code, {"__builtins__": {}, "N": kind, **REAL})

    def __eq__(self, other):
        return self.worth == other.worth or not (self.end or other.end) and abs(self.worth - other.worth) < SAME

    def __lt__(self, other):
        return self != other and self.worth < other.worth


def _need(ok):
    if not ok:
        raise Fail("bad-input")


def _items(text):
    return [part.strip() for part in str(text).split(",")]


def _read_signs(text, count):
    """Dấu trên từng khoảng, và dấu ghi tại mốc giữa: {chỉ số mốc: '0' hoặc '|'}."""
    signs, marks = [], {}
    for item in _items(text):
        if item in ("+", "-"):
            signs.append(item)
        else:
            _need(item in ("0", "|") and signs and len(signs) not in marks)
            marks[len(signs)] = item
    _need(len(signs) == count and count not in marks)
    return signs, marks


def _read_place(text, place, first, last):
    """(giới hạn trái, giới hạn phải, giá trị tại mốc); phần không có là None."""
    sides = [side.strip() for side in text.split("|")]
    if len(sides) == 1:
        value = _Num(sides[0])
        holds = not place.end and not value.end
        return None if first else value, None if last else value, value if holds else None
    _need(len(sides) == 2 and not place.end)
    _need(bool(sides[0]) != first and bool(sides[1]) != last)
    return _Num(sides[0]) if sides[0] else None, _Num(sides[1]) if sides[1] else None, None


def solve(at, signs, values, var="x"):
    places, cells = [_Num(t) for t in _items(at)], _items(values)
    last = len(places) - 1
    _need(last >= 1 and len(cells) == last + 1)
    _need(all(a < b for a, b in zip(places, places[1:])))  # vô cực chỉ đứng được ở hai đầu
    _need(places[0].end <= 0 <= places[-1].end)
    signs, marks = _read_signs(signs, last)
    rows = [_read_place(t, p, i == 0, i == last) for i, (t, p) in enumerate(zip(cells, places))]
    _need(all(rows[i][2] is not None for i, mark in marks.items() if mark == "0"))
    for sign, start, stop in zip(signs, rows, rows[1:]):
        _need(start[1] < stop[0] if sign == "+" else stop[0] < start[1])

    runs = {"+": [], "-": []}
    for i, sign in enumerate(signs):
        if i and signs[i - 1] == sign and rows[i][2] is not None:
            runs[sign][-1][1] = places[i + 1].text
        else:
            runs[sign].append([places[i].text, places[i + 1].text])
    parts = [f"{name}: " + ", ".join(f"({a}, {b})" for a, b in runs[sign])
             for sign, name in (("+", "increasing"), ("-", "decreasing")) if runs[sign]]
    extrema = [f"({places[i].text}, {rows[i][2].text})" for i in range(1, last)
               if rows[i][2] is not None and signs[i - 1] != signs[i]]
    lines = [f"{var} = {p.text}" for p, row in zip(places, rows)
             if not p.end and any(side is not None and side.end for side in row[:2])]
    level = []
    for place, limit in ((places[0], rows[0][1]), (places[-1], rows[-1][0])):
        if place.end and not limit.end and limit not in level:
            level.append(limit)
    limits = [side for row in rows for side in row[:2] if side is not None]
    held = [row[2] for row in rows if row[2] is not None]

    def reached(top):
        return next((h.text for h in held if not any(h < v if top else v < h for v in limits)), NONE)

    return {
        "monotonic": "; ".join(parts),
        "extrema": ", ".join(extrema) or NONE,
        "asymptotes": ", ".join(lines + [f"y = {v.text}" for v in level]) or NONE,
        "range-min": reached(False),
        "range-max": reached(True),
    }


def keys(inputs):
    return ", ".join(f"{k} = {{{v}}}" for k, v in inputs.items())


def _table(at, signs, values, **more):
    return {"at": at, "signs": signs, "values": values, **more}


EDGE = [
    _table("-inf, 0, 2, +inf", "-, +, -", "+inf, -1, 3, -inf"),
    _table("-inf, 1, +inf", "-, -", "2, -inf | +inf, 2"),
    _table("-inf, 0, +inf", "-, |, +", "+inf, 0, +inf"),
    _table("-inf, 0, +inf", "+, 0, +", "-inf, 0, +inf"),
    _table("0, 5/3, 5", "+, -", "0, 2000/27, 0"),
    _table("0, 1", "+", "0, 1"),
    _table("0, 1", "-", "| 1, 0 |"),
    _table("0, 1, +inf", "-, +", "+inf, 2, +inf"),
    _table("-1, 1", "+", "| -inf, +inf |"),
    _table("-inf, 0, +inf", "+, -", "0, +inf, 0"),                # 1/x^2: một vô cực cho cả hai phía
    _table("-inf, 0, +inf", "+, |, -", "0, +inf, 0"),
    _table("-inf, 0, 2, +inf", "+, -, +", "0, 3, 0, +inf"),       # giá trị 0 đạt tại 2 dù ở -inf chỉ là giới hạn
    _table("0, 1, 2", "+, +", "0, 1 | 2, 3"),
    _table("0, 1, 2", "+, -", "0, 5 | 5, 1"),                     # điểm bị khuyết: không có cực đại
    _table("-inf, +inf", "+", "-1, 1"),
    _table("-inf, -sqrt(2), 0, sqrt(2), +inf", "-, +, -, +", "+inf, -4, 0, -4, +inf"),
    _table("0, pi/2, pi", "+, 0, -", "0, 1, 0"),
    _table("0, 902.5, 1000", "+, -", "-1.5, 2.25, 1/3"),
    _table("-inf, 3, +inf", "+, +", "-inf, 2, +inf", var="t"),
    _table("-inf, 1, +inf", "-, -", "2, -inf | +inf, 3", var="t"),
    _table("-1000000000000, 0, 1/1000000000000", "-, +", "1000000000000, 0, 1/1000000000000"),
    # Bảng sai: phải báo bad-input.
    _table("0", "+", "0"),
    _table("0, 2, 1", "+, -", "0, 1, 0"),
    _table("0, 1, 1", "+, -", "0, 1, 0"),
    _table("-inf, +inf, 3", "+, -", "0, 1, 0"),
    _table("+inf, 3", "+", "0, 1"),
    _table("0, 1, 2", "+", "0, 1, 0"),
    _table("0, 1, 2", "+, -, +", "0, 1, 0"),
    _table("0, 1, 2", "+, -", "0, 1"),
    _table("0, 1, 2", "+, *, -", "0, 1, 0"),
    _table("0, 1, 2", "0, +, -", "0, 1, 0"),
    _table("0, 1, 2", "+, 0, 0, -", "0, 1, 0"),
    _table("0, 1, 2", "+, -, 0", "0, 1, 0"),
    _table("0, 1, 2", "+, +", "0, 1, 0"),
    _table("0, 1, 2", "+, -", "0, 0, -1"),
    _table("-inf, 0, +inf", "+, -", "+inf, +inf, 0"),
    _table("-inf, 1, +inf", "-, 0, -", "2, -inf | +inf, 2"),
    _table("-inf, 0, +inf", "+, 0, -", "0, +inf, 0"),
    _table("-inf, 0, +inf", "+, -", "| 0, 1, 0"),
    _table("-inf, 0, +inf", "+, -", "0, 1, 0 |"),
    _table("0, 1, 2", "+, -", "0 |, 1, 0"),
    _table("0, 1, 2", "+, -", "0, 1 |, 0"),
    _table("0, 1, 2", "+, -", "0, 1 | 2 | 3, 0"),
    _table("0, a, 2", "+, -", "0, 1, 0"),
    _table("0, 1, 2", "+, -", "0, m, 0"),
]

# Ví dụ tính tay: --self-test so solve() với chúng.
EXAMPLES = [
    (EDGE[0], {"monotonic": "increasing: (0, 2); decreasing: (-infinity, 0), (2, +infinity)", "extrema": "(0, -1), (2, 3)",
               "asymptotes": NONE, "range-min": NONE, "range-max": NONE}),
    (EDGE[1], {"monotonic": "decreasing: (-infinity, 1), (1, +infinity)", "extrema": NONE, "asymptotes": "x = 1, y = 2",
               "range-min": NONE, "range-max": NONE}),
    (EDGE[2], {"monotonic": "increasing: (0, +infinity); decreasing: (-infinity, 0)", "extrema": "(0, 0)", "range-min": "0", "range-max": NONE}),
    (EDGE[3], {"monotonic": "increasing: (-infinity, +infinity)", "extrema": NONE, "asymptotes": NONE}),
    (EDGE[4], {"extrema": "(5/3, 2000/27)", "range-min": "0", "range-max": "2000/27"}),
    (EDGE[6], {"monotonic": "decreasing: (0, 1)", "range-min": NONE, "range-max": NONE}),
    (EDGE[7], {"extrema": "(1, 2)", "asymptotes": "x = 0", "range-min": "2", "range-max": NONE}),
    (EDGE[8], {"asymptotes": "x = -1, x = 1"}),
    (EDGE[9], {"monotonic": "increasing: (-infinity, 0); decreasing: (0, +infinity)", "extrema": NONE, "asymptotes": "x = 0, y = 0"}),
    (EDGE[11], {"extrema": "(0, 3), (2, 0)", "asymptotes": "y = 0", "range-min": "0", "range-max": NONE}),
    (EDGE[12], {"monotonic": "increasing: (0, 1), (1, 2)", "range-min": "0", "range-max": "3"}),
    (EDGE[13], {"extrema": NONE, "range-min": "0", "range-max": NONE}),
    (EDGE[14], {"asymptotes": "y = -1, y = 1"}),
    (EDGE[15], {"extrema": "(-sqrt(2), -4), (0, 0), (sqrt(2), -4)", "range-min": "-4"}),
    (EDGE[19], {"asymptotes": "t = 1, y = 2, y = 3"}),
    *((table, "bad-input") for table in EDGE[21:]),
]


def _from_roots(rng):
    """Bảng của một đa thức: đạo hàm cho bằng các nghiệm hữu tỉ, kể cả nghiệm bội chẵn."""
    roots = {Fraction(rng.randint(-8, 8), rng.choice([1, 1, 2, 3])): rng.choice([1, 1, 1, 2]) for _ in range(rng.randint(1, 4))}
    spots, slope = sorted(roots), [Fraction(rng.choice([-3, -2, -1, 1, 2, 3]))]
    for root, times in roots.items():
        for _ in range(times):
            slope = [a - root * b for a, b in zip([0, *slope], [*slope, 0])]
    func = [Fraction(rng.randint(-5, 5)), *(c / (i + 1) for i, c in enumerate(slope))]

    def worth(p, x):
        return sum(c * x ** i for i, c in enumerate(p))

    if rng.random() < 0.3:
        ends = [spots[0] - 1, spots[-1] + Fraction(3, 2)]
        places = [ends[0], *spots, ends[1]]
        at, values = [rat_val(p) for p in places], [rat_val(worth(func, p)) for p in places]
    else:
        ends = [spots[0] - 1, spots[-1] + 1]
        left, right = worth(slope, ends[0]) > 0, worth(slope, ends[1]) > 0
        at = ["-inf", *map(rat_val, spots), "+inf"]
        values = ["-inf" if left else "+inf", *(rat_val(worth(func, p)) for p in spots), "+inf" if right else "-inf"]
    grid = [ends[0], *spots, ends[1]]
    signs = ["+" if worth(slope, (a + b) / 2) > 0 else "-" for a, b in zip(grid, grid[1:])]
    return at, signs, values


def _from_levels(rng):
    """Bảng dựng dần từ trái sang phải, có vạch kép, vô cực và đầu mở."""
    count = rng.randint(2, 6)
    spot, at = Fraction(rng.randint(-9, 0)), []
    for _ in range(count):
        at.append(rat_val(spot))
        spot += Fraction(rng.randint(1, 9), rng.choice([1, 2, 5]))
    low, high = rng.random() < 0.4, rng.random() < 0.4
    at[0], at[-1] = "-inf" if low else at[0], "+inf" if high else at[-1]

    def level():
        return Fraction(rng.randint(-20, 20), rng.choice([1, 1, 2, 3]))

    def show(v):
        return v if isinstance(v, str) else rat_val(v)

    now = rng.choice([level(), level(), "-inf", "+inf"])
    values = [("| " if not low and rng.random() < 0.3 else "") + show(now)]
    signs = []
    for i in range(1, count):
        up = now == "-inf" or now != "+inf" and rng.random() < 0.5
        if rng.random() < 0.25:
            left = "+inf" if up else "-inf"
        else:
            step = Fraction(rng.randint(1, 15), rng.choice([1, 2, 3]))
            left = (level() if isinstance(now, str) else now) + (step if up else -step)
        signs.append("+" if up else "-")
        if i == count - 1:
            values.append(show(left) + (" |" if not high and rng.random() < 0.3 else ""))
        elif isinstance(left, str) or rng.random() < 0.3:
            now = rng.choice([level(), "-inf", "+inf"])
            values.append(show(left) if now == left and rng.random() < 0.5 else f"{show(left)} | {show(now)}")
        else:
            now = left
            values.append(show(now))
    return at, signs, values


def _broken(rng, at, signs, values):
    """Làm hỏng đúng một chỗ của một bảng đúng."""
    at, signs, values = list(at), list(signs), list(values)
    i, kind = rng.randrange(len(signs)), rng.randrange(4)
    if kind == 0:
        signs[i] = "-" if signs[i] == "+" else "+"
    elif kind == 1:
        at[i], at[i + 1] = at[i + 1], at[i]
    elif kind == 2:
        values.pop(i)
    else:
        signs.append("+")
    return at, signs, values


def cases(rng, count):
    out = list(EDGE)
    while len(out) < min(count, 160):
        at, signs, values = rng.choice([_from_roots, _from_levels])(rng)
        if rng.random() < 0.15:
            at, signs, values = _broken(rng, at, signs, values)
        elif rng.random() < 0.4:   # ghi rõ dấu tại các mốc giữa
            marked = signs[:1]
            for sign, value in zip(signs[1:], values[1:]):
                marked += [rng.choice("0|") if "|" not in value and "inf" not in value else "|", sign]
            signs = marked
        out.append(_table(", ".join(at), ", ".join(signs), ", ".join(values), **({"var": "t"} if rng.random() < 0.15 else {})))
    return out


if __name__ == "__main__":
    cli(sys.modules[__name__])
