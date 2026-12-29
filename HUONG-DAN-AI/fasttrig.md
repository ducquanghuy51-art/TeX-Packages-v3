# fasttrig: Góc, phương trình, đồng nhất thức, hàm sóng và giải tam giác lượng giác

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

- **Angle**: Góc lượng giác theo độ hoặc radian: giá trị đặc biệt, góc phần tư và hình trên đường tròn đơn vị.
- **Equation**: Phương trình lượng giác cơ bản: nghiệm trên một khoảng cho trước và họ nghiệm.
- **Transform**: Rút gọn biểu thức bằng các đồng nhất thức lượng giác thường gặp.
- **Wave**: Hàm sóng dạng A sin(bx + c): biên độ, chu kỳ, pha, giá trị lớn nhất và nhỏ nhất.
- **Triangle**: Giải tam giác khi biết ba cạnh, hai cạnh và góc xen giữa, hoặc một cạnh và hai góc: các cạnh, góc, diện tích, bán kính đường tròn ngoại tiếp và nội tiếp.

## 4. Từng đối tượng

### Angle: Góc lượng giác (độ/radian) và giá trị lượng giác đặc biệt

Lệnh: `\TrigSolveAngle`, `\TrigDrawAngle`.

- `angle` **bắt buộc**: Góc lượng giác (độ hoặc bội phân số pi); ví dụ `angle=420`
- `unit`: Đơn vị góc (một trong `rad`, `deg`); ví dụ `unit=deg`

Kết quả: `rad` góc quy về một vòng, tính theo đơn vị π; `deg` góc đã cho, tính bằng độ; `sin` sin, dạng căn với góc đặc biệt; `cos` cos; `tan` tan; `cot` cot; `quadrant` góc phần tư.

Ví dụ: Góc 420 độ trên đường tròn đơn vị

```latex
\TrigSolveAngle{id=a, angle=420, unit=deg}
Góc phần tư thứ $\TrigPrint{from=a.quadrant}$, $\cos 420^\circ = \TrigPrint{from=a.cos}$

\begin{center}\TrigDrawAngle{id=a}\end{center}
```

### Equation: Phương trình lượng giác cơ bản trên một khoảng cho trước

Lệnh: `\TrigSolveEquation`. Không có lệnh vẽ.

- `eq` **bắt buộc**: phương trình dạng sin(x) = a, cos(x) = a hoặc tan(x) = a; ví dụ `eq={sin(x) = 1/2}`
- `range-spec`: khoảng cần tìm nghiệm, mặc định [0, 2pi). Ngoặc vuông là lấy đầu mút, ngoặc tròn là không lấy; ví dụ `range-spec={[-pi, pi)}`

Kết quả: `status` có nghiệm (ok) hoặc vô nghiệm (none); `roots` các nghiệm trong khoảng, tính bằng radian; `count` số nghiệm trong khoảng; `general` họ nghiệm.

Ví dụ: Giải phương trình sin x = 1/2

```latex
\TrigSolveEquation{id=e, eq={sin(x) = 1/2}}
Trong $[0; 2\pi)$ có $\TrigPrint{from=e.count}$ nghiệm: $\TrigPrint{from=e.roots}$.
```

Ví dụ: Nghiệm trên khoảng đề bài cho

```latex
\TrigSolveEquation{id=k, eq={cos(x) = -1/2}, range-spec={[-pi, 3pi)}}
Trên $[-\pi; 3\pi)$ có $\TrigPrint{from=k.count}$ nghiệm: $\TrigPrint{from=k.roots}$.
```

### Transform: Rút gọn theo bảng đồng nhất thức lượng giác có sẵn

Lệnh: `\TrigSolveTransform`. Không có lệnh vẽ.

- `expr` **bắt buộc**: biểu thức theo x; ví dụ `expr={2*sin(x)*cos(x)}`

Kết quả: `result` biểu thức sau khi rút gọn; `is-valid` biểu thức có trong 10 đồng nhất thức mà thư viện biết không.

Ví dụ: Rút gọn 2 sin x cos x

```latex
\TrigSolveTransform{id=t, expr={2*sin(x)*cos(x)}}
Kết quả: \texttt{\TrigVal{t.result}}
```

### Wave: Hàm điều hòa/sóng và cực trị lượng giác

Lệnh: `\TrigSolveWave`, `\TrigDrawWave`.

- `expr` **bắt buộc**: hàm dạng A sin(bx + c) + d hoặc A cos(bx + c) + d; ví dụ `expr={3*sin(2*x - pi/3)}`
- `range-spec`: khoảng x của hình vẽ; ví dụ `range-spec=[0, 2pi]`

Kết quả: `amplitude` biên độ; `period` chu kỳ; `phase` pha; `min-val` giá trị nhỏ nhất; `max-val` giá trị lớn nhất.

Ví dụ: Biên độ và chu kỳ của một dao động

```latex
\TrigSolveWave{id=w, expr={3*sin(2*x - pi/3)}}
Biên độ $\TrigPrint{from=w.amplitude}$, chu kỳ $\approx \TrigPrint{from=w.period, decimals=3}$.

\begin{center}\TrigDrawWave{id=w}\end{center}
```

### Triangle: Giải tam giác khi biết ba cạnh, hai cạnh và góc xen giữa, hoặc một cạnh và hai góc

Lệnh: `\TrigSolveTriangle`, `\TrigDrawTriangle`.

- `sides`: ba cạnh a, b, c; cạnh chưa biết để trống; ví dụ `sides={5, 8, }`
- `angles`: ba góc A, B, C đối diện với a, b, c, tính bằng độ; góc chưa biết để trống. Cần đúng ba dữ kiện, và hai cạnh thì phải kèm góc xen giữa; ví dụ `angles={ , , 60}`

Kết quả: `a` cạnh a; `b` cạnh b; `c` cạnh c; `angle-a` góc đối diện cạnh a, tính bằng độ; `angle-b` góc đối diện cạnh b; `angle-c` góc đối diện cạnh c; `area` diện tích; `circumradius` bán kính đường tròn ngoại tiếp; `inradius` bán kính đường tròn nội tiếp.

Ví dụ: Giải tam giác 5, 12, 13

```latex
\TrigSolveTriangle{id=t, sides={5, 12, 13}}
$S = \TrigPrint{from=t.area}$, $R = \TrigPrint{from=t.circumradius}$, $r = \TrigPrint{from=t.inradius}$

\begin{center}\TrigDrawTriangle{id=t}\end{center}
```

Ví dụ: Hai cạnh và góc xen giữa

```latex
\TrigSolveTriangle{id=u, sides={5, 8, }, angles={ , , 60}}
$c = \TrigPrint{from=u.c}$, $\widehat A \approx \TrigPrint{from=u.angle-a, decimals=2}^\circ$

\begin{center}\TrigDrawTriangle{id=u}\end{center}
```
