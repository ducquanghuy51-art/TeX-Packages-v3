"""Oracle của Progression (fastseq). Viết từ định nghĩa toán (luật T11)."""
import math
import re
import sys
from fractions import Fraction as Fr
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from _chung import NO, bad, function, keys, make_cases, num, roots_of, row, text, through, whole  # noqa: E402
from oracle import cli  # noqa: E402

OBJECT = "Progression"
COMMAND = "SeqSolveProgression"
FIELDS = ["first-term", "diff", "ratio", "common", "terms", "term-n", "sum-n", "is-ap", "is-gp", "infinite-sum",
          "inserted", "param-values", "solutions", "steps"]


def put(v):
    """Số viết trong một tích: số âm, phân số, căn được bọc ngoặc."""
    s = text(v)
    return s if re.fullmatch(r"\d+(\.\d+)?", s) else f"({s})"


def nth_root(x, m):
    """Căn bậc m của số hữu tỉ, chính xác khi được."""
    if x < 0:
        return -nth_root(-x, m)
    p, q = (round(v ** (1 / m)) for v in (x.numerator, x.denominator))
    return Fr(p, q) if Fr(p, q) ** m == x else float(x) ** (1 / m)


def describe(kind, u, r, n, out):
    """Các trường của cấp số có số hạng đầu u và công sai hoặc công bội r."""
    count = min(n or 5, 30)
    ap = kind == "ap"
    a = [u + k * r if ap else u * r ** k for k in range(count)]
    out |= {"first-term": text(u), "common": text(r), ("diff" if ap else "ratio"): text(r), "terms": row(a)}
    zero = lambda v: abs(v) < 1e-12  # noqa: E731
    out["is-ap"] = text(ap or zero(r - 1) or zero(u))
    out["is-gp"] = text(not ap or (zero(r) and not zero(u)))
    m = "n" if n is None else str(n)
    if ap:
        shape, total = f"{text(u)} + ({m} - 1)*{put(r)}", f"{m}*(2*{put(u)} + ({m} - 1)*{put(r)})/2"
    elif zero(r - 1):
        shape, total = text(u), f"{m}*{put(u)}"
    else:
        shape, total = f"{put(u)}*{put(r)}^({m} - 1)", f"{put(u)}*({put(r)}^{m} - 1)/({text(r)} - 1)"
    steps = []
    if n is None:
        out["term-n"], out["sum-n"] = shape, total
        steps += [f"u_n = {shape}", f"S_n = {total}"]
    else:
        last = u + (n - 1) * r if ap else u * r ** (n - 1)
        s = n * (u + last) / 2 if ap else n * u if zero(r - 1) else u * (r ** n - 1) / (r - 1)
        out["term-n"], out["sum-n"] = text(last), text(s)
        steps += [f"u_{n} = {shape} = {text(last)}", f"S_{n} = {total} = {text(s)}"]
    if not ap and abs(r) < 1:
        out["infinite-sum"] = text(u / (1 - r))
        steps.append(f"S = {put(u)}/(1 - {put(r)}) = {text(u / (1 - r))}")
    return steps


def unknown(q, m, sign, notes):
    """Các công bội r có r^m = q."""
    if m % 2 or q == 0:
        found = [nth_root(q, m)]
    else:
        found = [] if q < 0 else [nth_root(q, m), -nth_root(q, m)]
    if sign:
        found = [r for r in found if (r > 0) == (sign == "positive")]
    notes.append(f"q^{m} = {text(q)}")
    notes += [f"q = {text(r)}" for r in found]
    return found


def linear(left):
    """u_3 + 2*u_5 - S_4 thành (hệ số của u_1, hệ số của d), và danh sách (hệ số, chữ, chỉ số)."""
    got = re.findall(r"([+-]?)(\d*)\*?([uS])_?\{?(\d+)\}?", left)
    bad("".join(f"{s}{c}{x}{k}" for s, c, x, k in got) != re.sub(r"[*_{}]", "", left) or not got)
    terms = [(int(f"{s}{c or 1}"), x, int(k)) for s, c, x, k in got]
    bad(any(k < 1 or k > 9999 for _, _, k in terms))
    return (sum(Fr(c * (k if x == "S" else 1)) for c, x, k in terms),
            sum(Fr(c * (Fr(k * (k - 1), 2) if x == "S" else k - 1)) for c, x, k in terms), terms)


def from_given(kind, given, sign, notes):
    parts = [x.replace(" ", "").split("=") for x in given.split(",")]
    bad(len(parts) != 2 or any(len(p) != 2 for p in parts))
    rows = [(*linear(p[0]), num(p[1])) for p in parts]
    (a, b, s, e), (c, d, t, f) = rows
    if kind == "ap":
        det = a * d - b * c
        bad(det == 0)
        u, r = (e * d - b * f) / det, (a * f - e * c) / det
        for (x, y, _, v), p in zip(rows, parts):
            notes.append(f"{pretty(p[0])} = {both(x, y)} = {text(v)}")
        notes += [f"u_1 = {text(u)}", f"d = {text(r)}"]
        return [(u, r)]
    bad(any(len(x) != 1 or x[0][0] != 1 or x[0][1] != "u" for x in (s, t)) or 0 in (e, f))
    (j, e), (k, f) = sorted([(s[0][2], e), (t[0][2], f)])
    bad(j == k)
    return [(e / r ** (j - 1), r) for r in unknown(f / e, k - j, sign, notes)]


def both(x, y):
    """x*u_1 + y*d, bỏ hệ số 1 và số hạng 0."""
    part = lambda c, name: name if c == 1 else f"{put(c)}*{name}"  # noqa: E731
    return " + ".join(part(c, name) for c, name in ((x, "u_1"), (y, "d")) if c)


def pretty(s):
    s = re.sub(r"([uS])_?\{?(\d+)\}?", r"\1_\2", s)
    return re.sub(r"(?<=.)([+-])", r" \1 ", s)


def solve(kind=None, n=None, sign=None, terms=None, param=None, **k):
    n = whole(n, 1, 9999) if n is not None else None
    out, notes = {f: NO for f in FIELDS}, []
    if terms is not None:
        return check(kind, n, terms, param, out)
    if "given" in k:
        found = from_given(kind, k["given"], sign, notes)
    elif "between" in k:
        ends = k["between"].split(",")
        bad(len(ends) != 2)
        a, b = map(num, ends)
        m = whole(k["insert"], 1, 30)
        n = n or m + 2
        if kind == "ap":
            r = (b - a) / (m + 1)
            notes.append(f"d = ({text(b)} - {put(a)})/({m} + 1) = {text(r)}")
            found = [(a, r)]
        else:
            bad(0 in (a, b))
            found = [(a, r) for r in unknown(b / a, m + 1, sign, notes)]
        if found:
            a, r = found[0]
            out["inserted"] = row(a + j * r if kind == "ap" else a * r ** j for j in range(1, m + 1))
    else:
        found = [(num(k["first-term"]), num(k["diff" if kind == "ap" else "ratio"]))]
    if "given" in k or "between" in k:
        out["solutions"] = str(len(found))
    if found:
        notes += describe(kind, *found[0], n, out)
    return out | {"steps": ", ".join(notes)}


def check(kind, n, terms, param, out):
    parts = terms.split(",")
    bad(len(parts) < 3)
    if param is None:
        a = [function(p, ())() for p in parts]
        close = lambda x, y: abs(x - y) < 1e-9 * max(1, abs(x), abs(y))  # noqa: E731
        ap = all(close(y - x, z - y) for x, y, z in zip(a, a[1:], a[2:]))
        gp = all(a) and all(close(y * y, x * z) for x, y, z in zip(a, a[1:], a[2:]))
        if kind == "gp" and gp or gp and not ap:
            notes = [f"{put(a[k])}/{put(a[k - 1])} = {text(a[k] / a[k - 1])}" for k in range(1, len(a))]
            notes += describe("gp", a[0], a[1] / a[0], n or len(a), out)
        elif ap and kind != "gp":
            notes = [f"{text(a[k])} - {put(a[k - 1])} = {text(a[k] - a[k - 1])}" for k in range(1, len(a))]
            notes += describe("ap", a[0], a[1] - a[0], n or len(a), out)
        else:
            notes = [f"{text(a[k])} - {put(a[k - 1])} = {text(a[k] - a[k - 1])}" for k in range(1, len(a))]
        return out | {"terms": row(a), "is-ap": text(ap), "is-gp": text(gp), "steps": ", ".join(notes)}
    f = [function(p, (param,)) for p in parts]
    pick = [Fr(k) for k in range(-6, 7)]
    polys = []
    for x, y, z in zip(f, f[1:], f[2:]):
        at = (lambda m: x(m) + z(m) - 2 * y(m)) if kind != "gp" else (lambda m: x(m) * z(m) - y(m) ** 2)
        p = through([at(m) for m in pick], -6)
        bad(len(p) > 5)
        polys.append(p)
    bad(all(not p for p in polys))
    first = min((p for p in polys if p), key=len)
    found = [m for m in roots_of(first) if all(abs(sum(float(c) * float(m) ** j for j, c in enumerate(p))) < 1e-7 for p in polys)]
    if kind == "gp":
        found = [m for m in found if all(abs(g(m)) > 1e-9 for g in f)]
    notes = [f"{param} = {text(m)}: [{row(g(m) for g in f)}]" for m in found]
    out["terms"] = terms   # các số hạng giữ nguyên tham số
    return out | {"param-values": row(found) or NO, "solutions": str(len(found)), "steps": ", ".join(notes) or NO}


EDGE = [
    {"kind": "ap", "first-term": "1", "diff": "3", "n": "10"}, {"kind": "ap", "first-term": "1", "diff": "3"},
    {"kind": "gp", "first-term": "10", "ratio": "3/5", "n": "4"}, {"kind": "gp", "first-term": "3", "ratio": "2"},
    {"kind": "gp", "first-term": "3", "ratio": "1", "n": "4"}, {"kind": "gp", "first-term": "2", "ratio": "-1/2", "n": "5"},
    {"kind": "ap", "given": "u_3 = 7, u_7 = 15", "n": "10"}, {"kind": "ap", "given": "u_2 + u_5 = 20, S_4 = 28"},
    {"kind": "gp", "given": "u_2 = 6, u_4 = 24", "n": "5"}, {"kind": "gp", "given": "u_2 = 6, u_4 = 24", "sign": "negative", "n": "5"},
    {"kind": "gp", "given": "u_1 = 2, u_4 = 54"}, {"kind": "gp", "given": "u_1 = 1, u_3 = 2", "sign": "positive", "n": "4"},
    {"kind": "gp", "given": "u_1 = 2, u_3 = -8"}, {"kind": "ap", "between": "2, 20", "insert": "5"},
    {"kind": "gp", "between": "3, 48", "insert": "3", "sign": "positive"}, {"kind": "gp", "between": "2, 16", "insert": "2"},
    {"terms": "1, 4, 7, 10"}, {"terms": "3, 6, 12"}, {"terms": "5, 5, 5"}, {"terms": "1, 2, 4, 9"}, {"terms": "1, 2"},
    {"terms": "0, 0, 0"}, {"terms": "m-1, 2*m+1, m^2+3", "param": "m"}, {"terms": "x-1, x+1, 3x+3", "param": "x", "kind": "gp"},
    {"terms": "x, x+1, x+2", "param": "x"}, {"terms": "x^2, x+1, 1", "param": "x"}, {"kind": "ap", "given": "u_3 = 7, u_3 = 8"},
]
EXAMPLES = [
    ({"kind": "ap", "first-term": "1", "diff": "3", "n": "10"}, {
        "term-n": "28", "sum-n": "145", "steps": "u_10 = 1 + (10 - 1)*3 = 28, S_10 = 10*(2*1 + (10 - 1)*3)/2 = 145"}),
    ({"kind": "ap", "given": "u_3 = 7, u_7 = 15", "n": "10"}, {"first-term": "3", "diff": "2", "term-n": "21", "sum-n": "120"}),
    ({"kind": "gp", "given": "u_2 = 6, u_4 = 24", "n": "5"}, {"ratio": "2", "solutions": "2", "sum-n": "93"}),
    ({"terms": "m-1, 2*m+1, m^2+3", "param": "m"}, {"param-values": "0, 3", "solutions": "2"}),
    ({"kind": "gp", "first-term": "10", "ratio": "3/5"}, {"infinite-sum": "25", "is-ap": "false"}),
]


def some(rng):
    r = lambda: str(Fr(rng.randint(-9, 9), rng.choice([1, 1, 2, 3])))  # noqa: E731
    kind = rng.choice(["ap", "gp"])
    n = {"n": str(rng.randint(1, 12))} if rng.random() < 0.7 else {}
    pick = rng.randint(0, 3)
    if pick == 0:
        return {"kind": kind, "first-term": r(), "diff" if kind == "ap" else "ratio": r()} | n
    if pick == 1:
        j = rng.randint(1, 5)
        return {"kind": kind, "given": f"u_{j} = {r()}, u_{j + rng.randint(1, 5)} = {r()}"} | n
    if pick == 2:
        return {"kind": kind, "between": f"{r()}, {r()}", "insert": str(rng.randint(1, 5))}
    u, d = num(r()), num(r())
    return {"terms": row([u + k * d if kind == "ap" else u * d ** k for k in range(rng.randint(3, 5))])}


cases = make_cases(EDGE, some, 150)

if __name__ == "__main__":
    cli(sys.modules[__name__])
