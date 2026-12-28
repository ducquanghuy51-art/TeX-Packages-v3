# Changelog — fastfunc

## Chưa phát hành

### Sửa đổi (review-018 đợt 3)
- `ODE`: `lower-bound` khác hoành độ của `init-point` thì báo `bad-input`; trước đây bị bỏ qua.

### C-B2: giải và vẽ đúng bài được nhập
- `Function`: tìm nghiệm, cực trị, điểm thủng, tiệm cận đứng/ngang/xiên trên `range-spec` (mặc định `[-5, 5]`); trước đây nhầm cực là nghiệm và luôn bỏ trống tiệm cận. Hình tự chọn khung, cắt đường cong tại tiệm cận đứng.
- `Calculus`: thêm `tangent`, `taylor` (`order` tới 8); `limit` tính được dạng `0/0`; trả thêm `points` và `line`.
- `Curve`: đọc mọi phương trình bậc hai (kể cả có `xy`) và đường tham số `x-expr`, `y-expr`, `t-range`; `path` và `analysis` có nội dung thật. Phương trình không phải conic báo `bad-input`.
- `ODE`: vẽ nghiệm đã giải, không còn hình cố định; phương trình hỏng báo `bad-input`.

### Trường bị bỏ
- `Function`: bỏ `differentiability`. Trường này luôn trả `smooth`, kể cả với hàm có góc như |x|.
- `Function`: bỏ `inverse`, `param-condition`; `Curve`: bỏ `intersections`, `line-relation`. Bốn trường này luôn trống hoặc luôn là `none`.

### Thêm mới (review-018 đợt 2)
- `Calculus`: `op=concavity` tìm điểm uốn nằm giữa `lower-bound` và `upper-bound` (mặc định −5 và 5), trả ở `inflections`; hình đánh dấu các điểm đó.

### Đối tượng
- `Function`: `\CalcDefineFunction`, `\CalcSolveFunction`, `\CalcDrawFunction`.
- `Calculus`: `\CalcDefineCalculus`, `\CalcSolveCalculus`, `\CalcDrawCalculus`.
- `Curve`: `\CalcDefineCurve`, `\CalcSolveCurve`, `\CalcDrawCurve`.
- `ODE`: `\CalcDefineODE`, `\CalcSolveODE`, `\CalcDrawODE`.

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
