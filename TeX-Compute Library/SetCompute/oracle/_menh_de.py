"""Mệnh đề lôgic: đọc, in, bảng chân trị và rút gọn, dùng cho Logic và Karnaugh."""
import re

from _chung import bad

WORD = {"and": "&", "or": "|", "not": "!", "xor": "^", "=>": "->", "<=>": "<->", "~": "!", "true": "1", "false": "0", "+": "|", "*": "&"}
SIGN = {"and": " & ", "or": " | ", "xor": " xor ", "imp": " -> ", "iff": " <-> "}


def read(s, letters=False):
    """Cây của mệnh đề; `letters`: ab'c là tích của các chữ cái."""
    got = re.findall(r"<->|<=>|->|=>|[A-Za-z]\w*|[01&|!^~()'+*]|\S", s)
    toks = [WORD.get(x, x) for x in got]
    if letters:
        toks = [c for x in toks for c in (x if x[0].isalpha() else [x])]
    bad(any(not re.fullmatch(r"<->|->|\w+|[&|!^()']", x) for x in toks))
    spot = [0]
    peek = lambda: toks[spot[0]] if spot[0] < len(toks) else ""  # noqa: E731

    def take(x=None):
        bad(not peek() or x is not None and peek() != x)
        spot[0] += 1
        return toks[spot[0] - 1]

    def level(marks, below, right=False):
        node = below()
        while peek() in marks:
            kind = marks[take()]
            node = (kind, node, level(marks, below, True) if right else below())
        return node

    def atom():
        if peek() == "!":
            take()
            return ("not", atom())
        if peek() == "(":
            take()
            node = iff()
            take(")")
        else:
            x = take()
            bad(not re.fullmatch(r"[A-Za-z]\w*|[01]", x))
            node = ("const", x == "1") if x in "01" else ("var", x)
        while letters and peek() == "'":
            take()
            node = ("not", node)
        return node

    def both():
        node = atom()
        while peek() == "&" or letters and re.match(r"[A-Za-z(!01]", peek()):
            if peek() == "&":
                take()
            node = ("and", node, atom())
        return node

    iff = lambda: level({"<->": "iff"}, lambda: level({"->": "imp"}, lambda: level({"|": "or", "^": "xor"}, both), True))  # noqa: E731
    node = iff()
    bad(peek() != "")
    return node


def write(t):
    if t[0] == "var":
        return t[1]
    if t[0] == "const":
        return "1" if t[1] else "0"
    if t[0] == "not":
        return "!" + (f"({write(t[1])})" if t[1][0] in SIGN else write(t[1]))
    a, b = (f"({write(x)})" if x[0] in SIGN and not (left and x[0] == t[0] and x[0] in ("and", "or")) else write(x) for left, x in ((1, t[1]), (0, t[2])))
    return a + SIGN[t[0]] + b


def names_of(t, out=None):
    out = [] if out is None else out
    if t[0] == "var":
        out += [t[1]] * (t[1] not in out)
    elif t[0] != "const":
        for x in t[1:]:
            names_of(x, out)
    return out


def true(t, at):
    if t[0] == "var":
        return at[t[1]]
    if t[0] == "const":
        return t[1]
    a = true(t[1], at)
    if t[0] == "not":
        return not a
    b = true(t[2], at)
    return {"and": a and b, "or": a or b, "xor": a != b, "imp": not a or b, "iff": a == b}[t[0]]


def rows(names):
    """Mọi cách gán giá trị, chữ đầu là hàng cao, sai trước đúng sau."""
    n = len(names)
    return [{x: bool(k >> (n - 1 - i) & 1) for i, x in enumerate(names)} for k in range(1 << n)]


def primes(ms, n):
    """Quine–McCluskey: mọi nhóm lớn nhất, viết bằng 0, 1 và -."""
    now, out = {format(m, f"0{n}b") for m in ms}, set()
    while now:
        used, more = set(), set()
        for p in now:
            for i in range(n):
                if p[i] == "0" and (q := p[:i] + "1" + p[i + 1:]) in now:
                    used |= {p, q}
                    more.add(p[:i] + "-" + p[i + 1:])
        out |= now - used
        now = more
    return sorted(out)


def holds(p, n):
    return [m for m in range(1 << n) if all(c in ("-", b) for c, b in zip(p, format(m, f"0{n}b")))]


def cover(ms, n):
    """Nhóm bắt buộc trước, rồi nhóm phủ được nhiều ô còn lại nhất."""
    left, chosen, ps = set(ms), [], primes(ms, n)
    while left:
        only = None
        for m in sorted(left):
            can = [p for p in ps if p not in chosen and m in holds(p, n)]
            if len(can) == 1:
                only = can[0]
                break
        if only is None:
            only = min((p for p in ps if p not in chosen and left & set(holds(p, n))),
                       key=lambda p: (-len(left & set(holds(p, n))), n - p.count("-"), p))
        chosen.append(only)
        left -= set(holds(only, n))
    return sorted(chosen)
