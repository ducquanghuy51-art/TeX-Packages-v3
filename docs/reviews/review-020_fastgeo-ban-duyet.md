# Review-020: `fastgeo` theo chuẩn lệnh mới, bản để duyệt

> **Trạng thái:** chờ chủ dự án duyệt. Mã nằm trên nhánh làm việc `claude/eager-cannon-oucvb2`, chưa gộp vào `main`.
> **Chuẩn:** [`design-001_command-standard.md`](../design/design-001_command-standard.md) · **Đếm từng mục:** [`tien-do.md`](../design/design-001/tien-do.md)

## 1. Bạn cần xem gì

- **Hình:** tập Atlas, các mục `GEO-01` đến `GEO-14`. Bên trái là hình gói vẽ, bên phải là hình vẽ độc lập, dưới là đúng đoạn mã đã chạy.
- **Cách viết:** mục 2 dưới đây.
- **Phần mới làm thêm và phần đã đổi nghĩa:** mục 3 và 4.

Đã có đủ mọi mục so với chuẩn.

## 2. Cách viết

Một đối tượng có ba lệnh: `Define` (khai báo), `Solve` (tính), `Draw` (vẽ).

Khóa nào nhận đối tượng thì viết được theo **hai cách**, cho cùng số liệu và trộn được trong một lệnh:

| | Cách 1: gọi theo tên | Cách 2: viết thẳng giá trị |
| :--- | :--- | :--- |
| Viết gì | tên đã khai, hoặc trường của nó: `B`, `T.centroid`, `S.center` | tọa độ, phương trình: `{(4, 3)}`, `{x - 2y + 2 = 0}` |
| Khi nào dùng | đối tượng còn dùng lại ở lệnh khác, hoặc cần tên thật trên hình | tính nhanh một lần |
| Đường thẳng | `points={B, C}` | `points={(-2, -1), (4, 3)}` |
| Đường tròn | `center=I, radius=3` | `center={(1, 1)}, radius=3` |
| Tam giác, đa giác | `points={A, B, C}` | `points={(-1, -1), (3, 0), (1, 4)}` |
| Conic | `focus=F, directrix=d, eccentricity=1/2` | `focus={(4, 0)}, directrix={x = -1}, eccentricity=1/2` |
| Cung | `circle=c`, `chord={A, B}` | `circle={x^2 + y^2 = 9}`, `chord={(0, 0), (4, 0)}` |
| Phép biến hình | `object=T, axis=d` | `object={(3, 0)}, axis={x - 2y + 2 = 0}` |
| Mặt phẳng | `points={A, B, C}`, `tangent-to=S` | `points={(3, 0, 0), (0, 4, 0), (0, 0, 2)}` |
| Mặt cầu, nón, trụ | `center=I` | `center={(0, 0, 0)}` |
| Chóp, tứ diện | `base={A, B, C, D}, apex=S` | `base={(0, 0, 0), …}, apex={(2, 2, 5)}` |
| Đo, quan hệ | `objects={A, {B, C}}` | `objects={(0, 4), {(-2, 0), (4, 0)}}` |
| Định lý | `points={A, B, C, D}` | `points={(0, 0), (4, 0), (3, 2), (1, 3)}` |
| Quỹ tích | `point=I`, `measure=T.area` | `point={(3 + 2cos(t), 2sin(t))}`, `measure={t*(6 - t)}` |

Độ dài, góc, tỉ số, số cạnh (`radius`, `angle`, `ratio`, `n`…) là số, không phải đối tượng; vẫn lấy được từ trường, ví dụ `radius=T.inradius`.

Muốn vừa viết tọa độ vừa đặt tên trong một lệnh thì dùng `points={A = (0, 4), B = (-2, 0)}`.

Ví dụ đủ, gọi theo tên:

```tex
\GeoSolvePoint{id=A, coords={(0, 4)}}
\GeoSolvePoint{id=B, coords={(-2, 0)}}
\GeoSolvePoint{id=C, coords={(4, 0)}}
\GeoSolveLine{id=a, points={B, C}}
\GeoSolvePoint{id=H, foot-of=A, onto=a}
\GeoPrint{from=H.coords}
\begin{TCFigure}[axes, grid, title={Đường cao}, file=hinh-1]
  \GeoDrawTriangle{points={A, B, C}, labels}
  \GeoDrawLine{points={A, H}}
\end{TCFigure}
```

Cùng bài, viết thẳng giá trị:

```tex
\GeoSolvePoint{id=H, foot-of={(0, 4)}, onto={(-2, 0), (4, 0)}}
\GeoPrint{from=H.coords}
```

Trên web, mỗi ví dụ có đối tượng làm dữ liệu hiện hai khung mã; CI chạy cả hai và báo lỗi nếu có trường khác nhau. Thêm test `names-01` so hai cách ở mọi loại đối tượng.

## 3. Đợt hoàn thiện

Mọi mục trong chuẩn đã có. Những phần trước đây ghi là giới hạn nay đã làm:

| Phần | Nay viết được |
| :--- | :--- |
| Giao điểm | `meet` nhận hai conic, conic với đường tròn; `limit-of` cho hai điểm giới hạn của chùm đường tròn |
| Tam giác | `which=cevian-nest`, điểm `johnson` |
| Miền | `inside` và `random-in` nhận đa giác, elip, mặt cầu, khối |
| Biến hình | Ảnh của cung; trong không gian có thêm đối xứng trượt, vị tự quay, nghịch đảo |
| Khối | Lăng trụ xiên (`vector`), nón và trụ có trục bất kỳ (`direction`) |
| Đường tròn | `meet={m, P}`: giao của mặt cầu với mặt phẳng, hoặc của hai mặt cầu |
| Quỹ tích | Quỹ tích trong không gian; `goal=both` cho cả lớn nhất và nhỏ nhất |
| Khung nhìn | `camera=perspective` hoặc `camera={30, 20, 12}`: phối cảnh |
| Phần vẽ thêm | `show={axes, foci, directrices}`; `show=none` |
| Mặt nổi | `highlight={SAB, ABCD}` |
| `TCFigure` | `axes` vẽ ba trục Oxyz; `ticks={pi/2, 1}` ghi vạch theo π; `grid={1, 0.5}` là lưới hai bước |

Không nhận, vì kết quả không còn là đối tượng của gói: nghịch đảo của conic và của cung. Lệnh báo lỗi rõ ràng.

## 4. Khác gói cũ về nghĩa

| Tên | Gói cũ | Bản mới |
| :--- | :--- | :--- |
| `musselman` | Tính sai | Ảnh nghịch đảo của điểm Kosnita qua đường tròn ngoại tiếp |
| `macbeath` | Thực ra là tam giác mixtilinear | Đúng tam giác MacBeath |
| `poncelet` | Hai điểm giới hạn của hai đường tròn | Điểm Poncelet của bốn điểm; hai điểm giới hạn viết bằng `limit-of` |
| `feuerbach` của tam giác đều | Lấy tâm nội tiếp | Báo `undefined`, vì hai đường tròn trùng nhau |
| Hai đường thẳng trùng nhau | – | `parallel` trả về sai |
| Tọa độ như `1/0` | – | Điểm không tồn tại, không thành số 0 |

Đổi chỗ hoặc đổi tên so với bản thiết kế:

- Khoảng cách, trung điểm của hai điểm và phương tích nằm ở `Measure`, không lặp lại ở `Point` và `Circle`.
- Khóa chọn đối tượng quyết định khung tên là `fit`, vì `focus` đã là tiêu điểm của conic.
- Tiêu đề, chú giải, vạch chia, tên trục, chiều cao và `fit` chỉ đặt ở `TCFigure`.
- Thêm ngoài thiết kế: `center` cùng `tangent-to` cho đường tròn, `eq` cho mặt phẳng, trường `radius` cho định lý.
- `decimals` làm tròn cả tọa độ và phương trình. Khi số viết bằng dấu phẩy, các tọa độ cách nhau bằng dấu chấm phẩy.

## 5. Ảnh chuẩn

Bộ ảnh chuẩn `figures.md5` của gói tăng từ 8 lên 13 trang. Bảy trang cũ giữ nguyên từng điểm ảnh. Trang khối cũ, vốn là một mặt cầu, nay thay bằng trang của `Sphere` và trang của `Solid`. Các trang thêm mới là `Arc`, `Plane`, `Solid`, `Theorem`, `Locus`.

## 6. Còn chờ bạn quyết

Số gần đúng in ra mà không ghi `decimals` thì thành phân số vô nghĩa: diện tích hình quạt `9.424778` in thành 4712389/500000. Các mẫu nay đều ghi `decimals`. Đề xuất đổi luật in chung của cả thư viện: số có từ năm chữ số thập phân trở lên thì in dạng thập phân. Việc này đụng cả mười gói nên chưa làm.
