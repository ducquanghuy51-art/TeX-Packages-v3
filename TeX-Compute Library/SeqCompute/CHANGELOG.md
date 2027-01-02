# Changelog — fastseq

## Chưa phát hành

### Hình mạng nhện
- Đường `y = x` dùng vai trò `plot.identity`, các bậc dùng `plot.cobweb`; hình vẫn như cũ.
- `show=none` bỏ chấm và nhãn của số hạng đầu; ghi thêm được, như `show={none, arrows}`.
- Trong `TCFigure`, đường cong vẽ hết khung của hình; tên trục chỉ hiện khi hình có `axes`.

### Chuẩn lệnh mới (design-001)
- `Progression`: tìm cấp số từ hai điều kiện (`given`), chèn số (`between`, `insert`), nhận dạng dãy và tìm tham số (`terms`, `param`), lời giải (`steps`); hình lồng nhau, bóng nảy, bảng. `fraction` chuyển sang `Decimal`, tổng vô hạn là `infinite-sum`.
- `Formula`: truy hồi viết như sách, `recurrence={u_(n+1) = u_n/2 + 3}`, thay cho biến `u`, `v` trong `expr`; dãy dựng từ dãy khác (`sequence`, `op`); `where`, `epsilon`; dạng giới hạn, tính tăng giảm, công thức tổng quát, điểm cố định; hình mạng nhện và bảng.
- `Sum`: `lo`, `hi`, `target` đổi thành `lower`, `upper`, `threshold`; thêm công thức của tổng, tổng vô hạn. Bỏ `\SeqDrawSum`: tổng vẽ bằng `\SeqDrawProgression` với `show=sum`, hoặc `\SeqDrawFormula` của dãy `op=partial-sum`.
- Đối tượng mới: `Induction`, `Decimal`, `Plans`.
- `Finance`: đơn vị kì và lãi suất, nhập lãi, lạm phát, đầu kì hay cuối kì, làm tròn, trả gốc đều, bài toán tìm ngược; `kind=annuity` nay là rút dần, gửi góp là `kind=savings`; hình cơ cấu, dòng tiền, bảng trả góp.

### Khóa bị bỏ (review-018 đợt 2)
- `Formula`: bỏ `op`, vốn không có tác dụng.

### Đối tượng
- `Progression`: `\SeqDefineProgression`, `\SeqSolveProgression`, `\SeqDrawProgression`.
- `Formula`: `\SeqDefineFormula`, `\SeqSolveFormula`, `\SeqDrawFormula`.
- `Sum`: `\SeqDefineSum`, `\SeqSolveSum`, `\SeqDrawSum`.
- `Finance`: `\SeqDefineFinance`, `\SeqSolveFinance`, `\SeqDrawFinance`.

### Sửa đổi (plan-014 C-B4)
- Bốn lệnh vẽ đọc dữ liệu của đối tượng; trước đây mỗi lệnh in một hình cố định. Dãy là các điểm có đường gióng; tổng riêng và tài chính là các cột, vạch ngang trên cột là tiền gốc hoặc tiền đã nộp.
- `Progression` nhận `terms`: suy số hạng đầu, công sai hoặc công bội, `n`. Dãy không đúng loại cho `undefined`. `fraction` là tổng vô hạn của cấp số nhân khi |q| < 1, ngược lại `undefined` (trước luôn là `0`).
- `Formula`: `init` cho dãy truy hồi (biến `u` là số hạng trước, `v` là số hạng trước nữa); `limit` và `converges` tính thật bằng số (trước luôn là `0`, `false`).
- `n` và `periods` nhỏ hơn 1 báo `bad-input`.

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
