# Phụ lục B. Gói tính toán hiện nay: mọi lệnh, khóa, giá trị, trường

*Minh họa*: web có ví dụ hoặc hình dùng tới nó. Trường tính là có khi ví dụ in nó ra bằng `Print` hoặc `Val`.

| Gói | Lệnh | Khóa | Giá trị lựa chọn | Trường |
| :--- | :--- | :--- | :--- | :--- |
| fastfunc | 9 / 20 | 16 / 18 | 6 / 14 | 5 / 18 |
| fastgeo | 17 / 32 | 16 / 16 | 3 / 4 | 12 / 35 |
| fastgraph | 9 / 20 | 8 / 8 | 0 / 0 | 8 / 22 |
| fastlinalg | 9 / 21 | 16 / 27 | 3 / 18 | 10 / 42 |
| fastprob | 19 / 36 | 39 / 56 | 7 / 18 | 19 / 82 |
| fastsample | 3 / 11 | 2 / 2 | 0 / 0 | 3 / 3 |
| fastseq | 9 / 20 | 16 / 18 | 5 / 6 | 6 / 19 |
| fastset | 11 / 22 | 11 / 11 | 4 / 7 | 6 / 25 |
| faststat | 9 / 20 | 9 / 12 | 1 / 2 | 10 / 32 |
| fasttrig | 10 / 21 | 8 / 9 | 2 / 2 | 12 / 27 |
| Cộng | 105 / 223 | 141 / 177 | 31 / 71 | 91 / 305 |

## `fastfunc`

Lệnh dùng chung của gói:

| Lệnh | Khóa | Minh họa |
| :--- | :--- | :--- |
| `\CalcSetup` | decimals, number, locale, on-error | **chưa** |
| `\CalcGet` | from, into, on-error, locale | **chưa** |
| `\CalcPrint` | from, decimals, locale, preset, on-error | có |
| `\CalcClear` | id, all, on-error, locale | **chưa** |
| `\CalcShow` | id, command, on-error, locale | **chưa** |
| `\CalcExport` | id, on-error, locale | **chưa** |
| `\CalcVal` | {id.trường} | **chưa** |
| `\begin{CalcScope}` | như Setup | **chưa** |

### `Function`: Hàm số một biến, miền xác định, đối xứng, tiệm cận và cực trị

2 ví dụ có số liệu, 2 hình thêm.

| Lệnh | Khóa chung | Minh họa |
| :--- | :--- | :--- |
| `\CalcDefineFunction` | id, locale, on-error, preset | **chưa** |
| `\CalcSolveFunction` | id, limit, locale, on-error, preset | có |
| `\CalcDrawFunction` | id, theme, style, locale, on-error, preset | có |

| Khóa | Của lệnh | Nghĩa | Kiểu hoặc giá trị | Minh họa |
| :--- | :--- | :--- | :--- | :--- |
| `expr` bắt buộc | Solve | công thức của hàm số theo x | chữ | có |
| `range-spec` | Solve | khoảng x dùng để khảo sát và vẽ, mặc định từ -5 đến 5 | chữ | **chưa** |
| `param` | Solve | hoành độ cần tính giá trị hàm số, mặc định 0 | chữ | **chưa** |

| Trường kết quả | Nghĩa | Minh họa |
| :--- | :--- | :--- |
| `value` | giá trị hàm số tại param | **chưa** |
| `domain` | tập xác định; R là mọi số thực | **chưa** |
| `symmetry` | chẵn (even), lẻ (odd) hoặc không (none) | **chưa** |
| `continuity` | liên tục (continuous) hoặc có điểm gián đoạn (discontinuous) trên khoảng khảo sát | **chưa** |
| `roots` | các nghiệm trên khoảng khảo sát | có |
| `extrema` | các điểm cực trị | **chưa** |
| `asymptotes` | các đường tiệm cận | có |

### `Calculus`: Giới hạn, đạo hàm, tiếp tuyến, Taylor, tích phân và điểm uốn

3 ví dụ có số liệu, 3 hình thêm.

| Lệnh | Khóa chung | Minh họa |
| :--- | :--- | :--- |
| `\CalcDefineCalculus` | id, locale, on-error, preset | **chưa** |
| `\CalcSolveCalculus` | id, limit, locale, on-error, preset | có |
| `\CalcDrawCalculus` | id, theme, style, locale, on-error, preset | có |

| Khóa | Của lệnh | Nghĩa | Kiểu hoặc giá trị | Minh họa |
| :--- | :--- | :--- | :--- | :--- |
| `func` bắt buộc | Solve | công thức của hàm số theo x | chữ | có |
| `op` | Solve | Phép toán cần thực hiện | `deriv`, `tangent` (chưa), `limit`, `taylor`, `area`, `concavity` | có |
| `eval-at` | Solve | điểm cần tính đạo hàm, giới hạn hoặc khai triển | số thực | có |
| `lower-bound` | Solve | cận dưới của diện tích, hoặc đầu trái của khoảng tìm điểm uốn (mặc định -5) | số thực | có |
| `upper-bound` | Solve | cận trên của diện tích, hoặc đầu phải của khoảng tìm điểm uốn (mặc định 5) | số thực | có |
| `order` | Solve | bậc của khai triển Taylor, dùng với op=taylor | `1` (chưa), `2` (chưa), `3` (chưa), `4`, `5` (chưa), `6` (chưa), `7` (chưa), `8` (chưa) | có |

| Trường kết quả | Nghĩa | Minh họa |
| :--- | :--- | :--- |
| `result` | kết quả của phép tính: hệ số góc, giới hạn, giá trị, tích phân hoặc số điểm uốn | có |
| `expr` | đa thức Taylor khi op=taylor; các phép khác trả lại công thức đã cho | **chưa** |
| `points` | điểm trên đồ thị ứng với eval-at, hoặc các điểm uốn | **chưa** |
| `line` | phương trình tiếp tuyến | **chưa** |
| `inflections` | các điểm uốn, có khi op=concavity | có |

### `Curve`: Đường cong tham số, cực, hàm ẩn, conic và spline

1 ví dụ có số liệu, 3 hình thêm.

| Lệnh | Khóa chung | Minh họa |
| :--- | :--- | :--- |
| `\CalcDefineCurve` | id, locale, on-error, preset | **chưa** |
| `\CalcSolveCurve` | id, limit, locale, on-error, preset | có |
| `\CalcDrawCurve` | id, theme, style, locale, on-error, preset | có |

| Khóa | Của lệnh | Nghĩa | Kiểu hoặc giá trị | Minh họa |
| :--- | :--- | :--- | :--- | :--- |
| `eq` bắt buộc | Solve | phương trình đường cong bậc hai theo x và y | danh sách chữ | có |
| `x-expr` | Solve | hoành độ x(t), dùng cho đường tham số | biểu thức | có |
| `y-expr` | Solve | tung độ y(t), dùng cho đường tham số | biểu thức | có |
| `t-range` | Solve | Khoảng tham số t | chữ | có |

| Trường kết quả | Nghĩa | Minh họa |
| :--- | :--- | :--- |
| `path` | các điểm dùng để vẽ | **chưa** |
| `conic-type` | loại đường: ellipse, hyperbola, parabola, line hoặc parametric | **chưa** |
| `analysis` | tâm và bán trục, hoặc đỉnh của parabol | **chưa** |

### `ODE`: Phương trình vi phân thường (Euler / Runge-Kutta)

1 ví dụ có số liệu, 3 hình thêm.

| Lệnh | Khóa chung | Minh họa |
| :--- | :--- | :--- |
| `\CalcDefineODE` | id, locale, on-error, preset | **chưa** |
| `\CalcSolveODE` | id, limit, locale, on-error, preset | có |
| `\CalcDrawODE` | id, theme, style, locale, on-error, preset | có |

| Khóa | Của lệnh | Nghĩa | Kiểu hoặc giá trị | Minh họa |
| :--- | :--- | :--- | :--- | :--- |
| `eq` bắt buộc | Solve | phương trình dạng y' = biểu thức theo x và y | danh sách chữ | có |
| `init-point` | Solve | Điểm điều kiện ban đầu (x0, y0) cho PTVP | điểm | có |
| `lower-bound` | Solve | x bắt đầu; phải bằng hoành độ của init-point, có thể bỏ trống | số thực | có |
| `upper-bound` | Solve | x kết thúc | số thực | có |
| `step-size` | Solve | Bước tính số cho PTVP | số thực | có |

| Trường kết quả | Nghĩa | Minh họa |
| :--- | :--- | :--- |
| `points` | các điểm của đường nghiệm số | **chưa** |
| `final-value` | giá trị y tại x cuối | có |
| `status` | luôn là ok; bài không giải được thì báo lỗi và không có kết quả | **chưa** |

## `fastgeo`

Lệnh dùng chung của gói:

| Lệnh | Khóa | Minh họa |
| :--- | :--- | :--- |
| `\GeoSetup` | decimals, number, locale, on-error | **chưa** |
| `\GeoGet` | from, into, on-error, locale | **chưa** |
| `\GeoPrint` | from, decimals, locale, preset, on-error | có |
| `\GeoClear` | id, all, on-error, locale | **chưa** |
| `\GeoShow` | id, command, on-error, locale | **chưa** |
| `\GeoExport` | id, on-error, locale | **chưa** |
| `\GeoVal` | {id.trường} | **chưa** |
| `\begin{GeoScope}` | như Setup | **chưa** |

### `Point`: Điểm trong mặt phẳng, trung điểm, khoảng cách tới gốc

1 ví dụ có số liệu, 3 hình thêm.

| Lệnh | Khóa chung | Minh họa |
| :--- | :--- | :--- |
| `\GeoDefinePoint` | id, locale, on-error, preset | **chưa** |
| `\GeoSolvePoint` | id, limit, locale, on-error, preset | có |
| `\GeoDrawPoint` | id, theme, style, locale, on-error, preset | có |

| Khóa | Của lệnh | Nghĩa | Kiểu hoặc giá trị | Minh họa |
| :--- | :--- | :--- | :--- | :--- |
| `coords` bắt buộc | Solve | Tọa độ điểm trong mặt phẳng | điểm | có |

| Trường kết quả | Nghĩa | Minh họa |
| :--- | :--- | :--- |
| `x` | hoành độ | **chưa** |
| `y` | tung độ | **chưa** |
| `distance` | khoảng cách tới gốc tọa độ | có |
| `midpoint` | trung điểm của đoạn nối với gốc tọa độ | **chưa** |

### `Line`: Đường thẳng, đoạn thẳng, tia và vectơ

1 ví dụ có số liệu, 3 hình thêm.

| Lệnh | Khóa chung | Minh họa |
| :--- | :--- | :--- |
| `\GeoDefineLine` | id, locale, on-error, preset | **chưa** |
| `\GeoSolveLine` | id, limit, locale, on-error, preset | có |
| `\GeoDrawLine` | id, theme, style, locale, on-error, preset | có |

| Khóa | Của lệnh | Nghĩa | Kiểu hoặc giá trị | Minh họa |
| :--- | :--- | :--- | :--- | :--- |
| `points` | Solve | hai điểm của đường thẳng | danh sách điểm | có |
| `eq` | Solve | phương trình đường thẳng, dùng thay cho hai điểm | danh sách chữ | có |

| Trường kết quả | Nghĩa | Minh họa |
| :--- | :--- | :--- |
| `a` | hệ số a trong ax + by + c = 0 | **chưa** |
| `b` | hệ số b | **chưa** |
| `c` | hệ số c | **chưa** |
| `slope` | hệ số góc | có |
| `length` | khoảng cách giữa hai điểm đã cho | có |
| `angle` | góc nghiêng, tính bằng độ | **chưa** |

### `Circle`: Đường tròn theo tâm và bán kính hoặc qua các điểm; phương tích của gốc tọa độ

1 ví dụ có số liệu, 3 hình thêm.

| Lệnh | Khóa chung | Minh họa |
| :--- | :--- | :--- |
| `\GeoDefineCircle` | id, locale, on-error, preset | **chưa** |
| `\GeoSolveCircle` | id, limit, locale, on-error, preset | có |
| `\GeoDrawCircle` | id, theme, style, locale, on-error, preset | có |

| Khóa | Của lệnh | Nghĩa | Kiểu hoặc giá trị | Minh họa |
| :--- | :--- | :--- | :--- | :--- |
| `center` | Solve | tâm đường tròn | điểm | có |
| `radius` | Solve | bán kính | số thực | có |
| `points` | Solve | ba điểm trên đường tròn, hoặc hai đầu đường kính | danh sách điểm | có |

| Trường kết quả | Nghĩa | Minh họa |
| :--- | :--- | :--- |
| `center` | tâm | có |
| `radius` | bán kính | có |
| `area` | diện tích hình tròn | **chưa** |
| `circumference` | chu vi | **chưa** |
| `power` | phương tích của gốc tọa độ | **chưa** |

### `Triangle`: Tam giác và các tâm đặc biệt

1 ví dụ có số liệu, 3 hình thêm.

| Lệnh | Khóa chung | Minh họa |
| :--- | :--- | :--- |
| `\GeoDefineTriangle` | id, locale, on-error, preset | **chưa** |
| `\GeoSolveTriangle` | id, limit, locale, on-error, preset | có |
| `\GeoDrawTriangle` | id, theme, style, locale, on-error, preset | có |

| Khóa | Của lệnh | Nghĩa | Kiểu hoặc giá trị | Minh họa |
| :--- | :--- | :--- | :--- | :--- |
| `points` bắt buộc | Solve | ba đỉnh A, B, C | danh sách điểm | có |

| Trường kết quả | Nghĩa | Minh họa |
| :--- | :--- | :--- |
| `area` | diện tích | có |
| `perimeter` | chu vi | **chưa** |
| `sides` | độ dài BC, CA, AB | **chưa** |
| `angles` | góc A, B, C, tính bằng độ | **chưa** |
| `circumcenter` | tâm đường tròn ngoại tiếp | **chưa** |
| `incenter` | tâm đường tròn nội tiếp | **chưa** |
| `orthocenter` | trực tâm | **chưa** |
| `centroid` | trọng tâm | có |

### `Polygon`: Đa giác phẳng, diện tích có dấu và tính lồi

1 ví dụ có số liệu, 3 hình thêm.

| Lệnh | Khóa chung | Minh họa |
| :--- | :--- | :--- |
| `\GeoDefinePolygon` | id, locale, on-error, preset | **chưa** |
| `\GeoSolvePolygon` | id, limit, locale, on-error, preset | có |
| `\GeoDrawPolygon` | id, theme, style, locale, on-error, preset | có |

| Khóa | Của lệnh | Nghĩa | Kiểu hoặc giá trị | Minh họa |
| :--- | :--- | :--- | :--- | :--- |
| `points` bắt buộc | Solve | các đỉnh, theo thứ tự đi quanh hình | danh sách điểm | có |

| Trường kết quả | Nghĩa | Minh họa |
| :--- | :--- | :--- |
| `area` | diện tích | có |
| `signed-area` | diện tích có dấu: dương khi đi ngược chiều kim đồng hồ | **chưa** |
| `perimeter` | chu vi | **chưa** |
| `is-convex` | đa giác có lồi không | **chưa** |

### `Conic`: Elip theo tâm và hai bán trục: tâm sai, tiêu điểm, diện tích, chu vi

1 ví dụ có số liệu, 3 hình thêm.

| Lệnh | Khóa chung | Minh họa |
| :--- | :--- | :--- |
| `\GeoDefineConic` | id, locale, on-error, preset | **chưa** |
| `\GeoSolveConic` | id, limit, locale, on-error, preset | có |
| `\GeoDrawConic` | id, theme, style, locale, on-error, preset | có |

| Khóa | Của lệnh | Nghĩa | Kiểu hoặc giá trị | Minh họa |
| :--- | :--- | :--- | :--- | :--- |
| `center` | Solve | tâm elip | điểm | có |
| `geo-params` | Solve | hai bán trục, theo phương x rồi phương y | danh sách số thực | có |

| Trường kết quả | Nghĩa | Minh họa |
| :--- | :--- | :--- |
| `eccentricity` | tâm sai | có |
| `foci` | hai tiêu điểm | **chưa** |
| `area` | diện tích | **chưa** |
| `arc-length` | chu vi | **chưa** |

### `Transform`: Ảnh của một điểm qua phép tịnh tiến, quay, đối xứng hoặc vị tự

3 ví dụ có số liệu, 6 hình thêm.

| Lệnh | Khóa chung | Minh họa |
| :--- | :--- | :--- |
| `\GeoDefineTransform` | id, locale, on-error, preset | **chưa** |
| `\GeoSolveTransform` | id, limit, locale, on-error, preset | có |
| `\GeoDrawTransform` | id, theme, style, locale, on-error, preset | có |

| Khóa | Của lệnh | Nghĩa | Kiểu hoặc giá trị | Minh họa |
| :--- | :--- | :--- | :--- | :--- |
| `target-obj` bắt buộc | Solve | điểm cần biến hình | chữ | có |
| `kind` | Solve | phép biến hình: tịnh tiến (translate, mặc định), quay (rotate), đối xứng (reflect) hoặc vị tự (homothety) | `translate` (chưa), `rotate`, `reflect`, `homothety` | có |
| `geo-params` | Solve | vectơ tịnh tiến; góc quay tính bằng độ; tỉ số vị tự; hoặc ba hệ số a, b, c của trục đối xứng ax + by + c = 0. Đối xứng tâm thì bỏ trống | danh sách số thực | có |
| `center` | Solve | tâm quay, tâm vị tự hoặc tâm đối xứng, mặc định gốc tọa độ | điểm | có |

| Trường kết quả | Nghĩa | Minh họa |
| :--- | :--- | :--- |
| `image` | điểm ảnh | có |
| `matrix` | phần tuyến tính của phép biến hình: bốn phần tử của ma trận 2×2, theo hàng | **chưa** |

### `Solid`: Mặt cầu: thể tích và diện tích

1 ví dụ có số liệu, 3 hình thêm.

| Lệnh | Khóa chung | Minh họa |
| :--- | :--- | :--- |
| `\GeoDefineSolid` | id, locale, on-error, preset | **chưa** |
| `\GeoSolveSolid` | id, limit, locale, on-error, preset | có |
| `\GeoDrawSolid` | id, theme, style, locale, on-error, preset | có |

| Khóa | Của lệnh | Nghĩa | Kiểu hoặc giá trị | Minh họa |
| :--- | :--- | :--- | :--- | :--- |
| `center-3d` | Solve | Tâm trong không gian 3D | danh sách số thực | có |
| `radius` | Solve | Bán kính đường tròn hoặc mặt cầu | số thực | có |

| Trường kết quả | Nghĩa | Minh họa |
| :--- | :--- | :--- |
| `volume` | thể tích khối cầu | có |
| `surface-area` | diện tích mặt cầu | có |

## `fastgraph`

Lệnh dùng chung của gói:

| Lệnh | Khóa | Minh họa |
| :--- | :--- | :--- |
| `\GraphSetup` | decimals, number, locale, on-error | **chưa** |
| `\GraphGet` | from, into, on-error, locale | **chưa** |
| `\GraphPrint` | from, decimals, locale, preset, on-error | có |
| `\GraphClear` | id, all, on-error, locale | **chưa** |
| `\GraphShow` | id, command, on-error, locale | **chưa** |
| `\GraphExport` | id, on-error, locale | **chưa** |
| `\GraphVal` | {id.trường} | **chưa** |
| `\begin{GraphScope}` | như Setup | **chưa** |

### `Graph`: Đồ thị có hướng/vô hướng, phân tích bậc, liên thông và duyệt BFS/DFS

1 ví dụ có số liệu, 3 hình thêm.

| Lệnh | Khóa chung | Minh họa |
| :--- | :--- | :--- |
| `\GraphDefineGraph` | id, locale, on-error, preset | **chưa** |
| `\GraphSolveGraph` | id, limit, locale, on-error, preset | có |
| `\GraphDrawGraph` | id, theme, style, locale, on-error, preset | có |

| Khóa | Của lệnh | Nghĩa | Kiểu hoặc giá trị | Minh họa |
| :--- | :--- | :--- | :--- | :--- |
| `vertices` | Solve | Danh sách đỉnh của đồ thị | danh sách chữ | có |
| `edges` | Solve | danh sách cạnh, viết A-B:trọng số | danh sách chữ | có |
| `directed` | Solve | Đồ thị có hướng hay vô hướng | true, false | có |

| Trường kết quả | Nghĩa | Minh họa |
| :--- | :--- | :--- |
| `num-v` | số đỉnh | có |
| `num-e` | số cạnh | có |
| `degrees` | bậc của từng đỉnh | **chưa** |
| `components` | số thành phần liên thông | **chưa** |
| `is-connected` | đồ thị có liên thông không | **chưa** |
| `order` | thứ tự duyệt theo chiều rộng từ đỉnh đầu | **chưa** |

### `Path`: Đường đi ngắn nhất, luồng cực đại và cặp ghép

1 ví dụ có số liệu, 3 hình thêm.

| Lệnh | Khóa chung | Minh họa |
| :--- | :--- | :--- |
| `\GraphDefinePath` | id, locale, on-error, preset | **chưa** |
| `\GraphSolvePath` | id, limit, locale, on-error, preset | có |
| `\GraphDrawPath` | id, theme, style, locale, on-error, preset | có |

| Khóa | Của lệnh | Nghĩa | Kiểu hoặc giá trị | Minh họa |
| :--- | :--- | :--- | :--- | :--- |
| `graph` bắt buộc | Solve | danh sách cạnh, viết A-B:độ dài | chữ | có |
| `source` | Solve | Đỉnh xuất phát | chữ | có |
| `target-node` | Solve | Đỉnh đích | chữ | có |

| Trường kết quả | Nghĩa | Minh họa |
| :--- | :--- | :--- |
| `distance` | độ dài đường đi ngắn nhất; -1 khi không có đường | có |
| `path` | các đỉnh trên đường đi ngắn nhất | có |
| `max-flow` | luồng cực đại giữa hai đỉnh, xem trọng số là sức chứa | **chưa** |
| `matching-size` | số cạnh của cặp ghép lớn nhất | **chưa** |

### `Tree`: Cây khung nhỏ nhất, Euler/Hamilton và tô màu

1 ví dụ có số liệu, 3 hình thêm.

| Lệnh | Khóa chung | Minh họa |
| :--- | :--- | :--- |
| `\GraphDefineTree` | id, locale, on-error, preset | **chưa** |
| `\GraphSolveTree` | id, limit, locale, on-error, preset | có |
| `\GraphDrawTree` | id, theme, style, locale, on-error, preset | có |

| Khóa | Của lệnh | Nghĩa | Kiểu hoặc giá trị | Minh họa |
| :--- | :--- | :--- | :--- | :--- |
| `graph` | Solve | danh sách cạnh, viết A-B:chi phí | chữ | có |

| Trường kết quả | Nghĩa | Minh họa |
| :--- | :--- | :--- |
| `weight` | tổng trọng số của cây khung nhỏ nhất | có |
| `edges` | các cạnh của cây khung | **chưa** |
| `has-euler` | có đường đi qua mỗi cạnh đúng một lần không | **chưa** |
| `has-hamilton` | có chu trình qua mỗi đỉnh đúng một lần không | **chưa** |
| `cycle` | một chu trình Hamilton, nếu có | **chưa** |
| `chromatic` | số màu ít nhất để tô các đỉnh | **chưa** |
| `colors` | màu của từng đỉnh | **chưa** |

### `Lattice`: Đồ thị hình học/lưới: bao lồi, Pick, Farey, lát gạch

1 ví dụ có số liệu, 3 hình thêm.

| Lệnh | Khóa chung | Minh họa |
| :--- | :--- | :--- |
| `\GraphDefineLattice` | id, locale, on-error, preset | **chưa** |
| `\GraphSolveLattice` | id, limit, locale, on-error, preset | có |
| `\GraphDrawLattice` | id, theme, style, locale, on-error, preset | có |

| Khóa | Của lệnh | Nghĩa | Kiểu hoặc giá trị | Minh họa |
| :--- | :--- | :--- | :--- | :--- |
| `points` | Solve | các điểm có tọa độ nguyên | danh sách điểm | có |

| Trường kết quả | Nghĩa | Minh họa |
| :--- | :--- | :--- |
| `hull` | các đỉnh của bao lồi | **chưa** |
| `area` | diện tích bao lồi | có |
| `interior` | số điểm nguyên nằm trong | có |
| `boundary` | số điểm nguyên trên biên | có |
| `count` | số đỉnh của bao lồi | **chưa** |

## `fastlinalg`

Lệnh dùng chung của gói:

| Lệnh | Khóa | Minh họa |
| :--- | :--- | :--- |
| `\LPSetup` | decimals, number, locale, on-error | **chưa** |
| `\LPGet` | from, into, on-error, locale | **chưa** |
| `\LPPrint` | from, decimals, locale, preset, on-error | có |
| `\LPClear` | id, all, on-error, locale | **chưa** |
| `\LPShow` | id, command, on-error, locale | **chưa** |
| `\LPExport` | id, on-error, locale | **chưa** |
| `\LPVal` | {id.trường} | **chưa** |
| `\begin{LPScope}` | như Setup | **chưa** |

### `System`: Hệ phương trình tuyến tính (có thể chứa một tham số)

1 ví dụ có số liệu, 4 hình thêm.

| Lệnh | Khóa chung | Minh họa |
| :--- | :--- | :--- |
| `\LPDefineSystem` | id, locale, on-error, preset | **chưa** |
| `\LPSolveSystem` | id, limit, locale, on-error, preset | có |
| `\LPDrawSystem` | id, theme, style, locale, on-error, preset | có |

| Khóa | Của lệnh | Nghĩa | Kiểu hoặc giá trị | Minh họa |
| :--- | :--- | :--- | :--- | :--- |
| `eq` bắt buộc | Solve | các phương trình tuyến tính | danh sách chữ | có |
| `vars` | Solve | Danh sách tên biến | danh sách chữ | có |
| `param` | Solve | tên tham số để biện luận hệ hai ẩn | chữ | có |
| `method` | Solve | Phương pháp giải (theo đối tượng) | `gauss` (chưa), `cramer` (chưa), `inverse` (chưa) | có |
| `values` | Draw | Danh sách giá trị tham số khi vẽ họ đường | danh sách phân số | có |
| `window` | Draw | Khung cửa sổ vẽ {xmin, xmax, ymin, ymax} | danh sách số thực | có |

| Trường kết quả | Nghĩa | Minh họa |
| :--- | :--- | :--- |
| `status` | một nghiệm (unique), vô nghiệm (none), vô số nghiệm (infinite) hoặc có tham số (parametric) | **chưa** |
| `rank` | hạng của ma trận hệ số | **chưa** |
| `rank-augmented` | hạng của ma trận bổ sung | **chưa** |
| `det` | định thức của ma trận hệ số | **chưa** |
| `solution` | nghiệm, theo thứ tự các ẩn | có |
| `cramer-dets` | các định thức Cramer, có khi method=cramer | **chưa** |
| `inverse` | ma trận nghịch đảo, có khi method=inverse | **chưa** |
| `free-vars` | các ẩn tự do khi có vô số nghiệm | **chưa** |
| `general-solution` | nghiệm tổng quát khi có vô số nghiệm | **chưa** |
| `det-polys` | D, Dx, Dy viết theo tham số | **chưa** |
| `generic-status` | trường hợp tổng quát của tham số | **chưa** |
| `cases` | các giá trị đặc biệt của tham số | **chưa** |

### `Matrix`: Ma trận số hữu tỉ và các phép toán ma trận chính xác

2 ví dụ có số liệu, 0 hình thêm.

| Lệnh | Khóa chung | Minh họa |
| :--- | :--- | :--- |
| `\LPDefineMatrix` | id, locale, on-error, preset | **chưa** |
| `\LPSolveMatrix` | id, limit, locale, on-error, preset | có |

| Khóa | Của lệnh | Nghĩa | Kiểu hoặc giá trị | Minh họa |
| :--- | :--- | :--- | :--- | :--- |
| `entries` | Solve | Các phần tử của ma trận theo hàng | chữ | có |
| `op` | Solve | phép toán trên ma trận đã giải trước đó | `add` (chưa), `sub` (chưa), `mul` (chưa), `smul` (chưa), `power` (chưa), `transpose` (chưa), `inv` | có |
| `left` | Solve | tên ma trận bên trái | tên.trường | có |
| `right` | Solve | tên ma trận bên phải | tên.trường | **chưa** |
| `scalar` | Solve | số nhân với ma trận, dùng với op=smul | phân số | **chưa** |
| `power` | Solve | số mũ, dùng với op=power | số nguyên | **chưa** |

| Trường kết quả | Nghĩa | Minh họa |
| :--- | :--- | :--- |
| `rows` | số hàng | **chưa** |
| `cols` | số cột | **chưa** |
| `entries` | các phần tử, đọc theo hàng | **chưa** |
| `rank` | hạng | có |
| `det` | định thức | có |
| `trace` | vết | có |

### `Region`: Miền nghiệm trong mặt phẳng của hệ bất phương trình tuyến tính 2 ẩn

1 ví dụ có số liệu, 6 hình thêm.

| Lệnh | Khóa chung | Minh họa |
| :--- | :--- | :--- |
| `\LPDefineRegion` | id, locale, on-error, preset | **chưa** |
| `\LPSolveRegion` | id, limit, locale, on-error, preset | có |
| `\LPDrawRegion` | id, theme, style, locale, on-error, preset | có |

| Khóa | Của lệnh | Nghĩa | Kiểu hoặc giá trị | Minh họa |
| :--- | :--- | :--- | :--- | :--- |
| `ineq` bắt buộc | Solve | Danh sách bất phương trình tuyến tính 2 ẩn | danh sách chữ | có |
| `vars` | Solve | Danh sách tên biến | danh sách chữ | **chưa** |
| `points` | Solve | các điểm muốn thử có thuộc miền không | danh sách điểm | có |
| `window` | Draw | Khung cửa sổ vẽ {xmin, xmax, ymin, ymax} | danh sách số thực | **chưa** |
| `step` | Draw | Số bước hiển thị khi vẽ từng bất phương trình | số nguyên | có |
| `show` | Draw | Chế độ hiển thị khi vẽ miền nghiệm | `region` (chưa), `step`, `lattice` | có |
| `show-projections` | Draw | Vẽ nét đứt chiếu đỉnh xuống trục tọa độ | true, false | **chưa** |
| `beamer` | Draw | Bọc từng bước vẽ trong overlay beamer (only<k>) | true, false | **chưa** |

| Trường kết quả | Nghĩa | Minh họa |
| :--- | :--- | :--- |
| `status` | bị chặn (bounded), không bị chặn (unbounded) hoặc rỗng (empty) | **chưa** |
| `vertex-count` | số đỉnh | có |
| `vertices` | tọa độ các đỉnh | **chưa** |
| `vertex-names` | tên các đỉnh trên hình | **chưa** |
| `vertex-in` | đỉnh có thuộc miền không | **chưa** |
| `area` | diện tích; 0 khi miền không bị chặn | có |
| `lattice` | số điểm nguyên trong miền; 0 khi miền không bị chặn | **chưa** |
| `points-inside` | từng điểm thử có thuộc miền không | **chưa** |

### `Objective`: Hàm mục tiêu tuyến tính và bài toán tối ưu trên một Region

1 ví dụ có số liệu, 4 hình thêm.

| Lệnh | Khóa chung | Minh họa |
| :--- | :--- | :--- |
| `\LPDefineObjective` | id, locale, on-error, preset | **chưa** |
| `\LPSolveObjective` | id, limit, locale, on-error, preset | có |
| `\LPDrawObjective` | id, theme, style, locale, on-error, preset | có |

| Khóa | Của lệnh | Nghĩa | Kiểu hoặc giá trị | Minh họa |
| :--- | :--- | :--- | :--- | :--- |
| `expr` bắt buộc | Solve | hàm mục tiêu | chữ | có |
| `vars` | Solve | Danh sách tên biến | danh sách chữ | **chưa** |
| `region` bắt buộc | Solve | tên miền đã giải bằng Region | tên.trường | có |
| `goal` | Solve | Mục tiêu tối ưu | `max` (chưa), `min` (chưa), `both` (chưa) | có |
| `domain` | Solve | Miền giá trị của biến tối ưu | `real` (chưa), `integer` (chưa) | có |
| `window` | Draw | Khung cửa sổ vẽ {xmin, xmax, ymin, ymax} | danh sách số thực | có |

| Trường kết quả | Nghĩa | Minh họa |
| :--- | :--- | :--- |
| `coeffs` | các hệ số của hàm mục tiêu | **chưa** |
| `max-status` | đạt được (attained), không bị chặn (unbounded), không đạt (unattained) hoặc miền rỗng (infeasible) | **chưa** |
| `max-value` | giá trị lớn nhất | có |
| `max-point` | điểm đạt giá trị lớn nhất | có |
| `max-unique` | điểm đạt giá trị lớn nhất có duy nhất không | **chưa** |
| `min-status` | tình trạng của giá trị nhỏ nhất | **chưa** |
| `min-value` | giá trị nhỏ nhất | **chưa** |
| `min-point` | điểm đạt giá trị nhỏ nhất | **chưa** |
| `min-unique` | điểm đạt giá trị nhỏ nhất có duy nhất không | **chưa** |
| `vertex-values` | giá trị hàm mục tiêu tại từng đỉnh | **chưa** |

### `Reaction`: Cân bằng phương trình phản ứng hóa học trung hòa điện

1 ví dụ có số liệu, 0 hình thêm.

| Lệnh | Khóa chung | Minh họa |
| :--- | :--- | :--- |
| `\LPDefineReaction` | id, locale, on-error, preset | **chưa** |
| `\LPSolveReaction` | id, limit, locale, on-error, preset | có |

| Khóa | Của lệnh | Nghĩa | Kiểu hoặc giá trị | Minh họa |
| :--- | :--- | :--- | :--- | :--- |
| `reaction` bắt buộc | Solve | Phương trình phản ứng hóa học cần cân bằng | chữ | có |

| Trường kết quả | Nghĩa | Minh họa |
| :--- | :--- | :--- |
| `status` | cân bằng được (balanced), không cân bằng được (none) hoặc nhiều cách (ambiguous) | **chưa** |
| `reactants` | số chất tham gia | **chưa** |
| `products` | số chất sản phẩm | **chưa** |
| `species` | các chất, theo thứ tự đã viết | **chưa** |
| `coefficients` | hệ số của từng chất | có |
| `equation` | phương trình đã cân bằng, in được ngay bằng lệnh Print | có |

## `fastprob`

Lệnh dùng chung của gói:

| Lệnh | Khóa | Minh họa |
| :--- | :--- | :--- |
| `\ProbSetup` | decimals, number, locale, on-error | **chưa** |
| `\ProbGet` | from, into, on-error, locale | **chưa** |
| `\ProbPrint` | from, decimals, locale, preset, on-error | có |
| `\ProbClear` | id, all, on-error, locale | **chưa** |
| `\ProbShow` | id, command, on-error, locale | **chưa** |
| `\ProbExport` | id, on-error, locale | **chưa** |
| `\ProbVal` | {id.trường} | **chưa** |
| `\begin{ProbScope}` | như Setup | **chưa** |

### `Count`: Phép đếm tổ hợp

1 ví dụ có số liệu, 0 hình thêm.

| Lệnh | Khóa chung | Minh họa |
| :--- | :--- | :--- |
| `\ProbDefineCount` | id, locale, on-error, preset | **chưa** |
| `\ProbSolveCount` | id, limit, locale, on-error, preset | có |

| Khóa | Của lệnh | Nghĩa | Kiểu hoặc giá trị | Minh họa |
| :--- | :--- | :--- | :--- | :--- |
| `op` bắt buộc | Solve | Phép toán cần thực hiện | `fact`, `perm` (chưa), `comb`, `comb-rep` (chưa), `multinomial` (chưa), `derangement` (chưa), `stirling2` (chưa), `catalan` (chưa) | có |
| `n` | Solve | Số phần tử hoặc số phép thử | số nguyên | có |
| `k` | Solve | Số phần tử được chọn | số nguyên | có |
| `parts` | Solve | Danh sách cỡ các nhóm trong hệ số đa thức | danh sách số nguyên | **chưa** |

| Trường kết quả | Nghĩa | Minh họa |
| :--- | :--- | :--- |
| `value` | kết quả đếm, đủ mọi chữ số | có |

### `Newton`: Khai triển nhị thức Newton

1 ví dụ có số liệu, 3 hình thêm.

| Lệnh | Khóa chung | Minh họa |
| :--- | :--- | :--- |
| `\ProbDefineNewton` | id, locale, on-error, preset | **chưa** |
| `\ProbSolveNewton` | id, limit, locale, on-error, preset | có |
| `\ProbDrawNewton` | id, theme, style, locale, on-error, preset | có |

| Khóa | Của lệnh | Nghĩa | Kiểu hoặc giá trị | Minh họa |
| :--- | :--- | :--- | :--- | :--- |
| `expr` bắt buộc | Solve | lũy thừa của một nhị thức, ví dụ (2*x-3)^5 | chữ | có |
| `var` | Solve | biến dùng để xếp số mũ | chữ | **chưa** |
| `find-power` | Solve | Số mũ cần tìm hệ số trong khai triển Newton | số nguyên | có |
| `find-max-coeff` | Solve | Tìm hệ số lớn nhất trong khai triển Newton | true, false | **chưa** |
| `order` | Solve | xếp số mũ tăng hay giảm | `asc` (chưa), `desc` (chưa) | có |

| Trường kết quả | Nghĩa | Minh họa |
| :--- | :--- | :--- |
| `n` | số mũ của nhị thức | **chưa** |
| `term-count` | số hạng tử | **chưa** |
| `other` | biến thứ hai, nếu có | **chưa** |
| `coeffs` | các hệ số | **chưa** |
| `powers` | số mũ của biến ở từng hạng tử | **chưa** |
| `powers2` | số mũ của biến thứ hai | **chưa** |
| `found` | có hạng tử với số mũ cần tìm hay không | **chưa** |
| `found-index` | vị trí k của hạng tử tìm được | **chưa** |
| `found-coeff` | hệ số của hạng tử tìm được | có |
| `max-coeff` | hệ số lớn nhất | **chưa** |
| `max-coeff-index` | vị trí k của hệ số lớn nhất | **chưa** |
| `max-coeff-power` | số mũ đi cùng hệ số lớn nhất | **chưa** |

### `Classical`: Xác suất cổ điển từ biểu thức đếm

1 ví dụ có số liệu, 4 hình thêm.

| Lệnh | Khóa chung | Minh họa |
| :--- | :--- | :--- |
| `\ProbDefineClassical` | id, locale, on-error, preset | **chưa** |
| `\ProbSolveClassical` | id, limit, locale, on-error, preset | có |
| `\ProbDrawClassical` | id, theme, style, locale, on-error, preset | có |

| Khóa | Của lệnh | Nghĩa | Kiểu hoặc giá trị | Minh họa |
| :--- | :--- | :--- | :--- | :--- |
| `favorable` bắt buộc | Solve | Biểu thức đếm số kết quả thuận lợi | chữ | có |
| `omega` bắt buộc | Solve | Biểu thức đếm số phần tử không gian mẫu | chữ | có |
| `complement` | Solve | Tính kèm biến cố đối | true, false | có |

| Trường kết quả | Nghĩa | Minh họa |
| :--- | :--- | :--- |
| `n-a` | số kết quả thuận lợi | **chưa** |
| `n-omega` | số phần tử không gian mẫu | **chưa** |
| `prob` | xác suất của biến cố | có |
| `complement-count` | số kết quả của biến cố đối | **chưa** |
| `complement-prob` | xác suất của biến cố đối | có |

### `Urn`: Bài toán rút bóng từ hộp

1 ví dụ có số liệu, 3 hình thêm.

| Lệnh | Khóa chung | Minh họa |
| :--- | :--- | :--- |
| `\ProbDefineUrn` | id, locale, on-error, preset | **chưa** |
| `\ProbSolveUrn` | id, limit, locale, on-error, preset | có |
| `\ProbDrawUrn` | id, theme, style, locale, on-error, preset | có |

| Khóa | Của lệnh | Nghĩa | Kiểu hoặc giá trị | Minh họa |
| :--- | :--- | :--- | :--- | :--- |
| `items` bắt buộc | Solve | Danh sách loại phần tử và số lượng (tên:số) | danh sách chữ | có |
| `draw` bắt buộc | Solve | Số phần tử rút ra trong bài toán hộp bóng hoặc siêu bội | số nguyên | có |
| `replace` | Solve | Rút có hoàn lại | true, false | có |
| `ordered` | Solve | Rút có phân biệt thứ tự | true, false | có |
| `event` bắt buộc | Solve | Biểu thức mô tả biến cố cần tính xác suất | chữ | có |

| Trường kết quả | Nghĩa | Minh họa |
| :--- | :--- | :--- |
| `n-a` | số cách rút thuận lợi | có |
| `n-omega` | tổng số cách rút | có |
| `prob` | xác suất của biến cố | có |
| `complement-count` | số cách rút của biến cố đối | **chưa** |
| `complement-prob` | xác suất của biến cố đối | **chưa** |

### `IncExc`: Nguyên lý bao hàm - loại trừ

1 ví dụ có số liệu, 4 hình thêm.

| Lệnh | Khóa chung | Minh họa |
| :--- | :--- | :--- |
| `\ProbDefineIncExc` | id, locale, on-error, preset | **chưa** |
| `\ProbSolveIncExc` | id, limit, locale, on-error, preset | có |
| `\ProbDrawIncExc` | id, theme, style, locale, on-error, preset | có |

| Khóa | Của lệnh | Nghĩa | Kiểu hoặc giá trị | Minh họa |
| :--- | :--- | :--- | :--- | :--- |
| `sets` bắt buộc | Solve | Số lượng phần tử các tập hợp và phần giao (tên:số) | danh sách chữ | có |
| `universe` | Solve | Kích thước không gian mẫu hữu hạn | số nguyên | có |

| Trường kết quả | Nghĩa | Minh họa |
| :--- | :--- | :--- |
| `universe` | tổng số phần tử | **chưa** |
| `union` | số phần tử thuộc ít nhất một tập | có |
| `neither` | số phần tử không thuộc tập nào | có |
| `prob-union` | tỉ lệ của phần hợp | **chưa** |
| `prob-neither` | tỉ lệ của phần ngoài | **chưa** |
| `at-least` | số phần tử thuộc ít nhất 1, 2, 3 tập | **chưa** |
| `exactly` | số phần tử thuộc đúng 1, 2, 3 tập | **chưa** |
| `exactly-zero` | số phần tử không thuộc tập nào | **chưa** |

### `Events`: Hệ 2 hoặc 3 biến cố và truy vấn xác suất

1 ví dụ có số liệu, 4 hình thêm.

| Lệnh | Khóa chung | Minh họa |
| :--- | :--- | :--- |
| `\ProbDefineEvents` | id, locale, on-error, preset | **chưa** |
| `\ProbSolveEvents` | id, limit, locale, on-error, preset | có |
| `\ProbDrawEvents` | id, theme, style, locale, on-error, preset | có |

| Khóa | Của lệnh | Nghĩa | Kiểu hoặc giá trị | Minh họa |
| :--- | :--- | :--- | :--- | :--- |
| `count` | Solve | Số biến cố (2 hoặc 3) | số nguyên | có |
| `names` | Solve | Tên các biến cố | danh sách chữ | có |
| `event-probs` bắt buộc | Solve | Các xác suất cho trước dạng tên:giá-trị | danh sách chữ | có |
| `independent` | Solve | Giả thiết các biến cố độc lập | true, false | có |
| `mutually-exclusive` | Solve | Giả thiết các biến cố xung khắc | true, false | có |
| `query` | Solve | Biểu thức biến cố cần truy vấn | chữ | có |
| `given` | Solve | Biến cố điều kiện | chữ | **chưa** |

| Trường kết quả | Nghĩa | Minh họa |
| :--- | :--- | :--- |
| `names` | tên các biến cố | **chưa** |
| `regions` | số miền rời nhau | **chưa** |
| `region-probs` | xác suất từng miền rời nhau | **chưa** |
| `is-independent` | các biến cố có độc lập không | **chưa** |
| `is-exclusive` | các biến cố có xung khắc không | **chưa** |
| `p-union` | xác suất có ít nhất một biến cố xảy ra | **chưa** |
| `p-neither` | xác suất không biến cố nào xảy ra | **chưa** |
| `p-given` | xác suất của điều kiện given | **chưa** |
| `query-prob` | xác suất của biến cố ở khóa query | có |
| `query-regions` | các miền tạo nên biến cố query (1: xảy ra, 0: không) | **chưa** |

### `Tree`: Sơ đồ cây xác suất, xác suất toàn phần và Bayes

1 ví dụ có số liệu, 3 hình thêm.

| Lệnh | Khóa chung | Minh họa |
| :--- | :--- | :--- |
| `\ProbDefineTree` | id, locale, on-error, preset | **chưa** |
| `\ProbSolveTree` | id, limit, locale, on-error, preset | có |
| `\ProbDrawTree` | id, theme, style, locale, on-error, preset | có |

| Khóa | Của lệnh | Nghĩa | Kiểu hoặc giá trị | Minh họa |
| :--- | :--- | :--- | :--- | :--- |
| `branches` bắt buộc | Solve | Danh sách nhánh cấp một (tên/xác-suất) | danh sách chữ | có |
| `children` | Solve | Danh sách nhánh cấp hai (cha/con/xác-suất) | danh sách chữ | có |
| `root-label` | Solve | Nhãn gốc của cây xác suất | chữ | **chưa** |
| `ask` | Solve | Loại câu hỏi trên cây xác suất | `total`, `bayes` | có |
| `event` | Solve | tên kết quả ở nhánh cấp hai cần tính, dùng với ask=total | chữ | có |
| `hypothesis` | Solve | Giả thiết cần tính xác suất hậu nghiệm Bayes | chữ | có |
| `evidence` | Solve | Bằng chứng quan sát được | chữ | có |

| Trường kết quả | Nghĩa | Minh họa |
| :--- | :--- | :--- |
| `prob` | xác suất cần tìm | **chưa** |
| `complement` | 1 trừ xác suất cần tìm | **chưa** |
| `numerator` | tử số trong công thức Bayes | **chưa** |
| `denominator` | mẫu số: xác suất toàn phần của bằng chứng | **chưa** |
| `posterior` | xác suất hậu nghiệm | có |
| `branch-names` | tên các nhánh cấp một | **chưa** |
| `branch-probs` | xác suất các nhánh cấp một | **chưa** |
| `child-parents` | nhánh cha của từng nhánh cấp hai | **chưa** |
| `child-names` | tên các nhánh cấp hai | **chưa** |
| `child-probs` | xác suất có điều kiện ở nhánh cấp hai | **chưa** |

### `Table`: Bảng chéo số lượng hoặc xác suất

1 ví dụ có số liệu, 0 hình thêm.

| Lệnh | Khóa chung | Minh họa |
| :--- | :--- | :--- |
| `\ProbDefineTable` | id, locale, on-error, preset | **chưa** |
| `\ProbSolveTable` | id, limit, locale, on-error, preset | có |

| Khóa | Của lệnh | Nghĩa | Kiểu hoặc giá trị | Minh họa |
| :--- | :--- | :--- | :--- | :--- |
| `counts` | Solve | Bảng số lượng theo hàng cách nhau bởi dấu chấm phẩy | chữ | có |
| `probs` | Solve | Bảng xác suất theo hàng cách nhau bởi dấu chấm phẩy | chữ | **chưa** |
| `rows` | Solve | Tên các hàng của bảng chéo | danh sách chữ | **chưa** |
| `cols` | Solve | Tên các cột của bảng chéo | danh sách chữ | **chưa** |
| `row-labels` | Solve | Nhãn hiển thị của các hàng | danh sách chữ | **chưa** |
| `col-labels` | Solve | Nhãn hiển thị của các cột | danh sách chữ | **chưa** |
| `first` | Solve | Chiều phân nhánh đầu tiên khi chuyển bảng thành cây | `row` (chưa), `col` (chưa) | có |

| Trường kết quả | Nghĩa | Minh họa |
| :--- | :--- | :--- |
| `nrows` | số hàng | **chưa** |
| `ncols` | số cột | **chưa** |
| `total` | tổng của cả bảng | có |
| `independent` | hai chiều có độc lập không | **chưa** |
| `row-sums` | tổng từng hàng | có |
| `col-sums` | tổng từng cột | có |
| `cells` | các ô, đọc theo hàng | **chưa** |
| `branch-names` | tên nhánh khi chuyển bảng thành cây | **chưa** |
| `branch-probs` | xác suất nhánh khi chuyển bảng thành cây | **chưa** |

### `Distribution`: Phân phối xác suất rời rạc chuẩn

1 ví dụ có số liệu, 3 hình thêm.

| Lệnh | Khóa chung | Minh họa |
| :--- | :--- | :--- |
| `\ProbDefineDistribution` | id, locale, on-error, preset | **chưa** |
| `\ProbSolveDistribution` | id, limit, locale, on-error, preset | có |
| `\ProbDrawDistribution` | id, theme, style, locale, on-error, preset | có |

| Khóa | Của lệnh | Nghĩa | Kiểu hoặc giá trị | Minh họa |
| :--- | :--- | :--- | :--- | :--- |
| `kind` bắt buộc | Solve | Loại bài toán: phân phối, dãy số, lãi suất hoặc phép biến hình | `binomial`, `hypergeom`, `geometric` (chưa), `poisson` | có |
| `n` | Solve | số phép thử | số nguyên | có |
| `p` | Solve | Xác suất thành công trong mỗi phép thử | phân số | có |
| `pop` | Solve | Cỡ tổng thể trong phân phối siêu bội | số nguyên | có |
| `success` | Solve | Số phần tử thành công trong tổng thể siêu bội | số nguyên | có |
| `draw` | Solve | số phần tử rút ra, dùng với kind=hypergeom | số nguyên | có |
| `lambda` | Solve | Tham số trung bình của phân phối Poisson | phân số | có |
| `max-k` | Solve | Giá trị k lớn nhất khi lập bảng phân phối | số nguyên | có |
| `var` | Solve | Tên biến hoặc biến ngẫu nhiên | chữ | **chưa** |
| `at` | Solve | Giá trị cần tính pmf, cdf, sf | số nguyên | có |

| Trường kết quả | Nghĩa | Minh họa |
| :--- | :--- | :--- |
| `support` | các giá trị của biến | **chưa** |
| `pmf` | xác suất tại từng giá trị | **chưa** |
| `cdf` | xác suất tích lũy | **chưa** |
| `mass` | tổng xác suất đã liệt kê | **chưa** |
| `tail` | phần xác suất ngoài bảng | **chưa** |
| `mean` | kỳ vọng | có |
| `variance` | phương sai | có |
| `median` | trung vị | **chưa** |
| `mode` | giá trị có xác suất lớn nhất | **chưa** |
| `pmf-at` | xác suất biến bằng at | có |
| `cdf-at` | xác suất biến không vượt quá at | **chưa** |
| `sf-at` | xác suất biến lớn hơn at | **chưa** |

### `RV`: Biến ngẫu nhiên rời rạc tổng quát

1 ví dụ có số liệu, 3 hình thêm.

| Lệnh | Khóa chung | Minh họa |
| :--- | :--- | :--- |
| `\ProbDefineRV` | id, locale, on-error, preset | **chưa** |
| `\ProbSolveRV` | id, limit, locale, on-error, preset | có |
| `\ProbDrawRV` | id, theme, style, locale, on-error, preset | có |

| Khóa | Của lệnh | Nghĩa | Kiểu hoặc giá trị | Minh họa |
| :--- | :--- | :--- | :--- | :--- |
| `dist` bắt buộc | Solve | Bảng phân phối xác suất rời rạc dạng x/p hoặc x/auto | danh sách chữ | có |
| `var` | Solve | Tên biến hoặc biến ngẫu nhiên | chữ | có |
| `linear` | Solve | Hệ số biến đổi tuyến tính a, b cho aX+b | chữ | **chưa** |
| `sum` | Solve | Số bản sao độc lập cùng phân phối cần cộng | số nguyên | **chưa** |
| `markov-a` | Solve | Ngưỡng a trong bất đẳng thức Markov | phân số | **chưa** |
| `chebyshev-k` | Solve | Hệ số k trong bất đẳng thức Chebyshev | phân số | **chưa** |

| Trường kết quả | Nghĩa | Minh họa |
| :--- | :--- | :--- |
| `n` | số giá trị | **chưa** |
| `x` | các giá trị | **chưa** |
| `p` | xác suất từng giá trị | **chưa** |
| `cdf` | xác suất tích lũy | **chưa** |
| `mean` | kỳ vọng | có |
| `mean-square` | kỳ vọng của bình phương | **chưa** |
| `variance` | phương sai | có |
| `sd` | độ lệch chuẩn | **chưa** |
| `median` | trung vị | **chưa** |
| `modes` | các giá trị có xác suất lớn nhất | **chưa** |

## `fastsample`

Lệnh dùng chung của gói:

| Lệnh | Khóa | Minh họa |
| :--- | :--- | :--- |
| `\SampleSetup` | decimals, number, locale, on-error | **chưa** |
| `\SampleGet` | from, into, on-error, locale | **chưa** |
| `\SamplePrint` | from, decimals, locale, preset, on-error | có |
| `\SampleClear` | id, all, on-error, locale | **chưa** |
| `\SampleShow` | id, command, on-error, locale | **chưa** |
| `\SampleExport` | id, on-error, locale | **chưa** |
| `\SampleVal` | {id.trường} | **chưa** |
| `\begin{SampleScope}` | như Setup | **chưa** |

### `Pair`: Hai số hữu tỉ

1 ví dụ có số liệu, 4 hình thêm.

| Lệnh | Khóa chung | Minh họa |
| :--- | :--- | :--- |
| `\SampleDefinePair` | id, locale, on-error, preset | **chưa** |
| `\SampleSolvePair` | id, limit, locale, on-error, preset | có |
| `\SampleDrawPair` | id, theme, style, locale, on-error, preset | có |

| Khóa | Của lệnh | Nghĩa | Kiểu hoặc giá trị | Minh họa |
| :--- | :--- | :--- | :--- | :--- |
| `a` bắt buộc | Solve | Số thứ nhất | phân số | có |
| `b` bắt buộc | Solve | Số thứ hai | phân số | có |

| Trường kết quả | Nghĩa | Minh họa |
| :--- | :--- | :--- |
| `sum` | tổng | có |
| `product` | tích | có |
| `quotient` | thương | có |

## `fastseq`

Lệnh dùng chung của gói:

| Lệnh | Khóa | Minh họa |
| :--- | :--- | :--- |
| `\SeqSetup` | decimals, number, locale, on-error | **chưa** |
| `\SeqGet` | from, into, on-error, locale | **chưa** |
| `\SeqPrint` | from, decimals, locale, preset, on-error | có |
| `\SeqClear` | id, all, on-error, locale | **chưa** |
| `\SeqShow` | id, command, on-error, locale | **chưa** |
| `\SeqExport` | id, on-error, locale | **chưa** |
| `\SeqVal` | {id.trường} | **chưa** |
| `\begin{SeqScope}` | như Setup | **chưa** |

### `Progression`: Cấp số cộng (AP), cấp số nhân (GP), kiểm tra dãy số hạng và tổng vô hạn

2 ví dụ có số liệu, 2 hình thêm.

| Lệnh | Khóa chung | Minh họa |
| :--- | :--- | :--- |
| `\SeqDefineProgression` | id, locale, on-error, preset | **chưa** |
| `\SeqSolveProgression` | id, limit, locale, on-error, preset | có |
| `\SeqDrawProgression` | id, theme, style, locale, on-error, preset | có |

| Khóa | Của lệnh | Nghĩa | Kiểu hoặc giá trị | Minh họa |
| :--- | :--- | :--- | :--- | :--- |
| `kind` bắt buộc | Solve | cấp số cộng (ap) hoặc cấp số nhân (gp) | `ap`, `gp` | có |
| `first-term` | Solve | Số hạng đầu của cấp số | phân số | có |
| `diff` | Solve | Công sai của cấp số cộng | phân số | có |
| `ratio` | Solve | Công bội của cấp số nhân | phân số | có |
| `n` | Solve | số số hạng | số nguyên | có |
| `terms` | Solve | Danh sách số hạng đã biết của dãy | danh sách phân số | **chưa** |

| Trường kết quả | Nghĩa | Minh họa |
| :--- | :--- | :--- |
| `term-n` | số hạng thứ n | có |
| `sum-n` | tổng n số hạng đầu | có |
| `is-ap` | dãy có là cấp số cộng không | **chưa** |
| `is-gp` | dãy có là cấp số nhân không | **chưa** |
| `common` | công sai hoặc công bội | **chưa** |
| `fraction` | tổng của cấp số nhân lùi vô hạn | **chưa** |

### `Formula`: Dãy số cho bởi công thức hoặc truy hồi, sai phân và giới hạn số

1 ví dụ có số liệu, 3 hình thêm.

| Lệnh | Khóa chung | Minh họa |
| :--- | :--- | :--- |
| `\SeqDefineFormula` | id, locale, on-error, preset | **chưa** |
| `\SeqSolveFormula` | id, limit, locale, on-error, preset | có |
| `\SeqDrawFormula` | id, theme, style, locale, on-error, preset | có |

| Khóa | Của lệnh | Nghĩa | Kiểu hoặc giá trị | Minh họa |
| :--- | :--- | :--- | :--- | :--- |
| `expr` | Solve | công thức theo n; với dãy truy hồi, u là số hạng liền trước và v là số hạng trước nữa | chữ | có |
| `init` | Solve | các số hạng đầu của dãy truy hồi | danh sách phân số | **chưa** |
| `n` | Solve | số số hạng cần tính | số nguyên | có |

| Trường kết quả | Nghĩa | Minh họa |
| :--- | :--- | :--- |
| `terms` | các số hạng | có |
| `diffs` | hiệu của hai số hạng liên tiếp | **chưa** |
| `limit` | giới hạn của dãy, tìm bằng số | **chưa** |
| `converges` | dãy có hội tụ không | **chưa** |
| `closed-form` | công thức của số hạng tổng quát | **chưa** |

### `Sum`: Tính tổng riêng và tìm chỉ số thỏa điều kiện

1 ví dụ có số liệu, 3 hình thêm.

| Lệnh | Khóa chung | Minh họa |
| :--- | :--- | :--- |
| `\SeqDefineSum` | id, locale, on-error, preset | **chưa** |
| `\SeqSolveSum` | id, limit, locale, on-error, preset | có |
| `\SeqDrawSum` | id, theme, style, locale, on-error, preset | có |

| Khóa | Của lệnh | Nghĩa | Kiểu hoặc giá trị | Minh họa |
| :--- | :--- | :--- | :--- | :--- |
| `expr` bắt buộc | Solve | số hạng tổng quát theo n | chữ | có |
| `lo` | Solve | chỉ số bắt đầu | số nguyên | có |
| `hi` | Solve | chỉ số kết thúc | số nguyên | có |
| `target` | Solve | ngưỡng mà tổng cần đạt | phân số | có |

| Trường kết quả | Nghĩa | Minh họa |
| :--- | :--- | :--- |
| `total` | tổng | có |
| `partials` | các tổng riêng | **chưa** |
| `found-index` | chỉ số đầu tiên mà tổng đạt target; 0 khi chưa đạt | có |

### `Finance`: Toán tài chính (lãi đơn, lãi kép, gửi định kỳ, vay trả góp)

1 ví dụ có số liệu, 3 hình thêm.

| Lệnh | Khóa chung | Minh họa |
| :--- | :--- | :--- |
| `\SeqDefineFinance` | id, locale, on-error, preset | **chưa** |
| `\SeqSolveFinance` | id, limit, locale, on-error, preset | có |
| `\SeqDrawFinance` | id, theme, style, locale, on-error, preset | có |

| Khóa | Của lệnh | Nghĩa | Kiểu hoặc giá trị | Minh họa |
| :--- | :--- | :--- | :--- | :--- |
| `kind` bắt buộc | Solve | lãi đơn (simple), lãi kép (compound), gửi định kỳ (annuity), vay trả góp (loan) | `simple`, `compound`, `annuity`, `loan` (chưa) | có |
| `principal` | Solve | Vốn gốc trong bài toán tài chính | phân số | có |
| `rate` | Solve | Lãi suất mỗi kỳ | phân số | có |
| `periods` | Solve | Số kỳ tính lãi hoặc trả góp | số nguyên | có |
| `payment` | Solve | Khoản đóng hoặc trả định kỳ | phân số | có |

| Trường kết quả | Nghĩa | Minh họa |
| :--- | :--- | :--- |
| `future-value` | số tiền cuối kỳ; với khoản vay là tổng tiền phải trả | có |
| `present-value` | vốn gốc | **chưa** |
| `interest` | tiền lãi | **chưa** |
| `payment` | số tiền gửi hoặc trả mỗi kỳ | **chưa** |
| `schedule` | số dư sau từng kỳ | **chưa** |

## `fastset`

Lệnh dùng chung của gói:

| Lệnh | Khóa | Minh họa |
| :--- | :--- | :--- |
| `\SetSetup` | decimals, number, locale, on-error | **chưa** |
| `\SetGet` | from, into, on-error, locale | **chưa** |
| `\SetPrint` | from, decimals, locale, preset, on-error | có |
| `\SetClear` | id, all, on-error, locale | **chưa** |
| `\SetShow` | id, command, on-error, locale | **chưa** |
| `\SetExport` | id, on-error, locale | **chưa** |
| `\SetVal` | {id.trường} | có |
| `\begin{SetScope}` | như Setup | **chưa** |

### `Finite`: Một hoặc hai tập hữu hạn và các phép toán tập hợp

1 ví dụ có số liệu, 3 hình thêm.

| Lệnh | Khóa chung | Minh họa |
| :--- | :--- | :--- |
| `\SetDefineFinite` | id, locale, on-error, preset | **chưa** |
| `\SetSolveFinite` | id, limit, locale, on-error, preset | có |
| `\SetDrawFinite` | id, theme, style, locale, on-error, preset | có |

| Khóa | Của lệnh | Nghĩa | Kiểu hoặc giá trị | Minh họa |
| :--- | :--- | :--- | :--- | :--- |
| `sets` bắt buộc | Solve | một hoặc hai tập hợp, viết tên={phần tử} | danh sách chữ | có |
| `universe-set` | Solve | Tập vũ trụ dạng liệt kê phần tử | chữ | có |
| `op` | Solve | phép toán tập hợp, mặc định là hợp | `union`, `inter`, `diff` (chưa), `symdiff` (chưa), `comp`, `cartesian`, `powerset` (chưa) | có |

| Trường kết quả | Nghĩa | Minh họa |
| :--- | :--- | :--- |
| `elements` | các phần tử của kết quả | có |
| `size` | số phần tử | có |
| `is-empty` | kết quả có rỗng không | **chưa** |
| `is-subset` | tập thứ nhất có là tập con của tập thứ hai không | **chưa** |
| `pairs` | các cặp của tích Descartes | **chưa** |
| `power-count` | số tập con | **chưa** |

### `RealSet`: Một khoảng, đoạn hoặc nửa khoảng của R

1 ví dụ có số liệu, 3 hình thêm.

| Lệnh | Khóa chung | Minh họa |
| :--- | :--- | :--- |
| `\SetDefineRealSet` | id, locale, on-error, preset | **chưa** |
| `\SetSolveRealSet` | id, limit, locale, on-error, preset | có |
| `\SetDrawRealSet` | id, theme, style, locale, on-error, preset | có |

| Khóa | Của lệnh | Nghĩa | Kiểu hoặc giá trị | Minh họa |
| :--- | :--- | :--- | :--- | :--- |
| `expr` bắt buộc | Solve | khoảng hoặc đoạn; dùng inf cho vô cực | chữ | có |
| `param` | Solve | số muốn kiểm tra có thuộc tập không | chữ | có |

| Trường kết quả | Nghĩa | Minh họa |
| :--- | :--- | :--- |
| `normalized` | tập đã viết gọn | **chưa** |
| `kind` | loại: closed, open, half-open, singleton, empty... | **chưa** |
| `lower` | đầu mút trái | **chưa** |
| `upper` | đầu mút phải | **chưa** |
| `is-empty` | tập có rỗng không | **chưa** |
| `is-bounded` | tập có bị chặn không | **chưa** |
| `contains` | param có thuộc tập không | có |

### `Venn`: Biểu đồ Venn và đếm phần tử 2-3 tập hợp

1 ví dụ có số liệu, 4 hình thêm.

| Lệnh | Khóa chung | Minh họa |
| :--- | :--- | :--- |
| `\SetDefineVenn` | id, locale, on-error, preset | **chưa** |
| `\SetSolveVenn` | id, limit, locale, on-error, preset | có |
| `\SetDrawVenn` | id, theme, style, locale, on-error, preset | có |

| Khóa | Của lệnh | Nghĩa | Kiểu hoặc giá trị | Minh họa |
| :--- | :--- | :--- | :--- | :--- |
| `sets` bắt buộc | Solve | Số lượng phần tử các tập hợp và phần giao (tên:số) | danh sách chữ | có |
| `universe` | Solve | số phần tử của cả tập nền | số nguyên | có |

| Trường kết quả | Nghĩa | Minh họa |
| :--- | :--- | :--- |
| `universe` | số phần tử của cả tập nền | **chưa** |
| `union` | số phần tử thuộc ít nhất một tập | **chưa** |
| `neither` | số phần tử không thuộc tập nào | có |
| `regions` | số phần tử của từng miền rời nhau | **chưa** |

### `Logic`: Mệnh đề logic, biến đổi tương đương, lượng từ và điều kiện

1 ví dụ có số liệu, 0 hình thêm.

| Lệnh | Khóa chung | Minh họa |
| :--- | :--- | :--- |
| `\SetDefineLogic` | id, locale, on-error, preset | **chưa** |
| `\SetSolveLogic` | id, limit, locale, on-error, preset | có |

| Khóa | Của lệnh | Nghĩa | Kiểu hoặc giá trị | Minh họa |
| :--- | :--- | :--- | :--- | :--- |
| `expr` bắt buộc | Solve | mệnh đề logic | chữ | có |
| `vars` | Solve | các biến mệnh đề | danh sách chữ | có |

| Trường kết quả | Nghĩa | Minh họa |
| :--- | :--- | :--- |
| `result` | hằng đúng (tautology), hằng sai (contradiction) hoặc tùy giá trị của biến (contingent) | có |
| `is-tautology` | mệnh đề có luôn đúng không | **chưa** |
| `is-contradiction` | mệnh đề có luôn sai không | **chưa** |
| `is-equiv` | hai vế của <-> có tương đương không | **chưa** |
| `truth-values` | cột kết quả của bảng chân trị | **chưa** |

### `Karnaugh`: Rút gọn hàm Boole bằng bìa Karnaugh (2-4 biến)

1 ví dụ có số liệu, 3 hình thêm.

| Lệnh | Khóa chung | Minh họa |
| :--- | :--- | :--- |
| `\SetDefineKarnaugh` | id, locale, on-error, preset | **chưa** |
| `\SetSolveKarnaugh` | id, limit, locale, on-error, preset | có |
| `\SetDrawKarnaugh` | id, theme, style, locale, on-error, preset | có |

| Khóa | Của lệnh | Nghĩa | Kiểu hoặc giá trị | Minh họa |
| :--- | :--- | :--- | :--- | :--- |
| `minterms` bắt buộc | Solve | Danh sách minterm cho bìa Karnaugh | danh sách số nguyên | có |
| `vars` | Solve | Danh sách tên biến | danh sách chữ | có |

| Trường kết quả | Nghĩa | Minh họa |
| :--- | :--- | :--- |
| `simplified` | biểu thức rút gọn | có |
| `implicants` | các nhóm được chọn | **chưa** |
| `literal-count` | số lần biến xuất hiện | **chưa** |

## `faststat`

Lệnh dùng chung của gói:

| Lệnh | Khóa | Minh họa |
| :--- | :--- | :--- |
| `\StatSetup` | decimals, number, locale, on-error | **chưa** |
| `\StatGet` | from, into, on-error, locale | **chưa** |
| `\StatPrint` | from, decimals, locale, preset, on-error | có |
| `\StatClear` | id, all, on-error, locale | **chưa** |
| `\StatShow` | id, command, on-error, locale | **chưa** |
| `\StatExport` | id, on-error, locale | **chưa** |
| `\StatVal` | {id.trường} | **chưa** |
| `\begin{StatScope}` | như Setup | **chưa** |

### `Dataset`: Mẫu dữ liệu rời rạc và thống kê mô tả

1 ví dụ có số liệu, 3 hình thêm.

| Lệnh | Khóa chung | Minh họa |
| :--- | :--- | :--- |
| `\StatDefineDataset` | id, locale, on-error, preset | **chưa** |
| `\StatSolveDataset` | id, limit, locale, on-error, preset | có |
| `\StatDrawDataset` | id, theme, style, locale, on-error, preset | có |

| Khóa | Của lệnh | Nghĩa | Kiểu hoặc giá trị | Minh họa |
| :--- | :--- | :--- | :--- | :--- |
| `data` bắt buộc | Solve | Mẫu dữ liệu số thực | danh sách số thực | có |
| `weights` | Solve | Trọng số hoặc tần số tương ứng với mẫu | danh sách số thực | có |

| Trường kết quả | Nghĩa | Minh họa |
| :--- | :--- | :--- |
| `n` | cỡ mẫu | **chưa** |
| `mean` | số trung bình | có |
| `median` | trung vị | có |
| `modes` | các mốt | **chưa** |
| `variance` | phương sai, chia cho n | **chưa** |
| `sd` | độ lệch chuẩn | **chưa** |
| `cv` | hệ số biến thiên | **chưa** |
| `quartiles` | ba tứ phân vị | **chưa** |
| `outliers` | các giá trị ngoại lệ | có |

### `Grouped`: Mẫu dữ liệu ghép nhóm

1 ví dụ có số liệu, 3 hình thêm.

| Lệnh | Khóa chung | Minh họa |
| :--- | :--- | :--- |
| `\StatDefineGrouped` | id, locale, on-error, preset | **chưa** |
| `\StatSolveGrouped` | id, limit, locale, on-error, preset | có |
| `\StatDrawGrouped` | id, theme, style, locale, on-error, preset | có |

| Khóa | Của lệnh | Nghĩa | Kiểu hoặc giá trị | Minh họa |
| :--- | :--- | :--- | :--- | :--- |
| `bins` bắt buộc | Solve | Danh sách khoảng lớp cho dữ liệu ghép nhóm | danh sách chữ | có |
| `freqs` bắt buộc | Solve | Tần số của từng khoảng lớp | danh sách số thực | có |

| Trường kết quả | Nghĩa | Minh họa |
| :--- | :--- | :--- |
| `n` | cỡ mẫu | **chưa** |
| `midpoints` | giá trị đại diện của từng nhóm | **chưa** |
| `widths` | độ dài từng nhóm | **chưa** |
| `mean` | số trung bình | có |
| `median` | trung vị | **chưa** |
| `modal-class` | nhóm chứa mốt: nhóm có mật độ tần số cao nhất | có |
| `variance` | phương sai, chia cho n | **chưa** |
| `sd` | độ lệch chuẩn | **chưa** |

### `Contingency`: Bảng chéo, tương quan và hồi quy tuyến tính

1 ví dụ có số liệu, 3 hình thêm.

| Lệnh | Khóa chung | Minh họa |
| :--- | :--- | :--- |
| `\StatDefineContingency` | id, locale, on-error, preset | **chưa** |
| `\StatSolveContingency` | id, limit, locale, on-error, preset | có |
| `\StatDrawContingency` | id, theme, style, locale, on-error, preset | có |

| Khóa | Của lệnh | Nghĩa | Kiểu hoặc giá trị | Minh họa |
| :--- | :--- | :--- | :--- | :--- |
| `x-vals` | Solve | Danh sách giá trị biến x | danh sách số thực | có |
| `y-vals` | Solve | Danh sách giá trị biến y | danh sách số thực | có |
| `counts` | Solve | bảng tần số, mỗi hàng cách nhau bởi dấu chấm phẩy | chữ | **chưa** |

| Trường kết quả | Nghĩa | Minh họa |
| :--- | :--- | :--- |
| `total` | tổng số quan sát | **chưa** |
| `row-totals` | tổng từng hàng, có khi dùng counts | **chưa** |
| `col-totals` | tổng từng cột, có khi dùng counts | **chưa** |
| `mean-x` | trung bình của x | **chưa** |
| `mean-y` | trung bình của y | **chưa** |
| `sd-x` | độ lệch chuẩn của x | **chưa** |
| `sd-y` | độ lệch chuẩn của y | **chưa** |
| `corr` | hệ số tương quan | có |
| `slope` | hệ số góc của đường hồi quy | có |
| `intercept` | tung độ gốc của đường hồi quy | có |

### `RV`: Biến ngẫu nhiên rời rạc: phân phối nhị thức hoặc bảng phân phối

1 ví dụ có số liệu, 3 hình thêm.

| Lệnh | Khóa chung | Minh họa |
| :--- | :--- | :--- |
| `\StatDefineRV` | id, locale, on-error, preset | **chưa** |
| `\StatSolveRV` | id, limit, locale, on-error, preset | có |
| `\StatDrawRV` | id, theme, style, locale, on-error, preset | có |

| Khóa | Của lệnh | Nghĩa | Kiểu hoặc giá trị | Minh họa |
| :--- | :--- | :--- | :--- | :--- |
| `kind` bắt buộc | Solve | phân phối nhị thức (binomial) hoặc bảng phân phối (discrete) | `binomial`, `discrete` (chưa) | có |
| `x-vals` | Solve | các giá trị của biến; với kind=binomial là hai mốc a, b để tính P(a ≤ X ≤ b) | danh sách số thực | **chưa** |
| `y-vals` | Solve | xác suất tương ứng, dùng với kind=discrete | danh sách số thực | **chưa** |
| `n` | Solve | số phép thử | số nguyên | có |
| `prob` | Solve | Xác suất thành công dạng số thực | số thực | có |

| Trường kết quả | Nghĩa | Minh họa |
| :--- | :--- | :--- |
| `mean` | kỳ vọng | có |
| `variance` | phương sai | **chưa** |
| `sd` | độ lệch chuẩn | có |
| `cdf` | xác suất tích lũy | **chưa** |
| `query-prob` | xác suất biến nằm giữa hai mốc ở x-vals | **chưa** |

## `fasttrig`

Lệnh dùng chung của gói:

| Lệnh | Khóa | Minh họa |
| :--- | :--- | :--- |
| `\TrigSetup` | decimals, number, locale, on-error | **chưa** |
| `\TrigGet` | from, into, on-error, locale | **chưa** |
| `\TrigPrint` | from, decimals, locale, preset, on-error | có |
| `\TrigClear` | id, all, on-error, locale | **chưa** |
| `\TrigShow` | id, command, on-error, locale | **chưa** |
| `\TrigExport` | id, on-error, locale | **chưa** |
| `\TrigVal` | {id.trường} | có |
| `\begin{TrigScope}` | như Setup | **chưa** |

### `Angle`: Góc lượng giác (độ/radian) và giá trị lượng giác đặc biệt

1 ví dụ có số liệu, 3 hình thêm.

| Lệnh | Khóa chung | Minh họa |
| :--- | :--- | :--- |
| `\TrigDefineAngle` | id, locale, on-error, preset | **chưa** |
| `\TrigSolveAngle` | id, limit, locale, on-error, preset | có |
| `\TrigDrawAngle` | id, theme, style, locale, on-error, preset | có |

| Khóa | Của lệnh | Nghĩa | Kiểu hoặc giá trị | Minh họa |
| :--- | :--- | :--- | :--- | :--- |
| `angle` bắt buộc | Solve | Góc lượng giác (độ hoặc bội phân số pi) | chữ | có |
| `unit` | Solve | Đơn vị góc | `rad`, `deg` | có |

| Trường kết quả | Nghĩa | Minh họa |
| :--- | :--- | :--- |
| `rad` | góc quy về một vòng, tính theo đơn vị π | **chưa** |
| `deg` | góc đã cho, tính bằng độ | **chưa** |
| `sin` | sin, dạng căn với góc đặc biệt | **chưa** |
| `cos` | cos | có |
| `tan` | tan | **chưa** |
| `cot` | cot | **chưa** |
| `quadrant` | góc phần tư | có |

### `Equation`: Phương trình lượng giác cơ bản trên một khoảng cho trước

2 ví dụ có số liệu, 0 hình thêm.

| Lệnh | Khóa chung | Minh họa |
| :--- | :--- | :--- |
| `\TrigDefineEquation` | id, locale, on-error, preset | **chưa** |
| `\TrigSolveEquation` | id, limit, locale, on-error, preset | có |

| Khóa | Của lệnh | Nghĩa | Kiểu hoặc giá trị | Minh họa |
| :--- | :--- | :--- | :--- | :--- |
| `eq` bắt buộc | Solve | phương trình dạng sin(x) = a, cos(x) = a hoặc tan(x) = a | danh sách chữ | có |
| `range-spec` | Solve | khoảng cần tìm nghiệm, mặc định [0, 2pi). Ngoặc vuông là lấy đầu mút, ngoặc tròn là không lấy | chữ | có |

| Trường kết quả | Nghĩa | Minh họa |
| :--- | :--- | :--- |
| `status` | có nghiệm (ok) hoặc vô nghiệm (none) | **chưa** |
| `roots` | các nghiệm trong khoảng, tính bằng radian | có |
| `count` | số nghiệm trong khoảng | có |
| `general` | họ nghiệm | **chưa** |

### `Transform`: Rút gọn theo bảng đồng nhất thức lượng giác có sẵn

1 ví dụ có số liệu, 0 hình thêm.

| Lệnh | Khóa chung | Minh họa |
| :--- | :--- | :--- |
| `\TrigDefineTransform` | id, locale, on-error, preset | **chưa** |
| `\TrigSolveTransform` | id, limit, locale, on-error, preset | có |

| Khóa | Của lệnh | Nghĩa | Kiểu hoặc giá trị | Minh họa |
| :--- | :--- | :--- | :--- | :--- |
| `expr` bắt buộc | Solve | biểu thức theo x | chữ | có |

| Trường kết quả | Nghĩa | Minh họa |
| :--- | :--- | :--- |
| `result` | biểu thức sau khi rút gọn | có |
| `is-valid` | biểu thức có trong 10 đồng nhất thức mà thư viện biết không | **chưa** |

### `Wave`: Hàm điều hòa/sóng và cực trị lượng giác

1 ví dụ có số liệu, 3 hình thêm.

| Lệnh | Khóa chung | Minh họa |
| :--- | :--- | :--- |
| `\TrigDefineWave` | id, locale, on-error, preset | **chưa** |
| `\TrigSolveWave` | id, limit, locale, on-error, preset | có |
| `\TrigDrawWave` | id, theme, style, locale, on-error, preset | có |

| Khóa | Của lệnh | Nghĩa | Kiểu hoặc giá trị | Minh họa |
| :--- | :--- | :--- | :--- | :--- |
| `expr` bắt buộc | Solve | hàm dạng A sin(bx + c) + d hoặc A cos(bx + c) + d | chữ | có |
| `range-spec` | Solve | khoảng x của hình vẽ | chữ | **chưa** |

| Trường kết quả | Nghĩa | Minh họa |
| :--- | :--- | :--- |
| `amplitude` | biên độ | có |
| `period` | chu kỳ | có |
| `phase` | pha | **chưa** |
| `min-val` | giá trị nhỏ nhất | **chưa** |
| `max-val` | giá trị lớn nhất | **chưa** |

### `Triangle`: Giải tam giác khi biết ba cạnh, hai cạnh và góc xen giữa, hoặc một cạnh và hai góc

2 ví dụ có số liệu, 3 hình thêm.

| Lệnh | Khóa chung | Minh họa |
| :--- | :--- | :--- |
| `\TrigDefineTriangle` | id, locale, on-error, preset | **chưa** |
| `\TrigSolveTriangle` | id, limit, locale, on-error, preset | có |
| `\TrigDrawTriangle` | id, theme, style, locale, on-error, preset | có |

| Khóa | Của lệnh | Nghĩa | Kiểu hoặc giá trị | Minh họa |
| :--- | :--- | :--- | :--- | :--- |
| `sides` | Solve | ba cạnh a, b, c; cạnh chưa biết để trống | danh sách số thực | có |
| `angles` | Solve | ba góc A, B, C đối diện với a, b, c, tính bằng độ; góc chưa biết để trống. Cần đúng ba dữ kiện, và hai cạnh thì phải kèm góc xen giữa | danh sách số thực | có |

| Trường kết quả | Nghĩa | Minh họa |
| :--- | :--- | :--- |
| `a` | cạnh a | **chưa** |
| `b` | cạnh b | **chưa** |
| `c` | cạnh c | có |
| `angle-a` | góc đối diện cạnh a, tính bằng độ | có |
| `angle-b` | góc đối diện cạnh b | **chưa** |
| `angle-c` | góc đối diện cạnh c | **chưa** |
| `area` | diện tích | có |
| `circumradius` | bán kính đường tròn ngoại tiếp | có |
| `inradius` | bán kính đường tròn nội tiếp | có |
