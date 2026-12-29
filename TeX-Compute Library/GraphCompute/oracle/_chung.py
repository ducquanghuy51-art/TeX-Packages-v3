"""Phần dùng chung của các oracle fastgraph: đọc số, danh sách."""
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
    return str(Fr(v)) if isinstance(v, (Fr, int)) else str(v)


def row(vs):
    return ", ".join(text(v) for v in vs)


def parts(s, mark=","):
    return [x.strip() for x in str(s).split(mark)]


def whole(s, lo, hi):
    bad(not re.fullmatch(r"-?\d{1,8}", str(s).strip()))
    bad(not lo <= int(s) <= hi)
    return int(s)


def keys(inputs):
    return ", ".join(f"{k} = {{{v}}}" for k, v in inputs.items())


def make_cases(edge, some, limit=200):
    def cases(rng, count):
        out = list(edge)
        while len(out) < min(count, limit):
            out.append(some(rng))
        return out
    return cases
