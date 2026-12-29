# Tiến độ theo chuẩn lệnh mới

Sinh bằng `tien_do.py` từ [`doi-tuong.toml`](doi-tuong.toml) (chuẩn) và `package.toml` (gói thật). Đừng sửa tay.
Chỉ gồm gói đã bắt đầu làm; gói khác xem trang Danh mục lệnh trên web.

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
