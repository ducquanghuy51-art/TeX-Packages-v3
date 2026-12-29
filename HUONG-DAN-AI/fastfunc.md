# fastfunc: Hàm số, giải tích, đường cong và phương trình vi phân thường

Tệp này đủ để dùng gói `fastfunc`. Không cần đọc tệp nào khác trong kho.

**Người dùng:** đưa tệp này cho một AI kèm câu: *"Đọc tệp hướng dẫn này rồi viết mã LaTeX cho bài sau, chỉ trả về mã: …"*. Tự viết tay thì chép một mẫu bên dưới rồi sửa số.

**AI:** chỉ dùng lệnh, khóa và trường có trong tệp này, không tự đặt thêm. Đừng tự tính hay tự viết TikZ khi gói làm được: khai đề bài bằng `Solve`, in số bằng `Print`, vẽ bằng `Draw`. Trả về một tài liệu biên dịch được ngay. Việc gói không có thì nói thẳng là không có.

## 1. Khung tài liệu

```latex
\documentclass{article}
\usepackage{amsmath,fontspec}
\usepackage[draw]{fastfunc}
\begin{document}
% mã của bài đặt ở đây
\end{document}
```

Biên dịch bằng `lualatex`. Tệp `.sty` lấy ở https://ducquanghuy51-art.github.io/TeX-Packages-v3/tai-ve/tex-compute.zip, giải nén cạnh tài liệu.

## 2. Ba bước

| Bước | Viết | Ghi nhớ |
| :-- | :-- | :-- |
| Giải | `\CalcSolve<Đối tượng>{id=TÊN, khóa=giá trị, ...}` | không in gì ra trang; `id` tự đặt, mỗi đối tượng một tên |
| In số | `$\CalcPrint{from=TÊN.trường}$` | thêm `decimals=2` để làm tròn |
| Vẽ | `\CalcDraw<Đối tượng>{id=TÊN}` | mỗi lệnh ra một hình |

- Giá trị có dấu phẩy, dấu `=` hoặc ngoặc vuông phải bọc ngoặc nhọn: `khóa={...}`.
- Kết quả có căn, số pi hay góc lẻ: luôn ghi `decimals` và dùng dấu `\approx`.
- Trường là chữ hoặc đúng/sai (`true`, `false`) thì lấy bằng `\CalcVal{TÊN.trường}`, đặt ngoài công thức.
- Đặt chung cho cả tài liệu: `\CalcSetup{decimals=2}`. Đổi màu hình: `\TCTheme{name=sgk-vietnam}`; in đen trắng: `\TCTheme{mode=bw}`.

## 3. Chọn đối tượng

- **Function**: Khảo sát một hàm số: tập xác định, nghiệm, cực trị, điểm uốn, tiệm cận; vẽ đồ thị, bảng biến thiên, bảng xét dấu.
- **Calculus**: Giới hạn, đạo hàm, tiếp tuyến, tích phân, diện tích, thể tích, khai triển Taylor, giá trị lớn nhất và chuyển động. Chọn phép tính bằng khóa op.
- **Curve**: Đường cong cho bằng phương trình, tham số hoặc tọa độ cực: nhận dạng elip, hypebol, parabol và vẽ đúng hình.
- **Surface**: Mặt cong z = f(x, y) và khối tròn xoay, để vẽ trong không gian.
- **ODE**: Giải số phương trình vi phân bậc nhất từ một điểm ban đầu, bằng Runge-Kutta hoặc Euler, rồi vẽ đường nghiệm.
- **Condition**: Tìm tham số để phương trình có đủ số nghiệm, hoặc hàm số có đủ số cực trị.

## 4. Từng đối tượng

### Function: Hàm số một biến và khảo sát hàm số

Lệnh: `\CalcSolveFunction`, `\CalcDrawFunction`.

- `expr`: Biểu thức đại số; ví dụ `expr=x^3 - 3x^2 - x + 3`
- `pieces`: Các khúc của hàm, mỗi khúc là biểu thức: điều kiện; ví dụ `pieces={x + 1 : x < 1, x^2 : x >= 1}`
- `compose`: Các hàm lồng nhau, hàm ngoài viết trước; ví dụ `compose={f, g}`
- `function`: hàm đã đặt tên, hoặc công thức; ví dụ `function=f`
- `change`: Đồ thị mới viết theo f, ví dụ f(x-1)+2; ví dụ `change=2f(x-1)`
- `inverse-of`: Hàm cần lấy hàm ngược; ví dụ `inverse-of=f`
- `integral-of`: Hàm dưới dấu tích phân, cận trên là biến; ví dụ `integral-of=f`
- `lower`: Cận dưới; ví dụ `lower=0`
- `start-value`: Giá trị tại cận dưới; ví dụ `start-value=1`
- `points`: các điểm mà đồ thị đi qua; ví dụ `points={(1,1), (5,5)}`
- `interpolation`: Cách nối các điểm: đoạn thẳng hoặc đường bậc ba trơn (một trong `linear`, `cubic`); ví dụ `interpolation=cubic`
- `slopes`: Hệ số góc ở điểm đầu và điểm cuối; ví dụ `slopes={0, 1}`
- `var`: Tên biến hoặc biến ngẫu nhiên; ví dụ `var=x`
- `params`: Giá trị của các chữ khác biến, dạng tên: giá trị; ví dụ `params={m: 2}`
- `domain`: tập xác định, viết bằng khoảng: [0, 4] hoặc (-infinity, 1) U (1, 3] (một trong `real`, `integer`); ví dụ `domain=real`
- `at`: các giá trị x cần tính, ví dụ {-1, 0, 2}; ví dụ `at={-1, 0, 1, 2, 3}`
- `view`: Cách trình bày hàm số: đồ thị, bảng biến thiên, bảng xét dấu hoặc bảng giá trị (một trong `graph`, `variation-table`, `sign-table`, `value-table`); ví dụ `view=variation-table`
- `show`: Các phần vẽ thêm, thay cho phần mặc định của đối tượng; none thì không vẽ phần nào; ví dụ `show={extrema, inflections, projections}`
- `tangents-at`: Các hoành độ cần vẽ tiếp tuyến; ví dụ `tangents-at={0, 3/2}`
- `between`: Hai đồ thị giới hạn hình phẳng, hoặc một đồ thị và trục Ox; ví dụ `between=d`
- `lower`: Cận dưới; ví dụ `lower=0`
- `upper`: Cận trên; ví dụ `upper=2`
- `partition`: Số dải của tổng tích phân được vẽ từ lower đến upper; ví dụ `partition=4`
- `sample`: Chỗ lấy chiều cao của mỗi dải (một trong `left`, `right`, `midpoint`, `trapezoid`); ví dụ `sample=midpoint`
- `labels`: Nhãn các điểm: true, false, hoặc danh sách chữ; ví dụ `labels={A, O, B}`
- `label-position`: Vị trí nhãn quanh điểm, như above left; ví dụ `label-position=above left`
- `fill`: Có tô phần trong hay không; ví dụ `fill=true`

Kết quả: `expr`, `value`, `domain`, `range`, `symmetry`, `continuity`, `differentiability`, `roots`, `extrema`, `inflections`, `asymptotes`, `monotonic`, `concavity`, `signs`, `values`, `derivative`, `func-class`, `excluded`, `period`, `center`, `intercept`, `root-count`, `turning-count`.

Ví dụ: Khảo sát và vẽ hàm bậc ba

```latex
\CalcSolveFunction{id = f, expr = x^3 - 3x^2 - x + 3}
Đồ thị cắt trục hoành tại các điểm có hoành độ
$\CalcPrint{from = f.roots}$.

\begin{center}\CalcDrawFunction{id = f}\end{center}
```

Ví dụ: Bảng biến thiên của hàm phân thức

```latex
\CalcSolveFunction{id = g, expr = (2x - 1)/(x + 1)}
\begin{center}\CalcDrawFunction{id = g, view = variation-table}\end{center}
Các đường tiệm cận: \CalcPrint{from = g.asymptotes}.
```

Ví dụ: Miền giữa hai đồ thị đã đặt tên

```latex
\CalcSolveFunction{id = d, expr = x + 2}
\CalcSolveFunction{id = p, expr = x^2}
\begin{center}\CalcDrawFunction{id = p, between = d}\end{center}
```

### Calculus: Giới hạn, đạo hàm, tiếp tuyến, tích phân, diện tích, thể tích, giá trị lớn nhất và chuyển động

Lệnh: `\CalcSolveCalculus`, `\CalcDrawCalculus`.

- `op`: Phép toán cần thực hiện (một trong `limit`, `deriv`, `tangent`, `normal`, `tangent-through`, `tangent-slope`, `taylor`, `integral`, `area`, `volume`, `centroid`, `arc-length`, `surface-area`, `riemann`, `optimum`, `kinematics`, `intersections`, `line-relation`); ví dụ `op=tangent`
- `function`: hàm đã đặt tên, hoặc công thức; ví dụ `function=h`
- `at`: hoành độ cần xét, một số hoặc nhiều số; ví dụ `at={0, 1}`
- `side`: Phía: trong, ngoài, trái, phải (một trong `left`, `right`); ví dụ `side=internal`
- `params`: Giá trị của các chữ khác biến, dạng tên: giá trị; ví dụ `params={m: 2}`
- `var`: Tên biến hoặc biến ngẫu nhiên; ví dụ `var=x`
- `domain`: khoảng để xét, ví dụ [0, 2pi] (một trong `real`, `integer`); ví dụ `domain=real`
- `order`: cấp của đạo hàm, hoặc bậc của khai triển Taylor (một trong `asc`, `desc`, `1`, `2`, `3`, `4`, `5`, `6`, `7`, `8`); ví dụ `order=3`
- `through`: điểm mà tiếp tuyến đi qua; ví dụ `through={(1, -3)}`
- `slope`: Hệ số góc; ví dụ `slope=2`
- `lower`: Cận dưới; ví dụ `lower=-2`
- `upper`: Cận trên; ví dụ `upper=3`
- `between`: Hai đồ thị giới hạn hình phẳng, hoặc một đồ thị và trục Ox; ví dụ `between={p, d}`
- `axis`: Trục đối xứng hoặc trục quay: một đường thẳng; ví dụ `axis={B, C}`
- `method`: Phương pháp giải (theo đối tượng) (một trong `disk`, `washer`, `shell`, `section`); ví dụ `method=auto`
- `slices`: Số lát cắt; ví dụ `slices=4`
- `steps`: Số bước chia; ví dụ `steps=4`
- `sample`: Chỗ lấy chiều cao của mỗi dải (một trong `left`, `right`, `midpoint`, `trapezoid`); ví dụ `sample=trapezoid`
- `goal`: Mục tiêu tối ưu (một trong `max`, `min`); ví dụ `goal=both`
- `show`: Các phần vẽ thêm, thay cho phần mặc định của đối tượng; none thì không vẽ phần nào; ví dụ `show=none`
- `labels`: Nhãn các điểm: true, false, hoặc danh sách chữ; ví dụ `labels=true`
- `label-position`: Vị trí nhãn quanh điểm, như above left; ví dụ `label-position=above left`
- `fill`: Có tô phần trong hay không; ví dụ `fill=true`

Kết quả: `result`, `expr`, `points`, `line`, `value-at`, `count`, `error`, `relation`, `position`, `velocity`, `acceleration`, `distance`, `displacement`, `speeding-up`, `slowing-down`, `slices`, `range-min`, `range-max`.

Ví dụ: Tiếp tuyến của đồ thị tại hai điểm

```latex
\CalcSolveFunction{id = h, expr = x^3 - 2x}
\CalcSolveCalculus{id = t, op = tangent, function = h, at = {0, 1}}
Hai tiếp tuyến: $\CalcPrint{from = t.line}$.

\begin{center}\CalcDrawCalculus{id = t}\end{center}
```

Ví dụ: Diện tích giữa hai đồ thị

```latex
\CalcSolveFunction{id = p, expr = x^2}
\CalcSolveFunction{id = d, expr = x + 2}
\CalcSolveCalculus{id = s, op = area, between = {p, d}}
Diện tích hình phẳng là $\CalcPrint{from = s.result}$.

\begin{center}\CalcDrawCalculus{id = s}\end{center}
```

Ví dụ: Giá trị lớn nhất và nhỏ nhất trên một đoạn

```latex
\CalcSolveFunction{id = f, expr = x^3 - 3x}
\CalcSolveCalculus{id = m, op = optimum, function = f, lower = -2, upper = 3}
Lớn nhất $\CalcPrint{from = m.range-max}$, nhỏ nhất $\CalcPrint{from = m.range-min}$.

\begin{center}\CalcDrawCalculus{id = m}\end{center}
```

### Curve: Đường cong phẳng cho bởi phương trình, tham số hoặc tọa độ cực; tự nhận conic

Lệnh: `\CalcSolveCurve`, `\CalcDrawCurve`.

- `eq`: phương trình của đường cong theo x và y; ví dụ `eq={(x-1)^2/9 + (y+2)^2/4 = 1}`
- `x-expr`: Biểu thức tọa độ x(t); ví dụ `x-expr=2*cos(t)`
- `y-expr`: Biểu thức tọa độ y(t); ví dụ `y-expr=sin(2*t)`
- `r-expr`: Bán kính theo góc trong tọa độ cực; ví dụ `r-expr=cos(3*t)`
- `domain`: khoảng của tham số, ví dụ [0, 2pi] (một trong `real`, `integer`); ví dụ `domain=real`
- `params`: Giá trị của các chữ khác biến, dạng tên: giá trị; ví dụ `params={m: 2}`
- `var`: Tên biến hoặc biến ngẫu nhiên; ví dụ `var=x`
- `show`: Các phần vẽ thêm, thay cho phần mặc định của đối tượng; none thì không vẽ phần nào; ví dụ `show=foci`
- `labels`: Nhãn các điểm: true, false, hoặc danh sách chữ; ví dụ `labels=true`
- `label-position`: Vị trí nhãn quanh điểm, như above left; ví dụ `label-position=above left`
- `fill`: Có tô phần trong hay không; ví dụ `fill=true`

Kết quả: `path` các điểm dùng để vẽ; `conic-type` loại đường: circle, ellipse, hyperbola, parabola; `center` tâm; `foci` các tiêu điểm; `vertices` các đỉnh; `axes` bán trục lớn và bán trục nhỏ; `eccentricity` tâm sai; `slope` công thức hệ số góc của tiếp tuyến; `analysis` các số đặc trưng a, b, c hoặc p; `period` chu kỳ của tham số.

Ví dụ: Nhận dạng và vẽ một elip

```latex
\CalcSolveCurve{id = e, eq = {(x-1)^2/9 + (y+2)^2/4 = 1}}
\begin{center}\CalcDrawCurve{id = e, show = foci}\end{center}
```

### Surface: Mặt cong z = f(x, y) và khối tròn xoay để vẽ

Lệnh: `\CalcSolveSurface`, `\CalcDrawSurface`.

- `expr`: công thức của z theo x và y; ví dụ `expr=x^2 - y^2`
- `domain`: hình chữ nhật để vẽ, ví dụ {[-1, 1] x [-1, 1]} (một trong `real`, `integer`); ví dụ `domain={[-1, 1] x [-1, 1]}`
- `steps`: Số bước chia; ví dụ `steps=60`
- `between`: Hai đồ thị giới hạn hình phẳng, hoặc một đồ thị và trục Ox; ví dụ `between=r`
- `lower`: Cận dưới; ví dụ `lower=0`
- `upper`: Cận trên; ví dụ `upper=4`
- `axis`: trục quay: Ox, Oy, {y = 1}, {x = 2} hoặc tên một đường thẳng; ví dụ `axis=Oy`
- `params`: Giá trị của các chữ khác biến, dạng tên: giá trị; ví dụ `params={m: 2}`
- `var`: Tên biến hoặc biến ngẫu nhiên; ví dụ `var=x`
- `camera`: Góc nhìn không gian: isometric, cabinet, cavalier, perspective, hoặc {góc quanh Oz, góc nâng}; số thứ ba là khoảng cách tới mắt, cho hình phối cảnh; ví dụ `camera={30, 20}`
- `fill`: Có tô phần trong hay không; ví dụ `fill=true`

Kết quả: `points` các điểm của lưới, hoặc các đỉnh của miền đem quay.

Ví dụ: Khối tròn xoay quanh trục hoành

```latex
\CalcSolveFunction{id = r, expr = sqrt(x)}
\CalcSolveSurface{id = v, between = r, lower = 0, upper = 4}
\begin{center}\CalcDrawSurface{id = v}\end{center}
```

### ODE: Phương trình vi phân cấp một, nghiệm số từ điểm đầu

Lệnh: `\CalcSolveODE`, `\CalcDrawODE`.

- `eq` **bắt buộc**: phương trình dạng y' = biểu thức theo x và y; ví dụ `eq={y' = y*(1-y)}`
- `initial` **bắt buộc**: Điểm đầu của nghiệm; ví dụ `initial={(0, 1/5)}`
- `upper` **bắt buộc**: x kết thúc; ví dụ `upper=5`
- `step-size`: Bước tính số cho PTVP; ví dụ `step-size=0.1`
- `method`: Phương pháp giải (theo đối tượng) (một trong `euler`, `rk4`); ví dụ `method=auto`
- `params`: Giá trị của các chữ khác biến, dạng tên: giá trị; ví dụ `params={m: 2}`
- `var`: Tên biến hoặc biến ngẫu nhiên; ví dụ `var=x`
- `show`: Các phần vẽ thêm, thay cho phần mặc định của đối tượng; none thì không vẽ phần nào; ví dụ `show=field`
- `labels`: Nhãn các điểm: true, false, hoặc danh sách chữ; ví dụ `labels=true`
- `label-position`: Vị trí nhãn quanh điểm, như above left; ví dụ `label-position=above left`

Kết quả: `points` các điểm của đường nghiệm số; `final-value` giá trị y tại x cuối; `status` luôn là ok; bài không giải được thì báo lỗi và không có kết quả.

Ví dụ: Mô hình tăng trưởng logistic

```latex
\CalcSolveODE{id = l, eq = {y' = y*(1-y)}, initial = {(0, 1/5)}, upper = 5, step-size = 0.1}
Từ $y(0)=0{,}2$, sau 5 đơn vị thời gian: $y(5) \approx \CalcPrint{from = l.final-value, decimals = 3}$.

\begin{center}\CalcDrawODE{id = l, show = field}\end{center}
```

### Condition: Điều kiện của tham số để hàm có tính chất cho trước

Lệnh: `\CalcSolveCondition`, `\CalcDrawCondition`.

- `function`: hàm số có chứa tham số; ví dụ `function=f`
- `param`: tên của tham số; ví dụ `param=m`
- `rhs`: Vế phải của phương trình, có thể chứa tham số; ví dụ `rhs=m`
- `count`: số nghiệm hoặc số cực trị cần có; ví dụ `count=3`
- `domain`: Miền giá trị của biến tối ưu (một trong `real`, `integer`); ví dụ `domain=real`
- `trend`: Chiều biến thiên cần có (một trong `increasing`, `decreasing`); ví dụ `trend=increasing`
- `line`: Đường thẳng cần xét; ví dụ `line=d`
- `extrema-sides`: Hoành độ hai cực trị so với 0 (một trong `opposite`, `both-positive`, `both-negative`); ví dụ `extrema-sides=opposite`
- `relation`: Hệ thức giữa hoành độ hai cực trị (một trong `sum-of-squares`, `distance`); ví dụ `relation=distance`
- `triangle-shape`: Tam giác tạo bởi ba điểm cực trị (một trong `right-isosceles`, `equilateral`, `area`, `angle`, `circumradius`); ví dụ `triangle-shape=equilateral`
- `value`: Giá trị đã biết; ví dụ `value=9`
- `params`: Giá trị của các chữ khác biến, dạng tên: giá trị; ví dụ `params={m: 2}`
- `var`: Tên biến hoặc biến ngẫu nhiên; ví dụ `var=x`

Kết quả: `condition` điều kiện của tham số; `intervals` điều kiện viết bằng khoảng; `cases` số nghiệm hoặc số cực trị ứng với từng khoảng của tham số.

Ví dụ: Tìm m để phương trình có ba nghiệm

```latex
\CalcSolveFunction{id = f, expr = x^3 - 3x}
\CalcSolveCondition{id = c, kind = roots, function = f, param = m, rhs = m, count = 3}
Điều kiện: $\CalcPrint{from = c.condition}$.

\begin{center}\CalcDrawCondition{id = c}\end{center}
```
