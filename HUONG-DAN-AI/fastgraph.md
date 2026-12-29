# fastgraph: Đồ thị, đường đi ngắn nhất, cây khung và đồ thị lưới

Tệp này đủ để dùng gói `fastgraph`. Không cần đọc tệp nào khác trong kho.

**Người dùng:** đưa tệp này cho một AI kèm câu: *"Đọc tệp hướng dẫn này rồi viết mã LaTeX cho bài sau, chỉ trả về mã: …"*. Tự viết tay thì chép một mẫu bên dưới rồi sửa số.

**AI:** chỉ dùng lệnh, khóa và trường có trong tệp này, không tự đặt thêm. Đừng tự tính hay tự viết TikZ khi gói làm được: khai đề bài bằng `Solve`, in số bằng `Print`, vẽ bằng `Draw`. Trả về một tài liệu biên dịch được ngay. Việc gói không có thì nói thẳng là không có.

## 1. Khung tài liệu

```latex
\documentclass{article}
\usepackage{amsmath,fontspec}
\usepackage[draw]{fastgraph}
\begin{document}
% mã của bài đặt ở đây
\end{document}
```

Biên dịch bằng `lualatex`. Tệp `.sty` lấy ở https://ducquanghuy51-art.github.io/TeX-Packages-v3/tai-ve/tex-compute.zip, giải nén cạnh tài liệu.

## 2. Ba bước

| Bước | Viết | Ghi nhớ |
| :-- | :-- | :-- |
| Giải | `\GraphSolve<Đối tượng>{id=TÊN, khóa=giá trị, ...}` | không in gì ra trang; `id` tự đặt, mỗi đối tượng một tên |
| In số | `$\GraphPrint{from=TÊN.trường}$` | thêm `decimals=2` để làm tròn |
| Vẽ | `\GraphDraw<Đối tượng>{id=TÊN}` | mỗi lệnh ra một hình |

- Giá trị có dấu phẩy, dấu `=` hoặc ngoặc vuông phải bọc ngoặc nhọn: `khóa={...}`.
- Kết quả có căn, số pi hay góc lẻ: luôn ghi `decimals` và dùng dấu `\approx`.
- Trường là chữ hoặc đúng/sai (`true`, `false`) thì lấy bằng `\GraphVal{TÊN.trường}`, đặt ngoài công thức.
- Đặt chung cho cả tài liệu: `\GraphSetup{decimals=2}`. Đổi màu hình: `\TCTheme{name=sgk-vietnam}`; in đen trắng: `\TCTheme{mode=bw}`.

## 3. Chọn đối tượng

- **Graph**: Đồ thị gồm đỉnh và cạnh: bậc, số thành phần liên thông, thứ tự duyệt, và hình vẽ tự xếp chỗ các đỉnh.
- **Path**: Đường đi ngắn nhất giữa hai đỉnh, kèm luồng cực đại; đường tìm được tô nổi trên hình.
- **Tree**: Cây khung nhỏ nhất, chu trình Euler, Hamilton và số màu của đồ thị.
- **Lattice**: Đa giác có đỉnh nguyên: diện tích, điểm nguyên bên trong và trên biên (định lý Pick), đa thức Ehrhart.
- **Hull**: Bao lồi của một tập điểm, kèm chu vi, diện tích, hai điểm xa nhất, bề rộng và đường tròn nhỏ nhất chứa mọi điểm.
- **Tiling**: Lát bảng ô vuông bằng một loại quân: tìm một cách lát, hoặc chỉ ra vì sao không lát được.
- **Farey**: Dãy Farey, các tầng đầu của cây Stern–Brocot, và số tiền lớn nhất không trả được bằng hai hay nhiều loại đồng xu.

## 4. Từng đối tượng

### Graph: Đồ thị có hướng/vô hướng, phân tích bậc, liên thông và duyệt BFS/DFS

Lệnh: `\GraphSolveGraph`, `\GraphDrawGraph`.

- `vertices`: Danh sách đỉnh của đồ thị; ví dụ `vertices={A, B, C, D, E, F}`
- `edges`: danh sách cạnh, viết A-B:trọng số; ví dụ `edges={A-B:4, B-C:2, C-D:5, D-E:1, E-F:3, A-C:7, B-D:8, D-F:6}`
- `directed`: Đồ thị có hướng hay vô hướng; ví dụ `directed=true`

Kết quả: `num-v` số đỉnh; `num-e` số cạnh; `degrees` bậc của từng đỉnh; `components` số thành phần liên thông; `is-connected` đồ thị có liên thông không; `order` thứ tự duyệt theo chiều rộng từ đỉnh đầu.

Ví dụ: Vẽ đồ thị có trọng số

```latex
\GraphSolveGraph{id=g, vertices={A, B, C, D, E, F},
  edges={A-B:4, B-C:2, C-D:5, D-E:1,
         E-F:3, A-C:7, B-D:8, D-F:6}}
Đồ thị có $\GraphPrint{from=g.num-v}$ đỉnh, $\GraphPrint{from=g.num-e}$ cạnh.

\begin{center}\GraphDrawGraph{id=g}\end{center}
```

### Path: Đường đi ngắn nhất, luồng cực đại và cặp ghép

Lệnh: `\GraphSolvePath`, `\GraphDrawPath`.

- `graph` **bắt buộc**: danh sách cạnh, viết A-B:độ dài; ví dụ `graph={A-B:10, A-C:2, C-D:2, D-B:2, B-E:1}`
- `source`: Đỉnh xuất phát; ví dụ `source=A`
- `target-node`: Đỉnh đích; ví dụ `target-node=E`

Kết quả: `distance` độ dài đường đi ngắn nhất; -1 khi không có đường; `path` các đỉnh trên đường đi ngắn nhất; `max-flow` luồng cực đại giữa hai đỉnh, xem trọng số là sức chứa; `matching-size` số cạnh của cặp ghép lớn nhất.

Ví dụ: Đường đi ngắn nhất từ A đến E

```latex
\GraphSolvePath{id=p,
  graph={A-B:10, A-C:2, C-D:2, D-B:2, B-E:1},
  source=A, target-node=E}
Đường đi \GraphPrint{from=p.path}, tổng độ dài $\GraphPrint{from=p.distance}$.

\begin{center}\GraphDrawPath{id=p}\end{center}
```

### Tree: Cây khung nhỏ nhất, Euler/Hamilton và tô màu

Lệnh: `\GraphSolveTree`, `\GraphDrawTree`.

- `graph`: danh sách cạnh, viết A-B:chi phí; ví dụ `graph={A-B:4, B-C:2, C-D:5, D-E:1, A-C:7, B-D:3, C-E:6}`

Kết quả: `weight` tổng trọng số của cây khung nhỏ nhất; `edges` các cạnh của cây khung; `has-euler` có đường đi qua mỗi cạnh đúng một lần không; `has-hamilton` có chu trình qua mỗi đỉnh đúng một lần không; `cycle` một chu trình Hamilton, nếu có; `chromatic` số màu ít nhất để tô các đỉnh; `colors` màu của từng đỉnh.

Ví dụ: Nối 5 điểm với chi phí ít nhất

```latex
\GraphSolveTree{id=t,
  graph={A-B:4, B-C:2, C-D:5, D-E:1,
         A-C:7, B-D:3, C-E:6}}
Chi phí nhỏ nhất: $\GraphPrint{from=t.weight}$.

\begin{center}\GraphDrawTree{id=t}\end{center}
```

### Lattice: Đa giác trên lưới nguyên: định lý Pick, đa thức Ehrhart, định lý Minkowski

Lệnh: `\GraphSolveLattice`, `\GraphDrawLattice`.

- `points` **bắt buộc**: các đỉnh có tọa độ nguyên, theo thứ tự nối; ví dụ `points={(0,0), (5,0), (5,4), (2,2), (0,4)}`

Kết quả: `area` diện tích đa giác; `interior` số điểm nguyên nằm trong; `boundary` số điểm nguyên trên biên; `interior-points` các điểm nguyên nằm trong; undefined khi đa giác quá lớn; `boundary-points` các điểm nguyên trên biên; undefined khi có quá 200 điểm; `ehrhart` đa thức Ehrhart: số điểm nguyên của đa giác phóng to t lần; `minkowski` đa giác có thỏa giả thiết của định lý Minkowski không: lồi, đối xứng qua gốc tọa độ, diện tích lớn hơn 4; `minkowski-point` một điểm nguyên khác gốc tọa độ nằm trong, khi thỏa định lý Minkowski.

Ví dụ: Định lý Pick

```latex
\GraphSolveLattice{id=l, points={(0,0), (5,0), (5,4), (2,2), (0,4)}}
Có $I = \GraphPrint{from=l.interior}$ điểm trong, $B = \GraphPrint{from=l.boundary}$ điểm trên biên, nên
$S = I + \frac{B}{2} - 1 = \GraphPrint{from=l.area}$.

\begin{center}\GraphDrawLattice{id=l}\end{center}
```

### Hull: Bao lồi của tập điểm, đường kính, bề rộng và đường tròn nhỏ nhất chứa các điểm

Lệnh: `\GraphSolveHull`, `\GraphDrawHull`.

- `points` **bắt buộc**: các điểm có tọa độ hữu tỉ, thứ tự tùy ý; ví dụ `points={(0,0), (5,1), (6,4), (3,2), (2,5), (4,3), (1,2)}`
- `method`: Phương pháp giải (theo đối tượng) (một trong `monotone-chain`, `graham`, `jarvis`); ví dụ `method=auto`
- `show`: phần vẽ thêm: diameter là đường kính, circle là đường tròn nhỏ nhất; ví dụ `show={diameter, circle}`

Kết quả: `vertices`, `area`, `perimeter`, `diameter`, `width`, `enclosing-circle`, `diameter-pair`, `antipodal-pairs`, `jung-bound`, `reuleaux-area`, `reuleaux-perimeter`, `lune`, `steps`.

Ví dụ: Hai điểm xa nhất và đường tròn nhỏ nhất

```latex
\GraphSolveHull{id=h, points={(0,0), (5,1), (6,4), (3,2), (2,5), (4,3), (1,2)}}
Diện tích $\GraphPrint{from=h.area}$, đường kính $\GraphPrint{from=h.diameter}$.

\begin{center}\GraphDrawHull{id=h, show={diameter, circle}}\end{center}
```

### Tiling: Lát bảng ô vuông bằng một loại quân, bất biến tô màu và căn của đơn vị

Lệnh: `\GraphSolveTiling`, `\GraphDrawTiling`.

- `rows` **bắt buộc**: Số hàng của bảng, từ 1 đến 12; ví dụ `rows=8`
- `cols` **bắt buộc**: Số cột của bảng, từ 1 đến 12; ví dụ `cols=8`
- `tile` **bắt buộc**: Hình của quân lát: 1x2, 1x3, 2x3… hoặc L3, L4, S4, T4; ví dụ `tile=1x2`
- `holes`: Các ô bỏ đi, mỗi ô ghi (hàng, cột); hàng đếm từ trên xuống; ví dụ `holes={(1,1), (8,8)}`
- `method`: bất biến được dùng; auto thử hết, none chỉ tìm cách lát (một trong `auto`, `chessboard`, `complex-roots`, `none`); ví dụ `method=auto`
- `view`: placement vẽ cách lát, chessboard tô bàn cờ, diagonal ghi số lớp đường chéo, complex-roots ghi lũy thừa căn của đơn vị (một trong `placement`, `chessboard`, `diagonal`, `complex-roots`); ví dụ `view=chessboard`

Kết quả: `exists` bảng có lát được không; undefined khi phải dừng sau 3000 bước; `placement` một cách lát, mỗi quân là dãy ô (hàng, cột); `invariant` lý do không lát được: area (số ô), chessboard, complex-roots; none khi không có bất biến nào cản; `cells` số ô phải lát; `black` số ô đen, ô góc trên bên trái là đen; `white` số ô trắng; `invariant-sum` tổng w^(hàng + cột) trên các ô, w là căn bậc k của đơn vị, k là cạnh dài của quân; khác 0 thì không lát được; `reason` hệ thức chứng tỏ không lát được; search khi đã thử hết mọi cách.

Ví dụ: Bàn cờ bỏ hai góc

```latex
\GraphSolveTiling{id=b, rows=8, cols=8, tile=1x2, holes={(1,1), (8,8)}}
Còn $\GraphPrint{from=b.black}$ ô đen và $\GraphPrint{from=b.white}$ ô trắng, mà mỗi quân đô-mi-nô phủ đúng một ô đen và một ô trắng, nên không lát được.

\begin{center}\GraphDrawTiling{id=b, view=chessboard}\end{center}
```

Ví dụ: Lát bằng quân chữ L

```latex
\GraphSolveTiling{id=c, rows=8, cols=8, tile=L3, holes={(3,6)}}
\begin{center}\GraphDrawTiling{id=c}\end{center}
```

### Farey: Dãy Farey, cây Stern–Brocot và bài toán đồng xu Frobenius

Lệnh: `\GraphSolveFarey`. Không có lệnh vẽ.

- `order`: Cấp của đạo hàm, bậc của đa thức Taylor, hoặc cấp của dãy Farey; ví dụ `order=5`
- `depth`: Số tầng của cây Stern–Brocot, từ 1 đến 6; ví dụ `depth=3`
- `coins`: Các loại đồng xu của bài toán Frobenius, số nguyên dương; ví dụ `coins={6, 9, 20}`

Kết quả: `terms` các phân số tối giản từ 0 đến 1 có mẫu không quá order; `count` số phân số trong dãy; `tree` các tầng đầu của cây Stern–Brocot, cách nhau bởi dấu chấm phẩy; `frobenius` số tiền lớn nhất không trả được bằng các đồng xu; undefined khi các đồng xu có ước chung lớn hơn 1 hoặc có đồng 1; `representable-count` số số tiền từ 0 đến số Frobenius trả được.

Ví dụ: Các phân số có mẫu không quá 5

```latex
\GraphSolveFarey{id=f, order=5}
Dãy $F_5$ có $\GraphPrint{from=f.count}$ phân số: $\GraphPrint{from=f.terms}$.
```

Ví dụ: Bài toán đồng xu

```latex
\GraphSolveFarey{id=c, coins={6, 9, 20}}
Số tiền lớn nhất không trả được là $\GraphPrint{from=c.frobenius}$.
```
