# Changelog — fastgeo

## Chưa phát hành

### Vai trò riêng, nhãn khi hai trục khác đơn vị
- `\GeoDrawCircle` vẽ nét đường tròn bằng vai trò `geo.circle`; mọi chấm điểm dùng `geo.point`; dấu góc, góc vuông, đoạn bằng nhau, song song của `\GeoDrawMark` dùng `geo.mark`. Ba vai trò thừa kế `curve`, `point`, `line` nên hình và theme cũ không đổi; riêng hook `tc/draw/...` gắn theo tên vai trò cũ thì phải đổi tên.
- Trong `TCFigure` có `aspect`, nhãn độ dài, nhãn góc, nhãn bán kính, chữ của đường thẳng, cung, đường tròn, đa giác đứng cách nét đúng khoảng như khi hai trục cùng đơn vị. Vạch và mũi tên của dấu cũng giữ cỡ và vuông góc với đoạn. Hai khóa `radius`, `offset` của dấu tính theo đơn vị trục ngang.

### Chuẩn lệnh mới, bản làm thử (design-001)
- `Point`, `Line`, `Circle`, `Triangle`, `Transform` nhận nhiều kiểu nhập; khóa viết phải khớp đúng một kiểu, không khớp thì báo `no-form`.
- Khóa nhập nhận tên đối tượng (`through=A`, `triangle=T`), trường của đối tượng khác (`T.orthocenter`), tọa độ hoặc phương trình. Đỉnh đặt tên được ngay trong `points`.
- `Transform`: bỏ `target-obj` và `geo-params`, thay bằng `object`, `vector`, `center`, `angle`, `axis`, `ratio`; `kind` là khóa bắt buộc, đổi giá trị: `translation`, `rotation`, `line-reflection`, `point-reflection`, `glide-reflection`, `homothety`, `spiral`. Trục đối xứng là một đường thẳng. Khóa cũ báo lỗi kèm tên mới.
- `Circle`: hai đầu đường kính viết bằng `diameter`, không còn qua `points`; `points` là ba điểm.
- Đối tượng mới: `Arc` (cung, quạt, viên phân, vành khăn), `Measure` (khoảng cách, góc, phương tích, độ dài tiếp tuyến), `Relation` (mười bốn quan hệ, đúng hay sai và độ sai lệch).
- `Conic` nhận sáu kiểu nhập, cả hyperbol và parabol; `geo-params` đổi thành `semi-axes`, kèm `kind`. `Polygon` có đa giác đều, `vertices`, `centroid`.
- Không gian: `Point`, `Line`, `Transform`, `Measure`, `Relation` nhận tọa độ ba chiều; hai đối tượng mới `Plane`, `Sphere`; `Solid` là khối (tứ diện, hộp, chóp, lăng trụ, nón, trụ, đa diện lồi). `center-3d` bỏ, mặt cầu nay là `Sphere` với `center`. Cạnh khuất vẽ nét đứt; góc nhìn đổi bằng `camera`.
- `Theorem`: Desargues, Pappus, Pascal, Newton, Miquel, Monge, Poncelet, con bướm; `Locus`: quỹ tích và giá trị lớn nhất, nhỏ nhất của đại lượng phụ thuộc tham số.
- Mới: `\GeoDrawMark`, vẽ chung trong `TCFigure`, khóa vẽ `labels`, `label-position`, `fill`, `extent`, nhánh theo điều kiện `\TCIf`, `\GeoExport` ra tệp `json`, `csv` hoặc `tikz`.
- `TCFigure` có thêm `fit`, `figure-height`, `ticks`, `axis-labels`, `title`, `legend`, `camera`, `file`.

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
