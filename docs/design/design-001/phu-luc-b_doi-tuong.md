# Phụ lục B. Đối tượng, kiểu nhập, trường, khóa

Sinh từ `doi-tuong.toml`, `khoa.tsv`, `khoa-ve.tsv` bằng `kiem.py`.

76 đối tượng, 278 kiểu nhập, 256 khóa nhập, 34 khóa vẽ, 507 trường.

## `fastgeo`

### `Point`

Điểm trong mặt phẳng hoặc không gian.

| Kiểu nhập | Phải có | Có thể thêm |
| :--- | :--- | :--- |
| coords | `coords` | `triangle` |
| midpoint | `midpoint-of` |  |
| divide | `divides`, `ratio` |  |
| foot | `foot-of`, `onto` |  |
| intersection | `meet` | `index` |
| on-object | `on`, `position` |  |
| polar | `angle`, `radius` | `center` |
| weights | `triangle`, `weights` | `system` |
| triangle-center | `triangle`, `which` |  |
| conjugate | `conjugate`, `conjugate-of`, `triangle` |  |
| harmonic | `harmonic-of` |  |
| pole | `circle`, `pole-of` |  |
| similarity-center | `similarity-of` | `side` |
| random | `random-on` | `seed` |

- `system`: `barycentric`, `trilinear`
- `conjugate`: `isogonal`, `isotomic`, `cyclocevian`
- `side`: `internal`, `external`
- `which`: `orthopole`, `terquem`, `schiffler`, `nagel`, `gergonne`, `miquel`
- Khóa vẽ riêng: `label-position`
- Trường: `x`, `y`, `z`, `coords`, `barycentric`, `trilinear`

### `Line`

Đường thẳng, đoạn, tia, vectơ.

| Kiểu nhập | Phải có | Có thể thêm |
| :--- | :--- | :--- |
| points | `points` |  |
| equation | `eq` |  |
| parallel | `parallel-to`, `through` |  |
| perpendicular | `perpendicular-to`, `through` |  |
| slope | `slope`, `through` |  |
| direction | `direction`, `through` |  |
| bisector | `bisects` | `side` |
| perpendicular-bisector | `midperp-of` |  |
| tangent | `tangent-to` | `index`, `side`, `through` |
| radical-axis | `radical-axis-of` |  |
| polar | `circle`, `polar-of` |  |
| planes | `meet` |  |
| triangle-line | `triangle`, `which` | `at` |

- `side`: `internal`, `external`
- `which`: `euler`, `simson`, `steiner`, `lemoine`, `orthic`, `droz-farny`, `trilinear-polar`
- `extent`: `line`, `segment`, `ray`, `vector`
- Khóa vẽ riêng: `extent`
- Trường: `a`, `b`, `c`, `slope`, `angle`, `direction`, `length`, `midpoint`, `contacts`

### `Circle`

Đường tròn.

| Kiểu nhập | Phải có | Có thể thêm |
| :--- | :--- | :--- |
| center-radius | `center`, `radius` |  |
| center-through | `center`, `through` |  |
| points | `points` |  |
| diameter | `diameter` |  |
| equation | `eq` |  |
| triangle-circle | `triangle`, `which` | `at` |
| tangent | `tangent-to` | `index`, `through` |
| apollonius | `divides`, `ratio` |  |

- `which`: `incircle`, `circumcircle`, `nine-point`, `excircle-a`, `excircle-b`, `excircle-c`, `mixtilinear-a`, `mixtilinear-b`, `mixtilinear-c`, `ex-mixtilinear-a`, `ex-mixtilinear-b`, `ex-mixtilinear-c`, `hagge`, `terquem`
- Trường: `center`, `radius`, `area`, `circumference`, `eq`

### `Arc`

Cung tròn và hình quạt.

| Kiểu nhập | Phải có | Có thể thêm |
| :--- | :--- | :--- |
| angles | `circle`, `from-angle`, `to-angle` | `inner-radius`, `sector` |
| points | `points` | `inner-radius`, `sector` |

- Trường: `length`, `area`, `chord`, `midpoint`

### `Triangle`

Tam giác và các tâm của nó.

| Kiểu nhập | Phải có | Có thể thêm |
| :--- | :--- | :--- |
| points | `points` |  |
| sides | `sides` | `angles` |

- Trường: `area`, `perimeter`, `sides`, `angles`, `centroid`, `circumcenter`, `incenter`, `orthocenter`, `excenter-a`, `excenter-b`, `excenter-c`, `nine-point`, `nagel`, `gergonne`, `symmedian`, `spieker`, `mittenpunkt`, `feuerbach`, `fermat-1`, `fermat-2`, `isodynamic-1`, `isodynamic-2`, `brocard-1`, `brocard-2`, `schiffler`, `kosnita`, `taylor`, `johnson`, `musselman`, `contacts`

### `Polygon`

Đa giác.

| Kiểu nhập | Phải có | Có thể thêm |
| :--- | :--- | :--- |
| points | `points` |  |
| regular | `center`, `n`, `radius` |  |

- Trường: `area`, `signed-area`, `perimeter`, `is-convex`, `centroid`

### `Conic`

Elip, hyperbol, parabol.

| Kiểu nhập | Phải có | Có thể thêm |
| :--- | :--- | :--- |
| axes | `kind`, `semi-axes` | `angle`, `center` |
| focus-directrix | `directrix`, `focus` | `eccentricity` |
| foci | `foci`, `semi-major` |  |
| equation | `eq` |  |
| points | `points` |  |

- `kind`: `ellipse`, `hyperbola`
- Trường: `kind`, `center`, `foci`, `vertices`, `directrices`, `asymptotes`, `eccentricity`, `area`, `arc-length`, `eq`

### `Plane`

Mặt phẳng trong không gian.

| Kiểu nhập | Phải có | Có thể thêm |
| :--- | :--- | :--- |
| points | `points` |  |
| equation | `eq` |  |
| normal | `normal`, `through` |  |
| parallel | `parallel-to`, `through` |  |
| perpendicular | `perpendicular-to`, `through` |  |
| perpendicular-bisector | `midperp-of` |  |
| tangent | `tangent-to`, `through` |  |

- Trường: `a`, `b`, `c`, `d`, `normal`

### `Solid`

Khối trong không gian. Khóa `kind` chọn kiểu nhập.

| Kiểu nhập | Phải có | Có thể thêm |
| :--- | :--- | :--- |
| sphere | `center`, `radius` |  |
| tetrahedron | `points` |  |
| box | `sizes` | `at` |
| pyramid | `apex`, `base` |  |
| prism | `base`, `height` |  |
| cone | `center`, `height`, `radius` |  |
| cylinder | `center`, `height`, `radius` |  |

- Trường: `volume`, `surface-area`, `lateral-area`, `center`, `radius`

### `Transform`

Phép biến hình của điểm, đường, đường tròn, đa giác, conic. Khóa `kind` chọn kiểu nhập.

| Kiểu nhập | Phải có | Có thể thêm |
| :--- | :--- | :--- |
| translation | `object`, `vector` |  |
| rotation | `angle`, `center`, `object` |  |
| line-reflection | `axis`, `object` |  |
| point-reflection | `center`, `object` |  |
| glide-reflection | `axis`, `object`, `vector` |  |
| homothety | `center`, `object`, `ratio` |  |
| spiral | `angle`, `center`, `object`, `ratio` |  |
| inversion | `circle`, `object` |  |
| between | `from-object`, `to-object` |  |

- Trường: `image`, `matrix`, `center`, `angle`, `ratio`

### `Measure`

Đại lượng giữa các đối tượng. Khóa `kind` chọn kiểu nhập.

| Kiểu nhập | Phải có | Có thể thêm |
| :--- | :--- | :--- |
| distance | `objects` |  |
| angle | `objects` | `directed` |
| power | `objects` |  |
| tangent-length | `objects` |  |

- Trường: `value`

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
| miquel | `points` |  |
| monge | `objects` |  |

- Trường: `line`, `point`, `circle`, `points`

### `Mark`

Dấu trên hình: góc, góc vuông, đoạn bằng nhau, song song, độ dài, nhãn. Khóa `kind` chọn kiểu nhập.

| Kiểu nhập | Phải có | Có thể thêm |
| :--- | :--- | :--- |
| angle | `points` | `count`, `label`, `radius` |
| right-angle | `points` |  |
| equal | `segments` | `count` |
| parallel | `segments` | `count` |
| length | `points` | `label`, `offset` |
| label | `at`, `label` |  |

- Khóa vẽ riêng: `label-position`

### `Locus`

Điểm phụ thuộc tham số: quỹ tích, quét, giá trị lớn nhất hoặc nhỏ nhất.

| Kiểu nhập | Phải có | Có thể thêm |
| :--- | :--- | :--- |
| trace | `domain`, `point`, `var` | `steps` |
| optimize | `domain`, `goal`, `measure`, `var` | `steps` |

- `goal`: `max`, `min`
- Trường: `points`, `value`, `at`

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
| accumulation | `integral-of`, `lower` | `at`, `domain`, `params`, `var` |
| spline | `points` | `at`, `domain`, `params`, `var` |

- `view`: `graph`, `variation-table`, `sign-table`, `value-table`
- Khóa vẽ riêng: `between`, `partition`, `tangents-at`, `view`
- Trường: `expr`, `value`, `domain`, `range`, `symmetry`, `continuity`, `differentiability`, `roots`, `extrema`, `inflections`, `asymptotes`, `monotonic`, `concavity`, `signs`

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
| volume | `between`, `lower`, `upper` | `axis`, `method` |
| arc-length | `function`, `lower`, `upper` |  |
| surface-area | `function`, `lower`, `upper` | `axis` |
| centroid | `between`, `lower`, `upper` |  |
| riemann | `function`, `lower`, `steps`, `upper` | `sample` |
| optimum | `function`, `lower`, `upper` | `goal` |
| taylor | `at`, `function`, `order` |  |
| kinematics | `function` | `at` |
| intersections | `between` | `domain` |

- `side`: `left`, `right`
- `sample`: `left`, `right`, `midpoint`, `trapezoid`
- `method`: `disk`, `washer`, `shell`
- `goal`: `max`, `min`
- Trường: `result`, `expr`, `points`, `line`, `value-at`

### `Curve`

Đường cong phẳng không phải đồ thị hàm.

| Kiểu nhập | Phải có | Có thể thêm |
| :--- | :--- | :--- |
| implicit | `eq` |  |
| parametric | `domain`, `x-expr`, `y-expr` |  |
| polar | `domain`, `r-expr` |  |
| polyline | `points` |  |

- Trường: `path`, `conic-type`, `center`, `foci`, `vertices`, `axes`, `eccentricity`, `slope`, `analysis`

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
| roots | `function`, `param` | `count`, `domain` |
| extrema | `function`, `param` | `count` |
| monotonic | `function`, `param` | `domain`, `trend` |
| line-meets | `function`, `line`, `param` | `count` |

- `trend`: `increasing`, `decreasing`
- Trường: `condition`, `intervals`

### `Surface`

Mặt cong và khối tròn xoay để vẽ.

| Kiểu nhập | Phải có | Có thể thêm |
| :--- | :--- | :--- |
| formula | `domain`, `expr` |  |
| revolve | `axis`, `between`, `lower`, `upper` |  |

- Khóa vẽ riêng: `camera`
- Trường: `points`

## `fastgraph`

### `Graph`

Đồ thị.

| Kiểu nhập | Phải có | Có thể thêm |
| :--- | :--- | :--- |
| edges | `edges` | `directed`, `multiple`, `vertices` |
| matrix | `matrix` | `directed`, `multiple`, `vertices` |
| preset | `n`, `preset` | `directed`, `multiple` |
| prufer | `prufer` | `directed`, `multiple` |
| points | `points`, `threshold` | `directed`, `multiple` |
| derive | `graph`, `op` | `directed`, `edges`, `multiple`, `vertices` |

- `preset`: `complete`, `cycle`, `path`, `wheel`, `star`, `petersen`
- `op`: `complement`, `line-graph`, `subgraph`, `contract`
- `layout`: `circle`, `grid`, `tree`, `spring`, `bipartite`
- `orientation`: `down`, `right`, `up`, `left`
- Khóa vẽ riêng: `colors-from`, `layout`, `orientation`, `positions`, `root`
- Trường: `num-v`, `num-e`, `degrees`, `components`, `is-connected`, `is-bipartite`, `bridges`, `adjacency`, `incidence`, `laplacian`, `spectrum`, `prufer`, `triangles`

### `Path`

Đường đi và duyệt.

| Kiểu nhập | Phải có | Có thể thêm |
| :--- | :--- | :--- |
| search | `graph` | `method`, `source`, `target` |

- `method`: `dijkstra`, `floyd-warshall`, `bfs`, `dfs`
- `view`: `graph`, `table`
- Khóa vẽ riêng: `view`
- Trường: `distance`, `path`, `distances`, `order`, `parents`, `steps`

### `Tree`

Cây khung.

| Kiểu nhập | Phải có | Có thể thêm |
| :--- | :--- | :--- |
| spanning | `graph` | `goal`, `method`, `source` |

- `method`: `kruskal`, `prim`
- `goal`: `min`, `max`
- Trường: `weight`, `edges`, `steps`

### `Circuit`

Chu trình Euler, Hamilton, người đưa thư. Khóa `kind` chọn kiểu nhập.

| Kiểu nhập | Phải có | Có thể thêm |
| :--- | :--- | :--- |
| euler | `graph` | `source` |
| hamilton | `graph` | `source` |
| postman | `graph` | `source` |

- Trường: `exists`, `path`, `weight`, `odd-vertices`

### `Flow`

Luồng cực đại.

| Kiểu nhập | Phải có | Có thể thêm |
| :--- | :--- | :--- |
| flow | `graph`, `source`, `target` |  |

- Trường: `value`, `min-cut`, `flows`, `steps`

### `Matching`

Ghép cặp.

| Kiểu nhập | Phải có | Có thể thêm |
| :--- | :--- | :--- |
| matching | `graph` | `left`, `right` |

- Trường: `size`, `edges`, `vertex-cover`, `hall-violation`

### `Coloring`

Tô màu. Khóa `kind` chọn kiểu nhập.

| Kiểu nhập | Phải có | Có thể thêm |
| :--- | :--- | :--- |
| vertex | `graph` | `colors` |
| edge | `graph` | `colors` |
| ramsey | `colors`, `graph`, `sizes` |  |

- Trường: `chromatic`, `colors`, `exists`

### `Extremal`

Đại lượng cực trị. Khóa `kind` chọn kiểu nhập.

| Kiểu nhập | Phải có | Có thể thêm |
| :--- | :--- | :--- |
| clique | `graph` |  |
| independent | `graph` |  |
| max-cut | `graph` |  |
| forbidden | `graph`, `subgraph` |  |

- Trường: `value`, `vertices`, `edges`

### `Tournament`

Giải đấu vòng tròn.

| Kiểu nhập | Phải có | Có thể thêm |
| :--- | :--- | :--- |
| edges | `edges` | `vertices` |

- Trường: `scores`, `kings`, `cyclic-triples`, `path`

### `Hull`

Bao lồi của tập điểm.

| Kiểu nhập | Phải có | Có thể thêm |
| :--- | :--- | :--- |
| points | `points` | `method` |

- `method`: `monotone-chain`, `jarvis`
- Trường: `vertices`, `area`, `perimeter`, `diameter`, `width`, `enclosing-circle`

### `Lattice`

Đa giác trên lưới nguyên.

| Kiểu nhập | Phải có | Có thể thêm |
| :--- | :--- | :--- |
| polygon | `points` |  |

- Trường: `area`, `interior`, `boundary`, `interior-points`, `ehrhart`

### `Farey`

Dãy Farey và cây Stern–Brocot.

| Kiểu nhập | Phải có | Có thể thêm |
| :--- | :--- | :--- |
| order | `order` |  |

- Trường: `terms`, `count`, `tree`

### `Tiling`

Lát bảng ô vuông.

| Kiểu nhập | Phải có | Có thể thêm |
| :--- | :--- | :--- |
| board | `cols`, `rows`, `tile` | `holes` |

- Trường: `exists`, `placement`, `invariant`

## `fastlinalg`

### `System`

Hệ phương trình tuyến tính.

| Kiểu nhập | Phải có | Có thể thêm |
| :--- | :--- | :--- |
| equations | `eq` | `method`, `param`, `vars` |

- `method`: `auto`, `gauss`, `cramer`, `inverse`
- Khóa vẽ riêng: `param-values`
- Trường: `status`, `rank`, `rank-augmented`, `det`, `solution`, `cramer-dets`, `inverse`, `free-vars`, `general-solution`, `det-polys`, `generic-status`, `cases`

### `Matrix`

Ma trận.

| Kiểu nhập | Phải có | Có thể thêm |
| :--- | :--- | :--- |
| entries | `entries` |  |
| sum | `left`, `op`, `right` |  |
| power | `left`, `op`, `power` |  |
| scale | `left`, `op`, `scalar` |  |
| unary | `left`, `op` |  |

- `op`: `add`, `sub`, `mul`, `smul`, `power`, `transpose`, `inv`
- Trường: `rows`, `cols`, `entries`, `rank`, `det`, `trace`

### `Region`

Miền nghiệm của hệ bất phương trình bậc nhất hai ẩn.

| Kiểu nhập | Phải có | Có thể thêm |
| :--- | :--- | :--- |
| inequalities | `ineq` | `test-points`, `vars` |

- `outside`: `none`, `hatch`, `fill`
- Khóa vẽ riêng: `line-labels`, `outside`, `overlay`
- Trường: `status`, `vertex-count`, `vertices`, `vertex-names`, `vertex-in`, `area`, `lattice`, `points-inside`

### `Objective`

Giá trị lớn nhất, nhỏ nhất trên miền nghiệm.

| Kiểu nhập | Phải có | Có thể thêm |
| :--- | :--- | :--- |
| optimize | `expr`, `region` | `goal`, `integer`, `vars` |

- `goal`: `max`, `min`, `both`
- `outside`: `none`, `hatch`, `fill`
- Khóa vẽ riêng: `levels`, `line-labels`, `outside`
- Trường: `coeffs`, `max-status`, `max-value`, `max-point`, `max-unique`, `min-status`, `min-value`, `min-point`, `min-unique`, `vertex-values`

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

- Trường: `value`

### `Newton`

Khai triển nhị thức.

| Kiểu nhập | Phải có | Có thể thêm |
| :--- | :--- | :--- |
| binomial | `expr` | `descending`, `find-max-coeff`, `find-power`, `var` |

- `view`: `coefficients`, `pascal`
- Khóa vẽ riêng: `view`
- Trường: `n`, `term-count`, `other`, `coeffs`, `powers`, `powers2`, `found`, `found-index`, `found-coeff`, `max-coeff`, `max-coeff-index`, `max-coeff-power`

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

- Trường: `names`, `regions`, `region-probs`, `is-independent`, `is-exclusive`, `p-union`, `p-neither`, `p-given`, `query-prob`, `query-regions`

### `Tree`

Cây xác suất, xác suất toàn phần, Bayes.

| Kiểu nhập | Phải có | Có thể thêm |
| :--- | :--- | :--- |
| branches | `branches`, `children` | `root-label` |
| total | `branches`, `children`, `event` | `root-label` |
| bayes | `branches`, `children`, `evidence`, `hypothesis` | `root-label` |

- `orientation`: `right`, `down`
- Khóa vẽ riêng: `orientation`
- Trường: `prob`, `complement`, `numerator`, `denominator`, `posterior`, `branch-names`, `branch-probs`, `child-parents`, `child-names`, `child-probs`

### `Table`

Bảng xác suất hai chiều.

| Kiểu nhập | Phải có | Có thể thêm |
| :--- | :--- | :--- |
| counts | `counts` | `col-labels`, `first`, `row-labels` |
| probabilities | `probabilities` | `col-labels`, `first`, `row-labels` |

- `first`: `row`, `col`
- Trường: `nrows`, `ncols`, `total`, `independent`, `row-sums`, `col-sums`, `cells`, `branch-names`, `branch-probs`

### `Distribution`

Phân phối rời rạc có tên. Khóa `kind` chọn kiểu nhập.

| Kiểu nhập | Phải có | Có thể thêm |
| :--- | :--- | :--- |
| binomial | `n`, `p` | `at`, `max-k`, `var` |
| bernoulli | `p` | `at`, `max-k`, `var` |
| geometric | `p` | `at`, `max-k`, `var` |
| poisson | `lambda` | `at`, `max-k`, `var` |
| hypergeom | `draws`, `population`, `successes` | `at`, `max-k`, `var` |
| uniform | `lower`, `upper` | `at`, `max-k`, `var` |

- `view`: `bars`, `cdf`
- Khóa vẽ riêng: `view`
- Trường: `support`, `pmf`, `cdf`, `mass`, `tail`, `mean`, `variance`, `median`, `mode`, `pmf-at`, `cdf-at`, `sf-at`

### `RV`

Biến ngẫu nhiên rời rạc cho bằng bảng.

| Kiểu nhập | Phải có | Có thể thêm |
| :--- | :--- | :--- |
| table | `probabilities` | `at`, `chebyshev-k`, `markov-a`, `var` |
| cumulative | `cumulative` | `at`, `chebyshev-k`, `markov-a`, `var` |
| linear | `linear`, `of` | `chebyshev-k`, `markov-a` |
| sum | `copies`, `of` | `chebyshev-k`, `markov-a` |
| add | `summands` | `chebyshev-k`, `markov-a` |

- `view`: `bars`, `cdf`
- Khóa vẽ riêng: `view`
- Trường: `n`, `x`, `p`, `cdf`, `mean`, `mean-square`, `variance`, `sd`, `median`, `modes`, `pmf-at`, `cdf-at`, `sf-at`

## `fastseq`

### `Progression`

Cấp số cộng, cấp số nhân.

| Kiểu nhập | Phải có | Có thể thêm |
| :--- | :--- | :--- |
| arithmetic | `diff`, `first-term`, `kind` | `n` |
| geometric | `first-term`, `kind`, `ratio` | `n` |
| given | `given`, `kind` | `n` |
| insert | `between`, `insert`, `kind` | `n` |
| check | `terms` | `n`, `param` |

- `kind`: `ap`, `gp`
- `view`: `points`, `geometric`
- Khóa vẽ riêng: `view`
- Trường: `first-term`, `diff`, `ratio`, `term-n`, `sum-n`, `is-ap`, `is-gp`, `common`, `param-values`

### `Formula`

Dãy số.

| Kiểu nhập | Phải có | Có thể thêm |
| :--- | :--- | :--- |
| closed | `expr` | `n`, `start`, `var`, `where` |
| recurrence | `init`, `recurrence` | `n`, `start`, `var`, `where` |
| derive | `op`, `sequence` | `n`, `second`, `shift-by`, `start`, `var`, `where` |

- `op`: `add`, `sub`, `mul`, `div`, `shift`, `reciprocal`, `partial-sum`
- `view`: `points`, `cobweb`
- Khóa vẽ riêng: `view`
- Trường: `terms`, `diffs`, `limit`, `converges`, `closed-form`, `found-index`, `is-monotonic`

### `Sum`

Tổng hữu hạn.

| Kiểu nhập | Phải có | Có thể thêm |
| :--- | :--- | :--- |
| sum | `expr`, `lower`, `upper` | `threshold`, `var` |

- Trường: `total`, `partials`, `closed-form`, `found-index`

### `Decimal`

Số thập phân vô hạn tuần hoàn.

| Kiểu nhập | Phải có | Có thể thêm |
| :--- | :--- | :--- |
| repeating | `decimal` |  |

- Trường: `fraction`, `period`

### `Finance`

Bài toán lãi suất. Khóa `kind` chọn kiểu nhập.

| Kiểu nhập | Phải có | Có thể thêm |
| :--- | :--- | :--- |
| simple | `periods`, `principal`, `rate` | `compounding`, `inflation`, `period-unit`, `round-to`, `timing`, `withdraw` |
| compound | `periods`, `principal`, `rate` | `compounding`, `inflation`, `period-unit`, `round-to`, `timing`, `withdraw` |
| savings | `payment`, `periods`, `rate` | `compounding`, `inflation`, `period-unit`, `principal`, `round-to`, `timing`, `withdraw` |
| annuity | `periods`, `principal`, `rate` | `compounding`, `inflation`, `period-unit`, `round-to`, `timing`, `withdraw` |
| loan | `periods`, `principal`, `rate` | `compounding`, `inflation`, `method`, `period-unit`, `round-to`, `timing`, `withdraw` |
| goal | `principal`, `rate`, `threshold` | `compounding`, `inflation`, `period-unit`, `round-to`, `timing`, `withdraw` |

- `method`: `equal-payment`, `equal-principal`
- `period-unit`: `year`, `quarter`, `month`
- `timing`: `end`, `start`
- `view`: `balance`, `breakdown`, `cash-flow`
- Khóa vẽ riêng: `view`
- Trường: `future-value`, `present-value`, `interest`, `payment`, `real-value`, `found-periods`, `schedule`

### `Plans`

So sánh các phương án tài chính.

| Kiểu nhập | Phải có | Có thể thêm |
| :--- | :--- | :--- |
| compare | `plans` | `names` |

- `view`: `bars`, `lines`
- Khóa vẽ riêng: `view`
- Trường: `best`, `totals`, `difference`

## `fastset`

### `Finite`

Tập hữu hạn.

| Kiểu nhập | Phải có | Có thể thêm |
| :--- | :--- | :--- |
| elements | `elements` |  |
| rule | `domain`, `rule` |  |
| operation | `op`, `sets` |  |
| complement | `op`, `sets`, `universe` |  |
| powerset | `powerset-of` | `avoids`, `contains`, `sizes` |
| between | `lower-set`, `upper-set` | `sizes` |

- `op`: `union`, `inter`, `diff`, `symdiff`, `cartesian`, `comp`
- `view`: `list`, `hasse`, `grid`
- Khóa vẽ riêng: `view`
- Trường: `elements`, `size`, `subsets`, `power-count`, `is-empty`

### `Relation`

Quan hệ giữa hai tập, hoặc quan hệ trên một tập.

| Kiểu nhập | Phải có | Có thể thêm |
| :--- | :--- | :--- |
| compare | `sets` |  |
| pairs | `base-set`, `pairs` |  |

- Trường: `is-equal`, `is-subset`, `is-superset`, `is-disjoint`, `is-reflexive`, `is-symmetric`, `is-transitive`

### `RealSet`

Tập con của tập số thực: khoảng, hợp, giao, tập nghiệm.

| Kiểu nhập | Phải có | Có thể thêm |
| :--- | :--- | :--- |
| expression | `expr` | `at` |
| inequality | `ineq` | `at`, `domain`, `var` |
| operation | `op`, `sets` | `at` |

- `op`: `union`, `inter`, `diff`, `comp`
- Khóa vẽ riêng: `with`
- Trường: `normalized`, `intervals`, `kind`, `lower`, `upper`, `length`, `is-empty`, `is-bounded`, `contains`

### `Condition`

Điều kiện của tham số để các tập có quan hệ cho trước. Khóa `kind` chọn kiểu nhập.

| Kiểu nhập | Phải có | Có thể thêm |
| :--- | :--- | :--- |
| subset | `param`, `sets` |  |
| disjoint | `param`, `sets` |  |
| nonempty | `param`, `sets` |  |
| equal | `param`, `sets` |  |

- Trường: `condition`, `intervals`

### `Venn`

Đếm bằng biểu đồ Venn.

| Kiểu nhập | Phải có | Có thể thêm |
| :--- | :--- | :--- |
| counts | `counts` | `exact`, `universe` |

- Trường: `universe`, `union`, `neither`, `regions`, `min-inter`, `max-inter`

### `Hierarchy`

Sơ đồ bao hàm N, Z, Q, R.

| Kiểu nhập | Phải có | Có thể thêm |
| :--- | :--- | :--- |
| samples | `samples` |  |


### `Logic`

Mệnh đề.

| Kiểu nhập | Phải có | Có thể thêm |
| :--- | :--- | :--- |
| expression | `expr` | `form-of`, `vars` |
| compare | `left`, `right` | `vars` |
| inference | `conclusion`, `premises` | `vars` |
| quantifier | `domain`, `expr`, `quantifier`, `var` |  |
| condition | `domain`, `left`, `right`, `var` |  |

- `form-of`: `simplified`, `negation`, `cnf`, `dnf`, `converse`, `contrapositive`, `inverse`
- `quantifier`: `forall`, `exists`
- `view`: `truth-table`
- Khóa vẽ riêng: `view`
- Trường: `result`, `is-tautology`, `is-contradiction`, `is-equiv`, `is-valid`, `is-necessary`, `is-sufficient`, `truth-values`, `negation`, `counterexample`

### `Karnaugh`

Bìa Karnaugh.

| Kiểu nhập | Phải có | Có thể thêm |
| :--- | :--- | :--- |
| minterms | `minterms` | `vars` |
| expression | `expr` | `vars` |

- Trường: `simplified`, `implicants`, `literal-count`

## `faststat`

### `Dataset`

Mẫu số liệu một biến, số hoặc phân loại.

| Kiểu nhập | Phải có | Có thể thêm |
| :--- | :--- | :--- |
| values | `data` | `at`, `quantile-method`, `sort`, `weights` |
| frequencies | `freq-table` | `at`, `quantile-method`, `sort` |
| relative | `relative-table` | `at`, `quantile-method`, `sort` |
| cumulative | `cumulative` | `at`, `quantile-method`, `relative`, `sort` |
| range | `lower`, `upper` | `at`, `quantile-method`, `sort`, `step-size` |
| random-rows | `column`, `table` | `at`, `quantile-method`, `sort` |
| derive | `dataset`, `op` | `at`, `expr`, `linear`, `quantile-method`, `sizes`, `sort`, `trim`, `where`, `with` |

- `op`: `filter`, `slice`, `sort`, `map`, `linear`, `center`, `standardize`, `min-max`, `trim`, `trim-outliers`, `top`, `merge`, `append`, `expand`
- `sort`: `none`, `ascending`, `descending`
- `quantile-method`: `school`, `inclusive`, `exclusive`
- `view`: `bars`, `pie`, `box`, `points`, `ogive`, `cdf`
- `by`: `frequency`, `relative`, `cumulative`
- Khóa vẽ riêng: `by`, `view`
- Trường: `n`, `values`, `freqs`, `relative`, `cumulative`, `mean`, `median`, `modes`, `variance`, `sample-variance`, `sd`, `cv`, `quartiles`, `deciles`, `percentiles`, `quantile`, `trimmed-mean`, `fences`, `outliers`, `count-at`, `freq-at`

### `Grouped`

Mẫu số liệu ghép nhóm.

| Kiểu nhập | Phải có | Có thể thêm |
| :--- | :--- | :--- |
| frequencies | `bins`, `freqs` | `at`, `closed` |
| relative | `bins`, `relative-freqs` | `at`, `closed`, `n` |
| cumulative | `bins`, `cumulative-freqs` | `at`, `closed` |
| density | `bins`, `densities` | `at`, `closed`, `n` |
| midpoints | `freqs`, `midpoints` | `at`, `closed` |
| uniform | `freqs`, `start`, `width` | `at`, `closed` |
| group | `dataset` | `at`, `bins`, `closed`, `count`, `start`, `width` |
| rebin | `bins`, `grouped` | `at`, `closed` |

- `closed`: `left`, `right`
- `view`: `histogram`, `polygon`, `ogive`
- `by`: `frequency`, `relative`, `density`
- Khóa vẽ riêng: `by`, `view`
- Trường: `n`, `lowers`, `uppers`, `midpoints`, `widths`, `freqs`, `relative`, `cumulative`, `densities`, `percents`, `mean`, `median`, `modal-class`, `variance`, `sd`, `quartiles`, `deciles`, `percentiles`, `quantile`

### `Bivariate`

Mẫu số liệu hai biến và hồi quy.

| Kiểu nhập | Phải có | Có thể thêm |
| :--- | :--- | :--- |
| pairs | `x-vals`, `y-vals` | `at`, `weights` |
| datasets | `x-data`, `y-data` | `at` |
| derive | `bivariate`, `x-map`, `y-map` | `at` |

- `view`: `scatter`, `regression`
- Khóa vẽ riêng: `view`
- Trường: `n`, `mean-x`, `mean-y`, `var-x`, `var-y`, `sd-x`, `sd-y`, `covariance`, `corr`, `slope`, `intercept`, `predicted`, `residuals`, `x-vals`, `y-vals`

### `Contingency`

Bảng tần số hai chiều.

| Kiểu nhập | Phải có | Có thể thêm |
| :--- | :--- | :--- |
| counts | `counts` | `col-labels`, `given`, `row-labels` |

- Trường: `total`, `cells`, `row-totals`, `col-totals`, `expected`, `row-profile`, `col-profile`, `slice`, `chi-square`

### `Series`

Một hoặc nhiều dãy số liệu theo thời gian hay nhóm.

| Kiểu nhập | Phải có | Có thể thêm |
| :--- | :--- | :--- |
| single | `labels`, `values` |  |
| multiple | `columns`, `labels` |  |
| derive | `op`, `series` | `with` |

- `op`: `append`, `slice`, `concat`, `pick`
- `view`: `lines`, `bars`, `stacked`
- Khóa vẽ riêng: `view`
- Trường: `values`, `labels`, `growth`, `growth-rate`, `mean`, `total`

## `fasttrig`

### `Angle`

Góc lượng giác.

| Kiểu nhập | Phải có | Có thể thêm |
| :--- | :--- | :--- |
| measure | `angle` | `unit` |
| from-value | `ratio-name`, `value` | `domain`, `quadrant` |

- `unit`: `deg`, `rad`
- `ratio-name`: `sin`, `cos`, `tan`, `cot`
- `view`: `unit-circle`, `arc`, `axis-line`
- Khóa vẽ riêng: `view`
- Trường: `rad`, `deg`, `principal`, `sin`, `cos`, `tan`, `cot`, `quadrant`, `candidates`

### `Equation`

Phương trình lượng giác.

| Kiểu nhập | Phải có | Có thể thêm |
| :--- | :--- | :--- |
| equation | `eq` | `domain`, `exclude`, `param`, `unit`, `var` |

- `unit`: `deg`, `rad`
- Trường: `status`, `roots`, `count`, `general`, `families`, `excluded`

### `Inequality`

Bất phương trình lượng giác.

| Kiểu nhập | Phải có | Có thể thêm |
| :--- | :--- | :--- |
| inequality | `ineq` | `domain`, `unit`, `var` |

- `unit`: `deg`, `rad`
- Trường: `status`, `general`, `intervals`

### `RootSet`

Họ nghiệm: gộp, loại, lọc theo khoảng.

| Kiểu nhập | Phải có | Có thể thêm |
| :--- | :--- | :--- |
| families | `families` | `domain`, `var` |
| combine | `roots-of` | `domain`, `var` |
| exclude | `exclude`, `roots-of` | `domain`, `var` |

- Trường: `families`, `roots`, `count`, `sum`

### `Condition`

Điều kiện của tham số để phương trình có nghiệm.

| Kiểu nhập | Phải có | Có thể thêm |
| :--- | :--- | :--- |
| solvable | `eq`, `param` | `count`, `domain`, `var` |

- Trường: `condition`, `intervals`

### `Transform`

Biến đổi và kiểm đẳng thức lượng giác.

| Kiểu nhập | Phải có | Có thể thêm |
| :--- | :--- | :--- |
| rewrite | `expr` | `form-of`, `var` |
| verify | `left`, `right` | `var` |

- `form-of`: `simplified`, `expanded`, `product`, `sum`, `reduced`, `single-wave`
- Trường: `result`, `is-valid`, `counterexample`

### `Wave`

Hàm dạng sin và mô hình dao động.

| Kiểu nhập | Phải có | Có thể thêm |
| :--- | :--- | :--- |
| formula | `expr` | `domain` |
| motion | `amplitude`, `period` | `at`, `phase`, `shift`, `threshold` |
| ferris-wheel | `center-height`, `period`, `radius` | `at`, `start-position`, `threshold` |
| elevation | `angles`, `distance`, `eye-height` |  |

- `view`: `graph`, `scene`
- Khóa vẽ riêng: `view`, `with`
- Trường: `amplitude`, `period`, `phase`, `min-val`, `max-val`, `value-at`, `reaches`, `height`

### `Triangle`

Giải tam giác từ cạnh và góc.

| Kiểu nhập | Phải có | Có thể thêm |
| :--- | :--- | :--- |
| parts | `angles`, `sides` | `branch` |
| sides | `sides` |  |

- `branch`: `acute`, `obtuse`
- Trường: `a`, `b`, `c`, `angle-a`, `angle-b`, `angle-c`, `area`, `circumradius`, `inradius`, `heights`, `medians`, `status`

## Khóa nhập

| Khóa | Kiểu | Nghĩa |
| :--- | :--- | :--- |
| `amplitude` | rat | Biên độ |
| `angle` | real | Số đo góc; ở fasttrig nhận cả bội của pi |
| `angles` | map<real> | Các góc đã biết, gọi theo tên: {A: 60, B: 45} |
| `apex` | obj<Point> | Đỉnh của hình chóp |
| `assert` | bool | Báo lỗi nếu quan hệ sai |
| `at` | expr | Chỗ cần tính: giá trị của biến, hoặc một điểm |
| `avoids` | list<text> | Các phần tử không được có |
| `axis` | obj<Line> | Trục: một đường thẳng |
| `base` | obj<Polygon> | Đáy của khối |
| `base-set` | text | Tập nền của quan hệ |
| `between` | list<obj> | Hai đối tượng hoặc hai số kẹp ở giữa |
| `bins` | list<text> | Các khoảng của mẫu ghép nhóm: {0:10, 10:20} |
| `bisects` | list<obj<Point>> | Góc cần chia đôi, đỉnh ở giữa: {A, B, C} |
| `bivariate` | obj<Bivariate> | Mẫu hai biến nguồn |
| `branch` | choice | Chọn nghiệm khi có hai tam giác |
| `branches` | list<text> | Nhánh cấp một: {A: 1/3, B: 2/3} |
| `center` | obj<Point> | Tâm |
| `center-height` | real | Độ cao của tâm vòng quay |
| `change` | expr | Phép biến đổi đồ thị viết theo f: 2*f(x-1)+3 |
| `chebyshev-k` | rat | Hệ số k của bất đẳng thức Chebyshev |
| `children` | list<text> | Nhánh cấp hai: {A/T: 1/4} |
| `circle` | obj<Circle> | Đường tròn dùng để dựng |
| `closed` | choice | Đầu mút thuộc khoảng: trái hay phải |
| `col-labels` | list<text> | Nhãn các cột |
| `colors` | int | Số màu được dùng |
| `cols` | int | Số cột của bảng |
| `column` | text | Tên cột lấy từ bảng |
| `columns` | text | Nhiều dãy, cách nhau bởi dấu chấm phẩy |
| `complement` | bool | Tính kèm biến cố đối |
| `compose` | list<expr> | Các hàm hợp từ ngoài vào trong: {f, g} |
| `compounding` | int | Số lần ghép lãi trong một kỳ |
| `conclusion` | text | Kết luận cần kiểm |
| `conjugate` | choice | Phép liên hợp nào |
| `conjugate-of` | obj<Point> | Điểm cần lấy liên hợp |
| `contains` | list<text> | Các phần tử phải có |
| `coords` | point | Tọa độ, hai hoặc ba thành phần |
| `copies` | int | Số bản sao độc lập được cộng |
| `count` | int | Số lượng yêu cầu: số nghiệm, số vạch, số nhóm |
| `counts` | text | Bảng số đếm; hàng cách nhau bởi dấu chấm phẩy, hoặc {A: 40, A&B: 12} |
| `cumulative` | list<text> | Bảng giá trị tích lũy: {1: 3, 2: 7} |
| `cumulative-freqs` | list<rat> | Tần số tích lũy của từng nhóm |
| `data` | list<text> | Các giá trị của mẫu |
| `dataset` | obj<Dataset> | Mẫu số liệu nguồn |
| `decimal` | text | Số thập phân tuần hoàn: 0.1(6) |
| `densities` | list<rat> | Mật độ của từng nhóm |
| `descending` | bool | Sắp xếp giảm dần |
| `diameter` | list<obj<Point>> | Hai đầu đường kính |
| `diff` | rat | Công sai |
| `directed` | bool | Có xét hướng |
| `direction` | expr | Vectơ chỉ phương |
| `directrix` | obj<Line> | Đường chuẩn |
| `distance` | real | Khoảng cách từ người đo |
| `divides` | list<obj<Point>> | Đoạn cần chia: {A, B} |
| `domain` | text | Tập hoặc khoảng đang xét: [0, 2pi] |
| `draws` | int | Số vật lấy ra |
| `eccentricity` | rat | Tâm sai |
| `edges` | list<text> | Các cạnh: {A-B: 2, B-C: 3} |
| `elements` | list<text> | Các phần tử |
| `entries` | text | Phần tử ma trận theo hàng |
| `eq` | list<text> | Phương trình, hoặc hệ phương trình |
| `event` | text | Biến cố cần tính |
| `evidence` | text | Điều đã quan sát được |
| `exact` | bool | Số đếm là của đúng vùng đó, không gồm phần giao |
| `exclude` | list<text> | Các giá trị phải loại |
| `exclusive` | bool | Các biến cố xung khắc |
| `expr` | expr | Biểu thức |
| `eye-height` | real | Độ cao mắt người đo |
| `families` | list<text> | Các họ nghiệm: {pi/6 + 2k*pi} |
| `favorable` | text | Số kết quả thuận lợi |
| `find-max-coeff` | bool | Tìm hệ số lớn nhất |
| `find-power` | int | Số mũ cần tìm hệ số |
| `first` | choice | Phân nhánh theo hàng hay theo cột trước |
| `first-term` | rat | Số hạng đầu |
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
| `insert` | int | Số số hạng xen giữa |
| `integer` | bool | Chỉ xét nghiệm nguyên |
| `integral-of` | expr | Hàm dưới dấu tích phân |
| `inverse-of` | obj<Function> | Hàm cần lấy hàm ngược |
| `items` | list<text> | Các loại vật và số lượng: {đỏ: 5, xanh: 3} |
| `k` | int | Số phần tử được chọn |
| `kind` | choice | Loại; danh sách riêng của từng đối tượng |
| `label` | text | Chữ ghi trên dấu |
| `labels` | list<text> | Nhãn của từng giá trị |
| `lambda` | rat | Tham số của phân phối Poisson |
| `left` | obj | Vế hoặc đối tượng bên trái |
| `line` | obj<Line> | Đường thẳng cần xét |
| `linear` | expr | Phép biến đổi a*x + b |
| `lower` | expr | Cận dưới |
| `lower-set` | text | Tập bị chứa |
| `markov-a` | rat | Ngưỡng của bất đẳng thức Markov |
| `matrix` | obj<Matrix> | Ma trận |
| `max-k` | int | Giá trị lớn nhất được liệt kê |
| `measure` | expr | Đại lượng cần tối ưu |
| `meet` | list<obj> | Hai đối tượng cần lấy giao |
| `method` | choice | Cách tính |
| `midperp-of` | list<obj<Point>> | Hai điểm cần lấy trung trực |
| `midpoint-of` | list<obj<Point>> | Hai đầu đoạn thẳng |
| `midpoints` | list<rat> | Giá trị đại diện của từng nhóm |
| `minterms` | list<int> | Các minterm |
| `multiple` | bool | Cho phép cạnh lặp |
| `n` | int | Số lần, số số hạng, số phần tử hoặc số đỉnh |
| `names` | list<text> | Tên đặt cho các phần |
| `normal` | expr | Vectơ pháp tuyến |
| `object` | obj | Đối tượng chịu phép biến hình |
| `objects` | list<obj> | Các đối tượng tham gia, theo thứ tự |
| `of` | obj<RV> | Biến ngẫu nhiên nguồn |
| `offset` | real | Khoảng cách từ dấu tới hình |
| `omega` | text | Số phần tử không gian mẫu |
| `on` | obj | Đối tượng chứa điểm |
| `onto` | obj | Đường hoặc mặt phẳng nhận chân vuông góc |
| `op` | choice | Phép toán; danh sách riêng của từng đối tượng |
| `order` | int | Cấp, bậc |
| `ordered` | bool | Có phân biệt thứ tự |
| `p` | rat | Xác suất thành công của mỗi phép thử |
| `pairs` | list<text> | Các cặp có quan hệ: {1-2, 2-3} |
| `parallel-to` | obj | Đối tượng cần song song |
| `param` | text | Tên tham số |
| `params` | list<text> | Các tham số và giá trị: {m: 2} |
| `payment` | rat | Khoản đóng hoặc trả mỗi kỳ |
| `period` | rat | Chu kỳ |
| `period-unit` | choice | Đơn vị của một kỳ |
| `periods` | int | Số kỳ |
| `perpendicular-to` | obj | Đối tượng cần vuông góc |
| `phase` | real | Pha ban đầu |
| `pieces` | list<text> | Các nhánh: {-x : x < 0, x^2 : x >= 0} |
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
| `preset` | choice | Đồ thị có sẵn |
| `principal` | rat | Vốn gốc |
| `probabilities` | list<text> | Các xác suất: {1: 1/4, 2: 3/4}, hoặc bảng theo hàng |
| `prufer` | list<int> | Mã Prüfer |
| `quadrant` | int | Góc phần tư |
| `quantifier` | choice | Lượng từ |
| `quantile-method` | choice | Cách tính tứ phân vị |
| `query` | text | Biến cố cần hỏi thêm |
| `r-expr` | expr | Biểu thức r theo góc |
| `radical-axis-of` | list<obj<Circle>> | Hai đường tròn cần lấy trục đẳng phương |
| `radius` | real | Bán kính |
| `random-on` | obj | Đối tượng chứa điểm ngẫu nhiên |
| `rate` | rat | Lãi suất mỗi kỳ |
| `ratio` | rat | Tỉ số; với cấp số nhân là công bội |
| `ratio-name` | choice | Tỉ số lượng giác nào |
| `reaction` | text | Phương trình hóa học |
| `recurrence` | expr | Hệ thức truy hồi |
| `region` | obj<Region> | Miền nghiệm |
| `relative` | bool | Số đã cho là tần số tương đối |
| `relative-freqs` | list<rat> | Tần số tương đối của từng nhóm |
| `relative-table` | list<text> | Bảng tần số tương đối: {5: 0.3, 6: 0.7} |
| `replace` | bool | Có hoàn lại |
| `right` | obj | Vế hoặc đối tượng bên phải |
| `root-label` | text | Nhãn gốc cây |
| `roots-of` | list<obj> | Các phương trình cần lấy nghiệm |
| `round-to` | rat | Làm tròn tiền tới |
| `row-labels` | list<text> | Nhãn các hàng |
| `rows` | int | Số hàng của bảng |
| `rule` | text | Tính chất đặc trưng: x^2 < 10 |
| `sample` | choice | Cách chọn điểm trong mỗi đoạn chia |
| `samples` | list<text> | Các số cần đặt vào sơ đồ |
| `scalar` | rat | Hệ số nhân |
| `second` | obj<Formula> | Dãy thứ hai |
| `sector` | bool | Lấy hình quạt thay vì cung |
| `seed` | int | Số khởi tạo ngẫu nhiên |
| `segments` | list<text> | Các đoạn: {A-B, C-D} |
| `semi-axes` | list<real> | Hai bán trục |
| `semi-major` | real | Nửa độ dài trục đi qua hai tiêu điểm |
| `sequence` | obj<Formula> | Dãy nguồn |
| `series` | obj<Series> | Dãy số liệu nguồn |
| `sets` | list<text> | Các tập: tên đã khai, hoặc viết ngay |
| `shift` | real | Độ dời của vị trí cân bằng |
| `shift-by` | int | Số chỉ số dời đi |
| `side` | choice | Phía: trong, ngoài, trái, phải |
| `sides` | map<real> | Các cạnh đã biết, gọi theo tên: {a: 3, b: 4} |
| `similarity-of` | list<obj<Circle>> | Hai đường tròn cần lấy tâm vị tự |
| `sizes` | list<int> | Cỡ của từng phần |
| `slope` | real | Hệ số góc |
| `sort` | choice | Thứ tự sắp xếp |
| `source` | text | Đỉnh xuất phát |
| `start` | rat | Giá trị bắt đầu: chỉ số đầu của dãy, hoặc mút đầu của nhóm thứ nhất |
| `start-position` | real | Góc ban đầu trên vòng quay |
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
| `trim` | rat | Tỉ lệ cắt ở mỗi đầu |
| `unit` | choice | Đơn vị góc |
| `universe` | text | Tập vũ trụ, hoặc số phần tử của nó |
| `upper` | expr | Cận trên |
| `upper-set` | text | Tập chứa |
| `value` | expr | Giá trị đã biết |
| `values` | list<rat> | Các giá trị |
| `var` | text | Tên biến |
| `vars` | list<text> | Tên các biến |
| `vector` | obj | Vectơ tịnh tiến: tên một Line, hoặc (3, 4) |
| `vertices` | list<text> | Các đỉnh |
| `weights` | list<rat> | Trọng số |
| `where` | text | Điều kiện chọn |
| `which` | choice | Đường, điểm, đường tròn đặc biệt nào |
| `width` | real | Độ rộng mỗi nhóm |
| `with` | list<obj> | Các đối tượng xét cùng |
| `withdraw` | rat | Khoản rút mỗi kỳ |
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
| `grid` | khung | Lưới: tắt, bật, hoặc bước lưới |
| `axes` | khung | Có vẽ trục hay không |
| `ticks` | khung | Bước chia vạch |
| `axis-labels` | khung | Tên hai trục |
| `title` | khung | Tiêu đề |
| `legend` | khung | Chú giải |
| `labels` | đối tượng | Nhãn: tắt, tự động, hoặc danh sách chữ |
| `show` | đối tượng | Các phần vẽ thêm; danh sách riêng của từng đối tượng |
| `highlight` | đối tượng | Các phần được làm nổi |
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
| `camera` | đối tượng | Góc nhìn không gian |
