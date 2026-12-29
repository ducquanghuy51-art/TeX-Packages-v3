# Phụ lục B. Đối tượng, kiểu nhập, trường, khóa

Sinh từ `doi-tuong.toml`, `khoa.tsv`, `khoa-ve.tsv` bằng `kiem.py`.

79 đối tượng, 343 kiểu nhập, 317 khóa nhập, 36 khóa vẽ, 817 trường.

## `fastgeo`

### `Point`

Điểm trong mặt phẳng hoặc không gian.

| Kiểu nhập | Phải có | Có thể thêm |
| :--- | :--- | :--- |
| coords | `coords` | `triangle` |
| polar | `angle`, `radius` | `center` |
| cylindrical | `cylindrical` |  |
| spherical | `spherical` |  |
| midpoint | `midpoint-of` |  |
| centroid | `centroid-of` | `weights` |
| divide | `divides`, `ratio` |  |
| parallelogram | `parallelogram-of` |  |
| foot | `foot-of`, `onto` |  |
| intersection | `meet` | `farthest-from`, `index`, `nearest-to`, `other-than`, `within` |
| on-object | `on`, `position` |  |
| weights | `triangle`, `weights` | `system` |
| triangle-point | `triangle`, `which` | `at`, `line` |
| conjugate | `conjugate`, `conjugate-of`, `triangle` |  |
| harmonic | `harmonic-of` |  |
| pole | `circle`, `pole-of` |  |
| similarity-center | `similarity-of` | `side` |
| limit-point | `limit-of` | `index` |
| arc-midpoint | `arc-midpoint-of`, `circle` | `avoids-point`, `index` |
| random | `random-on` | `count`, `domain`, `seed` |
| random-in | `random-in` | `count`, `seed` |
| random-box | `random-box` | `count`, `seed` |

- `within`: `line`, `ray`, `segment`
- `system`: `barycentric`, `trilinear`
- `conjugate`: `isogonal`, `isotomic`, `cyclocevian`
- `side`: `internal`, `external`
- `which`: `orthopole`, `terquem`
- Khóa vẽ riêng: `label-position`
- Trường: `x`, `y`, `z`, `coords`, `barycentric`, `trilinear`

### `Line`

Đường thẳng, đoạn, tia, vectơ.

| Kiểu nhập | Phải có | Có thể thêm |
| :--- | :--- | :--- |
| points | `points` | `unit-length` |
| equation | `eq` |  |
| parallel | `parallel-to`, `through` |  |
| perpendicular | `perpendicular-to`, `through` |  |
| slope | `slope`, `through` |  |
| angle | `angle`, `through` | `length` |
| direction | `direction`, `through` |  |
| bisector | `bisects` | `index`, `side` |
| perpendicular-bisector | `midperp-of` |  |
| common-perpendicular | `common-perp-of` |  |
| tangent | `tangent-to` | `index`, `parallel-to`, `side`, `through` |
| chord | `chord-length`, `circle` | `angle`, `index`, `parallel-to`, `through` |
| radical-axis | `radical-axis-of` |  |
| polar | `circle`, `polar-of` |  |
| planes | `meet` |  |
| isogonal | `isogonal-of`, `points` |  |
| triangle-line | `triangle`, `which` | `at` |

- `side`: `internal`, `external`
- `which`: `euler`, `simson`, `steiner`, `lemoine`, `orthic`, `droz-farny`, `trilinear-polar`, `altitude`, `median`, `internal-bisector`, `external-bisector`, `symmedian`, `splitter`, `cleaver`, `external-bisector-axis`
- `extent`: `line`, `segment`, `ray`, `vector`
- Khóa vẽ riêng: `extent`, `label-position`
- Trường: `a`, `b`, `c`, `slope`, `angle`, `direction`, `length`, `midpoint`, `contacts`

### `Circle`

Đường tròn, trong mặt phẳng hoặc trong không gian.

| Kiểu nhập | Phải có | Có thể thêm |
| :--- | :--- | :--- |
| center-radius | `center`, `radius` |  |
| center-through | `center`, `through` |  |
| points | `points` |  |
| diameter | `diameter` |  |
| equation | `eq` |  |
| section | `meet` |  |
| triangle-circle | `triangle`, `which` | `at` |
| tangent | `tangent-to` | `contact`, `index`, `radius`, `through` |
| apollonius | `divides`, `ratio` |  |
| coaxial | `coaxial-with`, `position` |  |
| orthogonal | `orthogonal-to` | `through` |

- `which`: `incircle`, `circumcircle`, `nine-point`, `excircle-a`, `excircle-b`, `excircle-c`, `mixtilinear-a`, `mixtilinear-b`, `mixtilinear-c`, `ex-mixtilinear-a`, `ex-mixtilinear-b`, `ex-mixtilinear-c`, `hagge`, `terquem`, `spieker`, `brocard`, `taylor`, `apollonius-a`, `apollonius-b`, `apollonius-c`
- `contact`: `external`, `internal`, `soddy-outer`, `soddy-inner`
- Trường: `center`, `radius`, `area`, `circumference`, `eq`, `contacts`

### `Sphere`

Mặt cầu.

| Kiểu nhập | Phải có | Có thể thêm |
| :--- | :--- | :--- |
| center-radius | `center`, `radius` |  |
| center-through | `center`, `through` |  |
| points | `points` |  |
| diameter | `diameter` |  |
| equation | `eq` |  |
| tangent | `center`, `tangent-to` |  |

- Trường: `center`, `radius`, `volume`, `surface-area`, `eq`

### `Arc`

Cung tròn, hình quạt, hình viên phân, hình vành khăn.

| Kiểu nhập | Phải có | Có thể thêm |
| :--- | :--- | :--- |
| angles | `circle`, `from-angle`, `to-angle` | `inner-radius`, `shape` |
| points | `points` | `inner-radius`, `shape` |
| chord | `chord`, `circle` | `inner-radius`, `shape`, `side` |
| inscribed | `chord`, `inscribed-angle` | `inner-radius`, `shape`, `side` |

- `shape`: `arc`, `sector`, `segment`, `annulus`
- `side`: `left`, `right`
- Trường: `length`, `area`, `chord`, `midpoint`

### `Triangle`

Tam giác, các tâm của nó, và tam giác dẫn xuất.

| Kiểu nhập | Phải có | Có thể thêm |
| :--- | :--- | :--- |
| points | `points` |  |
| sides | `sides` | `angles` |
| derived | `triangle`, `which` | `at`, `circle` |

- `which`: `medial`, `orthic`, `intouch`, `extouch`, `tangential`, `euler`, `polar`, `anticomplementary`, `cevian`, `pedal`, `antipedal`, `cevian-nest`, `morley`, `excentral`, `symmedian`, `macbeath`, `napoleon-outer`, `napoleon-inner`, `johnson`
- Trường: `vertices`, `area`, `perimeter`, `semiperimeter`, `sides`, `angles`, `circumradius`, `inradius`, `exradii`, `centroid`, `circumcenter`, `incenter`, `orthocenter`, `excenter-a`, `excenter-b`, `excenter-c`, `nine-point`, `nagel`, `gergonne`, `symmedian`, `spieker`, `mittenpunkt`, `bevan`, `de-longchamps`, `feuerbach`, `feuerbach-points`, `fermat-1`, `fermat-2`, `isodynamic-1`, `isodynamic-2`, `brocard-1`, `brocard-2`, `brocard-center`, `brocard-midpoint`, `schiffler`, `kosnita`, `taylor`, `johnson`, `musselman`, `soddy-inner`, `soddy-outer`, `apollonius-centers`, `contacts`, `midpoints`, `altitude-feet`, `bisector-feet`, `symmedian-feet`, `euler-points`

### `Polygon`

Đa giác.

| Kiểu nhập | Phải có | Có thể thêm |
| :--- | :--- | :--- |
| points | `points` |  |
| regular | `center`, `n`, `radius` |  |

- Trường: `vertices`, `area`, `signed-area`, `perimeter`, `is-convex`, `centroid`

### `Conic`

Elip, hyperbol, parabol.

| Kiểu nhập | Phải có | Có thể thêm |
| :--- | :--- | :--- |
| axes | `kind`, `semi-axes` | `angle`, `center` |
| vertex | `focal-parameter`, `vertex` | `angle` |
| focus-directrix | `directrix`, `focus` | `eccentricity` |
| foci | `foci`, `semi-major` |  |
| equation | `eq` |  |
| points | `points` |  |

- `kind`: `ellipse`, `hyperbola`
- Trường: `kind`, `center`, `foci`, `vertices`, `directrices`, `asymptotes`, `eccentricity`, `area`, `arc-length`, `eq`, `canonical-eq`

### `Plane`

Mặt phẳng trong không gian.

| Kiểu nhập | Phải có | Có thể thêm |
| :--- | :--- | :--- |
| points | `points` |  |
| lines | `lines` |  |
| equation | `eq` |  |
| normal | `normal`, `through` |  |
| directions | `directions`, `through` |  |
| parallel | `parallel-to`, `through` |  |
| perpendicular | `perpendicular-to`, `through` |  |
| perpendicular-bisector | `midperp-of` |  |
| bisector | `bisects` | `index` |
| tangent | `tangent-to`, `through` |  |
| radical-plane | `radical-axis-of` |  |

- Khóa vẽ riêng: `label-position`
- Trường: `a`, `b`, `c`, `d`, `normal`

### `Solid`

Khối trong không gian. Khóa `kind` chọn kiểu nhập.

| Kiểu nhập | Phải có | Có thể thêm |
| :--- | :--- | :--- |
| tetrahedron | `points` |  |
| box | `sizes` | `at` |
| pyramid | `apex`, `base` |  |
| prism | `base` | `height`, `vector` |
| cone | `center`, `height`, `radius` | `direction` |
| cylinder | `center`, `height`, `radius` | `direction` |
| polyhedron | `faces` |  |

- Trường: `volume`, `surface-area`, `lateral-area`, `center`, `radius`

### `Transform`

Phép biến hình của điểm, đường, đường tròn, mặt cầu, đa giác, conic. Khóa `kind` chọn kiểu nhập.

| Kiểu nhập | Phải có | Có thể thêm |
| :--- | :--- | :--- |
| translation | `object`, `vector` |  |
| rotation | `angle`, `center`, `object` |  |
| axis-rotation | `angle`, `axis`, `object` |  |
| line-reflection | `axis`, `object` |  |
| plane-reflection | `object`, `plane` |  |
| point-reflection | `center`, `object` |  |
| glide-reflection | `axis`, `object`, `vector` |  |
| homothety | `center`, `object`, `ratio` |  |
| spiral | `angle`, `center`, `object`, `ratio` | `axis` |
| inversion | `circle`, `object` |  |
| between | `from-object`, `to-object` |  |

- Trường: `image`, `matrix`, `center`, `angle`, `ratio`

### `Measure`

Đại lượng giữa các đối tượng. Khóa `kind` chọn kiểu nhập.

| Kiểu nhập | Phải có | Có thể thêm |
| :--- | :--- | :--- |
| distance | `objects` |  |
| angle | `objects` | `directed`, `unit` |
| power | `objects` |  |
| tangent-length | `objects` |  |

- `unit`: `deg`, `rad`
- Trường: `value`, `sin`, `cos`

### `Relation`

Kiểm tra một quan hệ hình học là đúng hay sai. Khóa `kind` chọn kiểu nhập.

| Kiểu nhập | Phải có | Có thể thêm |
| :--- | :--- | :--- |
| between | `objects` | `assert`, `tolerance` |
| bisector | `objects` | `assert`, `tolerance` |
| collinear | `objects` | `assert`, `tolerance` |
| concurrent | `objects` | `assert`, `tolerance` |
| concyclic | `objects` | `assert`, `tolerance` |
| equal-distances | `objects` | `assert`, `tolerance` |
| equal-power | `objects` | `assert`, `tolerance` |
| has-power | `objects`, `value` | `assert`, `tolerance` |
| inside | `objects` | `assert`, `strict`, `tolerance` |
| midpoint | `objects` | `assert`, `tolerance` |
| parallel | `objects` | `assert`, `tolerance` |
| perpendicular | `objects` | `assert`, `tolerance` |
| supplementary | `objects` | `assert`, `tolerance` |
| tangent | `objects` | `assert`, `tolerance` |

- Trường: `holds`, `error`

### `Theorem`

Đường, điểm, đường tròn của một cấu hình nhiều điểm. Khóa `kind` chọn kiểu nhập.

| Kiểu nhập | Phải có | Có thể thêm |
| :--- | :--- | :--- |
| desargues | `objects` |  |
| pappus | `points` |  |
| pascal | `points` |  |
| newton | `points` |  |
| miquel | `objects` |  |
| monge | `objects` |  |
| poncelet | `points` |  |
| butterfly | `circle`, `lines`, `midpoint` |  |

- Trường: `line`, `point`, `circle`, `points`

### `Mark`

Dấu trên hình: góc, góc vuông, đoạn bằng nhau, song song, độ dài, nhãn. Khóa `kind` chọn kiểu nhập.

| Kiểu nhập | Phải có | Có thể thêm |
| :--- | :--- | :--- |
| angle | `points` | `count`, `directed`, `label`, `radius`, `reflex` |
| right-angle | `points` | `radius` |
| equal | `segments` | `count` |
| parallel | `segments` | `count` |
| length | `points` | `label`, `offset`, `side` |
| label | `at`, `label` |  |

- `side`: `left`, `right`
- Khóa vẽ riêng: `label-position`

### `Locus`

Điểm phụ thuộc tham số: quỹ tích, quét, giá trị lớn nhất hoặc nhỏ nhất.

| Kiểu nhập | Phải có | Có thể thêm |
| :--- | :--- | :--- |
| trace | `domain`, `point`, `var` | `is-cycle`, `steps` |
| optimize | `domain`, `goal`, `measure`, `var` | `steps` |

- `goal`: `max`, `min`, `both`
- Trường: `points`, `value`, `at`, `max`, `min`, `max-at`, `min-at`

## `fastfunc`

### `Function`

Hàm một biến và khảo sát.

| Kiểu nhập | Phải có | Có thể thêm |
| :--- | :--- | :--- |
| formula | `expr` | `at`, `domain`, `params`, `var` |
| pieces | `pieces` | `at`, `domain`, `params`, `var` |
| compose | `compose` | `at`, `domain`, `params`, `var` |
| shift | `change`, `function` | `at`, `domain`, `params`, `var` |
| inverse | `inverse-of` | `at`, `domain`, `params`, `var` |
| accumulation | `integral-of`, `lower` | `at`, `domain`, `params`, `start-value`, `var` |
| spline | `points` | `at`, `domain`, `interpolation`, `params`, `slopes`, `var` |

- `view`: `graph`, `variation-table`, `sign-table`, `value-table`
- `interpolation`: `linear`, `cubic`
- Khóa vẽ riêng: `between`, `partition`, `tangents-at`, `view`
- Trường: `expr`, `value`, `domain`, `range`, `symmetry`, `continuity`, `differentiability`, `roots`, `extrema`, `inflections`, `asymptotes`, `monotonic`, `concavity`, `signs`, `values`, `derivative`, `func-class`, `excluded`, `period`, `center`, `intercept`, `root-count`, `turning-count`

### `Calculus`

Một phép tính giải tích trên hàm. Khóa `op` chọn kiểu nhập.

| Kiểu nhập | Phải có | Có thể thêm |
| :--- | :--- | :--- |
| limit | `at`, `function` | `side` |
| deriv | `function` | `at`, `order` |
| tangent | `at`, `function` |  |
| tangent-through | `function`, `through` |  |
| tangent-slope | `function`, `slope` |  |
| normal | `at`, `function` |  |
| integral | `function`, `lower`, `upper` |  |
| area | `between`, `lower`, `upper` |  |
| volume | `between`, `lower`, `upper` | `axis`, `method`, `slices` |
| arc-length | `function`, `lower`, `upper` |  |
| surface-area | `function`, `lower`, `upper` | `axis` |
| centroid | `between`, `lower`, `upper` |  |
| riemann | `function`, `lower`, `steps`, `upper` | `sample` |
| optimum | `function`, `lower`, `upper` | `goal` |
| taylor | `at`, `function`, `order` |  |
| kinematics | `function` | `at`, `lower`, `upper` |
| intersections | `between` | `domain` |
| line-relation | `between` |  |

- `side`: `left`, `right`
- `sample`: `left`, `right`, `midpoint`, `trapezoid`
- `method`: `disk`, `washer`, `shell`, `section`
- `goal`: `max`, `min`
- Trường: `result`, `expr`, `points`, `line`, `value-at`, `count`, `error`, `relation`, `position`, `velocity`, `acceleration`, `distance`, `displacement`, `speeding-up`, `slowing-down`, `slices`, `range-min`, `range-max`

### `Curve`

Đường cong phẳng không phải đồ thị hàm.

| Kiểu nhập | Phải có | Có thể thêm |
| :--- | :--- | :--- |
| implicit | `eq` |  |
| parametric | `domain`, `x-expr`, `y-expr` |  |
| polar | `domain`, `r-expr` |  |

- Trường: `path`, `conic-type`, `center`, `foci`, `vertices`, `axes`, `eccentricity`, `slope`, `analysis`, `period`

### `ODE`

Phương trình vi phân cấp một, nghiệm số.

| Kiểu nhập | Phải có | Có thể thêm |
| :--- | :--- | :--- |
| initial | `eq`, `initial`, `upper` | `method`, `step-size` |

- `method`: `euler`, `rk4`
- Trường: `points`, `final-value`, `status`

### `Condition`

Điều kiện của tham số để hàm có tính chất cho trước. Khóa `kind` chọn kiểu nhập.

| Kiểu nhập | Phải có | Có thể thêm |
| :--- | :--- | :--- |
| roots | `function`, `param` | `count`, `domain`, `rhs` |
| extrema | `function`, `param` | `count`, `domain` |
| monotonic | `function`, `param` | `domain`, `trend` |
| line-meets | `function`, `line`, `param` | `count` |
| extrema-position | `extrema-sides`, `function`, `param` |  |
| extrema-relation | `function`, `param`, `relation`, `value` |  |
| extrema-triangle | `function`, `param`, `triangle-shape` | `value` |
| asymptotes | `function`, `param` | `count` |
| asymptote-area | `function`, `param`, `value` |  |

- `trend`: `increasing`, `decreasing`
- `extrema-sides`: `opposite`, `both-positive`, `both-negative`
- `relation`: `sum-of-squares`, `distance`
- `triangle-shape`: `right-isosceles`, `equilateral`, `area`, `angle`, `circumradius`
- Trường: `condition`, `intervals`, `cases`

### `Surface`

Mặt cong và khối tròn xoay để vẽ.

| Kiểu nhập | Phải có | Có thể thêm |
| :--- | :--- | :--- |
| formula | `domain`, `expr` | `steps` |
| revolve | `axis`, `between`, `lower`, `upper` |  |

- Trường: `points`

## `fastgraph`

### `Graph`

Đồ thị.

| Kiểu nhập | Phải có | Có thể thêm |
| :--- | :--- | :--- |
| edges | `edges` | `directed`, `max-power`, `multiple`, `vertices` |
| matrix | `matrix` | `directed`, `max-power`, `multiple`, `vertices` |
| family | `family` | `directed`, `k`, `max-power`, `multiple`, `n`, `sizes` |
| prufer | `prufer` | `directed`, `max-power`, `multiple` |
| points | `join`, `points` | `directed`, `max-power`, `multiple`, `threshold` |
| derive | `graph`, `op` | `directed`, `edges`, `max-power`, `multiple`, `vertices` |
| degrees | `degree-sequence` | `directed`, `max-power`, `multiple` |

- `family`: `complete`, `bipartite`, `cycle`, `path`, `wheel`, `star`, `grid`, `regular`, `turan`, `petersen`, `windmill`, `tournament`
- `op`: `complement`, `line-graph`, `subgraph`, `remove`, `contract`, `subdivide`, `closure`, `dual`
- `layout`: `circle`, `grid`, `tree`, `spring`, `bipartite`, `planar`, `polygon`, `line`
- `orientation`: `down`, `right`, `up`, `left`
- `join`: `within-distance`, `unit-distance`, `diameter`, `hull`, `triangulation`
- Khóa vẽ riêng: `colors-from`, `layout`, `orientation`, `positions`, `root`
- Trường: `num-v`, `num-e`, `degrees`, `components`, `is-connected`, `is-bipartite`, `bridges`, `adjacency`, `incidence`, `laplacian`, `spectrum`, `prufer`, `triangles`, `vertices`, `edges`, `weight-matrix`, `walks`, `distance-matrix`, `diameter`, `radius`, `centers`, `articulation-points`, `vertex-connectivity`, `edge-connectivity`, `is-strongly-connected`, `strong-components`, `odd-vertices`, `odd-cycle`, `is-planar`, `faces`, `kuratowski`, `is-tree`, `has-cycle`, `spanning-trees`, `is-graphical`, `is-friendship`

### `Path`

Đường đi và duyệt.

| Kiểu nhập | Phải có | Có thể thêm |
| :--- | :--- | :--- |
| search | `graph` | `method`, `source`, `target` |

- `method`: `dijkstra`, `floyd-warshall`, `bfs`, `dfs`
- `view`: `graph`, `table`
- Khóa vẽ riêng: `view`
- Trường: `distance`, `path`, `distances`, `order`, `parents`, `steps`, `has-negative-cycle`, `diameter`, `radius`, `centers`

### `Tree`

Cây khung.

| Kiểu nhập | Phải có | Có thể thêm |
| :--- | :--- | :--- |
| spanning | `graph` | `goal`, `method`, `source` |

- `method`: `kruskal`, `prim`
- `goal`: `min`, `max`
- Trường: `weight`, `edges`, `steps`, `components`

### `Circuit`

Chu trình Euler, Hamilton, người đưa thư. Khóa `kind` chọn kiểu nhập.

| Kiểu nhập | Phải có | Có thể thêm |
| :--- | :--- | :--- |
| euler | `graph` | `method`, `source` |
| hamilton | `graph` | `closed-walk`, `goal`, `source` |
| postman | `graph` | `source` |

- `method`: `fleury`, `hierholzer`
- `goal`: `min`, `max`
- Trường: `exists`, `path`, `weight`, `odd-vertices`, `duplicate-edges`, `extra-weight`, `satisfies-dirac`, `satisfies-ore`, `steps`, `longest-length`

### `Flow`

Luồng cực đại.

| Kiểu nhập | Phải có | Có thể thêm |
| :--- | :--- | :--- |
| flow | `graph`, `source`, `target` |  |
| disjoint | `disjoint`, `graph`, `source`, `target` |  |

- `disjoint`: `edge`, `vertex`
- Trường: `value`, `min-cut`, `flows`, `steps`, `min-cut-edges`, `disjoint-paths`

### `Matching`

Ghép cặp.

| Kiểu nhập | Phải có | Có thể thêm |
| :--- | :--- | :--- |
| matching | `graph` | `left`, `right` |

- Trường: `size`, `edges`, `vertex-cover`, `hall-violation`, `max-independent`, `steps`

### `Coloring`

Tô màu. Khóa `kind` chọn kiểu nhập.

| Kiểu nhập | Phải có | Có thể thêm |
| :--- | :--- | :--- |
| vertex | `graph` | `colors`, `method` |
| edge | `graph` | `colors` |
| ramsey | `colors`, `graph`, `sizes` |  |
| five-color | `graph` |  |

- `method`: `greedy`, `dsatur`, `exact`
- Trường: `chromatic`, `colors`, `exists`, `classes`, `mono-clique`, `steps`

### `Extremal`

Đại lượng cực trị. Khóa `kind` chọn kiểu nhập.

| Kiểu nhập | Phải có | Có thể thêm |
| :--- | :--- | :--- |
| clique | `graph` |  |
| independent | `graph` |  |
| max-cut | `graph` |  |
| forbidden | `graph`, `subgraph` |  |

- Trường: `value`, `vertices`, `edges`, `is-free`, `witness`, `turan-bound`, `mantel-bound`, `zarankiewicz-bound`

### `Tournament`

Giải đấu vòng tròn.

| Kiểu nhập | Phải có | Có thể thêm |
| :--- | :--- | :--- |
| edges | `edges` | `vertices` |
| scores | `scores` |  |
| graph | `graph` |  |

- Trường: `scores`, `kings`, `cyclic-triples`, `path`, `max-cyclic-triples`, `is-valid-scores`, `circuit`

### `Hull`

Bao lồi của tập điểm.

| Kiểu nhập | Phải có | Có thể thêm |
| :--- | :--- | :--- |
| points | `points` | `method` |

- `method`: `graham`, `monotone-chain`, `jarvis`
- Trường: `vertices`, `area`, `perimeter`, `diameter`, `width`, `enclosing-circle`, `diameter-pair`, `antipodal-pairs`, `jung-bound`, `reuleaux-area`, `reuleaux-perimeter`, `lune`, `steps`

### `Lattice`

Đa giác trên lưới nguyên.

| Kiểu nhập | Phải có | Có thể thêm |
| :--- | :--- | :--- |
| polygon | `points` |  |

- Trường: `area`, `interior`, `boundary`, `interior-points`, `ehrhart`, `boundary-points`, `minkowski`, `minkowski-point`

### `Farey`

Dãy Farey và cây Stern–Brocot.

| Kiểu nhập | Phải có | Có thể thêm |
| :--- | :--- | :--- |
| order | `order` | `depth` |
| frobenius | `coins` |  |

- Trường: `terms`, `count`, `tree`, `frobenius`, `representable-count`

### `Tiling`

Lát bảng ô vuông.

| Kiểu nhập | Phải có | Có thể thêm |
| :--- | :--- | :--- |
| board | `cols`, `rows`, `tile` | `holes`, `method` |

- `method`: `auto`, `chessboard`, `complex-roots`, `none`
- `view`: `chessboard`, `complex-roots`, `diagonal`, `placement`
- Khóa vẽ riêng: `view`
- Trường: `exists`, `placement`, `invariant`, `cells`, `black`, `white`, `invariant-sum`, `reason`

## `fastlinalg`

### `System`

Hệ phương trình tuyến tính.

| Kiểu nhập | Phải có | Có thể thêm |
| :--- | :--- | :--- |
| equations | `eq` | `method`, `param`, `vars` |

- `method`: `auto`, `gauss`, `cramer`, `inverse`
- Khóa vẽ riêng: `param-values`
- Trường: `status`, `rank`, `rank-augmented`, `det`, `solution`, `cramer-dets`, `inverse`, `free-vars`, `general-solution`, `det-polys`, `generic-status`, `cases`, `steps`, `casio-keys`

### `Matrix`

Ma trận.

| Kiểu nhập | Phải có | Có thể thêm |
| :--- | :--- | :--- |
| entries | `entries` | `cols`, `rows` |
| sum | `left`, `op`, `right` |  |
| power | `left`, `op`, `power` |  |
| scale | `left`, `op`, `scalar` |  |
| unary | `left`, `op` |  |

- `op`: `add`, `sub`, `mul`, `smul`, `power`, `transpose`, `inv`, `dot`
- Trường: `rows`, `cols`, `entries`, `rank`, `det`, `trace`, `value`, `steps`

### `Region`

Miền nghiệm của hệ bất phương trình bậc nhất hai ẩn.

| Kiểu nhập | Phải có | Có thể thêm |
| :--- | :--- | :--- |
| inequalities | `ineq` | `test-points`, `vars` |

- `outside`: `none`, `hatch`, `band`, `fill`
- Khóa vẽ riêng: `line-labels`, `outside`, `overlay`
- Trường: `status`, `vertex-count`, `vertices`, `vertex-names`, `vertex-in`, `area`, `lattice`, `points-inside`, `is-bounded`, `is-empty`, `recession`, `steps`

### `Objective`

Giá trị lớn nhất, nhỏ nhất trên miền nghiệm.

| Kiểu nhập | Phải có | Có thể thêm |
| :--- | :--- | :--- |
| optimize | `expr`, `region` | `goal`, `integer`, `vars` |
| function | `expr` | `vars` |

- `goal`: `max`, `min`, `both`
- `outside`: `none`, `hatch`, `band`, `fill`
- `view`: `graph`, `table`
- Khóa vẽ riêng: `levels`, `line-labels`, `outside`, `view`
- Trường: `coeffs`, `max-status`, `max-value`, `max-point`, `max-unique`, `min-status`, `min-value`, `min-point`, `min-unique`, `vertex-values`, `steps`

### `Reaction`

Cân bằng phương trình hóa học.

| Kiểu nhập | Phải có | Có thể thêm |
| :--- | :--- | :--- |
| equation | `reaction` |  |

- Trường: `status`, `reactants`, `products`, `species`, `coefficients`, `equation`

## `fastprob`

### `Count`

Phép đếm. Khóa `op` chọn kiểu nhập.

| Kiểu nhập | Phải có | Có thể thêm |
| :--- | :--- | :--- |
| fact | `n` |  |
| perm | `k`, `n` |  |
| comb | `k`, `n` |  |
| comb-rep | `k`, `n` |  |
| multinomial | `sizes` |  |
| derangement | `n` |  |
| stirling2 | `k`, `n` |  |
| catalan | `n` |  |

- Trường: `value`, `steps`

### `Newton`

Khai triển nhị thức.

| Kiểu nhập | Phải có | Có thể thêm |
| :--- | :--- | :--- |
| binomial | `expr` | `descending`, `find-max-coeff`, `find-power`, `var` |

- `view`: `coefficients`, `pascal`
- Khóa vẽ riêng: `view`
- Trường: `n`, `term-count`, `other`, `coeffs`, `powers`, `powers2`, `found`, `found-index`, `found-coeff`, `max-coeff`, `max-coeff-index`, `max-coeff-power`, `expansion`, `general-term`, `steps`

### `Classical`

Xác suất cổ điển.

| Kiểu nhập | Phải có | Có thể thêm |
| :--- | :--- | :--- |
| counts | `favorable`, `omega` | `complement` |

- Trường: `n-a`, `n-omega`, `prob`, `complement-count`, `complement-prob`

### `Urn`

Lấy vật từ hộp.

| Kiểu nhập | Phải có | Có thể thêm |
| :--- | :--- | :--- |
| draws | `draws`, `event`, `items` | `ordered`, `replace` |

- Trường: `n-a`, `n-omega`, `prob`, `complement-count`, `complement-prob`

### `SampleSpace`

Không gian mẫu dạng bảng ô, ví dụ gieo hai xúc xắc.

| Kiểu nhập | Phải có | Có thể thêm |
| :--- | :--- | :--- |
| grid | `col-labels`, `row-labels` | `event` |

- `view`: `pair`, `sum`, `dot`, `symbol`
- Khóa vẽ riêng: `view`
- Trường: `n-a`, `n-omega`, `prob`, `elements`

### `IncExc`

Nguyên lý bù trừ.

| Kiểu nhập | Phải có | Có thể thêm |
| :--- | :--- | :--- |
| counts | `counts` | `universe` |

- Trường: `universe`, `union`, `neither`, `prob-union`, `prob-neither`, `at-least`, `exactly`, `exactly-zero`

### `Events`

Xác suất của các biến cố.

| Kiểu nhập | Phải có | Có thể thêm |
| :--- | :--- | :--- |
| events | `probabilities` | `exclusive`, `given`, `independent`, `names`, `query` |

- Trường: `names`, `regions`, `region-probs`, `is-independent`, `is-exclusive`, `p-union`, `p-neither`, `p-given`, `query-prob`, `query-regions`, `p-only`

### `Tree`

Cây xác suất, xác suất toàn phần, Bayes.

| Kiểu nhập | Phải có | Có thể thêm |
| :--- | :--- | :--- |
| branches | `branches`, `children` | `root-label` |
| total | `branches`, `children`, `event` | `root-label` |
| bayes | `branches`, `children`, `evidence`, `hypothesis` | `root-label` |
| reverse | `reverse-of` | `root-label` |

- `orientation`: `right`, `down`
- `layout`: `straight`, `orthogonal`, `curved`
- `view`: `tree`, `table`
- Khóa vẽ riêng: `layout`, `orientation`, `view`
- Trường: `prob`, `complement`, `numerator`, `denominator`, `posterior`, `branch-names`, `branch-probs`, `child-parents`, `child-names`, `child-probs`, `node-probs`, `leaf-probs`, `joint-probs`, `cond-probs`, `steps`

### `Table`

Bảng xác suất hai chiều.

| Kiểu nhập | Phải có | Có thể thêm |
| :--- | :--- | :--- |
| counts | `counts` | `col-labels`, `first`, `row-labels` |
| probabilities | `probabilities` | `col-labels`, `first`, `row-labels` |

- `first`: `row`, `col`
- `view`: `table`, `tree`
- Khóa vẽ riêng: `view`
- Trường: `nrows`, `ncols`, `total`, `independent`, `row-sums`, `col-sums`, `cells`, `branch-names`, `branch-probs`, `joint-probs`, `cond-probs`

### `Distribution`

Phân phối rời rạc có tên. Khóa `kind` chọn kiểu nhập.

| Kiểu nhập | Phải có | Có thể thêm |
| :--- | :--- | :--- |
| binomial | `n`, `p` | `at`, `max-k`, `query`, `var` |
| bernoulli | `p` | `at`, `max-k`, `query`, `var` |
| geometric | `p` | `at`, `max-k`, `query`, `var` |
| poisson | `lambda` | `at`, `max-k`, `query`, `var` |
| hypergeom | `draws`, `population`, `successes` | `at`, `max-k`, `query`, `var` |
| uniform | `lower`, `upper` | `at`, `max-k`, `query`, `var` |

- `view`: `bars`, `cdf`, `table`
- Khóa vẽ riêng: `view`
- Trường: `support`, `pmf`, `cdf`, `mass`, `tail`, `mean`, `variance`, `median`, `mode`, `pmf-at`, `cdf-at`, `sf-at`, `query-prob`, `mean-square`, `sd`

### `RV`

Biến ngẫu nhiên rời rạc cho bằng bảng.

| Kiểu nhập | Phải có | Có thể thêm |
| :--- | :--- | :--- |
| table | `probabilities` | `at`, `chebyshev-k`, `markov-a`, `query`, `var` |
| cumulative | `cumulative` | `at`, `chebyshev-k`, `markov-a`, `query`, `var` |
| linear | `linear`, `of` | `chebyshev-k`, `markov-a` |
| sum | `copies`, `of` | `chebyshev-k`, `markov-a` |
| add | `summands` | `chebyshev-k`, `markov-a` |

- `view`: `bars`, `cdf`, `table`
- Khóa vẽ riêng: `view`
- Trường: `n`, `x`, `p`, `cdf`, `mean`, `mean-square`, `variance`, `sd`, `median`, `modes`, `pmf-at`, `cdf-at`, `sf-at`, `query-prob`

## `fastseq`

### `Progression`

Cấp số cộng, cấp số nhân.

| Kiểu nhập | Phải có | Có thể thêm |
| :--- | :--- | :--- |
| arithmetic | `diff`, `first-term`, `kind` | `n` |
| geometric | `first-term`, `kind`, `ratio` | `n` |
| given | `given`, `kind` | `n`, `sign` |
| insert | `between`, `insert`, `kind` | `n` |
| check | `terms` | `n`, `param` |

- `kind`: `ap`, `gp`
- `view`: `points`, `nested-squares`, `nested-triangles`, `bouncing-ball`, `table`
- `sign`: `positive`, `negative`
- Khóa vẽ riêng: `view`
- Trường: `first-term`, `diff`, `ratio`, `term-n`, `sum-n`, `is-ap`, `is-gp`, `common`, `param-values`, `inserted`, `infinite-sum`, `solutions`, `steps`, `terms`

### `Formula`

Dãy số.

| Kiểu nhập | Phải có | Có thể thêm |
| :--- | :--- | :--- |
| closed | `expr` | `epsilon`, `max-order`, `n`, `start`, `var`, `where` |
| recurrence | `init`, `recurrence` | `epsilon`, `max-order`, `n`, `start`, `var`, `where` |
| derive | `op`, `sequence` | `epsilon`, `max-order`, `n`, `second`, `shift-by`, `start`, `var`, `where` |
| listed | `terms` | `epsilon`, `max-order`, `n`, `start`, `var`, `where` |

- `op`: `add`, `sub`, `mul`, `div`, `shift`, `reciprocal`, `partial-sum`, `difference`, `even-terms`, `odd-terms`
- `view`: `points`, `cobweb`, `table`
- Khóa vẽ riêng: `view`
- Trường: `terms`, `diffs`, `limit`, `converges`, `closed-form`, `found-index`, `epsilon-index`, `is-monotonic`, `limit-status`, `limit-form`, `trend`, `poly-degree`, `char-roots`, `fixed-point`, `steps`

### `Sum`

Tổng hữu hạn.

| Kiểu nhập | Phải có | Có thể thêm |
| :--- | :--- | :--- |
| sum | `expr`, `lower`, `upper` | `threshold`, `var` |

- Trường: `total`, `partials`, `closed-form`, `found-index`, `infinite-sum`, `sum-kind`

### `Induction`

Kiểm một mệnh đề quy nạp: bước cơ sở và bước chuyển. Khóa `kind` chọn kiểu nhập.

| Kiểu nhập | Phải có | Có thể thêm |
| :--- | :--- | :--- |
| sum | `expr`, `rhs`, `start` | `n`, `var` |
| divisibility | `divisor`, `expr`, `start` | `n`, `var` |
| inequality | `ineq`, `start` | `n`, `var` |
| strong | `init`, `recurrence`, `rhs` | `n` |

- Trường: `holds`, `base-holds`, `step-holds`, `base-left`, `base-right`, `first-failure`, `steps`

### `Decimal`

Số thập phân vô hạn tuần hoàn.

| Kiểu nhập | Phải có | Có thể thêm |
| :--- | :--- | :--- |
| repeating | `decimal` |  |

- Trường: `fraction`, `period`, `numerator`, `denominator`, `steps`

### `Finance`

Bài toán lãi suất. Khóa `kind` chọn kiểu nhập.

| Kiểu nhập | Phải có | Có thể thêm |
| :--- | :--- | :--- |
| simple | `periods`, `principal`, `rate` | `compounding`, `inflation`, `period-unit`, `rate-unit`, `round-to`, `timing`, `withdraw` |
| compound | `periods`, `principal`, `rate` | `compounding`, `inflation`, `period-unit`, `rate-unit`, `round-to`, `timing`, `withdraw` |
| savings | `payment`, `periods`, `rate` | `compounding`, `inflation`, `period-unit`, `principal`, `rate-unit`, `round-to`, `timing`, `withdraw` |
| annuity | `principal`, `rate` | `compounding`, `inflation`, `period-unit`, `periods`, `rate-unit`, `round-to`, `timing`, `withdraw` |
| loan | `periods`, `principal`, `rate` | `compounding`, `inflation`, `method`, `period-unit`, `rate-unit`, `round-to`, `timing`, `withdraw` |
| simple-goal | `threshold` | `compounding`, `inflation`, `period-unit`, `periods`, `principal`, `rate`, `rate-unit`, `round-to`, `timing`, `withdraw` |
| compound-goal | `threshold` | `compounding`, `inflation`, `period-unit`, `periods`, `principal`, `rate`, `rate-unit`, `round-to`, `timing`, `withdraw` |
| savings-goal | `rate`, `threshold` | `compounding`, `inflation`, `payment`, `period-unit`, `periods`, `principal`, `rate-unit`, `round-to`, `timing`, `withdraw` |
| loan-by-payment | `payment`, `principal`, `rate` | `compounding`, `inflation`, `period-unit`, `rate-unit`, `round-to`, `timing`, `withdraw` |

- `method`: `equal-payment`, `equal-principal`
- `period-unit`: `year`, `half-year`, `quarter`, `month`
- `timing`: `end`, `start`
- `view`: `balance`, `breakdown`, `cash-flow`, `table`
- `rate-unit`: `year`, `half-year`, `quarter`, `month`
- `compounding`: `year`, `half-year`, `quarter`, `month`, `continuous`
- Khóa vẽ riêng: `view`
- Trường: `future-value`, `present-value`, `interest`, `payment`, `real-value`, `found-periods`, `found-rate`, `schedule`, `effective-rate`, `total-paid`, `first-payment`, `last-payment`, `deposit`, `steps`

### `Plans`

So sánh các phương án tài chính.

| Kiểu nhập | Phải có | Có thể thêm |
| :--- | :--- | :--- |
| compare | `plans` | `names` |

- `view`: `bars`, `lines`, `table`
- `by`: `interest`, `payment`, `total`
- Khóa vẽ riêng: `by`, `view`
- Trường: `best`, `totals`, `interests`, `difference`, `steps`

## `fastset`

### `Finite`

Tập hữu hạn.

| Kiểu nhập | Phải có | Có thể thêm |
| :--- | :--- | :--- |
| elements | `elements` | `sort` |
| rule | `domain`, `rule` | `sort` |
| operation | `op`, `sets` | `sort`, `where` |
| complement | `op`, `sets`, `universe` | `sort` |
| powerset | `powerset-of` | `avoids`, `contains`, `proper-only`, `sizes`, `sort` |
| between | `lower-set`, `upper-set` | `open-ends`, `sizes`, `sort` |
| expression | `expr` | `sort`, `universe` |

- `op`: `union`, `inter`, `diff`, `symdiff`, `cartesian`, `comp`
- `view`: `list`, `hasse`, `grid`
- `open-ends`: `none`, `lower`, `upper`, `both`
- `sort`: `none`, `ascending`, `descending`
- Khóa vẽ riêng: `view`
- Trường: `elements`, `size`, `subsets`, `power-count`, `is-empty`, `sum`, `min`, `max`, `groups`, `steps`

### `Relation`

Quan hệ giữa hai tập, hoặc quan hệ trên một tập.

| Kiểu nhập | Phải có | Có thể thêm |
| :--- | :--- | :--- |
| compare | `sets` |  |
| pairs | `base-set`, `pairs` |  |
| rule | `rule`, `sets` |  |

- Trường: `is-equal`, `is-subset`, `is-superset`, `is-disjoint`, `is-reflexive`, `is-symmetric`, `is-transitive`, `is-proper-subset`, `is-antisymmetric`, `is-equivalence`, `is-partial-order`, `pairs`, `size`, `steps`

### `RealSet`

Tập con của tập số thực: khoảng, hợp, giao, tập nghiệm.

| Kiểu nhập | Phải có | Có thể thêm |
| :--- | :--- | :--- |
| expression | `expr` | `at` |
| inequality | `ineq` | `at`, `domain`, `var` |
| operation | `op`, `sets` | `at` |

- `op`: `union`, `inter`, `diff`, `comp`
- `outside`: `none`, `hatch`
- Khóa vẽ riêng: `outside`, `with`
- Trường: `normalized`, `intervals`, `kind`, `lower`, `upper`, `length`, `is-empty`, `is-bounded`, `contains`, `integers`, `integer-count`, `integer-sum`, `min-integer`, `max-integer`, `interval-count`, `is-all-reals`, `steps`

### `Condition`

Điều kiện của tham số để các tập có quan hệ cho trước. Khóa `kind` chọn kiểu nhập.

| Kiểu nhập | Phải có | Có thể thêm |
| :--- | :--- | :--- |
| subset | `param`, `sets` | `domain` |
| disjoint | `param`, `sets` | `domain` |
| nonempty | `param`, `sets` | `domain` |
| equal | `param`, `sets` | `domain` |
| meets | `param`, `sets` | `domain` |
| interval | `param`, `sets` | `domain`, `op` |
| length | `param`, `sets`, `value` | `domain`, `op` |
| integer-count | `count`, `param`, `sets` | `domain`, `op` |

- `op`: `inter`, `union`
- Trường: `condition`, `intervals`, `integers`, `integer-count`, `steps`

### `Venn`

Đếm bằng biểu đồ Venn.

| Kiểu nhập | Phải có | Có thể thêm |
| :--- | :--- | :--- |
| counts | `counts` | `exact`, `universe` |
| sets | `sets` | `universe` |

- Trường: `universe`, `union`, `neither`, `regions`, `min-inter`, `max-inter`, `at-least`, `exactly`, `min-union`, `max-union`, `min-neither`, `max-neither`, `steps`

### `Hierarchy`

Sơ đồ bao hàm N, Z, Q, R.

| Kiểu nhập | Phải có | Có thể thêm |
| :--- | :--- | :--- |
| samples | `samples` |  |

- Trường: `smallest`

### `Logic`

Mệnh đề.

| Kiểu nhập | Phải có | Có thể thêm |
| :--- | :--- | :--- |
| expression | `expr` | `form-of`, `vars` |
| compare | `left`, `right` | `vars` |
| inference | `conclusion`, `premises` | `vars` |
| quantifier | `domain`, `expr`, `quantifier`, `var` |  |
| condition | `domain`, `left`, `right`, `var` |  |

- `form-of`: `simplified`, `negation`, `de-morgan`, `cnf`, `dnf`, `converse`, `contrapositive`, `inverse`
- `quantifier`: `forall`, `exists`
- `view`: `truth-table`
- Khóa vẽ riêng: `view`
- Trường: `result`, `is-tautology`, `is-contradiction`, `is-equiv`, `is-valid`, `is-necessary`, `is-sufficient`, `truth-values`, `negation`, `counterexample`, `subexpressions`, `true-count`, `cnf`, `dnf`, `witness`, `condition-kind`, `reverse-counterexample`, `steps`

### `Karnaugh`

Bìa Karnaugh.

| Kiểu nhập | Phải có | Có thể thêm |
| :--- | :--- | :--- |
| minterms | `minterms` | `vars` |
| expression | `expr` | `vars` |

- Trường: `simplified`, `implicants`, `literal-count`, `minterms`, `maxterms`, `groups`, `product-of-sums`, `steps`

## `faststat`

### `Dataset`

Mẫu số liệu một biến, số hoặc phân loại.

| Kiểu nhập | Phải có | Có thể thêm |
| :--- | :--- | :--- |
| values | `data` | `at`, `outlier-method`, `outlier-threshold`, `pick`, `quantile-method`, `sort`, `weights` |
| frequencies | `freq-table` | `at`, `outlier-method`, `outlier-threshold`, `pick`, `quantile-method`, `sort` |
| relative | `relative-table` | `at`, `n`, `outlier-method`, `outlier-threshold`, `pick`, `quantile-method`, `sort` |
| cumulative | `cumulative` | `at`, `outlier-method`, `outlier-threshold`, `pick`, `quantile-method`, `relative`, `sort` |
| range | `lower`, `upper` | `at`, `outlier-method`, `outlier-threshold`, `pick`, `quantile-method`, `sort`, `step-size` |
| random-rows | `column`, `table` | `at`, `outlier-method`, `outlier-threshold`, `pick`, `quantile-method`, `sort` |
| derive | `dataset`, `op` | `at`, `expr`, `linear`, `lower`, `outlier-method`, `outlier-threshold`, `pick`, `quantile-method`, `round-to`, `sizes`, `sort`, `trim`, `upper`, `where`, `with` |
| grouped | `grouped` | `at`, `outlier-method`, `outlier-threshold`, `pick`, `quantile-method`, `sort` |

- `op`: `filter`, `slice`, `sort`, `map`, `linear`, `center`, `standardize`, `min-max`, `trim`, `trim-outliers`, `top`, `merge`, `append`, `expand`, `round`
- `sort`: `none`, `ascending`, `descending`, `most-frequent`, `least-frequent`, `alphabetical`
- `quantile-method`: `school`, `inclusive`, `exclusive`
- `view`: `bars`, `pie`, `box`, `points`, `ogive`, `cdf`, `table`
- `by`: `frequency`, `relative`, `cumulative`
- `outlier-method`: `iqr`, `z-score`
- `pick`: `highest`, `lowest`, `most-frequent`, `least-frequent`
- Khóa vẽ riêng: `by`, `view`
- Trường: `n`, `values`, `freqs`, `relative`, `cumulative`, `mean`, `median`, `modes`, `variance`, `sample-variance`, `sd`, `cv`, `quartiles`, `deciles`, `percentiles`, `quantile`, `trimmed-mean`, `fences`, `outliers`, `count-at`, `freq-at`, `sum`, `sum-squares`, `sum-dev-squares`, `min`, `max`, `range`, `iqr`, `mean-abs-dev`, `geometric-mean`, `harmonic-mean`, `skewness`, `kurtosis`, `standard-error`, `quartile-coefficient`, `sample-sd`, `sample-cv`, `outlier-count`, `steps`, `median-abs-dev`

### `Grouped`

Mẫu số liệu ghép nhóm.

| Kiểu nhập | Phải có | Có thể thêm |
| :--- | :--- | :--- |
| frequencies | `bins`, `freqs` | `at`, `close-last`, `closed` |
| relative | `bins`, `relative-freqs` | `at`, `close-last`, `closed`, `n` |
| cumulative | `bins`, `cumulative-freqs` | `at`, `close-last`, `closed` |
| density | `bins`, `densities` | `at`, `close-last`, `closed`, `n` |
| midpoints | `freqs`, `midpoints` | `at`, `close-last`, `closed` |
| uniform | `freqs`, `start`, `width` | `at`, `close-last`, `closed` |
| group | `dataset` | `at`, `bin-rule`, `bins`, `close-last`, `closed`, `count`, `start`, `width` |
| rebin | `bins`, `grouped` | `at`, `close-last`, `closed` |

- `closed`: `left`, `right`
- `view`: `histogram`, `polygon`, `ogive`, `table`
- `by`: `frequency`, `relative`, `cumulative`, `cumulative-relative`, `density`
- `bin-rule`: `sturges`, `rice`, `scott`, `freedman-diaconis`, `equal-count`
- Khóa vẽ riêng: `by`, `view`
- Trường: `n`, `lowers`, `uppers`, `midpoints`, `widths`, `freqs`, `relative`, `cumulative`, `densities`, `percents`, `mean`, `median`, `modal-class`, `variance`, `sd`, `quartiles`, `deciles`, `percentiles`, `quantile`, `quartile-class`, `range`, `iqr`, `cv`, `sample-variance`, `sample-sd`, `is-contiguous`, `is-equal-width`, `steps`, `min`, `max`

### `Bivariate`

Mẫu số liệu hai biến và hồi quy.

| Kiểu nhập | Phải có | Có thể thêm |
| :--- | :--- | :--- |
| pairs | `x-vals`, `y-vals` | `at`, `weights` |
| datasets | `x-data`, `y-data` | `at` |
| derive | `bivariate`, `x-map`, `y-map` | `at` |

- `view`: `scatter`, `regression`
- Khóa vẽ riêng: `view`
- Trường: `n`, `mean-x`, `mean-y`, `var-x`, `var-y`, `sd-x`, `sd-y`, `covariance`, `corr`, `slope`, `intercept`, `predicted`, `residuals`, `x-vals`, `y-vals`, `sum-x`, `sum-squares-x`, `sample-covariance`, `r-squared`, `equation`, `steps`, `sample-var-x`, `sample-var-y`, `sample-sd-x`, `sample-sd-y`

### `Contingency`

Bảng tần số hai chiều.

| Kiểu nhập | Phải có | Có thể thêm |
| :--- | :--- | :--- |
| counts | `counts` | `col-labels`, `given`, `row-labels` |

- `view`: `table`, `bars`
- Khóa vẽ riêng: `view`
- Trường: `total`, `cells`, `row-totals`, `col-totals`, `expected`, `row-profile`, `col-profile`, `slice`, `chi-square`, `cramers-v`, `steps`, `cell-probs`

### `Series`

Một hoặc nhiều dãy số liệu theo thời gian hay nhóm.

| Kiểu nhập | Phải có | Có thể thêm |
| :--- | :--- | :--- |
| single | `labels`, `values` |  |
| multiple | `columns`, `labels` |  |
| derive | `op`, `series` | `with` |

- `op`: `append`, `slice`, `concat`, `pick`
- `view`: `lines`, `bars`, `stacked`, `table`
- Khóa vẽ riêng: `view`
- Trường: `values`, `labels`, `growth`, `growth-rate`, `mean`, `total`, `average-growth-rate`

## `fasttrig`

### `Angle`

Góc lượng giác.

| Kiểu nhập | Phải có | Có thể thêm |
| :--- | :--- | :--- |
| measure | `angle` | `domain`, `unit` |
| from-value | `ratio-name`, `value` | `domain`, `expr`, `quadrant` |
| list | `angles` | `unit` |

- `unit`: `deg`, `rad`
- `ratio-name`: `sin`, `cos`, `tan`, `cot`
- `view`: `unit-circle`, `arc`, `axis-line`, `table`
- Khóa vẽ riêng: `view`
- Trường: `rad`, `deg`, `principal`, `sin`, `cos`, `tan`, `cot`, `quadrant`, `candidates`, `turns`, `dms`, `range`, `count`, `result`, `steps`

### `Equation`

Phương trình lượng giác.

| Kiểu nhập | Phải có | Có thể thêm |
| :--- | :--- | :--- |
| equation | `eq` | `domain`, `exclude`, `param`, `unit`, `var` |

- `unit`: `deg`, `rad`
- Trường: `status`, `roots`, `count`, `general`, `families`, `excluded`, `steps`

### `Inequality`

Bất phương trình lượng giác.

| Kiểu nhập | Phải có | Có thể thêm |
| :--- | :--- | :--- |
| inequality | `ineq` | `domain`, `unit`, `var` |

- `unit`: `deg`, `rad`
- Trường: `status`, `general`, `intervals`, `steps`, `count`

### `RootSet`

Họ nghiệm: gộp, loại, lọc theo khoảng.

| Kiểu nhập | Phải có | Có thể thêm |
| :--- | :--- | :--- |
| families | `families` | `domain`, `var` |
| combine | `roots-of` | `domain`, `var` |
| exclude | `exclude`, `roots-of` | `domain`, `var` |

- Trường: `families`, `roots`, `count`, `sum`, `points`, `sum-over-pi`, `smallest-positive`, `largest-negative`, `steps`, `general`, `excluded`

### `Condition`

Điều kiện của tham số để phương trình có nghiệm.

| Kiểu nhập | Phải có | Có thể thêm |
| :--- | :--- | :--- |
| solvable | `eq`, `param` | `count`, `domain`, `var` |

- Trường: `condition`, `intervals`, `integers`, `integer-count`, `integer-sum`, `steps`

### `Transform`

Biến đổi và kiểm đẳng thức lượng giác.

| Kiểu nhập | Phải có | Có thể thêm |
| :--- | :--- | :--- |
| rewrite | `expr` | `form-of`, `target`, `var` |
| verify | `left`, `right` | `var` |

- `form-of`: `simplified`, `expanded`, `product`, `sum`, `reduced`, `single-wave`, `lowered-power`
- Trường: `result`, `is-valid`, `counterexample`, `steps`

### `Wave`

Hàm lượng giác: khảo sát, giá trị lớn nhất và nhỏ nhất, mô hình dao động.

| Kiểu nhập | Phải có | Có thể thêm |
| :--- | :--- | :--- |
| formula | `expr` | `domain`, `var` |
| motion | `amplitude`, `period` | `at`, `phase`, `shift`, `threshold` |
| ferris-wheel | `center-height`, `period`, `radius` | `at`, `start-position`, `threshold` |
| elevation | `angles`, `distance`, `eye-height` |  |

- `view`: `graph`, `scene`, `sign-table`
- Khóa vẽ riêng: `view`, `with`
- Trường: `amplitude`, `period`, `phase`, `min-val`, `max-val`, `value-at`, `reaches`, `height`, `range`, `max-at`, `min-at`, `parity`, `shift`, `reach-times`, `distance`, `steps`, `asymptotes`, `roots`

### `Triangle`

Giải tam giác từ cạnh và góc.

| Kiểu nhập | Phải có | Có thể thêm |
| :--- | :--- | :--- |
| parts | `angles`, `sides` | `branch` |
| sides | `sides` |  |
| points | `points` |  |

- `branch`: `acute`, `obtuse`
- Trường: `a`, `b`, `c`, `angle-a`, `angle-b`, `angle-c`, `area`, `circumradius`, `inradius`, `heights`, `medians`, `status`, `perimeter`, `semiperimeter`, `is-right`, `solution-count`, `vertices`, `steps`

## Khóa nhập

| Khóa | Kiểu | Nghĩa |
| :--- | :--- | :--- |
| `amplitude` | rat | Biên độ |
| `angle` | real | Số đo góc; ở fasttrig nhận cả bội của pi |
| `angles` | map<real> | Các góc: gọi theo tên {A: 60, B: 45}, hoặc một danh sách {0, pi/6, pi/4} |
| `apex` | obj<Point> | Đỉnh của hình chóp |
| `arc-midpoint-of` | list<obj<Point>> | Hai đầu của cung cần lấy điểm chính giữa |
| `assert` | bool | Báo lỗi nếu quan hệ sai |
| `at` | expr | Chỗ cần tính: giá trị của biến, hoặc một điểm |
| `avoids` | list<text> | Các phần tử không được có |
| `avoids-point` | obj<Point> | Điểm không nằm trên cung được chọn |
| `axis` | obj<Line> | Trục: một đường thẳng |
| `base` | obj<Polygon> | Đáy của khối |
| `base-set` | text | Tập nền của quan hệ |
| `between` | list<obj> | Hai đối tượng hoặc hai số kẹp ở giữa |
| `bin-rule` | choice | Luật chọn số nhóm |
| `bins` | list<text> | Các khoảng của mẫu ghép nhóm: {0:10, 10:20} |
| `bisects` | list<obj> | Ba điểm (góc tại điểm giữa), hai đường thẳng, hoặc hai mặt phẳng |
| `bivariate` | obj<Bivariate> | Mẫu hai biến nguồn |
| `branch` | choice | Chọn nghiệm khi có hai tam giác |
| `branches` | list<text> | Nhánh cấp một: {A: 1/3, B: 2/3}; auto là phần bù |
| `center` | obj<Point> | Tâm |
| `center-height` | real | Độ cao của tâm vòng quay |
| `centroid-of` | list<obj<Point>> | Các điểm cần lấy trọng tâm, có thể kèm weights |
| `change` | expr | Phép biến đổi đồ thị viết theo f: 2*f(x-1)+3 |
| `chebyshev-k` | rat | Hệ số k của bất đẳng thức Chebyshev |
| `children` | list<text> | Nhánh các cấp sau, viết theo đường đi: {A/T: 1/4, A/T/X: 1/2}; auto là phần bù |
| `chord` | list<obj<Point>> | Hai đầu dây cung |
| `chord-length` | real | Độ dài dây cung |
| `circle` | obj<Circle> | Đường tròn dùng để dựng |
| `close-last` | bool | Nhóm cuối lấy cả mút |
| `closed` | choice | Đầu mút thuộc khoảng: trái hay phải |
| `closed-walk` | bool | Tìm chu trình (true) hay đường đi (false) |
| `coaxial-with` | list<obj<Circle>> | Hai đường tròn xác định chùm đồng trục |
| `coins` | list<int> | Các số nguyên dương của bài toán Frobenius |
| `col-labels` | list<text> | Nhãn các cột |
| `colors` | int | Số màu được dùng |
| `cols` | int | Số cột của bảng |
| `column` | text | Tên cột lấy từ bảng |
| `columns` | text | Nhiều dãy, cách nhau bởi dấu chấm phẩy |
| `common-perp-of` | list<obj<Line>> | Hai đường chéo nhau cần dựng đường vuông góc chung |
| `complement` | bool | Tính kèm biến cố đối |
| `compose` | list<expr> | Các hàm hợp từ ngoài vào trong: {f, g} |
| `compounding` | choice | Kì nhập lãi, hoặc nhập lãi liên tục |
| `conclusion` | text | Kết luận cần kiểm |
| `conjugate` | choice | Phép liên hợp nào |
| `conjugate-of` | obj<Point> | Điểm cần lấy liên hợp |
| `contact` | choice | Kiểu tiếp xúc |
| `contains` | list<text> | Các phần tử phải có |
| `coords` | point | Tọa độ, hai hoặc ba thành phần |
| `copies` | int | Số bản sao độc lập được cộng |
| `count` | int | Số lượng yêu cầu: số nghiệm, số vạch, số nhóm |
| `counts` | text | Bảng số đếm; hàng cách nhau bởi dấu chấm phẩy, hoặc {A: 40, A&B: 12} |
| `cumulative` | list<text> | Bảng giá trị tích lũy: {1: 3, 2: 7} |
| `cumulative-freqs` | list<rat> | Tần số tích lũy của từng nhóm |
| `cylindrical` | point | Tọa độ trụ (r, φ, z) |
| `data` | list<text> | Các giá trị của mẫu |
| `dataset` | obj<Dataset> | Mẫu số liệu nguồn |
| `decimal` | text | Số thập phân tuần hoàn: 0.1(6) |
| `degree-sequence` | list<int> | Dãy bậc cần kiểm có là dãy bậc của đồ thị |
| `densities` | list<rat> | Mật độ của từng nhóm |
| `depth` | int | Độ sâu của cây Stern-Brocot |
| `descending` | bool | Sắp xếp giảm dần |
| `diameter` | list<obj<Point>> | Hai đầu đường kính |
| `diff` | rat | Công sai |
| `directed` | bool | Có xét hướng |
| `direction` | expr | Vectơ chỉ phương |
| `directions` | list<point> | Hai vectơ chỉ phương của mặt phẳng |
| `directrix` | obj<Line> | Đường chuẩn |
| `disjoint` | choice | Các đường đi không chung cạnh hay không chung đỉnh trong |
| `distance` | real | Khoảng cách từ người đo |
| `divides` | list<obj<Point>> | Đoạn cần chia: {A, B} |
| `divisor` | expr | Số chia |
| `domain` | text | Tập hoặc khoảng đang xét: [0, 2pi] |
| `draws` | int | Số vật lấy ra |
| `eccentricity` | rat | Tâm sai |
| `edges` | list<text> | Các cạnh: {A-B: 2, B-C: 3} |
| `elements` | list<text> | Các phần tử |
| `entries` | text | Phần tử ma trận theo hàng |
| `epsilon` | rat | Dải quanh giới hạn |
| `eq` | list<text> | Phương trình, hoặc hệ phương trình |
| `event` | text | Biến cố cần tính |
| `evidence` | text | Điều đã quan sát được |
| `exact` | bool | Số đếm là của đúng vùng đó, không gồm phần giao |
| `exclude` | list<text> | Các giá trị phải loại |
| `exclusive` | bool | Các biến cố xung khắc |
| `expr` | expr | Biểu thức |
| `extrema-sides` | choice | Vị trí hai điểm cực trị so với trục |
| `eye-height` | real | Độ cao mắt người đo |
| `faces` | text | Các mặt, mỗi mặt là một danh sách đỉnh |
| `families` | list<text> | Các họ nghiệm: {pi/6 + 2k*pi} |
| `farthest-from` | obj<Point> | Lấy nghiệm xa điểm này nhất |
| `favorable` | text | Số kết quả thuận lợi |
| `find-max-coeff` | bool | Tìm hệ số lớn nhất |
| `find-power` | int | Số mũ cần tìm hệ số |
| `first` | choice | Phân nhánh theo hàng hay theo cột trước |
| `first-term` | rat | Số hạng đầu |
| `focal-parameter` | real | Tham số tiêu p của parabol |
| `foci` | list<obj<Point>> | Hai tiêu điểm |
| `focus` | obj<Point> | Tiêu điểm |
| `foot-of` | obj<Point> | Điểm cần hạ vuông góc |
| `form-of` | choice | Dạng cần viết lại |
| `freq-table` | list<text> | Bảng tần số: {5: 3, 6: 7} |
| `freqs` | list<rat> | Tần số của từng nhóm |
| `from-angle` | real | Góc bắt đầu |
| `from-object` | obj | Hình ban đầu |
| `function` | expr | Hàm số: tên một Function, hoặc biểu thức |
| `given` | list<text> | Dữ kiện đã biết: {u3 = 7, u8 = 22} |
| `goal` | choice | Tìm lớn nhất hay nhỏ nhất |
| `graph` | obj<Graph> | Đồ thị nguồn |
| `grouped` | obj<Grouped> | Mẫu ghép nhóm nguồn |
| `harmonic-of` | list<obj<Point>> | Ba điểm thẳng hàng cần tìm điểm điều hòa thứ tư |
| `height` | real | Chiều cao của khối |
| `holes` | list<text> | Các ô bị khoét |
| `hypothesis` | text | Giả thiết cần tính xác suất hậu nghiệm |
| `independent` | bool | Các biến cố độc lập |
| `index` | int | Lấy nghiệm thứ mấy khi có nhiều nghiệm |
| `ineq` | list<text> | Bất phương trình, hoặc hệ bất phương trình |
| `inflation` | rat | Tỉ lệ lạm phát mỗi kỳ |
| `init` | list<rat> | Các số hạng khởi tạo |
| `initial` | point | Điều kiện ban đầu (x0, y0) |
| `inner-radius` | real | Bán kính trong |
| `inscribed-angle` | real | Số đo góc nội tiếp chắn dây |
| `insert` | int | Số số hạng xen giữa |
| `integer` | bool | Chỉ xét nghiệm nguyên |
| `integral-of` | expr | Hàm dưới dấu tích phân |
| `interpolation` | choice | Nối các điểm bằng đoạn thẳng hay đường cong trơn |
| `inverse-of` | obj<Function> | Hàm cần lấy hàm ngược |
| `is-cycle` | bool | Quỹ tích là đường khép kín |
| `isogonal-of` | obj<Line> | Đường cần lấy đường đẳng giác |
| `items` | list<text> | Các loại vật và số lượng: {đỏ: 5, xanh: 3} |
| `join` | choice | Luật nối hai điểm thành một cạnh |
| `k` | int | Số phần tử được chọn |
| `kind` | choice | Loại; danh sách riêng của từng đối tượng |
| `label` | text | Chữ ghi trên dấu |
| `labels` | list<text> | Nhãn của từng giá trị |
| `lambda` | rat | Tham số của phân phối Poisson |
| `left` | obj | Vế hoặc đối tượng bên trái |
| `length` | real | Độ dài đoạn cần dựng |
| `limit-of` | list<object> | Hai đường tròn không cắt nhau; kết quả là điểm giới hạn của chùm |
| `line` | obj<Line> | Đường thẳng cần xét |
| `linear` | expr | Phép biến đổi a*x + b |
| `lines` | list<obj<Line>> | Các đường thẳng cho trước |
| `lower` | expr | Cận dưới |
| `lower-set` | text | Tập bị chứa |
| `markov-a` | rat | Ngưỡng của bất đẳng thức Markov |
| `matrix` | obj<Matrix> | Ma trận |
| `max-k` | int | Giá trị lớn nhất được liệt kê |
| `max-order` | int | Cấp sai phân cao nhất |
| `max-power` | int | Lũy thừa cao nhất của ma trận kề cần tính |
| `measure` | expr | Đại lượng cần tối ưu |
| `meet` | list<obj> | Hai đối tượng cần lấy giao |
| `method` | choice | Cách tính |
| `midperp-of` | list<obj<Point>> | Hai điểm cần lấy trung trực |
| `midpoint` | obj<Point> | Trung điểm của dây cung ban đầu |
| `midpoint-of` | list<obj<Point>> | Hai đầu đoạn thẳng |
| `midpoints` | list<rat> | Giá trị đại diện của từng nhóm |
| `minterms` | list<int> | Các minterm |
| `multiple` | bool | Cho phép cạnh lặp |
| `n` | int | Số lần, số số hạng, số phần tử hoặc số đỉnh |
| `names` | list<text> | Tên đặt cho các phần |
| `nearest-to` | obj<Point> | Lấy nghiệm gần điểm này nhất |
| `normal` | expr | Vectơ pháp tuyến |
| `object` | obj | Đối tượng chịu phép biến hình |
| `objects` | list<obj> | Các đối tượng tham gia, theo thứ tự |
| `of` | obj<RV> | Biến ngẫu nhiên nguồn |
| `offset` | real | Khoảng cách từ dấu tới hình |
| `omega` | text | Số phần tử không gian mẫu |
| `on` | obj | Đối tượng chứa điểm |
| `onto` | obj | Đường hoặc mặt phẳng nhận chân vuông góc |
| `op` | choice | Phép toán; danh sách riêng của từng đối tượng |
| `open-ends` | choice | Đầu nào không lấy dấu bằng |
| `order` | int | Cấp, bậc |
| `ordered` | bool | Có phân biệt thứ tự |
| `orthogonal-to` | list<obj<Circle>> | Các đường tròn cần trực giao với |
| `other-than` | obj<Point> | Giao điểm đã biết, lấy giao điểm còn lại |
| `outlier-method` | choice | Cách nhận ra số liệu bất thường |
| `outlier-threshold` | real | Hệ số của khoảng tứ phân vị (1,5) hoặc ngưỡng z để coi là bất thường |
| `p` | rat | Xác suất thành công của mỗi phép thử |
| `pairs` | list<text> | Các cặp có quan hệ: {1-2, 2-3} |
| `parallel-to` | obj | Đối tượng cần song song |
| `parallelogram-of` | list<obj<Point>> | Ba đỉnh liên tiếp của hình bình hành; điểm là đỉnh thứ tư |
| `param` | text | Tên tham số |
| `params` | list<text> | Các tham số và giá trị: {m: 2} |
| `payment` | rat | Khoản đóng hoặc trả mỗi kỳ |
| `period` | rat | Chu kỳ |
| `period-unit` | choice | Đơn vị của một kỳ |
| `periods` | int | Số kỳ |
| `perpendicular-to` | obj | Đối tượng cần vuông góc |
| `phase` | real | Pha ban đầu |
| `pick` | choice | Chọn theo giá trị hay theo tần số |
| `pieces` | list<text> | Các nhánh: {-x : x < 0, x^2 : x >= 0} |
| `plane` | obj<Plane> | Mặt phẳng đối xứng |
| `plans` | list<obj<Finance>> | Các phương án cần so |
| `point` | obj<Point> | Điểm phụ thuộc tham số |
| `points` | list<obj<Point>> | Các điểm: tên, hoặc khai ngay {A = (0,0), B = (5,0)} |
| `polar-of` | obj<Point> | Điểm cần lấy đường đối cực |
| `pole-of` | obj<Line> | Đường cần lấy cực |
| `population` | int | Cỡ tổng thể |
| `position` | real | Vị trí trên đối tượng: tỉ lệ trên đoạn, góc trên đường tròn |
| `power` | int | Số mũ |
| `powerset-of` | list<text> | Tập cần lấy các tập con |
| `premises` | list<text> | Các tiền đề |
| `family` | choice | Đồ thị có sẵn |
| `principal` | rat | Vốn gốc |
| `probabilities` | list<text> | Các xác suất: {1: 1/4, 2: 3/4}, hoặc bảng theo hàng |
| `proper-only` | bool | Bỏ chính tập đã cho |
| `prufer` | list<int> | Mã Prüfer |
| `quadrant` | int | Góc phần tư |
| `quantifier` | choice | Lượng từ |
| `quantile-method` | choice | Cách tính tứ phân vị |
| `query` | text | Biến cố cần hỏi: A\|B, hoặc X >= 2, 1 <= X <= 3 |
| `r-expr` | expr | Biểu thức r theo góc |
| `radical-axis-of` | list<obj<Circle>> | Hai đường tròn cần lấy trục đẳng phương |
| `radius` | real | Bán kính |
| `random-box` | text | Lấy điểm ngẫu nhiên trong hộp {xmin, xmax, ymin, ymax} hoặc thêm zmin, zmax |
| `random-in` | obj | Lấy điểm ngẫu nhiên trong miền của đối tượng này |
| `random-on` | obj | Đối tượng chứa điểm ngẫu nhiên |
| `rate` | rat | Lãi suất mỗi kỳ |
| `rate-unit` | choice | Lãi suất tính theo kì nào |
| `ratio` | rat | Tỉ số; với cấp số nhân là công bội |
| `ratio-name` | choice | Tỉ số lượng giác nào |
| `reaction` | text | Phương trình hóa học |
| `recurrence` | expr | Hệ thức truy hồi |
| `reflex` | bool | Đánh dấu góc lớn hơn 180 độ |
| `region` | obj<Region> | Miền nghiệm |
| `relation` | choice | Hệ thức giữa hai điểm cực trị |
| `relative` | bool | Số đã cho là tần số tương đối |
| `relative-freqs` | list<rat> | Tần số tương đối của từng nhóm |
| `relative-table` | list<text> | Bảng tần số tương đối: {5: 0.3, 6: 0.7} |
| `replace` | bool | Có hoàn lại |
| `reverse-of` | obj<Tree> | Cây cần đảo: tầng hai thành tầng một |
| `rhs` | expr | Vế phải của phương trình hoặc công thức cần chứng minh |
| `right` | obj | Vế hoặc đối tượng bên phải |
| `root-label` | text | Nhãn gốc cây |
| `roots-of` | list<obj> | Các phương trình cần lấy nghiệm |
| `round-to` | rat | Làm tròn tới, ví dụ 0.1 hoặc 1000 |
| `row-labels` | list<text> | Nhãn các hàng |
| `rows` | int | Số hàng của bảng |
| `rule` | text | Tính chất đặc trưng: x^2 < 10 |
| `sample` | choice | Cách chọn điểm trong mỗi đoạn chia |
| `samples` | list<text> | Các số cần đặt vào sơ đồ |
| `scalar` | rat | Hệ số nhân |
| `scores` | list<int> | Dãy số trận thắng của từng đội |
| `second` | obj<Formula> | Dãy thứ hai |
| `seed` | int | Số khởi tạo ngẫu nhiên |
| `segments` | list<text> | Các đoạn: {A-B, C-D} |
| `semi-axes` | list<real> | Hai bán trục |
| `semi-major` | real | Nửa độ dài trục đi qua hai tiêu điểm |
| `sequence` | obj<Formula> | Dãy nguồn |
| `series` | obj<Series> | Dãy số liệu nguồn |
| `sets` | list<text> | Các tập: tên đã khai, hoặc viết ngay |
| `shape` | choice | Loại hình của cung |
| `shift` | real | Độ dời của vị trí cân bằng |
| `shift-by` | int | Số chỉ số dời đi |
| `side` | choice | Phía: trong, ngoài, trái, phải |
| `sides` | map<real> | Các cạnh đã biết, gọi theo tên: {a: 3, b: 4} |
| `sign` | choice | Dấu của nghiệm cần chọn |
| `similarity-of` | list<obj<Circle>> | Hai đường tròn cần lấy tâm vị tự |
| `sizes` | list<int> | Cỡ của từng phần |
| `slices` | int | Số lát cắt cần lấy số liệu |
| `slope` | real | Hệ số góc |
| `slopes` | list<real> | Hệ số góc tại từng điểm |
| `sort` | choice | Thứ tự sắp xếp |
| `source` | text | Đỉnh xuất phát |
| `spherical` | point | Tọa độ cầu (r, θ, φ) |
| `start` | rat | Giá trị bắt đầu: chỉ số đầu của dãy, hoặc mút đầu của nhóm thứ nhất |
| `start-position` | real | Góc ban đầu trên vòng quay |
| `start-value` | expr | Giá trị của hàm tại cận dưới |
| `step-size` | real | Độ dài một bước |
| `steps` | int | Số bước chia |
| `strict` | bool | Không tính biên |
| `subgraph` | obj<Graph> | Đồ thị con bị cấm |
| `successes` | int | Số phần tử thuận lợi trong tổng thể |
| `summands` | list<obj<RV>> | Các biến ngẫu nhiên độc lập cần cộng |
| `system` | choice | Hệ tọa độ tỉ cự hay tam tuyến |
| `table` | text | Bảng số liệu thô, hàng cách nhau bởi dấu chấm phẩy |
| `tangent-to` | list<obj> | Các đối tượng cần tiếp xúc |
| `target` | text | Đỉnh đích |
| `terms` | list<rat> | Các số hạng đã biết |
| `test-points` | list<obj<Point>> | Các điểm cần thử |
| `threshold` | rat | Ngưỡng cần đạt |
| `through` | list<obj<Point>> | Điểm phải đi qua |
| `tile` | text | Hình của quân lát |
| `timing` | choice | Trả đầu kỳ hay cuối kỳ |
| `to-angle` | real | Góc kết thúc |
| `to-object` | obj | Hình ảnh |
| `tolerance` | real | Sai số cho phép |
| `trend` | choice | Chiều biến thiên |
| `triangle` | obj<Triangle> | Tam giác nguồn |
| `triangle-shape` | choice | Điều kiện của tam giác tạo bởi các điểm cực trị |
| `trim` | rat | Tỉ lệ cắt ở mỗi đầu |
| `unit` | choice | Đơn vị góc |
| `unit-length` | bool | Lấy vectơ cùng hướng có độ dài 1 |
| `universe` | text | Tập vũ trụ, hoặc số phần tử của nó |
| `upper` | expr | Cận trên |
| `upper-set` | text | Tập chứa |
| `value` | expr | Giá trị đã biết |
| `values` | list<rat> | Các giá trị |
| `var` | text | Tên biến |
| `vars` | list<text> | Tên các biến |
| `vector` | obj | Vectơ tịnh tiến: tên một Line, hoặc (3, 4) |
| `vertex` | obj<Point> | Đỉnh của parabol |
| `vertices` | list<text> | Các đỉnh |
| `weights` | list<rat> | Trọng số |
| `where` | text | Điều kiện chọn |
| `which` | choice | Đường, điểm, đường tròn đặc biệt nào |
| `width` | real | Độ rộng mỗi nhóm |
| `with` | list<obj> | Các đối tượng xét cùng |
| `withdraw` | rat | Khoản rút mỗi kỳ |
| `within` | choice | Chỉ nhận giao điểm nằm trên đường, tia hay đoạn |
| `x-data` | obj<Dataset> | Mẫu cho biến x |
| `x-expr` | expr | Biểu thức x theo tham số |
| `x-map` | expr | Phép biến đổi của x |
| `x-vals` | list<rat> | Các giá trị x |
| `y-data` | obj<Dataset> | Mẫu cho biến y |
| `y-expr` | expr | Biểu thức y theo tham số |
| `y-map` | expr | Phép biến đổi của y |
| `y-vals` | list<rat> | Các giá trị y |

## Khóa vẽ

| Khóa | Dùng cho | Nghĩa |
| :--- | :--- | :--- |
| `window` | khung | Khung nhìn: {xmin, xmax, ymin, ymax}; không ghi thì tự tính |
| `figure-width` | khung | Bề rộng hình |
| `figure-height` | khung | Chiều cao hình |
| `grid` | khung | Lưới: tắt, bật, một bước, hoặc {bước chính, bước phụ} |
| `axes` | khung | Có vẽ trục hay không |
| `ticks` | khung | Bước chia vạch, chung hoặc riêng từng trục; bước như pi/2 thì ghi số theo π |
| `axis-labels` | khung | Tên hai trục |
| `title` | khung | Tiêu đề |
| `legend` | khung | Chú giải |
| `labels` | đối tượng | Nhãn: tắt, tự động, hoặc danh sách chữ |
| `show` | đối tượng | Các phần vẽ thêm; danh sách riêng của từng đối tượng |
| `highlight` | đối tượng | Các phần được làm nổi; với khối là các mặt, viết bằng tên đỉnh |
| `fill` | đối tượng | Có tô phần trong hay không |
| `show-values` | đối tượng | Ghi số lên hình |
| `draw-step` | đối tượng | Vẽ tới bước thứ mấy; all là mọi bước, dùng với overlay của beamer |
| `view` | đối tượng | Kiểu hình; danh sách riêng của từng đối tượng |
| `label-position` | đối tượng | Vị trí nhãn; không ghi thì tự tránh nét vẽ |
| `extent` | đối tượng | Vẽ cả đường, đoạn, tia hay vectơ |
| `by` | đối tượng | Vẽ theo tần số, tần số tương đối hay mật độ |
| `outside` | đối tượng | Cách thể hiện phần bị loại |
| `levels` | đối tượng | Các mức của họ đường |
| `line-labels` | đối tượng | Nhãn của các đường |
| `orientation` | đối tượng | Hướng cây |
| `layout` | đối tượng | Cách xếp đỉnh |
| `positions` | đối tượng | Tọa độ đỉnh đặt tay |
| `root` | đối tượng | Đỉnh gốc |
| `colors-from` | đối tượng | Tô đỉnh theo một Coloring đã giải |
| `tangents-at` | đối tượng | Các chỗ kẻ tiếp tuyến |
| `between` | đối tượng | Tô miền giữa hai đồ thị |
| `partition` | đối tượng | Vẽ các hình chữ nhật của một tổng Riemann |
| `overlay` | đối tượng | Các tập vẽ chồng |
| `param-values` | đối tượng | Các giá trị tham số để vẽ họ đường |
| `with` | đối tượng | Các đối tượng vẽ cùng, xếp chồng hoặc so sánh |
| `camera` | khung | Góc nhìn không gian: phép chiếu song song hoặc phối cảnh, hướng nhìn, khoảng cách tới mắt |
| `padding` | khung | Lề quanh các đối tượng khi tự tính khung |
| `focus` | khung | Chỉ các đối tượng này quyết định khung; phần khác bị cắt |
