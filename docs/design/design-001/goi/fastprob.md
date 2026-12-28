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
| `\ProbBayes`<br>`` \ProbBayes{T}[hypothesis=A1,evidence=B,into=bs] `` | Tính xác suất hậu nghiệm Bayes & nghịch đảo bảng/cây | đủ | `\ProbSolveTree{branches, children, hypothesis, evidence}`; cây đảo: `\ProbSolveTree{reverse-of}` |  |
| `\ProbTable`<br>`` \ProbTable{tb}[counts={{38,2},{12,148}}, rows={A,nA}, cols={B,nB}, row-labels={{D},{H}}, col-labels={{P},{N}}] `` | Bảng thống kê chéo $r \times c$ từ số đếm (counts) hoặc xác suất (probs) | đủ | `\ProbSolveTable{counts, row-labels, col-labels, first=row}` |  |
| `\ProbTableToTree`<br>`` \ProbTableToTree{tb}[into=fromtab] `` | Chuyển đổi bảng chéo sang đối tượng cây xác suất theo thứ tự tầng | đủ | `\ProbDrawTable{view=tree}`; bảng khai bằng `\ProbSolveTable{counts, row-labels, col-labels, first=row}` |  |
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
| `\ProbRVTransform`<br>`` \ProbRVTransform{rv}[linear={-2,3}, into=lin] `` | Biến đổi tuyến tính $aX+b$, tổng 2 biến ngẫu nhiên độc lập, cận Markov & Chebyshev | đủ | `\ProbSolveRV{of, linear}`, `\ProbSolveRV{of, copies}`, `\ProbSolveRV{summands}`; chặn Markov, Chebyshev: `\ProbSolveRV{probabilities, markov-a}`, `\ProbSolveRV{probabilities, chebyshev-k}` |  |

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
| `\ProbExplainBayes`<br>`` \ProbExplainBayes{bs} `` | Trình bày lời giải chi tiết công thức xác suất toàn phần / Bayes | đã bỏ | `\ProbPrint{from=b.steps}`: lời giải từng bước |  |
| `\ProbFormatShortAnswer`<br>`` \ProbFormatShortAnswer{cl.prob}[decimals=2, into=\Short] `` | Chuẩn hóa kết quả số cho ô trả lời ngắn (tối đa 4 ký tự, dấu ,/.) | đã bỏ | không giữ trong gói tính: đề thi thuộc kiểu sách (xem câu 4, mục 11 của bản chuẩn) |  |
| `\ProbPrintNewton`<br>`` \ProbPrintNewton{nw} `` | In khai triển Newton, số hạng tổng quát & lời giải tìm hệ số | đã bỏ | `\ProbPrint{from=n.expansion}`, `\ProbPrint{from=n.general-term}`, `\ProbPrint{from=n.steps}` |  |
| `\ProbPrintRVTable`<br>`` \ProbPrintRVTable{rv}[show-cdf=true] `` | In bảng phân bố xác suất, CDF & các đặc trưng $E(X), V(X), \sigma(X)$ | đã bỏ | `\ProbDrawRV{view=table}`, `\ProbDrawDistribution{view=table}` |  |
| `\ProbPrintTable`<br>`` \ProbPrintTable{tb}[mode=percent, highlight=A.B] `` | In bảng thống kê chéo $r \times c$ kèm tổng hàng/cột | đã bỏ | `\ProbDrawTable{view=table}` |  |
| `\ProbPrintTreeTable`<br>`` \ProbPrintTreeTable{T}[highlight=bs] `` | In bảng liệt kê nhánh, xác suất lá & công thức từ \ProbTree | đã bỏ | `\ProbDrawTree{view=table}` |  |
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
| `highlight` | `highlight` |  |
| `layout`, `mode`, `style` | `form`; đường kẻ, màu theo `theme` |  |
| `orientation` | không giữ: bảng phân bố viết ngang như sách giáo khoa |  |
| `show-cdf` | `show`: giá trị `cdf` |  |
| `show-formula`, `show-total-step` | trường Tree.steps |  |
| `show-general-term` | trường Newton.general-term |  |
| `show-levels` | không giữ: thuộc đề thi của kiểu sách |  |
| `show-moments` | trường RV.mean, RV.variance, RV.sd |  |
| `show-totals` | `show`: giá trị `totals` |  |

### Họ khóa `short`

Dùng ở: `\ProbFormatShortAnswer`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `decimal-mark` | theo `locale`: tiếng Việt dùng dấu phẩy |  |
| `decimals` | `decimals` |  |
| `into` | `\ProbGet` với `into` |  |
| `value` | không giữ trong gói tính: đề thi thuộc kiểu sách |  |

### Họ khóa `vẽ`

Dùng ở: `\ProbDrawCDF`, `\ProbDrawDistribution`, `\ProbDrawPascal`, `\ProbDrawSampleSpace`, `\ProbDrawTree`, `\ProbDrawVenn`, `\ProbExportCoords`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `background` | màu nền lấy từ `theme` |  |
| `bar-width`, `cell-size`, `level-sep`, `max-width`, `sibling-sep` | `figure-width`, `figure-height`: cỡ từng phần tự chia theo khung |  |
| `branch-layout`, `layout` | `layout` |  |
| `cell-content` | `view` |  |
| `context` | không giữ: trong TCFigure thì vẽ chung, ngoài thì ra hình riêng |  |
| `event` | `event` |  |
| `export-coords` | `\ProbExport` với `format` |  |
| `height` | `figure-height` |  |
| `highlight`, `highlight-row` | `highlight` |  |
| `highlight-hockey` | `highlight`: hàng, số đầu và số cuối của đường chéo |  |
| `host-surface`, `plot`, `shade`, `surface` | màu nền, cách tô lấy từ `theme` |  |
| `mode` | `view`, `labels` |  |
| `orientation` | `orientation` |  |
| `overlay-from`, `step` | `draw-step`, `overlay` |  |
| `prefix` | không giữ: điểm trong TCFigure mang đúng `id` đã đặt |  |
| `preset`, `theme` | `theme` |  |
| `print` | không giữ: muốn in thì gọi `\ProbPrint` |  |
| `prob-fmt` | `form` |  |
| `rows` | số mũ trong `expr` của Newton |  |
| `show-count` | `show`: giá trị `count` |  |
| `show-guides` | `show`: giá trị `guides` |  |
| `show-joint` | `show`: giá trị `joint` |  |
| `show-jumps` | `show`: giá trị `jumps` |  |
| `show-markers` | `show`: giá trị `markers` |  |
| `show-mean` | `show`: giá trị `mean` |  |
| `show-probs`, `show-values`, `value-labels` | `show-values` |  |
| `show-sd-band` | `show`: giá trị `sd-band` |  |
| `show-universe` | `show`: giá trị `universe` |  |
| `strict` | không giữ: mọi lệnh luôn kiểm chặt; cách báo chọn bằng `on-error` |  |
| `tick-step` | `ticks` |  |
| `width` | `figure-width` |  |
| `x` | `row-labels` |  |
| `x-label`, `y-label` | `axis-labels` |  |
| `y` | `col-labels` |  |

### Họ khóa `ProbBayes`

Dùng ở: `\ProbBayes`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `evidence` | `evidence` |  |
| `hypothesis` | `hypothesis` |  |
| `into` | `\ProbGet` với `into` |  |
| `invert-into` | `reverse-of` |  |

### Họ khóa `ProbBinomial`

Dùng ở: `\ProbBinomial`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `n` | `n` |  |
| `p` | `p` |  |
| `var` | `var` |  |

### Họ khóa `ProbClassical`

Dùng ở: `\ProbClassical`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `complement` | `complement` |  |
| `favorable` | `favorable` |  |
| `omega` | `omega` |  |

### Họ khóa `ProbCount`

Dùng ở: `\ProbCount`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `k` | `k` |  |
| `n` | `n` |  |
| `op` | `op` |  |
| `parts` | `sizes` |  |
| `print` | không giữ: muốn in thì gọi `\ProbPrint` |  |
| `sep` | không giữ: kí hiệu tổ hợp, chỉnh hợp in theo `locale` |  |

### Họ khóa `ProbEvents`

Dùng ở: `\ProbEvents`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `count` | không giữ: số biến cố đếm từ dữ liệu đã khai |  |
| `independent` | `independent` |  |
| `labels` | `names` |  |
| `mutually-exclusive` | `exclusive` |  |
| `p-a`, `p-ab`, `p-abc`, `p-ac`, `p-b`, `p-bc`, `p-c` | `probabilities`: {A: 0.6, B: 0.5, A&B: 0.3} |  |
| `p-a-given-b`, `p-b-given-a` | `probabilities`: {A/B: 0.5} |  |
| `p-a-union-b`, `p-union` | `probabilities`: {A\|B: 0.8} |  |

### Họ khóa `ProbGeometric`

Dùng ở: `\ProbGeometric`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `max-k` | `max-k` |  |
| `p` | `p` |  |
| `var` | `var` |  |

### Họ khóa `ProbHypergeom`

Dùng ở: `\ProbHypergeom`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `draw` | `draws` |  |
| `pop` | `population` |  |
| `success` | `successes` |  |
| `var` | `var` |  |

### Họ khóa `ProbNewton`

Dùng ở: `\ProbNewton`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `expr` | `expr` |  |
| `find-max-coeff` | `find-max-coeff` |  |
| `find-power` | `find-power` |  |
| `order` | `descending` |  |
| `var` | `var` |  |

### Họ khóa `ProbPoisson`

Dùng ở: `\ProbPoisson`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `lambda` | `lambda` |  |
| `max-k` | `max-k` |  |
| `precision` | `decimals` |  |
| `var` | `var` |  |

### Họ khóa `ProbRV`

Dùng ở: `\ProbRV`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `dist` | `probabilities` |  |
| `var` | `var` |  |

### Họ khóa `ProbTable`

Dùng ở: `\ProbTable`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `col-labels`, `cols` | `col-labels` |  |
| `counts` | `counts` |  |
| `probs` | `probabilities` |  |
| `row-labels`, `rows` | `row-labels` |  |

### Họ khóa `ProbTree`

Dùng ở: `\ProbTree`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `branches` | `branches`, `children` |  |
| `labels` | `children`; tên hiển thị là `labels` |  |
| `root-label` | `root-label` |  |

### Họ khóa `ProbUrn`

Dùng ở: `\ProbUrn`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `draw` | `draws` |  |
| `event` | `event` |  |
| `items` | `items` |  |
| `ordered` | `ordered` |  |
| `replace` | `replace` |  |

## 3. Giá trị lựa chọn cũ

### `op` của `\ProbCount`

| Giá trị cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `catalan` | `op=catalan` |  |
| `comb` | `op=comb` |  |
| `comb-rep` | `op=comb-rep` |  |
| `derangement` | `op=derangement` |  |
| `fact` | `op=fact` |  |
| `multinomial` | `op=multinomial` |  |
| `perm` | `op=perm` |  |
| `stirling2` | `op=stirling2` |  |

### `op` của `\ProbRVTransform`

| Giá trị cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `chebyshev-k` | `chebyshev-k` |  |
| `linear` | `linear` |  |
| `markov-a` | `markov-a` |  |
| `sum` | `summands`; cộng các bản sao thì `copies` |  |

### Biến cố có tên sẵn của `\ProbUrn`

| Giá trị cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `all-different` | `event`: viết all-different |  |
| `all-same` | `event`: viết all-same |  |

### Xác suất hỏi ở `\ProbEventQuery`

| Giá trị cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `a-given-b` | `query=A` với `given=B` |  |
| `a-union-b`, `union` | `query`: viết A\|B |  |
| `b-given-a` | `query=B` với `given=A` |  |

### `cell-content`

| Giá trị cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `dot` | `view=dot` |  |
| `none` | `view=dot` với `labels` tắt |  |
| `pair` | `view=pair` |  |
| `sum` | `view=sum` |  |

### `layout` của cây

| Giá trị cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `curved` | `layout=curved` |  |
| `legacy`, `tidy` | không giữ: chỉ còn một cách xếp, luôn cân đối |  |
| `orthogonal` | `layout=orthogonal` |  |
| `straight` | `layout=straight` |  |

### `orientation` của cây

| Giá trị cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `down` | `orientation=down` |  |
| `right` | `orientation=right` |  |

### `value-labels`

| Giá trị cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `all`, `auto`, `mode`, `none` | `show-values`: tất cả, tự động, chỉ cột cao nhất, tắt |  |

### `mode` của `\ProbDrawPascal`

| Giá trị cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `symbol` | `labels`: kí hiệu tổ hợp |  |
| `value` | `labels`: giá trị |  |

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
| `compact`, `textbook` | không giữ: dáng bảng theo `theme` |  |

### khóa `fmt`

| Giá trị cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `auto`, `dec`, `frac` | `form` |  |

### khóa `orientation`

| Giá trị cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `horizontal`, `vertical` | không giữ: bảng phân bố viết ngang như sách giáo khoa |  |

### khóa `layout`

| Giá trị cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |

## 4. Trường kết quả cũ

Các trường được đọc trong bài test và tài liệu của gói cũ. `N` là một số bất kỳ.

| Trường cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `at-least.N` | trường IncExc.at-least |  |
| `cdf.N` | trường RV.cdf, Distribution.cdf |  |
| `cell.N.N` | trường Table.cells |  |
| `complement-prob` | trường Classical.complement-prob |  |
| `denominator` | trường Tree.denominator |  |
| `ex2` | trường RV.mean-square, Distribution.mean-square |  |
| `exactly.N` | trường IncExc.exactly |  |
| `kind` | trường chung `type` |  |
| `mean` | trường RV.mean, Distribution.mean |  |
| `median` | trường RV.median, Distribution.median |  |
| `mode` | trường RV.modes, Distribution.mode |  |
| `n-a` | trường Classical.n-a, Urn.n-a |  |
| `n-omega` | trường Classical.n-omega, Urn.n-omega |  |
| `npv`, `posterior`, `ppv` | trường Tree.posterior: chọn `hypothesis` và `evidence` tương ứng |  |
| `p-a`, `p-ab`, `p-abc`, `p-ac`, `p-b`, `p-bc`, `p-c` | trường Events.query-prob với `query` |  |
| `p-a-given-b`, `p-b-given-a` | trường Events.p-given |  |
| `p-a-union-b`, `p-union` | trường Events.p-union |  |
| `p-col.N` | trường Table.col-sums |  |
| `p-cond.N` | trường Table.cond-probs, Tree.cond-probs |  |
| `p-joint.N` | trường Table.joint-probs, Tree.joint-probs |  |
| `p-leaf`, `p-leaf.N` | trường Tree.leaf-probs |  |
| `p-neither` | trường Events.p-neither |  |
| `p-node.N` | trường Tree.node-probs |  |
| `p-only-a`, `p-only-b` | trường Events.p-only |  |
| `p-row.N` | trường Table.row-sums |  |
| `pmf.N` | trường RV.p, Distribution.pmf |  |
| `prob` | trường chung: Classical.prob, Urn.prob, Tree.prob |  |
| `prob-ge.N`, `prob-gt.N` | trường RV.sf-at, Distribution.sf-at với `at` |  |
| `prob-range.N.N` | trường RV.range-prob, Distribution.range-prob |  |
| `sd` | trường RV.sd, Distribution.sd |  |
| `tail` | trường Distribution.tail |  |
| `term-count` | trường Newton.term-count |  |
| `total` | trường Table.total |  |
| `union` | trường IncExc.union |  |
| `var` | trường RV.variance, Distribution.variance |  |

## 5. Gói hiện nay

### `Count`: `\ProbDefineCount`, `\ProbSolveCount`

| Loại | Hiện nay | Chuẩn mới |
| :--- | :--- | :--- |
| nhập | `op`, `n`, `k` | giữ |
| nhập | `parts` | `sizes` |
| trường | `value` | giữ |

### `Newton`: `\ProbDefineNewton`, `\ProbSolveNewton`, `\ProbDrawNewton`

| Loại | Hiện nay | Chuẩn mới |
| :--- | :--- | :--- |
| nhập | `expr`, `var`, `find-power`, `find-max-coeff` | giữ |
| nhập | `order` | `descending` |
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
| nhập | `draw` | `draws` |
| trường | `n-a`, `n-omega`, `prob`, `complement-count`, `complement-prob` | giữ |

### `IncExc`: `\ProbDefineIncExc`, `\ProbSolveIncExc`, `\ProbDrawIncExc`

| Loại | Hiện nay | Chuẩn mới |
| :--- | :--- | :--- |
| nhập | `sets` | `counts` |
| nhập | `universe` | giữ |
| trường | `universe`, `union`, `neither`, `prob-union`, `prob-neither`, `at-least`, `exactly`, `exactly-zero` | giữ |

### `Events`: `\ProbDefineEvents`, `\ProbSolveEvents`, `\ProbDrawEvents`

| Loại | Hiện nay | Chuẩn mới |
| :--- | :--- | :--- |
| nhập | `count` | không giữ: số biến cố đếm từ dữ liệu đã khai |
| nhập | `names`, `independent`, `query`, `given` | giữ |
| nhập | `event-probs` | `probabilities` |
| nhập | `mutually-exclusive` | `exclusive` |
| trường | `names`, `regions`, `region-probs`, `is-independent`, `is-exclusive`, `p-union`, `p-neither`, `p-given`, `query-prob`, `query-regions` | giữ |

### `Tree`: `\ProbDefineTree`, `\ProbSolveTree`, `\ProbDrawTree`

| Loại | Hiện nay | Chuẩn mới |
| :--- | :--- | :--- |
| nhập | `branches`, `children`, `root-label`, `event`, `hypothesis`, `evidence` | giữ |
| nhập | `ask` | không giữ: hỏi gì thì ghi khóa nấy, `event` hoặc `hypothesis` với `evidence` |
| trường | `prob`, `complement`, `numerator`, `denominator`, `posterior`, `branch-names`, `branch-probs`, `child-parents`, `child-names`, `child-probs` | giữ |

### `Table`: `\ProbDefineTable`, `\ProbSolveTable`

| Loại | Hiện nay | Chuẩn mới |
| :--- | :--- | :--- |
| nhập | `counts`, `row-labels`, `col-labels`, `first` | giữ |
| nhập | `probs` | `probabilities` |
| nhập | `rows` | `row-labels` |
| nhập | `cols` | `col-labels` |
| trường | `nrows`, `ncols`, `total`, `independent`, `row-sums`, `col-sums`, `cells`, `branch-names`, `branch-probs` | giữ |

### `Distribution`: `\ProbDefineDistribution`, `\ProbSolveDistribution`, `\ProbDrawDistribution`

| Loại | Hiện nay | Chuẩn mới |
| :--- | :--- | :--- |
| nhập | `kind`, `n`, `p`, `lambda`, `max-k`, `var`, `at` | giữ |
| nhập | `pop` | `population` |
| nhập | `success` | `successes` |
| nhập | `draw` | `draws` |
| trường | `support`, `pmf`, `cdf`, `mass`, `tail`, `mean`, `variance`, `median`, `mode`, `pmf-at`, `cdf-at`, `sf-at` | giữ |

### `RV`: `\ProbDefineRV`, `\ProbSolveRV`, `\ProbDrawRV`

| Loại | Hiện nay | Chuẩn mới |
| :--- | :--- | :--- |
| nhập | `dist` | `probabilities` |
| nhập | `var`, `linear`, `markov-a`, `chebyshev-k` | giữ |
| nhập | `sum` | `copies` |
| trường | `n`, `x`, `p`, `cdf`, `mean`, `mean-square`, `variance`, `sd`, `median`, `modes` | giữ |

## 6. Lệnh của chuẩn mới

Kiểu nhập, khóa, trường của từng đối tượng: [phụ lục B](../phu-luc-b_doi-tuong.md#fastprob). Ngoài ra mọi gói có `\ProbSetup`, `ProbScope`, `\ProbVal`, `\ProbGet`, `\ProbPrint`, `\ProbClear`, `\ProbShow`, `\ProbExport`.

| Lệnh | Nghĩa | Kiểu nhập | Khóa | Trường | Gói hiện nay |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `\ProbDefineCount`, `\ProbSolveCount`, `\ProbDrawCount` | Phép đếm | 8 | 4 | 2 | có, sẽ mở rộng |
| `\ProbDefineNewton`, `\ProbSolveNewton`, `\ProbDrawNewton` | Khai triển nhị thức | 1 | 5 | 15 | có, sẽ mở rộng |
| `\ProbDefineClassical`, `\ProbSolveClassical`, `\ProbDrawClassical` | Xác suất cổ điển | 1 | 3 | 5 | có, sẽ mở rộng |
| `\ProbDefineUrn`, `\ProbSolveUrn`, `\ProbDrawUrn` | Lấy vật từ hộp | 1 | 5 | 5 | có, sẽ mở rộng |
| `\ProbDefineSampleSpace`, `\ProbSolveSampleSpace`, `\ProbDrawSampleSpace` | Không gian mẫu dạng bảng ô, ví dụ gieo hai xúc xắc | 1 | 3 | 4 | **mới** |
| `\ProbDefineIncExc`, `\ProbSolveIncExc`, `\ProbDrawIncExc` | Nguyên lý bù trừ | 1 | 2 | 8 | có, sẽ mở rộng |
| `\ProbDefineEvents`, `\ProbSolveEvents`, `\ProbDrawEvents` | Xác suất của các biến cố | 1 | 6 | 11 | có, sẽ mở rộng |
| `\ProbDefineTree`, `\ProbSolveTree`, `\ProbDrawTree` | Cây xác suất, xác suất toàn phần, Bayes | 4 | 7 | 15 | có, sẽ mở rộng |
| `\ProbDefineTable`, `\ProbSolveTable`, `\ProbDrawTable` | Bảng xác suất hai chiều | 2 | 5 | 11 | có, sẽ mở rộng |
| `\ProbDefineDistribution`, `\ProbSolveDistribution`, `\ProbDrawDistribution` | Phân phối rời rạc có tên | 6 | 12 | 15 | có, sẽ mở rộng |
| `\ProbDefineRV`, `\ProbSolveRV`, `\ProbDrawRV` | Biến ngẫu nhiên rời rạc cho bằng bảng | 5 | 10 | 14 | có, sẽ mở rộng |
