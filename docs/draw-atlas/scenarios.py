"""Kịch bản Atlas lệnh vẽ (plan-014, thẻ C-A4).

Mỗi kịch bản = (chú thích, tham số lệnh Solve, đặc tả toán[, tham số thêm của lệnh Draw]).
Đặc tả được viết ĐỘC LẬP với mã TeX của thư viện; scripts/draw_atlas.py dùng cùng một đặc tả
để (a) vẽ "Hình chuẩn" cạnh hình thư viện và (b) chấm tự động trace của hình thư viện.
"""
from fractions import Fraction as Q
from math import comb, exp, factorial, cos, sin, pi

# ---- Ngôn ngữ đặc tả: mỗi hàm trả một bộ (loại, ...) ----
def F(e, a, b, note=""): return ("fn", e, a, b, note)            # đồ thị y=e(x), a<=x<=b
def PF(x, y, a=0, b=2 * pi): return ("param", x, y, a, b)        # đường tham số theo t
def S(p, q): return ("seg", p, q)                                # đoạn / phần đường thẳng
def P(x, y, name=""): return ("pt", x, y, name)                  # điểm (y=None: chỉ cần đúng hoành độ)
def C(x, y, r): return ("circ", x, y, r)
def T(*alts): return ("text", alts)                              # nhãn phải xuất hiện (một trong các cách ghi)
def N(*vals): return ("nums", [float(v) for v in vals])          # các số phải in trên hình
def B(*hs): return ("bars", [float(h) for h in hs])              # cột có chiều cao tỉ lệ hs
def W(*ws): return ("widths", [float(w) for w in ws])            # dải có bề rộng tỉ lệ ws
def H(bins, freqs): return ("hist", bins, freqs)                 # histogram: rộng & mật độ
def SEQ(vals, start=1): return ("seq", [float(v) for v in vals], start)
def G(edges, directed=False): return ("graph", edges.split(), directed)
def HL(edges): return ("hl", edges.split())                      # cạnh được tô nổi
def TRI(a, b, c): return ("tri", a, b, c)                        # tam giác đồng dạng cạnh a,b,c
def SETS(**kw): return ("sets", kw)
def VENN(names, counts, total): return ("venn", names, counts, total)
def KMAP(nv, ones): return ("kmap", nv, ones)
def ROLE(*r): return ("role", r)                                 # phải có nét mang vai trò này
AX = ("axes",)

def poly(*pts, names=""):
    out = [S(pts[i], pts[(i + 1) % len(pts)]) for i in range(len(pts))]
    return out + [P(*p, names[i] if i < len(names) else "") for i, p in enumerate(pts)]
def line(a, b, c, lo=-6, hi=6):                                  # ax+by=c
    if b == 0: return S((c / a, lo), (c / a, hi))
    if a: lo, hi = max(lo, min((c - b * lo) / a, (c - b * hi) / a)), min(hi, max((c - b * lo) / a, (c - b * hi) / a))
    return S((lo, (c - a * lo) / b), (hi, (c - a * hi) / b))
def binom(n, p): return [comb(n, k) * p**k * (1 - p)**(n - k) for k in range(n + 1)]
def reg(xs, ys):
    mx, my = sum(xs) / len(xs), sum(ys) / len(ys)
    m = sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / sum((x - mx)**2 for x in xs)
    return [P(x, y) for x, y in zip(xs, ys)] + [S((min(xs), my + m * (min(xs) - mx)), (max(xs), my + m * (max(xs) - mx)))]
def venn(total, A, B, C=None, AB=0, AC=0, BC=0, ABC=0):
    if C is None:
        return VENN("AB", {"A": A - AB, "B": B - AB, "AB": AB}, total)
    return VENN("ABC", {"A": A - AB - AC + ABC, "B": B - AB - BC + ABC, "C": C - AC - BC + ABC,
                        "AB": AB - ABC, "AC": AC - ABC, "BC": BC - ABC, "ABC": ABC}, total)
def indep(a, b, c=None):
    return venn(1, a, b, c, a * b, *((a * c, b * c, a * b * c) if c is not None else ()))
def cum(vals):
    out, s = [], 0
    for v in vals: s += v; out.append(s)
    return out

SC = {}
# ---------------------------------------------------------------- FuncCompute
SC["fastfunc", "Calc", "Function"] = [
    ("Bậc ba, 3 nghiệm -1; 1; 3", "expr = x^3 - 3*x^2 - x + 3", [F("x**3-3*x**2-x+3", -1.2, 3.2), P(-1, 0), P(1, 0), P(3, 0), AX]),
    ("Parabol quay xuống, đỉnh (-1; 5)", "expr = -2*(x + 1)^2 + 5", [F("-2*(x+1)**2+5", -2.5, .5), P(-1, 5), AX]),
    ("Phân thức, tiệm cận x=-1 và y=2", "expr = (2*x - 1)/(x + 1)", [F("(2*x-1)/(x+1)", -4, -1.8), F("(2*x-1)/(x+1)", -.2, 3), S((-1, -1), (-1, 5)), S((-4, 2), (3, 2)), AX]),
    ("Trị tuyệt đối, gãy tại (1; -2)", "expr = abs(x - 1) - 2", [F("abs(x-1)-2", -2, 4), P(-1, 0), P(3, 0), AX]),
    ("Hàm theo khúc, nhảy tại x=1", "pieces = {x + 1 : x < 1, x^2 : x >= 1}", [F("x+1", -1, .95), F("x*x", 1.05, 1.6), P(1, 2), P(1, 1), AX]),
    ("Cực trị có đường dóng, điểm uốn", "expr = x^3 - 3x", [F("x**3-3*x", -1.9, 1.9), P(-1, 2), P(1, -2), P(0, 0), AX], "show = {extrema, inflections, projections}, labels = {A, O, B}"),
    ("Tiếp tuyến tại x=0 và x=3/2", "expr = x^2 - 2x", [F("x*x-2*x", -.8, 2.6), P(0, 0), P(1.5, -.75), S((-.5, 1), (.4, -.8)), AX], "tangents-at = {0, 3/2}"),
    ("Miền giữa hai đồ thị đặt tên p và d", "expr = x^2", [F("x*x", -1.4, 2.1), F("x+2", -1.4, 2.1), ROLE("region", "area", "plot.region"), AX], "between = d", "\\CalcSolveFunction{id = d, expr = x + 2}"),
    ("Bốn hình chữ nhật giữa của x^2+1 trên [0; 2]", "expr = x^2 + 1", [F("x*x+1", 0, 1.9), AX], "partition = 4, lower = 0, upper = 2, sample = midpoint"),
    ("Bảng biến thiên bậc ba", "expr = x^3 - 3x", [N(-1, 1, 2, -2, 0)], "view = variation-table"),
    ("Bảng biến thiên phân thức", "expr = (2x - 1)/(x + 1)", [N(-1, 2)], "view = variation-table"),
    ("Bảng xét dấu", "expr = (x^2 - 4)/(x - 1)", [N(-2, 1, 2)], "view = sign-table"),
    ("Bảng giá trị", "expr = x^2 - 2x, at = {-1, 0, 1, 2, 3}", [N(-1, 0, 1, 2, 3)], "view = value-table"),
    ("Tô màu theo chiều biến thiên, tiệm cận đứng x=1", "expr = (x^2 - x + 1)/(x - 1)",
     [F("(x*x-x+1)/(x-1)", -1, .7), F("(x*x-x+1)/(x-1)", 1.3, 3), S((1, -2), (1, 4)), P(0, -1), P(2, 3), ROLE("curve.up"), ROLE("curve.down"), AX],
     "show = {monotonicity, extrema, asymptotes}"),
]
SC["fastfunc", "Calc", "Calculus"] = [
    ("Tiếp tuyến của x^3-2x tại x=0 và x=1", "op = tangent, function = x^3 - 2*x, at = {0, 1}", [F("x**3-2*x", -1.4, 1.6), P(0, 0), P(1, -1), S((-.5, 1), (.9, -1.8)), S((0, -2), (1.8, -.2)), AX]),
    ("Diện tích giữa x^2 và x+2", "op = area, between = {x^2, x + 2}", [F("x*x", -1.2, 2.1), F("x+2", -1.3, 2.2), ROLE("area", "region", "plot.region"), AX]),
    ("Giới hạn (x^2-1)/(x-1) khi x tới 1: điểm rỗng (1; 2)", "op = limit, function = (x^2 - 1)/(x - 1), at = 1", [F("x+1", -1, 3), P(1, 2), AX]),
    ("Taylor bậc 3 của sin tại 0", "op = taylor, function = sin(x), at = 0, order = 3", [F("sin(x)", -3, 3), F("x-x**3/6", -2.4, 2.4), AX]),
    ("Tích phân của x^3-2x trên [-2; 3]", "op = integral, function = x^3 - 2*x, lower = -2, upper = 3", [F("x**3-2*x", -2, 3), ROLE("area", "region", "plot.region"), AX]),
    ("Tổng hình thang, 4 đoạn", "op = riemann, function = x^2 + 1, lower = 0, upper = 2, steps = 4, sample = trapezoid", [F("x*x+1", 0, 2), AX]),
    ("Giá trị lớn nhất, nhỏ nhất trên [-2; 3]", "op = optimum, function = x^3 - 3x, lower = -2, upper = 3", [F("x**3-3*x", -2, 3), P(3, 18), P(-2, -2), P(1, -2), AX]),
    ("Tiếp tuyến qua điểm (1; -3)", "op = tangent-through, function = x^2, through = {(1, -3)}", [F("x*x", -1.5, 3.5), P(-1, 1), P(3, 9), P(1, -3), AX]),
]
SC["fastfunc", "Calc", "Curve"] = [
    ("Elip tâm (1; -2), a=3, b=2", "eq = {(x-1)^2/9 + (y+2)^2/4 = 1}", [PF("1+3*cos(t)", "-2+2*sin(t)"), AX]),
    ("Hypebol x^2/4 - y^2/9 = 1", "eq = {x^2/4 - y^2/9 = 1}", [PF("2*cosh(t)", "3*sinh(t)", -1.3, 1.3), PF("-2*cosh(t)", "3*sinh(t)", -1.3, 1.3), AX]),
    ("Đường cong tham số x=2cos t, y=sin 2t", "x-expr = 2*cos(t), y-expr = sin(2*t)", [PF("2*cos(t)", "sin(2*t)"), AX]),
    ("Hoa hồng ba cánh r=cos 3t", "r-expr = cos(3*t)", [PF("cos(3*t)*cos(t)", "cos(3*t)*sin(t)"), AX]),
]
SC["fastfunc", "Calc", "Surface"] = [
    ("Mặt yên ngựa z = x^2 - y^2", "expr = x^2 - y^2, domain = {[-1, 1] x [-1, 1]}", [ROLE("area"), T("z")]),
    ("Quay miền dưới sqrt(x) quanh Ox", "between = {sqrt(x)}, lower = 0, upper = 4", [F("sqrt(x)", .3, 3.9), T("x"), T("y")]),
    ("Quay miền giữa x^2 và 4 quanh Oy", "between = {x^2, 4}, lower = 0, upper = 2, axis = Oy", [T("x"), T("y")]),
    ("Quay miền giữa x^2 và 1 quanh y=-1", "between = {x^2, 1}, axis = {y = -1}", [T("x"), T("y")]),
]
SC["fastfunc", "Calc", "ODE"] = [
    ("y'=x-y, y(0)=1, có trường hướng", "eq = {y' = x - y}, initial = {(0, 1)}, upper = 3", [F("x-1+2*exp(-x)", 0, 3), P(0, 1), AX], "show = {field, initial}"),
    ("y'=-2y, y(0)=3", "eq = {y' = -2*y}, initial = {(0, 3)}, upper = 2, step-size = 0.1", [F("3*exp(-2*x)", 0, 2), P(0, 3), AX]),
    ("Logistic y'=y(1-y), y(0)=1/5", "eq = {y' = y*(1-y)}, initial = {(0, 1/5)}, upper = 5, step-size = 0.1", [F("1/(1+4*exp(-x))", 0, 5), P(0, .2), AX]),
    ("y'=2x, y(0)=-1", "eq = {y' = 2*x}, initial = {(0, -1)}, upper = 2, step-size = 0.1", [F("x*x-1", 0, 2), P(0, -1), AX]),
]
SC["fastfunc", "Calc", "Condition"] = [
    ("x^3-3x=m có 3 nghiệm: -2 < m < 2", "kind = roots, function = x^3 - 3x, param = m, rhs = m, count = 3", [N(-2, 2), S((-2, 0), (2, 0))]),
    ("x^4+mx^2+1 có 3 cực trị: m < 0", "kind = extrema, function = x^4 + m*x^2 + 1, param = m, count = 3", [N(0)]),
    ("x^2 - 2x = m có 2 nghiệm: m > -1", "kind = roots, function = x^2 - 2x, param = m, rhs = m, count = 2", [N(-1)]),
    ("x^3 - 3mx có 2 cực trị: m > 0", "kind = extrema, function = x^3 - 3*m*x, param = m, count = 2", [N(0)]),
]
SC["fastfunc", "Calc", "Variation"] = [
    ("Bảng bậc ba: cực tiểu (0; -1), cực đại (2; 3)", "at = {-inf, 0, 2, +inf}, signs = {-, +, -}, values = {+inf, -1, 3, -inf}",
     [N(0, 2, -1, 3), T("+\\infty"), T("-\\infty"), ROLE("table.arrow.up"), ROLE("table.arrow.down"), ROLE("table.extremum"), ROLE("table.sign.plus"), ROLE("table.sign.minus"), ROLE("table.sign.zero")]),
    ("Hàm nghịch biến, vạch kép tại x=1, tiệm cận y=2", "at = {-inf, 1, +inf}, signs = {-, -}, values = {2, -inf | +inf, 2}",
     [N(1, 2), T("+\\infty"), T("-\\infty"), ROLE("table.arrow.down"), ROLE("table.sign.minus")]),
    ("Không có đạo hàm tại cực tiểu (1/2; -3/4)", "at = {-inf, 1/2, +inf}, signs = {-, |, +}, values = {+inf, -3/4, +inf}",
     [N(.5, -.75), T("+\\infty"), ROLE("table.arrow.up"), ROLE("table.arrow.down"), ROLE("table.extremum")]),
    ("Trên đoạn [0; 5], lớn nhất 2000/27, nhãn V' và V", "at = {0, 5/3, 5}, signs = {+, -}, values = {0, 2000/27, 0}",
     [N(0, 5 / 3, 5, 2000 / 27), T("V'", "V^\\prime"), T("V"), ROLE("table.arrow.up"), ROLE("table.arrow.down"), ROLE("table.sign.zero")], "row-labels = V, figure-width = 9cm"),
    ("Đạo hàm bằng 0 mà không đổi dấu tại (1; 4), biến t", "at = {-2, 1, 6}, signs = {+, +}, values = {-5, 4, 9 |}, var = t",
     [N(-2, 1, 6, -5, 4, 9), T("t"), ROLE("table.arrow.up"), ROLE("table.sign.plus"), ROLE("table.sign.zero")]),
]
# ---------------------------------------------------------------- GeoCompute
SC["fastgeo", "Geo", "Point"] = [
    (f"Điểm {c}", f"coords={{{c}}}", [P(x, y, "M"), AX])
    for c, x, y in [("(-3, 4)", -3, 4), ("(2.5, -1.5)", 2.5, -1.5), ("(-1, -4)", -1, -4), ("(0, 6)", 0, 6)]]
SC["fastgeo", "Geo", "Line"] = [
    ("Qua (-2;-1) và (4;3)", "points={(-2, -1), (4, 3)}", [S((-2, -1), (4, 3)), AX]),
    ("Qua (0;5) và (2;-3)", "points={(0, 5), (2, -3)}", [S((0, 5), (2, -3)), AX]),
    ("Phương trình 3x - 2y + 6 = 0", "eq={3x - 2y + 6 = 0}", [S((-3, -1.5), (0, 3)), AX]),
    ("Đường thẳng đứng x = 2", "points={(2, -1), (2, 3)}", [S((2, -1), (2, 3)), AX]),
    ("Đường cao từ (0;4) xuống cạnh nằm ngang", "triangle={(0, 4), (-2, 0), (4, 0)}, which=altitude, at=1", [S((0, 4), (0, 0)), AX]),
    ("Tiếp tuyến của x^2+y^2=4 qua (2;-3): x = 2", "tangent-to={x^2 + y^2 = 4}, through={(2, -3)}, index=2", [S((2, -3), (2, 0)), AX]),
]
SC["fastgeo", "Geo", "Circle"] = [
    ("Tâm (-1;2), r=3", "center={(-1, 2)}, radius=3", [C(-1, 2, 3), P(-1, 2, "I"), AX]),
    ("Tâm (2;-1), r=1.5", "center={(2, -1)}, radius=1.5", [C(2, -1, 1.5), P(2, -1, "I"), AX]),
    ("Tâm (0;0), r=4", "center={(0, 0)}, radius=4", [C(0, 0, 4), P(0, 0, "O"), AX]),
    ("Qua ba điểm (0;0), (4;0), (0;2)", "points={{(0,0), (4,0), (0,2)}}", [C(2, 1, 5**.5), P(2, 1, "I"), AX]),
    ("Nội tiếp tam giác vuông 3-4-5", "triangle={(0, 0), (3, 0), (0, 4)}, which=incircle", [C(1, 1, 1), P(1, 1, "I"), AX]),
]
def _tri(cap, a, b, c):
    return (cap, f"points={{{{({a[0]}, {a[1]}), ({b[0]}, {b[1]}), ({c[0]}, {c[1]})}}}}", poly(a, b, c, names="ABC") + [T("A"), T("B"), T("C")])
SC["fastgeo", "Geo", "Triangle"] = [
    _tri("Tam giác tù", (-2, 0), (4, 0), (0, 1.5)), _tri("Tam giác nhọn", (-1, -1), (3, 0), (1, 4)),
    _tri("Tam giác cân, đỉnh dưới", (-3, 2), (2, 2), (-.5, -2)), _tri("Tam giác vuông dẹt", (0, 0), (6, 0), (0, 2.5))]
def _pg(cap, *pts):
    return (cap, "points={{" + ", ".join(f"({x}, {y})" for x, y in pts) + "}}", poly(*pts))
SC["fastgeo", "Geo", "Polygon"] = [
    _pg("Ngũ giác lồi", (0, 0), (3, 0), (4, 2), (1.5, 4), (-1, 2)), _pg("Tứ giác lõm", (0, 0), (4, 0), (1, 1), (0, 4)),
    _pg("Lục giác tâm O", (-2, 0), (-1, 2), (1, 2), (2, 0), (1, -2), (-1, -2)),
    _pg("Chữ L sáu cạnh", (0, 0), (4, 0), (4, 1), (1, 1), (1, 3), (0, 3))]
SC["fastgeo", "Geo", "Conic"] = [
    (f"Elip tâm ({h};{k}), bán trục {a} và {b}", f"kind=ellipse, center={{({h}, {k})}}, semi-axes={{{a}, {b}}}", [PF(f"{h}+{a}*cos(t)", f"{k}+{b}*sin(t)"), AX])
    for h, k, a, b in [(1, -1, 5, 3), (-2, 1, 4, 1.5), (0, 0, 3, 3), (0, 1, 1.5, 4)]]
SC["fastgeo", "Geo", "Conic"] += [
    ("Hyperbol bán trục 3 và 2", "kind=hyperbola, semi-axes={3, 2}", [PF("3/cos(t)", "2*tan(t)", -1, 1), PF("-3/cos(t)", "2*tan(t)", -1, 1), S((-3, -2), (3, 2)), S((-3, 2), (3, -2)), AX]),
    ("Parabol y^2 = 4x", "vertex={(0, 0)}, focal-parameter=2", [PF("t*t/4", "t", -4, 4), P(1, 0, "F"), AX]),
    ("Elip nghiêng 30 độ, bán trục 4 và 2", "kind=ellipse, semi-axes={4, 2}, angle=30", [PF("4*cos(t)*cos(pi/6)-2*sin(t)*sin(pi/6)", "4*cos(t)*sin(pi/6)+2*sin(t)*cos(pi/6)"), AX])]
SC["fastgeo", "Geo", "Polygon"] += [
    ("Lục giác đều tâm (0;0), bán kính 2", "center={(0, 0)}, radius=2, n=6", poly((-1, -3**.5), (1, -3**.5), (2, 0), (1, 3**.5), (-1, 3**.5), (-2, 0)))]
SC["fastgeo", "Geo", "Arc"] = [
    ("Cung 120 độ của x^2+y^2=9", "circle={x^2 + y^2 = 9}, from-angle=0, to-angle=120", [PF("3*cos(t)", "3*sin(t)", 0, 2 * pi / 3), P(3, 0, "A"), P(-1.5, 2.598, "B"), P(0, 0, "O"), AX]),
    ("Hình quạt từ -30 đến 60 độ", "circle={x^2 + y^2 = 16}, from-angle=-30, to-angle=60, shape=sector", [PF("4*cos(t)", "4*sin(t)", -pi / 6, pi / 3), S((0, 0), (3.464, -2)), S((0, 0), (2, 3.464)), AX]),
    ("Hình viên phân có dây (3;0)-(-3;0)", "points={(3, 0), (0, 3), (-3, 0)}, shape=segment", [PF("3*cos(t)", "3*sin(t)", 0, pi), S((-3, 0), (3, 0)), AX]),
    ("Vành khăn từ 45 đến 180 độ, bán kính 1 và 3", "circle={x^2 + y^2 = 9}, from-angle=45, to-angle=180, shape=annulus, inner-radius=1", [PF("3*cos(t)", "3*sin(t)", pi / 4, pi), PF("cos(t)", "sin(t)", pi / 4, pi), S((-3, 0), (-1, 0)), AX])]
SC["fastgeo", "Geo", "Transform"] = [
    (f"Tịnh tiến ({x};{y}) theo ({u};{v})", f"kind=translation, object={{({x}, {y})}}, vector={{({u}, {v})}}", [P(x, y, "M"), P(x + u, y + v, "M'"), S((x, y), (x + u, y + v)), AX])
    for x, y, u, v in [(2, -1, 3, 4), (-1, 3, 2, -2), (1, 1, -3, 1), (-2, -2, 0, 5)]] + [
    ("Quay (4;1) quanh (1;1) góc 60 độ", "kind=rotation, object={(4, 1)}, center={(1, 1)}, angle=60", [P(4, 1, "M"), P(2.5, 3.598, "M'"), P(1, 1, "I"), S((1, 1), (4, 1)), S((1, 1), (2.5, 3.598)), T("60"), AX]),
    ("Quay (0;4) quanh O góc -135 độ", "kind=rotation, object={(0, 4)}, center={(0, 0)}, angle=-135", [P(0, 4, "M"), P(2.828, -2.828, "M'"), P(0, 0, "I"), S((0, 0), (0, 4)), S((0, 0), (2.828, -2.828)), T("-135"), AX]),
    ("Vị tự tâm (-1;0), tỉ số 5/2, điểm (1;1)", "kind=homothety, object={(1, 1)}, center={(-1, 0)}, ratio=5/2", [P(1, 1, "M"), P(4, 2.5, "M'"), P(-1, 0, "I"), S((-1, 0), (4, 2.5)), AX]),
    ("Đối xứng tâm (1;2), điểm (3;-1)", "kind=point-reflection, object={(3, -1)}, center={(1, 2)}", [P(3, -1, "M"), P(-1, 5, "M'"), P(1, 2, "I"), S((3, -1), (-1, 5)), AX]),
    ("Đối xứng trục x-2y+2=0, điểm (3;0)", "kind=line-reflection, object={(3, 0)}, axis={x - 2y + 2 = 0}", [P(3, 0, "M"), P(1, 4, "M'"), S((3, 0), (1, 4)), S((0, 1), (4, 3)), AX]),
    ("Đối xứng tam giác qua trục Oy", "kind=line-reflection, object={(1, 0), (4, 0), (1, 3)}, axis={x = 0}", [*poly((1, 0), (4, 0), (1, 3)), *poly((-1, 0), (-4, 0), (-1, 3)), AX])]
SC["fastgeo", "Geo", "Mark"] = [
    ("Góc 60 độ có tên", "kind=angle, points={(3, 0), (0, 0), (1, 1.7320508)}, label={$60^\\circ$}", [S((0, 0), (3, 0)), S((0, 0), (1, 1.7320508)), T("60")]),
    ("Góc vuông tại (0;0)", "kind=right-angle, points={(3, 0), (0, 0), (0, 2)}", [S((0, 0), (3, 0)), S((0, 0), (0, 2))]),
    ("Hai đoạn bằng nhau", "kind=equal, segments={M-N, P-Q}, count=2", [S((0, 0), (3, 0)), S((0, 2), (0, 5))], "",
     "".join(rf"\GeoSolvePoint{{id={n}, coords={{{c}}}}}" for n, c in [("M", "(0, 0)"), ("N", "(3, 0)"), ("P", "(0, 2)"), ("Q", "(0, 5)")])),
    ("Độ dài 5 của đoạn (0;0)-(3;4)", "kind=length, points={(0, 0), (3, 4)}", [S((0, 0), (3, 4)), N(5)])]
SC["fastgeo", "Geo", "Sphere"] = [
    (f"Mặt cầu tâm ({c}), R={r}", f"center={{({c})}}, radius={r}", [C(None, None, r), T(f"{r}")])
    for c, r in [("0, 0, 0", 2.5), ("1, -2, 3", 4), ("-1, 1, 0", 1.2), ("0, 0, 5", 6)]]
def _s3(x, y, z):
    """Chiếu vuông góc: mắt ở góc 30 độ quanh Oz, sin của góc nâng bằng 0,3."""
    return -x / 2 + y * 3**.5 / 2, -.3 * (x * 3**.5 / 2 + y / 2) + z * .91**.5
def _e3(*edges): return [S(_s3(*a), _s3(*b)) for a, b in edges]
def _box(a, b, c):
    q = [(0, 0), (a, 0), (a, b), (0, b)]
    return [e for i in range(4) for e in (((*q[i], 0), (*q[(i + 1) % 4], 0)), ((*q[i], c), (*q[(i + 1) % 4], c)), ((*q[i], 0), (*q[i], c)))]
SC["fastgeo", "Geo", "Plane"] = [
    ("x/3 + y/4 + z/2 = 1 theo ba điểm trên trục", "points={(3, 0, 0), (0, 4, 0), (0, 0, 2)}", _e3(((3, 0, 0), (0, 4, 0)), ((0, 4, 0), (0, 0, 2)), ((0, 0, 2), (3, 0, 0)))),
    ("Mặt z = 2, song song với Oxy", "eq={z = 2}", _e3(((2, 2, 2), (-2, 2, 2)), ((-2, -2, 2), (2, -2, 2)))),
    ("Trung trực của (1;0;0) và (3;2;2)", "midperp-of={(1, 0, 0), (3, 2, 2)}", _e3(((4, 0, 0), (0, 4, 0)), ((0, 4, 0), (0, 0, 4)))),
    ("x + y + z = 2, nhìn đẳng cự", "eq={x + y + z = 2}", [T("x")], "camera=isometric")]
SC["fastgeo", "Geo", "Solid"] = [
    ("Hình hộp chữ nhật 3, 4, 2", "kind=box, sizes={3, 4, 2}", _e3(*_box(3, 4, 2))),
    ("Tứ diện vuông S.ABC", "kind=tetrahedron, points={S = (0, 0, 4), A = (0, 0, 0), B = (3, 0, 0), C = (0, 4, 0)}", _e3(((0, 0, 4), (0, 0, 0)), ((0, 0, 4), (3, 0, 0)), ((0, 0, 4), (0, 4, 0)), ((3, 0, 0), (0, 4, 0))) + [T("S"), T("A"), T("B"), T("C")]),
    ("Chóp tứ giác đều, đáy cạnh 4, cao 5", "kind=pyramid, base={A = (0, 0, 0), B = (4, 0, 0), C = (4, 4, 0), D = (0, 4, 0)}, apex={S = (2, 2, 5)}", _e3(((2, 2, 5), (0, 0, 0)), ((2, 2, 5), (4, 0, 0)), ((2, 2, 5), (4, 4, 0)), ((2, 2, 5), (0, 4, 0))) + [T("S"), T("D")]),
    ("Lăng trụ tam giác cao 4", "kind=prism, base={A = (0, 0, 0), B = (3, 0, 0), C = (0, 3, 0)}, height=4", _e3(((0, 0, 0), (0, 0, 4)), ((3, 0, 0), (3, 0, 4)), ((0, 3, 0), (0, 3, 4)), ((3, 0, 4), (0, 3, 4)))),
    ("Hình nón bán kính 2, cao 4", "kind=cone, center={(0, 0, 0)}, radius=2, height=4", [P(0, 0), P(*_s3(0, 0, 4)), S((1.97512, .09434), (0, 3.81576)), S((-1.97512, .09434), (0, 3.81576)), T("S"), T("O")]),
    ("Hình trụ bán kính 2, cao 3", "kind=cylinder, center={(0, 0, 0)}, radius=2, height=3", _e3(((1, -(3**.5), 0), (1, -(3**.5), 3)), ((-1, 3**.5, 0), (-1, 3**.5, 3))) + [T("O")])]
SC["fastgeo", "Geo", "Point"] += [
    ("Điểm (2;3;4) trong không gian", "coords={(2, 3, 4)}", [P(*_s3(2, 3, 4))] + _e3(((2, 3, 4), (2, 3, 0)), ((2, 3, 0), (2, 0, 0)), ((2, 3, 0), (0, 3, 0))))]
SC["fastgeo", "Geo", "Line"] += [
    ("Đoạn (1;0;2)-(3;3;0) trong không gian", "points={A = (1, 0, 2), B = (3, 3, 0)}", _e3(((1, 0, 2), (3, 3, 0))) + [T("A"), T("B")])]
SC["fastgeo", "Geo", "Transform"] += [
    ("Nghịch đảo điểm (3;0) qua x^2+y^2=4", "kind=inversion, object={(3, 0)}, circle={x^2 + y^2 = 4}", [P(3, 0), P(4 / 3, 0), C(0, 0, 2)]),
    ("Đối xứng (1;2;3) qua mặt z = 0", "kind=plane-reflection, object={(1, 2, 3)}, plane={z = 0}", [P(*_s3(1, 2, 3)), P(*_s3(1, 2, -3))])]
_th = lambda *ps: ", ".join(f"({x}, {y})" for x, y in ps)
SC["fastgeo", "Geo", "Theorem"] = [
    ("Newton: ba trung điểm thẳng hàng", "kind=newton, points={A = (0, 0), B = (4, 0), C = (3, 2), D = (1, 3)}", poly((0, 0), (4, 0), (3, 2), (1, 3)) + [P(1.5, 1), P(2.5, 1.5), P(4.3, 2.4), S((1.5, 1), (4.3, 2.4)), T("A"), T("C")]),
    ("Pascal trên đường tròn bán kính 5", "kind=pascal, points={A = (5, 0), B = (-3, 4), C = (-3, -4), D = (3, 4), E = (3, -4), F = (-5, 0)}", [P(5, 0), P(-3, 4), P(-3, -4), P(3, 4), P(3, -4), P(-5, 0), P(3, 1), P(-3, -1), P(0, 0), S((-3, -1), (3, 1)), T("A"), T("F")]),
    ("Pappus trên hai đường thẳng", "kind=pappus, points={" + _th((0, 0), (2, 0), (5, 0), (0, 3), (1, 4), (4, 7)) + "}", [P(0, 0), P(2, 0), P(5, 0), P(0, 3), P(1, 4), P(4, 7), S((0, 0), (5, 0)), S((0, 3), (4, 7))]),
    ("Desargues, tâm phối cảnh (-2; -1)", "kind=desargues, objects={{" + _th((0, 0), (4, 0), (1, 3)) + "}, {" + _th((2, 1), (16, 2), (2.5, 5)) + "}}", poly((0, 0), (4, 0), (1, 3)) + poly((2, 1), (16, 2), (2.5, 5)) + [P(-2, -1), P(-2, 6), P(3, 9), P(-12, 0), S((-12, 0), (3, 9))]),
    ("Monge: ba tâm vị tự ngoài thẳng hàng", "kind=monge, objects={x^2 + y^2 = 1, (x - 5)^2 + y^2 = 4, (x - 2)^2 + (y - 5)^2 = 9}", [C(0, 0, 1), C(5, 0, 2), C(2, 5, 3), P(-5, 0), P(-1, -2.5), P(11, -10)]),
    ("Miquel của bốn đường thẳng", "kind=miquel, objects={{" + "}, {".join(_th(*l) for l in (((0, 0), (1, 0)), ((0, 0), (1, 2)), ((4, 0), (3, 2)), ((0, 1), (5, 2)))) + "}}", [P(0, 0), P(4, 0), P(2, 4), P(.332075, 3.362264), C(2, 1.5, 2.5), C(-.310606, 1.108586, 2.343524)]),
    ("Poncelet: bốn đường tròn chín điểm", "kind=poncelet, points={" + _th((0, 0), (4, 0), (1, 3), (5, 4)) + "}", poly((0, 0), (4, 0), (1, 3)) + [P(5, 4), P(2.28122, 1.799809), C(1.5, 1, 1.25**.5)]),
    ("Con bướm: M là trung điểm của XY", "kind=butterfly, circle={x^2 + y^2 = 25}, midpoint={M = (0, 3)}, lines={{(0, 3), (1, 4)}, {(0, 3), (-1, 4)}}", [C(0, 0, 5), P(0, 3), P(2.49878, 3), P(-2.49878, 3), S((-4, 3), (4, 3)), T("M")])]
SC["fastgeo", "Geo", "Locus"] = [
    ("Elip (3cos t; 2sin t)", "point={(3cos(t), 2sin(t))}, var=t, domain={[0, 2pi]}, is-cycle", [PF("3*cos(t)", "2*sin(t)"), AX]),
    ("Trung điểm của AM khi M chạy trên đường tròn", "point=%ID%i, var=t, domain={[0, 2pi]}", [PF("3+2*cos(t)", "2*sin(t)"), AX], "",
     r"\GeoSolvePoint{id=%ID%a, coords={(6, 0)}}\GeoDefinePoint{id=%ID%m, coords={(4cos(t), 4sin(t))}}\GeoDefinePoint{id=%ID%i, midpoint-of={%ID%a, %ID%m}}"),
    ("Hypebol (t; 1/t), đứt ở t = 0", "point={(t, 1/t)}, var=t, domain={[-3, 3]}, steps=60", [F("1/x", -3, -.3), F("1/x", .3, 3), AX]),
    ("Diện tích t(6 - t) lớn nhất bằng 9 tại t = 3", "measure={t*(6 - t)}, var=t, domain={[0, 6]}, goal=max", [F("x*(6-x)", 0, 6), P(3, 9), AX])]
def _helix(t): return _s3(2 * cos(t), 2 * sin(t), t / pi)
SC["fastgeo", "Geo", "Locus"] += [
    ("Đường xoắn ốc (2cos t; 2sin t; t/pi)", "point={(2cos(t), 2sin(t), t/pi)}, var=t, domain={[0, 4pi]}, steps=72", [P(*_helix(0)), P(*_helix(4 * pi)), PF("-cos(t)+sin(t)*sqrt(3)", "-.3*(cos(t)*sqrt(3)+sin(t))+t/pi*sqrt(.91)", 0, 4 * pi)])]
SC["fastgeo", "Geo", "Conic"] += [
    ("Elip bán trục 5 và 3 cùng tiêu điểm, đường chuẩn x = ±25/4", "eq={x^2/25 + y^2/9 = 1}", [PF("5*cos(t)", "3*sin(t)"), P(-4, 0), P(4, 0), S((-6.25, -2), (-6.25, 2)), S((6.25, -2), (6.25, 2)), AX], "show={axes, foci, directrices}")]
SC["fastgeo", "Geo", "Circle"] += [
    ("Giao của x^2+y^2+z^2 = 25 và z = 3: tâm (0;0;3), bán kính 4", "meet={x^2 + y^2 + z^2 = 25, z = 3}", [PF("4*(-cos(t)+sin(t)*sqrt(3))/2", "-1.2*(cos(t)*sqrt(3)+sin(t))/2+3*sqrt(.91)")])]
SC["fastgeo", "Geo", "Solid"] += [
    ("Tứ diện, làm nổi mặt SBC", "kind=tetrahedron, points={S = (0, 0, 4), A = (0, 0, 0), B = (4, 0, 0), C = (0, 4, 0)}", _e3(((0, 0, 4), (4, 0, 0)), ((0, 0, 4), (0, 4, 0)), ((4, 0, 0), (0, 4, 0))) + [ROLE("region.highlight"), T("S")], "highlight=SBC"),
    ("Lăng trụ xiên, cạnh bên (1;1;4)", "kind=prism, base={(0, 0, 0), (3, 0, 0), (0, 3, 0)}, vector={(1, 1, 4)}", _e3(((3, 0, 0), (4, 1, 4)), ((0, 3, 0), (1, 4, 4)), ((4, 1, 4), (1, 4, 4))))]
SC["fastgeo", "Geo", "Transform"] += [
    ("Đối xứng trượt (1;2;3) qua z = 0, vectơ (1;2;0)", "kind=glide-reflection, object={(1, 2, 3)}, axis={z = 0}, vector={(1, 2, 0)}", [P(*_s3(1, 2, 3)), P(*_s3(2, 4, -3))])]
SC["fastgeo", "Geo", "Point"] += [
    ("Giao thứ hai của x^2+4y^2 = 16 và x^2-y^2 = 1: (-2; 1,732)", "meet={x^2 + 4y^2 = 16, x^2 - y^2 = 1}, index=2", [P(-2, 3**.5), AX])]
def _named(obj, like, opts, lead="", **points):
    """Thêm bản gọi theo tên của kịch bản viết thẳng giá trị có chú thích bắt đầu bằng like: khai điểm trước, hình chuẩn giữ nguyên."""
    rows = SC["fastgeo", "Geo", obj]
    [old] = [x for x in rows if x[0].startswith(like)]
    solve = "".join(rf"\GeoSolvePoint{{id={n}, coords={{({c})}}}}" for n, c in points.items())
    rows.append((f"{old[0]} (gọi theo tên)", opts, old[2], "", solve + lead))
_named("Line", "Qua (0;5)", "points={A, B}", A="0, 5", B="2, -3")
_named("Line", "Đường cao", "triangle=T, which=altitude, at=1", r"\GeoSolveTriangle{id=T, points={A, B, C}}", A="0, 4", B="-2, 0", C="4, 0")
_named("Circle", "Tâm (-1;2)", "center=I, radius=3", I="-1, 2")
_named("Circle", "Nội tiếp", "triangle=T, which=incircle", r"\GeoSolveTriangle{id=T, points={A, B, C}}", A="0, 0", B="3, 0", C="0, 4")
_named("Triangle", "Tam giác tù", "points={A, B, C}", A="-2, 0", B="4, 0", C="0, 1.5")
_named("Polygon", "Tứ giác lõm", "points={A, B, C, D}", A="0, 0", B="4, 0", C="1, 1", D="0, 4")
_named("Conic", "Parabol y^2", "vertex=O, focal-parameter=2", O="0, 0")
_named("Arc", "Hình viên phân", "points={A, B, C}, shape=segment", A="3, 0", B="0, 3", C="-3, 0")
_named("Transform", "Quay (0;4)", "kind=rotation, object=M, center=I, angle=-135", M="0, 4", I="0, 0")
_named("Transform", "Đối xứng tam giác", "kind=line-reflection, object=T, axis=d", r"\GeoSolveTriangle{id=T, points={A, B, C}}\GeoSolveLine{id=d, eq={x = 0}}", A="1, 0", B="4, 0", C="1, 3")
_named("Plane", "x/3 + y/4", "points={A, B, C}", A="3, 0, 0", B="0, 4, 0", C="0, 0, 2")
_named("Sphere", "Mặt cầu tâm (1, -2, 3)", "center=I, radius=4", I="1, -2, 3")
_named("Solid", "Tứ diện vuông", "kind=tetrahedron, points={S, A, B, C}", S="0, 0, 4", A="0, 0, 0", B="3, 0, 0", C="0, 4, 0")
_named("Theorem", "Newton", "kind=newton, points={A, B, C, D}", A="0, 0", B="4, 0", C="3, 2", D="1, 3")
_named("Mark", "Góc vuông", "kind=right-angle, points={A, O, B}", A="3, 0", O="0, 0", B="0, 2")
# ---------------------------------------------------------------- GraphCompute
def _gr(cap, v, e, d=False):
    return (cap, f"vertices={{{v}}}, edges={{{', '.join(e.split())}}}" + (", directed=true" if d else ""), [G(e, d)])
SC["fastgraph", "Graph", "Graph"] = [
    _gr("Vô hướng, 6 đỉnh, 8 cạnh có trọng số", "A, B, C, D, E, F", "A-B:4 B-C:2 C-D:5 D-E:1 E-F:3 A-C:7 B-D:8 D-F:6"),
    _gr("Không liên thông: tam giác và một cạnh", "A, B, C, D, E", "A-B:2 B-C:3 C-A:1 D-E:4"),
    _gr("Chu trình có hướng 5 đỉnh", "1, 2, 3, 4, 5", "1-2:1 2-3:2 3-4:3 4-5:4 5-1:5", True),
    _gr("Hai phía đầy đủ K(3,3)", "A, B, C, X, Y, Z", "A-X:1 A-Y:2 A-Z:3 B-X:4 B-Y:5 B-Z:6 C-X:7 C-Y:8 C-Z:9")]
def _pa(cap, e, s, t, hl): return (cap, f"graph={{{', '.join(e.split())}}}, source={s}, target={t}", [G(e), HL(hl)])
SC["fastgraph", "Graph", "Path"] = [
    _pa("Đường vòng rẻ hơn cạnh trực tiếp: A-C-D-B-E = 7", "A-B:10 A-C:2 C-D:2 D-B:2 B-E:1", "A", "E", "A-C C-D D-B B-E"),
    _pa("Hai nhánh S đến T: S-B-C-T = 16", "S-A:6 S-B:3 A-C:4 B-C:6 C-T:7", "S", "T", "S-B B-C C-T"),
    _pa("Bẫy cạnh trực tiếp A-D=9: A-B-C-D = 3", "A-B:1 B-C:1 C-D:1 A-D:9", "A", "D", "A-B B-C C-D"),
    _pa("6 đỉnh: A-B-C-D-F = 10", "A-B:2 A-C:5 B-C:1 B-D:7 C-D:3 C-E:8 D-F:4 E-F:1", "A", "F", "A-B B-C C-D D-F")]
def _mst(cap, e, hl): return (cap, f"graph={{{', '.join(e.split())}}}", [G(e), HL(hl)])
SC["fastgraph", "Graph", "Tree"] = [
    _mst("Cây khung nhỏ nhất, trọng số 10", "A-B:4 B-C:2 C-D:5 D-E:1 A-C:7 B-D:3 C-E:6", "D-E B-C B-D A-B"),
    _mst("Trên K4, trọng số 6", "A-B:3 B-C:1 C-D:4 D-A:2 A-C:5 B-D:6", "B-C D-A A-B"),
    _mst("Hai tam giác nối cầu, trọng số 9", "A-B:1 B-C:2 C-A:3 C-D:4 D-E:2 E-C:5", "A-B B-C C-D D-E"),
    _mst("5 đỉnh, trọng số 15", "P-Q:9 P-R:4 Q-R:3 R-S:6 S-T:2 Q-T:8 R-T:7", "S-T Q-R P-R R-S")]
def _net(cap, args, e, *rest, draw=""): return (cap, f"{args}graph={{{', '.join(e.split())}}}", [G(e), *rest]) + ((draw,) if draw else ())
_F5 = "A-B:3 A-C:4 A-D:2 B-C:5 B-D:6 C-D:1 B-E:2 D-E:7 C-E:3"
SC["fastgraph", "Graph", "Circuit"] = [
    ("Euler: các cạnh đánh số theo thứ tự đi", "kind=euler, graph={A-B, B-C, C-A, C-D, D-E, E-C}", [G("A-B:1 B-C:2 C-D:3 D-E:4 E-C:5 C-A:6")]),
    _net("Chu trình Hamilton ngắn nhất", "kind=hamilton, ", "A-B:3 A-C:4 A-D:2 B-C:5 B-D:6 C-D:1", HL("A-B B-C C-D D-A"), T("w=11")),
    _net("Người đưa thư đi lại hai cạnh", "kind=postman, ", "A-B:1 B-C:2 C-D:3 D-A:4 A-C:5", HL("A-B B-C"), T("w=18")),
    _net("Hamilton dài nhất", "kind=hamilton, goal=max, ", "A-B:3 A-C:4 A-D:2 B-C:5 B-D:6 C-D:1", HL("A-C C-B B-D D-A"), T("w=17"))]
SC["fastgraph", "Graph", "Flow"] = [
    ("Nút thắt ở cạnh A-T", "graph={S-A:3, A-T:2}, source=S, target=T", [T("2/3"), T("2/2"), HL("A-T")]),
    ("Hai nhánh song song", "graph={S-A:3, A-T:2, S-B:4, B-T:5}, source=S, target=T", [T("2/3"), T("2/2"), T("4/4"), T("4/5"), HL("S-B A-T")]),
    ("Các đường không chung cạnh", "graph={A-B, B-C, A-D, D-C, A-C}, source=A, target=C, disjoint=edge", [ROLE("graph.edge.1"), ROLE("graph.edge.2"), ROLE("graph.edge.3")]),
    ("Các đường không chung đỉnh", "graph={A-M, B-M, M-C, M-D, A-X, X-D}, source=A, target=D, disjoint=vertex", [ROLE("graph.edge.1"), ROLE("graph.edge.2")])]
SC["fastgraph", "Graph", "Matching"] = [
    _net("Hai phía, ghép được hết", "", "A-X A-Y B-X C-Z", HL("A-Y B-X C-Z")),
    _net("Vi phạm điều kiện Hall: A, B, C chỉ kề X, Y", "", "A-X A-Y B-X C-X C-Y D-Y D-Z", HL("A-Y B-X D-Z"), draw="layout=bipartite"),
    _net("Chu trình lẻ 5 đỉnh", "", "A-B B-C C-D D-E E-A", HL("E-A B-C")),
    _net("Hai tam giác nối cầu", "", "A-B B-C C-A C-D D-E E-F F-D", HL("A-B C-D E-F"))]
SC["fastgraph", "Graph", "Coloring"] = [
    _net("Chu trình lẻ cần ba màu", "kind=vertex, ", "A-B B-C C-D D-E E-A", *[ROLE(f"graph.node.{k}") for k in (1, 2, 3)]),
    ("Tô cạnh của K4", "kind=edge, graph={A-B, A-C, A-D, B-C, B-D, C-D}", [ROLE(f"graph.edge.{k}") for k in (1, 2, 3)]),
    ("K5 tô hai màu không có tam giác một màu", "kind=ramsey, graph={A-B, A-C, A-D, A-E, B-C, B-D, B-E, C-D, C-E, D-E}, colors=2, sizes={3, 3}", [ROLE("graph.edge.1"), ROLE("graph.edge.2")]),
    _net("Đồ thị bánh xe tô không quá năm màu", "kind=five-color, ", "O-A O-B O-C O-D A-B B-C C-D D-A", *[ROLE(f"graph.node.{k}") for k in (1, 2, 3)])]
SC["fastgraph", "Graph", "Extremal"] = [
    _net("Nhóm đầy đủ bốn đỉnh", "kind=clique, ", "A-B A-C A-D B-C B-D C-D D-E E-A", HL("A-B A-C A-D B-C B-D C-D"), ROLE("graph.node.highlight")),
    _net("Tập độc lập lớn nhất của C5", "kind=independent, ", "A-B B-C C-D D-E E-A", ROLE("graph.node.highlight")),
    _net("Lát cắt lớn nhất", "kind=max-cut, ", "A-B B-C C-D D-A A-C", HL("A-B B-C C-D D-A"), ROLE("graph.node.1"), ROLE("graph.node.2")),
    _net("Có C4 trong đồ thị", "kind=forbidden, subgraph=C4, ", "A-B B-C C-D D-A D-E", HL("A-B B-C C-D D-A"))]
SC["fastgraph", "Graph", "Tournament"] = [
    ("Ba đội thắng vòng quanh", "edges={A-B, B-C, C-A}", [HL("C-A A-B"), ROLE("graph.node.highlight")]),
    ("Bốn đội, dựng từ dãy điểm", "scores={0, 1, 2, 3}", [HL("D-C C-B B-A"), ROLE("graph.node.highlight")]),
    ("Bốn đội có chu trình", "edges={A-B, B-C, C-A, A-D, B-D, D-C}", [HL("D-C C-A A-B"), ROLE("graph.node.highlight")]),
    ("Năm đội điểm bằng nhau", "scores={2, 2, 2, 2, 2}", [ROLE("graph.node.highlight"), ROLE("graph.arc.highlight")])]
def _lat(cap, pts, dots): return (cap, "points={" + ", ".join(f"({x},{y})" for x, y in pts) + "}", poly(*pts) + [P(*p) for p in dots])
SC["fastgraph", "Graph", "Lattice"] = [
    _lat("Ngũ giác lồi, 9 điểm trong", [(0, 0), (4, 0), (4, 3), (1, 4), (0, 2)], [(2, 1), (3, 3), (1, 3), (0, 1), (4, 2)]),
    _lat("Tam giác nguyên", [(0, 0), (5, 0), (3, 4)], [(3, 3), (4, 2), (1, 1)]),
    _lat("Ngũ giác có tọa độ âm", [(-2, -1), (3, -1), (4, 2), (0, 3), (-3, 1)], [(0, 0), (-2, 1), (0, 2)]),
    _lat("Đa giác lõm", [(0, 0), (5, 0), (5, 4), (2, 2), (0, 4)], [(1, 2), (4, 3), (3, 0)])]
def _hu(cap, pts, hull, extra=(), draw=None): return (cap, "points={" + ", ".join(f"({x},{y})" for x, y in pts) + "}", poly(*hull) + [P(*p) for p in pts] + list(extra)) + ((draw,) if draw else ())
SC["fastgraph", "Graph", "Hull"] = [
    _hu("Hình chữ nhật, một điểm trong", [(0, 0), (4, 0), (4, 3), (1, 1), (0, 3)], [(0, 0), (4, 0), (4, 3), (0, 3)]),
    _hu("Đường kính 5", [(0, 0), (4, 0), (4, 3), (1, 1), (0, 3)], [(0, 0), (4, 0), (4, 3), (0, 3)], [S((0, 0), (4, 3))], "show = diameter"),
    _hu("Tam giác tù: đường tròn có đường kính là cạnh dài", [(0, 0), (6, 0), (3, 1)], [(0, 0), (6, 0), (3, 1)], [C(3, 0, 3)], "show = circle"),
    _hu("Tam giác nhọn: đường tròn ngoại tiếp", [(0, 0), (6, 0), (3, 9), (3, 3)], [(0, 0), (6, 0), (3, 9)], [C(3, 4, 5)], "show = circle")]
def _ti(cap, r, c, rest, items, draw=None): return (cap, f"rows={r}, cols={c}, {rest}", poly((0, 0), (c, 0), (c, r), (0, r)) + items) + ((draw,) if draw else ())
SC["fastgraph", "Graph", "Tiling"] = [
    _ti("Lát 3x4 bằng quân L3", 3, 4, "tile=L3", [S((0, 0), (0, 3))]),
    _ti("Bàn cờ bỏ hai góc: 30 ô đen, 32 ô trắng", 8, 8, "tile=1x2, holes={(1,1), (8,8)}", [S((0, 7), (1, 8)), S((7, 0), (8, 1))], "view = chessboard"),
    _ti("Lớp đường chéo cho quân 1x3", 5, 5, "tile=1x3, holes={(1,1)}", [T("0"), T("1"), T("2")], "view = diagonal"),
    _ti("Lũy thừa căn bậc ba của đơn vị", 4, 4, "tile=1x3, holes={(1,1)}", [S((0, 3), (1, 4))], "view = complex-roots")]
# ---------------------------------------------------------------- LinAlgCompute
SC["fastlinalg", "LP", "System"] = [
    ("Cắt nhau tại (1; -2)", "eq={3x + 2y = -1, x - 4y = 9}, vars={x, y}", [line(3, 2, -1), line(1, -4, 9), P(1, -2), AX]),
    ("Nghiệm phân số (-25/19; 53/19)", "eq={2x - 3y = -11, 5x + 2y = -1}, vars={x, y}", [line(2, -3, -11), line(5, 2, -1), P(-25 / 19, 53 / 19), AX]),
    ("Song song, vô nghiệm", "eq={x + y = 2, 2x + 2y = 7}, vars={x, y}", [line(1, 1, 2), line(1, 1, 3.5), AX]),
    ("Trùng nhau, vô số nghiệm", "eq={x + y = 2, 2x + 2y = 4}, vars={x, y}", [line(1, 1, 2), AX]),
    ("Tham số m vẽ tại m=2, cửa sổ tự chọn", "eq={mx + y = 2, x - my = 1}, vars={x, y}, param=m", [line(2, 1, 2), line(1, -2, 1), AX], "param-values={2}, window={-4, 4, -4, 4}"),
    ("Họ đường, điểm cố định (1; 2)", "eq={mx + y = m + 2, x + 2y = 5}, vars={x, y}, param=m", [line(1, 1, 3), line(-1, 1, 1), line(1, 2, 5), P(1, 2), T("d_1", "d1", "d \\sb {1}"), AX], "param-values={-1, 1}, show=pivot, line-labels=true")]
_R = {"a": "ineq={x >= 0, y >= 0, x <= 4, y <= 4, x + y <= 6}", "b": "ineq={x >= -2, y >= -1, 2x + y <= 4, y - x <= 3}",
      "c": "ineq={x >= 0, y >= 0, 2x + 3y >= 6, x <= 5, y <= 4}"}
_V = {"a": [(0, 0), (4, 0), (4, 2), (2, 4), (0, 4)], "b": [(-2, -1), (2.5, -1), (1 / 3, 10 / 3), (-2, 1)], "c": [(3, 0), (5, 0), (5, 4), (0, 4), (0, 2)]}
SC["fastlinalg", "LP", "Region"] = [
    ("Ngũ giác, có hai điểm thử", _R["a"] + ", test-points={(1,1), (4,3)}", poly(*_V["a"]) + [AX]),
    ("Tứ giác đỉnh phân số", _R["b"], poly(*_V["b"]) + [AX]),
    ("Ngũ giác cắt góc gốc tọa độ", _R["c"], poly(*_V["c"]) + [AX]),
    ("Miền không bị chặn x>=1, y>=2", "ineq={x >= 1, y >= 2}", [P(1, 2), S((1, 2), (1, 2.8)), S((1, 2), (1.8, 2)), AX]),
    ("Hiện điểm nguyên", _R["a"], poly(*_V["a"]) + [P(1, 1), P(2, 2), P(3, 3), AX], "show=lattice"),
    ("Hai bất phương trình đầu", _R["a"], [S((0, 0), (4, 0)), S((0, 0), (0, 4)), AX], "draw-step=2"),
    ("Gạch phần bị loại", _R["a"], [line(1, 1, 6), ROLE("grid"), AX], "outside=hatch, line-labels=eq"),
    ("Vạch dọc bờ, điểm nguyên bên trong", _R["a"], [P(1, 1), P(2, 2), P(3, 2), ROLE("line"), AX], "outside=band, show=lattice-interior"),
    ("Tô phần bị loại, giao điểm với trục", _R["c"], [P(3, 0), P(0, 2), ROLE("plot.region"), AX], "outside=fill, show=intercepts")]
def _ob(cap, r, e, mx, mn, extra=""):
    return (cap, f"region=%ID%r, expr={{{e}}}", poly(*_V[r]) + [P(*mx, "max"), P(*mn, "min"), T("max"), T("min"), AX], extra, f"\\LPSolveRegion{{id=%ID%r, {_R[r]}}}")
SC["fastlinalg", "LP", "Objective"] = [
    _ob("3x+5y: max 26 tại (2;4), min 0 tại (0;0)", "a", "3x + 5y", (2, 4), (0, 0)),
    _ob("-2x+4y: max tại (1/3;10/3), min tại (5/2;-1)", "b", "-2x + 4y", (1 / 3, 10 / 3), (2.5, -1)),
    _ob("x+2y: max 13 tại (5;4), min 3 tại (3;0)", "c", "x + 2y", (5, 4), (3, 0)),
    _ob("Cửa sổ tự chọn", "a", "x + 3y", (2, 4), (0, 0), "window={-1, 7, -1, 7}"),
    ("Đường mức 6 và vectơ tăng", "region={x >= 0, y >= 0, x + y <= 4}, expr={2x + 3y}", [line(2, 3, 12), line(2, 3, 6), P(0, 4, "max"), ROLE("vector"), AX], "levels={max, 6}, show=gradient"),
    ("Bảng giá trị tại các đỉnh", "region={x >= 0, y >= 0, x + y <= 4}, expr={2x + 3y}", [N(0, 8, 12)], "view=table")]
# ---------------------------------------------------------------- ProbCompute
SC["fastprob", "Prob", "Newton"] = [
    ("(2x-3)^5, hệ số đổi dấu", "expr={(2*x-3)^5}", [B(32, -240, 720, -1080, 810, -243), ROLE("chart.series.2")], "highlight = 3"),
    ("(x^2-1/x)^6", "expr={(x^2 - 1/x)^6}", [B(1, -6, 15, -20, 15, -6, 1)]),
    ("(3x+2y)^4", "expr={(3*x + 2*y)^4}", [B(81, 216, 216, 96, 16)]),
    ("(x+1)^8, đối xứng", "expr={(x+1)^8}", [B(*[comb(8, k) for k in range(9)])]),
    ("Tam giác Pascal tới hàng 6", "expr={(x+1)^6}", [N(*range(1, 7), 10, 15, 20)], "view = pascal, highlight = 6")]
SC["fastprob", "Prob", "Classical"] = [
    (f"{a} thuận lợi trên {n}", f"favorable={{{a}}}, omega={{{n}}}", [W(a, n - a), T("A")]) for a, n in [(15, 42), (3, 10), (11, 12), (1, 6)]]
SC["fastprob", "Prob", "Urn"] = [
    ("Không hoàn lại, đúng 2 đỏ: 5/14", "items={red: 4, blue: 3, green: 2}, draws=3, event={red = 2}", [W(5, 9)]),
    ("Có hoàn lại, đúng 2 đỏ: 80/243", "items={red: 4, blue: 3, green: 2}, draws=3, replace=true, event={red = 2}", [W(80, 163)]),
    ("Có thứ tự, đúng 1 đỏ: 10/21", "items={red: 4, blue: 3, green: 2}, draws=3, ordered=true, event={red = 1}", [W(10, 11)]),
    ("Hai màu cân bằng: 5/9", "items={red: 5, blue: 5}, draws=2, event={red = 1}", [W(5, 4)])]
_die = "{1, 2, 3, 4, 5, 6}"
SC["fastprob", "Prob", "SampleSpace"] = [
    ("Hai xúc xắc, tổng từ 10", f"row-labels={_die}, col-labels={_die}, event={{x + y >= 10}}", [T("(4, 6)", "(4,6)", "4,6"), T("(6, 6)", "(6,6)", "6,6")]),
    ("Hai xúc xắc, ghi tổng", f"row-labels={_die}, col-labels={_die}, event={{x + y = 7}}", [N(*range(2, 13))], "view = sum"),
    ("Tung hai đồng xu", "row-labels={S, N}, col-labels={S, N}, event={x = S or y = S}", [T("S"), T("N")], "view = symbol"),
    ("Hai xúc xắc, đếm số ô thuận lợi", f"row-labels={_die}, col-labels={_die}, event={{x = y}}", [N(6, 36)], "show = count")]
SC["fastprob", "Prob", "IncExc"] = [
    ("Ba tập, ngoài hợp còn 15", "counts={A: 45, B: 38, C: 30, A&B: 14, A&C: 10, B&C: 8, A&B&C: 4}, universe=100", [venn(100, 45, 38, 30, 14, 10, 8, 4)]),
    ("Hai tập, ngoài hợp còn 37", "counts={A: 40, B: 35, A&B: 12}, universe=100", [venn(100, 40, 35, None, 12)]),
    ("Ba tập phủ kín vũ trụ", "counts={A: 60, B: 50, C: 40, A&B: 25, A&C: 20, B&C: 15, A&B&C: 10}, universe=100", [venn(100, 60, 50, 40, 25, 20, 15, 10)]),
    ("Hai tập rời nhau, tô phần hợp", "counts={A: 30, B: 20, A&B: 0}, universe=60", [venn(60, 30, 20)], "highlight = {A or B}")]
SC["fastprob", "Prob", "Events"] = [
    ("Ba biến cố độc lập 1/2; 2/5; 1/4", "probabilities={A: 1/2, B: 2/5, C: 1/4}, independent=true", [indep(Q(1, 2), Q(2, 5), Q(1, 4))]),
    ("Hai biến cố xung khắc", "probabilities={A: 2/5, B: 1/4}, exclusive=true", [venn(1, Q(2, 5), Q(1, 4))]),
    ("Biết P(AB)=1/10, tô A mà không B", "probabilities={A: 1/3, B: 1/2, A&B: 1/10}, query={A and not B}", [venn(1, Q(1, 3), Q(1, 2), None, Q(1, 10))]),
    ("Hai biến cố độc lập 3/4; 2/3", "probabilities={A: 3/4, B: 2/3}, independent=true", [indep(Q(3, 4), Q(2, 3))])]
def _tr(cap, br, ch, ask, *draw):
    names = {b.split("/")[0] for b in br.split()} | {c.split("/")[1] for c in ch.split()}
    nums = [b.split("/")[1] for b in br.split()] + [c.split("/")[2] for c in ch.split()]
    pair = lambda s: ", ".join(": ".join(x.rsplit("/", 1)) for x in s.split())
    return (cap, f"branches={{{pair(br)}}}, children={{{pair(ch)}}}, {ask}", [("tree", br.split(), ch.split()), *[T(n) for n in sorted(names)], N(*nums)], *draw)
SC["fastprob", "Prob", "Tree"] = [
    _tr("Bayes ba nguồn, phế phẩm D", "A/0.5 B/0.3 C/0.2", "A/D/0.02 A/G/0.98 B/D/0.05 B/G/0.95 C/D/0.1 C/G/0.9", "hypothesis=C, evidence=D"),
    _tr("Xác suất toàn phần, hai nhánh", "X/0.7 Y/0.3", "X/U/0.4 X/V/0.6 Y/U/0.8 Y/V/0.2", "event=U"),
    _tr("Bayes ba nhánh S và F", "M/0.2 N/0.5 P/0.3", "M/S/0.9 M/F/0.1 N/S/0.6 N/F/0.4 P/S/0.3 P/F/0.7", "hypothesis=M, evidence=S"),
    _tr("Nhánh lệch: bệnh hiếm và xét nghiệm", "D/0.01 H/0.99", "D/T/0.95 D/K/0.05 H/T/0.1 H/K/0.9", "hypothesis=D, evidence=T"),
    ("Bảng các nhánh, xác suất tích", "branches={A: 1/2, B: 1/2}, children={A/X: 1/3, A/Y: 2/3, B/X: 1/4, B/Y: 3/4}, event=X", [T("X"), T("Y"), N(1 / 6, 1 / 8)], "view = table")]
SC["fastprob", "Prob", "Table"] = [
    ("Bảng 2 x 2 có tổng 40; 160; 50; 150; 200", "counts={38, 2; 12, 148}, row-labels={Benh, Khoe}, col-labels={Duong, Am}", [N(38, 2, 12, 148, 40, 160, 50, 150, 200), T("Benh"), T("Am")]),
    ("Bảng 2 x 3 không đặt tên", "counts={8, 5, 2; 3, 9, 6}", [N(8, 5, 2, 15, 18, 33)]),
    ("Bảng đọc thành cây theo hàng", "counts={10, 30; 30, 30}, row-labels={M, F}, col-labels={X, Y}", [T("M"), T("F"), T("X"), N(.4, .6, .25, .75, .5)], "view = tree"),
    ("Bảng xác suất", "probabilities={0.1, 0.2; 0.3, 0.4}, row-labels={M, F}, col-labels={X, Y}", [N(.1, .2, .3, .4, .7, .6), T("F"), T("Y")])]
SC["fastprob", "Prob", "Distribution"] = [
    ("Nhị thức n=10, p=3/10", "kind=binomial, n=10, p=3/10", [B(*binom(10, .3)), AX]),
    ("Siêu bội 20, 7, 5", "kind=hypergeom, population=20, successes=7, draws=5", [B(*[comb(7, k) * comb(13, 5 - k) for k in range(6)]), AX]),
    ("Poisson 3,2 (k tới 10)", "kind=poisson, lambda=3.2, max-k=10", [B(*[3.2**k * exp(-3.2) / factorial(k) for k in range(11)]), AX]),
    ("Nhị thức đối xứng n=4, p=1/2", "kind=binomial, n=4, p=1/2, query={X >= 3}", [B(1, 4, 6, 4, 1), AX]),
    ("Hàm phân phối bậc thang, B(2; 1/2)", "kind=binomial, n=2, p=1/2", [S((0, .25), (1, .25)), S((1, .75), (2, .75)), AX], "view = cdf"),
    ("Bảng phân phối đều 1..4", "kind=uniform, lower=1, upper=4", [N(1, 2, 3, 4, .25)], "view = table")]
SC["fastprob", "Prob", "RV"] = [
    ("Bốn giá trị, xác suất cuối tự bù", "probabilities={-3: 0.2, -1: 0.15, 2: 0.4, 6: auto}, var=X", [B(.2, .15, .4, .25), T("X"), AX]),
    ("Số mặt ngửa của 3 đồng xu", "probabilities={0: 1/8, 1: 3/8, 2: 3/8, 3: 1/8}, var=Y", [B(1, 3, 3, 1), T("Y"), AX]),
    ("Miền lệch âm", "probabilities={-5: 0.1, 0: 0.2, 2: 0.3, 4: 0.4}, var=Z", [B(1, 2, 3, 4), T("Z"), AX]),
    ("Hai giá trị xa nhau", "probabilities={-3: 0.2, 6: 0.8}, var=W", [B(1, 4), T("W"), AX]),
    ("Hàm phân phối bậc thang", "probabilities={1: 1/4, 2: 1/2, 4: 1/4}", [S((1, .25), (2, .25)), S((2, .75), (4, .75)), AX], "view = cdf")]
# ---------------------------------------------------------------- SampleCompute
SC["fastsample", "Sample", "Pair"] = [
    (f"a={a}, b={b}", f"a={a}, b={b}", [P(float(Q(a)), 0, "a"), P(float(Q(b)), 0, "b"), T("a"), T("b"), AX])
    for a, b in [("-7/6", "5/4"), ("11/3", "-8/5"), ("-3/4", "-9/2"), ("0", "12")]]
# ---------------------------------------------------------------- SeqCompute
def balance(p, i, change, n):
    """Số dư sau mỗi kì: tiền góp cuối kì."""
    out = [p]
    for _ in range(n): out.append(out[-1] * (1 + i) + change)
    return out
SC["fastseq", "Seq", "Progression"] = [
    ("CSC giảm: 12; 9; 6; ...", "kind=ap, first-term=12, diff=-3, n=8", [SEQ([12 - 3 * k for k in range(8)]), AX]),
    ("CSN đan dấu, công bội -1/2", "kind=gp, first-term=16, ratio=-1/2, n=6", [SEQ([16 * (-.5)**k for k in range(6)]), AX]),
    ("CSC từ u_3 = 7, u_7 = 15", "kind=ap, given={u_3 = 7, u_7 = 15}, n=6", [SEQ([3 + 2 * k for k in range(6)]), T("3"), N(5, 13), AX], "show-values = true"),
    ("Tổng riêng 4; 6; 7; 7,5 và tổng vô hạn 8", "kind=gp, first-term=4, ratio=1/2, n=4",
     [SEQ([4, 2, 1, .5]), P(1, 4), P(2, 6), P(3, 7), P(4, 7.5), S((.5, 8), (4.5, 8)), AX], "show = {sum, infinite-sum}"),
    ("Nối các số hạng", "kind=gp, first-term=1, ratio=3/2, n=5", [SEQ([1.5**k for k in range(5)]), S((1, 1), (2, 1.5)), S((4, 3.375), (5, 5.0625)), AX], "show = connect"),
    ("Hình vuông lồng nhau, cạnh 4", "kind=gp, first-term=4, ratio={sqrt(2)/2}, n=4", [*[S(a, b) for a, b in [((2, 2), (-2, 2)), ((-2, -2), (2, -2)), ((2, 0), (0, 2)), ((0, -2), (-2, 0)), ((1, 1), (-1, 1))]]], "view = nested-squares"),
    ("Tam giác đều lồng nhau", "kind=gp, first-term=6, ratio=1/2, n=3", [TRI(1, 1, 1)], "view = nested-triangles"),
    ("Bóng nảy từ độ cao 8", "kind=gp, first-term=8, ratio=1/4, n=3", [P(0, 8), P(2 / 2 + 1 / 2 * 1, 2), N(8, 2, .5)], "view = bouncing-ball, show-values = true, decimals = 1"),
    ("Bảng số hạng và tổng", "kind=ap, first-term=1, diff=2, n=5", [N(1, 3, 5, 7, 9, 4, 16, 25)], "view = table, show = sum")]
SC["fastseq", "Seq", "Formula"] = [
    *[(f"u_n = {t}, n tới {n}", f"expr={{{t}}}, n={n}", [SEQ([f(k) for k in range(1, n + 1)]), AX])
      for t, n, f in [("2*n^2 - n", 6, lambda k: 2 * k * k - k), ("(-1)^n/n", 7, lambda k: (-1)**k / k)]],
    ("Giới hạn 3 và dải bán kính 1/2", "expr={(3n-2)/(n+1)}, n=9, epsilon=1/2",
     [SEQ([(3 * k - 2) / (k + 1) for k in range(1, 10)]), S((1, 3), (9, 3)), ROLE("plot.region", "region", "area"), AX], "show = {limit, epsilon-band}"),
    ("Dãy Fibonacci", "recurrence={u_(n+2) = u_(n+1) + u_n}, init={1, 1}, n=7", [SEQ([1, 1, 2, 3, 5, 8, 13]), AX]),
    ("Tổng riêng của n^2 dưới dạng dãy", "sequence=n^2, op=partial-sum, n=5", [SEQ([1, 5, 14, 30, 55]), AX]),
    ("Mạng nhện của u/2 + 3, u_1 = 1", "recurrence={u_(n+1) = u_n/2 + 3}, init=1, n=4",
     [F("x/2+3", 1, 6), S((1, 1), (5, 5)), S((1, 0), (1, 3.5)), S((1, 3.5), (3.5, 3.5)), S((3.5, 3.5), (3.5, 4.75)), P(6, 6), ROLE("plot.identity"), ROLE("plot.cobweb")], "view = cobweb, show = fixed-point"),
    ("Bảng năm số hạng", "expr=n^2, n=5", [N(1, 4, 9, 16, 25)], "view = table")]
SC["fastseq", "Seq", "Finance"] = [
    ("Lãi kép 10000, 8%, 5 kì", "kind=compound, principal=10000, rate=8/100, periods=5", [B(*[1.08**k for k in range(6)]), AX]),
    ("Lãi đơn 5000, 12%, 4 kì", "kind=simple, principal=5000, rate=12/100, periods=4", [B(*[1 + .12 * k for k in range(5)]), AX]),
    ("Góp 500 mỗi kì, 5%, 6 kì", "kind=savings, payment=500, rate=1/20, periods=6", [B(*balance(0, .05, 500, 6)[1:]), AX]),
    ("Vay 1200, gốc trả đều 4 kì, 10%", "kind=loan, principal=1200, rate=1/10, periods=4, method=equal-principal",
     [N(420, 390, 360, 330), AX], "view = breakdown, show-values = true"),
    ("Dòng tiền gửi góp 100", "kind=savings, payment=100, rate=1/10, periods=3", [S((1, 0), (1, -100 / 331)), S((3, 0), (3, 1)), N(331)], "view = cash-flow, show-values = true"),
    ("Bảng trả góp, gốc đều", "kind=loan, principal=1000, rate=1/10, periods=4, method=equal-principal", [N(350, 325, 300, 275, 750, 500, 250, 1250)], "view = table, show = totals")]
_save = r"\SeqSolveFinance{id=p, kind=compound, principal=100, rate=1/10, periods=3}\SeqSolveFinance{id=q, kind=simple, principal=100, rate=12/100, periods=3}"
SC["fastseq", "Seq", "Plans"] = [
    ("Tổng nhận 133,1 và 136", "plans={p, q}, names={A, B}", [B(133.1, 136), T("A"), T("B"), AX], "show-values = true", _save),
    ("Tiền lãi 33,1 và 36", "plans={p, q}", [B(33.1, 36), N(36), AX], "by = interest, show-values = true", _save),
    ("Số dư theo thời gian", "plans={p, q}", [S((0, 100), (1, 110)), S((1, 110), (2, 121)), S((0, 100), (3, 136)), T("p"), T("q"), AX], "view = lines", _save),
    ("Bảng so sánh", "plans={p, q}", [N(133.1, 136, 33.1, 36)], "view = table, decimals = 1", _save)]
# ---------------------------------------------------------------- SetCompute
SC["fastset", "Set", "Finite"] = [
    ("Hợp của {1..4} và {3..6}", "op=union, sets={{1,2,3,4}, {3,4,5,6}}", [SETS(A="1234", B="3456")]),
    ("Giao của {1,2,3} và {2,3,4}", "op=inter, sets={{1,2,3}, {2,3,4}}", [SETS(A="123", B="234")]),
    ("Phần bù trong {1..6}", "op=comp, sets={{1,2,3}}, universe={{1..6}}", [SETS(A="123", U="123456")]),
    ("Tích Descartes 2 x 3", "op=cartesian, sets={{1,2}, {a,b,c}}", [SETS(A="12", B="abc"), *[P(x, y) for x in (1, 2) for y in (1, 2, 3)]]),
    ("Ba tập, phần chung", "op=inter, sets={{1,2,4}, {2,4,5}, {4,6}}", [SETS(A="124", B="245", C="46")]),
    ("Mọi tập con của {a, b, c}", "powerset-of={{a,b,c}}", [T("{a,b,c}", "a,b,c"), T("{a}", "a"), T("{b,c}", "b,c")])]
SC["fastset", "Set", "Relation"] = [
    ("a chia hết b trên ước của 12", "sets={{1,2,3,4,6,12}}, rule={a | b}", [P(1, 1), P(1, 6), P(2, 4), P(3, 6), P(5, 6), T("12")]),
    ("a < b trên {1..4}", "sets={{1..4}}, rule={a < b}", [P(1, 2), P(3, 4), P(1, 4)]),
    ("Hai tập hữu hạn lồng nhau", "sets={{1,2}, {1,2,3}}", [SETS(A="12", B="123")]),
    ("Hai khoảng", "sets={[0, 2], (-1, 3)}", [S((0, 0), (2, 0)), S((-1, -2), (3, -2)), P(0, 0), P(3, -2), T("A"), T("B")])]
SC["fastset", "Set", "RealSet"] = [
    ("Nửa khoảng (-2; 5]", "expr={(-2, 5]}", [S((-2, 0), (5, 0)), P(-2, 0, "-2"), P(5, 0, "5"), N(-2, 5), AX]),
    ("Khoảng rỗng (4; 1)", "expr={(4, 1)}", [T("emptyset", "varnothing", "rỗng")]),
    ("Tia (-inf; 3]", "expr={(-inf, 3]}", [S((-3, 0), (3, 0)), P(3, 0, "3"), N(3), AX]),
    ("Đoạn [1/2; 4]", "expr={[1/2, 4]}", [S((.5, 0), (4, 0)), P(.5, 0, "1/2"), P(4, 0, "4"), N(.5, 4), AX]),
    ("Nghiệm của x^2 - 4 >= 0, gạch phần bỏ", "ineq={x^2 - 4 >= 0}", [S((-3, 0), (-2, 0)), S((2, 0), (3, 0)), P(-2, 0), P(2, 0), N(-2, 2), AX], "outside = hatch"),
    ("Hai tập cùng tập giao", "op=inter, sets={p, q}", [S((1, 0), (3, 0)), S((0, -2), (3, -2)), S((1, -4), (5, -4)), P(0, -2), P(5, -4), T("p"), T("q")],
     "with = {p, q}", r"\SetSolveRealSet{id=p, expr={[0, 3]}}\SetSolveRealSet{id=q, expr={(1, 5]}}")]
SC["fastset", "Set", "Venn"] = [
    ("Ba tập, vũ trụ 40", "counts={A:18, B:14, C:12, A&B:6, A&C:5, B&C:4, A&B&C:2}, universe=40", [venn(40, 18, 14, 12, 6, 5, 4, 2)]),
    ("Hai tập, vũ trụ 50", "counts={A:25, B:20, A&B:9}, universe=50", [venn(50, 25, 20, None, 9)]),
    ("Hai tập rời nhau", "counts={A:10, B:7, A&B:0}, universe=20", [venn(20, 10, 7)]),
    ("A nằm trong B", "counts={A:8, B:20, A&B:8}, universe=30", [venn(30, 8, 20, None, 8)]),
    ("Tô (T hoặc L) trừ H", "counts={T:20, L:18, H:15, T&L:9, T&H:7, L&H:6, neither:2}, universe=36",
     [N(7, 6, 5), T("T"), T("L"), T("H"), ROLE("region.highlight")], "highlight = {(T | L) - H}")]
SC["fastset", "Set", "Hierarchy"] = [
    ("Mỗi vòng một số", "samples={0, -3, 1/2, sqrt(2)}", [T("N"), T("Z"), T("Q"), T("R"), N(0, -3)]),
    ("Căn rút gọn được", "samples={sqrt(9), -sqrt(4), 6/3}", [T("N"), T("R"), N(3, -2, 2)]),
    ("Sáu số tự nhiên", "samples={1, 2, 3, 4, 5, 6}", [N(1, 2, 3, 4, 5, 6)]),
    ("Chỉ có số vô tỉ", "samples={pi, sqrt(2)}", [T("pi"), T("N"), T("R")])]
SC["fastset", "Set", "Logic"] = [
    ("Bảng của p và q", "expr={p & q}", [T("p"), T("q"), N(0, 1)]),
    ("Hằng đúng (p -> q) <-> (!p | q)", "expr={(p -> q) <-> (!p | q)}", [T("p"), T("q"), N(0, 1)]),
    ("De Morgan, ghi Đ và S", "left={!(p & q)}, right={!p | !q}", [T("Đ"), T("S")], "labels = {Đ, S}"),
    ("Suy luận ba chữ", "premises={p -> q, q -> r}, conclusion={p -> r}", [T("p"), T("q"), T("r"), N(0, 1)])]
SC["fastset", "Set", "Karnaugh"] = [
    ("Ba biến, ô 0 2 5 7", "minterms={0, 2, 5, 7}, vars={a, b, c}", [KMAP(3, [0, 2, 5, 7]), T("a"), T("c")]),
    ("Bốn biến, bốn góc", "minterms={0, 2, 8, 10}, vars={a, b, c, d}", [KMAP(4, [0, 2, 8, 10]), T("a"), T("d")]),
    ("Hai biến, ô 1 3", "minterms={1, 3}, vars={a, b}", [KMAP(2, [1, 3]), T("a"), T("b")]),
    ("Bốn biến, tám ô", "minterms={0, 1, 2, 3, 8, 9, 10, 11}, vars={a, b, c, d}", [KMAP(4, [0, 1, 2, 3, 8, 9, 10, 11]), T("a"), T("d")]),
    ("Từ biểu thức ab + a'c, tô nhóm 1", "expr={ab + a'c}", [KMAP(3, [1, 3, 6, 7]), ROLE("region.highlight")], "highlight = 1")]
# ---------------------------------------------------------------- StatCompute
def _ds(cap, d, extra=""): return (cap, f"data={{{', '.join(map(str, d))}}}{extra}", [P(x, None) for x in sorted(set(d))] + [AX])
SC["faststat", "Stat", "Dataset"] = [
    _ds("12 số liệu, ngoại lệ 95", [12, 15, 15, 18, 20, 20, 22, 24, 25, 28, 30, 95]), _ds("Có trọng số", [2, 4, 6, 8, 10], ", weights={1, 2, 4, 2, 1}"),
    _ds("Có số âm và giá trị lặp", [-5, -2, 0, 0, 3, 7, 12]), _ds("Hai cụm tách rời", [1, 1, 2, 2, 9, 9, 10]),
    ("Biểu đồ cột tần số 4; 9; 6; 1", "freq-table={5: 4, 6: 9, 7: 6, 8: 1}", [B(4, 9, 6, 1), N(5, 6, 7, 8), AX], "view = bars"),
    ("Biểu đồ hộp, ngoại lệ 60", "data={2, 8, 9, 10, 12, 13, 60}", [P(60, None), AX], "view = box"),
    ("Biểu đồ quạt của ba nhãn", "freq-table={A: 3, B: 5, C: 2}", [T("A"), T("B"), T("C")], "view = pie"),
    ("Đường tần số tích lũy 2; 5; 9; 10", "freq-table={1: 2, 2: 3, 3: 4, 4: 1}", [P(1, 2), P(2, 5), P(3, 9), P(4, 10), AX], "view = ogive"),
    ("Hàm phân phối thực nghiệm", "freq-table={1: 2, 2: 3, 4: 5}", [S((1, .2), (2, .2)), S((2, .5), (4, .5)), AX], "view = cdf"),
    ("Bảng tần số", "freq-table={5: 4, 6: 9, 7: 6}", [N(5, 6, 7, 4, 9)], "view = table")]
def _gp(cap, e, f): return (cap, "bins={" + ", ".join(f"[{a},{b})" for a, b in zip(e, e[1:])) + f"}}, freqs={{{', '.join(map(str, f))}}}", [H(e, f), AX])
SC["faststat", "Stat", "Grouped"] = [
    _gp("5 lớp không đều", [0, 10, 20, 35, 50, 80], [6, 14, 18, 9, 3]), _gp("3 lớp, lớp giữa rộng gấp đôi", [0, 5, 15, 20], [10, 12, 8]),
    _gp("4 lớp đều", [10, 20, 30, 40, 50], [4, 15, 11, 5]), _gp("Miền có số âm", [-10, 0, 10, 20], [5, 9, 2]),
    (*_gp("Đa giác tần số", [0, 10, 20, 30], [4, 9, 5])[:2], [P(5, 4), P(15, 9), P(25, 5), AX], "view = polygon"),
    (*_gp("Đường tích lũy 4; 13; 18", [0, 10, 20, 30], [4, 9, 5])[:2], [P(0, 0), P(10, 4), P(20, 13), P(30, 18), AX], "view = ogive"),
    (*_gp("Bảng tần số ghép nhóm", [0, 10, 20, 30], [4, 9, 5])[:2], [N(4, 9, 5)], "view = table")]
SC["faststat", "Stat", "Bivariate"] = [
    (cap, f"x-vals={{{', '.join(map(str, x))}}}, y-vals={{{', '.join(map(str, y))}}}", reg(x, y) + [AX]) for cap, x, y in [
        ("Tương quan dương mạnh", [1, 2, 3, 4, 5], [2.1, 3.9, 6.2, 7.8, 10.1]), ("Tương quan âm", [1, 2, 3, 4, 5], [9, 7, 5.5, 3, 1.5]),
        ("Gần như không tương quan", [10, 20, 30, 40], [12, 15, 11, 14]), ("Có tọa độ âm", [-2, -1, 0, 1, 3], [-3, -1, 0, 2, 5])]]
SC["faststat", "Stat", "Contingency"] = [
    ("Bảng 2 x 2 có tổng 30; 70; 40; 60; 100", "counts={10, 20; 30, 40}, row-labels={Nam, Lan}, col-labels={Do, Xanh}", [N(10, 20, 40, 70, 60, 100), T("Nam"), T("Xanh")]),
    ("Bảng 2 x 3 không đặt tên", "counts={8, 5, 2; 3, 9, 6}", [N(8, 5, 2, 15, 18, 33)]),
    ("Cột ghép theo hàng", "counts={8, 5, 2; 3, 9, 6}", [B(8, 5, 2, 3, 9, 6), AX], "view = bars"),
    ("Bảng một hàng", "counts={4, 7, 9}, col-labels={A, B, C}", [N(4, 7, 9, 20), T("C")])]
SC["faststat", "Stat", "Series"] = [
    ("Một dãy theo năm", "values={3, 5, 4, 8}, labels={2021, 2022, 2023, 2024}", [N(2021, 2024), ROLE("chart.series.1"), AX]),
    ("Hai dãy, có dãy giảm", "columns={3, 5, 8; 6, 4, 2}, labels={A, B, C}, row-labels={Nam, Lan}", [ROLE("chart.series.2"), T("Nam"), T("Lan"), AX]),
    ("Cột của một dãy", "values={3, 5, 8}, labels={A, B, C}", [B(3, 5, 8), T("A"), AX], "view = bars"),
    ("Cột chồng của hai dãy", "columns={3, 5, 8; 4, 6, 2}, labels={A, B, C}", [P(.7, 3), P(.7, 7), P(1.7, 5), P(1.7, 11), P(2.7, 8), P(2.7, 10), AX], "view = stacked"),
    ("Bảng của hai dãy", "columns={3, 5, 8; 4, 6, 2}, labels={A, B, C}, row-labels={Nam, Lan}", [N(3, 5, 8, 4, 6, 2), T("Lan")], "view = table")]
# ---------------------------------------------------------------- TrigCompute
def on(*ts): return [P(cos(t), sin(t)) for t in ts]                 # điểm trên đường tròn đơn vị
SC["fasttrig", "Trig", "Angle"] = [
    *((cap, f"angle={{{a}}}, unit={u}", [C(0, 0, 1), P(cos(r), sin(r), "P"), S((0, 0), (cos(r), sin(r))), AX]) for cap, a, u, r in [
        ("-5pi/6, góc phần tư III", "-5pi/6", "rad", -5 * pi / 6), ("420 độ, quá một vòng", "420", "deg", pi / 3),
        ("3pi/4, góc phần tư II", "3pi/4", "rad", 3 * pi / 4), ("-90 độ, nằm trên trục", "-90", "deg", -pi / 2)]),
    ("Ba điểm đều, có đa giác", "angles={0, 2pi/3, 4pi/3}", [C(0, 0, 1), *on(0, 2 * pi / 3, 4 * pi / 3), S((1, 0), (-.5, .8660)), AX], "show=polygon"),
    ("sin x = 1/2 trên trục sin", "ratio-name=sin, value=1/2", [C(0, 0, 1), *on(pi / 6, 5 * pi / 6), P(0, .5), AX], "view=axis-line"),
    ("tan x = 2 trên trục tang", "ratio-name=tan, value=2", [C(0, 0, 1), P(1, 2), P(.4472, .8944), P(-.4472, -.8944), AX], "view=axis-line")]
SC["fasttrig", "Trig", "RootSet"] = [
    ("pi/6 + k2pi và 5pi/6 + k2pi", "families={pi/6 + k*2pi, 5pi/6 + k*2pi}", [C(0, 0, 1), *on(pi / 6, 5 * pi / 6), AX]),
    ("Bốn điểm pi/4 + k pi/2", "families={pi/4 + k*pi/2}", [C(0, 0, 1), *on(pi / 4, 3 * pi / 4, 5 * pi / 4, 7 * pi / 4), AX]),
    ("k pi/3 bỏ các điểm sin x = 0", "families={k*pi/3}, exclude={sin(x) = 0}", [C(0, 0, 1), *on(pi / 3, 2 * pi / 3, -pi / 3, -2 * pi / 3), AX]),
    ("Gộp k pi và pi/2 + k pi, nối đa giác", "families={k*pi, pi/2 + k*pi}", [C(0, 0, 1), *on(0, pi / 2, pi, 3 * pi / 2), S((1, 0), (0, 1)), AX], "show=polygon")]
SC["fasttrig", "Trig", "Wave"] = [
    *((f"y = {e}", f"expr={{{e}}}", [F(p, 0, 6.28), AX]) for e, p in [
        ("3*sin(2*x - pi/3)", "3*sin(2*x-pi/3)"), ("-1.5*cos(x/2)", "-1.5*cos(x/2)"), ("0.5*sin(3*x)", "0.5*sin(3*x)"), ("2*cos(x) + 1", "2*cos(x)+1")]),
    ("y = tan x và các tiệm cận", "expr={tan(x)}", [F("tan(x)", 0, 1.3), F("tan(x)", 1.8, 4.4), S((pi / 2, -1), (pi / 2, 1)), AX]),
    ("sin x và cos x trên cùng hình", "expr={sin(x)}, domain={[0, 2pi]}", [F("sin(x)", 0, 6.28), F("cos(x)", 0, 6.28), P(.7854, .7071), P(3.9270, -.7071), AX], "with={cos(x)}"),
    ("Vòng quay bán kính 50, sau 10 phút cao 85", "radius=50, center-height=60, period=30, at=10", [C(0, 60, 50), P(43.3013, 85, "P")]),
    ("Đo tháp: hai góc 30 và 45 độ, cách nhau 20", "distance=20, angles={30, 45}, eye-height=1.5", [S((-47.3205, 1.5), (0, 28.8205)), S((-27.3205, 1.5), (0, 28.8205))])]
SC["fasttrig", "Trig", "Triangle"] = [
    (f"{k}, cạnh {a}; {b}; {c}", f"sides={{{a}, {b}, {c}}}", [TRI(a, b, c), T("A"), T("B"), T("C")]) for k, a, b, c in [("Tù", 4, 5, 8), ("Vuông", 5, 12, 13), ("Nhọn", 7, 8, 9), ("Đều", 5, 5, 5)]]
