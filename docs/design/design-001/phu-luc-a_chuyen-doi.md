# Phụ lục A. Lệnh cũ và cách viết mới

Sinh từ `cach-viet-moi.txt` bằng `kiem.py`. Trong ngoặc là các khóa cần viết; `id` và giá trị lược đi cho gọn. *Hiện nay* lấy từ review-019. Cột *Bạn quyết* để trống: ghi `bỏ` nếu không cần.

| Gói | Lệnh cũ có cách viết mới | Không khôi phục riêng |
| :--- | :--- | :--- |
| `fastgeo` | 124 | 14 |
| `fastfunc` | 66 | 5 |
| `fastgraph` | 32 | 0 |
| `fastlinalg` | 15 | 0 |
| `fastprob` | 25 | 0 |
| `fastseq` | 25 | 0 |
| `fastset` | 26 | 0 |
| `faststat` | 132 | 43 |
| `fasttrig` | 26 | 0 |
| Cộng | 471 | 62 |

## `fastgeo`

| Lệnh cũ | Hiện nay | Cách viết mới | Bạn quyết |
| :--- | :--- | :--- | :--- |
| `\GeoAngle` | một phần | `\GeoSolveMeasure{kind=angle, objects, directed}` |  |
| `\GeoAngleBisector` | mất | `\GeoSolveLine{bisects}`, ba điểm với đỉnh ở giữa; mặc định là phân giác trong |  |
| `\GeoAngleBisectorEx` | mất | `\GeoSolveLine{bisects, side=external}` |  |
| `\GeoArc` | mất | `\GeoSolveArc{circle, from-angle, to-angle}` |  |
| `\GeoAssertBetween` | mất | `\GeoSolveRelation{kind=between, objects, assert}` |  |
| `\GeoAssertBisector` | mất | `\GeoSolveRelation{kind=bisector, objects, assert}` |  |
| `\GeoAssertCollinear` | mất | `\GeoSolveRelation{kind=collinear, objects, assert}` |  |
| `\GeoAssertConcurrent` | mất | `\GeoSolveRelation{kind=concurrent, objects, assert}` |  |
| `\GeoAssertConcyclic` | mất | `\GeoSolveRelation{kind=concyclic, objects, assert}` |  |
| `\GeoAssertEqualDistances` | mất | `\GeoSolveRelation{kind=equal-distances, objects, assert}` |  |
| `\GeoAssertEqualPower` | mất | `\GeoSolveRelation{kind=equal-power, objects, assert}` |  |
| `\GeoAssertInside` | mất | `\GeoSolveRelation{kind=inside, objects, assert}` |  |
| `\GeoAssertMidpoint` | mất | `\GeoSolveRelation{kind=midpoint, objects, assert}` |  |
| `\GeoAssertOrthogonal` | mất | `\GeoSolveRelation{kind=perpendicular, objects, assert}` |  |
| `\GeoAssertParallel` | mất | `\GeoSolveRelation{kind=parallel, objects, assert}` |  |
| `\GeoAssertPower` | mất | `\GeoSolveRelation{kind=has-power, objects, value, assert}` |  |
| `\GeoAssertSupplementary` | mất | `\GeoSolveRelation{kind=supplementary, objects, assert}` |  |
| `\GeoAssertTangent` | mất | `\GeoSolveRelation{kind=tangent, objects, assert}` |  |
| `\GeoAutoClip` | mất | mặc định của TCFigure: tự tính khung và cắt; chọn đối tượng quyết định khung bằng khóa `focus`, lề bằng `padding` |  |
| `\GeoAutoLabel` | mất | khóa labels của lệnh Draw; mặc định tự tránh nét vẽ |  |
| `\GeoBitangents` | mất | `\GeoSolveLine{tangent-to, side=external, index}` |  |
| `\GeoCircle` | một phần | `\GeoDefineCircle{center, radius}`, và mọi kiểu nhập khác của Circle |  |
| `\GeoCircumcenterFromPoints` | đủ | trường Triangle.circumcenter |  |
| `\GeoConic` | một phần | `\GeoSolveConic{eq}` hoặc `\GeoSolveConic{points}` |  |
| `\GeoDesarguesAxis` | mất | `\GeoSolveTheorem{kind=desargues, objects}` |  |
| `\GeoDistance` | một phần | `\GeoSolveMeasure{kind=distance, objects}` |  |
| `\GeoDistanceVal` | một phần | `\GeoSolveMeasure{kind=distance, objects}` |  |
| `\GeoDivideSegment` | mất | `\GeoSolvePoint{divides, ratio}` |  |
| `\GeoDraw` | mất | `\begin{TCFigure}` chứa các lệnh Draw |  |
| `\GeoDrawArc` | mất | `\GeoDrawArc{fill, labels}` |  |
| `\GeoDrawCircle` | một phần | `\GeoDrawCircle{show, fill}` |  |
| `\GeoDrawConic` | một phần | `\GeoDrawConic{show}` |  |
| `\GeoDrawLabel` | mất | `\GeoDrawMark{kind=label, at, label}` |  |
| `\GeoDrawLine` | một phần | `\GeoDrawLine{extent=line}` |  |
| `\GeoDrawLocus` | mất | `\GeoDrawLocus{point, var, domain}` |  |
| `\GeoDrawPlane` | mất | `\GeoDrawPlane{fill, labels}` |  |
| `\GeoDrawPoint` | một phần | `\GeoDrawPoint{labels}` |  |
| `\GeoDrawPolygon` | một phần | `\GeoDrawPolygon{fill, labels}` |  |
| `\GeoDrawRay` | mất | `\GeoDrawLine{extent=ray}` |  |
| `\GeoDrawSector` | mất | `\GeoDrawArc{fill, labels}` |  |
| `\GeoDrawSegment` | mất | `\GeoDrawLine{extent=segment}` |  |
| `\GeoDrawSolid` | mất | `\GeoDrawSolid{show, highlight}` |  |
| `\GeoDrawSphere` | một phần | `\GeoDrawSphere{show}` |  |
| `\GeoDrawVector` | mất | `\GeoDrawLine{extent=vector}` |  |
| `\GeoDrozFarnyLine` | mất | `\GeoSolveLine{triangle, which=droz-farny, at}` |  |
| `\GeoEllipse` | một phần | `\GeoSolveConic{kind=ellipse, semi-axes, center, angle}` |  |
| `\GeoExMixtilinearCircle` | mất | `\GeoSolveCircle{triangle, which=ex-mixtilinear-a}` |  |
| `\GeoExportCoords` | mất | `\GeoExport{format=tikz}` |  |
| `\GeoGergonnePoint` | mất | trường Triangle.gergonne |  |
| `\GeoGlideReflection` | mất | `\GeoSolveTransform{kind=glide-reflection, object, axis, vector}` |  |
| `\GeoGrid` | một phần | `\begin{TCFigure}[grid, axes, ticks]` |  |
| `\GeoHaggeCircle` | mất | `\GeoSolveCircle{triangle, which=hagge, at}` |  |
| `\GeoHarmonicConjugate` | mất | `\GeoSolvePoint{harmonic-of}` |  |
| `\GeoHarmonicPoint` | mất | `\GeoSolvePoint{harmonic-of}` |  |
| `\GeoHomotheticCenter` | mất | `\GeoSolvePoint{similarity-of, side}` |  |
| `\GeoHomothety` | một phần | `\GeoSolveTransform{kind=homothety, object, center, ratio}` |  |
| `\GeoHomothetyCenter` | mất | `\GeoSolvePoint{similarity-of, side}` |  |
| `\GeoHyperbola` | mất | `\GeoSolveConic{kind=hyperbola, semi-axes, center, angle}` |  |
| `\GeoIfCollinear` | mất | `\GeoSolveRelation{kind=collinear, objects}`, rồi `\TCIf` với trường Relation.holds |  |
| `\GeoIfConcurrent` | mất | `\GeoSolveRelation{kind=concurrent, objects}`, rồi `\TCIf` với trường Relation.holds |  |
| `\GeoIfConcyclic` | mất | `\GeoSolveRelation{kind=concyclic, objects}`, rồi `\TCIf` với trường Relation.holds |  |
| `\GeoIfInside` | mất | `\GeoSolveRelation{kind=inside, objects, strict}`, rồi `\TCIf` với trường Relation.holds |  |
| `\GeoIfParallel` | mất | `\GeoSolveRelation{kind=parallel, objects}`, rồi `\TCIf` với trường Relation.holds |  |
| `\GeoIfPerpendicular` | mất | `\GeoSolveRelation{kind=perpendicular, objects}`, rồi `\TCIf` với trường Relation.holds |  |
| `\GeoIfTangent` | mất | `\GeoSolveRelation{kind=tangent, objects}`, rồi `\TCIf` với trường Relation.holds |  |
| `\GeoIncenterAndContacts` | một phần | trường Triangle.incenter, Triangle.contacts, Triangle.inradius |  |
| `\GeoInversion` | mất | `\GeoSolveTransform{kind=inversion, object, circle}` |  |
| `\GeoLegendBox` | mất | khóa legend của TCFigure |  |
| `\GeoLemoineAxis` | mất | `\GeoSolveLine{triangle, which=lemoine}` |  |
| `\GeoLine` | một phần | `\GeoDefineLine{points}`, và mọi kiểu nhập khác của Line |  |
| `\GeoLocusPlot` | mất | `\GeoDrawLocus{point, var, domain}` |  |
| `\GeoMarkAngle` | mất | `\GeoDrawMark{kind=angle, points, label, count}` |  |
| `\GeoMarkEqual` | mất | `\GeoDrawMark{kind=equal, segments, count}` |  |
| `\GeoMarkEqualSegments` | mất | `\GeoDrawMark{kind=equal, segments, count}` |  |
| `\GeoMarkLength` | mất | `\GeoDrawMark{kind=length, points, label}` |  |
| `\GeoMarkParallel` | mất | `\GeoDrawMark{kind=parallel, segments, count}` |  |
| `\GeoMarkRightAngle` | mất | `\GeoDrawMark{kind=right-angle, points}` |  |
| `\GeoMidpoint` | mất | `\GeoSolvePoint{midpoint-of}` |  |
| `\GeoMiquelPoint` | mất | `\GeoSolveTheorem{kind=miquel, objects}` |  |
| `\GeoMongeLine` | mất | `\GeoSolveTheorem{kind=monge, objects}` |  |
| `\GeoNagelPoint` | mất | trường Triangle.nagel |  |
| `\GeoNewtonLine` | mất | `\GeoSolveTheorem{kind=newton, points}` |  |
| `\GeoOptimize` | mất | `\GeoSolveLocus{measure, var, domain, goal=max}` |  |
| `\GeoOrthocenter` | đủ | trường Triangle.orthocenter |  |
| `\GeoOrthopole` | mất | `\GeoSolvePoint{triangle, which=orthopole, line}` |  |
| `\GeoPappusLine` | mất | `\GeoSolveTheorem{kind=pappus, points}` |  |
| `\GeoParabola` | mất | `\GeoSolveConic{vertex, focal-parameter, angle}` hoặc `\GeoSolveConic{focus, directrix}` |  |
| `\GeoPascalLine` | mất | `\GeoSolveTheorem{kind=pascal, points}` |  |
| `\GeoPerpendicularLineFromPoints` | mất | `\GeoSolveLine{through, perpendicular-to}` |  |
| `\GeoPlane` | mất | `\GeoDefinePlane{points}`, và mọi kiểu nhập khác của Plane |  |
| `\GeoPoint` | một phần | `\GeoDefinePoint{coords}`, và mọi kiểu nhập khác của Point |  |
| `\GeoPointBarycentric` | mất | `\GeoSolvePoint{weights, triangle, system=barycentric}` |  |
| `\GeoPointReflect` | một phần | theo thứ đứng ở `across`: đường thẳng `\GeoSolveTransform{kind=line-reflection, object, axis}`, điểm `\GeoSolveTransform{kind=point-reflection, object, center}`, mặt phẳng `\GeoSolveTransform{kind=plane-reflection, object, plane}` |  |
| `\GeoPointReflection` | một phần | theo thứ đứng ở `across`: đường thẳng `\GeoSolveTransform{kind=line-reflection, object, axis}`, điểm `\GeoSolveTransform{kind=point-reflection, object, center}`, mặt phẳng `\GeoSolveTransform{kind=plane-reflection, object, plane}` |  |
| `\GeoPointTrilinear` | mất | `\GeoSolvePoint{weights, triangle, system=trilinear}` |  |
| `\GeoPolarLine` | mất | `\GeoSolveLine{polar-of, circle}` |  |
| `\GeoPolePoint` | mất | `\GeoSolvePoint{pole-of, circle}` |  |
| `\GeoPolygonArea` | đủ | trường Polygon.area |  |
| `\GeoPolygonSignedArea` | đủ | trường Polygon.signed-area |  |
| `\GeoPower` | một phần | `\GeoSolveMeasure{kind=power, objects}` |  |
| `\GeoRadicalAxis` | mất | `\GeoSolveLine{radical-axis-of}` |  |
| `\GeoRadicalCenter` | mất | `\GeoSolvePoint{meet}` với hai trục đẳng phương |  |
| `\GeoReflection` | một phần | theo thứ đứng ở `across`: đường thẳng `\GeoSolveTransform{kind=line-reflection, object, axis}`, điểm `\GeoSolveTransform{kind=point-reflection, object, center}`, mặt phẳng `\GeoSolveTransform{kind=plane-reflection, object, plane}` |  |
| `\GeoRotation` | một phần | `\GeoSolveTransform{kind=rotation, object, center, angle}` |  |
| `\GeoSchifflerPoint` | mất | trường Triangle.schiffler |  |
| `\GeoSector` | mất | `\GeoSolveArc{circle, from-angle, to-angle, shape=sector}` |  |
| `\GeoSetSeed` | mất | khóa seed của `\GeoSolvePoint{random-on, seed}` |  |
| `\GeoSimilarityCenter` | mất | `\GeoSolveTransform{kind=between, from-object, to-object}`, trường Transform.center |  |
| `\GeoSimsonLine` | mất | `\GeoSolveLine{triangle, which=simson, at}` |  |
| `\GeoSolve` | một phần | mỗi giá trị `type` có một dòng ở bảng giá trị bên dưới |  |
| `\GeoSphere` | một phần | `\GeoSolveSphere{center, radius}`, và mọi kiểu nhập khác của Sphere |  |
| `\GeoSpiral` | mất | `\GeoSolveTransform{kind=spiral, object, center, angle, ratio}` |  |
| `\GeoSpiralCenter` | mất | `\GeoSolveTransform{kind=between, from-object, to-object}`, trường Transform.center |  |
| `\GeoSteinerLine` | mất | `\GeoSolveLine{triangle, which=steiner, at}` |  |
| `\GeoSweep` | mất | quét điểm để lấy quỹ tích hay cực trị: `\GeoSolveLocus{point, var, domain, steps}`; lặp một đoạn mã bất kỳ: ``\foreach`` của TikZ |  |
| `\GeoTangentLength` | mất | `\GeoSolveMeasure{kind=tangent-length, objects}` |  |
| `\GeoTerquemCircle` | mất | `\GeoSolveCircle{triangle, which=terquem, at}` |  |
| `\GeoTerquemPoint` | mất | `\GeoSolvePoint{triangle, which=terquem, at}` |  |
| `\GeoTerquemPoints` | mất | `\GeoSolvePoint{triangle, which=terquem, at}` |  |
| `\GeoToBarycentric` | mất | trường Point.barycentric của `\GeoSolvePoint{coords, triangle}` |  |
| `\GeoTranslation` | một phần | `\GeoSolveTransform{kind=translation, object, vector}` |  |
| `\GeoTriangle` | một phần | `\GeoSolveTriangle{points}` hoặc `\GeoSolveTriangle{sides, angles}` |  |
| `\GeoVector` | mất | `\GeoDefineLine{points}`; vẽ bằng `\GeoDrawLine{extent=vector}` |  |
| `\GeoViewport` | mất | `\begin{TCFigure}[window, padding, focus]`; không ghi thì tự tính khung |  |

Không khôi phục riêng (tiện ích lập trình, hoặc đã có lệnh chung thay): `\GeoActivateLayers`, `\GeoCalc`, `\GeoClipVal`, `\GeoCodeRule`, `\GeoIfClipActive`, `\GeoIfDefined`, `\GeoIfThemesOn`, `\GeoIfType`, `\GeoNum`, `\GeoRealize`, `\GeoTypeOf`, `\GeoValCheck`, `\GeoValP`, `\GeoVerbatimSetup`.

## `fastfunc`

| Lệnh cũ | Hiện nay | Cách viết mới | Bạn quyết |
| :--- | :--- | :--- | :--- |
| `\CalcAddBranch` | mất | `\CalcDefineFunction{pieces}` |  |
| `\CalcDraw` | một phần | `\CalcDrawFunction{view=graph}`; nhiều đồ thị thì đặt trong TCFigure |  |
| `\CalcDrawAsymptotes` | một phần | `\CalcDrawFunction{show}`, giá trị asymptotes |  |
| `\CalcDrawAxes` | một phần | `\begin{TCFigure}[axes, ticks, axis-labels]` |  |
| `\CalcDrawCurves` | một phần | `\CalcDrawFunction{view=graph}`; nhiều đồ thị thì đặt trong TCFigure |  |
| `\CalcDrawEndpoints` | mất | `\CalcDrawFunction{show}`, giá trị endpoints |  |
| `\CalcDrawLabelPoints` | mất | `\CalcDrawFunction{labels}` |  |
| `\CalcDrawODE` | đủ | `\CalcDrawODE{show}` |  |
| `\CalcDrawProjections` | mất | `\CalcDrawFunction{show}`, giá trị projections |  |
| `\CalcDrawRegion` | một phần | `\CalcDrawFunction{between, fill}` |  |
| `\CalcDrawRiemann` | mất | `\CalcDrawFunction{partition}` |  |
| `\CalcDrawSolid` | mất | `\CalcDrawSurface{between, lower, upper, axis}` |  |
| `\CalcDrawSpecialPoints` | một phần | `\CalcDrawFunction{show}`, giá trị roots, extrema, inflections |  |
| `\CalcDrawSubplots` | mất | nhiều TCFigure đặt cạnh nhau bằng bảng của LaTeX |  |
| `\CalcDrawSurface` | mất | `\CalcDrawSurface{expr, domain, steps}`; góc nhìn là khóa camera của TCFigure |  |
| `\CalcDrawTangents` | một phần | `\CalcDrawFunction{tangents-at}` |  |
| `\CalcExportCoords` | mất | `\CalcExport{format=tikz}` |  |
| `\CalcGetArcLength` | mất | `\CalcSolveCalculus{op=arc-length, function, lower, upper}` |  |
| `\CalcGetArea` | một phần | `\CalcSolveCalculus{op=area, between, lower, upper}` |  |
| `\CalcGetAsymptotes` | đủ | trường Function.asymptotes |  |
| `\CalcGetCentroid` | mất | `\CalcSolveCalculus{op=centroid, between, lower, upper}` |  |
| `\CalcGetConcavity` | một phần | trường Function.concavity, Function.inflections |  |
| `\CalcGetConic` | đủ | trường Curve.conic-type, Curve.center, Curve.foci |  |
| `\CalcGetContinuity` | đủ | trường Function.continuity |  |
| `\CalcGetCurveIntersections` | mất | `\CalcSolveCalculus{op=intersections, between, domain}` |  |
| `\CalcGetCurvePath` | một phần | trường Curve.path |  |
| `\CalcGetDifferentiability` | mất | trường Function.differentiability |  |
| `\CalcGetDomain` | đủ | trường Function.domain |  |
| `\CalcGetFP` | một phần | trường Function.value của `\CalcSolveFunction{expr, at}`; bảng vẽ bằng `\CalcDrawFunction{view=value-table}` |  |
| `\CalcGetInverse` | mất | `\CalcDefineFunction{inverse-of}` |  |
| `\CalcGetKinematics` | mất | `\CalcSolveCalculus{op=kinematics, function, at}` |  |
| `\CalcGetLimit` | một phần | `\CalcSolveCalculus{op=limit, function, at, side}` |  |
| `\CalcGetLineRelation` | mất | `\CalcSolveCalculus{op=line-relation, between}`, trường Calculus.relation |  |
| `\CalcGetNormal` | mất | `\CalcSolveCalculus{op=normal, function, at}` |  |
| `\CalcGetODE` | đủ | `\CalcSolveODE{eq, initial, upper, step-size, method=euler}` |  |
| `\CalcGetODERungeKutta` | đủ | `\CalcSolveODE{eq, initial, upper, step-size, method=rk4}` |  |
| `\CalcGetOptimum` | mất | `\CalcSolveCalculus{op=optimum, function, lower, upper, goal}` |  |
| `\CalcGetParamCondition` | mất | mỗi loại điều kiện một giá trị `kind` của Condition; xem bảng giá trị `condition` |  |
| `\CalcGetParametricAnalysis` | một phần | `\CalcSolveCondition{kind=roots, function, rhs, param}`, trường Condition.cases |  |
| `\CalcGetRiemann` | mất | `\CalcSolveCalculus{op=riemann, function, lower, upper, steps, sample}` |  |
| `\CalcGetSolid` | mất | `\CalcSolveCalculus{op=volume, between, lower, upper, axis, method}` |  |
| `\CalcGetSpecialPoints` | một phần | trường Function.roots, Function.extrema, Function.inflections |  |
| `\CalcGetSummary` | một phần | mọi trường của Function |  |
| `\CalcGetSurfaceArea` | mất | `\CalcSolveCalculus{op=surface-area, function, lower, upper, axis}` |  |
| `\CalcGetSymmetry` | đủ | trường Function.symmetry |  |
| `\CalcGetTangents` | một phần | `\CalcSolveCalculus{op=tangent, function, at}`, `\CalcSolveCalculus{op=tangent-through, function, through}`, `\CalcSolveCalculus{op=tangent-slope, function, slope}` |  |
| `\CalcGetTaylor` | đủ | `\CalcSolveCalculus{op=taylor, function, at, order}` |  |
| `\CalcGetValueTable` | mất | trường Function.value của `\CalcSolveFunction{expr, at}`; bảng vẽ bằng `\CalcDrawFunction{view=value-table}` |  |
| `\CalcGetVariationTable` | mất | `\CalcDrawFunction{view=variation-table}` |  |
| `\CalcLegend` | mất | khóa legend của TCFigure |  |
| `\CalcNewAccumulation` | mất | `\CalcDefineFunction{integral-of, lower, start-value}` |  |
| `\CalcNewComposite` | mất | `\CalcDefineFunction{compose}` |  |
| `\CalcNewConic` | một phần | `\CalcDefineCurve{eq}` |  |
| `\CalcNewFunction` | một phần | `\CalcDefineFunction{expr, var, params, domain}` |  |
| `\CalcNewImplicit` | một phần | `\CalcDefineCurve{eq}` |  |
| `\CalcNewParametric` | đủ | `\CalcDefineCurve{x-expr, y-expr, domain}` |  |
| `\CalcNewPiecewise` | mất | `\CalcDefineFunction{pieces}` |  |
| `\CalcNewPolar` | mất | `\CalcDefineCurve{r-expr, domain}` |  |
| `\CalcNewPolyline` | mất | `\CalcDefineFunction{points, interpolation=linear}` |  |
| `\CalcNewSpline` | mất | `\CalcDefineFunction{points, slopes, interpolation=cubic}` |  |
| `\CalcNewTransform` | mất | `\CalcDefineFunction{function, change}` |  |
| `\CalcQuerySolutionsAt` | mất | trường Calculus.count của `\CalcSolveCalculus{op=intersections, between}` |  |
| `\CalcTkzTab` | mất | `\CalcDrawFunction{view=variation-table}` |  |
| `\CalcTkzTabSign` | mất | `\CalcDrawFunction{view=sign-table}` |  |
| `\CalcViewport` | mất | `\begin{TCFigure}[window]` |  |
| `\CalcViewportFit` | mất | mặc định của TCFigure: tự tính khung |  |

Không khôi phục riêng (tiện ích lập trình, hoặc đã có lệnh chung thay): `\CalcCountRecords`, `\CalcExportTable`, `\CalcJsonEncode`, `\CalcJsonExportAll`, `\CalcSetParams`.

## `fastgraph`

| Lệnh cũ | Hiện nay | Cách viết mới | Bạn quyết |
| :--- | :--- | :--- | :--- |
| `\GraphAlgebra` | mất | trường Graph.adjacency, Graph.incidence, Graph.laplacian, Graph.spectrum, Graph.triangles |  |
| `\GraphAnalyze` | một phần | `\GraphSolveGraph{edges}`; mọi trường của Graph; dãy bậc: `\GraphSolveGraph{degree-sequence}` |  |
| `\GraphColoring` | một phần | `\GraphSolveColoring{kind=vertex, graph, colors, method}`, `\GraphSolveColoring{kind=five-color, graph}`, `\GraphSolveColoring{kind=ramsey, graph, colors, sizes}` |  |
| `\GraphConvexHull` | một phần | `\GraphSolveHull{points, method}` |  |
| `\GraphDijkstra` | đủ | `\GraphSolvePath{graph, source, target, method=dijkstra}` |  |
| `\GraphDraw` | một phần | `\GraphDrawGraph{layout, labels, show, show-values}` |  |
| `\GraphDrawEdges` | một phần | `\GraphDrawGraph{layout, labels, show, show-values}` |  |
| `\GraphDrawGrid` | mất | `\GraphDrawTiling{view}`; điểm nguyên trong đa giác: `\GraphDrawLattice{show}`; cây Farey: `\GraphDrawFarey` |  |
| `\GraphDrawHighlightPath` | một phần | `\GraphDrawPath{highlight}` |  |
| `\GraphDrawHull` | một phần | `\GraphDrawHull{show}` |  |
| `\GraphDrawStep` | mất | `\GraphDrawPath{draw-step}` |  |
| `\GraphDrawTree` | một phần | `\GraphDrawGraph{layout=tree, root, orientation=down}` |  |
| `\GraphDrawVertices` | một phần | `\GraphDrawGraph{layout, labels, show, show-values}` |  |
| `\GraphEuler` | một phần | `\GraphSolveCircuit{kind=euler, graph, source}`; người đưa thư: `\GraphSolveCircuit{kind=postman, graph}` |  |
| `\GraphExportCoords` | mất | `\GraphExport{format=tikz}` |  |
| `\GraphExtremal` | mất | `\GraphSolveExtremal{kind=clique, graph}`, `\GraphSolveExtremal{kind=independent, graph}`, `\GraphSolveExtremal{kind=max-cut, graph}`, `\GraphSolveExtremal{kind=forbidden, graph, subgraph}` |  |
| `\GraphFarey` | mất | `\GraphSolveFarey{order, depth}`; bài toán đồng xu Frobenius: `\GraphSolveFarey{coins}` |  |
| `\GraphFlow` | một phần | `\GraphSolveFlow{graph, source, target}`; các đường đi rời nhau: `\GraphSolveFlow{graph, source, target, disjoint}` |  |
| `\GraphFloydWarshall` | mất | `\GraphSolvePath{graph, method=floyd-warshall}` |  |
| `\GraphFromPoints` | mất | `\GraphDefineGraph{points, join=within-distance, threshold}` |  |
| `\GraphFromPrufer` | mất | `\GraphDefineGraph{prufer}` |  |
| `\GraphGridTile` | mất | `\GraphSolveTiling{rows, cols, tile, holes}` |  |
| `\GraphHamilton` | một phần | `\GraphSolveCircuit{kind=hamilton, graph, source}` |  |
| `\GraphLatticePolygon` | một phần | `\GraphSolveLattice{points}` |  |
| `\GraphMST` | một phần | `\GraphSolveTree{graph, method=kruskal, goal=min}` |  |
| `\GraphMatching` | một phần | `\GraphSolveMatching{graph, left, right}` |  |
| `\GraphNew` | một phần | `\GraphDefineGraph{edges, vertices, directed, multiple}`, `\GraphDefineGraph{matrix}`, `\GraphDefineGraph{preset, n}` |  |
| `\GraphPrintDegreeTable` | một phần | trường Graph.degrees, Graph.adjacency in bằng `\GraphPrint` |  |
| `\GraphPrintMatrix` | mất | trường Graph.degrees, Graph.adjacency in bằng `\GraphPrint` |  |
| `\GraphTournament` | mất | `\GraphSolveTournament{edges, vertices}`, `\GraphSolveTournament{scores}` |  |
| `\GraphTransform` | mất | `\GraphDefineGraph{graph, op=complement}`; tám phép ở khóa `op` |  |
| `\GraphTraverse` | một phần | `\GraphSolvePath{graph, source, method=bfs}`, `\GraphSolvePath{graph, source, method=dfs}` |  |

## `fastlinalg`

| Lệnh cũ | Hiện nay | Cách viết mới | Bạn quyết |
| :--- | :--- | :--- | :--- |
| `\LPBalanceChemEq` | đủ | `\LPSolveReaction{reaction}` |  |
| `\LPDrawLattice` | một phần | `\LPDrawRegion{show}`, giá trị `lattice`; đếm ở trường Region.lattice |  |
| `\LPDrawObjective` | một phần | `\LPDrawObjective{levels, show}` |  |
| `\LPDrawParamLine` | đủ | `\LPDrawSystem{param-values}` |  |
| `\LPDrawRegion` | một phần | `\LPDrawRegion{outside=hatch, labels, line-labels, show}` |  |
| `\LPDrawStep` | đủ | `\LPDrawRegion{draw-step, overlay}` |  |
| `\LPDrawSystem` | một phần | `\LPDrawSystem{labels, show}` |  |
| `\LPExportCoords` | mất | `\LPExport{format=tikz}` |  |
| `\LPIneqSystem` | đủ | `\LPSolveRegion{ineq, vars}` |  |
| `\LPMatrix` | đủ | `\LPSolveMatrix{entries}`, `\LPSolveMatrix{op=mul, left, right}`, `\LPSolveMatrix{op=power, left, power}`, `\LPSolveMatrix{op=smul, left, scalar}`, `\LPSolveMatrix{op=inv, left}` |  |
| `\LPObjective` | đủ | `\LPDefineObjective{expr}`; dùng lại trên nhiều miền bằng `\LPSolveObjective{expr, region, goal}`, `expr` nhận tên đã khai |  |
| `\LPOptimize` | đủ | `\LPSolveObjective{expr, region, goal, integer}` |  |
| `\LPSolve` | đủ | `\LPSolveSystem{eq, vars, param, method}` |  |
| `\LPSystem` | đủ | `\LPSolveSystem{eq, vars, param, method}` |  |
| `\LPTestPoint` | đủ | `\LPSolveRegion{ineq, test-points}` |  |

## `fastprob`

| Lệnh cũ | Hiện nay | Cách viết mới | Bạn quyết |
| :--- | :--- | :--- | :--- |
| `\ProbBayes` | đủ | `\ProbSolveTree{branches, children, hypothesis, evidence}`; cây đảo: `\ProbSolveTree{reverse-of}` |  |
| `\ProbBinomial` | đủ | `\ProbSolveDistribution{kind=binomial, n, p, at}` |  |
| `\ProbClassical` | đủ | `\ProbSolveClassical{favorable, omega}` |  |
| `\ProbCount` | đủ | `\ProbSolveCount{op=comb, n, k}` |  |
| `\ProbDrawCDF` | một phần | `\ProbDrawDistribution{view=cdf}` |  |
| `\ProbDrawDistribution` | một phần | `\ProbDrawDistribution{view=bars, highlight, show-values}` |  |
| `\ProbDrawPascal` | một phần | `\ProbDrawNewton{view=pascal, highlight}` |  |
| `\ProbDrawSampleSpace` | một phần | `\ProbDrawSampleSpace{row-labels, col-labels, event, view=pair}` |  |
| `\ProbDrawTree` | một phần | `\ProbDrawTree{orientation=right, highlight, show-values}` |  |
| `\ProbDrawVenn` | một phần | `\ProbDrawEvents{highlight, fill, show-values}` |  |
| `\ProbEventQuery` | đủ | `\ProbSolveEvents{probabilities, query, given}` |  |
| `\ProbEvents` | đủ | `\ProbSolveEvents{probabilities, query, given}` |  |
| `\ProbExportCoords` | mất | `\ProbExport{format=tikz}` |  |
| `\ProbGeometric` | đủ | `\ProbSolveDistribution{kind=geometric, p, max-k}` |  |
| `\ProbHypergeom` | đủ | `\ProbSolveDistribution{kind=hypergeom, population, successes, draws}` |  |
| `\ProbIncExc` | đủ | `\ProbSolveIncExc{counts, universe}` |  |
| `\ProbNewton` | đủ | `\ProbSolveNewton{expr, var, find-power}` |  |
| `\ProbPoisson` | đủ | `\ProbSolveDistribution{kind=poisson, lambda}` |  |
| `\ProbRV` | đủ | `\ProbSolveRV{probabilities, var}` |  |
| `\ProbRVTransform` | đủ | `\ProbSolveRV{of, linear}`, `\ProbSolveRV{of, copies}`, `\ProbSolveRV{summands}`; chặn Markov, Chebyshev: `\ProbSolveRV{probabilities, markov-a}`, `\ProbSolveRV{probabilities, chebyshev-k}` |  |
| `\ProbTable` | đủ | `\ProbSolveTable{counts, row-labels, col-labels, first=row}` |  |
| `\ProbTableToTree` | đủ | `\ProbDrawTable{view=tree}`; bảng khai bằng `\ProbSolveTable{counts, row-labels, col-labels, first=row}` |  |
| `\ProbTotalProb` | đủ | `\ProbSolveTree{branches, children, event}` |  |
| `\ProbTree` | đủ | `\ProbSolveTree{branches, children}` |  |
| `\ProbUrn` | đủ | `\ProbSolveUrn{items, draws, event, replace, ordered}` |  |

## `fastseq`

| Lệnh cũ | Hiện nay | Cách viết mới | Bạn quyết |
| :--- | :--- | :--- | :--- |
| `\FinAnnuity` | một phần | `\SeqSolveFinance{kind=annuity, principal, rate, periods, timing}`; biết khoản rút, tìm số kì: `\SeqSolveFinance{kind=annuity, principal, rate, withdraw}` |  |
| `\FinCompare` | mất | `\SeqSolvePlans{plans, names}` |  |
| `\FinCompound` | một phần | `\SeqSolveFinance{kind=compound, principal, rate, periods, compounding, inflation}`; tính ngược: `\SeqSolveFinance{kind=compound-goal, threshold, principal, rate}` |  |
| `\FinDrawBreakdown` | một phần | `\SeqDrawFinance{view=breakdown}` |  |
| `\FinDrawCashFlow` | mất | `\SeqDrawFinance{view=cash-flow}` |  |
| `\FinDrawCompare` | mất | `\SeqDrawPlans{view=bars}` |  |
| `\FinLoan` | một phần | `\SeqSolveFinance{kind=loan, principal, rate, periods, method=equal-principal, round-to}`; biết khoản trả, tìm số kì: `\SeqSolveFinance{kind=loan-by-payment, principal, rate, payment}` |  |
| `\FinSavings` | một phần | `\SeqSolveFinance{kind=savings, payment, rate, periods, principal, timing}`; tính mức gửi hoặc số kì: `\SeqSolveFinance{kind=savings-goal, threshold, rate, periods}` |  |
| `\FinSimple` | một phần | `\SeqSolveFinance{kind=simple, principal, rate, periods, period-unit}`; tính ngược: `\SeqSolveFinance{kind=simple-goal, threshold, principal, rate}` |  |
| `\SeqAP` | một phần | `\SeqSolveProgression{kind=ap, first-term, diff, n}`, `\SeqSolveProgression{kind=ap, given}`, `\SeqSolveProgression{kind=ap, between, insert}` |  |
| `\SeqCheck` | một phần | `\SeqSolveProgression{terms, param}` |  |
| `\SeqDiff` | một phần | trường Formula.diffs |  |
| `\SeqDrawCobweb` | mất | `\SeqDrawFormula{view=cobweb, draw-step}` |  |
| `\SeqDrawGeometric` | mất | `\SeqDrawProgression{view=nested-squares}`; ba kiểu hình ở khóa `view` |  |
| `\SeqDrawPartialSums` | một phần | `\SeqDrawSum{show, show-values}` |  |
| `\SeqDrawPlot` | một phần | `\SeqDrawFormula{view=points, show, labels}` |  |
| `\SeqExportCoords` | mất | `\SeqExport{format=tikz}` |  |
| `\SeqFindIndex` | một phần | trường Formula.found-index của `\SeqSolveFormula{expr, where}` |  |
| `\SeqFormula` | một phần | `\SeqSolveFormula{expr, n, start, var}` |  |
| `\SeqGP` | một phần | `\SeqSolveProgression{kind=gp, first-term, ratio, n}`, `\SeqSolveProgression{kind=gp, given}` |  |
| `\SeqLimit` | một phần | trường Formula.limit |  |
| `\SeqRecurrence` | một phần | `\SeqSolveFormula{recurrence, init, n}` |  |
| `\SeqRepeatDecimal` | mất | `\SeqSolveDecimal{decimal}` |  |
| `\SeqSum` | một phần | `\SeqSolveSum{expr, lower, upper, var}` |  |
| `\SeqTransform` | mất | `\SeqSolveFormula{sequence, op=shift, shift-by}` |  |

## `fastset`

| Lệnh cũ | Hiện nay | Cách viết mới | Bạn quyết |
| :--- | :--- | :--- | :--- |
| `\LogicCondition` | mất | `\SetSolveLogic{left, right, domain, var}` |  |
| `\LogicDrawKarnaugh` | đủ | `\SetDrawKarnaugh{highlight, labels}` |  |
| `\LogicEquiv` | một phần | `\SetSolveLogic{left, right}`; suy luận: `\SetSolveLogic{premises, conclusion}` |  |
| `\LogicExpr` | một phần | `\SetSolveLogic{expr, vars}` |  |
| `\LogicKarnaugh` | đủ | `\SetSolveKarnaugh{minterms, vars}` |  |
| `\LogicQuantifier` | mất | `\SetSolveLogic{quantifier=forall, var, domain, expr}` |  |
| `\LogicTransform` | mất | `\SetSolveLogic{expr, form-of=contrapositive}` |  |
| `\SetBetween` | mất | `\SetSolveFinite{lower-set, upper-set, sizes}` |  |
| `\SetCartesian` | một phần | `\SetSolveFinite{op=cartesian, sets}`; quan hệ trên tích: `\SetSolveRelation{sets, rule}`, `\SetSolveRelation{pairs, base-set}` |  |
| `\SetDrawCartesian` | đủ | `\SetDrawFinite{view=grid}` |  |
| `\SetDrawCompareLines` | mất | `\SetDrawRealSet{with}` |  |
| `\SetDrawHasse` | mất | `\SetDrawFinite{view=hasse}` |  |
| `\SetDrawNumberHierarchy` | mất | `\SetDrawHierarchy{samples}` |  |
| `\SetDrawNumberLine` | một phần | `\SetDrawRealSet{labels, show}` |  |
| `\SetDrawVenn` | một phần | `\SetDrawVenn{highlight, fill, show-values}` |  |
| `\SetEval` | một phần | `\SetSolveFinite{expr}`, `\SetSolveRealSet{expr}`: biểu thức có phép giao, hợp, hiệu của các tập đã khai |  |
| `\SetExportCoords` | mất | `\SetExport{format=tikz}` |  |
| `\SetFinite` | một phần | `\SetSolveFinite{elements}`, `\SetSolveFinite{rule, domain}`; thứ tự in chọn ở khóa `sort` |  |
| `\SetFromIneq` | mất | `\SetSolveRealSet{ineq, var, domain}` |  |
| `\SetParamCondition` | mất | mỗi điều kiện một giá trị `kind` của Condition: `\SetSolveCondition{kind=subset, sets, param}`, `\SetSolveCondition{kind=disjoint, sets, param}`, `\SetSolveCondition{kind=meets, sets, param}`, `\SetSolveCondition{kind=length, sets, param, value}`, `\SetSolveCondition{kind=integer-count, sets, param, count}`, `\SetSolveCondition{kind=interval, sets, param}` |  |
| `\SetParamInterval` | mất | `\SetSolveCondition{kind=nonempty, sets, param}` |  |
| `\SetPowerSet` | một phần | `\SetSolveFinite{powerset-of, sizes, contains, avoids}` |  |
| `\SetReal` | một phần | `\SetSolveRealSet{expr}` |  |
| `\SetRelation` | một phần | `\SetSolveRelation{sets}` |  |
| `\SetVenn` | đủ | `\SetSolveVenn{sets, universe}` |  |
| `\SetVennCount` | một phần | `\SetSolveVenn{counts, universe, exact}` |  |

## `faststat`

| Lệnh cũ | Hiện nay | Cách viết mới | Bạn quyết |
| :--- | :--- | :--- | :--- |
| `\StatAppend` | mất | `\StatDefineDataset{dataset, op=append, with}` |  |
| `\StatBinWidthAt` | đủ | trường Grouped.widths |  |
| `\StatCV` | đủ | trường Dataset.cv |  |
| `\StatCellAt` | một phần | trường Contingency.cells |  |
| `\StatCenter` | mất | `\StatDefineDataset{dataset, op=center}` |  |
| `\StatColTotal` | đủ | trường Contingency.col-totals |  |
| `\StatConcatSeries` | mất | `\StatDefineSeries{series, op=concat, with}` |  |
| `\StatConditionalSlice` | mất | trường Contingency.slice của `\StatSolveContingency{counts, given}` |  |
| `\StatConvolutionRV` | mất | chuyển sang fastprob: `\ProbDefineRV{summands}` |  |
| `\StatCreateBernoulli` | một phần | chuyển sang fastprob: `\ProbDefineDistribution{kind=bernoulli, p}` |  |
| `\StatCreateBinomial` | đủ | chuyển sang fastprob: `\ProbDefineDistribution{kind=binomial, n, p}` |  |
| `\StatCreateBivariate` | một phần | `\StatDefineBivariate{x-vals, y-vals}` |  |
| `\StatCreateBivariateLists` | đủ | `\StatDefineBivariate{x-vals, y-vals}` |  |
| `\StatCreateBivariateWeighted` | một phần | `\StatDefineBivariate{x-vals, y-vals, weights}` |  |
| `\StatCreateCategorical` | mất | `\StatDefineDataset{freq-table}` |  |
| `\StatCreateCategoricalLists` | mất | `\StatDefineDataset{freq-table}` |  |
| `\StatCreateCategoricalRaw` | mất | `\StatDefineDataset{data}`; tần số ở trường Dataset.freqs |  |
| `\StatCreateContingency` | đủ | `\StatDefineContingency{counts, row-labels, col-labels}` |  |
| `\StatCreateCumFreq` | mất | `\StatDefineDataset{cumulative}` |  |
| `\StatCreateCumRelFreq` | mất | `\StatDefineDataset{cumulative, relative}` |  |
| `\StatCreateDiscreteUniform` | một phần | chuyển sang fastprob: `\ProbDefineDistribution{kind=uniform, lower, upper}` |  |
| `\StatCreateFreq` | đủ | `\StatDefineDataset{freq-table}` |  |
| `\StatCreateFreqFromTally` | mất | `\StatDefineDataset{freq-table}`: đếm sẵn số vạch rồi viết 38: 3 |  |
| `\StatCreateFreqLists` | đủ | `\StatDefineDataset{data, weights}` |  |
| `\StatCreateFreqTable` | mất | `\StatDefineDataset{freq-table}` |  |
| `\StatCreateGeometricTruncated` | mất | chuyển sang fastprob: `\ProbDefineDistribution{kind=geometric, p, max-k}` |  |
| `\StatCreateGrouped` | đủ | `\StatDefineGrouped{bins, freqs, closed}` |  |
| `\StatCreateGroupedBounds` | đủ | `\StatDefineGrouped{bins, freqs, closed}` |  |
| `\StatCreateGroupedCumFreq` | mất | `\StatDefineGrouped{bins, cumulative-freqs}` |  |
| `\StatCreateGroupedCumFreqUpper` | mất | `\StatDefineGrouped{bins, cumulative-freqs}` |  |
| `\StatCreateGroupedDensity` | mất | `\StatDefineGrouped{bins, densities}` |  |
| `\StatCreateGroupedFromDiscreteBins` | mất | `\StatDefineGrouped{bins, freqs}`: lớp ghép rời rạc 1-5, 6-10 viết ngay ở `bins` |  |
| `\StatCreateGroupedLists` | đủ | `\StatDefineGrouped{bins, freqs, closed}` |  |
| `\StatCreateGroupedMidpoints` | một phần | `\StatDefineGrouped{midpoints, freqs}` |  |
| `\StatCreateGroupedMidpointsLists` | một phần | `\StatDefineGrouped{midpoints, freqs}` |  |
| `\StatCreateGroupedRelFreq` | mất | `\StatDefineGrouped{bins, relative-freqs}` |  |
| `\StatCreateGroupedRelFreqLists` | mất | `\StatDefineGrouped{bins, relative-freqs}` |  |
| `\StatCreateGroupedTable` | mất | `\StatDefineGrouped{bins, freqs, closed}` |  |
| `\StatCreateGroupedUniform` | mất | `\StatDefineGrouped{start, width, freqs}` |  |
| `\StatCreateHypergeometric` | mất | chuyển sang fastprob: `\ProbDefineDistribution{kind=hypergeom, population, successes, draws}` |  |
| `\StatCreateMultiSeries` | mất | `\StatDefineSeries{columns, labels}` |  |
| `\StatCreateRV` | đủ | chuyển sang fastprob: `\ProbDefineRV{probabilities}` |  |
| `\StatCreateRVAutoLast` | mất | chuyển sang fastprob: `\ProbDefineRV{probabilities}` |  |
| `\StatCreateRVCumDist` | mất | chuyển sang fastprob: `\ProbDefineRV{cumulative}` |  |
| `\StatCreateRVLists` | đủ | chuyển sang fastprob: `\ProbDefineRV{probabilities}` |  |
| `\StatCreateRVTable` | mất | chuyển sang fastprob: `\ProbDefineRV{probabilities}` |  |
| `\StatCreateRaw` | đủ | `\StatDefineDataset{data, sort=ascending}` |  |
| `\StatCreateRawMatrix` | mất | `\StatDefineDataset{table, column}` |  |
| `\StatCreateRawRange` | mất | `\StatDefineDataset{lower, upper, step-size}` |  |
| `\StatCreateRawRepeat` | một phần | `\StatDefineDataset{data, weights}` |  |
| `\StatCreateRawUnsorted` | một phần | `\StatDefineDataset{data, sort=none}` |  |
| `\StatCreateRelFreq` | mất | `\StatDefineDataset{relative-table}` |  |
| `\StatCreateRelFreqLists` | mất | `\StatDefineDataset{relative-table}` |  |
| `\StatCreateSeries` | mất | `\StatDefineSeries{values, labels}` |  |
| `\StatCreateSeriesLists` | mất | `\StatDefineSeries{values, labels}` |  |
| `\StatCumFreqAt` | mất | trường Dataset.cumulative, Dataset.count-at |  |
| `\StatCumFreqOf` | mất | trường Dataset.cumulative, Dataset.count-at |  |
| `\StatDecile` | mất | trường Dataset.deciles |  |
| `\StatDensityAt` | mất | trường Grouped.densities |  |
| `\StatDiscretize` | mất | `\StatDefineDataset{dataset, op=round, round-to}`; mẫu ghép nhóm đổi về giá trị đại diện: `\StatDefineDataset{grouped}` |  |
| `\StatExpandToRaw` | mất | `\StatDefineDataset{dataset, op=expand}` |  |
| `\StatExpectedCellAt` | mất | trường Contingency.expected |  |
| `\StatExportCoords` | mất | `\StatExport{format=tikz}` |  |
| `\StatExprMean` | mất | trường Dataset.steps, Grouped.steps: công thức đã thế số và từng bước tính |  |
| `\StatExprMedian` | mất | trường Dataset.steps, Grouped.steps: công thức đã thế số và từng bước tính |  |
| `\StatExprQuartile` | mất | trường Dataset.steps, Grouped.steps: công thức đã thế số và từng bước tính |  |
| `\StatExprVarPop` | mất | trường Dataset.steps, Grouped.steps: công thức đã thế số và từng bước tính |  |
| `\StatExtractAxis` | mất | trường Bivariate.x-vals, Bivariate.y-vals |  |
| `\StatExtractSeries` | mất | `\StatDefineSeries{series, op=pick, with}` |  |
| `\StatFilter` | mất | `\StatDefineDataset{dataset, op=filter, where}` |  |
| `\StatFreqAt` | mất | trường Dataset.freqs, Dataset.freq-at |  |
| `\StatFreqOf` | mất | trường Dataset.freqs, Dataset.freq-at |  |
| `\StatGetMetrics` | mất | mọi trường của Dataset, Grouped, Bivariate |  |
| `\StatGetRaw` | mất | ``\StatVal{id.trường}``: giá trị chưa làm tròn |  |
| `\StatGroupCount` | đủ | trường Grouped.freqs.count |  |
| `\StatGroupQuantiles` | mất | `\StatDefineGrouped{dataset, count, bin-rule=equal-count}` |  |
| `\StatGroupRaw` | mất | `\StatDefineGrouped{dataset, count}`, `\StatDefineGrouped{dataset, start, width}`, `\StatDefineGrouped{dataset, bin-rule=sturges}` |  |
| `\StatGrowthAbs` | mất | trường Series.growth |  |
| `\StatGrowthRate` | mất | trường Series.growth-rate |  |
| `\StatLabelAt` | mất | trường Series.values, Series.labels |  |
| `\StatLowerAt` | một phần | trường Grouped.lowers |  |
| `\StatMapBivariate` | mất | `\StatDefineBivariate{bivariate, x-map, y-map}` |  |
| `\StatMapCells` | mất | trường Contingency.cells; in cả bảng bằng `\StatDrawContingency{view=table}` |  |
| `\StatMapHistRects` | mất | `\StatDrawGrouped{view=histogram, by=frequency, show-values}` |  |
| `\StatMapMultiSeries` | mất | trường Series.values, Series.labels |  |
| `\StatMapPieSlices` | mất | `\StatDrawDataset{view=pie, labels, show-values}` |  |
| `\StatMapRows` | mất | trường Grouped.lowers, Grouped.uppers, Grouped.freqs, Grouped.relative; in cả bảng bằng `\StatDrawGrouped{view=table}` |  |
| `\StatMapStepCDF` | mất | `\StatDrawDataset{view=cdf}`; biến ngẫu nhiên: `\ProbDrawRV{view=cdf}` |  |
| `\StatMarginalize` | mất | trường Contingency.row-totals, Contingency.col-totals |  |
| `\StatMerge` | mất | `\StatDefineDataset{dataset, op=merge, with}` |  |
| `\StatModalClass` | đủ | trường Grouped.modal-class |  |
| `\StatMode` | đủ | trường Dataset.modes |  |
| `\StatNormalizeWeights` | mất | trường Dataset.relative; đổi sang tổng 100: nhân khi in |  |
| `\StatOutlierBounds` | mất | trường Dataset.fences |  |
| `\StatOutlierCount` | mất | trường Dataset.outlier-count |  |
| `\StatOutliers` | đủ | trường Dataset.outliers |  |
| `\StatPercentAt` | mất | trường Dataset.relative, Grouped.percents |  |
| `\StatPercentile` | mất | trường Dataset.percentiles; một mức bất kỳ: Dataset.quantile của `\StatSolveDataset{data, at}` |  |
| `\StatPlotCoords` | mất | `\begin{TCFigure}[axes, ticks, axis-labels]` |  |
| `\StatPlotHistogram` | một phần | `\StatDrawGrouped{view=histogram, by=frequency, show-values}` |  |
| `\StatPlotOgive` | mất | `\StatDrawGrouped{view=ogive, by=cumulative, show}` |  |
| `\StatPlotPie` | mất | `\StatDrawDataset{view=pie, labels, show-values}`; hình vành khuyên: khóa `show`, giá trị `donut` |  |
| `\StatPlotScatter` | một phần | `\StatDrawBivariate{view=regression, show}` |  |
| `\StatPlotStepCDF` | mất | `\StatDrawDataset{view=cdf}`; biến ngẫu nhiên: `\ProbDrawRV{view=cdf}` |  |
| `\StatPredictY` | một phần | trường Bivariate.predicted của `\StatSolveBivariate{x-vals, y-vals, at}` |  |
| `\StatProbBetween` | một phần | chuyển sang fastprob: trường RV.query-prob của `\ProbSolveRV{probabilities, query}`, `query` viết 1 <= X <= 2 |  |
| `\StatProbEq` | một phần | chuyển sang fastprob: trường RV.query-prob của `\ProbSolveRV{probabilities, query}`, `query` viết X = 2 |  |
| `\StatProbGe` | một phần | chuyển sang fastprob: trường RV.query-prob của `\ProbSolveRV{probabilities, query}`, `query` viết X >= 2 |  |
| `\StatProbGt` | một phần | chuyển sang fastprob: trường RV.query-prob của `\ProbSolveRV{probabilities, query}`, `query` viết X > 2 |  |
| `\StatProbLe` | một phần | chuyển sang fastprob: trường RV.query-prob của `\ProbSolveRV{probabilities, query}`, `query` viết X <= 2 |  |
| `\StatProbLt` | một phần | chuyển sang fastprob: trường RV.query-prob của `\ProbSolveRV{probabilities, query}`, `query` viết X < 2 |  |
| `\StatQuartile` | một phần | trường Dataset.quartiles của `\StatSolveDataset{data, quantile-method}` |  |
| `\StatRebin` | mất | `\StatDefineGrouped{grouped, bins}` |  |
| `\StatRelFreqAt` | mất | trường Dataset.relative, Grouped.percents |  |
| `\StatRowTotal` | đủ | trường Contingency.row-totals |  |
| `\StatSDX` | đủ | trường Bivariate.sd-x |  |
| `\StatSDY` | đủ | trường Bivariate.sd-y |  |
| `\StatScaleMinMax` | mất | `\StatDefineDataset{dataset, op=min-max, lower, upper}` |  |
| `\StatSlice` | mất | `\StatDefineDataset{dataset, op=slice, where}` |  |
| `\StatSort` | mất | `\StatDefineDataset{dataset, op=sort, sort=descending}` |  |
| `\StatStandardize` | mất | `\StatDefineDataset{dataset, op=standardize}` |  |
| `\StatTopK` | mất | `\StatDefineDataset{dataset, op=top, sizes, pick=most-frequent}` |  |
| `\StatTransformLinear` | mất | `\StatDefineDataset{dataset, op=linear, linear}` |  |
| `\StatTransformMap` | mất | `\StatDefineDataset{dataset, op=map, expr}` |  |
| `\StatTrimOutliers` | mất | `\StatDefineDataset{dataset, op=trim-outliers, outlier-method, outlier-threshold}` |  |
| `\StatTrimPercent` | mất | `\StatDefineDataset{dataset, op=trim, trim}` |  |
| `\StatTrimmedMean` | mất | trường Dataset.trimmed-mean của `\StatSolveDataset{dataset, op=trim, trim}` |  |
| `\StatUpperAt` | một phần | trường Grouped.uppers |  |
| `\StatValAt` | mất | trường Dataset.values |  |
| `\StatVarX` | một phần | trường Bivariate.var-x |  |
| `\StatVarY` | một phần | trường Bivariate.var-y |  |
| `\StatZipBivariate` | mất | `\StatDefineBivariate{x-data, y-data}` |  |

Không khôi phục riêng (tiện ích lập trình, hoặc đã có lệnh chung thay): `\StatAssertCompatibleF`, `\StatAssertCompatibleT`, `\StatAssertCompatibleTF`, `\StatClone`, `\StatCopyMeta`, `\StatCountDatasets`, `\StatDebugDump`, `\StatExportBoxSummary`, `\StatExportContingencyMatrix`, `\StatExportDelimited`, `\StatExportForPlotEngine`, `\StatExportFreqPolygon`, `\StatExportHistRects`, `\StatExportOgiveCoords`, `\StatExportPieAngles`, `\StatExportRegressionSegment`, `\StatExportScatterCoords`, `\StatExportStepCDF`, `\StatExportTickSpecs`, `\StatGetMeta`, `\StatGetType`, `\StatHasMetaF`, `\StatHasMetaT`, `\StatHasMetaTF`, `\StatIfExistF`, `\StatIfExistT`, `\StatIfExistTF`, `\StatIfTypeF`, `\StatIfTypeT`, `\StatIfTypeTF`, `\StatInitEmpty`, `\StatIsValidF`, `\StatIsValidT`, `\StatIsValidTF`, `\StatListDatasets`, `\StatPurgePrefix`, `\StatRebuildCache`, `\StatRemoveMeta`, `\StatRename`, `\StatSerialize`, `\StatSetDefaultMeta`, `\StatSetMeta`, `\StatValidate`.

## `fasttrig`

| Lệnh cũ | Hiện nay | Cách viết mới | Bạn quyết |
| :--- | :--- | :--- | :--- |
| `\TrigAngle` | đủ | `\TrigSolveAngle{angle, unit}` |  |
| `\TrigCombineRoots` | mất | `\TrigSolveRootSet{roots-of}` |  |
| `\TrigConvert` | đủ | `\TrigSolveAngle{angle, unit}` |  |
| `\TrigDrawAxisLine` | mất | `\TrigDrawAngle{view=axis-line}` |  |
| `\TrigDrawBaseCircle` | một phần | `\TrigDrawAngle{view=unit-circle, show, labels}` |  |
| `\TrigDrawDirectedArc` | một phần | `\TrigDrawAngle{view=arc}` |  |
| `\TrigDrawModel` | mất | `\TrigDrawWave{view=scene, show}` |  |
| `\TrigDrawPoints` | một phần | `\TrigDrawRootSet{show, labels}` |  |
| `\TrigDrawTriangle` | một phần | `\TrigDrawTriangle{show, labels}` |  |
| `\TrigDrawUnitCircle` | một phần | `\TrigDrawAngle{view=unit-circle, show, labels}` |  |
| `\TrigDrawWave` | một phần | `\TrigDrawWave{view=graph, with, fill, show}` |  |
| `\TrigExcludeRoots` | mất | `\TrigSolveRootSet{roots-of, exclude}` |  |
| `\TrigExportCoords` | mất | `\TrigExport{format=tikz}` |  |
| `\TrigExtrema` | một phần | trường Wave.min-val, Wave.max-val, Wave.min-at, Wave.max-at của `\TrigSolveWave{expr, domain}` |  |
| `\TrigFilterDomain` | một phần | `\TrigSolveRootSet{roots-of, domain}` |  |
| `\TrigFromValue` | mất | `\TrigSolveAngle{ratio-name=sin, value, quadrant, expr}` |  |
| `\TrigIdentity` | một phần | `\TrigSolveTransform{expr, form-of=product}`; sáu phép ở bảng giá trị `op` |  |
| `\TrigModel` | mất | `\TrigSolveWave{radius, center-height, period, at}`, `\TrigSolveWave{amplitude, period, phase}`, `\TrigSolveWave{eye-height, distance, angles}` |  |
| `\TrigParamEq` | mất | `\TrigSolveCondition{eq, param, count, domain}`; chỉ hỏi có nghiệm hay không: `\TrigSolveCondition{eq, param}` |  |
| `\TrigReduce` | một phần | `\TrigSolveTransform{expr, form-of=reduced}` |  |
| `\TrigRootSet` | một phần | `\TrigSolveRootSet{families}` |  |
| `\TrigSolveEq` | một phần | `\TrigSolveEquation{eq, var, domain, unit}` |  |
| `\TrigSolveIneq` | mất | `\TrigSolveInequality{ineq, var, domain}` |  |
| `\TrigTriangle` | một phần | `\TrigSolveTriangle{sides, angles, branch}` |  |
| `\TrigVerify` | một phần | `\TrigSolveTransform{left, right}` |  |
| `\TrigWave` | đủ | `\TrigSolveWave{expr, domain}` |  |
