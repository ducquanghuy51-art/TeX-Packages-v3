#!/usr/bin/env python3
"""Atlas lệnh vẽ TeX-Compute (plan-014, thẻ C-A4).

  draw_atlas.py gen     --out DIR            sinh tệp .tex (đọc DIR/verdicts.json nếu đã có)
  draw_atlas.py analyze --out DIR [--strict] chấm DIR/*.log, ghi verdicts.json + ATLAS-REPORT.md

Mã thoát của analyze: 2 = bộ kiểm hỏng (thiếu log/kịch bản); 1 = dùng --strict và có hình không ĐẠT TOÁN hoặc lỗi nạp.
"""
from __future__ import annotations

import argparse
import json
import math
import re
import sys
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "docs/draw-atlas"))
from scenarios import SC  # noqa: E402

THEMES = ["audit-academic", "audit-blueprint", "audit-chalkboard"]
ENV = {k: getattr(math, k) for k in ("sin", "cos", "tan", "exp", "sqrt", "pi", "sinh", "cosh")}
ENV.update(abs=abs, ln=math.log, __builtins__={})
PAIR = re.compile(r"\((-?[\d.]+(?:e-?\d+)?),\s*(-?[\d.]+(?:e-?\d+)?)\)")
LABELS = {"DAT": "ĐẠT TOÁN", "TRUC": "THIẾU TRỤC", "SAI": "SAI", "STUB": "HÌNH CỨNG", "TRONG": "TRỐNG", "LOI": "LỖI TEX", "CHUA": "CHƯA CHẤM"}
COLORS = {"DAT": "green!45!black", "TRUC": "blue!55!black", "SAI": "red!75!black", "STUB": "violet", "TRONG": "orange!80!black", "LOI": "red!45!black", "CHUA": "gray"}
PER_PAGE = 2
DRAW_ONLY = {("Geo", "Mark")}  # đối tượng chỉ có lệnh vẽ: khóa nhập viết thẳng trong lệnh Draw


def commands():
    """(gói, tiền tố, đối tượng, mã lệnh, trang đầu, kịch bản)."""
    page, count = 1, {}
    for (pkg, pre, obj), scs in SC.items():
        count[pkg] = count.get(pkg, 0) + 1
        yield pkg, pre, obj, f"{pre.upper()}-{count[pkg]:02d}", page, scs
        page += math.ceil(len(scs) / PER_PAGE)


def expected_commands():
    """Lệnh vẽ thật sự được khai báo trong package.toml."""
    out = set()
    for f in (ROOT / "TeX-Compute Library").glob("*/package.toml"):
        data = tomllib.loads(f.read_text(encoding="utf-8"))
        name = next((k for k in {p for p, _, _ in SC} if f"{k}.dtx" in {q.name for q in (f.parent / "src").glob("*.dtx")}), None)
        for obj, spec in data.get("objects", {}).items():
            if "draw" in spec and data.get("draw", True):
                out.add((name, obj))
    return out


# ---------------------------------------------------------------- hình học
def ev(e, **v): return float(eval(e.replace("^", "**"), ENV, v))


def lin(a, b, n=40): return [a + (b - a) * i / n for i in range(n + 1)]


def samples(s):
    if s[0] == "fn": return [(x, ev(s[1], x=x)) for x in lin(s[2], s[3])]
    if s[0] == "param": return [(ev(s[1], t=t), ev(s[2], t=t)) for t in lin(s[3], s[4])]
    if s[0] == "circ":
        return [((s[1] or 0) + s[3] * math.cos(t), (s[2] or 0) + s[3] * math.sin(t)) for t in lin(0, 2 * math.pi)]
    (x1, y1), (x2, y2) = s[1], s[2]
    return [(x1 + (x2 - x1) * t, y1 + (y2 - y1) * t) for t in lin(0, 1)]


def seg_dist(p, a, b):
    dx, dy = b[0] - a[0], b[1] - a[1]
    n = dx * dx + dy * dy
    t = 0 if n == 0 else max(0, min(1, ((p[0] - a[0]) * dx + (p[1] - a[1]) * dy) / n))
    return math.hypot(p[0] - a[0] - t * dx, p[1] - a[1] - t * dy)


def norm(t):
    t = re.sub(r"\\d?frac\s*\{([^{}]*)\}\s*\{([^{}]*)\}", r"\1/\2", t)
    return re.sub(r"(\d)\{?,\}?(\d)", r"\1.\2", re.sub(r"[\s${}]|\\(?:dfrac|mathrm|mathbf|mathbb|lbrace|rbrace|text|displaystyle|,|;)", "", t.replace("{,}", ",")))


def numbers(t):
    out = []
    for m in re.finditer(r"(-?\d+(?:\.\d+)?)(?:/(\d+(?:\.\d+)?))?(%|\\%)?", norm(t)):
        v = float(m[1]) / (float(m[2]) if m[2] and float(m[2]) else 1)
        out.append(v / 100 if m[3] else v)
    return out


class Trace:
    """Hình học đọc từ các dòng `draw <loại> <vai trò> <tham số>`."""

    def __init__(self, lines):
        self.win, self.strokes, self.verts, self.texts = None, [], [], []
        self.bars, self.circles, self.polys, self.nodes, self.edges, self.roles = [], [], [], {}, [], set()
        self.real_axes, self.claims_axes, self.count, self.sig = 0, False, 0, []
        for ln in lines:
            if ln.startswith("ATLAS-AXIS"): self.real_axes += 1; continue
            m = re.match(r"draw (\S+) (\S+) ?(.*)", ln)
            if m: self.add(*m.groups())

    def add(self, kind, role, arg):
        pts = [(float(a), float(b)) for a, b in PAIR.findall(arg)]
        if kind == "begin":
            self.win = [float(v) for v in arg.split(",")]; return
        if kind == "end": return
        if kind == "axes": self.claims_axes = True; return
        if kind == "grid": return
        self.count += 1; self.sig.append((kind, role, arg)); self.roles.add(role)
        if kind == "point" and pts:
            self.verts.append(pts[0]); self.texts.append(arg.split(")", 1)[1])
        elif kind in ("segment", "line", "path"):
            self.verts += pts; self.strokes += [pts[i:i + 2] for i in range(0, len(pts) - 1, 2)]
        elif kind == "polygon" and pts:
            self.verts += pts; self.polys.append(pts); self.strokes.append(pts + pts[:1])
        elif kind == "circle" and pts:
            r = float(re.search(r"r=(-?[\d.]+)", arg)[1])
            self.circles.append((*pts[0], r)); self.verts.append(pts[0]); self.strokes.append(samples(("circ", *pts[0], r)))
        elif kind == "arc" and pts:
            r, a, b = (float(v) for v in re.search(r"r=(-?[\d.]+) (-?[\d.]+):(-?[\d.]+)", arg).groups())
            self.strokes.append([(pts[0][0] + r * math.cos(math.radians(v)), pts[0][1] + r * math.sin(math.radians(v))) for v in lin(a, b, 60)])
        elif kind == "curve":
            m = re.match(r"(.*) (\S+) \[(\S+),(\S+)\]", arg)
            cur = []
            for x in lin(float(m[3]), float(m[4]), 200) if m else []:
                try: cur.append((x, ev(m[1], **{m[2].strip("\\ "): x})))
                except Exception:
                    if len(cur) > 1: self.strokes.append(cur)
                    cur = []
            if len(cur) > 1: self.strokes.append(cur)
        elif kind == "bar":
            v = {k: float(x) for k, x in re.findall(r"([xwh])=(-?[\d.]+)", arg)}
            if len(v) == 3: self.bars.append((v["x"], v["w"], v["h"]))
        elif kind in ("label", "legend"):
            self.texts.append(re.sub(r"^\([^)]*\)\s*(?:anchor=(?:north|south|east|west|center|\s)+|(?:above|below|left|right|~|\s)+)?", "", arg))
        elif kind == "node" and pts:
            name, txt = arg.split("(", 1)[0].strip(), arg.split(")", 1)[1].strip()
            self.nodes[name] = norm(txt) or name; self.verts.append(pts[0]); self.texts.append(txt)
        elif kind == "edge":
            m = re.match(r"(.+?)--(\S+)\s*(.*)", arg)
            if m: self.edges.append((role, m[1].strip(), m[2], m[3])); self.texts.append(m[3])

    def inside(self, p):
        w = self.win; ex, ey = (w[1] - w[0]) * .005, (w[3] - w[2]) * .005
        return w[0] - ex <= p[0] <= w[1] + ex and w[2] - ey <= p[1] <= w[3] + ey

    def scaled(self, p): return p[0] / (self.win[1] - self.win[0]), p[1] / (self.win[3] - self.win[2])

    def near_vertex(self, x, y):
        a = self.scaled((x, y or 0))
        for v in self.verts:
            b = self.scaled(v)
            if (abs(a[0] - b[0]) if y is None else math.dist(a, b)) < .015: return True
        return y is None and any(b[0] - 1e-6 <= x <= b[0] + b[1] + 1e-6 for b in self.bars)

    def covers(self, pts, need):
        vis = [p for p in pts if self.inside(p)]
        if len(vis) < need * len(pts): return f"chỉ {len(vis)}/{len(pts)} điểm mẫu nằm trong khung"
        segs = [(self.scaled(a), self.scaled(b)) for s in self.strokes for a, b in zip(s, s[1:])]
        bad = [p for p in vis if min((seg_dist(self.scaled(p), a, b) for a, b in segs), default=9) > .015]
        return f"lệch tại ({bad[0][0]:.3g}; {bad[0][1]:.3g})" if bad else ""


def ratio_ok(got, want, rev=False):
    def f(v):
        m = max((abs(x) for x in v), default=0) or 1
        return [x / m for x in v if abs(x) / m > 2e-3]
    g, w = f(got), f(want)
    ok = lambda a, b: len(a) == len(b) and all(abs(x - y) < .015 for x, y in zip(a, b))
    return ok(g, w) or (rev and ok(g[::-1], w))


def check(s, t):
    """Trả về chuỗi rỗng nếu đạt, ngược lại là lý do."""
    k = s[0]
    bars = sorted(t.bars)
    if k == "axes":
        return "" if t.real_axes else "trục tọa độ không hiện" + (" (trace vẫn báo có trục)" if t.claims_axes else "")
    if k in ("fn", "param", "seg"):
        why = t.covers(samples(s), .3 if k == "seg" else .5)
        name = {"fn": f"đồ thị {str(s[1]).replace('**', '^')}", "param": "đường cong tham số", "seg": f"nét {s[1]}–{s[2]}"}[k]
        return why and f"{re.sub(r'(\.\d{3})\d+', r'\1', name)}: {why}"
    if k == "pt":
        return "" if t.near_vertex(s[1], s[2]) else f"thiếu điểm ({s[1]:.4g}; {'mọi y' if s[2] is None else f'{s[2]:.4g}'})"
    if k == "circ":
        ok = any(abs(r - s[3]) < .01 * s[3] and (s[1] is None or math.dist((x, y), s[1:3]) < .02 * s[3]) for x, y, r in t.circles)
        return "" if ok else f"thiếu đường tròn r={s[3]:.4g}" + ("" if s[1] is None else f" tâm ({s[1]:.4g}; {s[2]:.4g})")
    texts = [norm(x) for x in t.texts]
    if k == "text":
        return "" if any(re.search(rf"(?<![A-Za-z]){re.escape(norm(a))}(?![A-Za-z])", x) for a in s[1] for x in texts) else f"thiếu nhãn {s[1][0]}"
    if k == "nums":
        pool = [n for x in t.texts for n in numbers(x)]
        miss = [v for v in s[1] if not any(abs(v - p) < 2e-3 for p in pool)]
        return f"thiếu số {', '.join(f'{v:.4g}' for v in miss)}" if miss else ""
    if k == "bars":
        return "" if ratio_ok([b[2] for b in bars], s[1], True) else f"cột không đúng tỉ lệ ({len(bars)} cột, cần {len(s[1])})"
    if k == "widths":
        return "" if ratio_ok([b[1] for b in bars], s[1]) else "bề rộng dải sai tỉ lệ"
    if k == "hist":
        w = [b - a for a, b in zip(s[1], s[1][1:])]
        ok = ratio_ok([b[1] for b in bars], w) and ratio_ok([b[2] for b in bars], [f / x for f, x in zip(s[2], w)])
        return "" if ok else "histogram sai bề rộng lớp hoặc mật độ"
    if k == "seq":
        ok = any(ratio_ok([b[2] for b in bars], v) for v in (s[1], s[1][1:]))
        ok = ok or (bool(t.verts) and all(t.near_vertex(s[2] + i, v) for i, v in enumerate(s[1])))
        return "" if ok else "dãy giá trị trên hình không khớp"
    if k in ("graph", "hl"):
        E = lambda a, b: (a, b) if k == "graph" and s[2] else tuple(sorted((a, b)))
        name = lambda n: t.nodes.get(n, n)
        got = {E(name(a), name(b)) for r, a, b, _ in t.edges if k == "graph" or "highlight" in r}
        want = {E(*e.split(":")[0].split("-")) for e in s[1]}
        if got != want:
            return f"{'cạnh' if k == 'graph' else 'cạnh tô nổi'} sai: thiếu {len(want - got)}, thừa {len(got - want)}"
        w = [e.split(":")[1] for e in s[1] if ":" in e]
        return check(("nums", [float(x) for x in w]), t) if w else ""
    if k == "tri":
        want = sorted(x / max(s[1:]) for x in s[1:])
        for p in t.polys:
            d = [math.dist(p[i], p[(i + 1) % 3]) for i in range(3)] if len(p) == 3 else []
            if d and all(abs(a / max(d) - b) < .01 for a, b in zip(sorted(d), want)): return ""
        return "tam giác không đúng tỉ lệ cạnh"
    if k == "sets":
        miss = [c for c in sorted({*s[1], *"".join(s[1].values())} - {"U"}) if check(("text", (c,)), t)]
        return f"thiếu nhãn/phần tử {', '.join(miss)}" if miss else ""
    if k == "venn":
        miss = [c for c in s[1] if check(("text", (c,)), t)]
        if miss: return f"thiếu tên tập {', '.join(miss)}"
        out = s[3] - sum(s[2].values())
        return check(("nums", [float(v) for v in [*s[2].values(), out] if v]), t)
    if k == "tree":
        got, need = sum(role == "tree.edge" for _, role, _ in t.sig), len(s[1]) + len(s[2])
        return "" if got == need else f"cây có {got} nhánh, cần {need}"
    if k == "kmap":
        n = sum(x == "1" for x in texts)
        return "" if n == len(s[2]) else f"bảng có {n} ô mang số 1, cần {len(s[2])}"
    if k == "role":
        return "" if t.roles & set(s[1]) else f"thiếu nét vai trò {s[1][0]}"
    raise ValueError(k)


# ---------------------------------------------------------------- hình chuẩn
def nice(d):
    raw = d / 6; p = 10**math.floor(math.log10(raw))
    return next(m * p for m in (1, 2, 5, 10) if m * p >= raw)


def esc(t):
    rep = {"\\": r"\textbackslash{}", "{": r"\{", "}": r"\}", "^": r"\textasciicircum{}", "~": r"\textasciitilde{}", "<": r"\textless{}", ">": r"\textgreater{}", "|": r"\textbar{}"}
    return "".join(rep.get(c, "\\" + c if c in "_&%#$" else c) for c in t)


def fmt(v):
    f = v if not hasattr(v, "numerator") or isinstance(v, int) else f"{v.numerator}/{v.denominator}"
    return f"{f:.4g}" if isinstance(f, float) else str(f)


def special_ref(spec):
    """Hình chuẩn cho đồ thị, cây, Venn, Karnaugh, dải tỉ lệ. Trả None nếu là hình tọa độ."""
    for s in spec:
        o = []
        if s[0] == "graph":
            hl = {tuple(sorted(e.split("-"))) for h in spec if h[0] == "hl" for e in h[1]}
            E = [(e.split(":")[0].split("-"), (e.split(":") + [""])[1]) for e in s[1]]
            vs = sorted({v for e, _ in E for v in e})
            for i, v in enumerate(vs):
                a = 90 - 360 * i / len(vs)
                o.append(rf"\node[circle,draw,inner sep=2pt] ({v}) at ({a:.1f}:2.2) {{{v}}};")
            for i, ((a, b), w) in enumerate(E):
                st = "refhl" if tuple(sorted((a, b))) in hl else "refln"
                o.append(rf"\draw[{st}{',->' if s[2] else ''}] ({a})--{f"node[pos={.38 if i % 2 else .6},fill=white,inner sep=1pt,font={chr(92)}scriptsize]{{{w}}} " if w else ""}({b});")
            return o
        if s[0] == "tree":
            kids = [c.split("/") for c in s[2]]; n = len(kids); y = {}
            for i, (p, c, pr) in enumerate(kids): y.setdefault(p, []).append(((n - 1) / 2 - i) * .85)
            for b in s[1]:
                b, pr = b.split("/"); yy = sum(y[b]) / len(y[b])
                o.append(rf"\draw[refln] (0,0)--node[refw]{{{pr}}} (2.6,{yy:.2f}) node[refn]{{{b}}};")
                for (p, c, q), z in zip([k for k in kids if k[0] == b], y[b]):
                    o.append(rf"\draw[refln] (2.85,{yy:.2f})--node[refw]{{{q}}} (5.4,{z:.2f}) node[refn]{{{c}}};")
            return o
        if s[0] in ("venn", "sets"):
            if s[0] == "sets":
                names = [k for k in s[1] if k != "U"]; A = s[1].get("A", ""); B2 = s[1].get("B", "")
                j = lambda x: ",\\,".join(x) or r"\varnothing"
                reg = {"A": j([c for c in A if c not in B2]), "B": j([c for c in B2 if c not in A]), "AB": j([c for c in A if c in B2])}
                out = j([c for c in s[1].get("U", "") if c not in A])if "U" in s[1] else ""
            else:
                names, reg = list(s[1]), {k: fmt(v) for k, v in s[2].items()}; out = fmt(s[3] - sum(s[2].values()))
            cen = {"A": (-.95, .6), "B": (.95, .6), "C": (0, -.9)} if "C" in names else {"A": (-1, 0), "B": (1, 0)} if len(names) > 1 else {"A": (0, 0)}
            for v in names: o.append(rf"\draw[refln,fill=blue!10,fill opacity=.5] {cen[v]} circle (1.55);")
            tag = {"A": (-2.6, 1.7), "B": (2.6, 1.7), "C": (1.7, -2.1)}
            for v in names: o.append(rf"\node at {tag[v]} {{$\mathbf {v}$}};")
            pos = {"A": (-1.6, .95), "B": (1.6, .95), "C": (0, -1.7), "AB": (0, 1.2), "AC": (-.85, -.4), "BC": (.85, -.4), "ABC": (0, .1)} if "C" in names else {"A": (-1.6, 0), "B": (1.6, 0), "AB": (0, 0)} if len(names) > 1 else {"A": (0, 0)}
            o += [rf"\node[font=\footnotesize] at {pos[r]} {{${v}$}};" for r, v in reg.items() if r in pos]
            return o + [r"\draw[black!50] (-3.2,-2.6) rectangle (3.2,2.3);", rf"\node[anchor=south east,font=\footnotesize] at (3.1,-2.5) {{${out}$}};"]
        if s[0] == "kmap":
            nv, ones = s[1], s[2]; cb = nv - nv // 2; rb = nv // 2; gray = lambda i: i ^ (i >> 1)
            R, K = 2**rb, 2**cb; v = "abcd"
            o.append(rf"\node[font=\footnotesize] at (-.6,.5) {{${v[:rb]}\backslash {v[rb:nv]}$}};")
            for c in range(K): o.append(rf"\node[font=\scriptsize] at ({c + .5},.25) {{{gray(c):0{cb}b}}};")
            for r in range(R):
                o.append(rf"\node[font=\scriptsize] at (-.4,{-r - .5}) {{{gray(r):0{rb}b}}};")
                for c in range(K):
                    on = (gray(r) << cb | gray(c)) in ones
                    o.append(rf"\draw[black!60{',fill=orange!35' if on else ''}] ({c},{-r}) rectangle ++(1,-1); \node at ({c + .5},{-r - .5}) {{{int(on)}}};")
            return o
        if s[0] == "widths":
            x = 7 * s[1][0] / sum(s[1])
            return [rf"\draw[refln,fill=orange!35] (0,0) rectangle ({x:.3f},1.6);", rf"\draw[refln] ({x:.3f},0) rectangle (7,1.6);",
                    rf"\node[below] at ({x / 2:.3f},0) {{$A$: {s[1][0]:g}/{sum(s[1]):g}}};", rf"\node[below] at ({(x + 7) / 2:.3f},-.5) {{$\overline A$: {s[1][1]:g}/{sum(s[1]):g}}};"]
        if s[0] == "tri":
            a, b, c = s[1:]; x = (b * b + c * c - a * a) / (2 * c); y = math.sqrt(b * b - x * x); k = 6 / max(a, b, c)
            return [rf"\draw[refln] (0,0) node[below left]{{$A$}}--node[below]{{{c}}} ({c * k:.3f},0) node[below right]{{$B$}}--node[above right]{{{a}}} ({x * k:.3f},{y * k:.3f}) node[above]{{$C$}}--node[above left]{{{b}}} cycle;"]
        if s[0] == "text" and len(spec) == 1:
            return [r"\node {$\varnothing$ \ (tập rỗng, không có khoảng nào)};"]
    return None


def coord_ref(spec):
    L, D, rects = [], [], []
    for s in spec:
        if s[0] in ("fn", "param", "seg", "circ"): L.append((s[0], samples(s)))
        elif s[0] == "pt": D.append((s[1], s[2] or 0, s[3]))
        elif s[0] == "seq":
            pts = [(s[2] + i, v) for i, v in enumerate(s[1])]; D += [(*p, "") for p in pts]; L.append(("dash", pts))
        elif s[0] == "bars": rects += [(i - .3, i + .3, h) for i, h in enumerate(s[1])]
        elif s[0] == "hist": rects += [(a, b, f / (b - a)) for a, b, f in zip(s[1], s[1][1:], s[2])]
    xs = [p[0] for _, q in L for p in q] + [d[0] for d in D] + [x for r in rects for x in r[:2]] + [0]
    ys = [p[1] for _, q in L for p in q] + [d[1] for d in D] + [r[2] for r in rects] + [0]
    x0, x1, y0, y1 = min(xs), max(xs), min(ys), max(ys)
    if y1 - y0 < 1e-9: y0, y1 = -1, 1
    if x1 - x0 < 1e-9: x0, x1 = -1, 1
    px, py = (x1 - x0) * .07, (y1 - y0) * .07; x0 -= px; x1 += px; y0 -= py; y1 += py
    kx, ky = 7 / (x1 - x0), 5 / (y1 - y0)
    if not rects and not any(s[0] in ("fn", "seq") for s in spec) and max(kx, ky) < 5 * min(kx, ky): kx = ky = min(kx, ky)
    q = lambda x, y: f"({x * kx:.3f},{y * ky:.3f})"
    o = [rf"\draw[->,black!60] {q(x0, 0)}--{q(x1, 0)} node[right]{{\scriptsize$x$}};", rf"\draw[->,black!60] {q(0, y0)}--{q(0, y1)} node[above]{{\scriptsize$y$}};"]
    for lo, hi, ax in ((x0, x1, 0), (y0, y1, 1)):
        st = nice(hi - lo)
        for i in range(math.ceil(lo / st), math.floor(hi / st) + 1):
            if i: o.append(rf"\draw[black!60] {q(i * st, 0) if not ax else q(0, i * st)} node[{'left' if ax else 'below'},font=\tiny]{{{i * st:g}}} ++({'-.05,0' if ax else '0,-.05'})--++({'.1,0' if ax else '0,.1'});")
    o += [rf"\draw[refln,fill=blue!15] {q(a, 0)} rectangle {q(b, h)};" for a, b, h in rects]
    for s in spec:
        if s[0] == "role" and "area" in s[1]:
            f = next((z for z in spec if z[0] == "fn"), None)
            if not f: continue
            o.append(rf"\fill[orange!30,opacity=.6] {q(f[2], 0)}--" + "--".join(q(*p) for p in samples(f)) + rf"--{q(f[3], 0)}--cycle;")
    o += [rf"\draw[{'refln,dashed' if k == 'dash' else 'refln'}] " + "--".join(q(*p) for p in (v if k != "seg" else [v[0], v[-1]])) + ";" for k, v in L]
    o += [rf"\fill[red!75!black] {q(x, y)} circle (1.6pt)" + (rf" node[above right,font=\scriptsize]{{${n}$}}" if n else "") + ";" for x, y, n in D]
    return o


def reference(spec):
    return "\\begin{tikzpicture}\n" + "\n".join(special_ref(spec) or coord_ref(spec)) + "\n\\end{tikzpicture}"


# ---------------------------------------------------------------- sinh TeX
PRE = r"""\documentclass[10pt]{article}
\usepackage{amsmath,amssymb}
%s\usepackage[utf8]{inputenc}
\usepackage[T5]{fontenc}
\usepackage[a4paper,margin=1.4cm,includehead,headheight=14pt]{geometry}
\usepackage{array,longtable,booktabs,graphicx,xcolor,tikz}
\setlength{\parindent}{0pt}\pagestyle{empty}
\tikzset{refln/.style={draw=blue!60!black,line width=.8pt},refhl/.style={draw=red!80!black,line width=2pt},
  refw/.style={midway,fill=white,inner sep=1pt,font=\scriptsize},refn/.style={right,circle,draw,inner sep=2pt,fill=white,font=\footnotesize,anchor=center}}
\newsavebox{\atlasbox}
\newcommand{\Fit}{\ifdim\wd\atlasbox>7.9cm \resizebox{7.9cm}{!}{\usebox{\atlasbox}}\else\usebox{\atlasbox}\fi}
\newcommand{\FitBox}{\begingroup
  \ifdim\dimexpr\ht\atlasbox+\dp\atlasbox\relax>6.4cm \sbox{\atlasbox}{\resizebox{!}{6.4cm}{\usebox{\atlasbox}}}\fi
  \begin{minipage}[c][6.7cm][c]{8.1cm}\centering\Fit\end{minipage}\endgroup}
\newcommand{\Badge}[2]{\colorbox{#1}{\textcolor{white}{\footnotesize\bfseries\,#2\,}}}
"""
AXISPATCH = r"""\input{audit-themes.tex}
\ExplSyntaxOn
\cs_if_exist:NTF \__tc_draw_axis:nNN { \iow_log:n { ATLAS-HOOK~ok } } { \iow_log:n { ATLAS-HOOK~missing } }
\cs_new_eq:NN \__atlas_axis:nNN \__tc_draw_axis:nNN
\cs_set_protected:Npn \__tc_draw_axis:nNN #1#2#3 { \iow_log:n { ATLAS-AXIS~#1 } \__atlas_axis:nNN {#1} #2 #3 }
\cs_new_protected:Npn \AtlasTraceOn { \tc_draw_trace:n { on } }
\ExplSyntaxOff
"""


def scenario_id(code, i): return f"{code}-{chr(65 + i)}"


def tex_code(pre, obj, sid, sc):
    cap, opts, spec, *rest = sc
    draw, before = (rest + ["", ""])[:2]
    oid = sid.lower().replace("-", "")
    lines = [before.replace("%ID%", oid)] if before else []
    if (pre, obj) in DRAW_ONLY:
        return lines, f"\\{pre}Draw{obj}{{{opts}}}"
    lines.append(f"\\{pre}Solve{obj}{{id={oid}, {opts.replace('%ID%', oid)}}}")
    return lines, f"\\{pre}Draw{obj}{{id={oid}{', ' + draw if draw else ''}}}"


def gen(out: Path):
    vf = out / "verdicts.json"
    verd = json.loads(vf.read_text()) if vf.exists() else {}
    docs = {}
    for pkg, pre, obj, code, page, scs in commands():
        d = docs.setdefault(pkg, [PRE % f"\\usepackage[draw]{{{pkg}}}\n", AXISPATCH, f"\\{pre}Setup{{on-error=warning, locale=vi}}\n\\begin{{document}}\n"])
        for i, sc in enumerate(scs):
            sid = scenario_id(code, i); v = verd.get(sid, {"status": "CHUA", "why": []})
            if i % PER_PAGE == 0:
                d.append(rf"""\clearpage\noindent{{\Large\bfseries\ttfamily \textbackslash {pre}Draw{obj}}}\hfill{{\small {code} · gói \texttt{{{pkg}}} · trang {page + i // PER_PAGE}}}\par\smallskip\hrule\bigskip
""")
            solve, draw = tex_code(pre, obj, sid, sc); th = THEMES[i] if i < 3 else THEMES[0]
            why = "; ".join(v["why"][:4]) + (f"; và {len(v['why']) - 4} lỗi khác" if len(v["why"]) > 4 else "")
            why = "; ".join(filter(None, [why, *v.get("notes", [])]))
            note = esc(why) or ("Mọi tiêu chí toán học đều khớp." if v["status"] == "DAT" else "")
            d.append(rf"""\typeout{{ATLAS-BEGIN {sid}}}
{chr(10).join(solve)}
\begingroup\TCTheme{{name={th}}}\AtlasTraceOn
\sbox{{\atlasbox}}{{{draw}}}%
\typeout{{ATLAS-SIZE {sid} \the\wd\atlasbox}}
\typeout{{ATLAS-END {sid}}}
\noindent\textbf{{{sid}}}\quad {esc(sc[0])}\hfill\Badge{{{COLORS[v['status']]}}}{{{LABELS[v['status']]}}}\par\smallskip
\noindent\fcolorbox{{black!35}}{{white}}{{\FitBox}}\hfill
\endgroup
\sbox{{\atlasbox}}{{{reference(sc[2])}}}%
\fcolorbox{{black!15}}{{white}}{{\FitBox}}\par
\noindent\makebox[8.3cm]{{\footnotesize\bfseries Thư viện vẽ \mdseries(theme \texttt{{{th}}})}}\hfill\makebox[8.3cm]{{\footnotesize\bfseries Hình chuẩn \mdseries(vẽ độc lập)}}\par\smallskip
\begin{{minipage}}[t][2.6cm][t]{{\linewidth}}\footnotesize
{{\raggedright\ttfamily {r'\\'.join(esc(x) for x in solve + [draw])}\par}}\smallskip
{{\raggedright\textbf{{Máy chấm:}} {note}\par}}\smallskip
\textbf{{Bạn duyệt:}} $\square$ Đạt \quad $\square$ Cần sửa: \dotfill
\end{{minipage}}\par\medskip
""")
    for i, (pkg, d) in enumerate(docs.items(), 1):
        (out / f"{i:02d}-{pkg}.tex").write_text("".join(d) + "\\end{document}\n", encoding="utf-8")
    (out / "00-tong-quan.tex").write_text(cover(verd), encoding="utf-8")


def cover(verd):
    st = [v["status"] for v in verd.values()]
    rows, last = [], None
    for pkg, pre, obj, code, page, scs in commands():
        if pkg != last: rows.append(rf"\midrule\multicolumn{{4}}{{l}}{{\bfseries {pkg}}}\\"); last = pkg
        cells = " ".join(rf"\Badge{{{COLORS[verd.get(scenario_id(code, i), {'status': 'CHUA'})['status']]}}}{{{chr(65 + i)}}}" for i in range(len(scs)))
        rows.append(rf"{code} & \ttfamily\textbackslash {pre}Draw{obj} & {cells} & {page}\\")
    leg = " ".join(rf"\Badge{{{COLORS[k]}}}{{{LABELS[k]}: {st.count(k)}}}" for k in LABELS if k != "CHUA")
    return PRE % "" + rf"""\begin{{document}}
{{\LARGE\bfseries Atlas lệnh vẽ TeX-Compute}}\par\smallskip
{len(SC)} lệnh vẽ, {sum(map(len, SC.values()))} kịch bản. Số trang ghi ở góc phải trên của từng trang.\par\medskip\hrule\medskip
{leg}\par\medskip
Mỗi kịch bản có hai hình: bên trái là hình do thư viện vẽ, bên phải là hình chuẩn vẽ độc lập từ định nghĩa toán học.
Hai hình không cần giống nhau về màu hay bố cục, chỉ cần cùng nội dung toán.
\begin{{itemize}}\setlength\itemsep{{0pt}}
\item \textbf{{Đạt toán}}: mọi tiêu chí toán học khớp. Máy không chấm thẩm mỹ, nên phần chữ đè nét, chữ chìm vào nền tối hay tràn khung cần bạn duyệt bằng mắt.
\item \textbf{{Thiếu trục}}: nội dung đúng, chỉ có trục tọa độ không hiện.
\item \textbf{{Sai}}: có hình nhưng thiếu hoặc lệch, lý do ghi ở dòng \emph{{Máy chấm}}.
\item \textbf{{Hình cứng}}: mọi kịch bản của lệnh cho ra cùng một hình, tức là lệnh bỏ qua dữ liệu.
\item \textbf{{Trống}}: không vẽ gì. \textbf{{Lỗi TeX}}: biên dịch báo lỗi khi giải hoặc vẽ.
\end{{itemize}}
\begin{{longtable}}{{@{{}}llll@{{}}}}\toprule Mã & Lệnh & Kịch bản & Trang\\\endhead
{chr(10).join(rows)}
\bottomrule\end{{longtable}}
\end{{document}}
"""


# ---------------------------------------------------------------- chấm
def judge(spec, lines):
    t = Trace(lines)
    errs = [x for x in lines if x.startswith("! ")]
    if not t.win or not t.count: st, why = "TRONG", ["không có nét vẽ nào"]
    else:
        why = [w for w in (check(s, t) for s in spec) if w]; st = "DAT" if not why else "TRUC" if len(why) == 1 and why[0].startswith("trục") else "SAI"
    if errs:
        after = next((x for x in lines[lines.index(errs[0]) + 1:] if x.strip()), "")
        cs = re.search(r"(\\\S+)\s*$", after) if "Undefined" in errs[0] else None
        st = "LOI"; why = [errs[0][2:].strip()[:110] + (f" {cs[1]}" if cs else "")] + why
    return {"status": st, "why": why, "sig": repr((t.win, t.sig)), "notes": []}


def parse_logs(out: Path):
    blocks, size = {}, {}
    for f in sorted(out.glob("[0-9][0-9]-*.log")):
        cur = None
        for ln in f.read_text(encoding="utf-8", errors="replace").splitlines():
            if ln.startswith("ATLAS-BEGIN "): cur = blocks[ln.split()[1]] = []
            elif ln.startswith("ATLAS-END "): cur = None
            elif ln.startswith("ATLAS-SIZE "): size[ln.split()[1]] = float(ln.split()[2][:-2])
            elif cur is not None: cur.append(ln)
    return blocks, size


def grade(blocks, size):
    verd, missing = {}, []
    for pkg, pre, obj, code, page, scs in commands():
        ids = [scenario_id(code, i) for i in range(len(scs))]
        for sid, sc in zip(ids, scs):
            if sid not in blocks: missing.append(sid); continue
            verd[sid] = judge(sc[2], blocks[sid]) | {"cmd": f"\\{pre}Draw{obj}", "page": page}
            if size.get(sid, 0) > 9.6 * 28.4528: verd[sid]["notes"].append(f"hình rộng {size[sid] / 28.4528:.1f} cm, chữ có thể tràn khung")
        done = [verd[s] for s in ids if s in verd and verd[s]["status"] in ("DAT", "TRUC", "SAI")]
        if len(done) > 1 and len({v["sig"] for v in done}) == 1:
            for v in done: v["status"] = "STUB"; v["why"].insert(0, "hình giống hệt nhau ở mọi kịch bản")
    for v in verd.values(): v.pop("sig")
    return verd, missing


def report(verd, missing):
    st = [v["status"] for v in verd.values()]
    o = ["# Atlas lệnh vẽ: kết quả chấm", "", " · ".join(f"{LABELS[k]} {st.count(k)}" for k in LABELS if k != "CHUA") + f" · tổng {len(st)}", ""]
    if missing: o += [f"**BỘ KIỂM HỎNG**, thiếu {len(missing)} kịch bản: {', '.join(missing)}", ""]
    o += ["| Kịch bản | Lệnh | Kết quả | Lý do |", "| :-- | :-- | :-- | :-- |"]
    o += [f"| {k} | `{v['cmd']}` | {LABELS[v['status']]} | {'; '.join(v['why'][:3] + v['notes']).replace('|', '¦')} |" for k, v in verd.items()]
    return "\n".join(o) + "\n"


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("mode", choices=["gen", "analyze"])
    ap.add_argument("--out", type=Path, required=True); ap.add_argument("--strict", action="store_true")
    a = ap.parse_args(); a.out.mkdir(parents=True, exist_ok=True)
    if a.mode == "gen": gen(a.out); return 0
    verd, missing = grade(*parse_logs(a.out)); broken = False
    for f in sorted(a.out.glob("[0-9][0-9]-*.log")):
        head = f.read_text(encoding="utf-8", errors="replace").split("ATLAS-BEGIN", 1)[0].splitlines()
        if "ATLAS-HOOK missing" in head: missing.append(f"bộ đếm trục ({f.name})")
        for i, ln in enumerate(head):
            if ln.startswith("! "): broken = True; print(f"LỖI NẠP {f.name}: " + " / ".join(head[i:i + 3])[:400])
    (a.out / "verdicts.json").write_text(json.dumps(verd, ensure_ascii=False, indent=1), encoding="utf-8")
    text = report(verd, missing); (a.out / "ATLAS-REPORT.md").write_text(text, encoding="utf-8"); print(text)
    if missing: return 2
    return int(a.strict and (broken or any(v["status"] != "DAT" for v in verd.values())))


if __name__ == "__main__":
    sys.exit(main())
