# fastlinalg: Đại số tuyến tính và quy hoạch tuyến tính chính xác

Tệp này đủ để dùng gói `fastlinalg`. Không cần đọc tệp nào khác trong kho.

**Người dùng:** đưa tệp này cho một AI kèm câu: *"Đọc tệp hướng dẫn này rồi viết mã LaTeX cho bài sau, chỉ trả về mã: …"*. Tự viết tay thì chép một mẫu bên dưới rồi sửa số.

**AI:** chỉ dùng lệnh, khóa và trường có trong tệp này, không tự đặt thêm. Đừng tự tính hay tự viết TikZ khi gói làm được: khai đề bài bằng `Solve`, in số bằng `Print`, vẽ bằng `Draw`. Trả về một tài liệu biên dịch được ngay. Việc gói không có thì nói thẳng là không có.

## 1. Khung tài liệu

```latex
\documentclass{article}
\usepackage{amsmath,fontspec}
\usepackage[draw]{fastlinalg}
\begin{document}
% mã của bài đặt ở đây
\end{document}
```

Biên dịch bằng `lualatex`. Tệp `.sty` lấy ở https://ducquanghuy51-art.github.io/TeX-Packages-v3/tai-ve/tex-compute.zip, giải nén cạnh tài liệu.

## 2. Ba bước

| Bước | Viết | Ghi nhớ |
| :-- | :-- | :-- |
| Giải | `\LPSolve<Đối tượng>{id=TÊN, khóa=giá trị, ...}` | không in gì ra trang; `id` tự đặt, mỗi đối tượng một tên |
| In số | `$\LPPrint{from=TÊN.trường}$` | thêm `decimals=2` để làm tròn |
| Vẽ | `\LPDraw<Đối tượng>{id=TÊN}` | mỗi lệnh ra một hình |

- Giá trị có dấu phẩy, dấu `=` hoặc ngoặc vuông phải bọc ngoặc nhọn: `khóa={...}`.
- Kết quả có căn, số pi hay góc lẻ: luôn ghi `decimals` và dùng dấu `\approx`.
- Trường là chữ hoặc đúng/sai (`true`, `false`) thì lấy bằng `\LPVal{TÊN.trường}`, đặt ngoài công thức.
- Đặt chung cho cả tài liệu: `\LPSetup{decimals=2}`. Đổi màu hình: `\TCTheme{name=sgk-vietnam}`; in đen trắng: `\TCTheme{mode=bw}`.

## 3. Chọn đối tượng

- **System**: Hệ phương trình tuyến tính, nghiệm chính xác dạng phân số; nhận một tham số để biện luận.
- **Matrix**: Ma trận số hữu tỉ: định thức, hạng, vết, cộng, nhân, lũy thừa, nghịch đảo.
- **Region**: Miền nghiệm của hệ bất phương trình hai ẩn: các đỉnh, diện tích, số điểm nguyên, và hình tô miền.
- **Objective**: Bài toán tối ưu trên một miền nghiệm: giá trị lớn nhất, nhỏ nhất và điểm đạt được.
- **Reaction**: Cân bằng phương trình hóa học bằng hệ phương trình tuyến tính.

## 4. Từng đối tượng

### System: Hệ phương trình tuyến tính (có thể chứa một tham số)

Lệnh: `\LPSolveSystem`, `\LPDrawSystem`.

- `eq` **bắt buộc**: các phương trình tuyến tính; ví dụ `eq={2x - 3y = -11, 5x + 2y = -1}`
- `vars`: Danh sách tên biến; ví dụ `vars={x, y}`
- `param`: tên tham số để biện luận hệ hai ẩn; ví dụ `param=m`
- `method`: Phương pháp giải (theo đối tượng) (một trong `gauss`, `cramer`, `inverse`); ví dụ `method=auto`
- `values`: Danh sách giá trị tham số khi vẽ họ đường; ví dụ `values={2}`
- `window`: Khung cửa sổ vẽ {xmin, xmax, ymin, ymax}; ví dụ `window={-4, 4, -4, 4}`

Kết quả: `status` một nghiệm (unique), vô nghiệm (none), vô số nghiệm (infinite) hoặc có tham số (parametric); `rank` hạng của ma trận hệ số; `rank-augmented` hạng của ma trận bổ sung; `det` định thức của ma trận hệ số; `solution` nghiệm, theo thứ tự các ẩn; `cramer-dets` các định thức Cramer, có khi method=cramer; `inverse` ma trận nghịch đảo, có khi method=inverse; `free-vars` các ẩn tự do khi có vô số nghiệm; `general-solution` nghiệm tổng quát khi có vô số nghiệm; `det-polys` D, Dx, Dy viết theo tham số; `generic-status` trường hợp tổng quát của tham số; `cases` các giá trị đặc biệt của tham số.

Ví dụ: Giải hệ hai ẩn và minh họa bằng hai đường thẳng

```latex
\LPSolveSystem{id=h, eq={2x - 3y = -11, 5x + 2y = -1}, vars={x, y}}
Nghiệm $(x, y) = \LPPrint{from=h.solution}$.

\begin{center}\LPDrawSystem{id=h}\end{center}
```

### Matrix: Ma trận số hữu tỉ và các phép toán ma trận chính xác

Lệnh: `\LPSolveMatrix`. Không có lệnh vẽ.

- `entries`: Các phần tử của ma trận theo hàng; ví dụ `entries={2, 1, 0; 1, 3, -1; 0, -1, 2}`
- `op`: phép toán trên ma trận đã giải trước đó (một trong `add`, `sub`, `mul`, `smul`, `power`, `transpose`, `inv`); ví dụ `op=add`
- `left`: tên ma trận bên trái; ví dụ `left=m1`
- `right`: tên ma trận bên phải; ví dụ `right=m2`
- `scalar`: số nhân với ma trận, dùng với op=smul; ví dụ `scalar=2`
- `power`: số mũ, dùng với op=power; ví dụ `power=2`

Kết quả: `rows` số hàng; `cols` số cột; `entries` các phần tử, đọc theo hàng; `rank` hạng; `det` định thức; `trace` vết.

Ví dụ: Định thức và hạng của ma trận

```latex
\LPSolveMatrix{id=a, entries={2, 1, 0; 1, 3, -1; 0, -1, 2}}
$\det A = \LPPrint{from=a.det}$, hạng $\LPPrint{from=a.rank}$, vết $\LPPrint{from=a.trace}$.
```

Ví dụ: Ma trận nghịch đảo

```latex
\LPSolveMatrix{id=b, entries={2, 1; 5, 3}}
\LPSolveMatrix{id=c, op=inv, left=b}
$\det B = \LPPrint{from=b.det}$, $\det B^{-1} = \LPPrint{from=c.det}$.
```

### Region: Miền nghiệm trong mặt phẳng của hệ bất phương trình tuyến tính 2 ẩn

Lệnh: `\LPSolveRegion`, `\LPDrawRegion`.

- `ineq` **bắt buộc**: Danh sách bất phương trình tuyến tính 2 ẩn; ví dụ `ineq={x >= 0, y >= 0, x <= 4, y <= 4, x + y <= 6}`
- `vars`: Danh sách tên biến; ví dụ `vars={x, y}`
- `points`: các điểm muốn thử có thuộc miền không; ví dụ `points={(1,1), (4,3)}`
- `window`: Khung cửa sổ vẽ {xmin, xmax, ymin, ymax}; ví dụ `window={-5, 5, -5, 5}`
- `step`: Số bước hiển thị khi vẽ từng bất phương trình; ví dụ `step=2`
- `show`: Các phần vẽ thêm, thay cho phần mặc định của đối tượng; none thì không vẽ phần nào (một trong `region`, `step`, `lattice`); ví dụ `show=lattice`
- `show-projections`: Vẽ nét đứt chiếu đỉnh xuống trục tọa độ; ví dụ `show-projections=true`
- `beamer`: Bọc từng bước vẽ trong overlay beamer (only<k>); ví dụ `beamer=true`

Kết quả: `status` bị chặn (bounded), không bị chặn (unbounded) hoặc rỗng (empty); `vertex-count` số đỉnh; `vertices` tọa độ các đỉnh; `vertex-names` tên các đỉnh trên hình; `vertex-in` đỉnh có thuộc miền không; `area` diện tích; 0 khi miền không bị chặn; `lattice` số điểm nguyên trong miền; 0 khi miền không bị chặn; `points-inside` từng điểm thử có thuộc miền không.

Ví dụ: Miền nghiệm và các đỉnh

```latex
\LPSolveRegion{id=r, ineq={x >= 0, y >= 0, x <= 4, y <= 4, x + y <= 6}}
Miền có $\LPPrint{from=r.vertex-count}$ đỉnh, diện tích $\LPPrint{from=r.area}$.

\begin{center}\LPDrawRegion{id=r}\end{center}
```

### Objective: Hàm mục tiêu tuyến tính và bài toán tối ưu trên một Region

Lệnh: `\LPSolveObjective`, `\LPDrawObjective`.

- `expr` **bắt buộc**: hàm mục tiêu; ví dụ `expr={3x + 5y}`
- `vars`: Danh sách tên biến; ví dụ `vars={x, y}`
- `region` **bắt buộc**: tên miền đã giải bằng Region; ví dụ `region=m`
- `goal`: Mục tiêu tối ưu (một trong `max`, `min`, `both`); ví dụ `goal=both`
- `domain`: Miền giá trị của biến tối ưu (một trong `real`, `integer`); ví dụ `domain=real`
- `window`: Khung cửa sổ vẽ {xmin, xmax, ymin, ymax}; ví dụ `window={-1, 7, -1, 7}`

Kết quả: `coeffs` các hệ số của hàm mục tiêu; `max-status` đạt được (attained), không bị chặn (unbounded), không đạt (unattained) hoặc miền rỗng (infeasible); `max-value` giá trị lớn nhất; `max-point` điểm đạt giá trị lớn nhất; `max-unique` điểm đạt giá trị lớn nhất có duy nhất không; `min-status` tình trạng của giá trị nhỏ nhất; `min-value` giá trị nhỏ nhất; `min-point` điểm đạt giá trị nhỏ nhất; `min-unique` điểm đạt giá trị nhỏ nhất có duy nhất không; `vertex-values` giá trị hàm mục tiêu tại từng đỉnh.

Ví dụ: Kế hoạch sản xuất cho lãi lớn nhất

```latex
\LPSolveRegion{id=m, ineq={x >= 0, y >= 0, x <= 4, y <= 4, x + y <= 6}}
\LPSolveObjective{id=z, region=m, expr={3x + 5y}}
Lãi lớn nhất là $\LPPrint{from=z.max-value}$, đạt tại $\LPPrint{from=z.max-point}$.

\begin{center}\LPDrawObjective{id=z}\end{center}
```

### Reaction: Cân bằng phương trình phản ứng hóa học trung hòa điện

Lệnh: `\LPSolveReaction`. Không có lệnh vẽ.

- `reaction` **bắt buộc**: Phương trình phản ứng hóa học cần cân bằng; ví dụ `reaction={KMnO4 + HCl -> KCl + MnCl2 + H2O + Cl2}`

Kết quả: `status` cân bằng được (balanced), không cân bằng được (none) hoặc nhiều cách (ambiguous); `reactants` số chất tham gia; `products` số chất sản phẩm; `species` các chất, theo thứ tự đã viết; `coefficients` hệ số của từng chất; `equation` phương trình đã cân bằng, in được ngay bằng lệnh Print.

Ví dụ: Cân bằng phản ứng thuốc tím với axit clohiđric

```latex
\LPSolveReaction{id=k,
  reaction={KMnO4 + HCl -> KCl + MnCl2 + H2O + Cl2}}
\[ \LPPrint{from=k.equation} \]
Các hệ số: $\LPPrint{from=k.coefficients}$.
```
