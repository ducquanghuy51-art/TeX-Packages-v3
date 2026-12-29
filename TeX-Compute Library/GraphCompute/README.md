# fastgraph (GraphCompute)

Đồ thị, đường đi ngắn nhất, cây khung và đồ thị lưới.

## Đối tượng
- `Graph`: `\GraphDefineGraph`, `\GraphSolveGraph`, `\GraphDrawGraph` — Đồ thị: bảy cách nhập, ma trận, liên thông, phổ, tính phẳng.
- `Path`: `\GraphDefinePath`, `\GraphSolvePath`, `\GraphDrawPath` — Đường đi ngắn nhất và duyệt theo chiều rộng, chiều sâu.
- `Tree`: `\GraphDefineTree`, `\GraphSolveTree`, `\GraphDrawTree` — Cây khung nhỏ nhất, lớn nhất: Kruskal và Prim.
- `Circuit`: `\GraphDefineCircuit`, `\GraphSolveCircuit`, `\GraphDrawCircuit` — Chu trình Euler, Hamilton và bài toán người đưa thư.
- `Flow`: `\GraphDefineFlow`, `\GraphSolveFlow`, `\GraphDrawFlow` — Luồng cực đại, lát cắt nhỏ nhất, các đường đi rời nhau.
- `Matching`: `\GraphDefineMatching`, `\GraphSolveMatching`, `\GraphDrawMatching` — Cặp ghép lớn nhất, phủ đỉnh, điều kiện Hall.
- `Coloring`: `\GraphDefineColoring`, `\GraphSolveColoring`, `\GraphDrawColoring` — Tô màu đỉnh, tô màu cạnh, tô 5 màu, bài toán Ramsey.
- `Extremal`: `\GraphDefineExtremal`, `\GraphSolveExtremal`, `\GraphDrawExtremal` — Nhóm đầy đủ, tập độc lập, lát cắt lớn nhất, đồ thị con cấm.
- `Tournament`: `\GraphDefineTournament`, `\GraphSolveTournament`, `\GraphDrawTournament` — Giải đấu vòng tròn: điểm số, đường đi, chu trình qua mọi đội.
- `Lattice`: `\GraphDefineLattice`, `\GraphSolveLattice`, `\GraphDrawLattice` — Đa giác trên lưới nguyên: định lý Pick, đa thức Ehrhart, định lý Minkowski.
- `Hull`: `\GraphDefineHull`, `\GraphSolveHull`, `\GraphDrawHull` — Bao lồi của tập điểm, đường kính, bề rộng và đường tròn nhỏ nhất chứa các điểm.
- `Tiling`: `\GraphDefineTiling`, `\GraphSolveTiling`, `\GraphDrawTiling` — Lát bảng ô vuông bằng một loại quân, bất biến tô màu và căn của đơn vị.
- `Farey`: `\GraphDefineFarey`, `\GraphSolveFarey` — Dãy Farey, cây Stern–Brocot và bài toán đồng xu Frobenius.

## Tài liệu
- Chạy `l3build doc` trong `GraphCompute/` để dựng tài liệu đầy đủ.
