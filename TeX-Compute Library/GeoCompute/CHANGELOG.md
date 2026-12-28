# Changelog — fastgeo

## Chưa phát hành

### Sửa đổi (review-018 đợt 2)
- `Transform`: thêm khóa `kind` với bốn phép `translate` (mặc định), `rotate`, `reflect`, `homothety`; `center` và `matrix` nay có tác dụng thật; mỗi phép có hình riêng.
- `Point`: bỏ khóa `refs` và trường `barycentric`. Khóa không có tác dụng, trường luôn trống.

### Đối tượng
- `Point`: `\GeoDefinePoint`, `\GeoSolvePoint`, `\GeoDrawPoint`.
- `Line`: `\GeoDefineLine`, `\GeoSolveLine`, `\GeoDrawLine`.
- `Circle`: `\GeoDefineCircle`, `\GeoSolveCircle`, `\GeoDrawCircle`.
- `Triangle`: `\GeoDefineTriangle`, `\GeoSolveTriangle`, `\GeoDrawTriangle`.
- `Polygon`: `\GeoDefinePolygon`, `\GeoSolvePolygon`, `\GeoDrawPolygon`.
- `Conic`: `\GeoDefineConic`, `\GeoSolveConic`, `\GeoDrawConic`.
- `Transform`: `\GeoDefineTransform`, `\GeoSolveTransform`, `\GeoDrawTransform`.
- `Solid`: `\GeoDefineSolid`, `\GeoSolveSolid`, `\GeoDrawSolid`.

### Sửa đổi (plan-014 C-B3)
- Tám lệnh vẽ đọc dữ liệu của đối tượng; trước đây mỗi lệnh in một hình cố định. Khung hình, trục, lưới và chỗ đặt chữ tính theo dữ liệu.
- `Line` giải được `eq`; `slope` của đường thẳng đứng và `length` của đường cho bằng phương trình là `undefined` (trước là `0`).
- `Circle` nhận `points`: qua ba điểm, theo đường kính, hoặc tâm và một điểm.
- `Triangle` tính thật `angles`, `circumcenter`, `incenter`, `orthocenter`; ba điểm thẳng hàng báo `bad-input`.
- `Polygon` tính thật `is-convex`.
- `Conic`: `foci` theo tâm và trục lớn, `arc-length` là chu vi elip.
- Tọa độ nhận phân số và biểu thức.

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
