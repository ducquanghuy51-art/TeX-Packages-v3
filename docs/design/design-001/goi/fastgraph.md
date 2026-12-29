# `fastgraph`: gói cũ, gói hiện nay, chuẩn mới

Sinh bằng `python3 docs/design/design-001/kiem.py`; sửa ở `cach-viet-moi.txt` và `goi/*.map`, không sửa tay tệp này. Ghi `bỏ` hoặc ý kiến vào cột *Bạn quyết*; để trống là đồng ý.

| Phần | Số lượng |
| :--- | :--- |
| 1. Lệnh cũ | 54: 46 có cách viết mới, 2 đã có cách khác thay, 6 đề nghị không khôi phục |
| 2. Khóa cũ, đếm theo từng họ | 277 |
| 3. Giá trị lựa chọn cũ | 101 |
| 4. Trường kết quả cũ | 140 |
| 5. Gói hiện nay | 4 đối tượng, 12 lệnh, 8 khóa, 22 trường |
| 6. Chuẩn mới | 13 đối tượng |

## 1. Từng lệnh cũ

Dòng thứ hai trong ô đầu là một lời gọi thật ở tài liệu hoặc bài test cũ; không có thì là chữ ký.

### 1. Cấu hình, Phiên bản & Phạm vi

| Lệnh cũ | Công dụng | Gói hiện nay | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- | :--- | :--- |
| `\GraphClearWorkspace` | Xóa toàn bộ đối tượng đã đăng ký trong workspace hiện tại và đặt lại bộ đếm UID. | lệnh chung | `\GraphClear{}`: không ghi `id` thì xóa hết đối tượng của gói |  |
| `\GraphRequireVersion`<br>`` \GraphRequireVersion{2.0.0} `` | Kiểm tra phiên bản tối thiểu yêu cầu; báo lỗi version-too-old nếu gói cũ hơn. | đã bỏ | đã thay: ngày tối thiểu viết ở `\usepackage{gói}[năm/tháng/ngày]` của LaTeX |  |
| `\GraphScopeBegin` | Đánh dấu mốc bắt đầu phạm vi đối tượng cục bộ. | lệnh chung | `\begin{GraphScope}[…]` |  |
| `\GraphScopeEnd` | Thu hồi các đối tượng được tạo kể từ \GraphScopeBegin tương ứng. | lệnh chung | `\end{GraphScope}` |  |
| `\GraphSetup`<br>`` \GraphSetup{on-error=warning, locale=vi, strict=true} `` | Cấu hình toàn cục/tập trung qua l3keys (on-error, locale, strict, seed). | lệnh chung | giữ: `\GraphSetup{khóa=giá trị}` |  |
| `\GraphSetupPop` | Khôi phục cấu hình \GraphSetup từ đỉnh ngăn xếp. | lệnh chung | `\end{GraphScope}` |  |
| `\GraphSetupPush` | Lưu snapshot cấu hình \GraphSetup hiện tại vào ngăn xếp. | lệnh chung | `\begin{GraphScope}[khóa=giá trị]`: thiết lập chỉ có tác dụng trong môi trường |  |
| `\GraphVersion` | Trả về chuỗi phiên bản gói hiện tại (2.0.0). | đã bỏ | không giữ: số phiên bản và ngày có trong tệp log của LaTeX |  |
| `\GraphVersionDate` | Trả về ngày phát hành phiên bản gói (2026-11-22). | đã bỏ | không giữ: số phiên bản và ngày có trong tệp log của LaTeX |  |

### 2. Khởi tạo, Biến đổi & Cây Prüfer

| Lệnh cũ | Công dụng | Gói hiện nay | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- | :--- | :--- |
| `\GraphFromPrufer`<br>`` \GraphFromPrufer{Pr}[code={2,2,4,1}] `` | Giải mã Mã Prüfer độ dài $n-2$ thành cây nhãn $n$ đỉnh và tạo đối tượng đồ thị + ánh xạ prufer. | mất | `\GraphDefineGraph{prufer}` |  |
| `\GraphNew`<br>`` \GraphNew{G}[ vertices = {A, B, C, D, E}, edges = {A--B/2, B--C/3, C--D/1, D--E/4, A--E/5, B--D/2, A--C/6}, layout = circular ] `` | Tạo đối tượng đồ thị (graph) từ đỉnh/cạnh, ma trận, hoặc 11 preset kèm auto-layout 8 chế độ. | một phần: mất nhãn đỉnh, đa cạnh, nhập bằng ma trận, chọn bố cục | `\GraphDefineGraph{edges, vertices, directed, multiple}`, `\GraphDefineGraph{matrix}`, `\GraphDefineGraph{family, n}` |  |
| `\GraphTransform`<br>`` \GraphTransform{G}[op=complement, into=Gcomp] `` | Sinh đồ thị bất biến mới qua phép biến đổi (complement, induced, remove-*, subdivide, contract, closure, dual). | mất | `\GraphDefineGraph{graph, op=complement}`; tám phép ở khóa `op` |  |

### 3. Phân tích Cấu trúc & Đại số Đồ thị

| Lệnh cũ | Công dụng | Gói hiện nay | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- | :--- | :--- |
| `\GraphAlgebra`<br>`` \GraphAlgebra{W5}[power=2, into=algW] `` | Tính lũy thừa ma trận kề $A^k$, vết đếm hình vuông $C_4$, số tam giác, phổ $\lambda_{\max}/\lambda_{\min}$ và Định lý Tình bạn. | mất | trường Graph.adjacency, Graph.incidence, Graph.laplacian, Graph.spectrum, Graph.triangles |  |
| `\GraphAnalyze`<br>`` \GraphAnalyze{}[degree-sequence={3,3,2,2,2}, into=hh1] `` | Tính trước và nạp bộ nhớ đệm các nhóm chỉ số phân tích cấu trúc đồ thị (connectivity, planar, kirchhoff, ...). | một phần: bậc, liên thông, số thành phần | `\GraphSolveGraph{edges}`; mọi trường của Graph; dãy bậc: `\GraphSolveGraph{degree-sequence}` |  |

### 4. Duyệt, Đường đi Ngắn nhất & Chu trình

| Lệnh cũ | Công dụng | Gói hiện nay | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- | :--- | :--- |
| `\GraphDijkstra`<br>`` \GraphDijkstra{G}[start=A, end=E, trace=true, into=sp1] `` | Tìm đường đi ngắn nhất từ một đỉnh nguồn bằng Dijkstra (yêu cầu trọng số không âm) kèm vết từng bước. | đủ: Path | `\GraphSolvePath{graph, source, target, method=dijkstra}` |  |
| `\GraphEuler`<br>`` \GraphEuler{Eu}[start=A, algorithm=fleury, trace=true, into=eu1] `` | Tìm chu trình/đường đi Euler (Fleury/Hierholzer) và giải bài toán Người đưa thư Trung Hoa. | một phần: có hay không, và chu trình | `\GraphSolveCircuit{kind=euler, graph, source}`; người đưa thư: `\GraphSolveCircuit{kind=postman, graph}` |  |
| `\GraphFloydWarshall`<br>`` \GraphFloydWarshall{G}[trace=true, into=fw1] `` | Tìm khoảng cách mọi cặp đỉnh, phát hiện chu trình âm, tính đường kính/bán kính/tâm đồ thị. | mất | `\GraphSolvePath{graph, method=floyd-warshall}` |  |
| `\GraphHamilton`<br>`` \GraphHamilton{G}[type=circuit, optimize=min-weight, into=ham1] `` | Kiểm tra điều kiện Dirac/Ore và tìm chu trình/đường đi Hamilton, đường đi dài nhất hoặc TSP tối ưu. | một phần: có hay không, và chu trình | `\GraphSolveCircuit{kind=hamilton, graph, source}` |  |
| `\GraphTraverse`<br>`` \GraphTraverse{G}[start=A, method=bfs, trace=true, into=trv1] `` | Duyệt đồ thị theo BFS hoặc DFS trên thành phần liên thông hoặc toàn đồ thị, xuất cây duyệt và thứ tự thăm. | một phần: chỉ BFS từ đỉnh đầu | `\GraphSolvePath{graph, source, method=bfs}`, `\GraphSolvePath{graph, source, method=dfs}` |  |

### 5. Cây khung, Cặp ghép & Luồng Cực đại

| Lệnh cũ | Công dụng | Gói hiện nay | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- | :--- | :--- |
| `\GraphFlow`<br>`` \GraphFlow{DG}[source=S, sink=T, trace=true, into=flw1] `` | Tìm luồng cực đại Edmonds–Karp, lát cắt cực tiểu $S$-$T$ và phân rã đường đi rời nhau (Menger). | một phần: chỉ giá trị luồng cực đại | `\GraphSolveFlow{graph, source, target}`; các đường đi rời nhau: `\GraphSolveFlow{graph, source, target, disjoint}` |  |
| `\GraphMST`<br>`` \GraphMST{G}[algorithm=kruskal, trace=true, into=mst1] `` | Tìm cây/rừng khung nhỏ nhất (Kruskal DSU / Prim Heap) theo chế độ min hoặc max kèm nhật ký bước. | một phần: mất chọn thuật toán, cây lớn nhất, rừng | `\GraphSolveTree{graph, method=kruskal, goal=min}` |  |
| `\GraphMatching`<br>`` \GraphMatching{Bip}[verify-hall=true, vertex-cover=true, trace=true, into=mt1] `` | Tìm cặp ghép cực đại đồ thị hai phía (Kuhn/Hopcroft–Karp), phủ đỉnh tối thiểu (König) và tập chứng nhân Hall. | một phần: chỉ số cặp | `\GraphSolveMatching{graph, left, right}` |  |

### 6. Tô màu, Cực trị & Giải đấu

| Lệnh cũ | Công dụng | Gói hiện nay | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- | :--- | :--- |
| `\GraphColoring`<br>`` \GraphColoring{G}[mode=vertex, algorithm=dsatur, into=col1] `` | Giải tô màu đỉnh (greedy, dsatur, exact), tô 5-màu phẳng (Kempe) và tìm clique đơn sắc Ramsey. | một phần: mất tô cạnh, giới hạn số màu, chọn thuật toán | `\GraphSolveColoring{kind=vertex, graph, colors, method}`, `\GraphSolveColoring{kind=five-color, graph}`, `\GraphSolveColoring{kind=ramsey, graph, colors, sizes}` |  |
| `\GraphExtremal`<br>`` \GraphExtremal{T83}[forbidden=K4, max-cut=true, into=ext1] `` | Tìm clique lớn nhất $\omega(G)$, tập độc lập $\alpha(G)$, kiểm tra đồ thị con cấm (Turán/Zarankiewicz), Max-Cut. | mất | `\GraphSolveExtremal{kind=clique, graph}`, `\GraphSolveExtremal{kind=independent, graph}`, `\GraphSolveExtremal{kind=max-cut, graph}`, `\GraphSolveExtremal{kind=forbidden, graph, subgraph}` |  |
| `\GraphTournament`<br>`` \GraphTournament{}[score-sequence={1,1,2,2}, into=trn1] `` | Kiểm định điều kiện Landau giải đấu, tìm đường Rédei, chu trình Camion, tập đỉnh King và số bộ ba nghịch lý. | mất | `\GraphSolveTournament{edges, vertices}`, `\GraphSolveTournament{scores}` |  |

### 7. Hình học Rời rạc, Lưới & Số học

| Lệnh cũ | Công dụng | Gói hiện nay | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- | :--- | :--- |
| `\GraphConvexHull`<br>`` \GraphConvexHull{HullS}[ points={A/(0,0), B/(5,1), C/(4,4), D/(2,3), E/(0,3), F/(2,1)}, calipers=true, jung=true ] `` | Tính bao lồi (Graham/Jarvis), Rotating Calipers (đường kính & cặp antipodal), vòng tròn Jung, Lune và Reuleaux. | một phần: mất đường kính, đường tròn Jung, Reuleaux | `\GraphSolveHull{points, method}` |  |
| `\GraphFarey`<br>`` \GraphFarey{F4}[order=4] `` | Sinh dãy Farey $F_n$, dựng cây phân số Stern–Brocot hoặc giải bài toán đồng xu Frobenius $g(a,b)$. | mất | `\GraphSolveFarey{order, depth}`; bài toán đồng xu Frobenius: `\GraphSolveFarey{coins}` |  |
| `\GraphFromPoints`<br>`` \GraphFromPoints{SqDiam}[points={A/(0,0), B/(1,0), C/(1,1), D/(0,1)}, mode=diameter] `` | Dựng đồ thị từ tập điểm mặt phẳng theo chế độ diameter, unit-distance, convex-hull hoặc triangulation. | mất | `\GraphDefineGraph{points, join=within-distance, threshold}` |  |
| `\GraphGridTile`<br>`` \GraphGridTile{Board8}[rows=8, cols=8, holes={(1,1),(8,8)}, tile=1x2] `` | Phân tích khả năng lát thanh $1\times k$ hoặc L-tromino bằng bất biến Caro/chéo/căn đơn vị phức và tìm phép lát cụ thể. | mất | `\GraphSolveTiling{rows, cols, tile, holes}` |  |
| `\GraphLatticePolygon`<br>`` \GraphLatticePolygon{Poly}[vertices={(0,0),(5,1),(3,4),(1,3)}, ehrhart=true] `` | Đếm điểm nguyên trong $I$ và trên biên $B$ (Định lý Pick), đa thức Ehrhart và kiểm tra Định lý Minkowski. | một phần: mất đa thức Ehrhart, liệt kê điểm nguyên | `\GraphSolveLattice{points}` |  |

### 8. Truy xuất Giá trị & Biến

| Lệnh cũ | Công dụng | Gói hiện nay | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- | :--- | :--- |
| `\GraphGet`<br>`` \GraphGet{G.edge_count}[into=\MyEdges] `` | Lưu giá trị thô của . (có auto-warm Lazy Cache) vào macro người dùng qua into=\myvar. | lệnh chung | giữ: `\GraphGet{from=id.trường, into=\tên}` |  |
| `\GraphPrint`<br>`` \GraphPrint{hh1.is_graphical} `` | Truy xuất . kèm tự động làm ấm Lazy Cache và định dạng xuất (auto, path, list, matrix, bool). | lệnh chung | giữ: `\GraphPrint{from=id.trường, form, decimals}` |  |
| `\GraphVal`<br>`` \GraphVal{G.vertex_count} `` | Đọc thô tức thời giá trị trường . (hoặc [id= , prop= ]) có thể mở rộng trong phép gán/toán. | lệnh chung | giữ: `\GraphVal{id.trường}` |  |
| `\GraphValStrict`<br>`` \GraphValStrict{G.vertex_count} `` | Đọc giá trị . có kiểm tra tồn tại đối tượng/trường và tự động làm ấm Lazy Cache; báo thông báo theo on-error nếu sai. | lệnh chung | đã thay: `\GraphVal`, luôn báo lỗi khi tên hoặc trường không có |  |

### 9. Bảng biểu, Ma trận & Lời giải Sư phạm

| Lệnh cũ | Công dụng | Gói hiện nay | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- | :--- | :--- |
| `\GraphExplainEuler`<br>`` \GraphExplainEuler{eu1} `` | Sinh bài giải văn xuôi sư phạm cho bài toán Euler / Người đưa thư Trung Hoa kèm chi tiết cạnh lặp. | đã bỏ | `\GraphPrint{from=eu.steps}`: lời giải từng bước là trường của Circuit |  |
| `\GraphPrintDegreeTable`<br>`` \GraphPrintDegreeTable{G} `` | Xuất bảng liệt kê bậc đỉnh (bậc tổng hoặc bậc vào/ra) theo chiều ngang hoặc dọc kèm tổng kiểm tra Bắt tay. | một phần: trường degrees, không có bảng | trường Graph.degrees, Graph.adjacency in bằng `\GraphPrint` |  |
| `\GraphPrintMatrix`<br>`` \GraphPrintMatrix{G}[type=weight, delimiters=table] `` | Xuất ma trận kề, trọng số, liên thuộc, khoảng cách Floyd–Warshall hoặc $A^k$ dạng amsmath (pmatrix/bmatrix). | mất | trường Graph.degrees, Graph.adjacency in bằng `\GraphPrint` |  |
| `\GraphPrintProofBox`<br>`` \GraphPrintProofBox{mt1} `` | Tạo hộp chứng minh toán học ngắn gọn cho bất khả thi/chứng nhân (grid-tile, lattice-polygon, matching, extremal, graph). | đã bỏ | không giữ: khung chứng minh thuộc kiểu sách; lí do đọc ở các trường `hall-violation`, `witness`, `reason` |  |
| `\GraphPrintTraceTable`<br>`` \GraphPrintTraceTable{sp1} `` | Xuất bảng vết từng bước thuật toán (dijkstra, floyd-warshall, mst, euler, matching, flow, traversal, hamilton). | đã bỏ | `\GraphPrint{from=sp.steps}`: bảng từng bước của mọi thuật toán; vẽ kèm hình bằng `\GraphDrawPath{view=table}` |  |

### 10. Đề thi THPT 2025+ (Đúng/Sai & Trả lời ngắn)

| Lệnh cũ | Công dụng | Gói hiện nay | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- | :--- | :--- |
| `\GraphBuildTrueFalse`<br>`` \GraphBuildTrueFalse{G}[result=sp1, into=tf1] `` | Sinh bộ 4 mệnh đề Đúng/Sai chuẩn hóa theo 4 mức độ THPT 2025+ (B, H, VD, VDC) có kiểm chứng toán học tự động. | đã bỏ | không giữ trong gói tính: đề thi thuộc kiểu sách (xem câu 4, mục 11 của bản chuẩn) |  |
| `\GraphFormatShortAnswer`<br>`` \GraphFormatShortAnswer{sp1.distance} `` | Chuẩn hóa và làm tròn kết quả thành chuỗi tối đa 4 ô ký tự chuẩn phiếu tô THPT 2025+ (kèm chặn tràn ô). | đã bỏ | không giữ trong gói tính: đề thi thuộc kiểu sách (xem câu 4, mục 11 của bản chuẩn) |  |
| `\GraphPrintTrueFalseItems`<br>`` \GraphPrintTrueFalseItems{tf1}[mode=solution] `` | In bộ câu hỏi Đúng/Sai (mode=student hoặc solution, tabular/2col/inline). | đã bỏ | không giữ trong gói tính: đề thi thuộc kiểu sách (xem câu 4, mục 11 của bản chuẩn) |  |

### 11. Vẽ TikZ — Tổng hợp & Xuất Tọa độ

| Lệnh cũ | Công dụng | Gói hiện nay | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- | :--- | :--- |
| `\GraphDraw`<br>`` \GraphDraw{G}[theme=sgk-vietnam, show-weights=true] `` | Vẽ trọn gói đồ thị với Smart Context, auto-scaling, tách đa cạnh/khuyên, tô sáng thuật toán, tô màu và Beamer. | một phần: hình có, mọi tùy chọn vẽ đã mất | `\GraphDrawGraph{layout, labels, show, show-values}` |  |
| `\GraphExportCoords`<br>`` \GraphExportCoords{G}[prefix=p] `` | Xuất các tọa độ TikZ \coordinate ( ) đã quy đổi khung nhìn để vẽ hình bổ sung thuần TikZ. | mất | `\GraphExport{format=tikz}` |  |

### 12. Vẽ TikZ — Đỉnh, Cạnh, Đường đi & Bước thuật toán

| Lệnh cũ | Công dụng | Gói hiện nay | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- | :--- | :--- |
| `\GraphDrawEdges`<br>`` \GraphDrawEdges{G} `` | Vẽ riêng lớp cạnh (kèm neo ẩn fgV-*, trọng số halo và cạnh cầu) bên trong tikzpicture tùy biến. | một phần: vẽ chung, không tách lớp | `\GraphDrawGraph{layout, labels, show, show-values}` |  |
| `\GraphDrawHighlightPath`<br>`` \GraphDrawHighlightPath{G}[highlight=sp1] `` | Vẽ riêng lớp đường đi/cây/cặp ghép/luồng/clique tô sáng và đánh số Euler chồng lên lớp nền. | một phần: hình có, mọi tùy chọn vẽ đã mất | `\GraphDrawPath{highlight}` |  |
| `\GraphDrawStep`<br>`` \GraphDrawStep{G}[trace=sp1, step=2] `` | Vẽ lũy tiến từng bước (step=k, a..b, beamer) từ nhật ký vết thuật toán kèm nhãn (d, prev) hoặc tổng DSU. | mất | `\GraphDrawPath{draw-step}` |  |
| `\GraphDrawVertices`<br>`` \GraphDrawVertices{G} `` | Vẽ riêng lớp nút đỉnh trên cùng kèm phân nhóm màu ([k] cho in B&W) và bậc đỉnh ngoài biên. | một phần: vẽ chung, không tách lớp | `\GraphDrawGraph{layout, labels, show, show-values}` |  |

### 13. Vẽ TikZ — Cây, Bao lồi & Bàn cờ Lưới

| Lệnh cũ | Công dụng | Gói hiện nay | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- | :--- | :--- |
| `\GraphDrawGrid`<br>`` \GraphDrawGrid{Board4} `` | Trực quan hóa bàn cờ lát gạch (chessboard, diagonal-k, complex-roots), đa giác Pick ($I,B$) hoặc chùm tia/số Farey. | mất | `\GraphDrawTiling{view}`; điểm nguyên trong đa giác: `\GraphDrawLattice{show}`; cây Farey: `\GraphDrawFarey` |  |
| `\GraphDrawHull`<br>`` \GraphDrawHull{HullS}[show-calipers=true, show-jung=true] `` | Trực quan hóa đám mây điểm, bao lồi, đường kính $D$, thước kẹp xoay, vòng tròn Jung, Lune và Reuleaux. | một phần: hình có, mọi tùy chọn vẽ đã mất | `\GraphDrawHull{show}` |  |
| `\GraphDrawTree`<br>`` \GraphDrawTree{CayT}[root=1] `` | Dựng cây phân tầng cân đối hai lượt cho graph, traversal, mst hoặc cây farey Stern–Brocot. | một phần: hình có, mọi tùy chọn vẽ đã mất | `\GraphDrawGraph{layout=tree, root, orientation=down}` |  |

### 14. Hệ thống Theme

| Lệnh cũ | Công dụng | Gói hiện nay | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- | :--- | :--- |
| `\GraphDefineTheme`<br>`` \GraphDefineTheme{my-graph}[cornell-pastel]{vertex-style={draw=black, fill=yellow!20}} `` | Đăng ký theme tùy biến toàn cục kế thừa từ (mặc định sgk-vietnam). | lệnh chung | `\TCDefineTheme`, chung cho mọi gói |  |
| `\GraphTheme`<br>`` \GraphTheme{my-graph} `` | Chọn theme hiển thị (\GraphTheme{ } cục bộ hoặc \GraphTheme*{ } toàn cục). | lệnh chung | `\TCTheme{name=…, for=…}`, chung cho mọi gói |  |
| `\GraphThemeStyle`<br>`` \GraphThemeStyle{vertex} `` | Trả về chuỗi style TikZ đang hiệu lực cho phần tử (vertex, edge, highlight, bridge, weight, canvas, bg). | lệnh chung | `\TCToken{…}` để lấy một màu hoặc nét của theme |  |

## 2. Từng khóa cũ

Một họ khóa là một bảng khóa trong mã gói cũ; nhiều lệnh có thể dùng chung một họ. Khóa có gạch dưới và gạch ngang là một.

### Họ khóa `new`

Dùng ở: `\GraphNew`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `adj-matrix`, `weight-matrix` | `matrix` |  |
| `directed` | `directed` |  |
| `edges` | `edges` |  |
| `labels` | `labels` |  |
| `layout` | `layout` |  |
| `multigraph` | `multiple` |  |
| `preset` | `theme` |  |
| `radius`, `spacing` | `positions`; cỡ hình là `figure-width` |  |
| `seed` | `seed` |  |
| `vertices` | `vertices` |  |

### Họ khóa `transform`

Dùng ở: `\GraphTransform`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `edges` | `edges` |  |
| `into` | `\GraphGet` với `into` |  |
| `op` | `op` |  |
| `vertices` | `vertices` |  |

### Họ khóa `flow`

Dùng ở: `\GraphFlow`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `into` | `\GraphGet` với `into` |  |
| `mode` | `disjoint` |  |
| `sink` | `target` |  |
| `source` | `source` |  |
| `trace` | trường `steps` |  |

### Họ khóa `analyze`

Dùng ở: `\GraphAnalyze`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `degree-sequence` | `degree-sequence` |  |
| `fields` | không giữ: trường được tính khi được hỏi |  |
| `into` | `\GraphGet` với `into` |  |

### Họ khóa `lattice-polygon`

Dùng ở: `\GraphLatticePolygon`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `ehrhart` | trường Lattice.ehrhart |  |
| `list-points` | trường Lattice.interior-points, Lattice.boundary-points |  |
| `minkowski-check` | trường Lattice.minkowski |  |
| `vertices` | `points` |  |

### Họ khóa `farey`

Dùng ở: `\GraphFarey`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `frobenius` | `coins` |  |
| `order` | `order` |  |
| `stern-brocot-depth` | `depth` |  |

### Họ khóa `dijkstra`

Dùng ở: `\GraphDijkstra`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `end` | `target` |  |
| `into` | `\GraphGet` với `into` |  |
| `start` | `source` |  |
| `trace` | trường `steps` |  |

### Họ khóa `floydwarshall`

Dùng ở: `\GraphFloydWarshall`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `into` | `\GraphGet` với `into` |  |
| `trace` | trường `steps` |  |

### Họ khóa `algebra`

Dùng ở: `\GraphAlgebra`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `check-friendship` | trường Graph.is-friendship |  |
| `count-triangles` | trường Graph.triangles |  |
| `incidence` | trường Graph.incidence |  |
| `into` | `\GraphGet` với `into` |  |
| `laplacian` | trường Graph.laplacian |  |
| `power` | `max-power` |  |
| `spectrum` | trường Graph.spectrum |  |

### Họ khóa `setup`

Dùng ở: `\GraphSetup`, `\GraphSetupPop`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `locale` | `locale` |  |
| `on-error` | `on-error` |  |
| `seed` | `seed` |  |
| `strict` | không giữ: mọi lệnh luôn kiểm chặt; cách báo chọn bằng `on-error` |  |

### Họ khóa `from-points`

Dùng ở: `\GraphFromPoints`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `labels` | `labels` |  |
| `mode` | `join` |  |
| `points` | `points` |  |
| `threshold` | `threshold` |  |
| `tol` | không giữ: sai số do gói quản lí |  |

### Họ khóa `convex-hull`

Dùng ở: `\GraphConvexHull`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `algorithm` | `method` |  |
| `calipers` | trường Hull.diameter, Hull.width, Hull.antipodal-pairs |  |
| `jung` | trường Hull.jung-bound, Hull.enclosing-circle |  |
| `lune` | trường Hull.lune |  |
| `points` | `points` |  |
| `reuleaux` | trường Hull.reuleaux-area, Hull.reuleaux-perimeter |  |
| `trace` | trường `steps` |  |

### Họ khóa `coloring`

Dùng ở: `\GraphColoring`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `algorithm` | `method` |  |
| `into` | `\GraphGet` với `into` |  |
| `max-colors` | `colors` |  |
| `mode` | `kind` |  |
| `ramsey-target` | `sizes` |  |
| `search-limit` | không giữ: giới hạn tìm kiếm do gói đặt, quá giới hạn thì báo lỗi rõ |  |
| `trace` | trường `steps` |  |

### Họ khóa `grid-tile`

Dùng ở: `\GraphGridTile`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `cols` | `cols` |  |
| `holes` | `holes` |  |
| `invariant` | `method` |  |
| `rows` | `rows` |  |
| `solve` | trường Tiling.placement |  |
| `tile` | `tile` |  |

### Họ khóa `prufer`

Dùng ở: `\GraphFromPrufer`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `code` | `prufer` |  |
| `label-prefix` | `vertices` đặt tên riêng bằng `labels` |  |
| `trace` | trường `steps` |  |
| `trace-into` | không giữ: đọc cây dựng được ở trường Graph.edges |  |

### Họ khóa `tournament`

Dùng ở: `\GraphTournament`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `count-triples` | trường Tournament.cyclic-triples |  |
| `find-kings` | trường Tournament.kings |  |
| `into` | `\GraphGet` với `into` |  |
| `redei-path` | trường Tournament.path |  |
| `score-sequence` | `scores` |  |

### Họ khóa `mst`

Dùng ở: `\GraphMST`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `algorithm` | `method` |  |
| `forest` | không giữ: đồ thị rời thì tự ra rừng, đếm ở trường Tree.components |  |
| `into` | `\GraphGet` với `into` |  |
| `mode` | `goal` |  |
| `start` | `source` |  |
| `trace` | trường `steps` |  |

### Họ khóa `print`

Dùng ở: `\GraphPrint`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `fmt` | `form` |  |

### Họ khóa `get`

Dùng ở: `\GraphGet`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `into` | `\GraphGet` với `into` |  |

### Họ khóa `euler`

Dùng ở: `\GraphEuler`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `algorithm` | `method` |  |
| `chinese-postman` | `kind=postman` |  |
| `into` | `\GraphGet` với `into` |  |
| `odd-limit` | không giữ: giới hạn do gói đặt, quá giới hạn thì báo lỗi rõ |  |
| `start` | `source` |  |
| `trace` | trường `steps` |  |

### Họ khóa `extremal`

Dùng ở: `\GraphExtremal`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `clique` | `kind=clique` |  |
| `forbidden` | `kind=forbidden` với `subgraph` |  |
| `into` | `\GraphGet` với `into` |  |
| `max-cut` | `kind=max-cut` |  |
| `search-limit` | không giữ: giới hạn do gói đặt, quá giới hạn thì báo lỗi rõ |  |

### Họ khóa `matching`

Dùng ở: `\GraphMatching`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `into` | `\GraphGet` với `into` |  |
| `left` | `left` |  |
| `right` | `right` |  |
| `trace` | trường `steps` |  |
| `verify-hall` | trường Matching.hall-violation |  |
| `vertex-cover` | trường Matching.vertex-cover |  |

### Họ khóa `traverse`

Dùng ở: `\GraphTraverse`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `into` | `\GraphGet` với `into` |  |
| `method` | `method` |  |
| `scope` | không giữ: duyệt thành phần chứa `source`; các thành phần đọc ở Graph.components |  |
| `start` | `source` |  |
| `trace` | trường `steps` |  |

### Họ khóa `hamilton`

Dùng ở: `\GraphHamilton`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `check-criteria` | trường Circuit.satisfies-dirac, Circuit.satisfies-ore |  |
| `into` | `\GraphGet` với `into` |  |
| `optimize` | `goal` |  |
| `search-limit`, `vertex-limit` | không giữ: giới hạn do gói đặt, quá giới hạn thì báo lỗi rõ |  |
| `start` | `source` |  |
| `trace` | trường `steps` |  |
| `type` | `closed-walk` |  |

### Họ khóa `true-false`

Dùng ở: `\GraphBuildTrueFalse`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `into` | `\GraphGet` với `into` |  |
| `result` | không giữ trong gói tính: đề thi thuộc kiểu sách |  |
| `seed` | `seed` |  |

### Họ khóa `print-true-false`

Dùng ở: `\GraphPrintTrueFalseItems`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `layout`, `mode` | không giữ trong gói tính: đề thi thuộc kiểu sách |  |
| `show-levels` | không giữ: thuộc đề thi của kiểu sách |  |

### Họ khóa `short-answer`

Dùng ở: `\GraphFormatShortAnswer`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `decimal-mark` | theo `locale`: tiếng Việt dùng dấu phẩy |  |
| `decimals` | `decimals` |  |
| `into` | `\GraphGet` với `into` |  |
| `value` | không giữ trong gói tính: đề thi thuộc kiểu sách |  |

### Họ khóa `tikz-draw`

Dùng ở: `\GraphDraw`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `bend-all`, `edge-bend` | `style`: độ cong của từng cạnh; cạnh lặp và cạnh hai chiều tự cong |  |
| `bg`, `canvas-style` | màu nền lấy từ `theme` |  |
| `bridge-style`, `edge-style`, `highlight-style`, `vertex-size`, `vertex-style`, `weight-style` | `style`: tên từng phần rồi tới kiểu |  |
| `coloring` | `colors-from`; với bảng lát gạch là `view` |  |
| `context` | không giữ: trong TCFigure thì vẽ chung, ngoài thì ra hình riêng |  |
| `highlight` | `highlight` |  |
| `number-euler-edges` | `show`: giá trị `edge-order` |  |
| `overlay-from` | `draw-step` với `overlay` của beamer |  |
| `scale`, `width` | `figure-width` |  |
| `show-bridges` | `show`: giá trị `bridges` |  |
| `show-degrees` | `show`: giá trị `degrees` |  |
| `show-weights` | `show-values` |  |
| `source` | `source` |  |
| `step` | `draw-step` |  |
| `target` | `target` |  |
| `theme` | `theme` |  |
| `weight-fmt` | `form` |  |

### Họ khóa `tikz-edges`

Dùng ở: `\GraphDrawEdges`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `bend-all`, `edge-bend` | `style`: độ cong của từng cạnh; cạnh lặp và cạnh hai chiều tự cong |  |
| `bridge-style`, `edge-style`, `vertex-size`, `weight-style` | `style`: tên từng phần rồi tới kiểu |  |
| `scale`, `width` | `figure-width` |  |
| `show-bridges` | `show`: giá trị `bridges` |  |
| `show-weights` | `show-values` |  |
| `theme` | `theme` |  |
| `weight-fmt` | `form` |  |

### Họ khóa `tikz-highlight`

Dùng ở: `\GraphDrawHighlightPath`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `bend-all`, `edge-bend` | `style`: độ cong của từng cạnh; cạnh lặp và cạnh hai chiều tự cong |  |
| `highlight` | `highlight` |  |
| `highlight-style`, `vertex-size`, `weight-style` | `style`: tên từng phần rồi tới kiểu |  |
| `number-euler-edges` | `show`: giá trị `edge-order` |  |
| `overlay-from` | `draw-step` với `overlay` của beamer |  |
| `redraw-weights` | `show-values` |  |
| `scale`, `width` | `figure-width` |  |
| `source` | `source` |  |
| `step` | `draw-step` |  |
| `target` | `target` |  |
| `theme` | `theme` |  |

### Họ khóa `tikz-vertices`

Dùng ở: `\GraphDrawVertices`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `coloring` | `colors-from`; với bảng lát gạch là `view` |  |
| `scale`, `width` | `figure-width` |  |
| `show-degrees` | `show`: giá trị `degrees` |  |
| `theme` | `theme` |  |
| `vertex-size`, `vertex-style` | `style`: tên từng phần rồi tới kiểu |  |

### Họ khóa `tikz-step`

Dùng ở: `\GraphDrawStep`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `canvas-style` | màu nền lấy từ `theme` |  |
| `context` | không giữ: trong TCFigure thì vẽ chung, ngoài thì ra hình riêng |  |
| `edge-bend` | `style`: độ cong của từng cạnh; cạnh lặp và cạnh hai chiều tự cong |  |
| `edge-style`, `highlight-style`, `vertex-size`, `vertex-style`, `weight-style` | `style`: tên từng phần rồi tới kiểu |  |
| `overlay-from` | `draw-step` với `overlay` của beamer |  |
| `scale`, `width` | `figure-width` |  |
| `show-labels` | `labels` |  |
| `show-weights` | `show-values` |  |
| `step` | `draw-step` |  |
| `theme` | `theme` |  |
| `trace` | trường `steps` |  |

### Họ khóa `tikz-tree`

Dùng ở: `\GraphDrawTree`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `canvas-style` | màu nền lấy từ `theme` |  |
| `context` | không giữ: trong TCFigure thì vẽ chung, ngoài thì ra hình riêng |  |
| `edge-style`, `vertex-size`, `vertex-style` | `style`: tên từng phần rồi tới kiểu |  |
| `level-sep`, `sibling-sep` | `figure-width`, `figure-height`: khoảng cách tự chia theo khung |  |
| `orientation` | `orientation` |  |
| `root` | `root` |  |
| `theme` | `theme` |  |

### Họ khóa `tikz-hull`

Dùng ở: `\GraphDrawHull`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `canvas-style` | màu nền lấy từ `theme` |  |
| `context` | không giữ: trong TCFigure thì vẽ chung, ngoài thì ra hình riêng |  |
| `edge-style`, `highlight-style`, `vertex-size`, `vertex-style` | `style`: tên từng phần rồi tới kiểu |  |
| `scale`, `width` | `figure-width` |  |
| `show-calipers` | `show`: giá trị `calipers` |  |
| `show-diameter` | `show`: giá trị `diameter` |  |
| `show-jung` | `show`: giá trị `enclosing-circle` |  |
| `show-lune` | `show`: giá trị `lune` |  |
| `show-reuleaux` | `show`: giá trị `reuleaux` |  |
| `theme` | `theme` |  |

### Họ khóa `tikz-grid`

Dùng ở: `\GraphDrawGrid`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `bg`, `canvas-style` | màu nền lấy từ `theme` |  |
| `cell-size` | `figure-width` |  |
| `coloring` | `colors-from`; với bảng lát gạch là `view` |  |
| `context` | không giữ: trong TCFigure thì vẽ chung, ngoài thì ra hình riêng |  |
| `farey-style` | `style`: tên từng phần rồi tới kiểu |  |
| `show-axes` | `axes` |  |
| `show-pick-points` | `show`: giá trị `lattice-points` |  |
| `show-tiling` | `view=placement` |  |
| `theme` | `theme` |  |

### Họ khóa `tikz-export`

Dùng ở: `\GraphExportCoords`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `prefix` | không giữ: điểm trong TCFigure mang đúng `id` đã đặt |  |
| `scale`, `width` | `figure-width` |  |

### Họ khóa `tikz-set`

Dùng ở: `\GraphTheme`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `bg`, `canvas-style` | màu nền lấy từ `theme` |  |
| `bridge-style`, `edge-style`, `highlight-style`, `vertex-style`, `weight-style` | tên phần trong `\TCStyle` và `\TCDefineTheme` |  |
| `theme` | `theme` |  |

### Họ khóa `tikz-define-style`

Dùng ở: `\GraphDefineTheme`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `bg`, `canvas-style` | màu nền lấy từ `theme` |  |
| `bridge-style`, `edge-style`, `highlight-style`, `vertex-style`, `weight-style` | tên phần trong `\TCStyle` và `\TCDefineTheme` |  |
| `preset` | `theme` |  |

### Họ khóa `table-degrees`

Dùng ở: `\GraphPrintDegreeTable`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `handshake` | trường Graph.degrees, Graph.num-e: tổng bậc gấp đôi số cạnh |  |
| `highlight-odd` | trường Graph.odd-vertices |  |
| `orientation`, `style` | `form`: dạng in bảng hay ma trận; đường kẻ, màu theo `theme` |  |

### Họ khóa `table-matrix`

Dùng ở: `\GraphPrintMatrix`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `delimiters` | `form`: dạng in bảng hay ma trận; đường kẻ, màu theo `theme` |  |
| `inf-symbol` | không giữ: vô cực in bằng kí hiệu quen thuộc |  |
| `labels` | `labels` |  |
| `type` | tên trường: Graph.adjacency, Graph.weight-matrix, Graph.incidence, Graph.distance-matrix, Graph.laplacian, Graph.walks |  |

### Họ khóa `table-trace`

Dùng ở: `\GraphPrintTraceTable`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `detail`, `highlight-fixed` | không giữ: bảng từng bước chỉ có một dạng đầy đủ |  |
| `from`, `to` | `draw-step`: in một bước hay mọi bước |  |
| `page-breaks` | không giữ: bảng dài do kiểu sách lo |  |
| `style` | `form`: dạng in bảng hay ma trận; đường kẻ, màu theo `theme` |  |

### Họ khóa `table-euler`

Dùng ở: `\GraphExplainEuler`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `show-postman` | trường Circuit.duplicate-edges, Circuit.extra-weight |  |
| `show-walk` | trường Circuit.path |  |

### Họ khóa `table-proof`

Dùng ở: `\GraphPrintProofBox`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `lang` | `locale` |  |
| `show-formula` | không giữ: thuộc hộp chứng minh |  |
| `style` | `form`: dạng in bảng hay ma trận; đường kẻ, màu theo `theme` |  |

## 3. Giá trị lựa chọn cũ

### `preset` của `\GraphNew`

| Giá trị cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `bipartite` | `family=bipartite` với `sizes` |  |
| `complete` | `family=complete` với `n` |  |
| `cycle` | `family=cycle` với `n` |  |
| `grid` | `family=grid` với `sizes` |  |
| `path` | `family=path` với `n` |  |
| `petersen` | `family=petersen` |  |
| `regular` | `family=regular` với `n`, `k` |  |
| `tournament` | `family=tournament` với `n` |  |
| `turan` | `family=turan` với `n`, `k` |  |
| `wheel` | `family=wheel` với `n` |  |
| `windmill` | `family=windmill` với `n` |  |

### `op` của `\GraphTransform`

| Giá trị cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `closure` | `op=closure` |  |
| `complement` | `op=complement` |  |
| `contract` | `op=contract` với `edges` |  |
| `dual` | `op=dual` |  |
| `induced` | `op=subgraph` với `vertices` |  |
| `remove-edges` | `op=remove` với `edges` |  |
| `remove-vertices` | `op=remove` với `vertices` |  |
| `subdivide` | `op=subdivide` với `edges` |  |

### `fields` của `\GraphAnalyze`

| Giá trị cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `bipartite` | trường Graph.is-bipartite, Graph.odd-cycle |  |
| `connectivity` | trường Graph.is-connected, Graph.components |  |
| `cuts` | trường Graph.bridges, Graph.articulation-points |  |
| `degrees` | trường Graph.degrees |  |
| `kirchhoff` | trường Graph.spanning-trees |  |
| `matrices` | trường Graph.adjacency, Graph.incidence, Graph.laplacian |  |
| `planar` | trường Graph.is-planar, Graph.faces, Graph.kuratowski |  |
| `prufer` | trường Graph.prufer |  |
| `tree` | trường Graph.is-tree |  |

### `layout`

| Giá trị cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `bipartite` | `layout=bipartite` |  |
| `circle` | `layout=circle` |  |
| `custom` | `positions` |  |
| `grid` | `layout=grid` |  |
| `line` | `layout=line` |  |
| `planar` | `layout=planar` |  |
| `polygon` | `layout=polygon` |  |
| `spring` | `layout=spring` |  |
| `tree` | `layout=tree` |  |

### `mode` của `\GraphFromPoints`

| Giá trị cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `convex-hull` | `join=hull` |  |
| `diameter` | `join=diameter` |  |
| `threshold` | `join=within-distance` với `threshold` |  |
| `triangulation` | `join=triangulation` |  |
| `unit-distance` | `join=unit-distance` |  |

### `mode` của `\GraphColoring`

| Giá trị cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `edge-ramsey` | `kind=ramsey` |  |
| `planar-5color` | `kind=five-color` |  |
| `vertex` | `kind=vertex` |  |

### `algorithm` của `\GraphColoring`

| Giá trị cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `dsatur` | `method=dsatur` |  |
| `exact` | `method=exact` |  |
| `greedy` | `method=greedy` |  |

### `fmt` của `\GraphPrint`

| Giá trị cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `bool`, `dec`, `frac`, `list`, `math`, `matrix`, `path`, `raw` | `form`; không ghi thì theo loại của trường |  |

### `forbidden` của `\GraphExtremal`

| Giá trị cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `C4` | `subgraph`: viết C4; chặn trên ở trường Extremal.zarankiewicz-bound |  |
| `Kr` | `subgraph`: viết K3, K4, …; chặn trên ở trường Extremal.turan-bound |  |
| `none` | bỏ khóa `subgraph` |  |

### `optimize` của `\GraphHamilton`

| Giá trị cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `max-weight` | `goal=max` |  |
| `min-weight` | `goal=min` |  |

### Tô màu ô của `\GraphDrawGrid`

| Giá trị cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `chessboard` | `view=chessboard` |  |
| `complex-roots` | `view=complex-roots` |  |
| `diagonal-k` | `view=diagonal` |  |

### `type` của `\GraphPrintMatrix`

| Giá trị cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `adj` | trường Graph.adjacency |  |
| `dist` | trường Graph.distance-matrix |  |
| `inc` | trường Graph.incidence |  |
| `laplacian` | trường Graph.laplacian |  |
| `power` | trường Graph.walks |  |
| `weight` | trường Graph.weight-matrix |  |

### khóa `on-error`

| Giá trị cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `error` | `on-error=error` |  |
| `silent` | `on-error=silent` |  |
| `warning` | `on-error=warning` |  |

### khóa `locale`

| Giá trị cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `en` | `locale=en` |  |
| `vi` | `locale=vi` |  |

### khóa `invariant`

| Giá trị cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `auto` | `method=auto` |  |
| `chessboard` | `method=chessboard` |  |
| `complex-roots` | `method=complex-roots` |  |
| `none` | `method=none` |  |

### khóa `orientation`

| Giá trị cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `auto`, `columns`, `rows` | không giữ: bảng bậc tự chọn hàng hay cột theo số đỉnh |  |

### khóa `style`

| Giá trị cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `compact`, `olympiad`, `textbook` | không giữ: dáng bảng theo `theme` |  |

### khóa `type`

| Giá trị cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `adj` | trường Graph.adjacency |  |
| `dist` | trường Graph.distance-matrix |  |
| `inc` | trường Graph.incidence |  |
| `laplacian` | trường Graph.laplacian |  |
| `power` | trường Graph.walks |  |
| `weight` | trường Graph.weight-matrix |  |

### khóa `delimiters`

| Giá trị cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `bracket`, `paren`, `table` | `form`: ma trận ngoặc vuông, ngoặc tròn hay bảng có nhãn |  |

### khóa `detail`

| Giá trị cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `compact`, `full` | không giữ: bảng từng bước chỉ có một dạng đầy đủ |  |

### khóa `show-postman`

| Giá trị cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `auto`, `false`, `true` | không giữ: có thì đọc trường Circuit.duplicate-edges |  |

### khóa `lang`

| Giá trị cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `en`, `vi` | `locale` |  |

## 4. Trường kết quả cũ

Các trường được đọc trong bài test và tài liệu của gói cũ. `N` là một số bất kỳ.

| Trường cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `adj-matrix` | trường Graph.adjacency |  |
| `algorithm`, `order` | không giữ: là khóa người viết đã nhập; thứ tự duyệt là Path.order |  |
| `alpha`, `max-independent` | trường Matching.max-independent, Extremal.value của `independent` |  |
| `antipodal-pairs` | trường Hull.antipodal-pairs |  |
| `area` | trường Hull.area, Lattice.area |  |
| `articulation-points` | trường Graph.articulation-points |  |
| `black-count` | trường Tiling.black |  |
| `boundary` | trường Lattice.boundary |  |
| `boundary-points` | trường Lattice.boundary-points |  |
| `bridges` | trường Graph.bridges |  |
| `camion-circuit` | trường Tournament.circuit |  |
| `cell-count` | trường Tiling.cells |  |
| `centers` | trường Graph.centers, Path.centers |  |
| `color-count` | trường Coloring.chromatic |  |
| `complex-sum` | trường Tiling.invariant-sum |  |
| `component-count` | trường Graph.components |  |
| `corners-k1N` | không giữ: chi tiết riêng của một bài lát thanh, thay bằng Tiling.reason |  |
| `count` | trường Farey.count |  |
| `cyclic-triples` | trường Tournament.cyclic-triples |  |
| `deg.A` | trường Graph.degrees: `\GraphVal{G.degrees.A}` |  |
| `diameter` | trường Graph.diameter, Hull.diameter |  |
| `diameter-pair` | trường Hull.diameter-pair |  |
| `diameter-sq`, `jung-radius-sq` | không giữ: bình phương tính thẳng bằng `\GraphVal` |  |
| `directed`, `weighted` | không giữ: là điều người viết đã khai |  |
| `disjoint-paths`, `path-count` | trường Flow.disjoint-paths |  |
| `distance` | trường Path.distance |  |
| `distance-matrix` | trường Graph.distance-matrix, Path.distances |  |
| `duplicate-edges` | trường Circuit.duplicate-edges |  |
| `edge-count` | trường Graph.num-e |  |
| `edge-ids` | trường Graph.edges |  |
| `edge.eN.color` | trường Coloring.colors |  |
| `edge.eN.weight`, `weight-matrix` | trường Graph.weight-matrix |  |
| `edges`, `tree-edges` | trường Graph.edges, Tree.edges |  |
| `ehrhart`, `ehrhart-interior` | trường Lattice.ehrhart |  |
| `extra-weight` | trường Circuit.extra-weight |  |
| `faces-count` | trường Graph.faces |  |
| `forbidden-witness` | trường Extremal.witness |  |
| `frobenius-a`, `frobenius-b` | không giữ: là `coins` người viết đã nhập |  |
| `frobenius-number` | trường Farey.frobenius |  |
| `hall-defect`, `hall-neighbors`, `hall-satisfied`, `hall-witness` | trường Matching.hall-violation: rỗng là thỏa điều kiện Hall |  |
| `has-cycle` | trường Graph.has-cycle |  |
| `has-monochromatic` | trường Coloring.exists |  |
| `has-negative-cycle` | trường Path.has-negative-cycle |  |
| `hull-count`, `hull-vertices` | trường Hull.vertices |  |
| `inc-matrix` | trường Graph.incidence |  |
| `interior` | trường Lattice.interior |  |
| `interior-points` | trường Lattice.interior-points |  |
| `is-bipartite` | trường Graph.is-bipartite |  |
| `is-connected` | trường Graph.is-connected |  |
| `is-forbidden-free` | trường Extremal.is-free |  |
| `is-friendship` | trường Graph.is-friendship |  |
| `is-graphical` | trường Graph.is-graphical |  |
| `is-landau-valid` | trường Tournament.is-valid-scores |  |
| `is-planar` | trường Graph.is-planar |  |
| `is-strongly-connected` | trường Graph.is-strongly-connected |  |
| `is-tree` | trường Graph.is-tree |  |
| `jung-bound` | trường Hull.jung-bound |  |
| `jung-center`, `jung-center-x`, `jung-center-y`, `jung-radius` | trường Hull.enclosing-circle |  |
| `kappa` | trường Graph.vertex-connectivity |  |
| `kings` | trường Tournament.kings |  |
| `kuratowski-witness` | trường Graph.kuratowski |  |
| `lambda` | trường Graph.edge-connectivity |  |
| `lambda-max`, `lambda-min`, `spectrum` | trường Graph.spectrum |  |
| `laplacian-matrix` | trường Graph.laplacian |  |
| `longest-length` | trường Circuit.longest-length |  |
| `lune-center-a`, `lune-center-b`, `lune-radius` | trường Hull.lune |  |
| `mantel-bound` | trường Extremal.mantel-bound |  |
| `matching`, `matching-edges` | trường Matching.edges |  |
| `max-clique`, `max-cut-part1`, `max-cut-part2` | trường Extremal.vertices |  |
| `max-cut-value`, `omega` | trường Extremal.value |  |
| `max-cyclic-triples` | trường Tournament.max-cyclic-triples |  |
| `max-flow` | trường Flow.value |  |
| `min-cut` | trường Flow.min-cut, Flow.min-cut-edges |  |
| `minkowski-holds` | trường Lattice.minkowski |  |
| `minkowski-point` | trường Lattice.minkowski-point |  |
| `mono-clique` | trường Coloring.mono-clique |  |
| `odd-count`, `odd-vertices` | trường Graph.odd-vertices |  |
| `odd-cycle` | trường Graph.odd-cycle |  |
| `optimal`, `optimize` | không giữ: kết quả luôn tối ưu theo `goal` |  |
| `path` | trường Path.path, Circuit.path |  |
| `perimeter` | trường Hull.perimeter |  |
| `point-count` | có sẵn từ `points` người viết đã nhập |  |
| `postman-status` | trường Circuit.exists |  |
| `power`, `power-matrix`, `walk-count` | trường Graph.walks |  |
| `prufer-code` | trường Graph.prufer |  |
| `radius` | trường Graph.radius |  |
| `reachable` | trường Path.order |  |
| `redei-path` | trường Tournament.path |  |
| `reduction-count` | không giữ: các bước Havel–Hakimi in ở `steps` |  |
| `reuleaux-area` | trường Hull.reuleaux-area |  |
| `reuleaux-perimeter` | trường Hull.reuleaux-perimeter |  |
| `roots` | trường Tree.components |  |
| `satisfies-dirac` | trường Circuit.satisfies-dirac |  |
| `satisfies-ore` | trường Circuit.satisfies-ore |  |
| `scores` | trường Tournament.scores |  |
| `sequence` | trường Farey.terms |  |
| `size` | trường Matching.size |  |
| `spacing` | không giữ: tham số vẽ |  |
| `spanning-trees` | trường Graph.spanning-trees |  |
| `strong-component-count` | trường Graph.strong-components |  |
| `tileable` | trường Tiling.exists |  |
| `tiling-edges` | trường Tiling.placement |  |
| `trace-A2`, `trace-A3`, `triangles` | trường Graph.triangles |  |
| `turan-bound` | trường Extremal.turan-bound |  |
| `vertex-count` | trường Graph.num-v |  |
| `vertex-cover` | trường Matching.vertex-cover |  |
| `vertices` | trường Graph.vertices |  |
| `weight` | trường Tree.weight, Circuit.weight |  |
| `white-count` | trường Tiling.white |  |
| `zarankiewicz-bound` | trường Extremal.zarankiewicz-bound |  |

## 5. Gói hiện nay

### `Graph`: `\GraphDefineGraph`, `\GraphSolveGraph`, `\GraphDrawGraph`

| Loại | Hiện nay | Chuẩn mới |
| :--- | :--- | :--- |
| nhập | `vertices`, `edges`, `directed` | giữ |
| trường | `num-v`, `num-e`, `degrees`, `components`, `is-connected` | giữ |
| trường | `order` | trường Path.order |

### `Path`: `\GraphDefinePath`, `\GraphSolvePath`, `\GraphDrawPath`

| Loại | Hiện nay | Chuẩn mới |
| :--- | :--- | :--- |
| nhập | `graph`, `source` | giữ |
| nhập | `target-node` | `target` |
| trường | `distance`, `path` | giữ |
| trường | `max-flow` | trường Flow.value |
| trường | `matching-size` | trường Matching.size |

### `Tree`: `\GraphDefineTree`, `\GraphSolveTree`, `\GraphDrawTree`

| Loại | Hiện nay | Chuẩn mới |
| :--- | :--- | :--- |
| nhập | `graph` | giữ |
| trường | `weight`, `edges` | giữ |
| trường | `has-euler` | trường Circuit.exists của `\GraphSolveCircuit{kind=euler, graph}` |
| trường | `has-hamilton` | trường Circuit.exists của `\GraphSolveCircuit{kind=hamilton, graph}` |
| trường | `cycle` | trường Circuit.path |
| trường | `chromatic` | trường Coloring.chromatic |
| trường | `colors` | trường Coloring.colors |

### `Lattice`: `\GraphDefineLattice`, `\GraphSolveLattice`, `\GraphDrawLattice`

| Loại | Hiện nay | Chuẩn mới |
| :--- | :--- | :--- |
| nhập | `points` | giữ |
| trường | `hull` | trường Hull.vertices |
| trường | `area`, `interior`, `boundary` | giữ |
| trường | `count` | trường Lattice.interior-points: `\GraphVal{L.interior-points.count}` |

## 6. Lệnh của chuẩn mới

Kiểu nhập, khóa, trường của từng đối tượng: [phụ lục B](../phu-luc-b_doi-tuong.md#fastgraph). Ngoài ra mọi gói có `\GraphSetup`, `GraphScope`, `\GraphVal`, `\GraphGet`, `\GraphPrint`, `\GraphClear`, `\GraphShow`, `\GraphExport`.

| Lệnh | Nghĩa | Kiểu nhập | Khóa | Trường | Gói hiện nay |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `\GraphDefineGraph`, `\GraphSolveGraph`, `\GraphDrawGraph` | Đồ thị | 7 | 17 | 36 | có, sẽ mở rộng |
| `\GraphDefinePath`, `\GraphSolvePath`, `\GraphDrawPath` | Đường đi và duyệt | 1 | 4 | 10 | có, sẽ mở rộng |
| `\GraphDefineTree`, `\GraphSolveTree`, `\GraphDrawTree` | Cây khung | 1 | 4 | 4 | có, sẽ mở rộng |
| `\GraphDefineCircuit`, `\GraphSolveCircuit`, `\GraphDrawCircuit` | Chu trình Euler, Hamilton, người đưa thư | 3 | 6 | 10 | **mới** |
| `\GraphDefineFlow`, `\GraphSolveFlow`, `\GraphDrawFlow` | Luồng cực đại | 2 | 4 | 6 | **mới** |
| `\GraphDefineMatching`, `\GraphSolveMatching`, `\GraphDrawMatching` | Ghép cặp | 1 | 3 | 6 | **mới** |
| `\GraphDefineColoring`, `\GraphSolveColoring`, `\GraphDrawColoring` | Tô màu | 4 | 5 | 6 | **mới** |
| `\GraphDefineExtremal`, `\GraphSolveExtremal`, `\GraphDrawExtremal` | Đại lượng cực trị | 4 | 3 | 8 | **mới** |
| `\GraphDefineTournament`, `\GraphSolveTournament`, `\GraphDrawTournament` | Giải đấu vòng tròn | 3 | 4 | 7 | **mới** |
| `\GraphDefineHull`, `\GraphSolveHull`, `\GraphDrawHull` | Bao lồi của tập điểm | 1 | 2 | 13 | **mới** |
| `\GraphDefineLattice`, `\GraphSolveLattice`, `\GraphDrawLattice` | Đa giác trên lưới nguyên | 1 | 1 | 8 | có, sẽ mở rộng |
| `\GraphDefineFarey`, `\GraphSolveFarey`, `\GraphDrawFarey` | Dãy Farey và cây Stern–Brocot | 2 | 3 | 5 | **mới** |
| `\GraphDefineTiling`, `\GraphSolveTiling`, `\GraphDrawTiling` | Lát bảng ô vuông | 1 | 5 | 8 | **mới** |
