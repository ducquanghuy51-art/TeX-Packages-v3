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
- Kết quả giữ dạng đúng: phân số, căn, số pi. Muốn số thập phân thì ghi `decimals=2` và dùng dấu `\approx`.
- Khóa cần một đối tượng khác thì nhận tên đã khai (`id`) hoặc giá trị viết thẳng. Dùng lại từ hai lần trở lên thì khai trước rồi gọi tên.
- Trường đúng/sai: `$\CalcPrint{from=TÊN.trường}$` in ra "đúng" hoặc "sai". Muốn tự chọn chữ: `\TCIf{TÊN.trường}{chữ khi đúng}{chữ khi sai}`.
- Trường là từ tiếng Anh (`none`, `increasing`, `unique`...): `\CalcPrint{from=TÊN.trường}` in ra tiếng Việt (vô nghiệm, đồng biến, nghiệm duy nhất...). `\CalcVal{TÊN.trường}` cho từ gốc, dùng để so sánh.
- Trường là chữ thì lấy bằng `\CalcVal{TÊN.trường}`, đặt ngoài công thức.
- Đặt chung cho cả tài liệu: `\CalcSetup{decimals=2}`. Đổi màu hình: `\TCTheme{name=sgk-vietnam}`; in đen trắng: `\TCTheme{mode=bw}`.

## 3. Chọn đối tượng

- **Function**: Khảo sát một hàm số: tập xác định, nghiệm, cực trị, điểm uốn, tiệm cận; vẽ đồ thị, bảng biến thiên, bảng xét dấu.
- **Calculus**: Giới hạn, đạo hàm, tiếp tuyến, tích phân, diện tích, thể tích, khai triển Taylor, giá trị lớn nhất và chuyển động. Chọn phép tính bằng khóa op.
- **Curve**: Đường cong cho bằng phương trình, tham số hoặc tọa độ cực: nhận dạng elip, hypebol, parabol và vẽ đúng hình.
- **Surface**: Mặt cong z = f(x, y) và khối tròn xoay, để vẽ trong không gian.
- **ODE**: Giải số phương trình vi phân bậc nhất từ một điểm ban đầu, bằng Runge-Kutta hoặc Euler, rồi vẽ đường nghiệm.
- **Condition**: Tìm tham số để phương trình có đủ số nghiệm, hoặc hàm số có đủ số cực trị.
- **Variation**: Bảng biến thiên cho sẵn mốc, dấu và giá trị, không cần công thức: vẽ bảng, đọc khoảng đơn điệu, cực trị, tiệm cận, giá trị lớn nhất và nhỏ nhất.

## 4. Từng đối tượng

### Function: Hàm số một biến và khảo sát hàm số

Lệnh: `\CalcSolveFunction`, `\CalcDrawFunction`.

Khai một trong các cách:

- `expr=x^3 - 3x`: hàm cho bằng công thức: tập xác định, cực trị, tiệm cận, bảng biến thiên, đồ thị
- `expr=(2x - 1)/(x + 1), at={0, 1, 1/2}`: thêm bảng giá trị tại các điểm
- `expr=x^2 - m*x + 1, params={m: 3}, domain={[0, 4]}`: hàm có tham số, xét trên một đoạn
- `pieces={x + 1 : x < 1, x^2 : x >= 1}`: hàm cho bằng nhiều công thức
- `compose={f, p}`: hàm hợp f(p(x))
- `function=f, change=2f(x - 1) + 1`: biến đổi đồ thị của f: luôn viết theo f và x
- `inverse-of=(2x + 1)/(x - 1)`: hàm ngược; hàm bậc hai cần thêm domain
- `integral-of=1/t, lower=1, start-value=2`: hàm F(x) là tích phân từ 1 đến x, cộng 2
- `points={(0, 0), (1, 2), (3, 1)}, interpolation=cubic`: đường qua các điểm; linear là đường gấp khúc

`interpolation` nhận: `linear`, `cubic`.

Thêm vào lệnh vẽ:

- `view`: Kiểu hình hoặc bảng; mỗi đối tượng có danh sách riêng (một trong `graph`, `variation-table`, `sign-table`, `value-table`); ví dụ `view=variation-table`
- `show`: các phần được vẽ. Đồ thị: asymptotes, roots, extrema, inflections, endpoints, projections, tangent-points, concavity (tô màu theo bề lõm), monotonicity (tô màu theo đồng biến, nghịch biến); chỉ chọn một trong hai cách tô màu. Bảng biến thiên: signs, values, arrows, stationary; ví dụ `show={signs, values, arrows, stationary}`
- `tangents-at`: Các hoành độ cần vẽ tiếp tuyến; ví dụ `tangents-at={0, 3/2}`
- `between`: Hai đồ thị giới hạn hình phẳng, hoặc hai số cần chèn thêm số vào giữa; ví dụ `between=d`
- `lower`: Cận dưới; ví dụ `lower=0`
- `upper`: Cận trên; ví dụ `upper=2`
- `partition`: Số dải của tổng tích phân được vẽ từ lower đến upper; ví dụ `partition=4`
- `sample`: Chỗ lấy chiều cao của mỗi dải (một trong `left`, `right`, `midpoint`, `trapezoid`); ví dụ `sample=midpoint`
- `labels`: Nhãn các điểm: true, false, hoặc danh sách chữ; ví dụ `labels={A, O, B}`
- `label-position`: Vị trí nhãn quanh điểm, như above left; ví dụ `label-position=above left`
- `fill`: Có tô phần trong hay không; ví dụ `fill=true`
- `row-labels`: nhãn của hàng dấu và của hàng giá trị trong bảng, ví dụ {y', y}; viết một nhãn y thì hàng dấu là y'; ví dụ `row-labels={y', y}`
- `figure-width`: bề rộng của bảng, các cột tự giãn; với đồ thị là bề rộng của hình; ví dụ `figure-width=12cm`

Kết quả: `expr` công thức đã thu gọn; `value` giá trị tại số đầu tiên của at; `domain` tập xác định; `range` tập giá trị; `symmetry` chẵn (even), lẻ (odd) hoặc không (none); `continuity` liên tục, hoặc các điểm gián đoạn; `differentiability` có đạo hàm, hoặc các điểm không có đạo hàm; `roots` các nghiệm; `extrema` các điểm cực trị; `inflections` các điểm uốn; `asymptotes` các đường tiệm cận; `monotonic` các khoảng đồng biến và nghịch biến; `concavity` các khoảng lồi và lõm; `signs` các khoảng hàm số dương và âm; `values` bảng giá trị tại at, hoặc tại các điểm đáng chú ý; `derivative` công thức đạo hàm; `func-class` loại hàm: linear, quadratic, cubic, biquadratic, linear-fractional...; `excluded` các số không thuộc tập xác định; `period` chu kỳ; `center` tâm hoặc trục đối xứng của đồ thị; `intercept` giao điểm với trục tung; `root-count` số nghiệm; `turning-count` số điểm cực trị.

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

Ví dụ: Bảng ghi cả giá trị tại mốc không đổi dấu

```latex
\CalcSolveFunction{id = h, expr = x^3}
\begin{center}\CalcDrawFunction{id = h, view = variation-table, show = {signs, values, arrows, stationary}}\end{center}
```

Ví dụ: Đổi nhãn hàng của bảng biến thiên

```latex
\CalcSolveFunction{id = f, expr = x^3 - 3x}
\begin{center}\CalcDrawFunction{id = f, view = variation-table, row-labels = {y', y}}\end{center}
```

Ví dụ: Bảng biến thiên rộng theo ý muốn

```latex
\CalcSolveFunction{id = f, expr = x^4 - 2x^2}
\begin{center}\CalcDrawFunction{id = f, view = variation-table, figure-width = 12cm}\end{center}
```

Ví dụ: Đồ thị tô màu theo đồng biến, nghịch biến

```latex
\CalcSolveFunction{id = f, expr = x^3 - 3x}
\begin{center}\CalcDrawFunction{id = f, show = {monotonicity, extrema}}\end{center}
Chiều biến thiên: \CalcPrint{from = f.monotonic}.
```

Ví dụ: Đồ thị và đường thẳng y = m trong một khung

```latex
\CalcSolveFunction{id = f, expr = x^3 - 3x}
\begin{center}
\begin{TCFigure}[axes, axis-labels = {$x$, $y$}, window = {-3, 3, -4, 4}, aspect = 0.65, figure-width = 9cm]
  \CalcDrawFunction{id = f, show = {monotonicity, extrema}}
  \draw[dashed] (-3, 1) -- (3, 1);
  \node[above left] at (3, 1) {$y = m$};
  \node[above] at (-1, 2) {cực đại};
  \node[below] at (1, -2) {cực tiểu};
\end{TCFigure}
\end{center}
Đường thẳng $y = m$ cắt đồ thị tại ba điểm phân biệt khi $-2 < m < 2$.
```

Ví dụ: Miền giữa hai đồ thị đã đặt tên

```latex
\CalcSolveFunction{id = d, expr = x + 2}
\CalcSolveFunction{id = p, expr = x^2}
\begin{center}\CalcDrawFunction{id = p, between = d}\end{center}
```

Ví dụ: Tính chất của hàm số, in bằng chữ

```latex
\CalcSolveFunction{id = g, expr = (2x - 1)/(x + 1)}
\CalcSolveFunction{id = h, expr = x^3 - 3x}
$g$ là \CalcPrint{from = g.func-class}, \CalcPrint{from = g.continuity}.

$h$ là \CalcPrint{from = h.func-class}, có tính \CalcPrint{from = h.symmetry}, \CalcPrint{from = h.differentiability}.

Chiều biến thiên của $h$: \CalcPrint{from = h.monotonic}.

Bề lõm của $h$: \CalcPrint{from = h.concavity}.

Dấu của $h$: \CalcPrint{from = h.signs}.
```

### Calculus: Giới hạn, đạo hàm, tiếp tuyến, tích phân, diện tích, thể tích, giá trị lớn nhất và chuyển động

Lệnh: `\CalcSolveCalculus`, `\CalcDrawCalculus`.

Khai một trong các cách:

- `op=limit, function=(x^2 - 1)/(x - 1), at=1`: giới hạn; at=+infinity là ở vô cực; side=left là giới hạn trái
- `op=deriv, function=f, at=2`: đạo hàm và giá trị tại điểm; order=2 là đạo hàm cấp hai
- `op=tangent, function=f, at={0, 1}`: tiếp tuyến tại các điểm có hoành độ cho trước
- `op=normal, function=p, at=1`: pháp tuyến
- `op=tangent-through, function=p, through={(1, -3)}`: tiếp tuyến đi qua một điểm
- `op=tangent-slope, function=f, slope=9`: tiếp tuyến có hệ số góc cho trước
- `op=taylor, function=sin(x), at=0, order=5`: đa thức Taylor
- `op=integral, function=x^2, lower=0, upper=3`: tích phân; cận nhận cả +infinity
- `op=area, between={p, x + 2}`: diện tích giữa hai đường; không ghi cận thì lấy ở các giao điểm
- `op=volume, between={sqrt(x)}, lower=0, upper=4`: thể tích khi quay quanh Ox; axis=Oy hoặc axis={y = -1} là trục khác
- `op=centroid, between={4 - x^2}`: trọng tâm của miền
- `op=arc-length, function=x^2, lower=0, upper=1`: độ dài cung
- `op=surface-area, function=sqrt(x), lower=0, upper=1`: diện tích mặt tròn xoay
- `op=riemann, function=p, lower=0, upper=2, steps=4, sample=midpoint`: tổng Riemann
- `op=optimum, function=f, lower=-2, upper=3`: giá trị lớn nhất, nhỏ nhất trên đoạn
- `op=optimum, function=x + 4/x, domain={(0, +infinity)}, goal=min`: trên một khoảng
- `op=kinematics, function=t^3 - 6t^2 + 9t, var=t, at=2, lower=0, upper=4`: chuyển động: vận tốc, gia tốc, quãng đường
- `op=intersections, between={f, x}`: các giao điểm
- `op=line-relation, between={2x + 1, -x/2}`: vị trí tương đối của hai đường thẳng

`side` nhận: `left`, `right`.

`sample` nhận: `left`, `right`, `midpoint`, `trapezoid`.

`method` nhận: `disk`, `washer`, `shell`, `section`.

`goal` nhận: `max`, `min`.

Thêm vào lệnh vẽ:

- `show`: Các phần vẽ thêm, thay cho phần mặc định của đối tượng; none thì không vẽ phần nào; ví dụ `show=none`
- `labels`: Nhãn các điểm: true, false, hoặc danh sách chữ; ví dụ `labels=true`
- `label-position`: Vị trí nhãn quanh điểm, như above left; ví dụ `label-position=above left`
- `fill`: Có tô phần trong hay không; ví dụ `fill=true`

Kết quả: `result` kết quả của phép tính; `expr` công thức: đạo hàm, nguyên hàm hoặc đa thức Taylor; `points` các điểm tìm được: tiếp điểm, giao điểm, trọng tâm...; `line` phương trình các đường thẳng tìm được; `value-at` giá trị của hàm số tại at; `count` số kết quả; `error` sai số so với giá trị đúng; `relation` vị trí tương đối của hai đường thẳng; `position` vị trí; `velocity` vận tốc; `acceleration` gia tốc; `distance` quãng đường đi được; `displacement` độ dời; `speeding-up` các khoảng thời gian nhanh dần; `slowing-down` các khoảng thời gian chậm dần; `slices` các lát cắt: vị trí và diện tích; `range-min` giá trị nhỏ nhất; `range-max` giá trị lớn nhất.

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

Ví dụ: Vị trí tương đối của hai đường thẳng

```latex
\CalcSolveCalculus{id = r, op = line-relation, between = {2x + 1, -x/2}}
Hai đường thẳng \CalcPrint{from = r.relation}.
```

### Curve: Đường cong phẳng cho bởi phương trình, tham số hoặc tọa độ cực; tự nhận conic

Lệnh: `\CalcSolveCurve`, `\CalcDrawCurve`.

Khai một trong các cách:

- `eq={x^2/25 + y^2/9 = 1}`: đường cong theo phương trình; đường bậc hai được nhận dạng
- `eq={y^2 = x^3 - 3x}, domain={[-4, 4]}`: đường bất kì
- `x-expr=2cos(t), y-expr=sin(2t)`: theo tham số t
- `r-expr=1 + cos(t)`: trong tọa độ cực, t là góc

Thêm vào lệnh vẽ:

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

Khai một trong các cách:

- `expr=x^2 - y^2, domain={[-1, 1] x [-1, 1]}, steps=4`: mặt z theo x, y
- `between={sqrt(x)}, lower=0, upper=4`: mặt tròn xoay quanh Ox

Thêm vào lệnh vẽ:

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

Khai một trong các cách:

- `eq={y' = x - y}, initial={(0, 1)}, upper=3, step-size=0.5`: phương trình vi phân với điều kiện đầu, tính đến x = 3

`method` nhận: `euler`, `rk4`.

Thêm vào lệnh vẽ:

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

Khai một trong các cách:

- `kind=roots, function=x^3 - 3x, param=m, rhs=m, count=3`: m để f(x) = m có đúng 3 nghiệm
- `kind=extrema, function=x^4 + m*x^2 + 1, param=m, count=3`: m để có 3 cực trị
- `kind=monotonic, function={x^3/3 - m*x^2 + (m + 2)*x}, param=m, trend=increasing`: m để hàm đồng biến
- `kind=line-meets, function=(2x + 1)/(x - 1), param=m, line={y = x + m}, count=2`: m để đường thẳng cắt đồ thị tại 2 điểm
- `kind=extrema-position, function={x^3/3 - m*x^2 + (m + 2)*x}, param=m, extrema-sides=both-positive`: vị trí hai cực trị
- `kind=extrema-relation, function=x^3 - 3x^2 + m*x, param=m, relation=sum-of-squares, value=3`: hệ thức giữa hai cực trị
- `kind=extrema-triangle, function=x^4 - 2m*x^2 + 1, param=m, triangle-shape=right-isosceles`: tam giác tạo bởi ba cực trị; area, circumradius, angle cần thêm value
- `kind=asymptotes, function=(x - 1)/(x^2 - 2x + m), param=m, count=2`: số tiệm cận
- `kind=asymptote-area, function=(2m*x + m)/(x - 1), param=m, value=8`: diện tích hình chữ nhật do hai tiệm cận và hai trục tạo ra

Kết quả: `condition` điều kiện của tham số; `intervals` điều kiện viết bằng khoảng; `cases` số nghiệm hoặc số cực trị ứng với từng khoảng của tham số.

Ví dụ: Tìm m để phương trình có ba nghiệm

```latex
\CalcSolveFunction{id = f, expr = x^3 - 3x}
\CalcSolveCondition{id = c, kind = roots, function = f, param = m, rhs = m, count = 3}
Điều kiện: $\CalcPrint{from = c.condition}$.

\begin{center}\CalcDrawCondition{id = c}\end{center}
```

Ví dụ: Số nghiệm theo từng khoảng của tham số

```latex
\CalcSolveCondition{id = c, kind = roots, function = x^3 - 3x, param = m, rhs = m}
\CalcPrint{from = c.cases}
```

### Variation: Bảng biến thiên cho sẵn mốc, dấu và giá trị, không cần công thức

Lệnh: `\CalcSolveVariation`, `\CalcDrawVariation`.

Khai một trong các cách:

- `at={-inf, 0, 2, +inf}, signs={-, +, -}, values={+inf, -1, 3, -inf}`: bảng biến thiên cho sẵn: các mốc, dấu của đạo hàm trên từng khoảng, giá trị tại từng mốc
- `at={-inf, 1, +inf}, signs={-, -}, values={2, -inf | +inf, 2}`: hàm số không xác định tại mốc: ghi giới hạn trái, dấu gạch đứng, giới hạn phải
- `at={-inf, 0, +inf}, signs={-, |, +}, values={+inf, 0, +inf}`: gạch đứng xen giữa hai dấu: hàm số không có đạo hàm tại mốc

Thêm vào lệnh vẽ:

- `show`: các phần được vẽ trong số signs, values, arrows; none để trống các ô cho học sinh điền; ví dụ `show=none`
- `row-labels`: nhãn của hàng đạo hàm và của hàng hàm số, ví dụ {y', y}; viết một nhãn y thì hàng đạo hàm là y'; ví dụ `row-labels={f'(x), f(x)}`
- `figure-width`: bề rộng của bảng, các cột tự giãn; ví dụ `figure-width=12cm`

Kết quả: `monotonic` các khoảng đồng biến và nghịch biến; `extrema` các điểm cực trị, không tính hai đầu bảng; `asymptotes` các tiệm cận đứng, rồi các tiệm cận ngang; `range-min` giá trị nhỏ nhất, nếu hàm số đạt được; `range-max` giá trị lớn nhất, nếu hàm số đạt được.

Ví dụ: Cho hàm số có bảng biến thiên như hình

```latex
\CalcSolveVariation{id = f, at = {-inf, 0, 2, +inf}, signs = {-, +, -}, values = {+inf, -1, 3, -inf}}
Cho hàm số $y = f(x)$ có bảng biến thiên như hình. Tìm các khoảng đồng biến, nghịch biến và các điểm cực trị của đồ thị hàm số.

\begin{center}\CalcDrawVariation{id = f, row-labels = {f'(x), f(x)}}\end{center}

Lời giải. Chiều biến thiên: \CalcPrint{from = f.monotonic}. Các điểm cực trị của đồ thị: $\CalcPrint{from = f.extrema}$.
```

Ví dụ: Bảng biến thiên viết gọn trong một lệnh

```latex
\CalcSolveVariation{id = f, at = {-inf, -1, 1, +inf}, signs = {+, -, +}, values = {-inf, 2, -2, +inf}}
\begin{center}\CalcDrawVariation{id = f}\end{center}
```

Ví dụ: Hàm số không xác định tại một mốc

```latex
\CalcSolveVariation{id = g, at = {-inf, 1, +inf}, signs = {-, -}, values = {2, -inf | +inf, 2}}
\begin{center}\CalcDrawVariation{id = g, row-labels = y}\end{center}
Các đường tiệm cận: \CalcPrint{from = g.asymptotes}.
```

Ví dụ: Cực tiểu tại điểm gãy của đồ thị

```latex
\CalcSolveVariation{id = h, at = {-inf, 0, +inf}, signs = {-, |, +}, values = {+inf, 0, +inf}}
\begin{center}\CalcDrawVariation{id = h}\end{center}
Giá trị nhỏ nhất của hàm số là $\CalcPrint{from = h.range-min}$.
```

Ví dụ: Giá trị lớn nhất trên một đoạn

```latex
\CalcSolveVariation{id = V, at = {0, 5/3, 5}, signs = {+, -}, values = {0, 2000/27, 0}}
Xét hàm số $V(x) = x(10 - 2x)^2$ trên đoạn $[0; 5]$.

\begin{center}\CalcDrawVariation{id = V}\end{center}
Thể tích lớn nhất là $\CalcPrint{from = V.range-max}$.
```

Ví dụ: Bảng để trống cho học sinh điền

```latex
\CalcSolveVariation{id = f, at = {-inf, -1, 1, +inf}, signs = {+, -, +}, values = {-inf, 2, -2, +inf}}
Hoàn thành bảng biến thiên của hàm số $y = x^3 - 3x$.

\begin{center}\CalcDrawVariation{id = f, row-labels = y, show = none, figure-width = 12cm}\end{center}
```
