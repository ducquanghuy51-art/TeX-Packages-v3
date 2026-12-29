# Tiến độ theo chuẩn lệnh mới

Sinh bằng `tien_do.py` từ [`doi-tuong.toml`](doi-tuong.toml) (chuẩn) và `package.toml` (gói thật). Đừng sửa tay.
Chỉ gồm gói đã bắt đầu làm; gói khác xem trang Danh mục lệnh trên web.

## Từng gói đang ở bước nào

| Gói | Tình trạng |
| :--- | :--- |
| fastgeo | xong, đã duyệt và gộp vào main |
| fastfunc | mã xong, đang kiểm lượt cuối trên GitHub; sau đó gửi duyệt hình và cách viết |
| faststat | đang làm: có bản nháp phần tính và phần vẽ, chưa biên dịch thử |
| fastprob | chưa bắt đầu |
| fastgraph | chưa bắt đầu |
| fastlinalg | chưa bắt đầu |
| fastseq | chưa bắt đầu |
| fastset | chưa bắt đầu |
| fasttrig | chưa bắt đầu |
| Hướng dẫn dùng (HUONG-DAN-AI) | viết lại sau khi xong mọi gói |

## `Calc…Function`

| Nhóm | Đã có | Chưa có |
| :--- | :--- | :--- |
| Kiểu nhập (7/7) | `formula`, `pieces`, `compose`, `shift`, `inverse`, `accumulation`, `spline` | không |
| Trường kết quả (23/23) | `expr`, `value`, `domain`, `range`, `symmetry`, `continuity`, `differentiability`, `roots`, `extrema`, `inflections`, `asymptotes`, `monotonic`, `concavity`, `signs`, `values`, `derivative`, `func-class`, `excluded`, `period`, `center`, `intercept`, `root-count`, `turning-count` | không |
| Giá trị của view (4/4) | `graph`, `variation-table`, `sign-table`, `value-table` | không |
| Giá trị của interpolation (2/2) | `linear`, `cubic` | không |
| Khóa vẽ (4/4) | `view`, `tangents-at`, `between`, `partition` | không |

## `Calc…Calculus`

| Nhóm | Đã có | Chưa có |
| :--- | :--- | :--- |
| Kiểu nhập (18/18) | `limit`, `deriv`, `tangent`, `tangent-through`, `tangent-slope`, `normal`, `integral`, `area`, `volume`, `arc-length`, `surface-area`, `centroid`, `riemann`, `optimum`, `taylor`, `kinematics`, `intersections`, `line-relation` | không |
| Trường kết quả (18/18) | `result`, `expr`, `points`, `line`, `value-at`, `count`, `error`, `relation`, `position`, `velocity`, `acceleration`, `distance`, `displacement`, `speeding-up`, `slowing-down`, `slices`, `range-min`, `range-max` | không |
| Giá trị của side (2/2) | `left`, `right` | không |
| Giá trị của sample (4/4) | `left`, `right`, `midpoint`, `trapezoid` | không |
| Giá trị của method (4/4) | `disk`, `washer`, `shell`, `section` | không |
| Giá trị của goal (2/2) | `max`, `min` | không |

## `Calc…Curve`

| Nhóm | Đã có | Chưa có |
| :--- | :--- | :--- |
| Kiểu nhập (3/3) | `implicit`, `parametric`, `polar` | không |
| Trường kết quả (10/10) | `path`, `conic-type`, `center`, `foci`, `vertices`, `axes`, `eccentricity`, `slope`, `analysis`, `period` | không |

## `Calc…ODE`

| Nhóm | Đã có | Chưa có |
| :--- | :--- | :--- |
| Kiểu nhập (0/1) | không | `initial` |
| Trường kết quả (3/3) | `points`, `final-value`, `status` | không |
| Giá trị của method (2/2) | `euler`, `rk4` | không |

## `Calc…Condition`

| Nhóm | Đã có | Chưa có |
| :--- | :--- | :--- |
| Kiểu nhập (9/9) | `roots`, `extrema`, `monotonic`, `line-meets`, `extrema-position`, `extrema-relation`, `extrema-triangle`, `asymptotes`, `asymptote-area` | không |
| Trường kết quả (3/3) | `condition`, `intervals`, `cases` | không |
| Giá trị của trend (2/2) | `increasing`, `decreasing` | không |
| Giá trị của extrema-sides (3/3) | `opposite`, `both-positive`, `both-negative` | không |
| Giá trị của relation (2/2) | `sum-of-squares`, `distance` | không |
| Giá trị của triangle-shape (5/5) | `right-isosceles`, `equilateral`, `area`, `angle`, `circumradius` | không |

## `Calc…Surface`

| Nhóm | Đã có | Chưa có |
| :--- | :--- | :--- |
| Kiểu nhập (2/2) | `formula`, `revolve` | không |
| Trường kết quả (1/1) | `points` | không |

## `Geo…Point`

| Nhóm | Đã có | Chưa có |
| :--- | :--- | :--- |
| Kiểu nhập (22/22) | `coords`, `polar`, `cylindrical`, `spherical`, `midpoint`, `centroid`, `divide`, `parallelogram`, `foot`, `intersection`, `on-object`, `weights`, `triangle-point`, `conjugate`, `harmonic`, `pole`, `similarity-center`, `limit-point`, `arc-midpoint`, `random`, `random-in`, `random-box` | không |
| Trường kết quả (6/6) | `x`, `y`, `z`, `coords`, `barycentric`, `trilinear` | không |
| Giá trị của within (3/3) | `line`, `ray`, `segment` | không |
| Giá trị của system (2/2) | `barycentric`, `trilinear` | không |
| Giá trị của conjugate (3/3) | `isogonal`, `isotomic`, `cyclocevian` | không |
| Giá trị của side (2/2) | `internal`, `external` | không |
| Giá trị của which (2/2) | `orthopole`, `terquem` | không |
| Khóa vẽ (1/1) | `label-position` | không |

## `Geo…Line`

| Nhóm | Đã có | Chưa có |
| :--- | :--- | :--- |
| Kiểu nhập (17/17) | `points`, `equation`, `parallel`, `perpendicular`, `slope`, `angle`, `direction`, `bisector`, `perpendicular-bisector`, `common-perpendicular`, `tangent`, `chord`, `radical-axis`, `polar`, `planes`, `isogonal`, `triangle-line` | không |
| Trường kết quả (9/9) | `a`, `b`, `c`, `slope`, `angle`, `direction`, `length`, `midpoint`, `contacts` | không |
| Giá trị của side (2/2) | `internal`, `external` | không |
| Giá trị của which (15/15) | `euler`, `simson`, `steiner`, `lemoine`, `orthic`, `droz-farny`, `trilinear-polar`, `altitude`, `median`, `internal-bisector`, `external-bisector`, `symmedian`, `splitter`, `cleaver`, `external-bisector-axis` | không |
| Giá trị của extent (4/4) | `line`, `segment`, `ray`, `vector` | không |
| Khóa vẽ (2/2) | `extent`, `label-position` | không |

## `Geo…Circle`

| Nhóm | Đã có | Chưa có |
| :--- | :--- | :--- |
| Kiểu nhập (11/11) | `center-radius`, `center-through`, `points`, `diameter`, `equation`, `section`, `triangle-circle`, `tangent`, `apollonius`, `coaxial`, `orthogonal` | không |
| Trường kết quả (6/6) | `center`, `radius`, `area`, `circumference`, `eq`, `contacts` | không |
| Giá trị của which (20/20) | `incircle`, `circumcircle`, `nine-point`, `excircle-a`, `excircle-b`, `excircle-c`, `mixtilinear-a`, `mixtilinear-b`, `mixtilinear-c`, `ex-mixtilinear-a`, `ex-mixtilinear-b`, `ex-mixtilinear-c`, `hagge`, `terquem`, `spieker`, `brocard`, `taylor`, `apollonius-a`, `apollonius-b`, `apollonius-c` | không |
| Giá trị của contact (4/4) | `external`, `internal`, `soddy-outer`, `soddy-inner` | không |

## `Geo…Sphere`

| Nhóm | Đã có | Chưa có |
| :--- | :--- | :--- |
| Kiểu nhập (6/6) | `center-radius`, `center-through`, `points`, `diameter`, `equation`, `tangent` | không |
| Trường kết quả (5/5) | `center`, `radius`, `volume`, `surface-area`, `eq` | không |

## `Geo…Arc`

| Nhóm | Đã có | Chưa có |
| :--- | :--- | :--- |
| Kiểu nhập (4/4) | `angles`, `points`, `chord`, `inscribed` | không |
| Trường kết quả (4/4) | `length`, `area`, `chord`, `midpoint` | không |
| Giá trị của shape (4/4) | `arc`, `sector`, `segment`, `annulus` | không |
| Giá trị của side (2/2) | `left`, `right` | không |

## `Geo…Triangle`

| Nhóm | Đã có | Chưa có |
| :--- | :--- | :--- |
| Kiểu nhập (3/3) | `points`, `sides`, `derived` | không |
| Trường kết quả (48/48) | `vertices`, `area`, `perimeter`, `semiperimeter`, `sides`, `angles`, `circumradius`, `inradius`, `exradii`, `centroid`, `circumcenter`, `incenter`, `orthocenter`, `excenter-a`, `excenter-b`, `excenter-c`, `nine-point`, `nagel`, `gergonne`, `symmedian`, `spieker`, `mittenpunkt`, `bevan`, `de-longchamps`, `feuerbach`, `feuerbach-points`, `fermat-1`, `fermat-2`, `isodynamic-1`, `isodynamic-2`, `brocard-1`, `brocard-2`, `brocard-center`, `brocard-midpoint`, `schiffler`, `kosnita`, `taylor`, `johnson`, `musselman`, `soddy-inner`, `soddy-outer`, `apollonius-centers`, `contacts`, `midpoints`, `altitude-feet`, `bisector-feet`, `symmedian-feet`, `euler-points` | không |
| Giá trị của which (19/19) | `medial`, `orthic`, `intouch`, `extouch`, `tangential`, `euler`, `polar`, `anticomplementary`, `cevian`, `pedal`, `antipedal`, `cevian-nest`, `morley`, `excentral`, `symmedian`, `macbeath`, `napoleon-outer`, `napoleon-inner`, `johnson` | không |

## `Geo…Polygon`

| Nhóm | Đã có | Chưa có |
| :--- | :--- | :--- |
| Kiểu nhập (2/2) | `points`, `regular` | không |
| Trường kết quả (6/6) | `vertices`, `area`, `signed-area`, `perimeter`, `is-convex`, `centroid` | không |

## `Geo…Conic`

| Nhóm | Đã có | Chưa có |
| :--- | :--- | :--- |
| Kiểu nhập (6/6) | `axes`, `vertex`, `focus-directrix`, `foci`, `equation`, `points` | không |
| Trường kết quả (11/11) | `kind`, `center`, `foci`, `vertices`, `directrices`, `asymptotes`, `eccentricity`, `area`, `arc-length`, `eq`, `canonical-eq` | không |
| Giá trị của kind (2/2) | `ellipse`, `hyperbola` | không |

## `Geo…Plane`

| Nhóm | Đã có | Chưa có |
| :--- | :--- | :--- |
| Kiểu nhập (11/11) | `points`, `lines`, `equation`, `normal`, `directions`, `parallel`, `perpendicular`, `perpendicular-bisector`, `bisector`, `tangent`, `radical-plane` | không |
| Trường kết quả (5/5) | `a`, `b`, `c`, `d`, `normal` | không |
| Khóa vẽ (1/1) | `label-position` | không |

## `Geo…Solid`

| Nhóm | Đã có | Chưa có |
| :--- | :--- | :--- |
| Kiểu nhập (7/7) | `tetrahedron`, `box`, `pyramid`, `prism`, `cone`, `cylinder`, `polyhedron` | không |
| Trường kết quả (5/5) | `volume`, `surface-area`, `lateral-area`, `center`, `radius` | không |

## `Geo…Transform`

| Nhóm | Đã có | Chưa có |
| :--- | :--- | :--- |
| Kiểu nhập (11/11) | `translation`, `rotation`, `axis-rotation`, `line-reflection`, `plane-reflection`, `point-reflection`, `glide-reflection`, `homothety`, `spiral`, `inversion`, `between` | không |
| Trường kết quả (5/5) | `image`, `matrix`, `center`, `angle`, `ratio` | không |

## `Geo…Measure`

| Nhóm | Đã có | Chưa có |
| :--- | :--- | :--- |
| Kiểu nhập (4/4) | `distance`, `angle`, `power`, `tangent-length` | không |
| Trường kết quả (3/3) | `value`, `sin`, `cos` | không |
| Giá trị của unit (2/2) | `deg`, `rad` | không |

## `Geo…Relation`

| Nhóm | Đã có | Chưa có |
| :--- | :--- | :--- |
| Kiểu nhập (14/14) | `between`, `bisector`, `collinear`, `concurrent`, `concyclic`, `equal-distances`, `equal-power`, `has-power`, `inside`, `midpoint`, `parallel`, `perpendicular`, `supplementary`, `tangent` | không |
| Trường kết quả (2/2) | `holds`, `error` | không |

## `Geo…Theorem`

| Nhóm | Đã có | Chưa có |
| :--- | :--- | :--- |
| Kiểu nhập (8/8) | `desargues`, `pappus`, `pascal`, `newton`, `miquel`, `monge`, `poncelet`, `butterfly` | không |
| Trường kết quả (4/4) | `line`, `point`, `circle`, `points` | không |

## `Geo…Mark`

| Nhóm | Đã có | Chưa có |
| :--- | :--- | :--- |
| Kiểu nhập (6/6) | `angle`, `right-angle`, `equal`, `parallel`, `length`, `label` | không |
| Giá trị của side (2/2) | `left`, `right` | không |
| Khóa vẽ (1/1) | `label-position` | không |

## `Geo…Locus`

| Nhóm | Đã có | Chưa có |
| :--- | :--- | :--- |
| Kiểu nhập (2/2) | `trace`, `optimize` | không |
| Trường kết quả (7/7) | `points`, `value`, `at`, `max`, `min`, `max-at`, `min-at` | không |
| Giá trị của goal (3/3) | `max`, `min`, `both` | không |
