"""Danh sách đối tượng cho Measure và Relation: vừa có chữ để viết vào khóa, vừa có giá trị (luật T11)."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import _geo as g  # noqa: E402


def P(x, y):
    return "P", f"({x}, {y})", complex(x, y)


def L(x, y, u, v):
    return "L", f"{{({x}, {y}), ({u}, {v})}}", (complex(x, y), complex(u, v))


def C(x, y, r):
    return "C", f"(x - ({x}))^2 + (y - ({y}))^2 = {r * r}", (complex(x, y), r)


def S(*ps):
    """Tam giác hoặc đa giác."""
    return "S", "{" + ", ".join(f"({x}, {y})" for x, y in ps) + "}", [complex(*p) for p in ps]


def K(text, kind, *form):
    """Conic: elip (F1, F2, 2a), hyperbol (F1, F2, 2a), parabol (tiêu điểm, đường chuẩn)."""
    return "K", text, (kind, *form)


def given(kind, *items, **more):
    return {"kind": kind, "objects": ", ".join(i[1] for i in items), "_objects": items, **more}


def read(k):
    items = k["_objects"]
    if any(t == "L" and v[0] == v[1] for t, _, v in items):
        raise g.Fail("bad-input")
    if any(t == "S" and len(v) == 3 and abs(g.cross(v[1] - v[0], v[2] - v[0])) < 1e-9 for t, _, v in items):
        raise g.Fail("bad-input")
    return "".join(t for t, _, _ in items), [v for _, _, v in items]


def keys(inputs):
    return g.keys({k: v for k, v in inputs.items() if not k.startswith("_")})


def spot(rng):
    return rng.randint(-6, 6), rng.randint(-6, 6)


def any_of(kind, rng):
    if kind == "P":
        return P(*spot(rng))
    if kind == "L":
        return L(*spot(rng), *spot(rng))
    return C(*spot(rng), rng.randint(1, 5))


def off(p, line):
    a, b = line
    return abs(g.cross(b - a, p - a)) / abs(b - a)
