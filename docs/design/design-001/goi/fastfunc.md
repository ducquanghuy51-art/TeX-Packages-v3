# `fastfunc`: gói cũ, gói hiện nay, chuẩn mới

Sinh bằng `python3 docs/design/design-001/kiem.py`; sửa ở `cach-viet-moi.txt` và `goi/*.map`, không sửa tay tệp này. Ghi `bỏ` hoặc ý kiến vào cột *Bạn quyết*; để trống là đồng ý.

| Phần | Số lượng |
| :--- | :--- |
| 1. Lệnh cũ | 97: 88 có cách viết mới, 7 đã có cách khác thay, 2 đề nghị không khôi phục |
| 2. Khóa cũ, đếm theo từng họ | 194 |
| 3. Giá trị lựa chọn cũ | 54 |
| 4. Trường kết quả cũ | 92 |
| 5. Gói hiện nay | 4 đối tượng, 12 lệnh, 18 khóa, 18 trường |
| 6. Chuẩn mới | 6 đối tượng |

## 1. Từng lệnh cũ

Dòng thứ hai trong ô đầu là một lời gọi thật ở tài liệu hoặc bài test cũ; không có thì là chữ ký.

### 1. Cấu hình, Phiên bản & Phạm vi

| Lệnh cũ | Công dụng | Gói hiện nay | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- | :--- | :--- |
| `\CalcClear`<br>`` \CalcClear{f} `` | Xóa toàn bộ workspace hoặc danh sách đối tượng chỉ định | lệnh chung | giữ: `\CalcClear{id}` |  |
| `\CalcClearWorkspace` | Xóa toàn bộ workspace hoặc danh sách đối tượng chỉ định | lệnh chung | `\CalcClear{}`: không ghi `id` thì xóa hết đối tượng của gói |  |
| `\CalcDeleteFunction`<br>`` \CalcDeleteFunction{f} `` | Xóa 1 hàm số (khuyến nghị dùng \CalcClear{ }) | lệnh chung | `\CalcClear{id}` |  |
| `\CalcLoud` | Chuyển lỗi fastcalc thành cảnh báo nhẹ hoặc khôi phục báo lỗi | lệnh chung | `\CalcSetup{on-error=error}` |  |
| `\CalcQuiet` | Chuyển lỗi fastcalc thành cảnh báo nhẹ hoặc khôi phục báo lỗi | lệnh chung | `\CalcSetup{on-error=warning}` |  |
| `\CalcRequireVersion`<br>`` \CalcRequireVersion{0.1.0} `` | Tra cứu phiên bản/ngày phát hành và kiểm tra tương thích tối thiểu | đã bỏ | đã thay: ngày tối thiểu viết ở `\usepackage{gói}[năm/tháng/ngày]` của LaTeX |  |
| `\CalcScopeBegin` | Bắt đầu một phạm vi: đối tượng khai bên trong không lọt ra ngoài | lệnh chung | `\begin{CalcScope}[…]` |  |
| `\CalcScopeEnd` | Kết thúc phạm vi | lệnh chung | `\end{CalcScope}` |  |
| `\CalcSet`<br>`` \CalcSet{backend=l3fp} `` | Chọn backend (l3fp/lua), on-error (error/warning/silent), locale | lệnh chung | `\CalcSetup{khóa=giá trị}` |  |
| `\CalcSetLocale`<br>`` \CalcSetLocale{vi} `` | Chuẩn hóa dấu thập phân ,/. theo ngôn ngữ | lệnh chung | `\CalcSetup{locale=vi}` |  |
| `\CalcSetup`<br>`` \CalcSetup{backend=l3fp} `` | Chọn backend (l3fp/lua), on-error (error/warning/silent), locale | lệnh chung | giữ: `\CalcSetup{khóa=giá trị}` |  |
| `\CalcSetupPop` | Lưu/khôi phục ngăn xếp cấu hình (backend, on-error, locale) | lệnh chung | `\end{CalcScope}` |  |
| `\CalcSetupPush` | Lưu/khôi phục ngăn xếp cấu hình (backend, on-error, locale) | lệnh chung | `\begin{CalcScope}[khóa=giá trị]`: thiết lập chỉ có tác dụng trong môi trường |  |
| `\CalcVersion` | Tra cứu phiên bản/ngày phát hành và kiểm tra tương thích tối thiểu | đã bỏ | không giữ: số phiên bản và ngày có trong tệp log của LaTeX |  |
| `\CalcVersionDate` | Tra cứu phiên bản/ngày phát hành và kiểm tra tương thích tối thiểu | đã bỏ | không giữ: số phiên bản và ngày có trong tệp log của LaTeX |  |

### 2. Khai báo Hàm số & Đường cong

| Lệnh cũ | Công dụng | Gói hiện nay | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- | :--- | :--- |
| `\CalcAddBranch`<br>`` \CalcAddBranch{name=pw, cond={x>=0}, expr={x+1}} `` | Khai báo & thêm nhánh hàm nhiều công thức theo từng miền | mất | `\CalcDefineFunction{pieces}` |  |
| `\CalcNewAccumulation`<br>`` \CalcNewAccumulation{F}[of=g, x0=0, y0=0] `` | Tạo hàm tích phân tích lũy $f(x) = y_0 + \int_{x_0}^x g(t)\,dt$ | mất | `\CalcDefineFunction{integral-of, lower, start-value}` |  |
| `\CalcNewComposite`<br>`` \CalcNewComposite{h}[outer=v, inner=u] `` | Tạo hàm hợp f(u(x)) từ hai hàm đã khai báo | mất | `\CalcDefineFunction{compose}` |  |
| `\CalcNewConic`<br>`` \CalcNewConic{el}[type=ellipse, a=5, b=3, center={0,0}, axis=x] `` | Khai báo đường Conic (Elip, Hypebol, Parabol) | một phần: chỉ nhập bằng phương trình; mất tâm, bán trục, tham số tiêu | `\CalcDefineCurve{eq}` |  |
| `\CalcNewFunction`<br>`` \CalcNewFunction{f}[expr={x^3 - 3*x}] `` | Khai báo hàm số đại số/siêu việt vào bộ nhớ | một phần: mất nhiều tham số, tập xác định tự khai | `\CalcDefineFunction{expr, var, params, domain}` |  |
| `\CalcNewImplicit`<br>`` \CalcNewImplicit{circ}[eq={x^2 + y^2 - 4}] `` | Khai báo đường cong ẩn $F(x,y)=0$ (Marching Squares) | một phần: chỉ phương trình bậc hai | `\CalcDefineCurve{eq}` |  |
| `\CalcNewParametric`<br>`` \CalcNewParametric{cyc}[x={t - sin(t)}, y={1 - cos(t)}, t_range={0, 6.28318}] `` | Khai báo đường cong tham số $(x(t),y(t))$ và cực $r(\theta)$ | đủ: Curve x-expr, y-expr | `\CalcDefineCurve{x-expr, y-expr, domain}` |  |
| `\CalcNewPiecewise`<br>`` \CalcNewPiecewise{pw}[branches={{cond={x < 0}, expr={x^2 + 1}}, {cond={0 <= x <= 2}, expr={2*x - 1}}, {cond={x > 2}, expr={4/x + 1}}}] `` | Khai báo & thêm nhánh hàm nhiều công thức theo từng miền | mất | `\CalcDefineFunction{pieces}` |  |
| `\CalcNewPolar`<br>`` \CalcNewPolar{rose}[r={cos(3*t)}, theta_range={0, 3.14159}] `` | Khai báo đường cong tham số $(x(t),y(t))$ và cực $r(\theta)$ | mất | `\CalcDefineCurve{r-expr, domain}` |  |
| `\CalcNewPolyline`<br>`` \CalcNewPolyline{pl}[vertices={{0,0},{1,2},{2,0.5},{3,2.5}}] `` | Tạo hàm gấp khúc từng đoạn thẳng từ danh sách đỉnh | mất | `\CalcDefineFunction{points, interpolation=linear}` |  |
| `\CalcNewSpline`<br>`` \CalcNewSpline{sp}[knots={{0,0,0},{1,2,0},{2,0,1}}] `` | Tạo hàm trơn nội suy Hermite bậc 3 từ điểm và hệ số góc | mất | `\CalcDefineFunction{points, slopes, interpolation=cubic}` |  |
| `\CalcNewTransform`<br>`` \CalcNewTransform{g}[of=f, op=abs_y] `` | Tạo hàm trị tuyệt đối \lvert f(x)\rvert hoặc f(\lvert x\rvert) từ hàm gốc | mất | `\CalcDefineFunction{function, change}` |  |
| `\CalcSetParams`<br>`` \CalcSetParams{fp}{a=3} `` | Gán hoặc cập nhật giá trị tham số (như m=2) cho hàm | mất | đã thay: khóa params của `\CalcDefineFunction{expr, params}` |  |

### 3. Khảo sát Hàm số Cơ bản

| Lệnh cũ | Công dụng | Gói hiện nay | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- | :--- | :--- |
| `\CalcGetAsymptotes`<br>`` \CalcGetAsymptotes{asym}[func=r] `` | Tìm tiệm cận đứng, ngang, xiên và tâm đối xứng | đủ: Function | trường Function.asymptotes |  |
| `\CalcGetConcavity`<br>`` \CalcGetConcavity{conc}[func=f, range={-2,2}] `` | Xét khoảng lồi/lõm ($f''$) và nhận diện tính chẵn/lẻ | một phần: có điểm uốn, không có khoảng lồi lõm | trường Function.concavity, Function.inflections |  |
| `\CalcGetContinuity`<br>`` \CalcGetContinuity{pwc}[func=pw] `` | Kiểm tra liên tục (jump/removable) & đạo hàm 1 phía tại điểm nối | đủ: Function | trường Function.continuity |  |
| `\CalcGetCurvePath`<br>`` \CalcGetCurvePath{cp}[func=f, range={-2.5,2.5}, samples=50] `` | Sinh các nhánh tọa độ trơn để vẽ đồ thị (tự ngắt tại tiệm cận) | một phần: trường path, analysis | trường Curve.path |  |
| `\CalcGetDifferentiability`<br>`` \CalcGetDifferentiability{pwd}[func=pw] `` | Xét hàm nhiều công thức có đạo hàm tại điểm nối hay không | mất | trường Function.differentiability |  |
| `\CalcGetDomain`<br>`` \CalcGetDomain{dom}[func=r] `` | Tìm tập xác định và các điểm loại trừ/gián đoạn | đủ: Function | trường Function.domain |  |
| `\CalcGetLimit`<br>`` \CalcGetLimit{lim}[func=r, at=inf] `` | Tính giới hạn tại điểm hoặc $\pm\infty$ (`dir=+ \ | một phần: mất giới hạn một phía | `\CalcSolveCalculus{op=limit, function, at, side}` |  |
| `\CalcGetSpecialPoints`<br>`` \CalcGetSpecialPoints{sp}[func=f] `` | Tìm nghiệm $f(x)=0$, cực trị, điểm uốn và giao trục $Oy$ | một phần: nghiệm và cực trị | trường Function.roots, Function.extrema, Function.inflections |  |
| `\CalcGetSummary`<br>`` \CalcGetSummary{sum}[func=f] `` | Tóm tắt loại hàm, tính chẵn/lẻ và biểu thức đạo hàm $f'(x)$ | một phần: đọc từng trường | mọi trường của Function |  |
| `\CalcGetSymmetry`<br>`` \CalcGetSymmetry{sym}[func=f, range={-5,5}] `` | Xét tính chẵn lẻ, tuần hoàn, tâm và trục đối xứng | đủ: Function | trường Function.symmetry |  |
| `\CalcGetValueTable`<br>`` \CalcGetValueTable{vt}[func=h, x_list={-1,0,1,2}] `` | Lập bảng giá trị $(x, f(x))$ theo danh sách hoặc bước nhảy | mất | trường Function.value của `\CalcSolveFunction{expr, at}`; bảng vẽ bằng `\CalcDrawFunction{view=value-table}` |  |
| `\CalcGetVariationTable`<br>`` \CalcGetVariationTable{vt}[func=f] `` | Tính dữ liệu bảng biến thiên 3 hàng (kèm độ lồi/lõm nếu bật) | mất | `\CalcDrawFunction{view=variation-table}` |  |

### 4. Tiếp tuyến, Cực trị & Tương giao

| Lệnh cũ | Công dụng | Gói hiện nay | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- | :--- | :--- |
| `\CalcGetCurveIntersections`<br>`` \CalcGetCurveIntersections{ci}[f1=f1, f2=f2, range={-2.3,1.0}] `` | Tìm giao điểm 2 đường cong bất kỳ và quỹ đạo hàm ngược $f^{-1}$ | mất | `\CalcSolveCalculus{op=intersections, between, domain}` |  |
| `\CalcGetInverse`<br>`` \CalcGetInverse{inv}[func=g, range={0,2}] `` | Tìm hàm ngược trên một khoảng đơn điệu | mất | `\CalcDefineFunction{inverse-of}` |  |
| `\CalcGetLineRelation`<br>`` \CalcGetLineRelation{rel}[first=l1, second=l2] `` | Xét song song / cắt nhau / vuông góc giữa 2 đường thẳng | mất | `\CalcSolveCalculus{op=line-relation, between}`, trường Calculus.relation |  |
| `\CalcGetNormal`<br>`` \CalcGetNormal{norm}[func=f, at=2] `` | Pháp tuyến, diện tích mặt tròn xoay và trọng tâm hình phẳng | mất | `\CalcSolveCalculus{op=normal, function, at}` |  |
| `\CalcGetOptimum`<br>`` \CalcGetOptimum{opt}[func=f, range={-2,2}] `` | Tìm GTLN / GTNN trên đoạn đóng hoặc khoảng mở | mất | `\CalcSolveCalculus{op=optimum, function, lower, upper, goal}` |  |
| `\CalcGetTangents`<br>`` \CalcGetTangents{tan}[func=f, at={0}] `` | Tìm tiếp tuyến tại điểm, theo hệ số góc hoặc qua điểm ngoài | một phần: chỉ tại một điểm của đồ thị | `\CalcSolveCalculus{op=tangent, function, at}`, `\CalcSolveCalculus{op=tangent-through, function, through}`, `\CalcSolveCalculus{op=tangent-slope, function, slope}` |  |

### 5. Tích phân, Chuỗi, ODE & Tham số

| Lệnh cũ | Công dụng | Gói hiện nay | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- | :--- | :--- |
| `\CalcGetArcLength`<br>`` \CalcGetArcLength{arc}[func=u, from=0, to=1] `` | Tính độ dài cung cong (và diện tích mặt tròn xoay) | mất | `\CalcSolveCalculus{op=arc-length, function, lower, upper}` |  |
| `\CalcGetArea`<br>`` \CalcGetArea{reg}[upper=f1, lower=f2, from=-1, to=2] `` | Tính diện tích hình phẳng giữa hai đồ thị và biên tô màu | một phần: op=area là tích phân có dấu, không phải diện tích | `\CalcSolveCalculus{op=area, between, lower, upper}` |  |
| `\CalcGetCentroid`<br>`` \CalcGetCentroid{cen}[upper=u, from=-2, to=2] `` | Tính trọng tâm hình phẳng giới hạn bởi hai đồ thị | mất | `\CalcSolveCalculus{op=centroid, between, lower, upper}` |  |
| `\CalcGetConic`<br>`` \CalcGetConic{cinfo}[func=el] `` | Tính tiêu điểm, đỉnh, tâm sai, đường chuẩn và nhánh Conic | đủ: Curve eq | trường Curve.conic-type, Curve.center, Curve.foci |  |
| `\CalcGetKinematics`<br>`` \CalcGetKinematics{kin}[func=s, from=0, to=2] `` | Phân tích chuyển động $s-v-a$, quãng đường và tăng/giảm tốc | mất | `\CalcSolveCalculus{op=kinematics, function, at}` |  |
| `\CalcGetODE`<br>`` \CalcGetODE{ode}[func=odefn, x0=0, y0=1, step=0.2, steps=8, range={-1,2}, field={-1,2,8,8}] `` | Giải gần đúng phương trình vi phân bằng Euler & sinh trường hướng | đủ: ODE (Runge-Kutta bậc 4) | `\CalcSolveODE{eq, initial, upper, step-size, method=euler}` |  |
| `\CalcGetODERungeKutta`<br>`` \CalcGetODERungeKutta{rk}[rhs=oderhs, x0=0, y0=1, to=1, steps=4] `` | Giải ODE bậc 1 bằng phương pháp Runge-Kutta bậc 4 (RK4) | đủ: ODE (Runge-Kutta bậc 4) | `\CalcSolveODE{eq, initial, upper, step-size, method=rk4}` |  |
| `\CalcGetParamCondition`<br>`` \CalcGetParamCondition{pc}[func=rm, param=m, condition=vertical_asymptote_count, count=2] `` | Giải điều kiện tham số $m$ (đơn điệu, cực trị, tiệm cận...) | mất | mỗi loại điều kiện một giá trị `kind` của Condition; xem bảng giá trị `condition` |  |
| `\CalcGetParametricAnalysis`<br>`` \CalcGetParametricAnalysis{pa}[func=f, rhs={2,1}] `` | Biện luận số nghiệm phương trình $f(x) = \alpha m + \beta$ | một phần: trường path, analysis | `\CalcSolveCondition{kind=roots, function, rhs, param}`, trường Condition.cases |  |
| `\CalcGetRiemann`<br>`` \CalcGetRiemann{riem}[func=u, from=0, to=2, n=6, method=trapezoid] `` | Tính tổng Riemann (trái, phải, giữa, hình thang) và độ lệch | mất | `\CalcSolveCalculus{op=riemann, function, lower, upper, steps, sample}` |  |
| `\CalcGetSolid`<br>`` \CalcGetSolid{sol}[outer=u, axis={y=0}, from=0, to=4, sections=6] `` | Tính thể tích khối tròn xoay (đĩa, vòng đệm, vỏ trụ) & lát cắt | mất | `\CalcSolveCalculus{op=volume, between, lower, upper, axis, method}` |  |
| `\CalcGetSurfaceArea`<br>`` \CalcGetSurfaceArea{surf}[func=u, from=0, to=2] `` | Tính diện tích mặt tròn xoay | mất | `\CalcSolveCalculus{op=surface-area, function, lower, upper, axis}` |  |
| `\CalcGetTaylor`<br>`` \CalcGetTaylor{tay}[func=ex, at=0, order=3] `` | Khai triển đa thức Taylor/Maclaurin bậc $\le 15$ và sai số Lagrange | đủ: Calculus op | `\CalcSolveCalculus{op=taylor, function, at, order}` |  |
| `\CalcQuerySolutionsAt`<br>`` \CalcQuerySolutionsAt{f}{0}[\nsol] `` | Đếm nhanh số nghiệm của $f(x) = m$ tại một giá trị $m$ cụ thể | mất | trường Calculus.count của `\CalcSolveCalculus{op=intersections, between}` |  |

### 6. Truy xuất, Định dạng & Payload

| Lệnh cũ | Công dụng | Gói hiện nay | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- | :--- | :--- |
| `\CalcCountRecords`<br>`` \CalcCountRecords{sp}{extrema}[\nExt] `` | Đếm số lượng bản ghi trong danh sách | mất | đã thay: `\CalcVal{f.extrema.count}`; mọi trường danh sách đều có count |  |
| `\CalcExportTable`<br>`` \CalcExportTable { pwc } { junctions } [ cols = { x_display , kind } ] `` | Tự động dựng bảng tabular từ danh sách bản ghi | mất | đã thay: `\CalcExport{format=csv}`, `\CalcExport{format=json}` |  |
| `\CalcField`<br>`` \CalcField{x_display} `` | Đọc nhanh trường của bản ghi hiện tại (không cần #1) | lệnh chung | `\CalcVal{f.extrema.1}`: đọc từng phần tử của trường danh sách theo số thứ tự |  |
| `\CalcFormatNumber`<br>`` \CalcFormatNumber{3.14159} `` | Định dạng số theo Locale và in \left\{\begin{array}...\end{array}\right. | lệnh chung | `\CalcPrint{from=id.trường, form, decimals}`; số viết theo `locale` |  |
| `\CalcGet`<br>`` \CalcGet{opt.max_display}[into=\Mval] `` | Đọc giá trị chuỗi của trường (in trực tiếp hoặc lưu \m) | lệnh chung | giữ: `\CalcGet{from=id.trường, into=\tên}` |  |
| `\CalcGetFP`<br>`` \CalcGetFP{opt}{max_val}[\Mfp] `` | Đọc giá trị số thập phân thuần túy (không ký hiệu khoa học) | một phần: trường value | trường Function.value của `\CalcSolveFunction{expr, at}`; bảng vẽ bằng `\CalcDrawFunction{view=value-table}` |  |
| `\CalcPrint`<br>`` \CalcPrint[digits=2]{opt.max_val} `` | In giá trị một trường theo dạng số đã chọn | lệnh chung | giữ: `\CalcPrint{from=id.trường, form, decimals}` |  |
| `\CalcPrintPiecewise`<br>`` \CalcPrintPiecewise{pw} `` | In hàm nhiều công thức dưới dạng hệ ngoặc nhọn | đã bỏ | `\CalcPrint{from=f.expr}`: hàm nhiều nhánh tự in thành hệ ngoặc nhọn |  |
| `\CalcRecordGet`<br>`` \CalcRecordGet{#1}{x_display}[\rx] `` | Đọc trường của bản ghi #1 bên trong vòng lặp | lệnh chung | `\CalcVal{f.extrema.1}`: đọc từng phần tử của trường danh sách theo số thứ tự |  |
| `\CalcVal`<br>`` \CalcVal{sum.derivative_tex} `` | Đọc giá trị một trường, dùng được trong biểu thức | lệnh chung | giữ: `\CalcVal{id.trường}` |  |
| `\CalcValStrict`<br>`` \CalcValStrict{opt.max_val} `` | Đọc giá trị một trường, báo lỗi khi không có | lệnh chung | đã thay: `\CalcVal`, luôn báo lỗi khi tên hoặc trường không có |  |

### 7. Vẽ Tổng hợp, Khung nhìn & Hệ trục

| Lệnh cũ | Công dụng | Gói hiện nay | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- | :--- | :--- |
| `\CalcDraw`<br>`` \CalcDraw{funcs={f,g}, range={-2,2}, width=7cm, height=4.2cm, theme=sgk-vietnam} `` | Lệnh một chạm hoàn chỉnh: Data $\to$ Viewport $\to$ Theme $\to$ Draw | một phần: tự vẽ theo kết quả, không chọn được từng lớp | `\CalcDrawFunction{view=graph}`; nhiều đồ thị thì đặt trong TCFigure |  |
| `\CalcDrawAxes` | Vẽ lưới tọa độ, trục $Ox/Oy$, và vạch chia theo viewport hiện hành | một phần: tự vẽ theo kết quả, không chọn được từng lớp | `\begin{TCFigure}[axes, ticks, axis-labels]` |  |
| `\CalcDrawSubplots`<br>`` \CalcDrawSubplots[cols=2]{{\CalcDraw{funcs={f}, range={-2,2}, width=5.2cm, height=3.6cm, theme=sgk-vietnam}}{\CalcDraw{funcs={g}, range={-2,2}, width=5.2cm, height=3… `` | Sắp xếp lưới nhiều đồ thị đồng bộ | mất | nhiều TCFigure đặt cạnh nhau bằng bảng của LaTeX |  |
| `\CalcExportCoords`<br>`` \CalcExportCoords{{0}{0}{1}{1}{2}{4}}[\mycoords] `` | Chuyển chuỗi {x}{y}... thành (x,y) (x,y)... cho TikZ | mất | `\CalcExport{format=tikz}` |  |
| `\CalcLegend`<br>`` \CalcLegend[north east]{$f(x)=x^3-3x$} `` | Vẽ đường gióng cực trị xuống $Ox, Oy$ và hộp chú giải theo Theme | mất | khóa legend của TCFigure |  |
| `\CalcViewport`<br>`` \CalcViewport{xmin=-2, xmax=2, ymin=-3, ymax=3, width=6.5cm, height=4cm} `` | Auto-scaling khung width x height (cm) & Nice Ticks (auto/pi) | mất | `\begin{TCFigure}[window]` |  |
| `\CalcViewportFit`<br>`` \CalcViewportFit{cp}[width=6.5cm, height=4cm] `` | Auto-scaling khung width x height (cm) & Nice Ticks (auto/pi) | mất | mặc định của TCFigure: tự tính khung |  |

### 8. Vẽ Đường cong, Tiệm cận & Tiếp tuyến

| Lệnh cũ | Công dụng | Gói hiện nay | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- | :--- | :--- |
| `\CalcDrawAsymptotes`<br>`` \CalcDrawAsymptotes{asym}[xmin=-3, xmax=5, ymin=-6, ymax=6]{dashed, red} `` | Vẽ tiệm cận đứng/ngang/xiên tự động cắt theo khung (Liang-Barsky) | một phần: tự vẽ theo kết quả, không chọn được từng lớp | `\CalcDrawFunction{show}`, giá trị asymptotes |  |
| `\CalcDrawCurves`<br>`` \CalcDrawCurves{cp}[thick, blue] `` | Vẽ toàn bộ các nhánh đồ thị từ kết quả CurvePath | một phần: tự vẽ theo kết quả, không chọn được từng lớp | `\CalcDrawFunction{view=graph}`; nhiều đồ thị thì đặt trong TCFigure |  |
| `\CalcDrawTangents`<br>`` \CalcDrawTangents{tan}[xmin=-2, xmax=2, ymin=-3, ymax=3]{thick, red} `` | Vẽ tiếp tuyến cắt theo khung, tùy chọn chấm tiếp điểm (dot) | một phần: tự vẽ theo kết quả, không chọn được từng lớp | `\CalcDrawFunction{tangents-at}` |  |

### 9. Vẽ Điểm, Nhãn & Đường gióng

| Lệnh cũ | Công dụng | Gói hiện nay | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- | :--- | :--- |
| `\CalcDrawEndpoints`<br>`` \CalcDrawEndpoints{cp}{fill=blue} `` | Vẽ chấm đặc/rỗng tại đầu mút nhánh của hàm nhiều công thức | mất | `\CalcDrawFunction{show}`, giá trị endpoints |  |
| `\CalcDrawLabelPoints`<br>`` \CalcDrawLabelPoints{sp}{black} `` | Tự động gán nhãn cực trị/nghiệm/điểm uốn kèm chọn vị trí tránh đè | mất | `\CalcDrawFunction{labels}` |  |
| `\CalcDrawProjections`<br>`` \CalcDrawProjections{sp}{dashed, gray} `` | Vẽ đường gióng cực trị xuống $Ox, Oy$ và hộp chú giải theo Theme | mất | `\CalcDrawFunction{show}`, giá trị projections |  |
| `\CalcDrawSpecialPoints`<br>`` \CalcDrawSpecialPoints{sp}[fill=red] `` | Đánh dấu điểm cực trị, nghiệm, điểm uốn từ SpecialPoints | một phần: tự vẽ theo kết quả, không chọn được từng lớp | `\CalcDrawFunction{show}`, giá trị roots, extrema, inflections |  |

### 10. Vẽ Miền Tích phân, ODE & Khối 3D

| Lệnh cũ | Công dụng | Gói hiện nay | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- | :--- | :--- |
| `\CalcDrawODE`<br>`` \CalcDrawODE{ode}[thick, blue][gray] `` | Vẽ đường nghiệm Euler/RK4 và lưới trường hướng từ ODE | đủ: ODE (Runge-Kutta bậc 4) | `\CalcDrawODE{show}` |  |
| `\CalcDrawRegion`<br>`` \CalcDrawRegion{reg}[fill=blue!20] `` | Tô miền diện tích hình phẳng từ kết quả Area | một phần: tự vẽ theo kết quả, không chọn được từng lớp | `\CalcDrawFunction{between, fill}` |  |
| `\CalcDrawRiemann`<br>`` \CalcDrawRiemann{riem}[fill=teal!25, draw=teal] `` | Vẽ các hình chữ nhật/hình thang từ kết quả Riemann | mất | `\CalcDrawFunction{partition}` |  |
| `\CalcDrawSolid`<br>`` \CalcDrawSolid{sol}[azimuth=40, elevation=0.45, scale=0.85] `` | Vẽ khối tròn xoay 3D một chạm và mặt cong $z=f(x,y)$ | mất | `\CalcDrawSurface{between, lower, upper, axis}` |  |
| `\CalcDrawSurface`<br>`` \CalcDrawSurface{expr={x^2 - y^2}, grid=5, scale=0.6} `` | Vẽ khối tròn xoay 3D một chạm và mặt cong $z=f(x,y)$ | mất | `\CalcDrawSurface{expr, domain, steps}`; góc nhìn là khóa camera của TCFigure |  |

### 11. Bảng Biến Thiên

| Lệnh cũ | Công dụng | Gói hiện nay | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- | :--- | :--- |
| `\CalcTkzTab`<br>`` \CalcTkzTab{vt} `` | Vẽ bảng biến thiên hoàn chỉnh bằng tkz-tab | mất | `\CalcDrawFunction{view=variation-table}` |  |
| `\CalcTkzTabSign`<br>`` \CalcTkzTabSign{vt} `` | Dựng bảng xét dấu 2 dòng gọn nhẹ cho lớp 10 (đồng bộ theme từ \CalcTheme) | mất | `\CalcDrawFunction{view=sign-table}` |  |

### 13. Xuất JSON

| Lệnh cũ | Công dụng | Gói hiện nay | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- | :--- | :--- |
| `\CalcJsonEncode`<br>`` \CalcJsonEncode{opt} `` | Mã hóa gói kết quả thành chuỗi JSON | mất | đã thay: `\CalcExport{format=json}` |  |
| `\CalcJsonExportAll`<br>`` \CalcJsonExportAll{ fastcalc-030-all.json } `` | Xuất toàn bộ đối tượng đã khai báo trong tài liệu ra tệp JSON | mất | đã thay: `\CalcExport{format=csv}`, `\CalcExport{format=json}` |  |

### 14. Hệ thống Theme

| Lệnh cũ | Công dụng | Gói hiện nay | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- | :--- | :--- |
| `\CalcDefineTheme`<br>`` \CalcDefineTheme{custom_test}{grid={dotted, gray}} `` | Định nghĩa theme mới (kế thừa từ , mặc định sgk-vietnam) | lệnh chung | `\TCDefineTheme`, chung cho mọi gói |  |
| `\CalcTheme`<br>`` \CalcTheme{sgk-vietnam} `` | Kích hoạt theme chuẩn (cục bộ hoặc toàn cục *) | lệnh chung | `\TCTheme{name=…, for=…}`, chung cho mọi gói |  |
| `\CalcThemeStyle`<br>`` \CalcThemeStyle{primary} `` | Lệnh expandable trả về chuỗi style TikZ của trong theme hiện hành | lệnh chung | `\TCToken{…}` để lấy một màu hoặc nét của theme |  |

## 2. Từng khóa cũ

Một họ khóa là một bảng khóa trong mã gói cũ; nhiều lệnh có thể dùng chung một họ. Khóa có gạch dưới và gạch ngang là một.

### Họ khóa `function`

Dùng ở: `\CalcNewFunction`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `domain` | `domain` |  |
| `expr` | `expr` |  |
| `name` | `id` |  |
| `params` | `params` |  |
| `var` | `var` |  |

### Họ khóa `pw_branch`

Dùng ở: `\CalcAddBranch`, `\CalcNewPiecewise`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `cond` | phần sau dấu hai chấm của `pieces` |  |
| `expr` | phần trước dấu hai chấm của `pieces` |  |

### Họ khóa `fmt`

Dùng ở: `\CalcFormatNumber`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `decimals`, `digits` | `decimals` |  |
| `locale` | `locale` |  |

### Họ khóa `exptbl`

Dùng ở: `\CalcExportTable`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `cols`, `headers` | không giữ: chọn cột khi đọc tệp csv đã xuất |  |

### Họ khóa `calcget`

Dùng ở: `\CalcGet`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `into` | `\CalcGet` với `into` |  |

### Họ khóa `get`

Dùng ở: `\CalcGetArcLength`, `\CalcGetArea`, `\CalcGetAsymptotes`, `\CalcGetConic`, `\CalcGetContinuity`, `\CalcGetCurvePath`, `\CalcGetDifferentiability`, `\CalcGetDomain`, `\CalcGetKinematics`, `\CalcGetLineRelation`, `\CalcGetODE`, `\CalcGetOptimum`, `\CalcGetParamCondition`, `\CalcGetParametricAnalysis`, `\CalcGetRiemann`, `\CalcGetSolid`, `\CalcGetSpecialPoints`, `\CalcGetSummary`, `\CalcGetTangents`, `\CalcGetTaylor`, `\CalcGetValueTable`, `\CalcGetVariationTable`, `\CalcTkzTab`, `\CalcTkzTabSign`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `adaptive`, `samples` | không giữ: gói tự chọn số điểm lấy mẫu |  |
| `at` | `at` |  |
| `axis` | `axis` |  |
| `closed` | viết ở `domain`: ngoặc vuông là lấy mút, ngoặc tròn là không |  |
| `condition` | `kind` của Condition |  |
| `count` | `count` |  |
| `direction` | `trend` |  |
| `domain-crop`, `on`, `range` | `domain` |  |
| `field` | `show`: giá trị `field`; khung là `window` |  |
| `first`, `inner`, `lower`, `outer`, `second`, `upper`, `with` | `between` |  |
| `from` | `lower` |  |
| `func` | `function` |  |
| `method` | `method`; kiểu tổng Riemann là `sample` |  |
| `n` | `steps` |  |
| `order` | `order` |  |
| `param` | `param` |  |
| `radius` | không giữ: phần dư Taylor tính theo khoảng đang xét |  |
| `relation` | `relation` |  |
| `rhs` | `rhs`; với phương trình vi phân là vế phải của `eq` |  |
| `sections` | `slices` |  |
| `shape` | `triangle-shape`, `extrema-sides` |  |
| `slope` | `slope` |  |
| `step` | `step-size`; với bảng giá trị thì viết danh sách ở `at` |  |
| `steps` | `step-size`: bằng độ dài đoạn chia cho số bước |  |
| `surface` | `\CalcSolveCalculus{op=surface-area, function, lower, upper}` |  |
| `through` | `through` |  |
| `to` | `upper` |  |
| `value` | `value` |  |
| `with-concavity` | không giữ: bảng biến thiên có hàng lồi lõm khi `show`: giá trị `concavity` |  |
| `x-list` | `at`: nhận một danh sách giá trị |  |
| `x0`, `y0` | `initial` |  |
| `y-clip` | `window` của khung hình |  |

### Họ khóa `newobj`

Dùng ở: `\CalcNewComposite`, `\CalcNewTransform`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `inner`, `outer` | `compose`: hàm ngoài viết trước |  |
| `name` | `id` |  |
| `of` | `function` |  |
| `op` | `change` |  |

### Họ khóa `shape`

Dùng ở: `\CalcNewAccumulation`, `\CalcNewPolyline`, `\CalcNewSpline`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `knots` | `points` và `slopes` |  |
| `name` | `id` |  |
| `of` | `integral-of` |  |
| `vertices` | `points` |  |
| `x0` | `lower` |  |
| `y0` | `start-value` |  |

### Họ khóa `pw`

Dùng ở: `\CalcAddBranch`, `\CalcNewPiecewise`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `branches` | `pieces` |  |
| `cond` | phần sau dấu hai chấm của `pieces` |  |
| `expr` | phần trước dấu hai chấm của `pieces` |  |
| `func` | không giữ: nhánh nào cũng khai ngay trong `pieces` |  |
| `name` | `id` |  |

### Họ khóa `fastcalc`

Dùng ở: `\CalcLoud`, `\CalcPrintPiecewise`, `\CalcQuiet`, `\CalcRecordGet`, `\CalcRequireVersion`, `\CalcSet`, `\CalcSetLocale`, `\CalcSetup`, `\CalcValStrict`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `backend`, `eval-engine` | không giữ: gói tự chọn cách tính, không để người viết chọn |  |
| `locale` | `locale` |  |
| `on-error` | `on-error` |  |

### Họ khóa `w2`

Dùng ở: `\CalcGetCurveIntersections`, `\CalcGetLimit`, `\CalcGetNormal`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `at` | `at` |  |
| `dir` | `side`; vô cực viết thẳng ở `at` |  |
| `f1`, `f2` | `between` |  |
| `func` | `function` |  |
| `range` | `domain` |  |

### Họ khóa `wiii`

Dùng ở: `\CalcGetConcavity`, `\CalcGetODERungeKutta`, `\CalcGetSurfaceArea`, `\CalcGetSymmetry`, `\CalcNewParametric`, `\CalcNewPolar`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `from` | `lower` |  |
| `func` | `function` |  |
| `name` | `id` |  |
| `r` | `r-expr` |  |
| `range`, `t-range`, `theta-range` | `domain` |  |
| `rhs` | `rhs`; với phương trình vi phân là vế phải của `eq` |  |
| `steps` | `step-size`: bằng độ dài đoạn chia cho số bước |  |
| `to` | `upper` |  |
| `x` | `x-expr` |  |
| `x0`, `y0` | `initial` |  |
| `y` | `y-expr` |  |

### Họ khóa `wiv`

Dùng ở: `\CalcGetCentroid`, `\CalcGetInverse`, `\CalcNewImplicit`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `eq` | `eq` |  |
| `from` | `lower` |  |
| `func` | `function` |  |
| `lower`, `upper` | `between` |  |
| `name` | `id` |  |
| `range` | `domain` |  |
| `to` | `upper` |  |

### Họ khóa `paramcond`

Dùng ở: `\CalcGetParamCondition`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `count` | `count` |  |
| `direction` | `trend` |  |
| `on` | `domain` |  |
| `relation` | `relation` |  |
| `shape` | `triangle-shape`, `extrema-sides` |  |
| `value` | `value` |  |

### Họ khóa `conic`

Dùng ở: `\CalcNewConic`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `a`, `axis`, `b`, `center`, `p`, `type` | viết thẳng phương trình ở `eq`; dựng theo bán trục hay tham số tiêu thì dùng `\GeoSolveConic` |  |
| `name` | `id` |  |

### Họ khóa `tkz_sign`

Dùng ở: `\CalcTkzTabSign`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `row-label` | `labels` |  |

### Họ khóa `theme_def`

Dùng ở: `\CalcDefineTheme`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `asymptote`, `axes`, `axis`, `curve-primary`, `curve-secondary`, `fill`, `grid`, `label`, `point`, `primary`, `region`, `secondary` | tên vai trò màu và nét trong `\TCDefineTheme` |  |
| `canvas`, `show-background` | màu nền lấy từ `theme` |  |

### Họ khóa `viewport`

Dùng ở: `\CalcViewport`, `\CalcViewportFit`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `grid` | `grid` |  |
| `height` | `figure-height` |  |
| `ticks`, `xticks`, `yticks` | `ticks` |  |
| `width` | `figure-width` |  |
| `x-mode` | `ticks`: viết bước chia theo pi, ví dụ pi/2 |  |
| `xlabel`, `ylabel` | `axis-labels` |  |
| `xmax`, `xmin`, `y-clip`, `ymax`, `ymin` | `window` |  |
| `ypad` | `padding` |  |

### Họ khóa `tikz`

Dùng ở: `\CalcDraw`, `\CalcDrawAsymptotes`, `\CalcDrawLabelPoints`, `\CalcDrawTangents`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `dot` | `show`: giá trị `tangent-points` |  |
| `extrema` | `show`: giá trị `extrema` |  |
| `format` | `form` |  |
| `inflections` | `show`: giá trị `inflections` |  |
| `xmax`, `xmin`, `ymax`, `ymin` | `window` |  |
| `zeros` | `show`: giá trị `roots` |  |

### Họ khóa `plot`

Dùng ở: `\CalcDraw`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `asymptotes` | `show`: giá trị `asymptotes` |  |
| `curves`, `func` | `id` của hàm cần vẽ |  |
| `endpoints` | `show`: giá trị `endpoints` |  |
| `funcs`, `secondary` | mỗi hàm một `\CalcDrawFunction` trong cùng TCFigure |  |
| `implicit`, `parametric`, `polar` | `\CalcDrawCurve` |  |
| `inflections`, `points`, `zeros` | `show`: giá trị `roots`, `extrema`, `inflections` |  |
| `labels` | `labels` |  |
| `legend` | `legend` |  |
| `projections` | `show`: giá trị `projections` |  |
| `range`, `y-clip` | `window` |  |
| `region` | `between` và `fill` |  |
| `riemann` | `partition` |  |
| `samples` | không giữ: gói tự chọn số điểm lấy mẫu |  |
| `tangent-dot` | `show`: giá trị `tangent-points` |  |
| `tangents` | `tangents-at` |  |
| `theme` | `theme` |  |
| `title` | `title` |  |

### Họ khóa `subplots`

Dùng ở: `\CalcDrawSubplots`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `cols` | không giữ: xếp nhiều hình bằng bảng của LaTeX |  |

### Họ khóa `solid3d`

Dùng ở: `\CalcDrawSolid`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `angle`, `azimuth`, `depth`, `elevation`, `scale` | `camera` |  |
| `color` | `style` |  |

### Họ khóa `surface`

Dùng ở: `\CalcDrawSurface`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `color` | `style` |  |
| `expr` | `expr` |  |
| `grid` | `steps` |  |
| `scale` | `camera` |  |
| `xmax`, `xmin`, `ymax`, `ymin` | `domain` |  |

## 3. Giá trị lựa chọn cũ

### `method` tính thể tích

| Giá trị cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `disk` | `method=disk` |  |
| `section` | `method=section` |  |
| `shell` | `method=shell` |  |
| `washer` | `method=washer` |  |

### Kiểu tổng Riemann

| Giá trị cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `left` | `sample=left` |  |
| `midpoint` | `sample=midpoint` |  |
| `right` | `sample=right` |  |
| `trapezoid` | `sample=trapezoid` |  |

### `relation` khi so sánh

| Giá trị cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `eq`, `ge`, `gt`, `le`, `lt`, `ne` | không giữ tên chữ: viết thẳng dấu so sánh trong điều kiện, ví dụ x >= 0 |  |

### `op` của `\CalcNewTransform`

| Giá trị cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `abs_x` | `change`: viết f(abs(x)) |  |
| `abs_y` | `change`: viết abs(f(x)) |  |

### `direction` của điều kiện tham số

| Giá trị cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `decreasing` | `trend=decreasing` |  |
| `increasing` | `trend=increasing` |  |

### `shape` của điều kiện tham số

| Giá trị cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `angle` | `triangle-shape=angle`, số đo ở `value` |  |
| `area` | `triangle-shape=area`, diện tích ở `value` |  |
| `both_negative` | `extrema-sides=both-negative` |  |
| `both_positive` | `extrema-sides=both-positive` |  |
| `circumradius` | `triangle-shape=circumradius`, bán kính ở `value` |  |
| `equilateral` | `triangle-shape=equilateral` |  |
| `opposite_sides` | `extrema-sides=opposite` |  |
| `right_isosceles` | `triangle-shape=right-isosceles` |  |

### `relation` của điều kiện tham số

| Giá trị cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `abs_diff` | `relation=distance` |  |
| `sum_squares` | `relation=sum-of-squares` |  |

### Loại điều kiện của `\CalcGetParamCondition`

| Giá trị cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `asymptote_rectangle_area` | `\CalcSolveCondition{kind=asymptote-area, function, param, value}` |  |
| `extrema_count` | `\CalcSolveCondition{kind=extrema, function, param, count}` |  |
| `extrema_position` | `\CalcSolveCondition{kind=extrema-position, function, param, extrema-sides}` |  |
| `extrema_relation` | `\CalcSolveCondition{kind=extrema-relation, function, param, relation, value}` |  |
| `extrema_triangle` | `\CalcSolveCondition{kind=extrema-triangle, function, param, triangle-shape}` |  |
| `monotone_on_R` | `\CalcSolveCondition{kind=monotonic, function, param, trend}` |  |
| `monotone_on_domain` | `\CalcSolveCondition{kind=monotonic, function, param, trend}`: không ghi `domain` thì xét trên tập xác định |  |
| `monotone_on_interval` | `\CalcSolveCondition{kind=monotonic, function, param, domain, trend}` |  |
| `vertical_asymptote_count` | `\CalcSolveCondition{kind=asymptotes, function, param, count}` |  |

### `type` của `\CalcNewConic`

| Giá trị cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `ellipse`, `hyperbola`, `parabola` | viết phương trình ở `eq`; gói tự nhận dạng, đọc ở trường Curve.conic-type |  |

### `axis` của `\CalcNewConic`

| Giá trị cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `x`, `y` | theo phương trình ở `eq` |  |

### `closed`

| Giá trị cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `left`, `right`, `true` | viết ở `domain`: ngoặc vuông là lấy mút, ngoặc tròn là không |  |

### khóa `locale`

| Giá trị cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `en` | `locale=en` |  |
| `vi` | `locale=vi` |  |

### khóa `eval-engine`

| Giá trị cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `l3fp`, `lua` | không giữ: gói tự chọn cách tính |  |

### khóa `backend`

| Giá trị cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `l3fp`, `lua` | không giữ: gói tự chọn cách tính |  |

### khóa `on-error`

| Giá trị cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `error` | `on-error=error` |  |
| `silent` | `on-error=silent` |  |
| `warning` | `on-error=warning` |  |

## 4. Trường kết quả cũ

Các trường được đọc trong bài test và tài liệu của gói cũ. `N` là một số bất kỳ.

| Trường cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `a`, `b` | trường Curve.axes; hệ số của tiệm cận xiên có trong Function.asymptotes |  |
| `a-sign`, `state`, `v-sign` | trường Calculus.speeding-up, Calculus.slowing-down |  |
| `acceleration-func` | trường Calculus.acceleration |  |
| `area`, `sum`, `surface`, `volume` | trường Calculus.result |  |
| `at`, `points`, `x`, `x-max`, `x-min`, `x0`, `y`, `y0` | trường Calculus.points; với hàm là Function.roots, Function.extrema |  |
| `attained` | không giữ riêng: không đạt thì trường Calculus.result báo không có |  |
| `axis` | trường Curve.axes; trục đối xứng của hàm là Function.symmetry |  |
| `branches` | trường Function.expr |  |
| `c` | trường Curve.foci |  |
| `center`, `center-x`, `center-y` | trường Function.center, Curve.center; trọng tâm là Calculus.points |  |
| `class`, `func-class` | trường Function.func-class |  |
| `closed-from`, `closed-to`, `end-left`, `end-right` | có trong Function.domain, Function.concavity: khoảng viết kèm ngoặc |  |
| `concavity`, `fprime-sign`, `sign` | trường Function.concavity, Function.signs |  |
| `condition` | trường Condition.condition |  |
| `conic-type` | trường Curve.conic-type |  |
| `continuity`, `left-limit`, `limit-left`, `limit-right`, `right-limit` | trường Function.continuity |  |
| `count`, `num-solutions` | trường Function.root-count, Calculus.count |  |
| `derivative` | trường Function.derivative |  |
| `dir`, `side` | `side` |  |
| `displacement` | trường Calculus.displacement |  |
| `distance` | trường Calculus.distance |  |
| `domain` | trường Function.domain |  |
| `e` | trường Curve.eccentricity |  |
| `eq` | trường Calculus.line |  |
| `error-bound` | trường Calculus.error |  |
| `exact`, `pi-coefficient` | không giữ riêng: `\CalcPrint{from, form}` in dạng đúng, kể cả bội của pi |  |
| `fprime-state`, `monotonicity` | trường Function.monotonic |  |
| `has-surface` | không giữ: diện tích mặt là phép riêng `surface-area` |  |
| `intercept`, `y-intercept` | trường Function.intercept |  |
| `is-inflection` | trường Function.inflections |  |
| `kind`, `type` | trường chung `type` |  |
| `knots` | trường Curve.path |  |
| `left-deriv`, `node-type`, `right-deriv` | trường Function.differentiability |  |
| `lower`, `mode`, `of`, `order`, `upper` | không giữ: là khóa người viết đã nhập |  |
| `max`, `min` | trường Calculus.result của `optimum`, `goal=max` hoặc `goal=min`; hai đầu khoảng thì đọc ở Function.domain, Condition.intervals |  |
| `max-closed`, `min-closed` | có trong Function.domain, Condition.intervals: khoảng viết kèm ngoặc |  |
| `p`, `q` | trường Calculus.slices: hai bán kính của mỗi lát cắt; tham số tiêu của conic là trường của `\GeoSolveConic` |  |
| `parity` | trường Function.symmetry; nghiệm bội chẵn hay lẻ có trong Function.roots |  |
| `period` | trường Function.period |  |
| `perpendicular`, `relation` | trường Calculus.relation |  |
| `poly-expr` | trường Calculus.expr |  |
| `radius` | không giữ: bán kính hội tụ không dùng ở phổ thông |  |
| `range-max` | trường Calculus.range-max |  |
| `range-min` | trường Calculus.range-min |  |
| `slope` | có trong Calculus.line của tiếp tuyến, pháp tuyến; trường hướng vẽ bằng `\CalcDrawODE` |  |
| `steps` | trường ODE.points |  |
| `turning-count` | trường Function.turning-count |  |
| `val` | trường Function.value |  |
| `velocity-func` | trường Calculus.velocity |  |
| `y-left`, `y-right` | trường Calculus.points của `riemann` |  |

## 5. Gói hiện nay

### `Function`: `\CalcDefineFunction`, `\CalcSolveFunction`, `\CalcDrawFunction`

| Loại | Hiện nay | Chuẩn mới |
| :--- | :--- | :--- |
| nhập | `expr` | giữ |
| nhập | `range-spec` | `domain` |
| nhập | `param` | `params` |
| trường | `value`, `domain`, `symmetry`, `continuity`, `roots`, `extrema`, `asymptotes` | giữ |

### `Calculus`: `\CalcDefineCalculus`, `\CalcSolveCalculus`, `\CalcDrawCalculus`

| Loại | Hiện nay | Chuẩn mới |
| :--- | :--- | :--- |
| nhập | `func` | `function` |
| nhập | `op`, `order` | giữ |
| nhập | `eval-at` | `at` |
| nhập | `lower-bound` | `lower` |
| nhập | `upper-bound` | `upper` |
| trường | `result`, `expr`, `points`, `line` | giữ |
| trường | `inflections` | trường Function.inflections |

### `Curve`: `\CalcDefineCurve`, `\CalcSolveCurve`, `\CalcDrawCurve`

| Loại | Hiện nay | Chuẩn mới |
| :--- | :--- | :--- |
| nhập | `eq`, `x-expr`, `y-expr` | giữ |
| nhập | `t-range` | `domain` |
| trường | `path`, `conic-type`, `analysis` | giữ |

### `ODE`: `\CalcDefineODE`, `\CalcSolveODE`, `\CalcDrawODE`

| Loại | Hiện nay | Chuẩn mới |
| :--- | :--- | :--- |
| nhập | `eq`, `step-size` | giữ |
| nhập | `init-point` | `initial` |
| nhập | `lower-bound` | hoành độ của `initial` |
| nhập | `upper-bound` | `upper` |
| trường | `points`, `final-value`, `status` | giữ |

## 6. Lệnh của chuẩn mới

Kiểu nhập, khóa, trường của từng đối tượng: [phụ lục B](../phu-luc-b_doi-tuong.md#fastfunc). Ngoài ra mọi gói có `\CalcSetup`, `CalcScope`, `\CalcVal`, `\CalcGet`, `\CalcPrint`, `\CalcClear`, `\CalcShow`, `\CalcExport`.

| Lệnh | Nghĩa | Kiểu nhập | Khóa | Trường | Gói hiện nay |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `\CalcDefineFunction`, `\CalcSolveFunction`, `\CalcDrawFunction` | Hàm một biến và khảo sát | 7 | 16 | 23 | có, sẽ mở rộng |
| `\CalcDefineCalculus`, `\CalcSolveCalculus`, `\CalcDrawCalculus` | Một phép tính giải tích trên hàm | 18 | 17 | 18 | có, sẽ mở rộng |
| `\CalcDefineCurve`, `\CalcSolveCurve`, `\CalcDrawCurve` | Đường cong phẳng không phải đồ thị hàm | 3 | 5 | 10 | có, sẽ mở rộng |
| `\CalcDefineODE`, `\CalcSolveODE`, `\CalcDrawODE` | Phương trình vi phân cấp một, nghiệm số | 1 | 5 | 3 | có, sẽ mở rộng |
| `\CalcDefineCondition`, `\CalcSolveCondition`, `\CalcDrawCondition` | Điều kiện của tham số để hàm có tính chất cho trước | 9 | 12 | 3 | **mới** |
| `\CalcDefineSurface`, `\CalcSolveSurface`, `\CalcDrawSurface` | Mặt cong và khối tròn xoay để vẽ | 2 | 7 | 1 | **mới** |
