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
- Kết quả giữ dạng đúng: phân số, căn, số pi. Muốn số thập phân thì ghi `decimals=2` và dùng dấu `\approx`.
- Khóa cần một đối tượng khác thì nhận tên đã khai (`id`) hoặc giá trị viết thẳng. Dùng lại từ hai lần trở lên thì khai trước rồi gọi tên.
- Trường đúng/sai: `$\GraphPrint{from=TÊN.trường}$` in ra "đúng" hoặc "sai". Muốn tự chọn chữ: `\TCIf{TÊN.trường}{chữ khi đúng}{chữ khi sai}`.
- Trường là từ tiếng Anh (`none`, `increasing`, `unique`...): `\GraphPrint{from=TÊN.trường}` in ra tiếng Việt (vô nghiệm, đồng biến, nghiệm duy nhất...). `\GraphVal{TÊN.trường}` cho từ gốc, dùng để so sánh.
- Trường là chữ thì lấy bằng `\GraphVal{TÊN.trường}`, đặt ngoài công thức.
- Đặt chung cho cả tài liệu: `\GraphSetup{decimals=2}`. Đổi màu hình: `\TCTheme{name=sgk-vietnam}`; in đen trắng: `\TCTheme{mode=bw}`.

## 3. Chọn đối tượng

- **Graph**: Đồ thị nhập theo bảy cách: danh sách cạnh, ma trận, họ quen thuộc, mã Prüfer, tập điểm, biến đổi đồ thị khác, dãy bậc. Tính bậc, liên thông, ma trận, phổ, tính phẳng.
- **Path**: Đường đi ngắn nhất giữa hai đỉnh, duyệt theo chiều rộng và chiều sâu; đường tìm được tô nổi trên hình, hoặc lập bảng từng bước.
- **Tree**: Cây khung nhỏ nhất hoặc lớn nhất, theo Kruskal hoặc Prim, kèm từng bước lấy cạnh.
- **Circuit**: Đường và chu trình Euler, chu trình Hamilton ngắn nhất, bài toán người đưa thư.
- **Flow**: Luồng cực đại và lát cắt nhỏ nhất trong mạng; số đường đi không chung cạnh, không chung đỉnh.
- **Matching**: Cặp ghép lớn nhất, phủ đỉnh nhỏ nhất, nhóm vi phạm điều kiện Hall.
- **Coloring**: Tô màu đỉnh, tô màu cạnh, tô đồ thị phẳng không quá năm màu, kiểm tra bài toán Ramsey.
- **Extremal**: Nhóm đầy đủ lớn nhất, tập độc lập lớn nhất, lát cắt lớn nhất, đồ thị con cấm và các chặn số cạnh.
- **Tournament**: Giải đấu vòng tròn: điểm số, đội vua, bộ ba thắng vòng quanh, đường đi và vòng qua mọi đội.
- **Lattice**: Đa giác có đỉnh nguyên: diện tích, điểm nguyên bên trong và trên biên (định lý Pick), đa thức Ehrhart.
- **Hull**: Bao lồi của một tập điểm, kèm chu vi, diện tích, hai điểm xa nhất, bề rộng và đường tròn nhỏ nhất chứa mọi điểm.
- **Tiling**: Lát bảng ô vuông bằng một loại quân: tìm một cách lát, hoặc chỉ ra vì sao không lát được.
- **Farey**: Dãy Farey, các tầng đầu của cây Stern–Brocot, và số tiền lớn nhất không trả được bằng hai hay nhiều loại đồng xu.

## 4. Từng đối tượng

### Graph: Đồ thị: bảy cách nhập, ma trận, liên thông, phổ, tính phẳng

Lệnh: `\GraphSolveGraph`, `\GraphDrawGraph`.

Khai một trong các cách:

- `edges={A-B:4, A-C:1, C-B:2, B-D:5}`: mỗi cạnh là A-B, có trọng số thì A-B:4
- `edges={A-B, B-C, C-A}, directed=true, vertices={A, B, C, D}`: có hướng từ trái sang phải; vertices thêm đỉnh cô lập
- `edges={A-B, A-B, B-C}, multiple=true`: cho phép cạnh lặp
- `matrix={0, 1, 1; 1, 0, 1; 1, 1, 0}`: ma trận kề
- `family=complete, n=5`: họ có sẵn: complete, cycle, path, star, wheel... với n đỉnh
- `family=bipartite, sizes={3, 3}`: hai phía đầy đủ; family=grid, sizes={2, 3} là lưới
- `family=regular, n=6, k=3`: đều bậc 3
- `prufer={4, 4, 5}`: cây từ mã Prüfer
- `points={(0,0), (4,0), (5,3), (1,1), (0,3)}, join=triangulation`: nối các điểm trong mặt phẳng
- `points={(0,0), (1,0), (1,1), (3,1)}, join=within-distance, threshold=2`: nối các điểm cách nhau không quá 2
- `graph=g, op=complement`: đồ thị mới từ g: complement, line-graph, dual, closure, subdivide
- `graph=g, op=remove, edges={A-C}`: bỏ cạnh hoặc bỏ đỉnh (vertices={A}); subgraph, contract viết tương tự
- `degree-sequence={2, 2, 2, 1, 1}`: dựng đồ thị có dãy bậc cho trước

`family` nhận: `complete`, `bipartite`, `cycle`, `path`, `wheel`, `star`, `grid`, `regular`, `turan`, `petersen`, `windmill`, `tournament`.

`join` nhận: `within-distance`, `unit-distance`, `diameter`, `hull`, `triangulation`.

`op` nhận: `complement`, `line-graph`, `subgraph`, `remove`, `contract`, `subdivide`, `closure`, `dual`.

Thêm vào lệnh vẽ:

- `layout`: cách xếp đỉnh; không ghi thì tự chọn (một trong `circle`, `grid`, `tree`, `spring`, `bipartite`, `planar`, `polygon`, `line`); ví dụ `layout=polygon`
- `positions`: tự đặt chỗ từng đỉnh, theo thứ tự các đỉnh; ví dụ `positions={(0,0), (2,0), (2,2), (1,3), (0,2)}`
- `root`: đỉnh gốc, dùng với layout=tree; ví dụ `root=4`
- `orientation`: hướng từ gốc ra lá, dùng với layout=tree (một trong `down`, `right`, `up`, `left`); ví dụ `orientation=right`
- `colors-from`: tên phép tô màu đã giải, dùng để tô đồ thị khi vẽ; ví dụ `colors-from=c`

Kết quả: `num-v` số đỉnh; `num-e` số cạnh; `degrees` bậc của từng đỉnh; `vertices` các đỉnh; `edges` các cạnh, kèm trọng số nếu có; `components` số thành phần liên thông; `is-connected` đồ thị có liên thông không; `is-tree` đồ thị có là cây không; `has-cycle` đồ thị có chu trình không; `is-bipartite` đồ thị có hai phía không; `odd-cycle` một chu trình lẻ, khi đồ thị không hai phía; `odd-vertices` các đỉnh bậc lẻ; `bridges` các cầu: cạnh mà bỏ đi thì tăng số thành phần; `articulation-points` các đỉnh khớp: đỉnh mà bỏ đi thì tăng số thành phần; `is-strongly-connected` đồ thị có hướng có liên thông mạnh không; `strong-components` các thành phần liên thông mạnh; `vertex-connectivity` số đỉnh ít nhất phải bỏ để mất liên thông; tính tới 12 đỉnh; `edge-connectivity` số cạnh ít nhất phải bỏ để mất liên thông; tính tới 12 đỉnh; `diameter` khoảng cách lớn nhất giữa hai đỉnh; `radius` bán kính: độ lệch tâm nhỏ nhất; `centers` các tâm: đỉnh có độ lệch tâm nhỏ nhất; `adjacency` ma trận kề; `incidence` ma trận liên thuộc đỉnh – cạnh; `laplacian` ma trận Laplace; `weight-matrix` ma trận trọng số; `distance-matrix` ma trận khoảng cách; `walks` các lũy thừa ma trận kề, từ mũ 1 tới max-power; `spectrum` các giá trị riêng của ma trận kề; tính tới 12 đỉnh; `spanning-trees` số cây khung, theo định lý Kirchhoff; `prufer` mã Prüfer, khi đồ thị là cây; `triangles` số tam giác; `is-friendship` hai đỉnh nào cũng có đúng một bạn chung không; `is-planar` đồ thị có phẳng không; `faces` các mặt của đồ thị phẳng, mỗi mặt là dãy đỉnh; `kuratowski` phần chứng tỏ không phẳng: K5 hoặc K3,3 cùng các cạnh; tính tới 12 đỉnh; `is-graphical` dãy bậc có là dãy bậc của một đồ thị đơn không.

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

Khai một trong các cách:

- `graph=g, source=A, target=D`: đường ngắn nhất
- `graph=g, source=A, method=bfs`: duyệt theo chiều rộng; dfs là theo chiều sâu

`method` nhận: `auto`, `dijkstra`, `floyd-warshall`, `bfs`, `dfs`.

Thêm vào lệnh vẽ:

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

Khai một trong các cách:

- `graph=g`: cây khung nhỏ nhất; goal=max là lớn nhất
- `graph=g, method=prim, source=D`: thuật toán Prim từ đỉnh D

`method` nhận: `kruskal`, `prim`.

`goal` nhận: `min`, `max`.

Thêm vào lệnh vẽ:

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

### Circuit: Chu trình Euler, Hamilton và bài toán người đưa thư

Lệnh: `\GraphSolveCircuit`, `\GraphDrawCircuit`.

Khai một trong các cách:

- `kind=euler, graph=h`: đường hoặc chu trình Euler
- `kind=hamilton, graph=h`: chu trình Hamilton; có trọng số thì tìm chu trình ngắn nhất
- `kind=postman, graph=g`: bài toán người đưa thư

`method` nhận: `fleury`, `hierholzer`.

`goal` nhận: `min`, `max`.

Thêm vào lệnh vẽ:

- `layout`: cách xếp đỉnh; không ghi thì tự chọn (một trong `circle`, `grid`, `tree`, `spring`, `bipartite`, `planar`, `polygon`, `line`); ví dụ `layout=straight`
- `positions`: tự đặt chỗ từng đỉnh, theo thứ tự các đỉnh; ví dụ `positions={(0,0), (2,0), (1,1)}`
- `root`: đỉnh gốc, dùng với layout=tree; ví dụ `root=A`
- `orientation`: hướng từ gốc ra lá, dùng với layout=tree (một trong `down`, `right`, `up`, `left`); ví dụ `orientation=right`

Kết quả: `exists` có đường hoặc chu trình cần tìm không; `path` các đỉnh theo thứ tự đi; `weight` tổng độ dài của đường đi; `odd-vertices` các đỉnh bậc lẻ; không quá hai đỉnh thì mới có đường Euler; `duplicate-edges` các cạnh người đưa thư phải đi lại; `extra-weight` tổng độ dài các cạnh đi lại; `satisfies-dirac` điều kiện Dirac: mọi đỉnh có bậc ít nhất n/2; `satisfies-ore` điều kiện Ore: hai đỉnh không kề nhau có tổng bậc ít nhất n; `longest-length` độ dài đường đi đơn dài nhất, tính khi có không quá 10 đỉnh; `steps` các bước: từng vòng của Hierholzer hoặc từng cạnh của Fleury.

Ví dụ: Vẽ một nét hình ngôi nhà

```latex
\GraphSolveGraph{id=g, edges={A-B, B-C, C-D, D-A, A-C, B-D, C-E, D-E}}
\GraphSolveCircuit{id=e, graph=g, kind=euler}
Hai đỉnh bậc lẻ: \GraphPrint{from=e.odd-vertices}. Đường đi: \GraphPrint{from=e.path}.
\begin{center}\GraphDrawCircuit{id=e}\end{center}
```

Ví dụ: Đi qua bốn thành phố ngắn nhất

```latex
\GraphSolveCircuit{id=h, kind=hamilton,
  graph={A-B:3, A-C:4, A-D:2, B-C:5, B-D:6, C-D:1}}
Đường đi \GraphPrint{from=h.path}, tổng độ dài $\GraphPrint{from=h.weight}$.
\begin{center}\GraphDrawCircuit{id=h}\end{center}
```

Ví dụ: Người đưa thư

```latex
\GraphSolveCircuit{id=p, kind=postman,
  graph={A-B:1, B-C:2, C-D:3, D-A:4, A-C:5}}
Phải đi thêm $\GraphPrint{from=p.extra-weight}$, tổng cộng $\GraphPrint{from=p.weight}$.
\begin{center}\GraphDrawCircuit{id=p}\end{center}
```

### Flow: Luồng cực đại, lát cắt nhỏ nhất, các đường đi rời nhau

Lệnh: `\GraphSolveFlow`, `\GraphDrawFlow`.

Khai một trong các cách:

- `graph={S-A:10, S-B:5, A-B:15, A-T:9, B-T:8}, source=S, target=T`: luồng cực đại, lát cắt nhỏ nhất
- `graph={S-A:10, S-B:5, A-B:15, A-T:9, B-T:8}, source=S, target=T, disjoint=edge`: nhiều đường nhất không chung cạnh

`disjoint` nhận: `edge`, `vertex`.

Thêm vào lệnh vẽ:

- `layout`: cách xếp đỉnh; không ghi thì tự chọn (một trong `circle`, `grid`, `tree`, `spring`, `bipartite`, `planar`, `polygon`, `line`); ví dụ `layout=straight`
- `positions`: tự đặt chỗ từng đỉnh, theo thứ tự các đỉnh; ví dụ `positions={(0,0), (2,0), (1,1)}`
- `root`: đỉnh gốc, dùng với layout=tree; ví dụ `root=A`
- `orientation`: hướng từ gốc ra lá, dùng với layout=tree (một trong `down`, `right`, `up`, `left`); ví dụ `orientation=right`

Kết quả: `value` giá trị luồng cực đại; với disjoint là số đường đi rời nhau; `min-cut` các đỉnh ở phía nguồn của lát cắt nhỏ nhất; với disjoint=vertex là các đỉnh cần bỏ; `min-cut-edges` các cạnh của lát cắt nhỏ nhất; `flows` luồng trên từng cạnh, viết theo chiều chảy; `disjoint-paths` các đường đi rời nhau; `steps` các đường tăng luồng và lượng tăng.

Ví dụ: Mạng ống nước từ S đến T

```latex
\GraphSolveGraph{id=g, edges={S-A:10, S-B:5, A-B:15, A-C:9, B-C:8, A-D:4, C-D:15, C-T:10, D-T:10}}
\GraphSolveFlow{id=f, graph=g, source=S, target=T}
Luồng lớn nhất: $\GraphPrint{from=f.value}$.
\begin{center}\GraphDrawFlow{id=f}\end{center}
```

Ví dụ: Các đường đi không chung đỉnh

```latex
\GraphSolveFlow{id=d, source=A, target=D, disjoint=vertex,
  graph={A-B, B-D, A-C, C-D, B-C, A-E, E-D}}
Có $\GraphPrint{from=d.value}$ đường: \GraphPrint{from=d.disjoint-paths}.
\begin{center}\GraphDrawFlow{id=d}\end{center}
```

### Matching: Cặp ghép lớn nhất, phủ đỉnh, điều kiện Hall

Lệnh: `\GraphSolveMatching`, `\GraphDrawMatching`.

Khai một trong các cách:

- `graph={A-X, A-Y, B-X, C-X, C-Y, D-Y, D-Z}`: cặp ghép lớn nhất; hai phía tự nhận ra

Thêm vào lệnh vẽ:

- `layout`: cách xếp đỉnh; không ghi thì tự chọn (một trong `circle`, `grid`, `tree`, `spring`, `bipartite`, `planar`, `polygon`, `line`); ví dụ `layout=bipartite`
- `positions`: tự đặt chỗ từng đỉnh, theo thứ tự các đỉnh; ví dụ `positions={(0,0), (2,0), (1,1)}`
- `root`: đỉnh gốc, dùng với layout=tree; ví dụ `root=A`
- `orientation`: hướng từ gốc ra lá, dùng với layout=tree (một trong `down`, `right`, `up`, `left`); ví dụ `orientation=right`

Kết quả: `size` số cặp nhiều nhất; `edges` các cặp được ghép; `vertex-cover` phủ đỉnh nhỏ nhất: mọi cạnh có ít nhất một đầu trong tập này; `hall-violation` một nhóm đỉnh phía trái có ít đỉnh kề hơn số đỉnh của nhóm; rỗng là ghép được hết phía trái; `max-independent` tập độc lập lớn nhất; `steps` các đường tăng.

Ví dụ: Phân công bốn người vào ba việc

```latex
\GraphSolveGraph{id=g, edges={A-X, A-Y, B-X, C-X, C-Y, D-Y, D-Z}}
\GraphSolveMatching{id=m, graph=g, left={A, B, C, D}}
Ghép được $\GraphPrint{from=m.size}$ cặp; nhóm vướng: \GraphPrint{from=m.hall-violation}.
\begin{center}\GraphDrawMatching{id=m}\end{center}
```

Ví dụ: Đồ thị không chia được hai phía

```latex
\GraphSolveMatching{id=n, graph={A-B, B-C, C-A, C-D, D-E, E-F, F-D}}
Các cặp: \GraphPrint{from=n.edges}.
\begin{center}\GraphDrawMatching{id=n}\end{center}
```

### Coloring: Tô màu đỉnh, tô màu cạnh, tô 5 màu, bài toán Ramsey

Lệnh: `\GraphSolveColoring`, `\GraphDrawColoring`.

Khai một trong các cách:

- `kind=vertex, graph=h`: tô đỉnh bằng ít màu nhất; method=greedy, dsatur là theo thuật toán
- `kind=edge, graph=h`: tô cạnh
- `kind=ramsey, graph={A-B, B-C, C-A}, colors={1, 2, 2}, sizes={3, 3}`: màu của từng cạnh: có tam giác một màu không
- `kind=five-color, graph={A-B, B-C, C-A}`: tô đồ thị phẳng bằng năm màu

`method` nhận: `greedy`, `dsatur`, `exact`.

Thêm vào lệnh vẽ:

- `layout`: cách xếp đỉnh; không ghi thì tự chọn (một trong `circle`, `grid`, `tree`, `spring`, `bipartite`, `planar`, `polygon`, `line`); ví dụ `layout=straight`
- `positions`: tự đặt chỗ từng đỉnh, theo thứ tự các đỉnh; ví dụ `positions={(0,0), (2,0), (1,1)}`
- `root`: đỉnh gốc, dùng với layout=tree; ví dụ `root=A`
- `orientation`: hướng từ gốc ra lá, dùng với layout=tree (một trong `down`, `right`, `up`, `left`); ví dụ `orientation=right`

Kết quả: `chromatic` số màu ít nhất; `colors` màu của từng đỉnh hoặc từng cạnh; `exists` có tô được với số màu đã cho không; `classes` các nhóm cùng màu; `mono-clique` nhóm đỉnh nối với nhau bằng một màu, nếu có; `steps` thứ tự tô và các lần đổi màu.

Ví dụ: Chu trình năm đỉnh cần ba màu

```latex
\GraphSolveGraph{id=g, edges={A-B, B-C, C-D, D-E, E-A}}
\GraphSolveColoring{id=c, graph=g, kind=vertex}
\begin{center}\GraphDrawColoring{id=c}\end{center}
```

Ví dụ: Tô cạnh của đồ thị đầy đủ

```latex
\GraphSolveGraph{id=k, family=complete, n=4}
\GraphSolveColoring{id=e, kind=edge, graph=k}
Cần $\GraphPrint{from=e.chromatic}$ màu.
\begin{center}\GraphDrawColoring{id=e}\end{center}
```

Ví dụ: Năm người, không có ba người quen nhau hoặc lạ nhau từng đôi

```latex
\GraphSolveGraph{id=q, family=complete, n=5}
\GraphSolveColoring{id=r, kind=ramsey, graph=q,
  colors=2, sizes={3, 3}}
\begin{center}\GraphDrawColoring{id=r}\end{center}
```

Ví dụ: Dùng màu đã tô khi vẽ đồ thị

```latex
\GraphSolveGraph{id=w, family=wheel, n=6}
\GraphSolveColoring{id=v, kind=five-color, graph=w}
\begin{center}\GraphDrawGraph{id=w, colors-from=v}\end{center}
```

### Extremal: Nhóm đầy đủ, tập độc lập, lát cắt lớn nhất, đồ thị con cấm

Lệnh: `\GraphSolveExtremal`, `\GraphDrawExtremal`.

Khai một trong các cách:

- `kind=clique, graph=h`: tập đỉnh đôi một kề nhau lớn nhất
- `kind=independent, graph=h`: tập đỉnh đôi một không kề lớn nhất
- `kind=max-cut, graph=g`: chia đỉnh thành hai phần nhiều cạnh nối nhất
- `kind=forbidden, graph=h, subgraph=C4`: có chứa đồ thị con này không: K3, C5, P3, {K2,3}

Thêm vào lệnh vẽ:

- `layout`: cách xếp đỉnh; không ghi thì tự chọn (một trong `circle`, `grid`, `tree`, `spring`, `bipartite`, `planar`, `polygon`, `line`); ví dụ `layout=straight`
- `positions`: tự đặt chỗ từng đỉnh, theo thứ tự các đỉnh; ví dụ `positions={(0,0), (2,0), (1,1)}`
- `root`: đỉnh gốc, dùng với layout=tree; ví dụ `root=A`
- `orientation`: hướng từ gốc ra lá, dùng với layout=tree (một trong `down`, `right`, `up`, `left`); ví dụ `orientation=right`

Kết quả: `value` cỡ nhóm lớn nhất, tổng trọng số lát cắt, hoặc số cạnh khi kind=forbidden; `vertices` các đỉnh được chọn; với max-cut là một phía của lát cắt; `edges` các cạnh trong nhóm, trong lát cắt, hoặc của đồ thị con cấm tìm được; `is-free` đồ thị không chứa đồ thị con cấm; `witness` các đỉnh của một đồ thị con cấm tìm được; `turan-bound` chặn Turán: số cạnh nhiều nhất khi không có nhóm đầy đủ lớn hơn; `mantel-bound` chặn Mantel: số cạnh nhiều nhất khi không có tam giác; `zarankiewicz-bound` chặn trên số cạnh khi tránh C4 hoặc K(s,t).

Ví dụ: Nhóm đầy đủ lớn nhất

```latex
\GraphSolveGraph{id=g, edges={A-B, A-C, A-D, B-C, B-D, C-D, D-E, E-A}}
\GraphSolveExtremal{id=x, graph=g, kind=clique}
Cỡ $\GraphPrint{from=x.value}$: \GraphPrint{from=x.vertices}.
\begin{center}\GraphDrawExtremal{id=x}\end{center}
```

Ví dụ: Chia hai nhóm để cắt nhiều cạnh nhất

```latex
\GraphSolveExtremal{id=u, kind=max-cut,
  graph={A-B, B-C, C-D, D-A, A-C, C-E}}
Cắt được $\GraphPrint{from=u.value}$ cạnh.
\begin{center}\GraphDrawExtremal{id=u}\end{center}
```

Ví dụ: Đồ thị Petersen không có C4

```latex
\GraphSolveGraph{id=pe, family=petersen}
\GraphSolveExtremal{id=y, kind=forbidden, graph=pe, subgraph=C4}
Không chứa C4: \GraphPrint{from=y.is-free}; số cạnh $\GraphPrint{from=y.value}$.
\begin{center}\GraphDrawExtremal{id=y}\end{center}
```

### Tournament: Giải đấu vòng tròn: điểm số, đường đi, chu trình qua mọi đội

Lệnh: `\GraphSolveTournament`, `\GraphDrawTournament`.

Khai một trong các cách:

- `edges={A-B, B-C, C-A}`: mỗi cặp một trận, bên trái thắng
- `scores={1, 1, 2, 2}`: dãy điểm có xảy ra được không
- `graph=t`: từ một đồ thị có hướng đã khai

Thêm vào lệnh vẽ:

- `layout`: cách xếp đỉnh; không ghi thì tự chọn (một trong `circle`, `grid`, `tree`, `spring`, `bipartite`, `planar`, `polygon`, `line`); ví dụ `layout=straight`
- `positions`: tự đặt chỗ từng đỉnh, theo thứ tự các đỉnh; ví dụ `positions={(0,0), (2,0), (1,1)}`
- `root`: đỉnh gốc, dùng với layout=tree; ví dụ `root=A`
- `orientation`: hướng từ gốc ra lá, dùng với layout=tree (một trong `down`, `right`, `up`, `left`); ví dụ `orientation=right`

Kết quả: `scores` số trận thắng của từng đội; `is-valid-scores` dãy điểm có thật không, theo định lý Landau; `kings` các đội thắng trực tiếp hoặc qua một đội trung gian đối với mọi đội khác; `cyclic-triples` số bộ ba thắng vòng quanh; `max-cyclic-triples` số bộ ba thắng vòng quanh nhiều nhất với số đội này; `path` thứ tự các đội mà đội trước thắng đội sau; `circuit` vòng đi qua mọi đội, đội trước thắng đội sau.

Ví dụ: Kết quả giải bốn đội

```latex
\GraphSolveTournament{id=t, edges={A-B, B-C, C-A, A-D, B-D, D-C}}
Điểm: \GraphPrint{from=t.scores}; số bộ ba thắng vòng quanh: $\GraphPrint{from=t.cyclic-triples}$.
\begin{center}\GraphDrawTournament{id=t}\end{center}
```

Ví dụ: Dãy điểm có thật không

```latex
\GraphSolveTournament{id=s, scores={1, 1, 2, 3, 3}}
Có giải đấu như vậy: \GraphPrint{from=s.is-valid-scores}.
\begin{center}\GraphDrawTournament{id=s}\end{center}
```

### Lattice: Đa giác trên lưới nguyên: định lý Pick, đa thức Ehrhart, định lý Minkowski

Lệnh: `\GraphSolveLattice`, `\GraphDrawLattice`.

Khai một trong các cách:

- `points={(0,0), (4,0), (4,3), (0,3)}`: đa giác đỉnh nguyên: diện tích, điểm nguyên, công thức Pick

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

Khai một trong các cách:

- `points={(0,0), (4,0), (4,3), (1,1), (0,3)}`: bao lồi; method=jarvis, graham

`method` nhận: `monotone-chain`, `graham`, `jarvis`.

Thêm vào lệnh vẽ:

- `show`: phần vẽ thêm: diameter là đường kính, circle là đường tròn nhỏ nhất; ví dụ `show={diameter, circle}`

Kết quả: `vertices` các đỉnh của bao lồi, từ đỉnh trái nhất đi ngược chiều kim đồng hồ; `area` diện tích bao lồi; `perimeter` chu vi bao lồi; `diameter` khoảng cách lớn nhất giữa hai điểm; `width` bề rộng của dải song song hẹp nhất chứa các điểm; `enclosing-circle` phương trình đường tròn nhỏ nhất chứa các điểm; `diameter-pair` hai điểm xa nhau nhất; `antipodal-pairs` các cặp đỉnh có hai đường thẳng song song đi qua kẹp cả bao lồi; `jung-bound` cận Jung: bán kính d/√3 luôn đủ phủ tập có đường kính d; `reuleaux-area` diện tích tam giác Reuleaux có bề rộng bằng đường kính; `reuleaux-perimeter` chu vi tam giác Reuleaux ấy; `lune` diện tích phần chung của hai hình tròn bán kính d có tâm ở hai điểm xa nhất; `steps` các bước: + là thêm điểm, - là loại điểm.

Ví dụ: Hai điểm xa nhất và đường tròn nhỏ nhất

```latex
\GraphSolveHull{id=h, points={(0,0), (5,1), (6,4), (3,2), (2,5), (4,3), (1,2)}}
Diện tích $\GraphPrint{from=h.area}$, đường kính $\GraphPrint{from=h.diameter}$.

\begin{center}\GraphDrawHull{id=h, show={diameter, circle}}\end{center}
```

### Tiling: Lát bảng ô vuông bằng một loại quân, bất biến tô màu và căn của đơn vị

Lệnh: `\GraphSolveTiling`, `\GraphDrawTiling`.

Khai một trong các cách:

- `rows=5, cols=5, tile=L3, holes={(3,3)}`: lát bảng bằng quân L3, 1x2, T4...; holes là các ô bỏ

`method` nhận: `auto`, `chessboard`, `complex-roots`, `none`.

Thêm vào lệnh vẽ:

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

Ví dụ: Vì sao không lát được

```latex
\GraphSolveTiling{id=b, rows=8, cols=8, tile=1x2, holes={(1,1), (8,8)}}
Lát được: \GraphPrint{from=b.exists}. Cách chứng minh: \GraphPrint{from=b.invariant}.
```

### Farey: Dãy Farey, cây Stern–Brocot và bài toán đồng xu Frobenius

Lệnh: `\GraphSolveFarey`. Không có lệnh vẽ.

Khai một trong các cách:

- `order=5`: dãy Farey bậc 5
- `coins={6, 9, 20}`: số tiền lớn nhất không đổi được bằng các loại xu này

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
