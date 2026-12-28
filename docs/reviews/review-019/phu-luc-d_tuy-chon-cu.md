# Phụ lục D. Tùy chọn của lệnh cũ

Rút bằng máy từ mã cũ, chỉ so **tên**: tên còn thì chưa chắc còn đủ chức năng, tên không còn thì có khi chỉ đổi tên. Dùng để tra và quyết, không phải phán quyết. Tùy chọn quản lý (`id`, `into`…) và bí danh đã bỏ ra. Giá trị của tùy chọn (như 61 giá trị `type` của `\GeoSolve`) chưa liệt kê.

| Gói | Tính, cũ | Tính, nay | Vẽ, cũ | Vẽ, nay |
| :--- | :--- | :--- | :--- | :--- |
| fastfunc | 67 | 15 | 50 | 2 |
| fastgeo | 216 | 9 | 126 | 2 |
| fastgraph | 72 | 7 | 42 | 2 |
| fastlinalg | 24 | 17 | 34 | 8 |
| fastprob | 40 | 51 | 56 | 2 |
| fastseq | 54 | 15 | 24 | 2 |
| fastset | 42 | 8 | 16 | 2 |
| faststat | 56 | 10 | 29 | 2 |
| fasttrig | 48 | 7 | 34 | 2 |

## `fastfunc`

| Nhóm trong mã cũ | Loại | Tên còn trong gói mới | Tên không còn | Bạn quyết |
| :--- | :--- | :--- | :--- | :--- |
| `conic` | tính |  | `a`, `axis`, `b`, `center`, `name`, `p`, `type` |  |
| `function` | tính | `expr` | `domain`, `name`, `params`, `var` |  |
| `get` | tính | `func`, `order`, `param` | `adaptive`, `at`, `axis`, `closed`, `condition`, `count`, `direction`, `domain-crop`, `field`, `first`, `from`, `inner`, `lower`, `method`, `n`, `on`, `outer`, `radius`, `range`, `relation`, `rhs`, `samples`, `second`, `sections`, `shape`, `slope`, `step`, `steps`, `surface`, `through`, `to`, `upper`, `value`, `with`, `with-concavity`, `x-list`, `x0`, `y-clip`, `y0` |  |
| `newobj` | tính | `op` | `inner`, `name`, `of`, `outer` |  |
| `paramcond` | tính |  | `count`, `direction`, `on`, `relation`, `shape`, `value` |  |
| `pw` | tính | `expr`, `func` | `branches`, `cond`, `name` |  |
| `pw_branch` | tính | `expr` | `cond` |  |
| `shape` | tính |  | `knots`, `name`, `of`, `vertices`, `x0`, `y0` |  |
| `w2` | tính | `func` | `at`, `dir`, `f1`, `f2`, `range` |  |
| `wiii` | tính | `func`, `t-range` | `from`, `name`, `r`, `range`, `rhs`, `steps`, `theta-range`, `to`, `x`, `x0`, `y`, `y0` |  |
| `wiv` | tính | `eq`, `func` | `from`, `lower`, `name`, `range`, `to`, `upper` |  |
| `plot` | vẽ | `func`, `theme` | `asymptotes`, `curves`, `endpoints`, `funcs`, `implicit`, `inflections`, `labels`, `legend`, `parametric`, `points`, `polar`, `projections`, `range`, `region`, `riemann`, `samples`, `secondary`, `tangent-dot`, `tangents`, `title`, `y-clip`, `zeros` |  |
| `solid3d` | vẽ |  | `angle`, `azimuth`, `color`, `depth`, `elevation`, `scale` |  |
| `subplots` | vẽ |  | `cols` |  |
| `surface` | vẽ | `expr` | `color`, `grid`, `scale`, `xmax`, `xmin`, `ymax`, `ymin` |  |
| `tikz` | vẽ |  | `dot`, `extrema`, `format`, `inflections`, `xmax`, `xmin`, `ymax`, `ymin`, `zeros` |  |
| `tkz_sign` | vẽ |  | `row-label` |  |
| `viewport` | vẽ |  | `grid`, `height`, `ticks`, `width`, `x-mode`, `xlabel`, `xmax`, `xmin`, `xticks`, `y-clip`, `ylabel`, `ymax`, `ymin`, `ypad`, `yticks` |  |
| `chung` | tiện ích |  | `locale`, `on-error` |  |
| `exptbl` | tiện ích |  | `cols`, `headers` |  |
| `fmt` | tiện ích |  | `decimals`, `digits`, `locale` |  |
| `theme_def` | tiện ích |  | `asymptote`, `axes`, `axis`, `canvas`, `curve-primary`, `curve-secondary`, `fill`, `grid`, `label`, `point`, `primary`, `region`, `secondary`, `show-background` |  |

## `fastgeo`

| Nhóm trong mã cũ | Loại | Tên còn trong gói mới | Tên không còn | Bạn quyết |
| :--- | :--- | :--- | :--- | :--- |
| `arc` | tính | `center`, `points`, `radius` | `chord`, `circle`, `end-angle`, `inscribed-angle`, `r`, `side`, `start-angle` |  |
| `assert` | tính | `points` | `circle`, `circle1`, `circle2`, `circles`, `line`, `line1`, `line2`, `line3`, `lines`, `objects`, `point1`, `point2`, `point3`, `point4`, `tol`, `tolerance` |  |
| `bitangents` | tính |  | `circle1`, `circle2`, `circles`, `contacts-external`, `contacts-internal`, `external`, `inner`, `internal`, `line1`, `line2`, `outer`, `type` |  |
| `conic` | tính | `center` | `a`, `b`, `diff`, `directrix`, `e`, `equation`, `five-points`, `foci`, `focus`, `p`, `sum`, `theta`, `type` |  |
| `cons` | tính | `radius` | `across`, `between`, `contacts`, `foot`, `of`, `perpendicular-to`, `point`, `through`, `vertex` |  |
| `hypersphere` | tính | `center`, `points`, `radius` | `angle`, `center-on`, `center-pt`, `cevian-point`, `circle`, `circles`, `coeffs`, `concentric-to`, `contact`, `convention`, `diameter`, `in`, `lambda`, `line`, `lines`, `pass`, `point`, `power`, `r`, `ratio`, `solution`, `tangent-to`, `through`, `to`, `triangle`, `type`, `vertex`, `wrt` |  |
| `line` | tính | `center`, `points`, `radius` | `angle`, `angle-bisector`, `at`, `bisector`, `bisector-sign`, `branch`, `chord-length`, `chords`, `circle`, `circle1`, `circle2`, `circles`, `coeffs`, `contacts`, `dim`, `dir`, `endpoints`, `from`, `horizontal`, `in`, `intercept`, `intercepts`, `intersection-of`, `intersections`, `length`, `line`, `line1`, `line2`, `lines`, `midpoint`, `normal`, `of`, `onto`, `parallel-to`, `param`, `perp-bisector`, `perp-to`, `point`, `power`, `project`, `quad`, `radical-axis`, `ratio`, `slope`, `tangent-circle`, `through`, `to`, `touch-points`, `triangle`, `triangles`, `type`, `vertex`, `vertical`, `vertices`, `which`, `wrt` |  |
| `locus` | tính | `style` | `cycle`, `draw`, `from`, `point`, `step`, `steps`, `to`, `var`, `variable` |  |
| `metric/angle` | tính | `points` | `between`, `directed`, `line1`, `line2`, `lines`, `of`, `out`, `ray1`, `ray2`, `unit`, `vertex` |  |
| `metric/area` | tính | `points` | `of`, `out`, `vertices` |  |
| `metric/distance` | tính | `points` | `between`, `from`, `of`, `out`, `point1`, `point2`, `to` |  |
| `optimize` | tính |  | `from`, `max-iter`, `mode`, `step`, `steps`, `target`, `to`, `tol`, `tolerance`, `var`, `variable` |  |
| `plane` | tính |  | `at`, `bisector`, `bisector-sign`, `coeffs`, `dir1`, `dir2`, `intercepts`, `line`, `lines`, `normal`, `parallel-lines`, `parallel-to`, `perp-bisector`, `perp-to`, `point`, `radical-plane`, `special`, `tangent-to`, `through`, `xy`, `yz`, `zx` |  |
| `point` | tính | `center`, `coords`, `points`, `radius` | `across`, `angle`, `angle-range`, `arc`, `axis`, `barycentric`, `base`, `branch`, `circle`, `circles`, `conic`, `coord`, `cylindrical`, `dim`, `ellipse`, `exclude`, `from`, `in`, `line`, `lines`, `of`, `of-point`, `on`, `onto`, `other-than`, `param`, `point`, `polar`, `pos`, `power`, `quad`, `random-in`, `random-on`, `range`, `range-x`, `range-y`, `range-z`, `ratio`, `seed`, `segment`, `segment1`, `segment2`, `skew`, `sphere`, `spherical`, `to`, `triangle`, `trilinear`, `type`, `unit`, `vector`, `vertices`, `weights`, `which`, `wrt`, `x`, `y`, `z` |  |
| `pred` | tính |  | `tol` |  |
| `predinside` | tính |  | `strict`, `tol` |  |
| `sector` | tính | `center`, `points`, `radius` | `circle`, `end-angle`, `inner-radius`, `r`, `r-inner`, `start-angle`, `type` |  |
| `solve` | tính | `center`, `points`, `radius` | `across`, `angle`, `angle-range`, `between`, `branch`, `chord-length`, `chords`, `circle`, `circle1`, `circle2`, `circle3`, `circles`, `conic`, `contact`, `contacts`, `convention`, `count`, `domain`, `exclude`, `filter`, `from`, `in`, `intersections`, `length`, `line`, `line1`, `line2`, `lines`, `mid`, `midpoint`, `mode`, `of`, `on`, `onto`, `orthogonal-circle`, `other-than`, `out`, `param`, `plane`, `plane1`, `plane2`, `point`, `power`, `prefix`, `range`, `range-x`, `range-y`, `range-z`, `ratio`, `ref-point`, `result`, `seed`, `segment`, `segment1`, `segment2`, `signed`, `solution`, `sphere`, `tangent-length`, `to`, `tri`, `tri1`, `tri2`, `triangle`, `type`, `vertex`, `vertices`, `which`, `wrt` |  |
| `sweep` | tính |  | `from`, `step`, `steps`, `to`, `var` |  |
| `triangle` | tính | `center`, `points` | `all-derived`, `angle`, `centers`, `circle`, `circles`, `derived`, `level`, `lines`, `objects`, `of`, `point`, `ratio`, `type`, `vertices`, `wrt` |  |
| `triangle/centers` | tính |  | `brocard1`, `brocard2`, `centroid`, `circumcenter`, `excenter-a`, `excenter-b`, `excenter-c`, `fermat1`, `fermat2`, `feuerbach-a`, `feuerbach-b`, `feuerbach-c`, `gergonne`, `incenter`, `isodynamic1`, `isodynamic2`, `johnson`, `kosnita`, `mittenpunkt`, `musselman`, `nagel`, `ninepoint`, `orthocenter`, `schiffler`, `spieker`, `symmedian`, `taylor` |  |
| `xf` | tính |  | `circle`, `line`, `object`, `point`, `ratio` |  |
| `xfinv` | tính |  | `circle`, `line`, `object`, `point` |  |
| `arc` | vẽ |  | `label` |  |
| `autoclip` | vẽ | `style` | `draw`, `fit-height`, `fit-width`, `focus`, `label-margin`, `outlier-arrows`, `outlier-factor`, `outlier-style`, `padding`, `padding-x`, `padding-y` |  |
| `autolabel` | vẽ | `points`, `style` | `avoid`, `avoid-circles`, `avoid-lines`, `distance`, `distance-mode`, `labels`, `leader`, `leader-style`, `node-style` |  |
| `circle` | vẽ |  | `pattern`, `radius-label`, `show-center`, `show-radius` |  |
| `common` | vẽ |  | `accent`, `auxiliary`, `hidden`, `locus`, `primary`, `role`, `secondary` |  |
| `conic` | vẽ |  | `domain`, `samples`, `show-asymptotes`, `show-axes`, `show-directrix`, `show-foci` |  |
| `drawline` | vẽ | `style` | `extend`, `length`, `overshoot` |  |
| `figure` | vẽ | `theme` | `axes`, `baseline`, `canvas`, `canvas-padding`, `fit-height`, `fit-width`, `layers`, `projection`, `view` |  |
| `grid` | vẽ |  | `axes`, `axes-3d`, `grid`, `labels`, `origin-label`, `step`, `subgrid`, `x-label`, `x-step`, `x-ticks`, `y-label`, `y-step`, `z-label`, `z-step` |  |
| `label` | vẽ |  | `auto-avoid`, `avoid`, `distance`, `halo`, `labels`, `leader`, `mode`, `pos`, `text` |  |
| `legend` | vẽ |  | `align`, `decimals`, `format`, `header`, `label-obj`, `label-type`, `label-val`, `label-value`, `lang`, `precision` |  |
| `line` | vẽ |  | `label`, `label-pos`, `length` |  |
| `locus` | vẽ |  | `cycle`, `from`, `jump-threshold`, `point`, `show-direction`, `smooth`, `steps`, `to`, `var` |  |
| `mark-angle` | vẽ | `radius` | `arcs`, `directed`, `eccentricity`, `fill`, `gap`, `label`, `label-style`, `reflex`, `ticks` |  |
| `mark-equal` | vẽ |  | `gap`, `mark`, `size`, `ticks`, `tilt` |  |
| `mark-length` | vẽ | `style` | `label`, `offset`, `side`, `sloped` |  |
| `mark-parallel` | vẽ |  | `arrows`, `gap`, `pos`, `size` |  |
| `mark-right` | vẽ |  | `fill`, `mark`, `size` |  |
| `markangle` | vẽ | `radius`, `style` | `arcs`, `eccentricity`, `gap`, `label`, `label-style` |  |
| `markequalsegments` | vẽ | `style` | `gap`, `size`, `ticks` |  |
| `markrightangle` | vẽ | `style` | `fill`, `size` |  |
| `plane` | vẽ | `center` | `fill`, `fill-opacity`, `label`, `label-corner`, `size`, `through` |  |
| `point` | vẽ |  | `label`, `labels`, `shape`, `size` |  |
| `polygon` | vẽ |  | `pattern`, `show-vertices` |  |
| `ray` | vẽ |  | `label`, `label-pos`, `length` |  |
| `sector` | vẽ |  | `fill`, `fill-opacity`, `pattern` |  |
| `segment` | vẽ |  | `extend`, `extend-end`, `extend-start`, `label`, `label-pos`, `sloped` |  |
| `solid` | vẽ | `center`, `radius` | `apex`, `faces`, `fill-faces`, `highlight-face`, `shape`, `show-axis`, `top` |  |
| `sphere` | vẽ |  | `cut-by`, `equator`, `radius-label`, `shade`, `show-center`, `show-radius`, `tilt` |  |
| `tikz` | vẽ |  | `angle`, `axes`, `distance`, `foreshorten`, `projection`, `scale`, `target`, `view` |  |
| `vector` | vẽ |  | `label`, `label-pos` |  |
| `viewport` | vẽ |  | `aspect`, `draw`, `fit-height`, `fit-width`, `label-margin`, `outlier-arrows`, `outlier-factor`, `outlier-style`, `padding`, `padding-x`, `padding-y` |  |
| `print` | trình bày |  | `decimals`, `field`, `format`, `precision` |  |
| `get` | tiện ích |  | `decimals`, `field`, `format`, `precision` |  |
| `setup` | tiện ích |  | `assert-legacy`, `compat`, `legacy-zero`, `locale`, `on-error`, `overwrite`, `preamble-commands`, `prefix`, `seed`, `snap-zero`, `surd-search`, `themes`, `tol`, `triangle-objects` |  |
| `theme` | tiện ích |  | `inherits` |  |

## `fastgraph`

| Nhóm trong mã cũ | Loại | Tên còn trong gói mới | Tên không còn | Bạn quyết |
| :--- | :--- | :--- | :--- | :--- |
| `algebra` | tính |  | `check-friendship`, `count-triangles`, `incidence`, `laplacian`, `power`, `spectrum` |  |
| `analyze` | tính |  | `degree-sequence`, `fields` |  |
| `coloring` | tính |  | `algorithm`, `max-colors`, `mode`, `ramsey-target`, `search-limit`, `trace` |  |
| `convex-hull` | tính | `points` | `algorithm`, `calipers`, `jung`, `lune`, `reuleaux`, `trace` |  |
| `dijkstra` | tính |  | `end`, `start`, `trace` |  |
| `euler` | tính |  | `algorithm`, `chinese-postman`, `odd-limit`, `start`, `trace` |  |
| `extremal` | tính |  | `clique`, `forbidden`, `max-cut`, `search-limit` |  |
| `farey` | tính |  | `frobenius`, `order`, `stern-brocot-depth` |  |
| `flow` | tính | `source` | `mode`, `sink`, `trace` |  |
| `floydwarshall` | tính |  | `trace` |  |
| `from-points` | tính | `points` | `labels`, `mode`, `threshold`, `tol` |  |
| `grid-tile` | tính |  | `cols`, `holes`, `invariant`, `rows`, `solve`, `tile` |  |
| `hamilton` | tính |  | `check-criteria`, `optimize`, `search-limit`, `start`, `trace`, `type`, `vertex-limit` |  |
| `lattice-polygon` | tính | `vertices` | `ehrhart`, `list-points`, `minkowski-check` |  |
| `matching` | tính |  | `left`, `right`, `trace`, `verify-hall`, `vertex-cover` |  |
| `mst` | tính |  | `algorithm`, `forest`, `mode`, `start`, `trace` |  |
| `new` | tính | `directed`, `edges`, `vertices` | `adj-matrix`, `labels`, `layout`, `multigraph`, `preset`, `radius`, `seed`, `spacing`, `weight-matrix` |  |
| `prufer` | tính |  | `code`, `label-prefix`, `trace` |  |
| `tournament` | tính |  | `count-triples`, `find-kings`, `redei-path`, `score-sequence` |  |
| `transform` | tính | `edges`, `vertices` | `op` |  |
| `traverse` | tính |  | `method`, `scope`, `start`, `trace` |  |
| `tikz-draw` | vẽ | `source`, `theme` | `bend-all`, `bg`, `bridge-style`, `canvas-style`, `coloring`, `context`, `edge-bend`, `edge-style`, `highlight`, `highlight-style`, `number-euler-edges`, `overlay-from`, `scale`, `show-bridges`, `show-degrees`, `show-weights`, `step`, `target`, `vertex-size`, `vertex-style`, `weight-fmt`, `weight-style`, `width` |  |
| `tikz-edges` | vẽ | `theme` | `bend-all`, `bridge-style`, `edge-bend`, `edge-style`, `scale`, `show-bridges`, `show-weights`, `vertex-size`, `weight-fmt`, `weight-style`, `width` |  |
| `tikz-grid` | vẽ | `theme` | `bg`, `canvas-style`, `cell-size`, `coloring`, `context`, `farey-style`, `show-axes`, `show-pick-points`, `show-tiling` |  |
| `tikz-highlight` | vẽ | `source`, `theme` | `bend-all`, `edge-bend`, `highlight`, `highlight-style`, `number-euler-edges`, `overlay-from`, `redraw-weights`, `scale`, `step`, `target`, `vertex-size`, `weight-style`, `width` |  |
| `tikz-hull` | vẽ | `theme` | `canvas-style`, `context`, `edge-style`, `highlight-style`, `scale`, `show-calipers`, `show-diameter`, `show-jung`, `show-lune`, `show-reuleaux`, `vertex-size`, `vertex-style`, `width` |  |
| `tikz-step` | vẽ | `theme` | `canvas-style`, `context`, `edge-bend`, `edge-style`, `highlight-style`, `overlay-from`, `scale`, `show-labels`, `show-weights`, `step`, `trace`, `vertex-size`, `vertex-style`, `weight-style`, `width` |  |
| `tikz-tree` | vẽ | `theme` | `canvas-style`, `context`, `edge-style`, `level-sep`, `orientation`, `root`, `sibling-sep`, `vertex-size`, `vertex-style` |  |
| `tikz-vertices` | vẽ | `theme` | `coloring`, `scale`, `show-degrees`, `vertex-size`, `vertex-style`, `width` |  |
| `print` | trình bày |  | `fmt` |  |
| `table-degrees` | trình bày | `style` | `handshake`, `highlight-odd`, `orientation` |  |
| `table-euler` | trình bày |  | `show-postman`, `show-walk` |  |
| `table-matrix` | trình bày |  | `delimiters`, `inf-symbol`, `labels`, `type` |  |
| `table-proof` | trình bày | `style` | `lang`, `show-formula` |  |
| `table-trace` | trình bày | `style` | `detail`, `from`, `highlight-fixed`, `page-breaks`, `to` |  |
| `setup` | tiện ích |  | `locale`, `on-error`, `seed`, `strict` |  |
| `tikz-define-style` | tiện ích |  | `bg`, `bridge-style`, `canvas-style`, `edge-style`, `highlight-style`, `preset`, `vertex-style`, `weight-style` |  |
| `tikz-export` | tiện ích |  | `prefix`, `scale`, `width` |  |
| `tikz-set` | tiện ích | `theme` | `bg`, `bridge-style`, `canvas-style`, `edge-style`, `highlight-style`, `vertex-style`, `weight-style` |  |

## `fastlinalg`

| Nhóm trong mã cũ | Loại | Tên còn trong gói mới | Tên không còn | Bạn quyết |
| :--- | :--- | :--- | :--- | :--- |
| `ineq_system` | tính | `ineq`, `vars`, `window` | `explain`, `vertex-labels` |  |
| `matrix` | tính | `entries`, `op`, `power`, `scalar` | `a`, `b`, `cols`, `rows` |  |
| `objective` | tính | `expr`, `vars` |  |  |
| `opt` | tính | `domain`, `goal`, `region` | `obj`, `show-table` |  |
| `system` | tính | `eq`, `method`, `param`, `vars` | `show-keys`, `show-steps` |  |
| `draw` | vẽ | `points`, `show-projections`, `step`, `values`, `window` | `align`, `aspect-ratio`, `auto-origin`, `auto-verify`, `axes`, `boundary-mode`, `canvas-style`, `exclude-mode`, `export-coords`, `filter`, `gradient-mode`, `grid`, `hatch-colors`, `highlight-optimal`, `label-values`, `level-mode`, `levels`, `line-labels`, `mode`, `optimize-obj`, `prefix`, `show-gradient`, `show-intercepts`, `show-pivot`, `show-vertices`, `stagger-ticks`, `tick-step`, `vertex-labels`, `window-padding` |  |
| `setup` | tiện ích |  | `locale`, `on-error`, `strict` |  |

## `fastprob`

| Nhóm trong mã cũ | Loại | Tên còn trong gói mới | Tên không còn | Bạn quyết |
| :--- | :--- | :--- | :--- | :--- |
| `comb` | tính | `complement`, `favorable`, `k`, `n`, `omega`, `op`, `parts` | `sep` |  |
| `contingency` | tính | `col-labels`, `counts`, `order`, `probs`, `row-labels` |  |  |
| `distributions` | tính | `draw`, `lambda`, `max-k`, `n`, `p`, `pop`, `success` | `precision` |  |
| `events` | tính | `count`, `expr`, `given`, `independent`, `mutually-exclusive` | `labels` |  |
| `incexc` | tính | `sets`, `universe` |  |  |
| `newton` | tính | `expr`, `find-max-coeff`, `find-power`, `order`, `var` |  |  |
| `rv` | tính | `dist`, `var` |  |  |
| `tree` | tính | `branches`, `event`, `evidence`, `hypothesis`, `root-label` | `labels` |  |
| `urn` | tính | `draw`, `event`, `items`, `ordered`, `replace` |  |  |
| `draw` | vẽ | `event`, `rows`, `theme` | `background`, `bar-width`, `branch-layout`, `cell-content`, `cell-size`, `context`, `export-coords`, `height`, `highlight`, `highlight-hockey`, `highlight-row`, `host-surface`, `layout`, `level-sep`, `max-width`, `mode`, `orientation`, `overlay-from`, `plot`, `prefix`, `preset`, `prob-fmt`, `shade`, `show-count`, `show-guides`, `show-joint`, `show-jumps`, `show-markers`, `show-mean`, `show-probs`, `show-sd-band`, `show-universe`, `show-values`, `sibling-sep`, `step`, `strict`, `surface`, `tick-step`, `value-labels`, `width`, `x`, `x-label`, `y`, `y-label` |  |
| `view` | vẽ | `style` | `fmt`, `highlight`, `layout`, `mode`, `orientation`, `show-cdf`, `show-formula`, `show-general-term`, `show-levels`, `show-moments`, `show-total-step`, `show-totals` |  |
| `access` | tiện ích |  | `decimal-mark`, `decimals`, `fmt` |  |
| `setup` | tiện ích |  | `locale`, `on-error`, `strict` |  |

## `fastseq`

| Nhóm trong mã cũ | Loại | Tên còn trong gói mới | Tên không còn | Bạn quyết |
| :--- | :--- | :--- | :--- | :--- |
| `ap` | tính |  | `between`, `d`, `given`, `insert`, `name`, `u1` |  |
| `check` | tính | `terms` | `param`, `type` |  |
| `diff` | tính | `terms` | `count`, `max-order`, `of`, `start-index` |  |
| `fin-annuity` | tính | `periods`, `principal`, `rate` | `currency`, `months`, `rate-unit`, `round-to`, `timing`, `withdraw` |  |
| `fin-compare` | tính |  | `first`, `labels`, `second` |  |
| `fin-compound` | tính | `periods`, `principal`, `rate`, `target` | `compounding`, `currency`, `inflation`, `months`, `rate-unit`, `round-to`, `years` |  |
| `fin-loan` | tính | `payment`, `periods`, `principal`, `rate` | `currency`, `method`, `months`, `rate-unit`, `round-to` |  |
| `fin-savings` | tính | `periods`, `rate`, `target` | `currency`, `deposit`, `inflation`, `initial`, `months`, `rate-unit`, `round-to`, `timing` |  |
| `fin-simple` | tính | `periods`, `principal`, `rate`, `target` | `currency`, `months`, `rate-unit`, `round-to`, `years` |  |
| `find-index` | tính |  | `cond`, `max-n` |  |
| `formula` | tính | `expr` | `name`, `start-index`, `var` |  |
| `gp` | tính |  | `between`, `given`, `insert`, `name`, `q`, `sign`, `u1` |  |
| `induction` | tính | `expr` | `base`, `divisor`, `k-symbol`, `lhs`, `rel`, `rhs`, `type`, `var`, `verify-up-to` |  |
| `limit` | tính | `expr` | `epsilon`, `method`, `var` |  |
| `recurrence` | tính | `expr`, `init` | `closed-form`, `name` |  |
| `repeat-decimal` | tính |  | `value` |  |
| `sum` | tính | `expr` | `closed-form`, `from`, `of`, `to`, `var` |  |
| `transform` | tính | `expr` | `first`, `op`, `second`, `shift-by` |  |
| `tikz-breakdown` | vẽ | `theme` | `bg`, `height`, `show-balance-line`, `unit-scale`, `width` |  |
| `tikz-cashflow` | vẽ | `theme` | `bg`, `max-periods`, `unit-label`, `unit-scale`, `width` |  |
| `tikz-cobweb` | vẽ | `theme` | `bg`, `range`, `show-arrows`, `show-fixed-point`, `steps`, `width` |  |
| `tikz-compare` | vẽ | `theme` | `bg`, `height`, `metric`, `width` |  |
| `tikz-geom` | vẽ | `theme` | `bg`, `mode`, `show-labels`, `steps`, `width` |  |
| `tikz-partial-sums` | vẽ | `theme` | `bg`, `count`, `height`, `show-infinite-line`, `show-values`, `width` |  |
| `tikz-plot` | vẽ | `theme` | `bg`, `connect-dots`, `count`, `from`, `height`, `limit`, `show-epsilon-band`, `show-limit-line`, `step`, `width` |  |
| `explain-limit` | trình bày | `style` | `show-epsilon`, `show-monotone` |  |
| `explain-plan` | trình bày | `style` | `show-formula`, `show-inflation` |  |
| `explain-progression` | trình bày | `style` | `show-system` |  |
| `print` | trình bày |  | `decimal-mark`, `decimals`, `fmt`, `unit-scale` |  |
| `print-induction` | trình bày | `style` |  |  |
| `print-schedule` | trình bày |  | `page-breaks`, `rows`, `show-totals`, `unit-scale` |  |
| `print-terms-table` | trình bày |  | `fmt`, `from`, `orientation`, `show-sum`, `to` |  |
| `setup` | tiện ích |  | `backend`, `locale`, `on-error` |  |
| `tikz-export` | tiện ích |  | `count`, `height`, `prefix`, `width` |  |
| `tikz-set` | tiện ích | `theme` | `bar-style`, `bg`, `dark-theme`, `height`, `limit-style`, `line-width`, `point-size`, `point-style`, `preset`, `sketch`, `width` |  |

## `fastset`

| Nhóm trong mã cũ | Loại | Tên còn trong gói mới | Tên không còn | Bạn quyết |
| :--- | :--- | :--- | :--- | :--- |
| `between` | tính |  | `lower`, `size`, `strict-lower`, `strict-upper`, `upper` |  |
| `cartesian` | tính |  | `first`, `relation`, `second` |  |
| `eval` | tính | `expr`, `universe` | `label` |  |
| `finite` | tính |  | `elements`, `label`, `rule`, `sort` |  |
| `fromineq` | tính | `expr` | `domain`, `label`, `var` |  |
| `logiccond` | tính |  | `domain`, `label`, `p`, `q`, `var` |  |
| `logicequiv` | tính | `vars` | `conclusion`, `label`, `lhs`, `mode`, `premises`, `rhs` |  |
| `logicexpr` | tính | `expr`, `vars` | `label`, `normal-forms` |  |
| `logickarnaugh` | tính | `expr`, `minterms`, `vars` | `label` |  |
| `logicquant` | tính |  | `domain`, `label`, `pred`, `quant`, `var` |  |
| `logictransform` | tính | `expr`, `op`, `vars` | `label` |  |
| `paramcond` | tính |  | `cond`, `domain-m` |  |
| `paraminterval` | tính | `expr`, `param` | `require-nonempty` |  |
| `powerset` | tính |  | `exclude`, `include`, `of`, `proper-only`, `size` |  |
| `real` | tính | `expr` | `label`, `sep` |  |
| `relation` | tính |  | `first`, `second`, `type` |  |
| `venn` | tính | `sets`, `universe` |  |  |
| `venn_count` | tính | `sets`, `universe` | `counts`, `labels`, `mode` |  |
| `tikzcart` | vẽ | `theme` | `bg`, `step` |  |
| `tikzcompare` | vẽ | `theme` | `bg`, `bracket-style`, `row-gap`, `step`, `width` |  |
| `tikzhasse` | vẽ | `theme` | `bg`, `xgap`, `ygap` |  |
| `tikzhier` | vẽ | `theme` | `bg`, `samples`, `width` |  |
| `tikzkmap` | vẽ | `theme` | `bg`, `cell` |  |
| `tikznumline` | vẽ | `theme` | `bg`, `bracket-style`, `scale-mode`, `show-discard`, `stagger-labels`, `width` |  |
| `tikzvenn` | vẽ | `theme` | `bg`, `radius`, `shade`, `show-counts` |  |
| `print` | trình bày |  | `fmt`, `sep` |  |
| `printbetween` | trình bày |  | `max-items` |  |
| `printelems` | trình bày |  | `sep` |  |
| `printtruthtable` | trình bày |  | `labels` |  |
| `setup` | tiện ích |  | `backend`, `locale`, `on-error` |  |
| `tikzexport` | tiện ích |  | `prefix`, `width` |  |
| `tikztheme` | tiện ích |  | `accent`, `bg`, `dark-theme`, `parent`, `primary`, `secondary`, `text` |  |

## `faststat`

| Nhóm trong mã cũ | Loại | Tên còn trong gói mới | Tên không còn | Bạn quyết |
| :--- | :--- | :--- | :--- | :--- |
| `create_discrete` | tính | `data`, `n`, `weights` | `a`, `b`, `items`, `labels`, `rel-weights`, `sort`, `step`, `values` |  |
| `create_grouped` | tính | `bins`, `data`, `n`, `weights` | `bounds`, `close-last`, `intervals`, `midpoints`, `q`, `rel-weights`, `right-closed`, `rule`, `start`, `width` |  |
| `create_probmult` | tính | `data`, `n` | `K`, `N`, `a`, `b`, `cols`, `labels`, `max-trials`, `overflow-mode`, `p`, `probs`, `rows`, `series`, `step`, `values`, `x`, `y` |  |
| `transform` | tính |  | `a`, `alpha`, `at`, `axis`, `b`, `by`, `decimals`, `dim`, `end`, `expr`, `id1`, `id2`, `ids`, `items`, `k`, `max`, `method`, `min`, `mode`, `normalize`, `precision`, `series`, `spec`, `start`, `target`, `threshold`, `where`, `x-id`, `y-id` |  |
| `axis` | vẽ |  | `grid`, `height`, `title`, `width`, `xlabel`, `xmax`, `xmin`, `xticks`, `ylabel`, `ymax`, `ymin`, `ypad`, `yticks` |  |
| `chart` | vẽ | `theme` | `donut`, `label-mode`, `legend`, `polygon`, `radius`, `regression`, `round`, `show-eq`, `show-jumps`, `show-points`, `show-quartiles`, `show-values`, `start-angle`, `y` |  |
| `map` | vẽ |  | `round`, `start`, `xmax`, `xmin`, `y` |  |
| `map` | vẽ |  | `round` |  |
| `copy_meta` | tiện ích |  | `keys`, `target-id` |  |
| `debug_dump` | tiện ích |  | `mode` |  |
| `delete_many` | tiện ích |  | `ids` |  |
| `get` | tiện ích |  | `round` |  |
| `init_empty` | tiện ích |  | `type` |  |
| `meta` | tiện ích |  | `author`, `grade-level`, `notes`, `quantile-method`, `round`, `source`, `subtitle`, `title`, `tolerance`, `unit`, `var-mode`, `x-label`, `x-unit`, `y-label`, `y-unit` |  |
| `purge_prefix` | tiện ích |  | `prefix` |  |
| `remove_meta` | tiện ích |  | `keys` |  |
| `rename` | tiện ích |  | `force`, `old-id` |  |
| `reset_all` | tiện ích |  | `mode` |  |
| `setup` | tiện ích |  | `locale`, `on-error` |  |
| `theme_def` | tiện ích |  | `axis`, `bar-style`, `canvas`, `canvas-bg`, `grid`, `line-style`, `palette`, `shadow` |  |
| `validate` | tiện ích |  | `mode` |  |

## `fasttrig`

| Nhóm trong mã cũ | Loại | Tên còn trong gói mới | Tên không còn | Bạn quyết |
| :--- | :--- | :--- | :--- | :--- |
| `angle` | tính | `angle`, `unit` | `principal-range` |  |
| `convert` | tính | `angle` | `to` |  |
| `equation` | tính | `expr`, `unit` | `auto-domain`, `k-symbol`, `var` |  |
| `exclude-roots` | tính |  | `exclude`, `prefer-pm` |  |
| `extrema` | tính | `expr` | `domain`, `var` |  |
| `filter-domain` | tính |  | `interval` |  |
| `from-value` | tính |  | `eval`, `given`, `quadrant`, `range`, `var` |  |
| `identity` | tính | `expr` | `op`, `target` |  |
| `inequality` | tính | `expr`, `unit` | `k-symbol`, `var` |  |
| `model` | tính |  | `amplitude`, `angle1`, `angle2`, `base-dist`, `center-height`, `eye-height`, `period`, `phase`, `radius`, `shift`, `start-pos`, `target-height`, `target-val`, `type` |  |
| `param-eq` | tính | `expr` | `cond`, `interval`, `param` |  |
| `reduce` | tính | `expr` | `var` |  |
| `rootset` | tính |  | `families`, `k-symbol`, `prefer-pm`, `source`, `var` |  |
| `triangle` | tính |  | `A`, `B`, `C`, `a`, `b`, `branch`, `c`, `right-at`, `vertices` |  |
| `verify` | tính |  | `context`, `lhs`, `rhs`, `var` |  |
| `wave` | tính | `expr` | `var` |  |
| `tikz-axis-line` | vẽ | `theme` | `context`, `func`, `radius`, `value` |  |
| `tikz-base-circle` | vẽ | `theme` | `axes`, `axis-labels`, `context`, `quadrants`, `radius`, `show-special-ticks`, `tangent-axes` |  |
| `tikz-directed-arc` | vẽ | `theme` | `context`, `end`, `label`, `radius`, `spiral`, `start` |  |
| `tikz-draw-model` | vẽ | `theme` | `context`, `show-annotations`, `show-target`, `width` |  |
| `tikz-draw-triangle` | vẽ | `theme` | `context`, `show-altitude`, `show-angles`, `show-circumcircle`, `show-sides`, `width` |  |
| `tikz-draw-wave` | vẽ | `theme` | `context`, `height`, `intersect`, `range`, `shade-ineq`, `show-asymptotes`, `show-roots`, `width`, `x-tick` |  |
| `tikz-plot-points` | vẽ | `theme` | `connect-polygon`, `context`, `label-angles`, `radius`, `show-excluded`, `show-projections` |  |
| `tikz-unit-circle` | vẽ | `theme` | `axes`, `axis-labels`, `connect-polygon`, `context`, `label-angles`, `quadrants`, `radius`, `show-arc`, `show-excluded`, `show-projections`, `show-special-ticks`, `step`, `tangent-axes` |  |
| `explain-angle` | trình bày | `style` |  |  |
| `explain-eq` | trình bày | `style` | `domain`, `show-excluded` |  |
| `explain-extrema` | trình bày | `style` |  |  |
| `print` | trình bày |  | `decimal-mark`, `decimals`, `fmt` |  |
| `print-domain-roots` | trình bày |  | `sep`, `show-k-ineq`, `show-sum` |  |
| `print-solutions` | trình bày | `style` | `k-symbol` |  |
| `sign-table` | trình bày |  | `range`, `show-asymptotes`, `show-extrema` |  |
| `triangle-report` | trình bày |  | `fmt`, `show-steps`, `show-table` |  |
| `value-table` | trình bày | `angles` | `funcs`, `show-deg`, `show-rad` |  |
| `setup` | tiện ích |  | `backend`, `locale`, `on-error` |  |
| `tikz-define-style` | tiện ích |  | `accept-color`, `arc-color`, `axis-color`, `bg`, `circle-color`, `dark-theme`, `exclude-color`, `label-color`, `preset`, `radius`, `wave-color` |  |
| `tikz-export-coords` | tiện ích |  | `prefix`, `radius`, `width` |  |
| `tikz-set` | tiện ích | `theme` | `bg`, `dark-theme`, `radius` |  |
