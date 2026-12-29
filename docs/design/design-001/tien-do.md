# Tiến độ theo chuẩn lệnh mới

Sinh bằng `tien_do.py` từ [`doi-tuong.toml`](doi-tuong.toml) (chuẩn) và `package.toml` (gói thật). Đừng sửa tay.
Chỉ gồm đối tượng đã bắt đầu làm; đối tượng khác chưa đổi gì.

## `Geo…Point`

| Nhóm | Đã có | Chưa có |
| :--- | :--- | :--- |
| Kiểu nhập (9/21) | `coords`, `polar`, `midpoint`, `centroid`, `divide`, `parallelogram`, `foot`, `intersection`, `triangle-point` | `cylindrical`, `spherical`, `on-object`, `weights`, `conjugate`, `harmonic`, `pole`, `similarity-center`, `arc-midpoint`, `random`, `random-in`, `random-box` |
| Trường kết quả (3/6) | `x`, `y`, `coords` | `z`, `barycentric`, `trilinear` |
| Giá trị của `within` (0/3) | không | `line`, `ray`, `segment` |
| Giá trị của `system` (0/2) | không | `barycentric`, `trilinear` |
| Giá trị của `conjugate` (0/3) | không | `isogonal`, `isotomic`, `cyclocevian` |
| Giá trị của `side` (0/2) | không | `internal`, `external` |
| Giá trị của `which` (0/2) | không | `orthopole`, `terquem` |
| Khóa vẽ (1/1) | `label-position` | không |

## `Geo…Line`

| Nhóm | Đã có | Chưa có |
| :--- | :--- | :--- |
| Kiểu nhập (11/17) | `points`, `equation`, `parallel`, `perpendicular`, `slope`, `angle`, `direction`, `bisector`, `perpendicular-bisector`, `tangent`, `triangle-line` | `common-perpendicular`, `chord`, `radical-axis`, `polar`, `planes`, `isogonal` |
| Trường kết quả (8/9) | `a`, `b`, `c`, `slope`, `angle`, `length`, `midpoint`, `contacts` | `direction` |
| Giá trị của `side` (2/2) | `internal`, `external` | không |
| Giá trị của `which` (5/15) | `euler`, `altitude`, `median`, `internal-bisector`, `external-bisector` | `simson`, `steiner`, `lemoine`, `orthic`, `droz-farny`, `trilinear-polar`, `symmedian`, `splitter`, `cleaver`, `external-bisector-axis` |
| Giá trị của `extent` (4/4) | `line`, `segment`, `ray`, `vector` | không |
| Khóa vẽ (1/2) | `extent` | `label-position` |

## `Geo…Circle`

| Nhóm | Đã có | Chưa có |
| :--- | :--- | :--- |
| Kiểu nhập (6/11) | `center-radius`, `center-through`, `points`, `diameter`, `equation`, `triangle-circle` | `section`, `tangent`, `apollonius`, `coaxial`, `orthogonal` |
| Trường kết quả (5/6) | `center`, `radius`, `area`, `circumference`, `eq` | `contacts` |
| Giá trị của `which` (6/20) | `incircle`, `circumcircle`, `nine-point`, `excircle-a`, `excircle-b`, `excircle-c` | `mixtilinear-a`, `mixtilinear-b`, `mixtilinear-c`, `ex-mixtilinear-a`, `ex-mixtilinear-b`, `ex-mixtilinear-c`, `hagge`, `terquem`, `spieker`, `brocard`, `taylor`, `apollonius-a`, `apollonius-b`, `apollonius-c` |
| Giá trị của `contact` (0/4) | không | `external`, `internal`, `soddy-outer`, `soddy-inner` |

## `Geo…Triangle`

| Nhóm | Đã có | Chưa có |
| :--- | :--- | :--- |
| Kiểu nhập (1/3) | `points` | `sides`, `derived` |
| Trường kết quả (12/48) | `area`, `perimeter`, `semiperimeter`, `sides`, `angles`, `circumradius`, `inradius`, `centroid`, `circumcenter`, `incenter`, `orthocenter`, `nine-point` | `vertices`, `exradii`, `excenter-a`, `excenter-b`, `excenter-c`, `nagel`, `gergonne`, `symmedian`, `spieker`, `mittenpunkt`, `bevan`, `de-longchamps`, `feuerbach`, `feuerbach-points`, `fermat-1`, `fermat-2`, `isodynamic-1`, `isodynamic-2`, `brocard-1`, `brocard-2`, `brocard-center`, `brocard-midpoint`, `schiffler`, `kosnita`, `taylor`, `johnson`, `musselman`, `soddy-inner`, `soddy-outer`, `apollonius-centers`, `contacts`, `midpoints`, `altitude-feet`, `bisector-feet`, `symmedian-feet`, `euler-points` |
| Giá trị của `which` (0/19) | không | `medial`, `orthic`, `intouch`, `extouch`, `tangential`, `euler`, `polar`, `anticomplementary`, `cevian`, `pedal`, `antipedal`, `cevian-nest`, `morley`, `excentral`, `symmedian`, `macbeath`, `napoleon-outer`, `napoleon-inner`, `johnson` |

## `Geo…Transform`

| Nhóm | Đã có | Chưa có |
| :--- | :--- | :--- |
| Kiểu nhập (7/11) | `translation`, `rotation`, `line-reflection`, `point-reflection`, `glide-reflection`, `homothety`, `spiral` | `axis-rotation`, `plane-reflection`, `inversion`, `between` |
| Trường kết quả (2/5) | `image`, `matrix` | `center`, `angle`, `ratio` |

## `Geo…Mark`

| Nhóm | Đã có | Chưa có |
| :--- | :--- | :--- |
| Kiểu nhập (6/6) | `angle`, `right-angle`, `equal`, `parallel`, `length`, `label` | không |
| Giá trị của `side` (0/2) | không | `left`, `right` |
| Khóa vẽ (0/1) | không | `label-position` |
