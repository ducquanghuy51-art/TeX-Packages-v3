# fastgeo (GeoCompute)

Hình học phẳng và không gian (điểm, đường, tròn, tam giác, đa giác, conic, biến hình, khối).

## Đối tượng
- `Point`: `\GeoDefinePoint`, `\GeoSolvePoint`, `\GeoDrawPoint` — Điểm trong mặt phẳng hoặc không gian: tọa độ, dựng hình, giao điểm, điểm đặc biệt của tam giác.
- `Line`: `\GeoDefineLine`, `\GeoSolveLine`, `\GeoDrawLine` — Đường thẳng, đoạn thẳng, tia và vectơ.
- `Circle`: `\GeoDefineCircle`, `\GeoSolveCircle`, `\GeoDrawCircle` — Đường tròn theo tâm, qua các điểm, theo phương trình hoặc gắn với tam giác.
- `Arc`: `\GeoDefineArc`, `\GeoSolveArc`, `\GeoDrawArc` — Cung tròn, hình quạt, hình viên phân, hình vành khăn.
- `Triangle`: `\GeoDefineTriangle`, `\GeoSolveTriangle`, `\GeoDrawTriangle` — Tam giác, số đo và các tâm đặc biệt.
- `Polygon`: `\GeoDefinePolygon`, `\GeoSolvePolygon`, `\GeoDrawPolygon` — Đa giác phẳng, kể cả đa giác đều: đỉnh, diện tích, trọng tâm, tính lồi.
- `Conic`: `\GeoDefineConic`, `\GeoSolveConic`, `\GeoDrawConic` — Elip, hyperbol, parabol: tâm, tiêu điểm, đường chuẩn, tiệm cận, phương trình.
- `Transform`: `\GeoDefineTransform`, `\GeoSolveTransform`, `\GeoDrawTransform` — Ảnh của điểm, đường, đường tròn, đa giác, conic, mặt phẳng, mặt cầu, khối qua một phép biến hình.
- `Plane`: `\GeoDefinePlane`, `\GeoSolvePlane`, `\GeoDrawPlane` — Mặt phẳng trong không gian.
- `Sphere`: `\GeoDefineSphere`, `\GeoSolveSphere`, `\GeoDrawSphere` — Mặt cầu.
- `Solid`: `\GeoDefineSolid`, `\GeoSolveSolid`, `\GeoDrawSolid` — Khối trong không gian: đa diện lồi, nón, trụ.
- `Measure`: `\GeoDefineMeasure`, `\GeoSolveMeasure` — Khoảng cách, góc, phương tích, độ dài tiếp tuyến giữa các đối tượng.
- `Relation`: `\GeoDefineRelation`, `\GeoSolveRelation` — Kiểm tra một quan hệ hình học là đúng hay sai.
- `Mark`: `\GeoDrawMark` — Dấu trên hình: góc, góc vuông, đoạn bằng nhau, song song, độ dài, nhãn.
- `Theorem`: `\GeoDefineTheorem`, `\GeoSolveTheorem`, `\GeoDrawTheorem` — Đường, điểm, đường tròn của một cấu hình nhiều điểm: Desargues, Pappus, Pascal, Newton, Miquel, Monge, Poncelet, con bướm.
- `Locus`: `\GeoDefineLocus`, `\GeoSolveLocus`, `\GeoDrawLocus` — Điểm phụ thuộc tham số: quỹ tích, giá trị lớn nhất hoặc nhỏ nhất.

## Vẽ chung một hình
Đặt nhiều lệnh `Draw` trong `\begin{TCFigure}[grid] ... \end{TCFigure}`; tên điểm đã đặt (`A = (0, 4)`) dùng lại được ở mọi lệnh.

Khóa của `TCFigure`: `window` hoặc `fit` (chọn khung), `padding`, `figure-width`, `figure-height`, `grid`, `axes`, `ticks`, `axis-labels`, `title`, `legend={c: đường tròn}`, `camera`, và `file` (ghi mã TikZ của hình ra tệp).

## Tài liệu
- Chạy `l3build doc` trong `GeoCompute/` để dựng tài liệu đầy đủ.
