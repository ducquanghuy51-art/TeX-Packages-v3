# Changelog — fasttrig

## Chưa phát hành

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
