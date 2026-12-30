# Changelog — fasttrig

## Chưa phát hành

### Chuẩn lệnh mới (design-001)
- `Angle`: nhiều góc một lúc (`angles`), tìm góc từ một giá trị (`ratio-name`, `value`), độ phút giây; hình trên trục sin, cos, tang, cotang; bảng giá trị.
- `Equation`: `range-spec` đổi thành `domain`; tự loại điểm không xác định (`excluded`), thêm `exclude`; nghiệm in dạng bội của pi. `status` là `solvable`, `none` hoặc `all`.
- `Transform`: chọn dạng bằng `form-of`; `left`, `right` để kiểm đẳng thức. `is-valid` nay nói đẳng thức có đúng không.
- `Wave`: nhận mọi hàm lượng giác thường gặp; tiệm cận, bảng dấu, nhiều hàm trên một hình; dao động, vòng quay, đo chiều cao.
- `Triangle`: viết tên cạnh và góc, cho ba đỉnh, trường hợp hai đáp số (`branch`), đường cao, trung tuyến, các đường tròn.
- Đối tượng mới: `Inequality`, `RootSet`, `Condition`.

### Sửa đổi (review-018 đợt 3)
- `\TrigPrint` in giá trị có căn thành căn thật (√3/2); có `decimals` thì in số thập phân.

### Sửa đổi (review-018 đợt 2)
- `Equation`: `range-spec` chọn khoảng cần tìm nghiệm, ví dụ `[-pi, pi)`; không khai thì vẫn là `[0, 2pi)`.
- `Triangle`: `angles` có tác dụng. Giải được cạnh–góc–cạnh và một cạnh với hai góc; chỗ chưa biết để trống.
- Bỏ khóa không có tác dụng: `op` ở `Angle`, `Equation`, `Transform`; `param` ở `Equation`.

### C-B2: vẽ đúng bài được nhập
- `Wave`: nhận `pi` và phân số trong biên độ, tần số, pha; vẽ đúng biểu thức trên một chu kỳ hoặc trên `range-spec`.
- `Triangle`: vẽ đúng ba cạnh, ghi độ dài và dấu góc vuông; kiểm đủ ba bất đẳng thức tam giác.
- `Angle`: hết chữ số lạ khi đọc góc dạng `5pi/6`; góc quá 360° vẽ bằng cung xoắn.

### Đối tượng
- `Angle`: `\TrigDefineAngle`, `\TrigSolveAngle`, `\TrigDrawAngle`.
- `Equation`: `\TrigDefineEquation`, `\TrigSolveEquation`.
- `Transform`: `\TrigDefineTransform`, `\TrigSolveTransform`.
- `Wave`: `\TrigDefineWave`, `\TrigSolveWave`, `\TrigDrawWave`.
- `Triangle`: `\TrigDefineTriangle`, `\TrigSolveTriangle`, `\TrigDrawTriangle`.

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
