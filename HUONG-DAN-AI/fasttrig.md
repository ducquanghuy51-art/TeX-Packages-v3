# fasttrig: Góc, phương trình và bất phương trình lượng giác, biến đổi, hàm sóng, giải tam giác

Tệp này đủ để dùng gói `fasttrig`. Không cần đọc tệp nào khác trong kho.

**Người dùng:** đưa tệp này cho một AI kèm câu: *"Đọc tệp hướng dẫn này rồi viết mã LaTeX cho bài sau, chỉ trả về mã: …"*. Tự viết tay thì chép một mẫu bên dưới rồi sửa số.

**AI:** chỉ dùng lệnh, khóa và trường có trong tệp này, không tự đặt thêm. Đừng tự tính hay tự viết TikZ khi gói làm được: khai đề bài bằng `Solve`, in số bằng `Print`, vẽ bằng `Draw`. Trả về một tài liệu biên dịch được ngay. Việc gói không có thì nói thẳng là không có.

## 1. Khung tài liệu

```latex
\documentclass{article}
\usepackage{amsmath,fontspec}
\usepackage[draw]{fasttrig}
\begin{document}
% mã của bài đặt ở đây
\end{document}
```

Biên dịch bằng `lualatex`. Tệp `.sty` lấy ở https://ducquanghuy51-art.github.io/TeX-Packages-v3/tai-ve/tex-compute.zip, giải nén cạnh tài liệu.

## 2. Ba bước

| Bước | Viết | Ghi nhớ |
| :-- | :-- | :-- |
| Giải | `\TrigSolve<Đối tượng>{id=TÊN, khóa=giá trị, ...}` | không in gì ra trang; `id` tự đặt, mỗi đối tượng một tên |
| In số | `$\TrigPrint{from=TÊN.trường}$` | thêm `decimals=2` để làm tròn |
| Vẽ | `\TrigDraw<Đối tượng>{id=TÊN}` | mỗi lệnh ra một hình |

- Giá trị có dấu phẩy, dấu `=` hoặc ngoặc vuông phải bọc ngoặc nhọn: `khóa={...}`.
- Kết quả có căn, số pi hay góc lẻ: luôn ghi `decimals` và dùng dấu `\approx`.
- Trường là chữ hoặc đúng/sai (`true`, `false`) thì lấy bằng `\TrigVal{TÊN.trường}`, đặt ngoài công thức.
- Đặt chung cho cả tài liệu: `\TrigSetup{decimals=2}`. Đổi màu hình: `\TCTheme{name=sgk-vietnam}`; in đen trắng: `\TCTheme{mode=bw}`.

## 3. Chọn đối tượng

- **Angle**: Góc lượng giác: đổi độ và radian, giá trị sin, cos, tan, cot, tìm góc từ một giá trị, hình trên đường tròn đơn vị, bảng giá trị.
- **Equation**: Phương trình lượng giác: nghiệm tổng quát, nghiệm trên một khoảng, tự loại điểm không xác định.
- **Inequality**: Bất phương trình lượng giác: tập nghiệm và các khoảng nghiệm trong một đoạn.
- **RootSet**: Họ nghiệm: gộp nhiều họ, loại điều kiện, lọc theo khoảng, tính tổng, vẽ trên đường tròn.
- **Condition**: Tìm tham số để phương trình lượng giác có nghiệm, hoặc có đúng số nghiệm cho trước.
- **Transform**: Biến đổi biểu thức: rút gọn, khai triển, thành tích, thành tổng, hạ bậc, một sóng; kiểm đẳng thức.
- **Wave**: Hàm lượng giác: chu kỳ, tập giá trị, chẵn lẻ, đồ thị, bảng dấu; dao động, vòng quay, đo chiều cao.
- **Triangle**: Giải tam giác từ ba dữ kiện hoặc ba đỉnh: cạnh, góc, diện tích, bán kính, đường cao, trung tuyến.

## 4. Từng đối tượng

### Angle: Góc lượng giác: đổi đơn vị, giá trị lượng giác, tìm góc từ một giá trị

Lệnh: `\TrigSolveAngle`, `\TrigDrawAngle`.

- `angle`: một góc: có pi thì tính bằng radian, số thường theo unit; ví dụ `angle=420`
- `angles`: nhiều góc cùng lúc; ví dụ `angles={30, 45, 60}`
- `unit`: Đơn vị góc (một trong `rad`, `deg`); ví dụ `unit=deg`
- `ratio-name`: Tên tỉ số lượng giác đã biết giá trị (một trong `sin`, `cos`, `tan`, `cot`); ví dụ `ratio-name=sin`
- `value`: giá trị đã biết của tỉ số ghi ở ratio-name; ví dụ `value=3/5`
- `quadrant`: góc phần tư của góc cần tìm; ví dụ `quadrant=2`
- `domain`: khoảng để quy góc về hoặc để tìm góc; không ghi thì (-pi, pi], còn tìm góc thì [0, 2pi) (một trong `real`, `integer`); ví dụ `domain={[0, 2pi)}`
- `expr`: biểu thức theo x cần tính tại góc tìm được; ví dụ `expr={sin(2x) + cos(x)}`
- `labels`: Nhãn các điểm: true, false, hoặc danh sách chữ; ví dụ `labels=true`
- `from-angle`: Góc bắt đầu; ví dụ `from-angle=0`
- `decimals`: Số chữ số thập phân khi in hoặc vẽ (không có: in chính xác); ví dụ `decimals=2`

Kết quả: `rad`, `deg`, `principal`, `sin`, `cos`, `tan`, `cot`, `quadrant`, `candidates`, `turns`, `dms`, `range`, `count`, `result`, `steps`.

Ví dụ: Góc 420 độ trên đường tròn đơn vị

```latex
\TrigSolveAngle{id=a, angle=420, unit=deg}
$420^\circ = \TrigPrint{from=a.rad}$, góc phần tư thứ $\TrigPrint{from=a.quadrant}$, $\cos 420^\circ = \TrigPrint{from=a.cos}$

\begin{center}\TrigDrawAngle{id=a}\end{center}
```

Ví dụ: Cho sin x = 3/5 và x ở góc phần tư II

```latex
\TrigSolveAngle{id=b, ratio-name=sin, value=3/5, quadrant=2, expr={tan(x) + cos(x)}}
$\cos x = \TrigPrint{from=b.cos}$, $\tan x = \TrigPrint{from=b.tan}$, $\tan x + \cos x = \TrigPrint{from=b.result}$.
```

Ví dụ: Các góc có sin bằng 1/2 trên trục sin

```latex
\TrigSolveAngle{id=c, ratio-name=sin, value=1/2}
Trong $[0; 2\pi)$: $\TrigPrint{from=c.candidates}$.

\begin{center}\TrigDrawAngle{id=c, view=axis-line}\end{center}
```

Ví dụ: Bảng giá trị của các góc đặc biệt

```latex
\TrigSolveAngle{id=d, angles={0, 30, 45, 60, 90}, unit=deg}
\begin{center}\TrigDrawAngle{id=d, view=table}\end{center}
```

### Equation: Phương trình lượng giác: họ nghiệm và các nghiệm trên một khoảng

Lệnh: `\TrigSolveEquation`. Không có lệnh vẽ.

- `eq` **bắt buộc**: phương trình có sin, cos, tan, cot của các góc bậc nhất theo biến; ví dụ `eq={sin(x) = 1/2}`
- `var`: Tên biến hoặc biến ngẫu nhiên; ví dụ `var=x`
- `domain`: khoảng cần tìm nghiệm, mặc định một vòng tính từ 0. Ngoặc vuông là lấy đầu mút, ngoặc tròn là không lấy (một trong `real`, `integer`); ví dụ `domain={[-pi, pi)}`
- `unit`: Đơn vị góc (một trong `rad`, `deg`); ví dụ `unit=rad`
- `exclude`: điều kiện phải bỏ, viết như sin(x) = 0 hoặc k*pi; ví dụ `exclude={sin(x) = 0}`

Kết quả: `status` có nghiệm (solvable), vô nghiệm (none) hoặc nghiệm là mọi số (all); `roots` các nghiệm trong khoảng; `count` số nghiệm trong khoảng; `general` nghiệm tổng quát, k là số nguyên; `families` các họ nghiệm, không kèm tên biến; `excluded` các điểm bị loại vì biểu thức không xác định hoặc vì exclude; `steps` các bước giải.

Ví dụ: Giải phương trình sin x = 1/2

```latex
\TrigSolveEquation{id=e, eq={sin(x) = 1/2}}
$\TrigPrint{from=e.general}$

Trong $[0; 2\pi)$ có $\TrigPrint{from=e.count}$ nghiệm: $\TrigPrint{from=e.roots}$.
```

Ví dụ: Nghiệm trên khoảng đề bài cho

```latex
\TrigSolveEquation{id=k, eq={2cos(2x - pi/3) = sqrt(3)}, domain={[-pi, pi)}}
Có $\TrigPrint{from=k.count}$ nghiệm: $\TrigPrint{from=k.roots}$.
```

Ví dụ: Phương trình bậc hai đối với sin x

```latex
\TrigSolveEquation{id=h, eq={2sin(x)^2 - 3sin(x) + 1 = 0}}
$\TrigPrint{from=h.general}$
```

Ví dụ: Phương trình có mẫu

```latex
\TrigSolveEquation{id=m, eq={sin(2x)/(1 + cos(2x)) = 0}}
Loại: $\TrigPrint{from=m.excluded}$. Nghiệm: $\TrigPrint{from=m.general}$
```

### Inequality: Bất phương trình lượng giác

Lệnh: `\TrigSolveInequality`. Không có lệnh vẽ.

- `ineq` **bắt buộc**: bất phương trình có một dấu <, <=, > hoặc >=; ví dụ `ineq={sin(x) >= 1/2}`
- `var`: Tên biến hoặc biến ngẫu nhiên; ví dụ `var=x`
- `domain`: khoảng cần lấy nghiệm, mặc định một vòng quanh 0 (một trong `real`, `integer`); ví dụ `domain={[0, 2pi]}`
- `unit`: Đơn vị góc (một trong `rad`, `deg`); ví dụ `unit=rad`

Kết quả: `status` có nghiệm (solvable), vô nghiệm (none) hoặc nghiệm là mọi số (all); `general` tập nghiệm, k là số nguyên; `intervals` các khoảng nghiệm trong domain; `steps` các mốc đổi dấu; `count` số khoảng nghiệm.

Ví dụ: Giải sin x >= 1/2

```latex
\TrigSolveInequality{id=q, ineq={sin(x) >= 1/2}, domain={[0, 2pi]}}
Tập nghiệm: $\TrigPrint{from=q.general}$

Trên $[0; 2\pi]$: $\TrigPrint{from=q.intervals}$
```

### RootSet: Họ nghiệm: gộp, loại, lọc theo khoảng, cộng lại

Lệnh: `\TrigSolveRootSet`, `\TrigDrawRootSet`.

- `families`: các họ nghiệm b + k*s; ví dụ `families={pi/6 + k*2pi, 5pi/6 + k*2pi}`
- `roots-of`: tên các phương trình đã giải, để gộp nghiệm; ví dụ `roots-of={p, r}`
- `exclude`: họ hoặc điều kiện phải bỏ; ví dụ `exclude={k*pi}`
- `domain`: khoảng để liệt kê nghiệm, mặc định một vòng tính từ 0 (một trong `real`, `integer`); ví dụ `domain={[0, 4pi]}`
- `var`: Tên biến hoặc biến ngẫu nhiên; ví dụ `var=x`
- `labels`: Nhãn các điểm: true, false, hoặc danh sách chữ; ví dụ `labels=true`
- `decimals`: Số chữ số thập phân khi in hoặc vẽ (không có: in chính xác); ví dụ `decimals=2`

Kết quả: `families` các họ sau khi gộp; `roots` các nghiệm trong khoảng; `count` số nghiệm trong khoảng; `sum` tổng các nghiệm trong khoảng; `points` tọa độ các điểm trên đường tròn đơn vị; `sum-over-pi` tổng các nghiệm chia cho pi; `smallest-positive` nghiệm dương nhỏ nhất; `largest-negative` nghiệm âm lớn nhất; `steps` các bước gộp và loại; `general` nghiệm tổng quát, k là số nguyên; `excluded` các họ đã bị loại.

Ví dụ: Gộp nghiệm của hai phương trình

```latex
\TrigSolveEquation{id=p, eq={sin(x) = 0}}
\TrigSolveEquation{id=r, eq={cos(x) = 0}}
\TrigSolveRootSet{id=s, roots-of={p, r}}
Các họ: $\TrigPrint{from=s.families}$

\begin{center}\TrigDrawRootSet{id=s}\end{center}
```

Ví dụ: Tổng các nghiệm trên [0; 4pi]

```latex
\TrigSolveRootSet{id=t, families={pi/6 + k*2pi, 5pi/6 + k*2pi}, domain={[0, 4pi]}}
Có $\TrigPrint{from=t.count}$ nghiệm, tổng bằng $\TrigPrint{from=t.sum}$.
```

Ví dụ: Loại các điểm làm sin x = 0

```latex
\TrigSolveRootSet{id=u, families={k*pi/3}, exclude={sin(x) = 0}}
Còn lại: $\TrigPrint{from=u.families}$

\begin{center}\TrigDrawRootSet{id=u, show=polygon}\end{center}
```

### Condition: Điều kiện của tham số để phương trình lượng giác có nghiệm

Lệnh: `\TrigSolveCondition`. Không có lệnh vẽ.

- `eq` **bắt buộc**: phương trình bậc nhất đối với tham số; ví dụ `eq={2sin(x) = m}`
- `param` **bắt buộc**: tên tham số; ví dụ `param=m`
- `count`: số nghiệm cần có trong khoảng; không ghi thì chỉ cần có nghiệm; ví dụ `count=2`
- `domain`: khoảng của biến; có count mà không ghi thì là [0, 2pi) (một trong `real`, `integer`); ví dụ `domain={[0, pi]}`
- `var`: Tên biến hoặc biến ngẫu nhiên; ví dụ `var=x`

Kết quả: `condition` điều kiện của tham số; `intervals` tập giá trị của tham số; `integers` các giá trị nguyên của tham số; `integer-count` số giá trị nguyên; `integer-sum` tổng các giá trị nguyên; `steps` các mốc và số nghiệm tại từng mốc.

Ví dụ: Tìm m để 3sin x + 4cos x = m có nghiệm

```latex
\TrigSolveCondition{id=v, eq={3sin(x) + 4cos(x) = m}, param=m}
$\TrigPrint{from=v.condition}$, có $\TrigPrint{from=v.integer-count}$ giá trị nguyên của $m$.
```

Ví dụ: Tìm m để 2sin x = m có đúng 2 nghiệm trên [0; pi]

```latex
\TrigSolveCondition{id=w, eq={2sin(x) = m}, param=m, count=2, domain={[0, pi]}}
$\TrigPrint{from=w.condition}$
```

### Transform: Biến đổi biểu thức và kiểm đẳng thức lượng giác

Lệnh: `\TrigSolveTransform`. Không có lệnh vẽ.

- `expr`: biểu thức cần biến đổi; ví dụ `expr={sin(3x) + sin(x)}`
- `form-of`: Dạng cần viết của mệnh đề hoặc biểu thức lượng giác (một trong `simplified`, `expanded`, `product`, `sum`, `reduced`, `single-wave`, `lowered-power`); ví dụ `form-of=product`
- `var`: các chữ trong biểu thức; ghi ba chữ như {A, B, C} thì đó là ba góc của một tam giác; ví dụ `var={A, B, C}`
- `target`: hàm muốn dùng trong kết quả: sin, cos, hoặc tan của góc chia đôi; ví dụ `target=10`
- `left`: vế trái của đẳng thức; ví dụ `left={sin(2x)}`
- `right`: vế phải của đẳng thức; ví dụ `right={2sin(x)cos(x)}`

Kết quả: `result` biểu thức sau khi biến đổi; `is-valid` đẳng thức có đúng không; `counterexample` chỗ hai vế khác nhau, khi đẳng thức sai; `steps` các bước biến đổi.

Ví dụ: Đưa tổng về tích

```latex
\TrigSolveTransform{id=x, expr={sin(x) + sin(2x) + sin(3x)}, form-of=product}
$\sin x + \sin 2x + \sin 3x = \TrigPrint{from=x.result}$
```

Ví dụ: Hạ bậc

```latex
\TrigSolveTransform{id=y, expr={cos(x)^4}, form-of=lowered-power}
$\cos^4 x = \TrigPrint{from=y.result}$
```

Ví dụ: Viết thành một sóng

```latex
\TrigSolveTransform{id=z, expr={sin(x) + sqrt(3)cos(x)}, form-of=single-wave}
$\sin x + \sqrt3\cos x = \TrigPrint{from=z.result}$
```

Ví dụ: Kiểm đẳng thức trong tam giác

```latex
\TrigSolveTransform{id=i, left={tan(A) + tan(B) + tan(C)}, right={tan(A)tan(B)tan(C)}, var={A, B, C}}
Đẳng thức đúng: \TrigPrint{from=i.is-valid}.
```

### Wave: Hàm lượng giác: khảo sát, giá trị lớn nhất và nhỏ nhất, mô hình dao động, vòng quay, đo cao

Lệnh: `\TrigSolveWave`, `\TrigDrawWave`.

- `expr`: hàm lượng giác cần khảo sát; ví dụ `expr={3sin(2x - pi/3) + 1}`
- `domain`: khoảng cần khảo sát, mặc định mọi số (một trong `real`, `integer`); ví dụ `domain={[0, 2pi]}`
- `var`: Tên biến hoặc biến ngẫu nhiên; ví dụ `var=x`
- `amplitude`: biên độ của dao động; ví dụ `amplitude=3`
- `period`: chu kỳ, hoặc thời gian quay hết một vòng; ví dụ `period=30`
- `phase`: pha ban đầu; ví dụ `phase=pi/6`
- `shift`: vị trí cân bằng; ví dụ `shift=1`
- `at`: thời điểm cần tính; ví dụ `at=10`
- `threshold`: mức cần đạt; ví dụ `threshold=85`
- `radius`: bán kính vòng quay; ví dụ `radius=50`
- `center-height`: độ cao của tâm vòng quay; ví dụ `center-height=60`
- `start-position`: Vị trí lúc bắt đầu trên vòng quay (một trong `bottom`, `right`, `top`, `left`); ví dụ `start-position=bottom`
- `eye-height`: độ cao của mắt người đo; ví dụ `eye-height=1.5`
- `distance`: khoảng cách tới chân tháp; có hai góc thì là khoảng cách giữa hai chỗ đứng; ví dụ `distance=20`
- `angles`: góc nâng tính bằng độ; hai góc thì ghi chỗ đứng xa trước; ví dụ `angles={30, 45}`
- `with`: Đối tượng, số liệu hoặc nhãn dùng cùng phép toán op; ví dụ `with={g, q}`
- `fill`: Có tô phần trong hay không; ví dụ `fill=true`
- `labels`: Nhãn các điểm: true, false, hoặc danh sách chữ; ví dụ `labels=true`
- `decimals`: Số chữ số thập phân khi in hoặc vẽ (không có: in chính xác); ví dụ `decimals=2`

Kết quả: `amplitude`, `period`, `phase`, `min-val`, `max-val`, `value-at`, `reaches`, `height`, `range`, `max-at`, `min-at`, `parity`, `shift`, `reach-times`, `distance`, `steps`, `asymptotes`, `roots`.

Ví dụ: Khảo sát y = 3sin(2x - pi/3) + 1

```latex
\TrigSolveWave{id=w, expr={3sin(2x - pi/3) + 1}}
Chu kỳ $\TrigPrint{from=w.period}$, tập giá trị $\TrigPrint{from=w.range}$, lớn nhất tại $x = \TrigPrint{from=w.max-at}$.

\begin{center}\TrigDrawWave{id=w, show={extrema}}\end{center}
```

Ví dụ: Hai đồ thị và phần thỏa bất phương trình

```latex
\TrigSolveWave{id=f, expr={sin(x)}, domain={[0, 2pi]}}
\TrigSolveWave{id=g, expr={cos(x)}}
\TrigSolveInequality{id=q, ineq={sin(x) >= cos(x)}}
\begin{center}\TrigDrawWave{id=f, with={g, q}, fill=true}\end{center}
```

Ví dụ: Bảng xét dấu

```latex
\TrigSolveWave{id=l, expr={2sin(x) - 1}, domain={[0, 2pi]}}
\begin{center}\TrigDrawWave{id=l, view=sign-table}\end{center}
```

Ví dụ: Vòng quay cao bao nhiêu sau 10 phút

```latex
\TrigSolveWave{id=o, radius=50, center-height=60, period=30, at=10, threshold=85}
Sau 10 phút cabin cao $\TrigPrint{from=o.height}$ m; đạt 85 m vào các phút $\TrigPrint{from=o.reach-times}$.

\begin{center}\TrigDrawWave{id=o}\end{center}
```

Ví dụ: Đo chiều cao tháp từ hai chỗ đứng

```latex
\TrigSolveWave{id=n, distance=20, angles={30, 45}, eye-height=1.5}
Tháp cao $\TrigPrint{from=n.height, decimals=2}$ m.

\begin{center}\TrigDrawWave{id=n}\end{center}
```

### Triangle: Giải tam giác từ cạnh và góc hoặc từ ba đỉnh

Lệnh: `\TrigSolveTriangle`, `\TrigDrawTriangle`.

- `sides`: ba cạnh a, b, c theo thứ tự, cạnh chưa biết để trống; hoặc viết tên như a: 7, b: 5; ví dụ `sides={5, 8, }`
- `angles`: ba góc A, B, C tính bằng độ, góc chưa biết để trống; hoặc viết tên như C: 60; ví dụ `angles={ , , 60}`
- `branch`: chọn tam giác khi hai cạnh và một góc cho hai đáp số (một trong `acute`, `obtuse`); ví dụ `branch=obtuse`
- `points`: ba đỉnh: tọa độ hoặc tên điểm đã khai; ví dụ `points={(0, 0), (4, 0), (1, 3)}`
- `labels`: Nhãn các điểm: true, false, hoặc danh sách chữ; ví dụ `labels={M, N, P}`
- `decimals`: Số chữ số thập phân khi in hoặc vẽ (không có: in chính xác); ví dụ `decimals=2`

Kết quả: `a`, `b`, `c`, `angle-a`, `angle-b`, `angle-c`, `area`, `circumradius`, `inradius`, `heights`, `medians`, `status`, `perimeter`, `semiperimeter`, `is-right`, `solution-count`, `vertices`, `steps`.

Ví dụ: Hai cạnh và góc xen giữa

```latex
\TrigSolveTriangle{id=u, sides={a: 5, b: 8}, angles={C: 60}}
$c = \TrigPrint{from=u.c}$, $S = \TrigPrint{from=u.area}$, $R = \TrigPrint{from=u.circumradius}$

\begin{center}\TrigDrawTriangle{id=u, show={angles}}\end{center}
```

Ví dụ: Tam giác có ba đỉnh cho trước

```latex
\TrigSolveTriangle{id=t, points={(0, 0), (4, 0), (1, 3)}}
$a = \TrigPrint{from=t.a}$, $b = \TrigPrint{from=t.b}$, $c = \TrigPrint{from=t.c}$

\begin{center}\TrigDrawTriangle{id=t, show={altitudes, circumcircle}, labels={M, N, P}}\end{center}
```

Ví dụ: Hai cạnh và góc đối diện, có hai tam giác

```latex
\TrigSolveTriangle{id=v, sides={sqrt(3), 1, }, angles={ , 30, }, branch=obtuse}
Có $\TrigPrint{from=v.solution-count}$ tam giác; tam giác có góc $A$ tù: $\widehat A = \TrigPrint{from=v.angle-a}^\circ$, $c = \TrigPrint{from=v.c}$.
```
