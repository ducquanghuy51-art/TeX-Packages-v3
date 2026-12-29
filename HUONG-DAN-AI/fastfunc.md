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

- **Function**: Khảo sát một hàm số: nghiệm, cực trị, tiệm cận, tính chẵn lẻ, rồi vẽ đồ thị. Bạn chỉ đưa công thức; khung vẽ được tự chọn.
- **Calculus**: Giới hạn, đạo hàm, tiếp tuyến, khai triển Taylor, diện tích dưới đồ thị và điểm uốn. Chọn phép tính bằng khóa op.
- **Curve**: Đường cong cho bằng phương trình bậc hai hoặc tham số: nhận dạng elip, hypebol, parabol và vẽ đúng hình.
- **ODE**: Giải số phương trình vi phân bậc nhất từ một điểm ban đầu, bằng Runge-Kutta, rồi vẽ đường nghiệm.

## 4. Từng đối tượng

### Function: Hàm số một biến, miền xác định, đối xứng, tiệm cận và cực trị

Lệnh: `\CalcSolveFunction`, `\CalcDrawFunction`.

- `expr` **bắt buộc**: công thức của hàm số theo x; ví dụ `expr={x^3 - 3*x^2 - x + 3}`
- `range-spec`: khoảng x dùng để khảo sát và vẽ, mặc định từ -5 đến 5; ví dụ `range-spec=[-3, 4]`
- `param`: hoành độ cần tính giá trị hàm số, mặc định 0; ví dụ `param=2`

Kết quả: `value` giá trị hàm số tại param; `domain` tập xác định; R là mọi số thực; `symmetry` chẵn (even), lẻ (odd) hoặc không (none); `continuity` liên tục (continuous) hoặc có điểm gián đoạn (discontinuous) trên khoảng khảo sát; `roots` các nghiệm trên khoảng khảo sát; `extrema` các điểm cực trị; `asymptotes` các đường tiệm cận.

Ví dụ: Khảo sát và vẽ hàm bậc ba

```latex
\CalcSolveFunction{id=f, expr={x^3 - 3*x^2 - x + 3}}
Đồ thị cắt trục hoành tại các điểm có hoành độ
$\CalcPrint{from=f.roots}$.

\begin{center}\CalcDrawFunction{id=f}\end{center}
```

Ví dụ: Hàm phân thức có tiệm cận

```latex
\CalcSolveFunction{id=g, expr={(2*x - 1)/(x + 1)}}
Các đường tiệm cận: \CalcPrint{from=g.asymptotes}.

\begin{center}\CalcDrawFunction{id=g}\end{center}
```

### Calculus: Giới hạn, đạo hàm, tiếp tuyến, Taylor, tích phân và điểm uốn

Lệnh: `\CalcSolveCalculus`, `\CalcDrawCalculus`.

- `func` **bắt buộc**: công thức của hàm số theo x; ví dụ `func={x^3 - 2*x}`
- `op`: Phép toán cần thực hiện (một trong `deriv`, `tangent`, `limit`, `taylor`, `area`, `concavity`); ví dụ `op=deriv`
- `eval-at`: điểm cần tính đạo hàm, giới hạn hoặc khai triển; ví dụ `eval-at=1/2`
- `lower-bound`: cận dưới của diện tích, hoặc đầu trái của khoảng tìm điểm uốn (mặc định -5); ví dụ `lower-bound=-2`
- `upper-bound`: cận trên của diện tích, hoặc đầu phải của khoảng tìm điểm uốn (mặc định 5); ví dụ `upper-bound=3`
- `order`: bậc của khai triển Taylor, dùng với op=taylor (một trong `1`, `2`, `3`, `4`, `5`, `6`, `7`, `8`); ví dụ `order=4`

Kết quả: `result` kết quả của phép tính: hệ số góc, giới hạn, giá trị, tích phân hoặc số điểm uốn; `expr` đa thức Taylor khi op=taylor; các phép khác trả lại công thức đã cho; `points` điểm trên đồ thị ứng với eval-at, hoặc các điểm uốn; `line` phương trình tiếp tuyến; `inflections` các điểm uốn, có khi op=concavity.

Ví dụ: Tiếp tuyến của đồ thị tại một điểm

```latex
\CalcSolveCalculus{id=t, func={x^3 - 2*x}, op=deriv, eval-at=1/2}
Hệ số góc tại $x=\frac12$ là $\CalcPrint{from=t.result}$.

\begin{center}\CalcDrawCalculus{id=t}\end{center}
```

Ví dụ: Diện tích dưới đường cong

```latex
\CalcSolveCalculus{id=s, func={x^3 - 2*x}, op=area, lower-bound=-2, upper-bound=3}
$\displaystyle\int_{-2}^{3}(x^3-2x)\,dx = \CalcPrint{from=s.result}$

\begin{center}\CalcDrawCalculus{id=s}\end{center}
```

Ví dụ: Điểm uốn của đồ thị

```latex
\CalcSolveCalculus{id=u, func={x^3 - 3*x^2 - x + 3}, op=concavity}
Điểm uốn: $\CalcPrint{from=u.inflections}$.

\begin{center}\CalcDrawCalculus{id=u}\end{center}
```

### Curve: Đường cong tham số, cực, hàm ẩn, conic và spline

Lệnh: `\CalcSolveCurve`, `\CalcDrawCurve`.

- `eq` **bắt buộc**: phương trình đường cong bậc hai theo x và y; ví dụ `eq={(x-1)^2/9 + (y+2)^2/4 = 1}`
- `x-expr`: hoành độ x(t), dùng cho đường tham số; ví dụ `x-expr={2*cos(t)}`
- `y-expr`: tung độ y(t), dùng cho đường tham số; ví dụ `y-expr={sin(2*t)}`
- `t-range`: Khoảng tham số t; ví dụ `t-range={0, 6.283}`

Kết quả: `path` các điểm dùng để vẽ; `conic-type` loại đường: ellipse, hyperbola, parabola, line hoặc parametric; `analysis` tâm và bán trục, hoặc đỉnh của parabol.

Ví dụ: Nhận dạng và vẽ một elip

```latex
\CalcSolveCurve{id=e, eq={(x-1)^2/9 + (y+2)^2/4 = 1}}
\begin{center}\CalcDrawCurve{id=e}\end{center}
```

### ODE: Phương trình vi phân thường (Euler / Runge-Kutta)

Lệnh: `\CalcSolveODE`, `\CalcDrawODE`.

- `eq` **bắt buộc**: phương trình dạng y' = biểu thức theo x và y; ví dụ `eq={y' = y*(1-y)}`
- `init-point`: Điểm điều kiện ban đầu (x0, y0) cho PTVP; ví dụ `init-point={(0, 0.2)}`
- `lower-bound`: x bắt đầu; phải bằng hoành độ của init-point, có thể bỏ trống; ví dụ `lower-bound=0`
- `upper-bound`: x kết thúc; ví dụ `upper-bound=5`
- `step-size`: Bước tính số cho PTVP; ví dụ `step-size=0.1`

Kết quả: `points` các điểm của đường nghiệm số; `final-value` giá trị y tại x cuối.

Ví dụ: Mô hình tăng trưởng logistic

```latex
\CalcSolveODE{id=l, eq={y' = y*(1-y)}, init-point={(0, 0.2)}, lower-bound=0, upper-bound=5, step-size=0.1}
Từ $y(0)=0{,}2$, sau 5 đơn vị thời gian: $y(5) \approx \CalcPrint{from=l.final-value, decimals=3}$.

\begin{center}\CalcDrawODE{id=l}\end{center}
```
