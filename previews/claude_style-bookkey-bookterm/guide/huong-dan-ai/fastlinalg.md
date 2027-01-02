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
- Kết quả giữ dạng đúng: phân số, căn, số pi. Muốn số thập phân thì ghi `decimals=2` và dùng dấu `\approx`.
- Khóa cần một đối tượng khác thì nhận tên đã khai (`id`) hoặc giá trị viết thẳng. Dùng lại từ hai lần trở lên thì khai trước rồi gọi tên.
- Trường đúng/sai: `$\LPPrint{from=TÊN.trường}$` in ra "đúng" hoặc "sai". Muốn tự chọn chữ: `\TCIf{TÊN.trường}{chữ khi đúng}{chữ khi sai}`.
- Trường là từ tiếng Anh (`none`, `increasing`, `unique`...): `\LPPrint{from=TÊN.trường}` in ra tiếng Việt (vô nghiệm, đồng biến, nghiệm duy nhất...). `\LPVal{TÊN.trường}` cho từ gốc, dùng để so sánh.
- Trường là chữ thì lấy bằng `\LPVal{TÊN.trường}`, đặt ngoài công thức.
- Đặt chung cho cả tài liệu: `\LPSetup{decimals=2}`. Đổi màu hình: `\TCTheme{name=sgk-vietnam}`; in đen trắng: `\TCTheme{mode=bw}`.

## 3. Chọn đối tượng

- **System**: Hệ phương trình tuyến tính: khử Gauss, định thức Cramer hay ma trận nghịch đảo, có lời giải từng bước; nhận một tham số để biện luận.
- **Matrix**: Ma trận số hữu tỉ: định thức, hạng, vết, cộng, nhân, tích vô hướng, lũy thừa, nghịch đảo, kèm biến đổi từng bước.
- **Region**: Miền nghiệm của hệ bất phương trình hai ẩn: các đỉnh, diện tích, số điểm nguyên, và hình tô miền hoặc gạch bỏ phần ngoài.
- **Objective**: Giá trị lớn nhất, nhỏ nhất của biểu thức bậc nhất trên một miền: điểm đạt được, đường mức, bảng giá trị tại các đỉnh.
- **Reaction**: Cân bằng phương trình hóa học bằng hệ phương trình tuyến tính.

## 4. Từng đối tượng

### System: Hệ phương trình tuyến tính, có thể chứa một tham số

Lệnh: `\LPSolveSystem`, `\LPDrawSystem`.

Khai một trong các cách:

- `eq={2x - 3y = -11, 5x + 2y = -1}`: hệ phương trình bậc nhất, số ẩn tùy ý; hai ẩn thì vẽ được
- `eq={2x + y = 5, x - y = 1}, method=cramer`: cách giải: cho steps theo định thức, ma trận nghịch đảo hoặc khử Gauss
- `eq={mx + y = 2, x + my = 2}, param=m`: biện luận theo tham số

`method` nhận: `auto`, `gauss`, `cramer`, `inverse`.

Thêm vào lệnh vẽ:

- `param-values`: các giá trị của tham số cần vẽ; không ghi thì là 0; ví dụ `param-values={-1, 0, 1}`
- `show`: Các phần vẽ thêm, thay cho phần mặc định của đối tượng; none thì không vẽ phần nào; ví dụ `show=pivot`
- `labels`: Nhãn các điểm: true, false, hoặc danh sách chữ; ví dụ `labels=true`
- `line-labels`: tên các đường: true ghi d1, d2, …; eq ghi phương trình; hoặc một danh sách tên; ví dụ `line-labels=eq`
- `window`: khung hình: xmin, xmax, ymin, ymax; không ghi thì tự chọn; ví dụ `window={-3, 5, -2, 6}`

Kết quả: `status` một nghiệm (unique), vô nghiệm (none), vô số nghiệm (infinite) hoặc có tham số (parametric); `rank` hạng của ma trận hệ số; `rank-augmented` hạng của ma trận bổ sung; `det` định thức của ma trận hệ số, khi số phương trình bằng số ẩn; `solution` nghiệm, theo thứ tự các ẩn; solution.x là giá trị của ẩn x; `cramer-dets` các định thức Cramer, theo thứ tự các ẩn; `inverse` ma trận nghịch đảo của ma trận hệ số; `free-vars` các ẩn tự do khi có vô số nghiệm; `general-solution` nghiệm tổng quát, viết theo ẩn tự do hoặc theo tham số; `det-polys` D, Dx, Dy viết theo tham số; `generic-status` tình trạng của hệ với hầu hết giá trị của tham số; `cases` các giá trị đặc biệt của tham số và tình trạng của hệ khi đó; `steps` lời giải từng bước theo cách đã chọn; `casio-keys` dãy phím nhập hệ 2 đến 4 ẩn vào máy tính Casio fx-880BTG.

Ví dụ: Giải hệ hai ẩn và minh họa bằng hai đường thẳng

```latex
\LPSolveSystem{id=h, eq={2x - 3y = -11, 5x + 2y = -1}}
Nghiệm $x = \LPPrint{from=h.solution.x}$, $y = \LPPrint{from=h.solution.y}$.

\begin{center}\LPDrawSystem{id=h, line-labels=eq}\end{center}
```

Ví dụ: Khử Gauss từng bước

```latex
\LPSolveSystem{id=g, eq={x + 2y + z = 4, 2x - y + z = 3, x + y + 3z = 6}}
\LPPrint{from=g.eq, form=cases}

\LPPrint{from=g.steps}

Nghiệm $(\LPPrint{from=g.solution})$.
```

Ví dụ: Quy tắc Cramer

```latex
\LPSolveSystem{id=c, eq={2x + y = 5, x - y = 1}, method=cramer}
\LPPrint{from=c.steps}

Nghiệm $(\LPPrint{from=c.solution})$, các định thức $\LPPrint{from=c.cramer-dets}$.
```

Ví dụ: Vô số nghiệm

```latex
\LPSolveSystem{id=v, eq={x + y + z = 6, x - y = 1}}
Ẩn tự do: \LPPrint{from=v.free-vars}. Nghiệm: $(\LPPrint{from=v.general-solution})$.
```

Ví dụ: Biện luận theo tham số

```latex
\LPSolveSystem{id=m, eq={mx + y = 2, x + my = 2}, param=m}
$D, D_x, D_y$: \LPPrint{from=m.det-polys}.

Hệ có nghiệm duy nhất $x = \LPPrint{from=m.general-solution.x}$, trừ khi $m = 1$ hoặc $m = -1$.
```

Ví dụ: Họ đường thẳng đi qua một điểm cố định

```latex
\LPSolveSystem{id=q, eq={mx + y = m + 2, x + 2y = 5}, param=m}
\begin{center}\LPDrawSystem{id=q, param-values={-1, 0, 1}, show=pivot, window={-3, 5, -2, 6}}\end{center}
```

Ví dụ: Dãy phím máy tính

```latex
\LPSolveSystem{id=k, eq={2x + y = 5, x - y = 1}}
\LPVal{k.casio-keys}
```

Ví dụ: Kết luận về số nghiệm

```latex
\LPSolveSystem{id=h, eq={2x - 3y = -11, 5x + 2y = -1}}
\LPSolveSystem{id=m, eq={mx + y = 1, x + my = 1}, param=m}
Hệ thứ nhất: \LPPrint{from=h.status}.

Hệ thứ hai: \LPPrint{from=m.status}. Trường hợp riêng: \LPPrint{from=m.cases}.
```

### Matrix: Ma trận số hữu tỉ và các phép toán ma trận chính xác

Lệnh: `\LPSolveMatrix`. Không có lệnh vẽ.

Khai một trong các cách:

- `entries={1, 2, 3; 4, 5, 6}`: dấu chấm phẩy hết một hàng
- `entries={1, 2, 3, 4, 5, 6}, rows=2`: hoặc ghi số hàng
- `op=mul, left=a, right=b`: add, sub, mul, dot với hai ma trận đã khai
- `op=add, left=a, right={[5, -2; 1, 0]}`: viết thẳng một ma trận trong ngoặc vuông
- `op=power, left=a, power=3`: lũy thừa
- `op=smul, left=a, scalar=-3/2`: nhân với một số
- `op=inv, left=a`: nghịch đảo; transpose là chuyển vị

`op` nhận: `add`, `sub`, `mul`, `dot`, `smul`, `power`, `transpose`, `inv`.

Kết quả: `rows` số hàng; `cols` số cột; `entries` các phần tử, đọc theo hàng; entries.2.1 là phần tử hàng 2 cột 1; `rank` hạng; `det` định thức, khi ma trận vuông; `trace` vết, khi ma trận vuông; `value` kết quả của tích vô hướng; `steps` các phép biến đổi hàng, hoặc phép tính đã viết ra.

Ví dụ: Định thức và hạng của ma trận

```latex
\LPSolveMatrix{id=a, entries={2, 1, 0; 1, 3, -1; 0, -1, 2}}
$A = \LPPrint{from=a.entries}$ có $\det A = \LPPrint{from=a.det}$, hạng $\LPPrint{from=a.rank}$, vết $\LPPrint{from=a.trace}$.
```

Ví dụ: Nhân hai ma trận

```latex
\LPSolveMatrix{id=a, entries={1, 2; 3, 4}}
\LPSolveMatrix{id=b, entries={2, 0; 1, 2}}
\LPSolveMatrix{id=p, op=mul, left=a, right=b}
\LPPrint{from=p.steps}
```

Ví dụ: Ma trận nghịch đảo

```latex
\LPSolveMatrix{id=b, entries={2, 1; 5, 3}}
\LPSolveMatrix{id=c, op=inv, left=b}
$B^{-1} = \LPPrint{from=c.entries, form=bracket}$.

\LPPrint{from=c.steps}
```

### Region: Miền nghiệm của hệ bất phương trình bậc nhất hai ẩn

Lệnh: `\LPSolveRegion`, `\LPDrawRegion`.

Khai một trong các cách:

- `ineq={x >= 0, y >= 0, x + y <= 4}`: miền nghiệm của hệ bất phương trình hai ẩn, các đỉnh, diện tích
- `ineq={x + y >= 2, x - 2y < 2}, test-points={(3, 2), (0, 0)}`: xét điểm có thuộc miền không
- `ineq={a >= 0, b >= 0, a + b <= 3}, vars={a, b}`: tên hai ẩn khác

Thêm vào lệnh vẽ:

- `outside`: phần ngoài miền: none để trống, hatch gạch chéo, band vạch ngắn dọc bờ, fill tô màu (một trong `none`, `hatch`, `band`, `fill`); ví dụ `outside=hatch`
- `show`: Các phần vẽ thêm, thay cho phần mặc định của đối tượng; none thì không vẽ phần nào; ví dụ `show=lattice`
- `labels`: Nhãn các điểm: true, false, hoặc danh sách chữ; ví dụ `labels=false`
- `line-labels`: tên các đường: true ghi d1, d2, …; eq ghi phương trình; hoặc một danh sách tên; ví dụ `line-labels=eq`
- `window`: khung hình: xmin, xmax, ymin, ymax; không ghi thì tự chọn; ví dụ `window={-5, 5, -5, 5}`
- `overlay`: trong lớp beamer, mỗi trang hiện thêm một bất phương trình; ví dụ `overlay=true`
- `draw-step`: chỉ vẽ chừng ấy bất phương trình đầu tiên; ví dụ `draw-step=2`

Kết quả: `status` bị chặn (bounded), không bị chặn (unbounded) hoặc rỗng (empty); `is-empty` miền có rỗng không; `is-bounded` miền có bị chặn không; `vertex-count` số đỉnh; `vertices` tọa độ các đỉnh; vertices.A là đỉnh A; `vertex-names` tên các đỉnh trên hình; `vertex-in` đỉnh có thuộc miền không; `area` diện tích, khi miền bị chặn; `lattice` số điểm nguyên trong miền, khi miền bị chặn; `points-inside` từng điểm thử có thuộc miền không; `recession` các hướng đi mãi vẫn ở trong miền; `steps` từng bất phương trình: đường bờ, giao với hai trục, phép thử một điểm.

Ví dụ: Miền nghiệm và các đỉnh

```latex
\LPSolveRegion{id=r, ineq={0 <= x <= 4, 0 <= y <= 4, x + y <= 6}}
Miền có $\LPPrint{from=r.vertex-count}$ đỉnh: \LPPrint{from=r.vertices}, diện tích $\LPPrint{from=r.area}$.

\begin{center}\LPDrawRegion{id=r}\end{center}
```

Ví dụ: Gạch bỏ phần không thuộc miền

```latex
\LPSolveRegion{id=g, ineq={x + 2y <= 6, x - y <= 3, x >= 0}}
\begin{center}\LPDrawRegion{id=g, outside=hatch, line-labels=eq, labels=false}\end{center}
```

Ví dụ: Vạch dọc bờ và điểm thử

```latex
\LPSolveRegion{id=t, ineq={x + y >= 2, x - 2y < 2}, test-points={(3, 2), (0, 0)}}
\begin{center}\LPDrawRegion{id=t, outside=band, line-labels=true}\end{center}
```

Ví dụ: Các điểm nguyên

```latex
\LPSolveRegion{id=n, ineq={x > 0, y > 0, 2x + 3y < 12}}
Có $\LPPrint{from=n.lattice}$ điểm nguyên.
\begin{center}\LPDrawRegion{id=n, show=lattice}\end{center}
```

Ví dụ: Dựng từng bước

```latex
\LPSolveRegion{id=b, ineq={x >= 0, x + y <= 4, y >= 0}}
\begin{center}\LPDrawRegion{id=b, draw-step=2}\end{center}
```

### Objective: Giá trị lớn nhất, nhỏ nhất của biểu thức bậc nhất trên miền nghiệm

Lệnh: `\LPSolveObjective`, `\LPDrawObjective`.

Khai một trong các cách:

- `expr={3x + 5y}, region=r`: giá trị lớn nhất, nhỏ nhất trên miền đã khai
- `expr={3x + 5y - 1}`: một biểu thức bậc nhất chưa gắn với miền nào
- `expr={2x + 3y}, region={x >= 0, y >= 0, x + y <= 5}`: viết thẳng miền
- `expr={x + y}, region={x >= 0, y >= 0, 2x + 3y <= 7}, integer=true`: chỉ xét x, y nguyên

`goal` nhận: `max`, `min`, `both`.

Thêm vào lệnh vẽ:

- `view`: graph vẽ miền và đường mức, table lập bảng giá trị tại các đỉnh (một trong `graph`, `table`); ví dụ `view=table`
- `levels`: các đường mức: max, min, các số, hoặc none; không ghi thì vẽ max và min; ví dụ `levels={max, 6, 12}`
- `outside`: phần ngoài miền: none để trống, hatch gạch chéo, band vạch ngắn dọc bờ, fill tô màu (một trong `none`, `hatch`, `band`, `fill`); ví dụ `outside=hatch`
- `show`: Các phần vẽ thêm, thay cho phần mặc định của đối tượng; none thì không vẽ phần nào; ví dụ `show=gradient`
- `line-labels`: tên các đường: true ghi d1, d2, …; eq ghi phương trình; hoặc một danh sách tên; ví dụ `line-labels=true`
- `window`: khung hình: xmin, xmax, ymin, ymax; không ghi thì tự chọn; ví dụ `window={-1, 7, -1, 7}`

Kết quả: `coeffs` các hệ số của biểu thức, số hạng tự do ở cuối; `max-status` đạt được (attained), không bị chặn (unbounded), không đạt (unattained) hoặc miền rỗng (infeasible); `max-value` giá trị lớn nhất; `max-point` điểm đạt giá trị lớn nhất; `max-unique` điểm đạt giá trị lớn nhất có duy nhất không; `min-status` tình trạng của giá trị nhỏ nhất; `min-value` giá trị nhỏ nhất; `min-point` điểm đạt giá trị nhỏ nhất; `min-unique` điểm đạt giá trị nhỏ nhất có duy nhất không; `vertex-values` giá trị của biểu thức tại từng đỉnh; `steps` phép thay tọa độ từng đỉnh vào biểu thức.

Ví dụ: Kế hoạch sản xuất cho lãi lớn nhất

```latex
\LPSolveRegion{id=m, ineq={x >= 0, y >= 0, x <= 4, y <= 4, x + y <= 6}}
\LPSolveObjective{id=z, region=m, expr={3x + 5y}}
Lãi lớn nhất là $\LPPrint{from=z.max-value}$, đạt tại $\LPPrint{from=z.max-point}$.

\begin{center}\LPDrawObjective{id=z}\end{center}
```

Ví dụ: Bảng giá trị tại các đỉnh

```latex
\LPSolveObjective{id=t, expr={3x + 5y}, region={x >= 0, y >= 0, x + y <= 6, x <= 4}}
\begin{center}\LPDrawObjective{id=t, view=table}\end{center}
```

Ví dụ: Các đường mức và hướng tăng

```latex
\LPSolveObjective{id=l, expr={2x + 3y}, region={x >= 0, y >= 0, x + y <= 5}}
\begin{center}\LPDrawObjective{id=l, levels={max, 6, 12}, line-labels=true, show=gradient}\end{center}
```

Ví dụ: Chỉ xét số nguyên

```latex
\LPSolveObjective{id=i, expr={x + y}, region={x >= 0, y >= 0, 2x + 3y <= 7}, integer=true}
Giá trị nguyên lớn nhất: $\LPPrint{from=i.max-value}$ tại $\LPPrint{from=i.max-point}$.
```

Ví dụ: Miền nghiệm và giá trị nhỏ nhất, lớn nhất

```latex
\LPSolveRegion{id=r, ineq={x >= 0, y >= 0}}
\LPSolveObjective{id=z, region=r, expr={x + y}}
Miền nghiệm \LPPrint{from=r.status}. Giá trị nhỏ nhất: \LPPrint{from=z.min-status}. Giá trị lớn nhất: \LPPrint{from=z.max-status}.
```

### Reaction: Cân bằng phương trình phản ứng hóa học trung hòa điện

Lệnh: `\LPSolveReaction`. Không có lệnh vẽ.

Khai một trong các cách:

- `reaction={KMnO4 + HCl -> KCl + MnCl2 + H2O + Cl2}`: cân bằng phản ứng; viết công thức không hệ số

Kết quả: `status` cân bằng được (balanced), không cân bằng được (none) hoặc nhiều cách (ambiguous); `reactants` số chất tham gia; `products` số chất sản phẩm; `species` các chất, theo thứ tự đã viết; `coefficients` hệ số của từng chất; `equation` phương trình đã cân bằng, in được ngay bằng lệnh Print.

Ví dụ: Cân bằng phản ứng thuốc tím với axit clohiđric

```latex
\LPSolveReaction{id=k,
  reaction={KMnO4 + HCl -> KCl + MnCl2 + H2O + Cl2}}
\[ \LPPrint{from=k.equation} \]
Các hệ số: $\LPPrint{from=k.coefficients}$.
```

Ví dụ: Phản ứng có cân bằng được không

```latex
\LPSolveReaction{id=k, reaction={Fe + O2 -> Fe3O4}}
Phản ứng \LPPrint{from=k.status}.
```
