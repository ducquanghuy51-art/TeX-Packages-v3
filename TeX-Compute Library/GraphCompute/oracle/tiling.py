"""Oracle của Tiling (fastgraph). Viết từ định nghĩa toán, không từ mã TeX (luật T11).

Phép lát được chọn: phủ ô trống đầu tiên (trên xuống, trái sang) bằng cách
đặt có danh sách ô nhỏ nhất theo thứ tự bước, hình chữ nhật thì nằm ngang trước.
"""
import cmath
import math
import re
import sys
from fractions import Fraction as Fr
from functools import lru_cache
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _chung import NO, bad, keys, make_cases, text, whole  # noqa: E402,F401
from oracle import cli  # noqa: E402

OBJECT = "Tiling"
COMMAND = "GraphSolveTiling"
FIELDS = ["exists", "placement", "invariant", "cells", "black", "white", "invariant-sum", "reason"]
PIECES = {"L3": "10 11", "L4": "100 100 110", "S4": "011 110", "T4": "111 010"}


def ways(tile):
    """Mọi cách quay lật quân, mỗi cách là các bước tính từ ô đầu tiên."""
    m = re.fullmatch(r"(\d{1,2})x(\d{1,2})", tile)
    if m:
        a, b = sorted((int(m[1]), int(m[2])))
        bad(a < 1 or b > 12)
        out = [[(i, j) for i in range(a) for j in range(b)], [(i, j) for i in range(b) for j in range(a)]]
        return out[:1] if a == b else out, b
    bad(tile not in PIECES)
    cells = [(i, j) for i, r in enumerate(PIECES[tile].split()) for j, x in enumerate(r) if x == "1"]
    out = set()
    for _ in range(2):
        for _ in range(4):
            cells = sorted((j, -i) for i, j in cells)
            out.add(tuple((i - cells[0][0], j - cells[0][1]) for i, j in cells))
        cells = [(i, -j) for i, j in cells]
    return sorted(out), 0


def number(z, n):
    """Số phức a + bi, dạng căn khi bậc là 2, 3, 4, 6."""
    if n not in (2, 3, 4, 6):
        a, b = (f"{v:.12g}" if abs(v) > 1e-9 else "0" for v in (z.real, abs(z.imag)))
    else:
        a = str(Fr(round(2 * z.real), 2))
        q = Fr(round(2 * abs(z.imag) / (math.sqrt(3) if n % 3 == 0 else 1)), 2)
        b = str(q)
        if n % 3 == 0 and q:
            b = ("" if q.numerator == 1 else f"{q.numerator}*") + "sqrt(3)" + ("" if q.denominator == 1 else f"/{q.denominator}")
    if b == "0":
        return a
    b = "i" if b == "1" else b + "*i"
    if a == "0":
        return ("-" if z.imag < 0 else "") + b
    return f"{a} {'-' if z.imag < 0 else '+'} {b}"


def solve(rows, cols, tile, holes="", method="auto"):
    rows, cols = whole(rows, 1, 12), whole(cols, 1, 12)
    gone = set()
    for h in re.split(r",(?![^()]*\))", holes) if holes else []:
        m = re.fullmatch(r"\(\s*(\d{1,2})\s*,\s*(\d{1,2})\s*\)", h.strip())
        bad(m is None)
        c = int(m[1]), int(m[2])
        bad(not (1 <= c[0] <= rows and 1 <= c[1] <= cols) or c in gone)
        gone.add(c)
    shapes, n = ways(tile)
    free = [(r, c) for r in range(1, rows + 1) for c in range(1, cols + 1) if (r, c) not in gone]
    size = len(shapes[0])
    dark = sum((r + c) % 2 == 0 for r, c in free)
    light = len(free) - dark
    count = len(free) // size
    out = {"cells": len(free), "black": dark, "white": light, "invariant-sum": NO, "reason": NO, "invariant": "none", "placement": NO}
    why = []
    if len(free) % size:
        why.append(("area", f"{len(free)} = {size}*{count} + {len(free) % size}"))
    lean = abs(sum((-1) ** (i + j) for i, j in shapes[0]))
    if method in ("auto", "chessboard"):
        reach = {lean * (2 * k - count) for k in range(count + 1)}
        if abs(dark - light) > max(reach):
            why.append(("chessboard", f"|{dark} - {light}| > {max(reach)}"))
        elif lean == 2 and dark - light not in reach and (dark - light) % 2 == 0:
            why.append(("chessboard", f"{dark} - {light} = 2*(a - b), a + b = {count}"))
    if n >= 2:
        w = cmath.exp(2j * cmath.pi / n)
        for sign in (1, -1):
            power = [(r - 1 + sign * (c - 1)) % n for r, c in free]
            total = sum(w ** k for k in power)
            if abs(total) > 1e-9:
                break
        out["invariant-sum"] = number(total, n) if abs(total) > 1e-9 else 0
        if abs(total) > 1e-9 and method in ("auto", "complex-roots"):
            parts = [str(power.count(0)), f"{power.count(1)}*w"] + [f"{power.count(k)}*w^{k}" for k in range(2, n)]
            why.append(("complex-roots", " + ".join(parts) + " != 0"))
    if why:
        out["invariant"], out["reason"] = why[0]
        out["exists"] = False
        return {k: text(v) for k, v in out.items()}

    @lru_cache(None)
    def cover(left):
        if not left:
            return ()
        r, c = min(left)
        for s in shapes:
            put = frozenset((r + i, c + j) for i, j in s)
            if put <= left:
                rest = cover(left - put)
                if rest is not None:
                    return (sorted(put),) + rest
        return None

    got = cover(frozenset(free))
    out["exists"] = got is not None
    if got is None:
        out["reason"] = "search"
    else:
        out["placement"] = ", ".join("-".join(f"({r}, {c})" for r, c in p) for p in got)
    return {k: text(v) for k, v in out.items()}


EDGE = [
    {"rows": "8", "cols": "8", "tile": "1x2", "holes": "(1,1), (8,8)"},
    {"rows": "8", "cols": "8", "tile": "1x2", "holes": "(1,1), (8,8)", "method": "complex-roots"},
    {"rows": "8", "cols": "8", "tile": "1x2"},
    {"rows": "8", "cols": "8", "tile": "1x3", "holes": "(1,1)"},
    {"rows": "8", "cols": "8", "tile": "1x3", "holes": "(3,3)"},
    {"rows": "8", "cols": "8", "tile": "3x1", "holes": "(3,3)", "method": "chessboard"},
    {"rows": "8", "cols": "8", "tile": "L3", "holes": "(4,5)"},
    {"rows": "4", "cols": "4", "tile": "T4"},
    {"rows": "6", "cols": "6", "tile": "T4"},
    {"rows": "4", "cols": "5", "tile": "S4"},
    {"rows": "3", "cols": "4", "tile": "L4"},
    {"rows": "4", "cols": "4", "tile": "L4"},
    {"rows": "6", "cols": "6", "tile": "1x4"},
    {"rows": "10", "cols": "10", "tile": "1x4"},
    {"rows": "5", "cols": "5", "tile": "1x5", "holes": "(1,1)"},
    {"rows": "6", "cols": "6", "tile": "1x6"},
    {"rows": "7", "cols": "7", "tile": "1x6", "holes": "(1,1)"},
    {"rows": "4", "cols": "6", "tile": "2x3"},
    {"rows": "5", "cols": "6", "tile": "2x3"},
    {"rows": "3", "cols": "3", "tile": "1x1"},
    {"rows": "5", "cols": "5", "tile": "L3", "holes": "(1,2)"},
    {"rows": "5", "cols": "5", "tile": "L3", "holes": "(3,3)"},
    {"rows": "13", "cols": "5", "tile": "L3"},
    {"rows": "5", "cols": "5", "tile": "L5"},
    {"rows": "5", "cols": "5", "tile": "1x2", "holes": "(6,1)"},
    {"rows": "5", "cols": "5", "tile": "1x2", "holes": "(1,1), (1,1)"},
]
EXAMPLES = [
    ({"rows": "8", "cols": "8", "tile": "1x2", "holes": "(1,1), (8,8)"}, {"exists": "false", "invariant": "chessboard", "cells": "62", "black": "30", "white": "32", "reason": "|30 - 32| > 0", "invariant-sum": "-2", "placement": "undefined"}),
    ({"rows": "2", "cols": "3", "tile": "L3"}, {"exists": "true", "placement": "(1, 1)-(1, 2)-(2, 1), (1, 3)-(2, 2)-(2, 3)", "invariant": "none"}),
    ({"rows": "6", "cols": "6", "tile": "T4"}, {"exists": "false", "reason": "18 - 18 = 2*(a - b), a + b = 9"}),
    ({"rows": "3", "cols": "4", "tile": "L4"}, {"exists": "false", "reason": "search"}),
]


def some(rng):
    r, c = rng.randint(2, 6), rng.randint(2, 6)
    out = {"rows": str(r), "cols": str(c), "tile": rng.choice(["1x2", "1x2", "1x3", "1x4", "2x3", "2x2", "L3", "L3", "L4", "S4", "T4", "1x5"])}
    size = 4 if out["tile"][1] == "4" else 3 if out["tile"] == "L3" else eval(out["tile"].replace("x", "*"))
    k = r * c % size if rng.random() < .7 else rng.randint(0, 3)
    if k:
        cells = rng.sample([(i, j) for i in range(1, r + 1) for j in range(1, c + 1)], min(k, r * c - 1))
        out["holes"] = ", ".join(f"({i},{j})" for i, j in cells)
    if rng.random() < .5:
        out["method"] = rng.choice(["none", "chessboard", "complex-roots", "auto"])
    return out


cases = make_cases(EDGE, some, 120)


if __name__ == "__main__":
    cli(sys.modules[__name__])
