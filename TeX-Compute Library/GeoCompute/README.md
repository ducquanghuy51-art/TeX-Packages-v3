# fastgeo (GeoCompute)

Hình học phẳng và không gian (điểm, đường, tròn, tam giác, đa giác, conic, biến hình, khối).

## Đối tượng
- `Point`: `\GeoDefinePoint`, `\GeoSolvePoint`, `\GeoDrawPoint` — Điểm: tọa độ, dựng hình, giao điểm, điểm đặc biệt của tam giác.
- `Line`: `\GeoDefineLine`, `\GeoSolveLine`, `\GeoDrawLine` — Đường thẳng, đoạn thẳng, tia và vectơ, 12 kiểu nhập.
- `Circle`: `\GeoDefineCircle`, `\GeoSolveCircle`, `\GeoDrawCircle` — Đường tròn theo tâm, qua các điểm, theo phương trình hoặc gắn với tam giác.
- `Triangle`: `\GeoDefineTriangle`, `\GeoSolveTriangle`, `\GeoDrawTriangle` — Tam giác, số đo và các tâm đặc biệt.
- `Polygon`: `\GeoDefinePolygon`, `\GeoSolvePolygon`, `\GeoDrawPolygon` — Đa giác phẳng, diện tích có dấu và tính lồi.
- `Conic`: `\GeoDefineConic`, `\GeoSolveConic`, `\GeoDrawConic` — Elip, hyperbol, parabol, cung tròn và hình quạt.
- `Transform`: `\GeoDefineTransform`, `\GeoSolveTransform`, `\GeoDrawTransform` — Ảnh của điểm, đường thẳng, đường tròn hoặc tam giác qua bảy phép biến hình.
- `Solid`: `\GeoDefineSolid`, `\GeoSolveSolid`, `\GeoDrawSolid` — Hình học không gian (mặt phẳng, mặt cầu, khối đa diện).
- `Mark`: `\GeoDrawMark` — Dấu góc, góc vuông, đoạn bằng nhau, song song, độ dài, nhãn (chỉ vẽ).

## Vẽ chung một hình
Đặt nhiều lệnh `Draw` trong `\begin{TCFigure}[grid] ... \end{TCFigure}`; tên điểm đã đặt (`A = (0, 4)`) dùng lại được ở mọi lệnh.

## Tài liệu
- Chạy `l3build doc` trong `GeoCompute/` để dựng tài liệu đầy đủ.
