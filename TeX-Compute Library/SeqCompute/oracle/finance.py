"""Oracle của Finance (fastseq). Viết từ định nghĩa toán (luật T11).

Quy ước: mỗi kì của bài toán là một `period-unit`; lãi suất tính theo
`rate-unit`; lãi suất một kì là phần tỉ lệ của nó. Lãi nhập gốc sau mỗi
`compounding` (mặc định là mỗi kì). `round-to` làm tròn mọi số tiền ghi sổ.
"""
import math
import sys
from fractions import Fraction as Fr
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from _chung import NO, bad, keys, make_cases, num, row, text, whole  # noqa: E402
from oracle import cli  # noqa: E402

OBJECT = "Finance"
COMMAND = "SeqSolveFinance"
FIELDS = ["future-value", "present-value", "interest", "payment", "deposit", "real-value", "found-periods", "found-rate",
          "schedule", "effective-rate", "total-paid", "first-payment", "last-payment", "steps"]
MONTHS = {"year": 12, "half-year": 6, "quarter": 3, "month": 1}
EXACT = 24          # quá số kì này thì tính bằng số thập phân
LIMIT = 1200


def rounded(v, unit):
    """Làm tròn nửa lên, xa số 0."""
    if not unit:
        return v
    q = v / unit
    whole_part = math.floor(abs(q) + Fr(1, 2))
    return (whole_part if q >= 0 else -whole_part) * unit


def lasting(balance, i, unit, pay, begin, most):
    """Trả đều `pay` cho tới khi hết: các dòng (đầu kì, tiền trả, lãi, cuối kì)."""
    out = []
    while balance > 0 and len(out) < most:
        balance = soft(balance, len(out) + 1)
        due = balance if begin else balance + rounded(balance * i, unit)
        out.append(entry(balance, -min(pay, due), i, unit, begin) if pay < due else (balance, -due, due - balance, 0))
        bad(out[-1][3] >= balance)
        balance = out[-1][3]
    return out


def soft(b, j):
    """Từ dòng thứ 25 trở đi tính bằng số thập phân."""
    return b if j <= EXACT else float(b)


def entry(b, change, i, unit, begin):
    gain = rounded((b + change if begin else b) * i, unit)
    return b, change, gain, b + change + gain


def line(k, e, begin):
    b, change, gain, end = e
    sign = lambda v: ("- " if v < 0 else "+ ") + text(abs(v))  # noqa: E731
    middle = [sign(change), sign(gain)] if begin else [sign(gain), sign(change)]
    return f"{k}: {text(b)} {' '.join(middle)} = {text(end)}"


def level(i, n, begin):
    """Tổng giá trị cuối kì của n lần gửi 1 đồng."""
    total = n if not i else ((1 + i) ** n - 1) / i
    return total * (1 + i) if begin else total


def solve(**k):
    kind = k["kind"]
    P, r, T, pay, W = (num(k[x]) if x in k else None for x in ("principal", "rate", "threshold", "payment", "withdraw"))
    n = whole(k["periods"], 1, LIMIT) if "periods" in k else None
    unit = num(k.get("round-to", 0))
    bad(any(x is not None and x < 0 for x in (P, r, T, pay, W, unit)))
    base = k.get("rate-unit", "year")
    rate_m, per_m = MONTHS[base], MONTHS[k.get("period-unit", base)]
    comp = k.get("compounding", k.get("period-unit", base))
    begin = k.get("timing", "end") == "start"
    out = {x: NO for x in FIELDS}
    if kind.endswith("-goal") and kind != "savings-goal":
        kind = kind[:-5]
        bad(sum(x is None for x in (P, r, n)) != 1 or P == 0)
        P, r, n = goal(kind, P, r, n, T, comp, rate_m, per_m, out)
        if n in (0, "infinity"):
            return out
    # Lãi của một kì, và lãi suất thực của một năm.
    m = 1
    if kind != "compound":
        i = r * per_m / rate_m
        year = r * Fr(12, rate_m) if kind == "simple" else power(1 + i, Fr(12, per_m)) - 1
    elif comp == "continuous":
        i = math.exp(r * per_m / rate_m) - 1
        year = math.exp(r * 12 / rate_m) - 1
    else:
        bad(per_m % MONTHS[comp] != 0)
        m = per_m // MONTHS[comp]
        one = r * MONTHS[comp] / rate_m
        i, year = (1 + one) ** m - 1, power(1 + one, Fr(12, MONTHS[comp])) - 1
    out["effective-rate"] = text(year)
    if n is not None and n * m > EXACT and kind != "compound":
        i = float(i)
    if kind == "simple":
        rows = [entry(P, 0, i * j, unit, False) for j in range(1, n + 1)]
        out["steps"] = f"{text(P)} * (1 + {text(r * per_m / rate_m)} * {n}) = {text(rows[-1][3])}"
    elif kind == "compound":
        rows, b = [], P
        for j in range(1, n + 1):
            b = soft(b, j * m)
            rows.append(entry(b, 0, i, unit, False))
            b = rows[-1][3]
        shape = f"exp({text(r * per_m / rate_m * n)})" if comp == "continuous" else f"(1 + {text(one)})^{n * m}"
        out["steps"] = f"{text(P)} * {shape} = {text(b)}"
    else:
        rows, P, pay = flow(kind, k, P, T, pay, W, n, i, unit, begin, out)
        out["steps"] = ", ".join(line(j, e, begin) for j, e in enumerate(rows, 1))
    n, end = len(rows), rows[-1][3]
    out["schedule"] = row(e[3] for e in rows)
    if kind in ("simple", "compound", "savings", "savings-goal"):
        put = P + (n * pay if pay is not None else 0)
        out |= {"future-value": text(end), "deposit": text(put), "interest": text(end - put)}
        if pay is None:
            out["present-value"] = text(P)
        else:
            out |= {"present-value": text(end / (1 + (i if n <= EXACT else float(i))) ** n), "payment": text(pay)}
        if "inflation" in k:
            fall = 1 + num(k["inflation"])
            years = Fr(n * per_m, 12)
            out["real-value"] = text(end / (fall ** int(years) if years.denominator == 1 and isinstance(end, Fr) else float(fall) ** float(years)))
    else:
        paid = [-e[1] for e in rows]
        out |= {"present-value": text(P), "total-paid": text(sum(paid)), "interest": text(sum(paid) + end - P),
                "first-payment": text(paid[0]), "last-payment": text(paid[-1])}
        if end:
            out["future-value"] = text(end)
        if k.get("method") != "equal-principal":
            out["payment"] = text(paid[0])
    return out


def power(x, e):
    return x ** int(e) if e.denominator == 1 else float(x) ** float(e)


def goal(kind, P, r, n, T, comp, rate_m, per_m, out):
    """Tìm số còn thiếu để P thành T."""
    step = None if comp == "continuous" else MONTHS[comp]
    bad(kind == "compound" and step is not None and per_m % step != 0)

    def grown(rate, k, exact=True):
        if kind == "simple":
            return 1 + rate * per_m * k / rate_m
        if step is None:
            return math.exp(rate * per_m * k / rate_m)
        times = per_m * k // step
        return (1 + rate * step / rate_m) ** times if exact and times <= EXACT else float(1 + rate * step / rate_m) ** times

    if n is None:
        if P >= T:
            n = 0
        elif r == 0:
            n = "infinity"
        else:
            n = next((j for j in range(1, LIMIT + 1) if P * grown(r, j) >= T * (1 - Fr(1, 10**12))), "infinity")
        out["found-periods"] = str(n)
    elif P is None:
        P = T / grown(r, n)
    else:
        bad(T < P)
        if kind == "simple":
            r = (T / P - 1) / n * Fr(rate_m, per_m)
        elif step is None:
            r = math.log(T / P) / (n * per_m) * rate_m
        else:
            times = per_m * n // step
            r = (T / P - 1 if times == 1 else float(T / P) ** (1 / times) - 1) * Fr(rate_m, step)
        out["found-rate"] = text(r)
    return P, r, n


def flow(kind, k, P, T, pay, W, n, i, unit, begin, out):
    """Các dòng tiền của gửi góp, rút dần và vay."""
    if kind in ("savings", "savings-goal"):
        P = P or Fr(0)
        if kind == "savings-goal":
            bad((pay is None) == (n is None))
            if pay is None:
                pay = max(Fr(0), (T - P * (1 + i) ** n) / level(i, n, begin))
                pay = rounded(pay, unit)
            else:
                bad(T <= P)
        rows, b = [], P
        while len(rows) < n if n else b < T * (1 - Fr(1, 10**12)):
            bad(len(rows) >= LIMIT)
            b = soft(b, len(rows) + 1)
            rows.append(entry(b, pay, i, unit, begin))
            b = rows[-1][3]
        if n is None:
            out["found-periods"] = str(len(rows))
        return rows, P, pay
    if k.get("method") == "equal-principal":
        part, rows, b = rounded(P / n, unit), [], P
        for j in range(n):
            gain = rounded(b * i, unit)
            change = -(b if j == n - 1 else part) - gain
            rows.append((b, change, gain, b + change + gain))
            b = rows[-1][3]
        return rows, P, None
    known = W if kind == "annuity" else pay
    if kind == "loan" or known is None:
        bad(n is None)
        known = rounded(P * (1 + i) ** n / level(i, n, begin), unit)
        rows, b = [], P
        for j in range(n):
            due = b if begin else b + rounded(b * i, unit)
            rows.append(entry(b, -known, i, unit, begin) if j < n - 1 else (b, -due, due - b, 0))
            b = rows[-1][3]
        return rows, P, None
    rows = lasting(P, i, unit, known, begin, n or LIMIT)
    bad(not rows or (n is None and rows[-1][3] > 0))
    if n is None:
        out["found-periods"] = str(len(rows))
    return rows, P, None


EDGE = [
    {"kind": "simple", "principal": "1000", "rate": "6%", "periods": "3"},
    {"kind": "simple", "principal": "1000", "rate": "6%", "periods": "18", "period-unit": "month"},
    {"kind": "compound", "principal": "1000", "rate": "1/10", "periods": "3", "inflation": "3%"},
    {"kind": "compound", "principal": "1000", "rate": "8%", "periods": "2", "compounding": "quarter"},
    {"kind": "compound", "principal": "1000", "rate": "8%", "periods": "2", "compounding": "continuous", "inflation": "4%"},
    {"kind": "compound", "principal": "1000", "rate": "8%", "periods": "5", "period-unit": "month", "compounding": "year"},
    {"kind": "compound", "principal": "1000000", "rate": "7%", "periods": "30", "round-to": "1000"},
    {"kind": "savings", "payment": "100", "rate": "1/10", "periods": "3", "timing": "start"},
    {"kind": "savings", "payment": "100", "rate": "12%", "periods": "36", "period-unit": "month", "principal": "500"},
    {"kind": "annuity", "principal": "1000", "rate": "1/10", "periods": "4"},
    {"kind": "annuity", "principal": "1000", "rate": "1/10", "periods": "4", "timing": "start", "round-to": "1"},
    {"kind": "annuity", "principal": "1000", "rate": "1/10", "withdraw": "300"},
    {"kind": "annuity", "principal": "1000", "rate": "1/10", "withdraw": "300", "periods": "2"},
    {"kind": "annuity", "principal": "1000", "rate": "1/10", "withdraw": "50"}, {"kind": "annuity", "principal": "1000", "rate": "1/10"},
    {"kind": "loan", "principal": "1000", "rate": "12%", "periods": "3", "period-unit": "month"},
    {"kind": "loan", "principal": "1000", "rate": "12%", "periods": "30", "period-unit": "month", "round-to": "1"},
    {"kind": "loan", "principal": "1000", "rate": "0", "periods": "4"},
    {"kind": "loan", "principal": "1000", "rate": "1/10", "periods": "4", "method": "equal-principal"},
    {"kind": "loan", "principal": "1000", "rate": "1/10", "periods": "3", "method": "equal-principal", "round-to": "1"},
    {"kind": "loan-by-payment", "principal": "1000", "rate": "1/100", "payment": "300", "round-to": "1"},
    {"kind": "loan-by-payment", "principal": "1000", "rate": "1/10", "payment": "90"},
    {"kind": "simple-goal", "threshold": "1500", "principal": "1000", "rate": "6%"},
    {"kind": "simple-goal", "threshold": "1500", "principal": "1000", "periods": "5"},
    {"kind": "simple-goal", "threshold": "1500", "rate": "10%", "periods": "5"},
    {"kind": "compound-goal", "threshold": "200", "principal": "100", "rate": "1/10"},
    {"kind": "compound-goal", "threshold": "200", "principal": "100", "periods": "5"},
    {"kind": "compound-goal", "threshold": "1331", "rate": "1/10", "periods": "3"},
    {"kind": "compound-goal", "threshold": "200", "principal": "100", "periods": "5", "compounding": "continuous"},
    {"kind": "compound-goal", "threshold": "200", "principal": "100", "rate": "0"},
    {"kind": "compound-goal", "threshold": "50", "principal": "100", "rate": "1/10"},
    {"kind": "compound-goal", "threshold": "200", "principal": "100"},
    {"kind": "savings-goal", "threshold": "331", "rate": "1/10", "periods": "3"},
    {"kind": "savings-goal", "threshold": "1000", "rate": "1/10", "payment": "100", "principal": "50", "timing": "start"},
    {"kind": "savings-goal", "threshold": "1000", "rate": "1/10"},
]
EXAMPLES = [
    ({"kind": "compound", "principal": "1000", "rate": "1/10", "periods": "3"}, {"future-value": "1331", "interest": "331", "steps": "1000 * (1 + 1/10)^3 = 1331"}),
    ({"kind": "loan", "principal": "1000", "rate": "1/10", "periods": "4", "method": "equal-principal"}, {
        "first-payment": "350", "last-payment": "275", "interest": "250", "schedule": "750, 500, 250, 0"}),
    ({"kind": "savings-goal", "threshold": "331", "rate": "1/10", "periods": "3"}, {"payment": "100", "deposit": "300"}),
    ({"kind": "annuity", "principal": "1000", "rate": "1/10", "withdraw": "300"}, {"found-periods": "5", "last-payment": "3949/50"}),
]


def some(rng):
    kind = rng.choice(["simple", "compound", "savings", "annuity", "loan"])
    k = {"kind": kind, "rate": f"{rng.randint(1, 18)}%", "periods": str(rng.randint(1, 8))}
    k["payment" if kind == "savings" else "principal"] = str(rng.randint(1, 40) * 50)
    if rng.random() < 0.5:
        k["period-unit"] = rng.choice(["month", "quarter", "year"])
    if kind in ("savings", "annuity") and rng.random() < 0.5:
        k["timing"] = "start"
    if rng.random() < 0.3:
        k["round-to"] = rng.choice(["1", "10", "1/100"])
    return k


cases = make_cases(EDGE, some, 120)

if __name__ == "__main__":
    cli(sys.modules[__name__])
