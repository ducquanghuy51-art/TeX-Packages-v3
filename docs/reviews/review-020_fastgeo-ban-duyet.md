# Review-020: `fastgeo` theo chuẩn lệnh mới, bản để duyệt

> **Trạng thái:** chờ chủ dự án duyệt. Mã nằm trên nhánh làm việc `claude/eager-cannon-oucvb2`, chưa gộp vào `main`.
> **Chuẩn:** [`design-001_command-standard.md`](../design/design-001_command-standard.md) · **Đếm từng mục:** [`tien-do.md`](../design/design-001/tien-do.md)

## 1. Bạn cần xem gì

- **Hình:** tập Atlas, các mục `GEO-01` đến `GEO-14`. Bên trái là hình gói vẽ, bên phải là hình vẽ độc lập, dưới là đúng đoạn mã đã chạy.
- **Cách viết:** mục 2 dưới đây.
- **Phần chưa có và phần đã đổi nghĩa:** mục 3 và 4.

Đã có 346/350 mục so với chuẩn.

## 2. Cách viết

Một đối tượng có ba lệnh: `Define` (khai báo), `Solve` (tính), `Draw` (vẽ). Nhập trực tiếp vào `Draw` cũng được.

```tex
% Mặt phẳng qua ba điểm, hình chiếu của gốc tọa độ
\GeoSolvePlane{id=P, points={A = (3, 0, 0), B = (0, 4, 0), C = (0, 0, 2)}}
\GeoSolvePoint{id=H, foot-of={(0, 0, 0)}, onto=P}
\GeoPrint{from=P.eq}   \GeoPrint{from=H.coords, decimals=2}
\GeoDrawPlane{id=P}

% Khối: hộp, chóp, tứ diện, lăng trụ, nón, trụ
\GeoSolveSolid{id=K, kind=box, sizes={3, 4, 2}}
\GeoSolveSolid{id=N, kind=cone, center={(0, 0, 0)}, radius=2, height=4}
\GeoDrawSolid{id=N, camera=cabinet}

% Định lý: desargues, pappus, pascal, newton, miquel, monge, poncelet, butterfly
\GeoSolveTheorem{id=T, kind=newton, points={A = (0, 0), B = (4, 0), C = (3, 2), D = (1, 3)}}
\GeoDrawTheorem{id=T}

% Quỹ tích của một điểm phụ thuộc tham số
\GeoSolvePoint{id=A, coords={(6, 0)}}
\GeoDefinePoint{id=M, coords={(4cos(t), 4sin(t))}}
\GeoDefinePoint{id=I, midpoint-of={A, M}}
\GeoSolveLocus{id=L, point=I, var=t, domain={[0, 2pi]}, is-cycle}

% Giá trị lớn nhất của một đại lượng
\GeoSolveLocus{id=S, measure={t*(6 - t)}, var=t, domain={[0, 6]}, goal=max}
\GeoPrint{from=S.value}   \GeoPrint{from=S.at}

% Một hình chung có tiêu đề, trục, chú giải; file ghi mã TikZ ra tệp
\GeoSolveCircle{id=c, center={(1, 1)}, radius=2}
\GeoSolveLine{id=d, tangent-to=c, through={(3, 1)}}
\begin{TCFigure}[axes, grid, title={Tiếp tuyến}, legend={c: đường tròn, d: tiếp tuyến}, file=hinh-1]
  \GeoDrawCircle{id=c}
  \GeoDrawLine{id=d, extent=line}
\end{TCFigure}
```

## 3. Chưa có

Bốn mục trong chuẩn:

| Đối tượng | Mục | Ghi chú |
| :--- | :--- | :--- |
| Circle | `section` | Đường tròn giao của mặt cầu với mặt phẳng |
| Plane | `label-position` | Tên mặt phẳng tự chọn chỗ |
| Triangle | trường `johnson` (điểm) | Gói cũ cho kết quả trùng `de-longchamps`. Tam giác Johnson, `which=johnson`, thì đã có |
| Triangle | `which=cevian-nest` | Gói cũ có tên này nhưng mã y hệt `cevian` |

Giới hạn khác:

- **Mặt phẳng:** chưa có giao của hai conic, giao của conic với đường tròn; nghịch đảo chưa nhận conic; phép biến hình chưa nhận cung.
- **Không gian:** chỉ có khối đa diện lồi, nón và trụ đứng. Chưa có đối xứng trượt, vị tự quay, nghịch đảo. `inside` chỉ nhận mặt cầu.
- **Quỹ tích:** chưa có quỹ tích trong không gian; muốn cả lớn nhất lẫn nhỏ nhất thì phải viết hai lệnh.
- **Hình:** chưa có phối cảnh hội tụ; vạch chia chưa ghi theo π; hình chung `TCFigure` chưa vẽ ba trục của không gian.
- **`random-in`:** chỉ nhận đường tròn và tam giác.

## 4. Khác gói cũ về nghĩa

| Tên | Gói cũ | Bản mới |
| :--- | :--- | :--- |
| `musselman` | Tính sai | Ảnh nghịch đảo của điểm Kosnita qua đường tròn ngoại tiếp |
| `macbeath` | Thực ra là tam giác mixtilinear | Đúng tam giác MacBeath |
| `poncelet` | Hai điểm giới hạn của hai đường tròn | Điểm Poncelet của bốn điểm; hai điểm giới hạn thì *chưa có* |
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
