# `fastlinalg`: gói cũ, gói hiện nay, chuẩn mới

Sinh bằng `python3 docs/design/design-001/kiem.py`; sửa ở `cach-viet-moi.txt` và `goi/*.map`, không sửa tay tệp này. Ghi `bỏ` hoặc ý kiến vào cột *Bạn quyết*; để trống là đồng ý.

| Phần | Số lượng |
| :--- | :--- |
| 1. Lệnh cũ | 38: 34 có cách viết mới, 2 đã có cách khác thay, 2 đề nghị không khôi phục |
| 2. Khóa cũ, đếm theo từng họ | 86 |
| 3. Giá trị lựa chọn cũ | 44 |
| 4. Trường kết quả cũ | 28 |
| 5. Gói hiện nay | 5 đối tượng, 13 lệnh, 27 khóa, 42 trường |
| 6. Chuẩn mới | 5 đối tượng |

## 1. Từng lệnh cũ

Dòng thứ hai trong ô đầu là một lời gọi thật ở tài liệu hoặc bài test cũ; không có thì là chữ ký.

### 1. Cấu hình, Phiên bản & Phạm vi

| Lệnh cũ | Công dụng | Gói hiện nay | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- | :--- | :--- |
| `\LPClearWorkspace` | Xóa toàn bộ đối tượng đã đăng ký trong workspace hiện tại. | lệnh chung | `\LPClear{}`: không ghi `id` thì xóa hết đối tượng của gói |  |
| `\LPRequireVersion`<br>`` \LPRequireVersion{3.0.0} `` | Kiểm tra phiên bản tối thiểu yêu cầu; báo lỗi version-too-old nếu cũ hơn. | đã bỏ | đã thay: ngày tối thiểu viết ở `\usepackage{gói}[năm/tháng/ngày]` của LaTeX |  |
| `\LPScopeBegin` | Đánh dấu mốc bắt đầu phạm vi đối tượng cục bộ. | lệnh chung | `\begin{LPScope}[…]` |  |
| `\LPScopeEnd` | Thu hồi các đối tượng được tạo từ \LPScopeBegin (và hỗ trợ môi trường LPScope). | lệnh chung | `\end{LPScope}` |  |
| `\LPSetup`<br>`` \LPSetup{on-error=warning, locale=vi, strict=true} `` | Cấu hình tập trung (on-error, locale, strict). | lệnh chung | giữ: `\LPSetup{khóa=giá trị}` |  |
| `\LPSetupPop` | Khôi phục cấu hình \LPSetup từ đỉnh ngăn xếp. | lệnh chung | `\end{LPScope}` |  |
| `\LPSetupPush` | Lưu snapshot cấu hình \LPSetup vào ngăn xếp. | lệnh chung | `\begin{LPScope}[khóa=giá trị]`: thiết lập chỉ có tác dụng trong môi trường |  |
| `\LPVersion` | Trả về chuỗi phiên bản gói hiện tại (3.0.0-alpha.4). | đã bỏ | không giữ: số phiên bản và ngày có trong tệp log của LaTeX |  |
| `\LPVersionDate` | Trả về ngày phát hành phiên bản gói (2026-11-20). | đã bỏ | không giữ: số phiên bản và ngày có trong tệp log của LaTeX |  |

### 2. Khởi tạo & Giải Hệ, Ma trận, Quy hoạch tuyến tính

| Lệnh cũ | Công dụng | Gói hiện nay | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- | :--- | :--- |
| `\LPIneqSystem`<br>`` \LPIneqSystem{R}[ineq={x+2*y<=10, 2*x+y<=8, x>=0, y>=0}] `` | Khai báo hệ bất phương trình hai ẩn và xác định miền nghiệm thực. | đủ: đối chiếu 500 ca với gói cũ, theo status.md | `\LPSolveRegion{ineq, vars}` |  |
| `\LPMatrix`<br>`` \LPMatrix{M}[entries={1/2,2;3,-4/5}] `` | Khai báo ma trận hữu tỉ hoặc tạo kết quả từ một phép toán ma trận. | đủ: đối chiếu 500 ca với gói cũ, theo status.md | `\LPSolveMatrix{entries}`, `\LPSolveMatrix{op=mul, left, right}`, `\LPSolveMatrix{op=power, left, power}`, `\LPSolveMatrix{op=smul, left, scalar}`, `\LPSolveMatrix{op=inv, left}` |  |
| `\LPObjective`<br>`` \LPObjective{F}[expr={40*x+30*y}] `` | Khai báo hàm mục tiêu affine dùng lại trên nhiều miền. | đủ: đối chiếu 500 ca với gói cũ, theo status.md | `\LPDefineObjective{expr}`; dùng lại trên nhiều miền bằng `\LPSolveObjective{expr, region, goal}`, `expr` nhận tên đã khai |  |
| `\LPOptimize`<br>`` \LPOptimize{Opt}[region=R, obj=F, goal=both] `` | Tìm cực trị của một hàm mục tiêu trên miền đã phân tích. | đủ: đối chiếu 500 ca với gói cũ, theo status.md | `\LPSolveObjective{expr, region, goal, integer}` |  |
| `\LPSolve`<br>`` \LPSolve{Gr} `` | Xử lý đối tượng đã khai báo bằng cấu hình lưu tại thời điểm khai báo. | đủ: đối chiếu 500 ca với gói cũ, theo status.md | `\LPSolveSystem{eq, vars, param, method}` |  |
| `\LPSystem`<br>`` \LPSystem{G}[eq={2*x+y=4, x-y=-1}, method=cramer] `` | Khai báo và giải hệ tuyến tính theo biến đã chọn, hoặc biện luận hệ hai ẩn theo một tham số. | đủ: đối chiếu 500 ca với gói cũ, theo status.md | `\LPSolveSystem{eq, vars, param, method}` |  |

### 3. Truy xuất Giá trị & Biến

| Lệnh cũ | Công dụng | Gói hiện nay | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- | :--- | :--- |
| `\LPGet`<br>`` \LPGet{Opt.max}[into=\MaxVal] `` | Gán giá trị thô của thuộc tính vào một macro trong phạm vi nhóm hiện hành. | lệnh chung | giữ: `\LPGet{from=id.trường, into=\tên}` |  |
| `\LPPrint`<br>`` \LPPrint{R.area}[frac] `` | Định dạng một thuộc tính để đưa vào văn bản hoặc công thức. | lệnh chung | giữ: `\LPPrint{from=id.trường, form, decimals}` |  |
| `\LPVal`<br>`` \LPVal{G.x} `` | Đọc giá trị máy theo đường dẫn thuộc tính bằng một phép mở rộng TeX. | lệnh chung | giữ: `\LPVal{id.trường}` |  |
| `\LPValStrict`<br>`` \LPValStrict{G.x} `` | Đọc . có kiểm tra tồn tại đối tượng/trường theo on-error. | lệnh chung | đã thay: `\LPVal`, luôn báo lỗi khi tên hoặc trường không có |  |

### 4. Bảng biểu & Lời giải Sư phạm (Gauss, Miền, Đỉnh)

| Lệnh cũ | Công dụng | Gói hiện nay | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- | :--- | :--- |
| `\LPExplainRegionSteps`<br>`` \LPExplainRegionSteps{R}[style=compact, point={1,1}] `` | In ba bước xác định miền nghiệm bằng đường bờ và điểm thử. | đã bỏ | `\LPPrint{from=R.steps}` |  |
| `\LPPrintGaussSteps`<br>`` \LPPrintGaussSteps{Ggauss}[style=system, annotate=false] `` | In vết biến đổi hàng của hệ đã giải bằng Gauss. | đã bỏ | `\LPPrint{from=h.steps}` khi giải với `method=gauss` |  |
| `\LPPrintMatrix`<br>`` \LPPrintMatrix{M}[type=bmatrix] `` | Định dạng ma trận hữu tỉ để chèn vào công thức. | đã bỏ | `\LPPrint{from=M.entries, form}` |  |
| `\LPPrintParamDiscussion`<br>`` \LPPrintParamDiscussion{Q}[style=cases] `` | In các trường hợp nghiệm của hệ đã biện luận theo tham số. | đã bỏ | `\LPPrint{from=h.cases}` |  |
| `\LPPrintVertexList`<br>`` \LPPrintVertexList{R}[sep=comma] `` | In danh sách các đỉnh hữu hạn của miền theo thứ tự ổn định. | đã bỏ | `\LPPrint{from=R.vertices}` |  |
| `\LPPrintVertexTable`<br>`` \LPPrintVertexTable{Opt}[style=compact] `` | In bảng đỉnh và giá trị của hàm mục tiêu tại từng đỉnh. | đã bỏ | `\LPDrawObjective{view=table}`: bảng đỉnh và giá trị |  |

### 5. Tiện ích CASIO & Cân bằng Phương trình Hóa học

| Lệnh cũ | Công dụng | Gói hiện nay | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- | :--- | :--- |
| `\LPBalanceChemEq`<br>`` \LPBalanceChemEq[reaction={Fe + O2 -> Fe2O3}, style=system, into=Fe] `` | Cân bằng phương trình hóa học đơn giản bằng hệ bảo toàn nguyên tố. | đủ: đối chiếu 500 ca với gói cũ, theo status.md | `\LPSolveReaction{reaction}` |  |
| `\LPCasioSystemKeys`<br>`` \LPCasioSystemKeys{G}[model=880] `` | In hướng dẫn nhập hệ hữu tỉ vào chế độ phương trình đồng thời trên máy CASIO. | đã bỏ | `\LPPrint{from=h.casio-keys}`: dãy phím nhập hệ vào máy tính |  |

### 6. Vẽ TikZ — Miền nghiệm & Hệ Phương trình

| Lệnh cũ | Công dụng | Gói hiện nay | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- | :--- | :--- |
| `\LPDrawRegion`<br>`` \LPDrawRegion{R}[hatch-width=3.5mm] `` | Vẽ đường bờ, gạch phần bị loại và biểu diễn miền nghiệm trong hệ trục. | một phần: chỉ còn vài tùy chọn vẽ; mất nhãn đường, chú tọa độ đỉnh, lưới, gạch phần bỏ, gradient, họ đường mức | `\LPDrawRegion{outside=hatch, labels, line-labels, show}` |  |
| `\LPDrawStep`<br>`` \LPDrawStep{R}[step=2,title={Bước 2}] `` | Minh họa riêng một bất phương trình hoặc tiến trình lấy giao các nửa mặt phẳng. | đủ: đối chiếu 500 ca với gói cũ, theo status.md | `\LPDrawRegion{draw-step, overlay}` |  |
| `\LPDrawSystem`<br>`` \LPDrawSystem{G}[line-labels=eq] `` | Vẽ hai đường thẳng của một hệ hai phương trình số hai ẩn và minh họa nghiệm. | một phần: chỉ còn vài tùy chọn vẽ; mất nhãn đường, chú tọa độ đỉnh, lưới, gạch phần bỏ, gradient, họ đường mức | `\LPDrawSystem{labels, show}` |  |

### 7. Vẽ TikZ — Đường tham số, Hàm mục tiêu & Lưới nguyên

| Lệnh cũ | Công dụng | Gói hiện nay | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- | :--- | :--- |
| `\LPDrawLattice`<br>`` \LPDrawLattice{mien}[point-style={circle,fill=black,inner sep=0.9pt}, count-into=\DiemNguyen] `` | Vẽ và đếm điểm nguyên thỏa bộ lọc trong miền nghiệm. | một phần: chỉ còn vài tùy chọn vẽ; mất nhãn đường, chú tọa độ đỉnh, lưới, gạch phần bỏ, gradient, họ đường mức | `\LPDrawRegion{show}`, giá trị `lattice`; đếm ở trường Region.lattice |  |
| `\LPDrawObjective`<br>`` \LPDrawObjective{Q}[levels={max},show-gradient=false] `` | Vẽ các đường mức và hướng tăng của hàm mục tiêu. | một phần: chỉ còn vài tùy chọn vẽ; mất nhãn đường, chú tọa độ đỉnh, lưới, gạch phần bỏ, gradient, họ đường mức | `\LPDrawObjective{levels, show}` |  |
| `\LPDrawParamLine`<br>`` \LPDrawParamLine[eq={(m-1)*x+y=2*m-1},values={-1,0,2}] `` | Vẽ họ đường thẳng ứng với các giá trị đã chọn của tham số. | đủ: đối chiếu 500 ca với gói cũ, theo status.md | `\LPDrawSystem{param-values}` |  |

### 8. Vẽ TikZ — Điểm thử & Xuất Tọa độ

| Lệnh cũ | Công dụng | Gói hiện nay | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- | :--- | :--- |
| `\LPExportCoords`<br>`` \LPExportCoords{R}[prefix=a-] `` | Tạo tọa độ TikZ có tên để dùng trong các lệnh vẽ tiếp theo. | mất | `\LPExport{format=tikz}` |  |
| `\LPTestPoint`<br>`` \LPTestPoint{R}[points={V(2,2)},auto-verify=true] `` | Chấm điểm thử và đánh dấu điểm thỏa hoặc vi phạm hệ bất phương trình. | đủ: đối chiếu 500 ca với gói cũ, theo status.md | `\LPSolveRegion{ineq, test-points}` |  |

### 9. Hệ thống Theme

| Lệnh cũ | Công dụng | Gói hiện nay | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- | :--- | :--- |
| `\LPDefineTheme`<br>`` \LPDefineTheme{my-lp}[sgk-vietnam]{grid=false, line-style={draw=blue, line width=1pt}} `` | Đặt tên cho một bộ kiểu trình bày. | lệnh chung | `\TCDefineTheme`, chung cho mọi gói |  |
| `\LPTheme`<br>`` \LPTheme{cornell-pastel} `` | Chọn theme theo nhóm TeX. | lệnh chung | `\TCTheme{name=…, for=…}`, chung cho mọi gói |  |
| `\LPThemeStyle`<br>`` \LPThemeStyle{line-style} `` | Trả về chuỗi style TikZ đang hiệu lực cho phần tử (vertex-style, line-style, ...). | lệnh chung | `\TCToken{…}` để lấy một màu hoặc nét của theme |  |

## 2. Từng khóa cũ

Một họ khóa là một bảng khóa trong mã gói cũ; nhiều lệnh có thể dùng chung một họ. Khóa có gạch dưới và gạch ngang là một.

### Họ khóa `common`

Dùng ở: `\LPIneqSystem`, `\LPMatrix`, `\LPObjective`, `\LPOptimize`, `\LPSystem`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `id` | `id` |  |
| `solve` | không giữ: `\LPDefine…` chỉ khai, `\LPSolve…` là khai và giải |  |

### Họ khóa `system`

Dùng ở: `\LPSystem`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `eq` | `eq` |  |
| `method` | `method` |  |
| `param` | `param` |  |
| `show-keys` | trường System.casio-keys |  |
| `show-steps` | trường `steps` |  |
| `vars` | `vars` |  |

### Họ khóa `ineq_system`

Dùng ở: `\LPIneqSystem`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `explain` | trường Region.steps |  |
| `ineq` | `ineq` |  |
| `vars` | `vars` |  |
| `vertex-labels` | `labels` |  |
| `window` | `window` |  |

### Họ khóa `objective`

Dùng ở: `\LPObjective`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `expr` | `expr` |  |
| `vars` | `vars` |  |

### Họ khóa `matrix`

Dùng ở: `\LPMatrix`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `a` | `left` |  |
| `b` | `right` |  |
| `cols` | `cols` |  |
| `entries` | `entries` |  |
| `op` | `op` |  |
| `power` | `power` |  |
| `print` | không giữ: muốn in thì gọi `\LPPrint` |  |
| `rows` | `rows` |  |
| `scalar` | `scalar` |  |

### Họ khóa `opt`

Dùng ở: `\LPOptimize`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `domain` | `integer` |  |
| `goal` | `goal` |  |
| `obj` | `expr`: tên một Objective đã khai, hoặc biểu thức |  |
| `region` | `region` |  |
| `show-table` | `\LPDrawObjective{view=table}` |  |

### Họ khóa `access`

Dùng ở: `\LPGet`, `\LPPrint`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `fmt` | `form` |  |
| `id` | `id` |  |
| `into` | `\LPGet` với `into` |  |

### Họ khóa `setup`

Dùng ở: `\LPSetup`, `\LPSetupPop`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `locale` | `locale` |  |
| `on-error` | `on-error` |  |
| `strict` | không giữ: mọi lệnh luôn kiểm chặt; cách báo chọn bằng `on-error` |  |

### Họ khóa `doc`

Dùng ở: `\LPCasioSystemKeys`, `\LPExplainRegionSteps`, `\LPPrintGaussSteps`, `\LPPrintMatrix`, `\LPPrintParamDiscussion`, `\LPPrintVertexList`, `\LPPrintVertexTable`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `annotate` | `form`: kèm hay không kèm kí hiệu biến đổi hàng |  |
| `display` | không giữ: đặt lệnh trong môi trường công thức của LaTeX |  |
| `highlight` | `highlight` |  |
| `id` | `id` |  |
| `model` | không giữ: dãy phím viết cho dòng máy đang dùng phổ biến ở Việt Nam |  |
| `point` | `test-points` |  |
| `sep` | không giữ: danh sách in theo `locale` |  |
| `show-determinants` | trường System.cramer-dets |  |
| `style` | `form`: hệ, ma trận hay trường hợp |  |
| `type` | `form`: ngoặc vuông, ngoặc tròn hay gạch đứng |  |

### Họ khóa `chemical`

Dùng ở: `\LPBalanceChemEq`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `into` | `\LPGet` với `into` |  |
| `reaction` | `reaction` |  |
| `style` | `form` |  |

### Họ khóa `vẽ`

Dùng ở: `\LPDrawLattice`, `\LPDrawObjective`, `\LPDrawParamLine`, `\LPDrawRegion`, `\LPDrawStep`, `\LPDrawSystem`, `\LPExportCoords`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `align`, `aspect-ratio` | không giữ: tỉ lệ hai trục luôn bằng nhau, đặt hình bằng LaTeX |  |
| `auto-origin`, `stagger-ticks`, `tick-step` | `ticks` |  |
| `auto-verify` | trường Region.points-inside; dấu đúng sai hiện theo `test-points` |  |
| `axes` | `axes` |  |
| `boundary-mode` | không giữ: bờ lấy dấu bằng vẽ liền, không lấy vẽ đứt |  |
| `canvas-style` | màu nền lấy từ `theme` |  |
| `eq` | `eq` |  |
| `exclude-mode` | `outside` |  |
| `export-coords` | `\LPExport` với `format` |  |
| `filter` | `show`: giá trị `lattice`, `lattice-interior`, `lattice-boundary` |  |
| `gradient-mode`, `show-gradient` | `show`: giá trị `gradient` |  |
| `grid` | `grid` |  |
| `hatch-colors` | `style` |  |
| `highlight-optimal` | `highlight` |  |
| `label-values` | `show-values` |  |
| `level-mode`, `levels` | `levels` |  |
| `line-labels` | `line-labels` |  |
| `mode` | không giữ: vẽ miền luôn có cả bờ và phần bị loại; chỉ vẽ đường thì dùng `\LPDrawSystem{show}` |  |
| `optimize-obj` | `\LPDrawObjective` trong cùng TCFigure |  |
| `param` | `param` |  |
| `points` | `test-points` |  |
| `prefix` | không giữ: điểm trong TCFigure mang đúng `id` đã đặt |  |
| `print` | không giữ: muốn in thì gọi `\LPPrint` |  |
| `show-intercepts` | `show`: giá trị `intercepts` |  |
| `show-pivot` | `show`: giá trị `pivot`: điểm cố định của họ đường |  |
| `show-projections` | `show`: giá trị `projections` |  |
| `show-vertices` | `show`: giá trị `vertices` |  |
| `step` | `draw-step` |  |
| `values` | `param-values` |  |
| `vars` | `vars` |  |
| `vertex-labels` | `labels` |  |
| `window` | `window` |  |
| `window-padding` | `padding` |  |

## 3. Giá trị lựa chọn cũ

### `op` của `\LPMatrix`

| Giá trị cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `add` | `op=add` |  |
| `sub` | `op=sub` |  |
| `mul` | `op=mul` |  |
| `smul` | `op=smul` |  |
| `power` | `op=power` |  |
| `transpose` | `op=transpose` |  |
| `inv` | `op=inv` |  |
| `det` | trường Matrix.det |  |
| `rank` | trường Matrix.rank |  |
| `trace` | trường Matrix.trace |  |
| `dot` | `op=dot`, kết quả ở trường Matrix.value |  |

### `method` của `\LPSystem`

| Giá trị cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `cramer` | `method=cramer` |  |
| `gauss` | `method=gauss` |  |
| `inverse` | `method=inverse` |  |

### `goal` của `\LPOptimize`

| Giá trị cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `both` | `goal=both` |  |
| `max` | `goal=max` |  |
| `min` | `goal=min` |  |

### `domain` của `\LPOptimize`

| Giá trị cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `integer` | `integer` |  |
| `real` | bỏ khóa `integer` |  |

### `exclude-mode`

| Giá trị cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `band` | `outside=band` |  |
| `complement` | `outside=fill` |  |
| `full-hatch` | `outside=hatch` |  |
| `none` | `outside=none` |  |

### `line-labels`

| Giá trị cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `eq` | `line-labels`: phương trình |  |
| `id` | `line-labels`: tên d1, d2, … |  |
| `none` | `line-labels`: tắt |  |

### `vertex-labels`

| Giá trị cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `both`, `coords`, `name` | `labels`: tên, tọa độ, hay cả hai |  |

### `filter` của `\LPDrawLattice`

| Giá trị cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `boundary` | `show`: giá trị `lattice-boundary` |  |
| `feasible` | `show`: giá trị `lattice` |  |
| `interior` | `show`: giá trị `lattice-interior` |  |

### `align`

| Giá trị cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `center`, `left`, `right` | không giữ: đặt hình bằng LaTeX |  |

### khóa `fmt`

| Giá trị cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `dec` | `form`: số thập phân |  |
| `frac` | `form`: phân số |  |
| `mixed` | `form`: hỗn số |  |
| `unknown` | không giữ: báo lỗi khi viết sai |  |

### khóa `on-error`

| Giá trị cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `error` | `on-error=error` |  |
| `silent` | `on-error=silent` |  |
| `warning` | `on-error=warning` |  |

### khóa `locale`

| Giá trị cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `en` | `locale=en` |  |
| `vi` | `locale=vi` |  |

## 4. Trường kết quả cũ

Các trường được đọc trong bài test và tài liệu của gói cũ. `N` là một số bất kỳ.

| Trường cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `area` | trường Region.area |  |
| `cell.N.N` | trường Matrix.entries |  |
| `coeff.x`, `coeff.y` | trường Objective.coeffs |  |
| `coefficient.N` | trường Reaction.coefficients |  |
| `det` | trường System.det, Matrix.det |  |
| `dim`, `rows` | trường Matrix.rows, Matrix.cols |  |
| `eq.N.coeff.x.param`, `solution.x.coeff.y` | trường System.det-polys, System.general-solution |  |
| `is-bounded` | trường Region.is-bounded |  |
| `is-empty` | trường Region.is-empty |  |
| `lattice-count` | trường Region.lattice |  |
| `max` | trường Objective.max-value |  |
| `max-point` | trường Objective.max-point |  |
| `max-status` | trường Objective.max-status |  |
| `min` | trường Objective.min-value |  |
| `min-point` | trường Objective.min-point |  |
| `min-status` | trường Objective.min-status |  |
| `rank` | trường System.rank, Matrix.rank |  |
| `reaction` | trường Reaction.equation |  |
| `status` | trường System.status, Region.status |  |
| `trace` | trường Matrix.trace |  |
| `vertex-count` | trường Region.vertex-count |  |
| `vertex.N` | trường Region.vertices |  |
| `vertex.N.included` | trường Region.vertex-in |  |
| `x`, `y` | trường System.solution: `\LPVal{h.solution.x}` |  |

## 5. Gói hiện nay

### `System`: `\LPDefineSystem`, `\LPSolveSystem`, `\LPDrawSystem`

| Loại | Hiện nay | Chuẩn mới |
| :--- | :--- | :--- |
| nhập | `eq`, `vars`, `param`, `method` | giữ |
| vẽ | `values` | `param-values` |
| vẽ | `window` | giữ |
| trường | `status`, `rank`, `rank-augmented`, `det`, `solution`, `cramer-dets`, `inverse`, `free-vars`, `general-solution`, `det-polys`, `generic-status`, `cases` | giữ |

### `Matrix`: `\LPDefineMatrix`, `\LPSolveMatrix`

| Loại | Hiện nay | Chuẩn mới |
| :--- | :--- | :--- |
| nhập | `entries`, `op`, `left`, `right`, `scalar`, `power` | giữ |
| trường | `rows`, `cols`, `entries`, `rank`, `det`, `trace` | giữ |

### `Region`: `\LPDefineRegion`, `\LPSolveRegion`, `\LPDrawRegion`

| Loại | Hiện nay | Chuẩn mới |
| :--- | :--- | :--- |
| nhập | `ineq`, `vars` | giữ |
| nhập | `points` | `test-points` |
| vẽ | `window`, `show` | giữ |
| vẽ | `step` | `draw-step` |
| vẽ | `show-projections` | `show`: giá trị `projections` |
| vẽ | `beamer` | `overlay` |
| trường | `status`, `vertex-count`, `vertices`, `vertex-names`, `vertex-in`, `area`, `lattice`, `points-inside` | giữ |

### `Objective`: `\LPDefineObjective`, `\LPSolveObjective`, `\LPDrawObjective`

| Loại | Hiện nay | Chuẩn mới |
| :--- | :--- | :--- |
| nhập | `expr`, `vars`, `region`, `goal` | giữ |
| nhập | `domain` | `integer` |
| vẽ | `window` | giữ |
| trường | `coeffs`, `max-status`, `max-value`, `max-point`, `max-unique`, `min-status`, `min-value`, `min-point`, `min-unique`, `vertex-values` | giữ |

### `Reaction`: `\LPDefineReaction`, `\LPSolveReaction`

| Loại | Hiện nay | Chuẩn mới |
| :--- | :--- | :--- |
| nhập | `reaction` | giữ |
| trường | `status`, `reactants`, `products`, `species`, `coefficients`, `equation` | giữ |

## 6. Lệnh của chuẩn mới

Kiểu nhập, khóa, trường của từng đối tượng: [phụ lục B](../phu-luc-b_doi-tuong.md#fastlinalg). Ngoài ra mọi gói có `\LPSetup`, `LPScope`, `\LPVal`, `\LPGet`, `\LPPrint`, `\LPClear`, `\LPShow`, `\LPExport`.

| Lệnh | Nghĩa | Kiểu nhập | Khóa | Trường | Gói hiện nay |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `\LPDefineSystem`, `\LPSolveSystem`, `\LPDrawSystem` | Hệ phương trình tuyến tính | 1 | 4 | 14 | có, sẽ mở rộng |
| `\LPDefineMatrix`, `\LPSolveMatrix`, `\LPDrawMatrix` | Ma trận | 5 | 8 | 8 | có, sẽ mở rộng |
| `\LPDefineRegion`, `\LPSolveRegion`, `\LPDrawRegion` | Miền nghiệm của hệ bất phương trình bậc nhất hai ẩn | 1 | 3 | 12 | có, sẽ mở rộng |
| `\LPDefineObjective`, `\LPSolveObjective`, `\LPDrawObjective` | Giá trị lớn nhất, nhỏ nhất trên miền nghiệm | 2 | 5 | 11 | có, sẽ mở rộng |
| `\LPDefineReaction`, `\LPSolveReaction`, `\LPDrawReaction` | Cân bằng phương trình hóa học | 1 | 1 | 6 | có, sẽ mở rộng |
