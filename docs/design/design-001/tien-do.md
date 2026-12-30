# Tiến độ theo chuẩn lệnh mới

Sinh bằng `tien_do.py` từ [`doi-tuong.toml`](doi-tuong.toml) (chuẩn) và `package.toml` (gói thật). Đừng sửa tay.
Chỉ gồm gói đã bắt đầu làm; gói khác xem trang Danh mục lệnh trên web.

## Từng gói đang ở bước nào

| Gói | Tình trạng |
| :--- | :--- |
| fastgeo | xong, đã duyệt và gộp vào main |
| fastfunc | xong, đã duyệt và gộp vào main |
| faststat | xong, đã duyệt và gộp vào main |
| fastprob | xong, đã duyệt và gộp vào main |
| fastgraph | xong 13 đối tượng, đã duyệt và gộp vào main |
| fastlinalg | xong, đã duyệt và gộp vào main |
| fastseq | xong, đã duyệt và gộp vào main |
| fastset | xong, đã duyệt và gộp vào main |
| fasttrig | xong, đã duyệt và gộp vào main |
| Hướng dẫn dùng (HUONG-DAN-AI) | đã viết lại cho 10 gói: mỗi cách khai một dòng mẫu; mọi dòng chạy được |
| Print in từ bằng tiếng Việt | bảng từ đã duyệt, đã viết mã cho 10 gói; đã duyệt và gộp vào main |
| Gói style chỉ dùng LuaLaTeX | xong cả 14 gói; ảnh Stewart đã duyệt, gộp vào main |
| Tài liệu chuẩn thiết kế (docs/standards) | đã viết, chờ chủ dự án đọc |
| Lệnh riêng của kiểu sách trên web | Stewart đã duyệt. Đợt 1 (university-08, university-09, school-02, school-10: 86 lệnh, 73 hình) đang kiểm, chờ duyệt; 9 kiểu còn lại chưa làm |
| Stewart: stgraph, stpitfall, stconcept | xong, đã duyệt |
| Stewart: chữ Chứng minh trơ cuối trang | xong, đã duyệt |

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

## `Graph…Graph`

| Nhóm | Đã có | Chưa có |
| :--- | :--- | :--- |
| Kiểu nhập (7/7) | `edges`, `matrix`, `family`, `prufer`, `points`, `derive`, `degrees` | không |
| Trường kết quả (36/36) | `num-v`, `num-e`, `degrees`, `components`, `is-connected`, `is-bipartite`, `bridges`, `adjacency`, `incidence`, `laplacian`, `spectrum`, `prufer`, `triangles`, `vertices`, `edges`, `weight-matrix`, `walks`, `distance-matrix`, `diameter`, `radius`, `centers`, `articulation-points`, `vertex-connectivity`, `edge-connectivity`, `is-strongly-connected`, `strong-components`, `odd-vertices`, `odd-cycle`, `is-planar`, `faces`, `kuratowski`, `is-tree`, `has-cycle`, `spanning-trees`, `is-graphical`, `is-friendship` | không |
| Giá trị của family (12/12) | `complete`, `bipartite`, `cycle`, `path`, `wheel`, `star`, `grid`, `regular`, `turan`, `petersen`, `windmill`, `tournament` | không |
| Giá trị của op (8/8) | `complement`, `line-graph`, `subgraph`, `remove`, `contract`, `subdivide`, `closure`, `dual` | không |
| Giá trị của layout (8/8) | `circle`, `grid`, `tree`, `spring`, `bipartite`, `planar`, `polygon`, `line` | không |
| Giá trị của orientation (4/4) | `down`, `right`, `up`, `left` | không |
| Giá trị của join (5/5) | `within-distance`, `unit-distance`, `diameter`, `hull`, `triangulation` | không |
| Khóa vẽ (5/5) | `layout`, `positions`, `root`, `colors-from`, `orientation` | không |

## `Graph…Path`

| Nhóm | Đã có | Chưa có |
| :--- | :--- | :--- |
| Kiểu nhập (0/1) | không | `search` |
| Trường kết quả (10/10) | `distance`, `path`, `distances`, `order`, `parents`, `steps`, `has-negative-cycle`, `diameter`, `radius`, `centers` | không |
| Giá trị của method (4/4) | `dijkstra`, `floyd-warshall`, `bfs`, `dfs` | không |
| Giá trị của view (2/2) | `graph`, `table` | không |
| Khóa vẽ (1/1) | `view` | không |

## `Graph…Tree`

| Nhóm | Đã có | Chưa có |
| :--- | :--- | :--- |
| Kiểu nhập (0/1) | không | `spanning` |
| Trường kết quả (4/4) | `weight`, `edges`, `steps`, `components` | không |
| Giá trị của method (2/2) | `kruskal`, `prim` | không |
| Giá trị của goal (2/2) | `min`, `max` | không |

## `Graph…Circuit`

| Nhóm | Đã có | Chưa có |
| :--- | :--- | :--- |
| Kiểu nhập (3/3) | `euler`, `hamilton`, `postman` | không |
| Trường kết quả (10/10) | `exists`, `path`, `weight`, `odd-vertices`, `duplicate-edges`, `extra-weight`, `satisfies-dirac`, `satisfies-ore`, `steps`, `longest-length` | không |
| Giá trị của method (2/2) | `fleury`, `hierholzer` | không |
| Giá trị của goal (2/2) | `min`, `max` | không |

## `Graph…Flow`

| Nhóm | Đã có | Chưa có |
| :--- | :--- | :--- |
| Kiểu nhập (0/2) | không | `flow`, `disjoint` |
| Trường kết quả (6/6) | `value`, `min-cut`, `flows`, `steps`, `min-cut-edges`, `disjoint-paths` | không |
| Giá trị của disjoint (2/2) | `edge`, `vertex` | không |

## `Graph…Matching`

| Nhóm | Đã có | Chưa có |
| :--- | :--- | :--- |
| Kiểu nhập (0/1) | không | `matching` |
| Trường kết quả (6/6) | `size`, `edges`, `vertex-cover`, `hall-violation`, `max-independent`, `steps` | không |

## `Graph…Coloring`

| Nhóm | Đã có | Chưa có |
| :--- | :--- | :--- |
| Kiểu nhập (4/4) | `vertex`, `edge`, `ramsey`, `five-color` | không |
| Trường kết quả (6/6) | `chromatic`, `colors`, `exists`, `classes`, `mono-clique`, `steps` | không |
| Giá trị của method (3/3) | `greedy`, `dsatur`, `exact` | không |

## `Graph…Extremal`

| Nhóm | Đã có | Chưa có |
| :--- | :--- | :--- |
| Kiểu nhập (4/4) | `clique`, `independent`, `max-cut`, `forbidden` | không |
| Trường kết quả (8/8) | `value`, `vertices`, `edges`, `is-free`, `witness`, `turan-bound`, `mantel-bound`, `zarankiewicz-bound` | không |

## `Graph…Tournament`

| Nhóm | Đã có | Chưa có |
| :--- | :--- | :--- |
| Kiểu nhập (3/3) | `edges`, `scores`, `graph` | không |
| Trường kết quả (7/7) | `scores`, `kings`, `cyclic-triples`, `path`, `max-cyclic-triples`, `is-valid-scores`, `circuit` | không |

## `Graph…Hull`

| Nhóm | Đã có | Chưa có |
| :--- | :--- | :--- |
| Kiểu nhập (0/1) | không | `points` |
| Trường kết quả (13/13) | `vertices`, `area`, `perimeter`, `diameter`, `width`, `enclosing-circle`, `diameter-pair`, `antipodal-pairs`, `jung-bound`, `reuleaux-area`, `reuleaux-perimeter`, `lune`, `steps` | không |
| Giá trị của method (3/3) | `graham`, `monotone-chain`, `jarvis` | không |

## `Graph…Lattice`

| Nhóm | Đã có | Chưa có |
| :--- | :--- | :--- |
| Kiểu nhập (0/1) | không | `polygon` |
| Trường kết quả (8/8) | `area`, `interior`, `boundary`, `interior-points`, `ehrhart`, `boundary-points`, `minkowski`, `minkowski-point` | không |

## `Graph…Farey`

| Nhóm | Đã có | Chưa có |
| :--- | :--- | :--- |
| Kiểu nhập (2/2) | `order`, `frobenius` | không |
| Trường kết quả (5/5) | `terms`, `count`, `tree`, `frobenius`, `representable-count` | không |

## `Graph…Tiling`

| Nhóm | Đã có | Chưa có |
| :--- | :--- | :--- |
| Kiểu nhập (0/1) | không | `board` |
| Trường kết quả (8/8) | `exists`, `placement`, `invariant`, `cells`, `black`, `white`, `invariant-sum`, `reason` | không |
| Giá trị của method (4/4) | `auto`, `chessboard`, `complex-roots`, `none` | không |
| Giá trị của view (4/4) | `chessboard`, `complex-roots`, `diagonal`, `placement` | không |
| Khóa vẽ (1/1) | `view` | không |

## `LP…System`

| Nhóm | Đã có | Chưa có |
| :--- | :--- | :--- |
| Kiểu nhập (0/1) | không | `equations` |
| Trường kết quả (14/14) | `status`, `rank`, `rank-augmented`, `det`, `solution`, `cramer-dets`, `inverse`, `free-vars`, `general-solution`, `det-polys`, `generic-status`, `cases`, `steps`, `casio-keys` | không |
| Giá trị của method (4/4) | `auto`, `gauss`, `cramer`, `inverse` | không |
| Khóa vẽ (1/1) | `param-values` | không |

## `LP…Matrix`

| Nhóm | Đã có | Chưa có |
| :--- | :--- | :--- |
| Kiểu nhập (5/5) | `entries`, `sum`, `power`, `scale`, `unary` | không |
| Trường kết quả (8/8) | `rows`, `cols`, `entries`, `rank`, `det`, `trace`, `value`, `steps` | không |
| Giá trị của op (8/8) | `add`, `sub`, `mul`, `smul`, `power`, `transpose`, `inv`, `dot` | không |

## `LP…Region`

| Nhóm | Đã có | Chưa có |
| :--- | :--- | :--- |
| Kiểu nhập (0/1) | không | `inequalities` |
| Trường kết quả (12/12) | `status`, `vertex-count`, `vertices`, `vertex-names`, `vertex-in`, `area`, `lattice`, `points-inside`, `is-bounded`, `is-empty`, `recession`, `steps` | không |
| Giá trị của outside (4/4) | `none`, `hatch`, `band`, `fill` | không |
| Khóa vẽ (3/3) | `outside`, `line-labels`, `overlay` | không |

## `LP…Objective`

| Nhóm | Đã có | Chưa có |
| :--- | :--- | :--- |
| Kiểu nhập (2/2) | `optimize`, `function` | không |
| Trường kết quả (11/11) | `coeffs`, `max-status`, `max-value`, `max-point`, `max-unique`, `min-status`, `min-value`, `min-point`, `min-unique`, `vertex-values`, `steps` | không |
| Giá trị của goal (3/3) | `max`, `min`, `both` | không |
| Giá trị của outside (4/4) | `none`, `hatch`, `band`, `fill` | không |
| Giá trị của view (2/2) | `graph`, `table` | không |
| Khóa vẽ (4/4) | `levels`, `outside`, `line-labels`, `view` | không |

## `LP…Reaction`

| Nhóm | Đã có | Chưa có |
| :--- | :--- | :--- |
| Kiểu nhập (0/1) | không | `equation` |
| Trường kết quả (6/6) | `status`, `reactants`, `products`, `species`, `coefficients`, `equation` | không |

## `Prob…Count`

| Nhóm | Đã có | Chưa có |
| :--- | :--- | :--- |
| Kiểu nhập (8/8) | `fact`, `perm`, `comb`, `comb-rep`, `multinomial`, `derangement`, `stirling2`, `catalan` | không |
| Trường kết quả (2/2) | `value`, `steps` | không |

## `Prob…Newton`

| Nhóm | Đã có | Chưa có |
| :--- | :--- | :--- |
| Kiểu nhập (1/1) | `binomial` | không |
| Trường kết quả (15/15) | `n`, `term-count`, `other`, `coeffs`, `powers`, `powers2`, `found`, `found-index`, `found-coeff`, `max-coeff`, `max-coeff-index`, `max-coeff-power`, `expansion`, `general-term`, `steps` | không |
| Giá trị của view (2/2) | `coefficients`, `pascal` | không |
| Khóa vẽ (1/1) | `view` | không |

## `Prob…Classical`

| Nhóm | Đã có | Chưa có |
| :--- | :--- | :--- |
| Kiểu nhập (1/1) | `counts` | không |
| Trường kết quả (5/5) | `n-a`, `n-omega`, `prob`, `complement-count`, `complement-prob` | không |

## `Prob…Urn`

| Nhóm | Đã có | Chưa có |
| :--- | :--- | :--- |
| Kiểu nhập (1/1) | `draws` | không |
| Trường kết quả (5/5) | `n-a`, `n-omega`, `prob`, `complement-count`, `complement-prob` | không |

## `Prob…SampleSpace`

| Nhóm | Đã có | Chưa có |
| :--- | :--- | :--- |
| Kiểu nhập (1/1) | `grid` | không |
| Trường kết quả (4/4) | `n-a`, `n-omega`, `prob`, `elements` | không |
| Giá trị của view (4/4) | `pair`, `sum`, `dot`, `symbol` | không |
| Khóa vẽ (1/1) | `view` | không |

## `Prob…IncExc`

| Nhóm | Đã có | Chưa có |
| :--- | :--- | :--- |
| Kiểu nhập (1/1) | `counts` | không |
| Trường kết quả (8/8) | `universe`, `union`, `neither`, `prob-union`, `prob-neither`, `at-least`, `exactly`, `exactly-zero` | không |

## `Prob…Events`

| Nhóm | Đã có | Chưa có |
| :--- | :--- | :--- |
| Kiểu nhập (1/1) | `events` | không |
| Trường kết quả (11/11) | `names`, `regions`, `region-probs`, `is-independent`, `is-exclusive`, `p-union`, `p-neither`, `p-given`, `query-prob`, `query-regions`, `p-only` | không |

## `Prob…Tree`

| Nhóm | Đã có | Chưa có |
| :--- | :--- | :--- |
| Kiểu nhập (4/4) | `branches`, `total`, `bayes`, `reverse` | không |
| Trường kết quả (15/15) | `prob`, `complement`, `numerator`, `denominator`, `posterior`, `branch-names`, `branch-probs`, `child-parents`, `child-names`, `child-probs`, `node-probs`, `leaf-probs`, `joint-probs`, `cond-probs`, `steps` | không |
| Giá trị của orientation (2/2) | `right`, `down` | không |
| Giá trị của layout (3/3) | `straight`, `orthogonal`, `curved` | không |
| Giá trị của view (2/2) | `tree`, `table` | không |
| Khóa vẽ (3/3) | `orientation`, `layout`, `view` | không |

## `Prob…Table`

| Nhóm | Đã có | Chưa có |
| :--- | :--- | :--- |
| Kiểu nhập (2/2) | `counts`, `probabilities` | không |
| Trường kết quả (11/11) | `nrows`, `ncols`, `total`, `independent`, `row-sums`, `col-sums`, `cells`, `branch-names`, `branch-probs`, `joint-probs`, `cond-probs` | không |
| Giá trị của first (2/2) | `row`, `col` | không |
| Giá trị của view (2/2) | `table`, `tree` | không |
| Khóa vẽ (1/1) | `view` | không |

## `Prob…Distribution`

| Nhóm | Đã có | Chưa có |
| :--- | :--- | :--- |
| Kiểu nhập (6/6) | `binomial`, `bernoulli`, `geometric`, `poisson`, `hypergeom`, `uniform` | không |
| Trường kết quả (15/15) | `support`, `pmf`, `cdf`, `mass`, `tail`, `mean`, `variance`, `median`, `mode`, `pmf-at`, `cdf-at`, `sf-at`, `query-prob`, `mean-square`, `sd` | không |
| Giá trị của view (3/3) | `bars`, `cdf`, `table` | không |
| Khóa vẽ (1/1) | `view` | không |

## `Prob…RV`

| Nhóm | Đã có | Chưa có |
| :--- | :--- | :--- |
| Kiểu nhập (5/5) | `table`, `cumulative`, `linear`, `sum`, `add` | không |
| Trường kết quả (14/14) | `n`, `x`, `p`, `cdf`, `mean`, `mean-square`, `variance`, `sd`, `median`, `modes`, `pmf-at`, `cdf-at`, `sf-at`, `query-prob` | không |
| Giá trị của view (3/3) | `bars`, `cdf`, `table` | không |
| Khóa vẽ (1/1) | `view` | không |

## `Seq…Progression`

| Nhóm | Đã có | Chưa có |
| :--- | :--- | :--- |
| Kiểu nhập (5/5) | `arithmetic`, `geometric`, `given`, `insert`, `check` | không |
| Trường kết quả (14/14) | `first-term`, `diff`, `ratio`, `term-n`, `sum-n`, `is-ap`, `is-gp`, `common`, `param-values`, `inserted`, `infinite-sum`, `solutions`, `steps`, `terms` | không |
| Giá trị của kind (2/2) | `ap`, `gp` | không |
| Giá trị của view (5/5) | `points`, `nested-squares`, `nested-triangles`, `bouncing-ball`, `table` | không |
| Giá trị của sign (2/2) | `positive`, `negative` | không |
| Khóa vẽ (1/1) | `view` | không |

## `Seq…Formula`

| Nhóm | Đã có | Chưa có |
| :--- | :--- | :--- |
| Kiểu nhập (4/4) | `closed`, `recurrence`, `derive`, `listed` | không |
| Trường kết quả (15/15) | `terms`, `diffs`, `limit`, `converges`, `closed-form`, `found-index`, `epsilon-index`, `is-monotonic`, `limit-status`, `limit-form`, `trend`, `poly-degree`, `char-roots`, `fixed-point`, `steps` | không |
| Giá trị của op (10/10) | `add`, `sub`, `mul`, `div`, `shift`, `reciprocal`, `partial-sum`, `difference`, `even-terms`, `odd-terms` | không |
| Giá trị của view (3/3) | `points`, `cobweb`, `table` | không |
| Khóa vẽ (1/1) | `view` | không |

## `Seq…Sum`

| Nhóm | Đã có | Chưa có |
| :--- | :--- | :--- |
| Kiểu nhập (1/1) | `sum` | không |
| Trường kết quả (6/6) | `total`, `partials`, `closed-form`, `found-index`, `infinite-sum`, `sum-kind` | không |

## `Seq…Induction`

| Nhóm | Đã có | Chưa có |
| :--- | :--- | :--- |
| Kiểu nhập (4/4) | `sum`, `divisibility`, `inequality`, `strong` | không |
| Trường kết quả (7/7) | `holds`, `base-holds`, `step-holds`, `base-left`, `base-right`, `first-failure`, `steps` | không |

## `Seq…Decimal`

| Nhóm | Đã có | Chưa có |
| :--- | :--- | :--- |
| Kiểu nhập (0/1) | không | `repeating` |
| Trường kết quả (5/5) | `fraction`, `period`, `numerator`, `denominator`, `steps` | không |

## `Seq…Finance`

| Nhóm | Đã có | Chưa có |
| :--- | :--- | :--- |
| Kiểu nhập (9/9) | `simple`, `compound`, `savings`, `annuity`, `loan`, `simple-goal`, `compound-goal`, `savings-goal`, `loan-by-payment` | không |
| Trường kết quả (14/14) | `future-value`, `present-value`, `interest`, `payment`, `real-value`, `found-periods`, `found-rate`, `schedule`, `effective-rate`, `total-paid`, `first-payment`, `last-payment`, `deposit`, `steps` | không |
| Giá trị của method (2/2) | `equal-payment`, `equal-principal` | không |
| Giá trị của period-unit (4/4) | `year`, `half-year`, `quarter`, `month` | không |
| Giá trị của timing (2/2) | `end`, `start` | không |
| Giá trị của view (4/4) | `balance`, `breakdown`, `cash-flow`, `table` | không |
| Giá trị của rate-unit (4/4) | `year`, `half-year`, `quarter`, `month` | không |
| Giá trị của compounding (5/5) | `year`, `half-year`, `quarter`, `month`, `continuous` | không |
| Khóa vẽ (1/1) | `view` | không |

## `Seq…Plans`

| Nhóm | Đã có | Chưa có |
| :--- | :--- | :--- |
| Kiểu nhập (1/1) | `compare` | không |
| Trường kết quả (5/5) | `best`, `totals`, `interests`, `difference`, `steps` | không |
| Giá trị của view (3/3) | `bars`, `lines`, `table` | không |
| Giá trị của by (3/3) | `interest`, `payment`, `total` | không |
| Khóa vẽ (2/2) | `view`, `by` | không |

## `Set…Finite`

| Nhóm | Đã có | Chưa có |
| :--- | :--- | :--- |
| Kiểu nhập (6/7) | `elements`, `rule`, `operation`, `powerset`, `between`, `expression` | `complement` |
| Trường kết quả (10/10) | `elements`, `size`, `subsets`, `power-count`, `is-empty`, `sum`, `min`, `max`, `groups`, `steps` | không |
| Giá trị của op (6/6) | `union`, `inter`, `diff`, `symdiff`, `cartesian`, `comp` | không |
| Giá trị của view (3/3) | `list`, `hasse`, `grid` | không |
| Giá trị của open-ends (4/4) | `none`, `lower`, `upper`, `both` | không |
| Giá trị của sort (3/3) | `none`, `ascending`, `descending` | không |
| Khóa vẽ (1/1) | `view` | không |

## `Set…Relation`

| Nhóm | Đã có | Chưa có |
| :--- | :--- | :--- |
| Kiểu nhập (3/3) | `compare`, `pairs`, `rule` | không |
| Trường kết quả (14/14) | `is-equal`, `is-subset`, `is-superset`, `is-disjoint`, `is-reflexive`, `is-symmetric`, `is-transitive`, `is-proper-subset`, `is-antisymmetric`, `is-equivalence`, `is-partial-order`, `pairs`, `size`, `steps` | không |

## `Set…RealSet`

| Nhóm | Đã có | Chưa có |
| :--- | :--- | :--- |
| Kiểu nhập (3/3) | `expression`, `inequality`, `operation` | không |
| Trường kết quả (17/17) | `normalized`, `intervals`, `kind`, `lower`, `upper`, `length`, `is-empty`, `is-bounded`, `contains`, `integers`, `integer-count`, `integer-sum`, `min-integer`, `max-integer`, `interval-count`, `is-all-reals`, `steps` | không |
| Giá trị của op (4/4) | `union`, `inter`, `diff`, `comp` | không |
| Giá trị của outside (2/2) | `none`, `hatch` | không |
| Khóa vẽ (2/2) | `with`, `outside` | không |

## `Set…Condition`

| Nhóm | Đã có | Chưa có |
| :--- | :--- | :--- |
| Kiểu nhập (8/8) | `subset`, `disjoint`, `nonempty`, `equal`, `meets`, `interval`, `length`, `integer-count` | không |
| Trường kết quả (5/5) | `condition`, `intervals`, `integers`, `integer-count`, `steps` | không |
| Giá trị của op (2/2) | `inter`, `union` | không |

## `Set…Venn`

| Nhóm | Đã có | Chưa có |
| :--- | :--- | :--- |
| Kiểu nhập (2/2) | `counts`, `sets` | không |
| Trường kết quả (13/13) | `universe`, `union`, `neither`, `regions`, `min-inter`, `max-inter`, `at-least`, `exactly`, `min-union`, `max-union`, `min-neither`, `max-neither`, `steps` | không |

## `Set…Hierarchy`

| Nhóm | Đã có | Chưa có |
| :--- | :--- | :--- |
| Kiểu nhập (0/1) | không | `samples` |
| Trường kết quả (1/1) | `smallest` | không |

## `Set…Logic`

| Nhóm | Đã có | Chưa có |
| :--- | :--- | :--- |
| Kiểu nhập (5/5) | `expression`, `compare`, `inference`, `quantifier`, `condition` | không |
| Trường kết quả (18/18) | `result`, `is-tautology`, `is-contradiction`, `is-equiv`, `is-valid`, `is-necessary`, `is-sufficient`, `truth-values`, `negation`, `counterexample`, `subexpressions`, `true-count`, `cnf`, `dnf`, `witness`, `condition-kind`, `reverse-counterexample`, `steps` | không |
| Giá trị của form-of (8/8) | `simplified`, `negation`, `de-morgan`, `cnf`, `dnf`, `converse`, `contrapositive`, `inverse` | không |
| Giá trị của quantifier (2/2) | `forall`, `exists` | không |
| Giá trị của view (1/1) | `truth-table` | không |
| Khóa vẽ (1/1) | `view` | không |

## `Set…Karnaugh`

| Nhóm | Đã có | Chưa có |
| :--- | :--- | :--- |
| Kiểu nhập (2/2) | `minterms`, `expression` | không |
| Trường kết quả (8/8) | `simplified`, `implicants`, `literal-count`, `minterms`, `maxterms`, `groups`, `product-of-sums`, `steps` | không |

## `Stat…Dataset`

| Nhóm | Đã có | Chưa có |
| :--- | :--- | :--- |
| Kiểu nhập (8/8) | `values`, `frequencies`, `relative`, `cumulative`, `range`, `random-rows`, `derive`, `grouped` | không |
| Trường kết quả (40/40) | `n`, `values`, `freqs`, `relative`, `cumulative`, `mean`, `median`, `modes`, `variance`, `sample-variance`, `sd`, `cv`, `quartiles`, `deciles`, `percentiles`, `quantile`, `trimmed-mean`, `fences`, `outliers`, `count-at`, `freq-at`, `sum`, `sum-squares`, `sum-dev-squares`, `min`, `max`, `range`, `iqr`, `mean-abs-dev`, `geometric-mean`, `harmonic-mean`, `skewness`, `kurtosis`, `standard-error`, `quartile-coefficient`, `sample-sd`, `sample-cv`, `outlier-count`, `steps`, `median-abs-dev` | không |
| Giá trị của op (15/15) | `filter`, `slice`, `sort`, `map`, `linear`, `center`, `standardize`, `min-max`, `trim`, `trim-outliers`, `top`, `merge`, `append`, `expand`, `round` | không |
| Giá trị của sort (6/6) | `none`, `ascending`, `descending`, `most-frequent`, `least-frequent`, `alphabetical` | không |
| Giá trị của quantile-method (3/3) | `school`, `inclusive`, `exclusive` | không |
| Giá trị của view (7/7) | `bars`, `pie`, `box`, `points`, `ogive`, `cdf`, `table` | không |
| Giá trị của by (3/3) | `frequency`, `relative`, `cumulative` | không |
| Giá trị của outlier-method (2/2) | `iqr`, `z-score` | không |
| Giá trị của pick (4/4) | `highest`, `lowest`, `most-frequent`, `least-frequent` | không |
| Khóa vẽ (2/2) | `view`, `by` | không |

## `Stat…Grouped`

| Nhóm | Đã có | Chưa có |
| :--- | :--- | :--- |
| Kiểu nhập (8/8) | `frequencies`, `relative`, `cumulative`, `density`, `midpoints`, `uniform`, `group`, `rebin` | không |
| Trường kết quả (30/30) | `n`, `lowers`, `uppers`, `midpoints`, `widths`, `freqs`, `relative`, `cumulative`, `densities`, `percents`, `mean`, `median`, `modal-class`, `variance`, `sd`, `quartiles`, `deciles`, `percentiles`, `quantile`, `quartile-class`, `range`, `iqr`, `cv`, `sample-variance`, `sample-sd`, `is-contiguous`, `is-equal-width`, `steps`, `min`, `max` | không |
| Giá trị của closed (2/2) | `left`, `right` | không |
| Giá trị của view (4/4) | `histogram`, `polygon`, `ogive`, `table` | không |
| Giá trị của by (5/5) | `frequency`, `relative`, `cumulative`, `cumulative-relative`, `density` | không |
| Giá trị của bin-rule (5/5) | `sturges`, `rice`, `scott`, `freedman-diaconis`, `equal-count` | không |
| Khóa vẽ (2/2) | `view`, `by` | không |

## `Stat…Bivariate`

| Nhóm | Đã có | Chưa có |
| :--- | :--- | :--- |
| Kiểu nhập (3/3) | `pairs`, `datasets`, `derive` | không |
| Trường kết quả (25/25) | `n`, `mean-x`, `mean-y`, `var-x`, `var-y`, `sd-x`, `sd-y`, `covariance`, `corr`, `slope`, `intercept`, `predicted`, `residuals`, `x-vals`, `y-vals`, `sum-x`, `sum-squares-x`, `sample-covariance`, `r-squared`, `equation`, `steps`, `sample-var-x`, `sample-var-y`, `sample-sd-x`, `sample-sd-y` | không |
| Giá trị của view (2/2) | `scatter`, `regression` | không |
| Khóa vẽ (1/1) | `view` | không |

## `Stat…Contingency`

| Nhóm | Đã có | Chưa có |
| :--- | :--- | :--- |
| Kiểu nhập (1/1) | `counts` | không |
| Trường kết quả (12/12) | `total`, `cells`, `row-totals`, `col-totals`, `expected`, `row-profile`, `col-profile`, `slice`, `chi-square`, `cramers-v`, `steps`, `cell-probs` | không |
| Giá trị của view (2/2) | `table`, `bars` | không |
| Khóa vẽ (1/1) | `view` | không |

## `Stat…Series`

| Nhóm | Đã có | Chưa có |
| :--- | :--- | :--- |
| Kiểu nhập (3/3) | `single`, `multiple`, `derive` | không |
| Trường kết quả (7/7) | `values`, `labels`, `growth`, `growth-rate`, `mean`, `total`, `average-growth-rate` | không |
| Giá trị của op (4/4) | `append`, `slice`, `concat`, `pick` | không |
| Giá trị của view (4/4) | `lines`, `bars`, `stacked`, `table` | không |
| Khóa vẽ (1/1) | `view` | không |

## `Trig…Angle`

| Nhóm | Đã có | Chưa có |
| :--- | :--- | :--- |
| Kiểu nhập (3/3) | `measure`, `from-value`, `list` | không |
| Trường kết quả (15/15) | `rad`, `deg`, `principal`, `sin`, `cos`, `tan`, `cot`, `quadrant`, `candidates`, `turns`, `dms`, `range`, `count`, `result`, `steps` | không |
| Giá trị của unit (2/2) | `deg`, `rad` | không |
| Giá trị của ratio-name (4/4) | `sin`, `cos`, `tan`, `cot` | không |
| Giá trị của view (4/4) | `unit-circle`, `arc`, `axis-line`, `table` | không |
| Khóa vẽ (1/1) | `view` | không |

## `Trig…Equation`

| Nhóm | Đã có | Chưa có |
| :--- | :--- | :--- |
| Kiểu nhập (0/1) | không | `equation` |
| Trường kết quả (7/7) | `status`, `roots`, `count`, `general`, `families`, `excluded`, `steps` | không |
| Giá trị của unit (2/2) | `deg`, `rad` | không |

## `Trig…Inequality`

| Nhóm | Đã có | Chưa có |
| :--- | :--- | :--- |
| Kiểu nhập (0/1) | không | `inequality` |
| Trường kết quả (5/5) | `status`, `general`, `intervals`, `steps`, `count` | không |
| Giá trị của unit (2/2) | `deg`, `rad` | không |

## `Trig…RootSet`

| Nhóm | Đã có | Chưa có |
| :--- | :--- | :--- |
| Kiểu nhập (2/3) | `families`, `combine` | `exclude` |
| Trường kết quả (11/11) | `families`, `roots`, `count`, `sum`, `points`, `sum-over-pi`, `smallest-positive`, `largest-negative`, `steps`, `general`, `excluded` | không |

## `Trig…Condition`

| Nhóm | Đã có | Chưa có |
| :--- | :--- | :--- |
| Kiểu nhập (0/1) | không | `solvable` |
| Trường kết quả (6/6) | `condition`, `intervals`, `integers`, `integer-count`, `integer-sum`, `steps` | không |

## `Trig…Transform`

| Nhóm | Đã có | Chưa có |
| :--- | :--- | :--- |
| Kiểu nhập (2/2) | `rewrite`, `verify` | không |
| Trường kết quả (4/4) | `result`, `is-valid`, `counterexample`, `steps` | không |
| Giá trị của form-of (7/7) | `simplified`, `expanded`, `product`, `sum`, `reduced`, `single-wave`, `lowered-power` | không |

## `Trig…Wave`

| Nhóm | Đã có | Chưa có |
| :--- | :--- | :--- |
| Kiểu nhập (3/4) | `formula`, `motion`, `elevation` | `ferris-wheel` |
| Trường kết quả (18/18) | `amplitude`, `period`, `phase`, `min-val`, `max-val`, `value-at`, `reaches`, `height`, `range`, `max-at`, `min-at`, `parity`, `shift`, `reach-times`, `distance`, `steps`, `asymptotes`, `roots` | không |
| Giá trị của view (3/3) | `graph`, `scene`, `sign-table` | không |
| Khóa vẽ (2/2) | `view`, `with` | không |

## `Trig…Triangle`

| Nhóm | Đã có | Chưa có |
| :--- | :--- | :--- |
| Kiểu nhập (3/3) | `parts`, `sides`, `points` | không |
| Trường kết quả (18/18) | `a`, `b`, `c`, `angle-a`, `angle-b`, `angle-c`, `area`, `circumradius`, `inradius`, `heights`, `medians`, `status`, `perimeter`, `semiperimeter`, `is-right`, `solution-count`, `vertices`, `steps` | không |
| Giá trị của branch (2/2) | `acute`, `obtuse` | không |
