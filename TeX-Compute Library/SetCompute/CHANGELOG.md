# Changelog — fastset

## Chưa phát hành

### Khóa bị bỏ (review-018 đợt 2)
- `RealSet`, `Logic`: bỏ `op`, vốn không có tác dụng. `Finite` vẫn dùng `op`.

### Đối tượng
- `Finite`: `\SetDefineFinite`, `\SetSolveFinite`, `\SetDrawFinite`.
- `RealSet`: `\SetDefineRealSet`, `\SetSolveRealSet`, `\SetDrawRealSet`.
- `Venn`: `\SetDefineVenn`, `\SetSolveVenn`, `\SetDrawVenn`.
- `Logic`: `\SetDefineLogic`, `\SetSolveLogic`.
- `Karnaugh`: `\SetDefineKarnaugh`, `\SetSolveKarnaugh`, `\SetDrawKarnaugh`.

### Sửa đổi (plan-014 C-B4)
- Bốn lệnh vẽ đọc dữ liệu của đối tượng; trước đây mỗi lệnh in một hình cố định.
- `Finite`: sơ đồ theo quan hệ thật của hai tập (giao nhau, rời, lồng), tô vùng kết quả; tích Descartes là lưới điểm. Quá hai tập báo `bad-input`.
- `RealSet`: đầu mút đặc thuộc tập, đầu mút rỗng không thuộc. Bỏ một hàm expl3 đã bị loại bỏ khi đọc cận.
- `Venn`: hai tập vẽ theo quan hệ thật; ghi số của từng vùng và phần ngoài.
- `Karnaugh`: bìa 2 đến 4 biến theo mã Gray, vòng nhóm kể cả nhóm quấn mép, hàm rút gọn ghi bên dưới. Minterm ngoài phạm vi và số biến ngoài 2–4 báo `bad-input`.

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
