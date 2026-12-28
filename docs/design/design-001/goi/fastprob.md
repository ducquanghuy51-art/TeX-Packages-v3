# `fastprob`: gói cũ, gói hiện nay, chuẩn mới

Sinh bằng `python3 docs/design/design-001/kiem.py`; sửa ở `cach-viet-moi.txt` và `goi/*.map`, không sửa tay tệp này. Ghi `bỏ` hoặc ý kiến vào cột *Bạn quyết*; để trống là đồng ý.

| Phần | Số lượng |
| :--- | :--- |
| 1. Lệnh cũ | 49: 42 có cách viết mới, 2 đã có cách khác thay, 5 đề nghị không khôi phục |
| 2. Khóa cũ, đếm theo từng họ | 137 |
| 3. Giá trị lựa chọn cũ | 47 |
| 4. Trường kết quả cũ | 48 |
| 5. Gói hiện nay | 10 đối tượng, 28 lệnh, 56 khóa, 82 trường |
| 6. Chuẩn mới | 11 đối tượng |

## 1. Từng lệnh cũ

Dòng thứ hai trong ô đầu là một lời gọi thật ở tài liệu hoặc bài test cũ; không có thì là chữ ký.

### 1. Cấu hình, Phiên bản & Phạm vi

| Lệnh cũ | Công dụng | Gói hiện nay | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- | :--- | :--- |
| `\ProbClearWorkspace` | Xóa toàn bộ đối tượng đã đăng ký trong workspace hiện tại | lệnh chung | `\ProbClear{}`: không ghi `id` thì xóa hết đối tượng của gói |  |
| `\ProbRequireVersion`<br>`` \ProbRequireVersion{2.0.0} `` | Kiểm tra phiên bản tối thiểu yêu cầu (version-too-old) | đã bỏ | đã thay: ngày tối thiểu viết ở `\usepackage{gói}[năm/tháng/ngày]` của LaTeX |  |
| `\ProbScopeBegin` | Đánh dấu mốc bắt đầu phạm vi đối tượng cục bộ | lệnh chung | `\begin{ProbScope}[…]` |  |
| `\ProbScopeEnd` | Thu hồi các đối tượng tạo từ \ProbScopeBegin (và hỗ trợ môi trường ProbScope) | lệnh chung | `\end{ProbScope}` |  |
| `\ProbSetup`<br>`` \ProbSetup{on-error=warning, locale=vi, strict=true} `` | Cấu hình tập trung (on-error, locale, strict) | lệnh chung | giữ: `\ProbSetup{khóa=giá trị}` |  |
| `\ProbSetupPop` | Khôi phục cấu hình \ProbSetup từ đỉnh ngăn xếp | lệnh chung | `\end{ProbScope}` |  |
| `\ProbSetupPush` | Lưu snapshot cấu hình \ProbSetup vào ngăn xếp | lệnh chung | `\begin{ProbScope}[khóa=giá trị]`: thiết lập chỉ có tác dụng trong môi trường |  |
| `\ProbVersion` | Trả về chuỗi phiên bản gói hiện tại (2.0.0) | đã bỏ | không giữ: số phiên bản và ngày có trong tệp log của LaTeX |  |
| `\ProbVersionDate` | Trả về ngày phát hành phiên bản gói (2026-11-20) | đã bỏ | không giữ: số phiên bản và ngày có trong tệp log của LaTeX |  |

### 2. Tổ hợp, Xác suất Cổ điển & Nhị thức Newton

| Lệnh cũ | Công dụng | Gói hiện nay | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- | :--- | :--- |
| `\ProbClassical`<br>`` \ProbClassical{cl}[favorable={C(6,2)*C(4,1)+C(6,3)}, omega={C(10,3)}] `` | Xác suất cổ điển $P(A) = n(A)/n(\Omega)$ và biến cố đối | đủ | `\ProbSolveClassical{favorable, omega}` |  |
| `\ProbCount`<br>`` \ProbCount{c1}[op=comb, n=5, k=2] `` | Giai thừa, chỉnh hợp, tổ hợp, lặp, hoán vị lặp, mất thứ tự, Stirling loại 2, Catalan | đủ | `\ProbSolveCount{op=comb, n, k}` |  |
| `\ProbNewton`<br>`` \ProbNewton{nw}[expr={(2*x-3/x^2)^6}, find-power=0, find-max-coeff=true] `` | Khai triển nhị thức Newton $(a + b)^n$, số hạng tổng quát, hệ số theo lũy thừa, hệ số lớn nhất | đủ | `\ProbSolveNewton{expr, var, find-power}` |  |
| `\ProbUrn`<br>`` \ProbUrn{urn}[items={red:6, blue:4}, draw=3, event={red>=2}] `` | Bài toán hộp bi (hoàn lại / không hoàn lại, có / không thứ tự) | đủ | `\ProbSolveUrn{items, draws, event, replace, ordered}` |  |

### 3. Biến cố, Bao hàm–Loại trừ & Không gian mẫu

| Lệnh cũ | Công dụng | Gói hiện nay | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- | :--- | :--- |
| `\ProbEventQuery`<br>`` \ProbEventQuery{ev}[expr={A and not B}, given={A or B}, into=q] `` | Truy vấn biểu thức biến cố và xác suất có điều kiện từ đối tượng \ProbEvents | đủ | `\ProbSolveEvents{probabilities, query, given}` |  |
| `\ProbEvents`<br>`` \ProbEvents{ev}[p-a=.6, p-b=.5, p-ab=.3] `` | Hệ 2–3 biến cố, xác suất hợp/giao/điều kiện, kiểm tra độc lập & xung khắc | đủ | `\ProbSolveEvents{probabilities, query, given}` |  |
| `\ProbIncExc`<br>`` \ProbIncExc{ie}[sets={A:40,B:35,A&B:12}, universe=100] `` | Nguyên lý bao hàm–loại trừ cho nhiều tập hợp | đủ | `\ProbSolveIncExc{counts, universe}` |  |

### 4. Cây Xác suất, Bảng Chéo & Công thức Bayes

| Lệnh cũ | Công dụng | Gói hiện nay | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- | :--- | :--- |
| `\ProbBayes`<br>`` \ProbBayes{T}[hypothesis=A1,evidence=B,into=bs] `` | Tính xác suất hậu nghiệm Bayes & nghịch đảo bảng/cây | đủ | `\ProbSolveTree{branches, children, hypothesis, evidence}` |  |
| `\ProbTable`<br>`` \ProbTable{tb}[counts={{38,2},{12,148}}, rows={A,nA}, cols={B,nB}, row-labels={{D},{H}}, col-labels={{P},{N}}] `` | Bảng thống kê chéo $r \times c$ từ số đếm (counts) hoặc xác suất (probs) | đủ | `\ProbSolveTable{counts, row-labels, col-labels, first=row}` |  |
| `\ProbTableToTree`<br>`` \ProbTableToTree{tb}[into=fromtab] `` | Chuyển đổi bảng chéo sang đối tượng cây xác suất theo thứ tự tầng | đủ | `\ProbSolveTable{counts, row-labels, col-labels, first=row}` |  |
| `\ProbTotalProb`<br>`` \ProbTotalProb{T}[event=B,into=tot] `` | Tính xác suất toàn phần $P(B)$ từ cây \ProbTree | đủ | `\ProbSolveTree{branches, children, event}` |  |
| `\ProbTree`<br>`` \ProbTree{T}[branches={A1/.6,A2/.4}, labels={A1/B/.2,A1/nB/.8,A2/B/.5,A2/nB/.5}] `` | Khai báo sơ đồ cây xác suất đa tầng (hỗ trợ auto tính phần bù) | đủ | `\ProbSolveTree{branches, children, event}` |  |

### 5. Biến Ngẫu nhiên & Phân bố Xác suất

| Lệnh cũ | Công dụng | Gói hiện nay | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- | :--- | :--- |
| `\ProbBinomial`<br>`` \ProbBinomial{X}[n=4, p=1/2] `` | Phân bố nhị thức $B(n, p)$ | đủ | `\ProbSolveDistribution{kind=binomial, n, p, at}` |  |
| `\ProbGeometric`<br>`` \ProbGeometric{geo}[p=1/2, max-k=5] `` | Phân bố hình học $G(p)$ (cắt ngưỡng max-k) | đủ | `\ProbSolveDistribution{kind=geometric, p, max-k}` |  |
| `\ProbHypergeom`<br>`` \ProbHypergeom{hyp}[pop=10, success=4, draw=3] `` | Phân bố siêu bội $H(N, K, n)$ | đủ | `\ProbSolveDistribution{kind=hypergeom, population, successes, draws}` |  |
| `\ProbPoisson`<br>`` \ProbPoisson{poi}[lambda=2, max-k=20] `` | Phân bố Poisson $\text{Pois}(\lambda)$ (cắt ngưỡng max-k, độ chính xác precision) | đủ | `\ProbSolveDistribution{kind=poisson, lambda}` |  |
| `\ProbRV`<br>`` \ProbRV{rv}[dist={1/1/4, 2/1/2, 3/auto}] `` | Khai báo biến ngẫu nhiên rời rạc hữu hạn (tính $E(X), E(X^2), V(X), \sigma(X)$, mode, median) | đủ | `\ProbSolveRV{probabilities, var}` |  |
| `\ProbRVTransform`<br>`` \ProbRVTransform{rv}[linear={-2,3}, into=lin] `` | Biến đổi tuyến tính $aX+b$, tổng 2 biến ngẫu nhiên độc lập, cận Markov & Chebyshev | đủ | `\ProbSolveRV{of, linear}` |  |

### 6. Truy xuất Giá trị & Biến

| Lệnh cũ | Công dụng | Gói hiện nay | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- | :--- | :--- |
| `\ProbGet`<br>`` \ProbGet{cl.prob}[into=\MyProb] `` | Truy xuất dot-notation (\ProbVal, \ProbGet, \ProbPrint) | lệnh chung | giữ: `\ProbGet{from=id.trường, into=\tên}` |  |
| `\ProbPrint`<br>`` \ProbPrint{cl.prob} `` | Truy xuất dot-notation (\ProbVal, \ProbGet, \ProbPrint) | lệnh chung | giữ: `\ProbPrint{from=id.trường, form, decimals}` |  |
| `\ProbVal`<br>`` \ProbVal{c1.value} `` | Truy xuất dot-notation (\ProbVal, \ProbGet, \ProbPrint) | lệnh chung | giữ: `\ProbVal{id.trường}` |  |
| `\ProbValStrict`<br>`` \ProbValStrict{c1.value} `` | Đọc . có kiểm tra tồn tại theo cấu hình on-error | lệnh chung | đã thay: `\ProbVal`, luôn báo lỗi khi tên hoặc trường không có |  |

### 7. Bảng biểu, Lời giải & Đề thi THPT 2025+

| Lệnh cũ | Công dụng | Gói hiện nay | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- | :--- | :--- |
| `\ProbBuildTrueFalse`<br>`` \ProbBuildTrueFalse{X}[seed=42,into=tf1] `` | Sinh bộ dữ liệu 4 mệnh đề Đúng/Sai từ kết quả bài toán đã giải | đã bỏ | không giữ trong gói tính: đề thi thuộc kiểu sách (xem câu 4, mục 11 của bản chuẩn) |  |
| `\ProbExplainBayes`<br>`` \ProbExplainBayes{bs} `` | Trình bày lời giải chi tiết công thức xác suất toàn phần / Bayes | đã bỏ | ? |  |
| `\ProbFormatShortAnswer`<br>`` \ProbFormatShortAnswer{cl.prob}[decimals=2, into=\Short] `` | Chuẩn hóa kết quả số cho ô trả lời ngắn (tối đa 4 ký tự, dấu ,/.) | đã bỏ | không giữ trong gói tính: đề thi thuộc kiểu sách (xem câu 4, mục 11 của bản chuẩn) |  |
| `\ProbPrintNewton`<br>`` \ProbPrintNewton{nw} `` | In khai triển Newton, số hạng tổng quát & lời giải tìm hệ số | đã bỏ | ? |  |
| `\ProbPrintRVTable`<br>`` \ProbPrintRVTable{rv}[show-cdf=true] `` | In bảng phân bố xác suất, CDF & các đặc trưng $E(X), V(X), \sigma(X)$ | đã bỏ | ? |  |
| `\ProbPrintTable`<br>`` \ProbPrintTable{tb}[mode=percent, highlight=A.B] `` | In bảng thống kê chéo $r \times c$ kèm tổng hàng/cột | đã bỏ | ? |  |
| `\ProbPrintTreeTable`<br>`` \ProbPrintTreeTable{T}[highlight=bs] `` | In bảng liệt kê nhánh, xác suất lá & công thức từ \ProbTree | đã bỏ | ? |  |
| `\ProbPrintTrueFalseItems`<br>`` \ProbPrintTrueFalseItems{tf1}[mode=student,show-levels=true,layout=2col] `` | Xuất danh sách 4 ý Đúng/Sai từ \ProbBuildTrueFalse | đã bỏ | không giữ trong gói tính: đề thi thuộc kiểu sách (xem câu 4, mục 11 của bản chuẩn) |  |

### 8. Vẽ TikZ — Sơ đồ Cây, Biểu đồ Ven & Không gian mẫu

| Lệnh cũ | Công dụng | Gói hiện nay | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- | :--- | :--- |
| `\ProbDrawPascal`<br>`` \ProbDrawPascal[mode=symbol, cell-size=5mm, highlight-row=4] `` | Vẽ tam giác Pascal (hỗ trợ tô sáng hàng / hockey-stick) | một phần: vẽ cột hệ số, không phải tam giác Pascal | `\ProbDrawNewton{view=pascal, highlight}` |  |
| `\ProbDrawSampleSpace`<br>`` \ProbDrawSampleSpace[x={1,4}, y={1,4}, event={x+y>=5}, show-count=true] `` | Vẽ lưới không gian mẫu $m \times n$ (ví dụ tung 2 xúc xắc) | một phần: hình có, mọi tùy chọn vẽ đã mất (hướng cây, tô vùng, làm nổi, ghi giá trị…) | `\ProbDrawSampleSpace{row-labels, col-labels, event, view=pair}` |  |
| `\ProbDrawTree`<br>`` \ProbDrawTree{T}[show-joint=false] `` | Vẽ sơ đồ cây xác suất bằng TikZ | một phần: hình có, mọi tùy chọn vẽ đã mất (hướng cây, tô vùng, làm nổi, ghi giá trị…) | `\ProbDrawTree{orientation=right, highlight, show-values}` |  |
| `\ProbDrawVenn`<br>`` \ProbDrawVenn{ev}[width=40mm,show-probs=true] `` | Vẽ biểu đồ Ven 2–3 tập hợp | một phần: hình có, mọi tùy chọn vẽ đã mất (hướng cây, tô vùng, làm nổi, ghi giá trị…) | `\ProbDrawEvents{highlight, fill, show-values}` |  |

### 9. Vẽ TikZ — Phân bố PMF, CDF & Xuất Tọa độ

| Lệnh cũ | Công dụng | Gói hiện nay | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- | :--- | :--- |
| `\ProbDrawCDF`<br>`` \ProbDrawCDF{X}[width=55mm] `` | Vẽ đồ thị hàm phân phối tích lũy (CDF) bậc thang | một phần: Distribution nối các mức CDF bằng đoạn xiên, đúng ra phải là bậc thang; RV thì đúng | `\ProbDrawDistribution{view=cdf}` |  |
| `\ProbDrawDistribution`<br>`` \ProbDrawDistribution{X}[show-mean=true] `` | Vẽ biểu đồ cột hàm khối lượng xác suất (PMF) | một phần: hình có, mọi tùy chọn vẽ đã mất (hướng cây, tô vùng, làm nổi, ghi giá trị…) | `\ProbDrawDistribution{view=bars, highlight, show-values}` |  |
| `\ProbExportCoords`<br>`` \ProbExportCoords{T}[show-joint=false, prefix=p-] `` | Xuất tọa độ nút/đỉnh của sơ đồ ra macro PGF/TikZ | mất | `\ProbExport{format=tikz}` |  |

### 10. Hệ thống Theme

| Lệnh cũ | Công dụng | Gói hiện nay | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- | :--- | :--- |
| `\ProbDefineTheme`<br>`` \ProbDefineTheme{my-prob}[sgk-vietnam]{axis-color=black} `` | Đăng ký theme màu sắc & bề mặt tùy chỉnh ({ m O{sgk-vietnam} m }) | lệnh chung | `\TCDefineTheme`, chung cho mọi gói |  |
| `\ProbTheme`<br>`` \ProbTheme{my-prob} `` | Kích hoạt theme đồ họa (strict=true) | lệnh chung | `\TCTheme{name=…, for=…}`, chung cho mọi gói |  |
| `\ProbThemeStyle`<br>`` \ProbThemeStyle{theme} `` | Đọc thuần mở rộng style/giá trị đang hiệu lực của theme | lệnh chung | `\TCToken{…}` để lấy một màu hoặc nét của theme |  |

## 2. Từng khóa cũ

Một họ khóa là một bảng khóa trong mã gói cũ; nhiều lệnh có thể dùng chung một họ. Khóa có gạch dưới và gạch ngang là một.

### Họ khóa `access`

Dùng ở: `\ProbGet`, `\ProbPrint`, `\ProbPrintNewton`, `\ProbPrintRVTable`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `decimal-mark` | theo `locale`: tiếng Việt dùng dấu phẩy |  |
| `decimals` | `decimals` |  |
| `fmt` | `form` |  |
| `id` | `id` |  |
| `into` | `\ProbGet` với `into` |  |

### Họ khóa `dispatch`

Dùng ở: `\ProbBuildTrueFalse`, `\ProbEventQuery`, `\ProbIncExc`, `\ProbRVTransform`, `\ProbTableToTree`, `\ProbTotalProb`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `id` | `id` |  |

### Họ khóa `setup`

Dùng ở: `\ProbSetup`, `\ProbSetupPop`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `locale` | `locale` |  |
| `on-error` | `on-error` |  |
| `strict` | không giữ: mọi lệnh luôn kiểm chặt; cách báo chọn bằng `on-error` |  |

### Họ khóa `view`

Dùng ở: `\ProbExplainBayes`, `\ProbPrintNewton`, `\ProbPrintRVTable`, `\ProbPrintTable`, `\ProbPrintTreeTable`, `\ProbPrintTrueFalseItems`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `fmt` | `form` |  |
| `highlight`, `layout`, `mode`, `orientation`, `show-cdf`, `show-formula`, `show-general-term`, `show-moments`, `show-total-step`, `show-totals`, `style` | ? |  |
| `show-levels` | không giữ: thuộc đề thi của kiểu sách |  |

### Họ khóa `short`

Dùng ở: `\ProbFormatShortAnswer`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `decimal-mark` | theo `locale`: tiếng Việt dùng dấu phẩy |  |
| `decimals` | `decimals` |  |
| `into` | `\ProbGet` với `into` |  |
| `value` | ? |  |

### Họ khóa `vẽ`

Dùng ở: `\ProbDrawCDF`, `\ProbDrawDistribution`, `\ProbDrawPascal`, `\ProbDrawSampleSpace`, `\ProbDrawTree`, `\ProbDrawVenn`, `\ProbExportCoords`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `background` | màu nền lấy từ `theme` |  |
| `bar-width`, `branch-layout`, `cell-content`, `cell-size`, `event`, `highlight`, `highlight-hockey`, `highlight-row`, `host-surface`, `layout`, `level-sep`, `max-width`, `mode`, `orientation`, `overlay-from`, `plot`, `prob-fmt`, `rows`, `shade`, `show-count`, `show-guides`, `show-joint`, `show-jumps`, `show-markers`, `show-mean`, `show-probs`, `show-sd-band`, `show-universe`, `show-values`, `sibling-sep`, `step`, `surface`, `tick-step`, `value-labels`, `x`, `x-label`, `y`, `y-label` | ? |  |
| `context` | không giữ: trong TCFigure thì vẽ chung, ngoài thì ra hình riêng |  |
| `export-coords` | `\ProbExport` với `format` |  |
| `height` | `figure-height` |  |
| `prefix` | không giữ: điểm trong TCFigure mang đúng `id` đã đặt |  |
| `preset`, `theme` | `theme` |  |
| `print` | không giữ: muốn in thì gọi `\ProbPrint` |  |
| `strict` | không giữ: mọi lệnh luôn kiểm chặt; cách báo chọn bằng `on-error` |  |
| `width` | `figure-width` |  |

### Họ khóa `ProbBayes`

Dùng ở: `\ProbBayes`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `evidence`, `hypothesis`, `invert-into` | ? |  |
| `into` | `\ProbGet` với `into` |  |

### Họ khóa `ProbBinomial`

Dùng ở: `\ProbBinomial`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `n`, `p`, `var` | ? |  |

### Họ khóa `ProbClassical`

Dùng ở: `\ProbClassical`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `complement`, `favorable`, `omega` | ? |  |

### Họ khóa `ProbCount`

Dùng ở: `\ProbCount`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `k`, `n`, `op`, `parts`, `sep` | ? |  |
| `print` | không giữ: muốn in thì gọi `\ProbPrint` |  |

### Họ khóa `ProbEvents`

Dùng ở: `\ProbEvents`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `count`, `independent`, `labels`, `mutually-exclusive`, `p-a`, `p-a-given-b`, `p-a-union-b`, `p-ab`, `p-abc`, `p-ac`, `p-b`, `p-b-given-a`, `p-bc`, `p-c`, `p-union` | ? |  |

### Họ khóa `ProbGeometric`

Dùng ở: `\ProbGeometric`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `max-k`, `p`, `var` | ? |  |

### Họ khóa `ProbHypergeom`

Dùng ở: `\ProbHypergeom`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `draw`, `pop`, `success`, `var` | ? |  |

### Họ khóa `ProbNewton`

Dùng ở: `\ProbNewton`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `expr`, `find-max-coeff`, `find-power`, `order`, `var` | ? |  |

### Họ khóa `ProbPoisson`

Dùng ở: `\ProbPoisson`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `lambda`, `max-k`, `var` | ? |  |
| `precision` | `decimals` |  |

### Họ khóa `ProbRV`

Dùng ở: `\ProbRV`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `dist`, `var` | ? |  |

### Họ khóa `ProbTable`

Dùng ở: `\ProbTable`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `col-labels`, `cols`, `counts`, `probs`, `row-labels`, `rows` | ? |  |

### Họ khóa `ProbTree`

Dùng ở: `\ProbTree`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `branches`, `labels`, `root-label` | ? |  |

### Họ khóa `ProbUrn`

Dùng ở: `\ProbUrn`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `draw`, `event`, `items`, `ordered`, `replace` | ? |  |

## 3. Giá trị lựa chọn cũ

### `op` của `\ProbCount`

| Giá trị cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `catalan`, `comb`, `comb-rep`, `derangement`, `fact`, `multinomial`, `perm`, `stirling2` | ? |  |

### `op` của `\ProbRVTransform`

| Giá trị cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `chebyshev-k`, `linear`, `markov-a`, `sum` | ? |  |

### Biến cố có tên sẵn của `\ProbUrn`

| Giá trị cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `all-different`, `all-same` | ? |  |

### Xác suất hỏi ở `\ProbEventQuery`

| Giá trị cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `a-given-b`, `a-union-b`, `b-given-a`, `union` | ? |  |

### `cell-content`

| Giá trị cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `dot`, `none`, `pair`, `sum` | ? |  |

### `layout` của cây

| Giá trị cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `curved`, `legacy`, `orthogonal`, `straight`, `tidy` | ? |  |

### `orientation` của cây

| Giá trị cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `down`, `right` | ? |  |

### `value-labels`

| Giá trị cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `all`, `auto`, `mode`, `none` | ? |  |

### `mode` của `\ProbDrawPascal`

| Giá trị cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `symbol`, `value` | ? |  |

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

### khóa `style`

| Giá trị cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `compact`, `textbook` | ? |  |

### khóa `fmt`

| Giá trị cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `auto`, `dec`, `frac` | ? |  |

### khóa `orientation`

| Giá trị cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `horizontal`, `vertical` | ? |  |

### khóa `layout`

| Giá trị cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |

## 4. Trường kết quả cũ

Các trường được đọc trong bài test và tài liệu của gói cũ. `N` là một số bất kỳ.

| Trường cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `at-least.N`, `cdf.N`, `cell.N.N`, `complement-prob`, `denominator`, `ex2`, `exactly.N`, `mean`, `median`, `mode`, `n-a`, `n-omega`, `npv`, `p-a`, `p-a-given-b`, `p-a-union-b`, `p-ab`, `p-abc`, `p-ac`, `p-b`, `p-b-given-a`, `p-bc`, `p-c`, `p-col.N`, `p-cond.N`, `p-joint.N`, `p-leaf`, `p-leaf.N`, `p-neither`, `p-node.N`, `p-only-a`, `p-only-b`, `p-row.N`, `p-union`, `pmf.N`, `posterior`, `ppv`, `prob`, `prob-ge.N`, `prob-gt.N`, `prob-range.N.N`, `sd`, `tail`, `term-count`, `total`, `union`, `var` | ? |  |
| `kind` | trường chung `type` |  |

## 5. Gói hiện nay

### `Count`: `\ProbDefineCount`, `\ProbSolveCount`

| Loại | Hiện nay | Chuẩn mới |
| :--- | :--- | :--- |
| nhập | `op`, `n`, `k` | giữ |
| nhập | `parts` | ? |
| trường | `value` | giữ |

### `Newton`: `\ProbDefineNewton`, `\ProbSolveNewton`, `\ProbDrawNewton`

| Loại | Hiện nay | Chuẩn mới |
| :--- | :--- | :--- |
| nhập | `expr`, `var`, `find-power`, `find-max-coeff` | giữ |
| nhập | `order` | ? |
| trường | `n`, `term-count`, `other`, `coeffs`, `powers`, `powers2`, `found`, `found-index`, `found-coeff`, `max-coeff`, `max-coeff-index`, `max-coeff-power` | giữ |

### `Classical`: `\ProbDefineClassical`, `\ProbSolveClassical`, `\ProbDrawClassical`

| Loại | Hiện nay | Chuẩn mới |
| :--- | :--- | :--- |
| nhập | `favorable`, `omega`, `complement` | giữ |
| trường | `n-a`, `n-omega`, `prob`, `complement-count`, `complement-prob` | giữ |

### `Urn`: `\ProbDefineUrn`, `\ProbSolveUrn`, `\ProbDrawUrn`

| Loại | Hiện nay | Chuẩn mới |
| :--- | :--- | :--- |
| nhập | `items`, `replace`, `ordered`, `event` | giữ |
| nhập | `draw` | ? |
| trường | `n-a`, `n-omega`, `prob`, `complement-count`, `complement-prob` | giữ |

### `IncExc`: `\ProbDefineIncExc`, `\ProbSolveIncExc`, `\ProbDrawIncExc`

| Loại | Hiện nay | Chuẩn mới |
| :--- | :--- | :--- |
| nhập | `sets` | ? |
| nhập | `universe` | giữ |
| trường | `universe`, `union`, `neither`, `prob-union`, `prob-neither`, `at-least`, `exactly`, `exactly-zero` | giữ |

### `Events`: `\ProbDefineEvents`, `\ProbSolveEvents`, `\ProbDrawEvents`

| Loại | Hiện nay | Chuẩn mới |
| :--- | :--- | :--- |
| nhập | `count`, `event-probs`, `mutually-exclusive` | ? |
| nhập | `names`, `independent`, `query`, `given` | giữ |
| trường | `names`, `regions`, `region-probs`, `is-independent`, `is-exclusive`, `p-union`, `p-neither`, `p-given`, `query-prob`, `query-regions` | giữ |

### `Tree`: `\ProbDefineTree`, `\ProbSolveTree`, `\ProbDrawTree`

| Loại | Hiện nay | Chuẩn mới |
| :--- | :--- | :--- |
| nhập | `branches`, `children`, `root-label`, `event`, `hypothesis`, `evidence` | giữ |
| nhập | `ask` | ? |
| trường | `prob`, `complement`, `numerator`, `denominator`, `posterior`, `branch-names`, `branch-probs`, `child-parents`, `child-names`, `child-probs` | giữ |

### `Table`: `\ProbDefineTable`, `\ProbSolveTable`

| Loại | Hiện nay | Chuẩn mới |
| :--- | :--- | :--- |
| nhập | `counts`, `row-labels`, `col-labels`, `first` | giữ |
| nhập | `probs`, `rows`, `cols` | ? |
| trường | `nrows`, `ncols`, `total`, `independent`, `row-sums`, `col-sums`, `cells`, `branch-names`, `branch-probs` | giữ |

### `Distribution`: `\ProbDefineDistribution`, `\ProbSolveDistribution`, `\ProbDrawDistribution`

| Loại | Hiện nay | Chuẩn mới |
| :--- | :--- | :--- |
| nhập | `kind`, `n`, `p`, `lambda`, `max-k`, `var`, `at` | giữ |
| nhập | `pop`, `success`, `draw` | ? |
| trường | `support`, `pmf`, `cdf`, `mass`, `tail`, `mean`, `variance`, `median`, `mode`, `pmf-at`, `cdf-at`, `sf-at` | giữ |

### `RV`: `\ProbDefineRV`, `\ProbSolveRV`, `\ProbDrawRV`

| Loại | Hiện nay | Chuẩn mới |
| :--- | :--- | :--- |
| nhập | `dist`, `sum` | ? |
| nhập | `var`, `linear`, `markov-a`, `chebyshev-k` | giữ |
| trường | `n`, `x`, `p`, `cdf`, `mean`, `mean-square`, `variance`, `sd`, `median`, `modes` | giữ |

## 6. Lệnh của chuẩn mới

Kiểu nhập, khóa, trường của từng đối tượng: [phụ lục B](../phu-luc-b_doi-tuong.md#fastprob). Ngoài ra mọi gói có `\ProbSetup`, `ProbScope`, `\ProbVal`, `\ProbGet`, `\ProbPrint`, `\ProbClear`, `\ProbShow`, `\ProbExport`.

| Lệnh | Nghĩa | Kiểu nhập | Khóa | Trường | Gói hiện nay |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `\ProbDefineCount`, `\ProbSolveCount`, `\ProbDrawCount` | Phép đếm | 8 | 4 | 1 | có, sẽ mở rộng |
| `\ProbDefineNewton`, `\ProbSolveNewton`, `\ProbDrawNewton` | Khai triển nhị thức | 1 | 5 | 13 | có, sẽ mở rộng |
| `\ProbDefineClassical`, `\ProbSolveClassical`, `\ProbDrawClassical` | Xác suất cổ điển | 1 | 3 | 5 | có, sẽ mở rộng |
| `\ProbDefineUrn`, `\ProbSolveUrn`, `\ProbDrawUrn` | Lấy vật từ hộp | 1 | 5 | 5 | có, sẽ mở rộng |
| `\ProbDefineSampleSpace`, `\ProbSolveSampleSpace`, `\ProbDrawSampleSpace` | Không gian mẫu dạng bảng ô, ví dụ gieo hai xúc xắc | 1 | 3 | 4 | **mới** |
| `\ProbDefineIncExc`, `\ProbSolveIncExc`, `\ProbDrawIncExc` | Nguyên lý bù trừ | 1 | 2 | 8 | có, sẽ mở rộng |
| `\ProbDefineEvents`, `\ProbSolveEvents`, `\ProbDrawEvents` | Xác suất của các biến cố | 1 | 6 | 11 | có, sẽ mở rộng |
| `\ProbDefineTree`, `\ProbSolveTree`, `\ProbDrawTree` | Cây xác suất, xác suất toàn phần, Bayes | 3 | 6 | 14 | có, sẽ mở rộng |
| `\ProbDefineTable`, `\ProbSolveTable`, `\ProbDrawTable` | Bảng xác suất hai chiều | 2 | 5 | 11 | có, sẽ mở rộng |
| `\ProbDefineDistribution`, `\ProbSolveDistribution`, `\ProbDrawDistribution` | Phân phối rời rạc có tên | 6 | 12 | 13 | có, sẽ mở rộng |
| `\ProbDefineRV`, `\ProbSolveRV`, `\ProbDrawRV` | Biến ngẫu nhiên rời rạc cho bằng bảng | 5 | 10 | 13 | có, sẽ mở rộng |
