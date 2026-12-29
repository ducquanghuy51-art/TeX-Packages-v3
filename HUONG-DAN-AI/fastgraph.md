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

- **Graph**: Đồ thị nhập theo bảy cách: danh sách cạnh, ma trận, họ quen thuộc, mã Prüfer, tập điểm, biến đổi đồ thị khác, dãy bậc. Tính bậc, liên thông, ma trận, phổ, tính phẳng.
- **Path**: Đường đi ngắn nhất giữa hai đỉnh, duyệt theo chiều rộng và chiều sâu; đường tìm được tô nổi trên hình, hoặc lập bảng từng bước.
- **Tree**: Cây khung nhỏ nhất hoặc lớn nhất, theo Kruskal hoặc Prim, kèm từng bước lấy cạnh.
- **Lattice**: Đa giác có đỉnh nguyên: diện tích, điểm nguyên bên trong và trên biên (định lý Pick), đa thức Ehrhart.
- **Hull**: Bao lồi của một tập điểm, kèm chu vi, diện tích, hai điểm xa nhất, bề rộng và đường tròn nhỏ nhất chứa mọi điểm.
- **Tiling**: Lát bảng ô vuông bằng một loại quân: tìm một cách lát, hoặc chỉ ra vì sao không lát được.
- **Farey**: Dãy Farey, các tầng đầu của cây Stern–Brocot, và số tiền lớn nhất không trả được bằng hai hay nhiều loại đồng xu.

## 4. Từng đối tượng

### Graph: Đồ thị: bảy cách nhập, ma trận, liên thông, phổ, tính phẳng

Lệnh: `\GraphSolveGraph`, `\GraphDrawGraph`.

- `edges`: danh sách cạnh, viết A-B hoặc A-B:trọng số; với op thì là các cạnh cần xử lý; ví dụ `edges={A-B:4, B-C:2, C-D:5, D-E:1, E-F:3, A-C:7, B-D:8, D-F:6}`
- `matrix`: ma trận kề hoặc ma trận trọng số; phẩy giữa các cột, chấm phẩy giữa các hàng, 0 là không có cạnh; ví dụ `matrix={0, 3, 1, 0; 3, 0, 2, 5; 1, 2, 0, 4; 0, 5, 4, 0}`
- `family`: đồ thị có tên quen thuộc, cỡ lấy ở n, k, sizes (một trong `complete`, `bipartite`, `cycle`, `path`, `wheel`, `star`, `grid`, `regular`, `turan`, `petersen`, `windmill`, `tournament`); ví dụ `family=petersen`
- `prufer`: mã Prüfer; cây có số đỉnh bằng số mục cộng 2; ví dụ `prufer={4, 4, 4, 5}`
- `points`: các điểm (x, y); join cho biết hai điểm nào được nối; ví dụ `points={(0,0), (2,0), (3,2), (1,3), (-1,2)}`
- `graph`: đồ thị ban đầu: tên đồ thị đã giải hoặc danh sách cạnh; ví dụ `graph=A-B:2, B-C:3`
- `degree-sequence`: dãy bậc; kiểm có đồ thị đơn nào như vậy không và dựng một đồ thị; ví dụ `degree-sequence={3, 3, 2, 2, 2}`
- `vertices`: tên và thứ tự các đỉnh; với op=subgraph, remove thì là các đỉnh cần giữ, cần bỏ; ví dụ `vertices={A, B, C, D, E, F}`
- `directed`: cạnh có hướng; ví dụ `directed=true`
- `multiple`: cho phép nhiều cạnh nối cùng hai đỉnh; ví dụ `multiple=true`
- `n`: cỡ của họ đồ thị: số đỉnh, số cánh; ví dụ `n=7`
- `k`: bậc của đồ thị đều, số nhóm của đồ thị Turán; ví dụ `k=3`
- `sizes`: cỡ từng nhóm đỉnh, hoặc số hàng và số cột của lưới; ví dụ `sizes={3, 4}`
- `join`: within-distance nối khi khoảng cách không quá threshold, unit-distance khi bằng threshold, diameter khi xa nhau nhất, hull nối biên bao lồi, triangulation chia thành tam giác (một trong `within-distance`, `unit-distance`, `diameter`, `hull`, `triangulation`); ví dụ `join=within-distance`
- `threshold`: khoảng cách dùng cho join; ví dụ `threshold=3`
- `op`: phép biến đổi đồ thị ban đầu (một trong `complement`, `line-graph`, `subgraph`, `remove`, `contract`, `subdivide`, `closure`, `dual`); ví dụ `op=add`
- `max-power`: tính các lũy thừa ma trận kề tới số mũ này, là số đường đi có độ dài ấy; ví dụ `max-power=3`
- `layout`: cách xếp đỉnh; không ghi thì tự chọn (một trong `circle`, `grid`, `tree`, `spring`, `bipartite`, `planar`, `polygon`, `line`); ví dụ `layout=polygon`
- `positions`: tự đặt chỗ từng đỉnh, theo thứ tự các đỉnh; ví dụ `positions={(0,0), (2,0), (2,2), (1,3), (0,2)}`
- `root`: đỉnh gốc, dùng với layout=tree; ví dụ `root=4`
- `orientation`: hướng từ gốc ra lá, dùng với layout=tree (một trong `down`, `right`, `up`, `left`); ví dụ `orientation=right`

Kết quả: `num-v`, `num-e`, `degrees`, `vertices`, `edges`, `components`, `is-connected`, `is-tree`, `has-cycle`, `is-bipartite`, `odd-cycle`, `odd-vertices`, `bridges`, `articulation-points`, `is-strongly-connected`, `strong-components`, `vertex-connectivity`, `edge-connectivity`, `diameter`, `radius`, `centers`, `adjacency`, `incidence`, `laplacian`, `weight-matrix`, `distance-matrix`, `walks`, `spectrum`, `spanning-trees`, `prufer`, `triangles`, `is-friendship`, `is-planar`, `faces`, `kuratowski`, `is-graphical`.

Ví dụ: Vẽ đồ thị có trọng số

```latex
\GraphSolveGraph{id=g, vertices={A, B, C, D, E, F},
  edges={A-B:4, B-C:2, C-D:5, D-E:1,
         E-F:3, A-C:7, B-D:8, D-F:6}}
Đồ thị có $\GraphPrint{from=g.num-v}$ đỉnh, $\GraphPrint{from=g.num-e}$ cạnh.

\begin{center}\GraphDrawGraph{id=g}\end{center}
```

Ví dụ: Đồ thị có hướng và ma trận kề

```latex
\GraphSolveGraph{id=h, edges={A-B, B-A, B-C, C-D, D-B}, directed=true}
Thành phần liên thông mạnh: \GraphPrint{from=h.strong-components}.
\begin{center}\GraphDrawGraph{id=h}\end{center}
```

Ví dụ: Nhập bằng ma trận

```latex
\GraphSolveGraph{id=m, matrix={0, 3, 1, 0; 3, 0, 2, 5; 1, 2, 0, 4; 0, 5, 4, 0},
  vertices={A, B, C, D}}
Các cạnh: \GraphPrint{from=m.edges}.
\begin{center}\GraphDrawGraph{id=m, layout=polygon}\end{center}
```

Ví dụ: Đồ thị Petersen

```latex
\GraphSolveGraph{id=p, family=petersen}
\begin{center}\GraphDrawGraph{id=p}\end{center}
```

Ví dụ: Lưới 3 hàng 4 cột

```latex
\GraphSolveGraph{id=l, family=grid, sizes={3, 4}}
Số cây khung: $\GraphPrint{from=l.spanning-trees}$.
\begin{center}\GraphDrawGraph{id=l}\end{center}
```

Ví dụ: Đồ thị Turán

```latex
\GraphSolveGraph{id=u, family=turan, n=7, k=3}
Có $\GraphPrint{from=u.num-e}$ cạnh, nhiều nhất khi không chứa $K_4$.
\begin{center}\GraphDrawGraph{id=u}\end{center}
```

Ví dụ: Cây từ mã Prüfer

```latex
\GraphSolveGraph{id=t, prufer={4, 4, 4, 5}}
\begin{center}\GraphDrawGraph{id=t, root=4}\end{center}
```

Ví dụ: Cây nằm ngang

```latex
\GraphSolveGraph{id=v, edges={O-A, O-B, A-C, A-D, B-E, B-F}}
\begin{center}\GraphDrawGraph{id=v, layout=tree, root=O, orientation=right}\end{center}
```

Ví dụ: Vẽ đồ thị phẳng không có cạnh cắt nhau

```latex
\GraphSolveGraph{id=f, edges={A-B, B-C, C-D, D-A, A-C, E-A, E-B, E-C, E-D}}
\begin{center}\GraphDrawGraph{id=f, layout=planar}\end{center}
```

Ví dụ: Nối các điểm ở gần nhau

```latex
\GraphSolveGraph{id=d, points={(0,0), (2,0), (3,2), (1,3), (-1,2)},
  join=within-distance, threshold=3}
Có $\GraphPrint{from=d.num-e}$ cặp điểm cách nhau không quá 3.
\begin{center}\GraphDrawGraph{id=d}\end{center}
```

Ví dụ: Đồ thị bù

```latex
\GraphSolveGraph{id=a, edges={A-B, B-C, C-D, D-E}}
\GraphSolveGraph{id=b, graph=a, op=complement}
\begin{center}\GraphDrawGraph{id=b}\end{center}
```

Ví dụ: Dãy bậc có vẽ được không

```latex
\GraphSolveGraph{id=s, degree-sequence={3, 3, 2, 2, 2}}
\begin{center}\GraphDrawGraph{id=s}\end{center}
```

Ví dụ: Tự đặt chỗ các đỉnh

```latex
\GraphSolveGraph{id=o, edges={A-B, B-C, C-D, D-E, E-A, B-E}, multiple=true}
\begin{center}
\GraphDrawGraph{id=o, positions={(0,0), (2,0), (2,2), (1,3), (0,2)}}
\end{center}
```

Ví dụ: Đếm đường đi có độ dài 3

```latex
\GraphSolveGraph{id=w, edges={A-B, B-C, C-A, C-D}, max-power=3}
Các lũy thừa của ma trận kề: \GraphPrint{from=w.walks}.
```

### Path: Đường đi ngắn nhất và duyệt theo chiều rộng, chiều sâu

Lệnh: `\GraphSolvePath`, `\GraphDrawPath`.

- `graph` **bắt buộc**: tên đồ thị đã giải hoặc danh sách cạnh A-B:độ dài; ví dụ `graph=g`
- `source`: đỉnh xuất phát; không ghi thì là đỉnh đầu; ví dụ `source=A`
- `target`: đỉnh đích; không ghi thì là đỉnh cuối; ví dụ `target=E`
- `method`: dijkstra, floyd-warshall (cho phép trọng số âm), bfs duyệt theo chiều rộng, dfs theo chiều sâu; auto tự chọn (một trong `auto`, `dijkstra`, `floyd-warshall`, `bfs`, `dfs`); ví dụ `method=dijkstra`
- `view`: graph vẽ đồ thị và tô đường đi, table lập bảng từng bước (một trong `graph`, `table`); ví dụ `view=table`
- `layout`: cách xếp đỉnh; không ghi thì tự chọn (một trong `circle`, `grid`, `tree`, `spring`, `bipartite`, `planar`, `polygon`, `line`); ví dụ `layout=line`
- `positions`: tự đặt chỗ từng đỉnh, theo thứ tự các đỉnh; ví dụ `positions={(0,0), (2,0), (1,1)}`
- `root`: đỉnh gốc, dùng với layout=tree; ví dụ `root=A`
- `orientation`: hướng từ gốc ra lá, dùng với layout=tree (một trong `down`, `right`, `up`, `left`); ví dụ `orientation=right`

Kết quả: `distance` độ dài đường đi ngắn nhất; infinity khi không có đường; `path` các đỉnh trên đường đi; `distances` khoảng cách từ đỉnh xuất phát tới từng đỉnh; `order` thứ tự các đỉnh được chốt hoặc được thăm; `parents` đỉnh đứng ngay trước mỗi đỉnh trên đường đi; `steps` các bước của thuật toán; `has-negative-cycle` có chu trình tổng trọng số âm không; có thì không có đường ngắn nhất; `diameter` khoảng cách lớn nhất giữa hai đỉnh; `radius` bán kính: độ lệch tâm nhỏ nhất; `centers` các tâm: đỉnh có độ lệch tâm nhỏ nhất.

Ví dụ: Đường đi ngắn nhất từ A đến E

```latex
\GraphSolveGraph{id=g, edges={A-B:10, A-C:2, C-D:2, D-B:2, B-E:1}}
\GraphSolvePath{id=p, graph=g, source=A, target=E}
Đường đi \GraphPrint{from=p.path}, tổng độ dài $\GraphPrint{from=p.distance}$.

\begin{center}\GraphDrawPath{id=p}\end{center}
```

Ví dụ: Bảng các bước của Dijkstra

```latex
\GraphSolvePath{id=q,
  graph={A-B:4, A-C:1, C-B:2, B-D:5, C-D:8}, method=dijkstra}
\begin{center}\GraphDrawPath{id=q, view=table}\end{center}
```

Ví dụ: Trọng số âm

```latex
\GraphSolveGraph{id=n, edges={A-B:3, B-C:-2, C-D:1, A-D:4}, directed=true}
\GraphSolvePath{id=r, graph=n, method=floyd-warshall}
\begin{center}\GraphDrawPath{id=r, layout=line}\end{center}
```

Ví dụ: Duyệt theo chiều rộng

```latex
\GraphSolvePath{id=b, graph={A-B, A-C, B-D, B-E, C-F}, method=bfs, target=E}
Thứ tự thăm: \GraphPrint{from=b.order}.
\begin{center}\GraphDrawPath{id=b, layout=tree, root=A}\end{center}
```

### Tree: Cây khung nhỏ nhất, lớn nhất: Kruskal và Prim

Lệnh: `\GraphSolveTree`, `\GraphDrawTree`.

- `graph` **bắt buộc**: tên đồ thị đã giải hoặc danh sách cạnh A-B:chi phí; ví dụ `graph=g`
- `source`: đỉnh bắt đầu của prim; ví dụ `source=C`
- `method`: kruskal lấy dần cạnh nhẹ nhất không tạo chu trình, prim lan dần từ một đỉnh (một trong `kruskal`, `prim`); ví dụ `method=prim`
- `goal`: min tìm cây nhỏ nhất, max tìm cây lớn nhất (một trong `min`, `max`); ví dụ `goal=max`
- `layout`: cách xếp đỉnh; không ghi thì tự chọn (một trong `circle`, `grid`, `tree`, `spring`, `bipartite`, `planar`, `polygon`, `line`); ví dụ `layout=spring`
- `positions`: tự đặt chỗ từng đỉnh, theo thứ tự các đỉnh; ví dụ `positions={(0,0), (2,0), (1,1)}`
- `root`: đỉnh gốc, dùng với layout=tree; ví dụ `root=A`
- `orientation`: hướng từ gốc ra lá, dùng với layout=tree (một trong `down`, `right`, `up`, `left`); ví dụ `orientation=right`

Kết quả: `weight` tổng trọng số của cây khung; `edges` các cạnh của cây khung, theo thứ tự lấy; `components` số thành phần liên thông; lớn hơn 1 thì được một rừng khung; `steps` các bước: take là lấy cạnh, skip là bỏ vì tạo chu trình.

Ví dụ: Nối 5 điểm với chi phí ít nhất

```latex
\GraphSolveGraph{id=g, edges={A-B:4, B-C:2, C-D:5, D-E:1,
         A-C:7, B-D:3, C-E:6}}
\GraphSolveTree{id=t, graph=g}
Chi phí nhỏ nhất: $\GraphPrint{from=t.weight}$.

\begin{center}\GraphDrawTree{id=t}\end{center}
```

Ví dụ: Thuật toán Prim, cây lớn nhất

```latex
\GraphSolveTree{id=u, method=prim, source=C, goal=max,
  graph={A-B:4, B-C:2, C-D:5, D-E:1, A-C:7, B-D:3, C-E:6}}
Các bước: \GraphPrint{from=u.steps}.
\begin{center}\GraphDrawTree{id=u, layout=spring}\end{center}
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
