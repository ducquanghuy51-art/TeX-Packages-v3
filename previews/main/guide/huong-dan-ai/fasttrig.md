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
- Kết quả giữ dạng đúng: phân số, căn, số pi. Muốn số thập phân thì ghi `decimals=2` và dùng dấu `\approx`.
- Khóa cần một đối tượng khác thì nhận tên đã khai (`id`) hoặc giá trị viết thẳng. Dùng lại từ hai lần trở lên thì khai trước rồi gọi tên.
- Trường đúng/sai: `$\TrigPrint{from=TÊN.trường}$` in ra "đúng" hoặc "sai". Muốn tự chọn chữ: `\TCIf{TÊN.trường}{chữ khi đúng}{chữ khi sai}`.
- Trường là từ tiếng Anh (`none`, `increasing`, `unique`...): `\TrigPrint{from=TÊN.trường}` in ra tiếng Việt (vô nghiệm, đồng biến, nghiệm duy nhất...). `\TrigVal{TÊN.trường}` cho từ gốc, dùng để so sánh.
- Trường là chữ thì lấy bằng `\TrigVal{TÊN.trường}`, đặt ngoài công thức.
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

Khai một trong các cách:

- `angle=17pi/6`: góc theo radian; các giá trị sin, cos, tan, cot đúng dạng căn thức
- `angle=420, unit=deg`: góc theo độ
- `angle=17pi/6, domain={[0, 2pi)}`: góc có cùng điểm cuối nằm trong domain
- `angle=pi/3, expr={2sin(x)^2 - cos(2x)}`: giá trị của biểu thức tại góc: result
- `ratio-name=sin, value=3/5, quadrant=2`: biết một giá trị lượng giác và góc phần tư
- `ratio-name=cos, value=-1/2, unit=deg`: tìm góc từ một giá trị
- `angles={0, 30, 45, 60, 90}, unit=deg`: bảng giá trị của nhiều góc

`unit` nhận: `rad`, `deg`.

`ratio-name` nhận: `sin`, `cos`, `tan`, `cot`.

Thêm vào lệnh vẽ:

- `labels`: Nhãn các điểm: true, false, hoặc danh sách chữ; ví dụ `labels=true`
- `from-angle`: Góc bắt đầu; ví dụ `from-angle=0`
- `decimals`: Số chữ số thập phân khi in hoặc vẽ (không có: in chính xác); ví dụ `decimals=2`

Kết quả: `rad` góc theo radian; `deg` góc theo độ; `principal` góc cùng tia cuối nằm trong khoảng ghi ở domain; `sin` sin, dạng căn với góc đặc biệt; `cos` cos; `tan` tan; `cot` cot; `quadrant` góc phần tư, 0 nếu nằm trên trục; `candidates` các góc tìm được từ giá trị đã cho; `turns` số vòng; `dms` độ, phút, giây; `range` khoảng đã tìm góc; `count` số góc; `result` giá trị của biểu thức ghi ở expr; `steps` các bước tính.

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

Ví dụ: Lời giải từng bước

```latex
\TrigSolveAngle{id=s, ratio-name=sin, value=3/5, quadrant=2}
\TrigPrint{from=s.steps}
```

### Equation: Phương trình lượng giác: họ nghiệm và các nghiệm trên một khoảng

Lệnh: `\TrigSolveEquation`. Không có lệnh vẽ.

Khai một trong các cách:

- `eq={sin(x) = 1/2}`: mọi nghiệm: general; nghiệm trong một vòng: roots
- `eq={2cos(2x - pi/3) = sqrt(3)}, domain={[0, 2pi)}`: thêm nghiệm trong domain
- `eq={cos(x) = 1/2}, unit=deg`: nghiệm theo độ
- `eq={sin(2x) = 0}, exclude={sin(x) = 0}`: loại nghiệm của phương trình khác; điều kiện mẫu khác 0 thì gói tự loại

`unit` nhận: `rad`, `deg`.

Kết quả: `status` có nghiệm (solvable), vô nghiệm (none) hoặc nghiệm là mọi số (all); `roots` các nghiệm trong khoảng; `count` số nghiệm trong khoảng; `general` nghiệm tổng quát, k là số nguyên; hai họ đối nhau viết chung một dấu +-, in ra là ±; `families` các họ nghiệm, không kèm tên biến; `excluded` các điểm bị loại vì biểu thức không xác định hoặc vì exclude; `steps` các bước giải.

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

Ví dụ: Hai họ nghiệm đối nhau viết chung một dấu ±

```latex
\TrigSolveEquation{id=c, eq={cos(x) = 1/2}}
$\TrigPrint{from=c.general}$

\TrigSolveEquation{id=c, eq={3cos(2x) = 1}}
$\TrigPrint{from=c.general}$
```

Ví dụ: Phương trình có mẫu

```latex
\TrigSolveEquation{id=m, eq={sin(2x)/(1 + cos(2x)) = 0}}
Loại: $\TrigPrint{from=m.excluded}$. Nghiệm: $\TrigPrint{from=m.general}$
```

Ví dụ: Phương trình có nghiệm hay không

```latex
\TrigSolveEquation{id=a, eq={sin(x) = 1/2}}
\TrigSolveEquation{id=b, eq={sin(x) = 2}}
Phương trình thứ nhất: \TrigPrint{from=a.status}. Phương trình thứ hai: \TrigPrint{from=b.status}.
```

### Inequality: Bất phương trình lượng giác

Lệnh: `\TrigSolveInequality`. Không có lệnh vẽ.

Khai một trong các cách:

- `ineq={sin(x) >= 1/2}`: tập nghiệm theo chu kì
- `ineq={2sin(x)^2 - sin(x) - 1 <= 0}, domain={[0, 2pi]}`: tập nghiệm trong một đoạn

`unit` nhận: `rad`, `deg`.

Kết quả: `status` có nghiệm (solvable), vô nghiệm (none) hoặc nghiệm là mọi số (all); `general` tập nghiệm, k là số nguyên; `intervals` các khoảng nghiệm trong domain; `steps` các mốc đổi dấu; `count` số khoảng nghiệm.

Ví dụ: Giải sin x >= 1/2

```latex
\TrigSolveInequality{id=q, ineq={sin(x) >= 1/2}, domain={[0, 2pi]}}
Tập nghiệm: $\TrigPrint{from=q.general}$

Trên $[0; 2\pi]$: $\TrigPrint{from=q.intervals}$
```

### RootSet: Họ nghiệm: gộp, loại, lọc theo khoảng, cộng lại

Lệnh: `\TrigSolveRootSet`, `\TrigDrawRootSet`.

Khai một trong các cách:

- `families={pi/6 + k*2pi, 5pi/6 + k*2pi}, domain={[0, 4pi]}`: các họ nghiệm viết tay; k là số nguyên
- `families={k*pi/2}, exclude={k*pi}`: bỏ bớt một họ, hoặc bỏ nghiệm của một phương trình
- `roots-of=p`: các nghiệm của phương trình đã giải

Thêm vào lệnh vẽ:

- `labels`: Nhãn các điểm: true, false, hoặc danh sách chữ; ví dụ `labels=true`
- `decimals`: Số chữ số thập phân khi in hoặc vẽ (không có: in chính xác); ví dụ `decimals=2`

Kết quả: `families` các họ sau khi gộp; `roots` các nghiệm trong khoảng; `count` số nghiệm trong khoảng; `sum` tổng các nghiệm trong khoảng; `points` tọa độ các điểm trên đường tròn đơn vị; `sum-over-pi` tổng các nghiệm chia cho pi; `smallest-positive` nghiệm dương nhỏ nhất; `largest-negative` nghiệm âm lớn nhất; `steps` các bước gộp và loại; `general` nghiệm tổng quát, k là số nguyên; hai họ đối nhau viết chung một dấu +-, in ra là ±; `excluded` các họ đã bị loại.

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

Khai một trong các cách:

- `eq={2sin(x) = m}, param=m`: m để phương trình có nghiệm
- `eq={2sin(x) = m}, param=m, count=2, domain={[0, pi]}`: m để có đúng 2 nghiệm trong domain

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

Khai một trong các cách:

- `expr={sin(x)^4 - cos(x)^4}`: rút gọn
- `expr={sin(3x) + sin(x)}, form-of=product`: biến tổng thành tích
- `expr={sin(3x)cos(x)}, form-of=sum`: biến tích thành tổng
- `expr={cos(3x)}, form-of=expanded`: khai triển góc nhân, góc cộng; thêm target=sin là chỉ theo sin
- `expr={sin(x)^2}, form-of=lowered-power`: hạ bậc
- `expr={sin(x) + sqrt(3)cos(x)}, form-of=single-wave`: đưa về một hàm sin; target=cos là về cos
- `expr={cos(pi - x)}, form-of=reduced`: dùng góc liên quan đặc biệt
- `left={sin(2x)}, right={2sin(x)cos(x)}`: hai vế có luôn bằng nhau không; sai thì có phản ví dụ
- `left={cos(A + B)}, right={-cos(C)}, var={A, B, C}`: đẳng thức trong tam giác: ba biến thì hiểu là ba góc của tam giác

`form-of` nhận: `simplified`, `expanded`, `product`, `sum`, `reduced`, `single-wave`, `lowered-power`.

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

Ví dụ: Chứng minh đẳng thức

```latex
\TrigSolveTransform{id=i, left={sin(2x)}, right={2sin(x)cos(x)}}
\TrigPrint{from=i.steps}
```

### Wave: Hàm lượng giác: khảo sát, giá trị lớn nhất và nhỏ nhất, mô hình dao động, vòng quay, đo cao

Lệnh: `\TrigSolveWave`, `\TrigDrawWave`.

Khai một trong các cách:

- `expr={3sin(2x - pi/3) + 1}`: hàm lượng giác: biên độ, chu kì, giá trị lớn nhất, nhỏ nhất, đồ thị
- `expr={2sin(x) + 1}, at=pi/6, threshold=2`: giá trị tại at; các nơi đạt threshold
- `expr={cos(2x) - 2cos(x)}, domain={[0, pi]}`: xét trên một đoạn
- `amplitude=5, period=12, phase=-pi/3, shift=10, at=4`: dao động biết biên độ, chu kì, pha, vị trí giữa
- `radius=50, center-height=60, period=30, at=10, threshold=85`: vòng quay: độ cao sau 10 phút, lúc nào cao 85
- `distance=30, angles=60`: đo chiều cao từ một góc nâng (độ)
- `distance=20, angles={30, 45}, eye-height=1.5`: từ hai chỗ đứng cách nhau 20

`start-position` nhận: `bottom`, `right`, `top`, `left`.

Thêm vào lệnh vẽ:

- `with`: Đối tượng, số liệu hoặc nhãn dùng cùng phép toán op; ví dụ `with={g, q}`
- `fill`: Có tô phần trong hay không; ví dụ `fill=true`
- `labels`: Nhãn các điểm: true, false, hoặc danh sách chữ; ví dụ `labels=true`
- `decimals`: Số chữ số thập phân khi in hoặc vẽ (không có: in chính xác); ví dụ `decimals=2`

Kết quả: `amplitude` biên độ, khi hàm là một sóng; `period` chu kỳ nhỏ nhất; `phase` pha, khi hàm là một sóng; `min-val` giá trị nhỏ nhất; `max-val` giá trị lớn nhất; `value-at` giá trị tại thời điểm at; `reaches` có đạt mức threshold không; `height` độ cao tìm được; `range` tập giá trị; `max-at` các chỗ đạt giá trị lớn nhất; `min-at` các chỗ đạt giá trị nhỏ nhất; `parity` chẵn (even), lẻ (odd) hoặc không chẵn không lẻ (neither); `shift` đường giữa của sóng; `reach-times` các lúc đạt mức threshold trong một chu kỳ hoặc trong domain; `distance` khoảng cách từ người đứng gần tới chân tháp; `steps` các bước tính; `asymptotes` các tiệm cận đứng; `roots` các nghiệm của hàm.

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

Ví dụ: Tính chẵn lẻ và lời giải

```latex
\TrigSolveWave{id=w, expr={3sin(2x - pi/3) + 1}}
\TrigSolveWave{id=c, expr={cos(x)}}
Hàm thứ nhất \TrigPrint{from=w.parity}, hàm thứ hai \TrigPrint{from=c.parity}.

\TrigPrint{from=w.steps}
```

### Triangle: Giải tam giác từ cạnh và góc hoặc từ ba đỉnh

Lệnh: `\TrigSolveTriangle`, `\TrigDrawTriangle`.

Khai một trong các cách:

- `sides={7, 8, 9}`: ba cạnh a, b, c
- `sides={5, 8, }, angles={ , , 60}`: bỏ trống chỗ chưa biết; thứ tự a, b, c và A, B, C; góc theo độ
- `sides={a: 7, b: 5}, angles={C: 60}`: hoặc ghi tên cạnh, tên góc
- `sides={sqrt(3), 1, }, angles={ , 30, }, branch=obtuse`: có hai tam giác thì branch chọn
- `points={(0, 0), (4, 0), (1, 3)}`: ba đỉnh

`branch` nhận: `acute`, `obtuse`.

Thêm vào lệnh vẽ:

- `labels`: Nhãn các điểm: true, false, hoặc danh sách chữ; ví dụ `labels={M, N, P}`
- `decimals`: Số chữ số thập phân khi in hoặc vẽ (không có: in chính xác); ví dụ `decimals=2`

Kết quả: `a` cạnh a; `b` cạnh b; `c` cạnh c; `angle-a` góc đối diện cạnh a, tính bằng độ; `angle-b` góc đối diện cạnh b; `angle-c` góc đối diện cạnh c; `area` diện tích; `circumradius` bán kính đường tròn ngoại tiếp; `inradius` bán kính đường tròn nội tiếp; `heights` ba đường cao ứng với a, b, c; `medians` ba đường trung tuyến ứng với a, b, c; `status` một tam giác (unique), hai tam giác (ambiguous) hoặc không có (none); `perimeter` chu vi; `semiperimeter` nửa chu vi; `is-right` có góc vuông không; `solution-count` số tam giác thỏa đề; `vertices` tọa độ ba đỉnh A, B, C; `steps` các công thức đã dùng.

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

Ví dụ: Bài toán có mấy tam giác

```latex
\TrigSolveTriangle{id=v, sides={sqrt(3), 1, }, angles={ , 30, }}
Có \TrigPrint{from=v.status} thỏa mãn đề bài.
```
