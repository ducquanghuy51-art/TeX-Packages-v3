# Changelog — faststat

## Chưa phát hành

### Chuẩn lệnh mới (design-001)
- `show=quartiles` của đường tần số tích lũy ghi nhãn ở đầu nét dóng, không bị nét đứt cắt; `decimals` làm tròn cả danh sách phân số.
- `Bivariate` là mẫu hai biến, tương quan và hồi quy; trước đây phần này nằm trong `Contingency`. `Contingency` chỉ còn bảng tần số hai chiều.
- Bỏ `RV`: biến ngẫu nhiên và phân phối nay ở `fastprob` (`\ProbSolveRV`, `\ProbSolveDistribution`).
- `Series` là đối tượng mới: số liệu theo thời gian hoặc theo nhãn.
- `Dataset` có 8 kiểu nhập (mẫu thô, bảng tần số, tần số tương đối, tích lũy, dãy cách đều, bảng, từ mẫu khác, từ mẫu ghép nhóm) và 15 phép `op`.
- `Grouped` có 8 kiểu nhập, thêm `mode` là mốt nội suy trong nhóm chứa mốt.
- Khóa `view` chọn kiểu hình; mẫu có mọi tần số bằng nhau thì `modes` là `undefined`.

### Khóa bị bỏ (review-018 đợt 2)
- `Dataset`: bỏ `op`, vốn không có tác dụng.

### Đối tượng
- `Dataset`: `\StatDefineDataset`, `\StatSolveDataset`, `\StatDrawDataset`.
- `Grouped`: `\StatDefineGrouped`, `\StatSolveGrouped`, `\StatDrawGrouped`.
- `Contingency`: `\StatDefineContingency`, `\StatSolveContingency`, `\StatDrawContingency`.

### Sửa đổi (plan-014 C-B4)
- Bốn lệnh vẽ đọc dữ liệu của đối tượng; trước đây mỗi lệnh in một hình cố định.
- `Dataset` nhận `weights` (tần số nguyên); hình là chấm chồng và biểu đồ hộp, ngoại lệ là chấm rỗng.
- `Grouped`: `modal-class` theo mật độ khi lớp không đều; histogram dùng tần số khi lớp đều, mật độ khi không đều. Lớp chồng nhau hoặc tổng tần số bằng 0 báo `bad-input`.
- `Contingency` nhận `counts`, tính `row-totals`, `col-totals` và thống kê theo bảng; đại lượng không xác định là `undefined` (trước là `0`).
- `RV`: thêm `kind=discrete` với bảng phân phối; `query-prob` tính P(X=a) hoặc P(a≤X≤b) theo `x-vals`, là `undefined` khi không hỏi (trước luôn là `0`).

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
