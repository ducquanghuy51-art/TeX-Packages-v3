# Changelog — fastgraph

## Chưa phát hành

### Chuẩn lệnh mới (design-001)
- `Graph` dựng từ cạnh, ma trận, họ đồ thị (`family`), mã Prüfer, tập điểm, dãy bậc, hoặc từ đồ thị khác qua `op`; vẽ theo tám cách xếp đỉnh (`layout`) hoặc tự đặt chỗ (`positions`); `colors-from` tô theo phép tô màu đã giải.
- `Path` chỉ còn đường đi và phép duyệt; `target-node` đổi thành `target`; thêm `view=table`. `Tree` chỉ còn cây khung (Kruskal, Prim).
- Đối tượng mới, tách từ `Path` và `Tree` cũ hoặc khôi phục từ gói cũ: `Circuit`, `Flow`, `Matching`, `Coloring`, `Extremal`, `Tournament`.
- `Lattice` nay nhận các đỉnh của đa giác theo thứ tự (lồi hay lõm), có danh sách điểm nguyên trong và trên biên, đa thức Ehrhart, định lý Minkowski. Bao lồi (`hull`, `count`) chuyển sang đối tượng riêng `Hull`.
- `Hull` là đối tượng mới: bao lồi bằng ba thuật toán, chu vi, đường kính, bề rộng, đường tròn nhỏ nhất, cặp đối cực.
- `Tiling` là đối tượng mới: tìm cách lát bảng hoặc chỉ ra bất biến cản trở (tô bàn cờ, căn của đơn vị).
- `Farey` là đối tượng mới: dãy Farey, cây Stern–Brocot, bài toán đồng xu Frobenius.

### Khóa bị bỏ (review-018 đợt 2)
- Bỏ các khóa không có tác dụng: `op` ở cả bốn đối tượng, `prufer` ở `Tree`, `n` ở `Lattice`.

### Đối tượng
- `Graph`: `\GraphDefineGraph`, `\GraphSolveGraph`, `\GraphDrawGraph`.
- `Path`: `\GraphDefinePath`, `\GraphSolvePath`, `\GraphDrawPath`.
- `Tree`: `\GraphDefineTree`, `\GraphSolveTree`, `\GraphDrawTree`.
- `Lattice`: `\GraphDefineLattice`, `\GraphSolveLattice`, `\GraphDrawLattice`.

### Sửa đổi (plan-014 C-B3)
- Bốn lệnh vẽ đọc dữ liệu của đối tượng; trước đây mỗi lệnh in một hình cố định. Đỉnh xếp trên vòng tròn ít cạnh cắt nhau (đồ thị hai phía đầy đủ: hai hàng), trọng số nằm trên cạnh và tránh nhau, đường đi và cây khung tô nổi.
- `Path` tính thật `max-flow` (trọng số là sức chứa) và `matching-size`; thiếu `source` hoặc `target-node` thì lấy đỉnh đầu hoặc đỉnh cuối.
- `Tree` tính thật `has-hamilton`, `cycle`, `chromatic`, `colors`.
- Cạnh viết sai, khuyên, và trọng số không nguyên báo `bad-input`.

### Cổng
| Cổng | Kết quả |
| :--- | :--- |
| G1 | oracle 100% `--self-test` + `oracle.py` đạt |
| G2 | nạp ≤ 0,5s |
| G3 | không chậm hơn gói cũ |
| G4 | có mốc `bench/solve.tex` |
| G5–G7 | đang chạy xác minh toàn bộ CI trên nhánh `rebuild` |

### Lệnh cũ bỏ hoặc hoãn
| Lệnh cũ | Kết luận | Lý do |
| :--- | :--- | :--- |
| Các lệnh giải từng bước / in bảng / đề thi | bỏ | trình bày và sư phạm (plan-010 §6.3) |
| Các lệnh tiện ích workspace/theme | lõi | dùng lệnh chung của `tccore` |
