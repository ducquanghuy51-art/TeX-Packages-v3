# `fastseq`: gói cũ, gói hiện nay, chuẩn mới

Sinh bằng `python3 docs/design/design-001/kiem.py`; sửa ở `cach-viet-moi.txt` và `goi/*.map`, không sửa tay tệp này. Ghi `bỏ` hoặc ý kiến vào cột *Bạn quyết*; để trống là đồng ý.

| Phần | Số lượng |
| :--- | :--- |
| 1. Lệnh cũ | 51: 44 có cách viết mới, 2 đã có cách khác thay, 5 đề nghị không khôi phục |
| 2. Khóa cũ, đếm theo từng họ | 219 |
| 3. Giá trị lựa chọn cũ | 38 |
| 4. Trường kết quả cũ | 75 |
| 5. Gói hiện nay | 4 đối tượng, 12 lệnh, 18 khóa, 19 trường |
| 6. Chuẩn mới | 7 đối tượng |

## 1. Từng lệnh cũ

Dòng thứ hai trong ô đầu là một lời gọi thật ở tài liệu hoặc bài test cũ; không có thì là chữ ký.

### 1. Cấu hình, Phiên bản & Phạm vi

| Lệnh cũ | Công dụng | Gói hiện nay | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- | :--- | :--- |
| `\SeqClearWorkspace` | Xóa toàn bộ đối tượng đã đăng ký trong phiên làm việc hiện tại. | lệnh chung | `\SeqClear{}`: không ghi `id` thì xóa hết đối tượng của gói |  |
| `\SeqRequireVersion`<br>`` \SeqRequireVersion{3.0.0} `` | Kiểm tra phiên bản tối thiểu, phát lỗi version-too-old nếu cũ hơn. | đã bỏ | đã thay: ngày tối thiểu viết ở `\usepackage{gói}[năm/tháng/ngày]` của LaTeX |  |
| `\SeqScopeBegin` | Mở phạm vi đối tượng cục bộ (đánh dấu số lượng đối tượng hiện có). | lệnh chung | `\begin{SeqScope}[…]` |  |
| `\SeqScopeEnd` | Đóng phạm vi và dọn các đối tượng được tạo kể từ \SeqScopeBegin. | lệnh chung | `\end{SeqScope}` |  |
| `\SeqSetup`<br>`` \SeqSetup{on-error=warning, locale=vi, backend=exact} `` | Thiết lập cấu hình toàn cục (on-error, locale, backend). | lệnh chung | giữ: `\SeqSetup{khóa=giá trị}` |  |
| `\SeqSetupPop` | Khôi phục trạng thái cấu hình \SeqSetup từ đỉnh ngăn xếp. | lệnh chung | `\end{SeqScope}` |  |
| `\SeqSetupPush` | Lưu trạng thái cấu hình \SeqSetup hiện tại lên ngăn xếp. | lệnh chung | `\begin{SeqScope}[khóa=giá trị]`: thiết lập chỉ có tác dụng trong môi trường |  |
| `\SeqVersion` | Trả về chuỗi phiên bản gói hiện tại (3.0.0). | đã bỏ | không giữ: số phiên bản và ngày có trong tệp log của LaTeX |  |
| `\SeqVersionDate` | Trả về ngày phát hành phiên bản gói (2026-11-22). | đã bỏ | không giữ: số phiên bản và ngày có trong tệp log của LaTeX |  |

### 2. Cấp số, Dãy số, Truy hồi & Quy nạp

| Lệnh cũ | Công dụng | Gói hiện nay | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- | :--- | :--- |
| `\SeqAP`<br>`` \SeqAP{ap1}[u1=1, d=3] `` | Khởi tạo cấp số cộng từ (u1,d), given hoặc insert/between. | một phần: mất tìm cấp số từ hai số hạng bất kỳ (given), chèn số hạng (insert, between) | `\SeqSolveProgression{kind=ap, first-term, diff, n}`, `\SeqSolveProgression{kind=ap, given}`, `\SeqSolveProgression{kind=ap, between, insert}` |  |
| `\SeqCheck`<br>`` \SeqCheck{timM}[type=ap, param=m, terms={m-1, 2*m+1, m^2+3}] `` | Kiểm tra dãy là CSC/CSN hoặc giải phương trình tìm tham số m. | một phần: mất tìm tham số để dãy là cấp số | `\SeqSolveProgression{terms, param}` |  |
| `\SeqDiff`<br>`` \SeqDiff{sq}[terms={1, 4, 9, 16, 25}, max-order=3] `` | Lập bảng sai phân hữu hạn $\Delta^k u_i$ và nội suy đa thức Newton. | một phần: trường diffs | trường Formula.diffs |  |
| `\SeqFormula`<br>`` \SeqFormula{dayA}[var=n, expr={(3*n - 2)/(n + 1)}] `` | Khởi tạo dãy số từ công thức tổng quát $u_n = f(n)$ và phân tích đơn điệu/bị chặn. | một phần: mất chỉ số bắt đầu, đổi tên biến | `\SeqSolveFormula{expr, n, start, var}` |  |
| `\SeqGP`<br>`` \SeqGP{Bong}[u1=10, q=3/5] `` | Khởi tạo cấp số nhân, xử lý sign, infinite_sum, bouncing_distance. | một phần: mất tìm cấp số từ hai số hạng bất kỳ (given), chèn số hạng (insert, between) | `\SeqSolveProgression{kind=gp, first-term, ratio, n}`, `\SeqSolveProgression{kind=gp, given}` |  |
| `\SeqInduction`<br>`` \SeqInduction{ind1}[type=sum, var=k, lhs={k^2}, rhs={n*(n+1)*(2*n+1)/6}, base=1] `` | Kiểm chứng chứng minh quy nạp (sum, div, ineq, strong). | đã bỏ | `\SeqSolveInduction{kind=sum, expr, rhs, start}`, `\SeqSolveInduction{kind=divisibility, expr, divisor, start}`, `\SeqSolveInduction{kind=inequality, ineq, start}`, `\SeqSolveInduction{kind=strong, recurrence, init, rhs}` |  |
| `\SeqRecurrence`<br>`` \SeqRecurrence{rec1}[init={2}, expr={(1/2)*u_n + 3}] `` | Khởi tạo dãy truy hồi tuyến tính/phi tuyến, tìm nghiệm đặc trưng & công thức kín. | một phần: Formula init | `\SeqSolveFormula{recurrence, init, n}` |  |
| `\SeqRepeatDecimal`<br>`` \SeqRepeatDecimal{rd1}[value={-2,1(45)}] `` | Đổi số thập phân vô hạn tuần hoàn sang phân số tối giản BigRat. | mất | `\SeqSolveDecimal{decimal}` |  |
| `\SeqTransform`<br>`` \SeqTransform{dayA}[op=even, into=dayChan] `` | Tạo dãy mới bằng phép biến đổi (even, odd, shift, add, mul, map). | mất | `\SeqSolveFormula{sequence, op=shift, shift-by}` |  |

### 3. Tổng, Chỉ số & Giới hạn Dãy số

| Lệnh cũ | Công dụng | Gói hiện nay | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- | :--- | :--- |
| `\SeqFindIndex`<br>`` \SeqFindIndex{ap1}[cond={S_n >= 100}, into=idx1] `` | Giải ngược tìm chỉ số n nhỏ nhất thỏa điều kiện u_n hoặc S_n. | một phần: chỉ theo tổng đạt target | trường Formula.found-index của `\SeqSolveFormula{expr, where}` |  |
| `\SeqLimit`<br>`` \SeqLimit{}[expr={sqrt(n^2 + 4*n) - n}, var=n, into=limCan] `` | Tính giới hạn 6 dạng THPT và tìm mốc hội tụ $N_0(\varepsilon)$. | một phần: trường limit | trường Formula.limit |  |
| `\SeqSum`<br>`` \SeqSum{tele}[var=k, expr={1/(k*(k+1))}, from=1, to=99, closed-form=true] `` | Tính tổng hữu hạn chính xác BigRat (Faulhaber, telescoping, CSC$\times$CSN). | một phần: mất công thức thu gọn của tổng | `\SeqSolveSum{expr, lower, upper, var}` |  |

### 4. Toán Tài chính (Lãi, Tiết kiệm & Vay trả nợ)

| Lệnh cũ | Công dụng | Gói hiện nay | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- | :--- | :--- |
| `\FinAnnuity`<br>`` \FinAnnuity{quy1}[principal=500000000, rate=0.6\%, rate-unit=monthly, withdraw=6000000] `` | Tính quỹ rút tiền định kỳ, số kỳ tối đa cạn quỹ & hiện giá NPV. | một phần: mất đầu kỳ hay cuối kỳ, cách trả, làm tròn | `\SeqSolveFinance{kind=annuity, principal, rate, periods, timing}`; biết khoản rút, tìm số kì: `\SeqSolveFinance{kind=annuity, principal, rate, withdraw}` |  |
| `\FinCompare`<br>`` \FinCompare{ssVay}[first=vayDeu, second=vayGoc, labels={Trả đều, Gốc đều}] `` | Đối chiếu chênh lệch tổng lãi, số dư cuối kỳ & phương án tối ưu giữa 2 gói. | mất | `\SeqSolvePlans{plans, names}` |  |
| `\FinCompound`<br>`` \FinCompound{tk1}[principal=100000000, rate=6\%, years=5, inflation=3\%] `` | Tính lãi kép rời rạc/liên tục ($Pe^{rt}$), EAR, sức mua lạm phát & giải ngược. | một phần: mất mục tiêu, lạm phát, kỳ ghép lãi, làm tròn | `\SeqSolveFinance{kind=compound, principal, rate, periods, compounding, inflation}`; tính ngược: `\SeqSolveFinance{kind=compound-goal, threshold, principal, rate}` |  |
| `\FinLoan`<br>`` \FinLoan{vayDeu}[principal=120000000, rate=0.75\%, rate-unit=monthly, months=6, method=equal-payment] `` | Lập lịch trả nợ vay (equal-payment / equal-principal), kỳ cuối $B_N=0$. | một phần: mất đầu kỳ hay cuối kỳ, cách trả, làm tròn | `\SeqSolveFinance{kind=loan, principal, rate, periods, method=equal-principal, round-to}`; biết khoản trả, tìm số kì: `\SeqSolveFinance{kind=loan-by-payment, principal, rate, payment}` |  |
| `\FinSavings`<br>`` \FinSavings{sav1}[deposit=5000000, rate=0.5\%, rate-unit=monthly, target=100000000, timing=begin] `` | Giải gửi tiết kiệm định kỳ đầu/cuối kỳ và giải ngược mức gửi/số tháng. | một phần: dùng annuity | `\SeqSolveFinance{kind=savings, payment, rate, periods, principal, timing}`; tính mức gửi hoặc số kì: `\SeqSolveFinance{kind=savings-goal, threshold, rate, periods}` |  |
| `\FinSimple`<br>`` \FinSimple{fs1}[principal=100000000, rate=6\%, years=3] `` | Tính lãi đơn $A = P(1+rt)$ và giải ngược $P, r, t$. | một phần: mất tìm số kỳ để đạt mục tiêu, kỳ theo tháng hoặc năm | `\SeqSolveFinance{kind=simple, principal, rate, periods, period-unit}`; tính ngược: `\SeqSolveFinance{kind=simple-goal, threshold, principal, rate}` |  |

### 5. Truy xuất Giá trị & Payload

| Lệnh cũ | Công dụng | Gói hiện nay | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- | :--- | :--- |
| `\SeqGet`<br>`` \SeqGet{ap1.term.5}[into=\ketqua] `` | Kích hoạt Lazy Cache và gán giá trị thô cục bộ vào \macro (chặn 15 macro bảo vệ). | lệnh chung | giữ: `\SeqGet{from=id.trường, into=\tên}` |  |
| `\SeqPrint`<br>`` \SeqPrint{ap1.term.5} `` | Kích hoạt Lazy Cache và in giá trị theo định dạng frac/dec/surd/money/percent. | lệnh chung | giữ: `\SeqPrint{from=id.trường, form, decimals}` |  |
| `\SeqVal`<br>`` \SeqVal{ap1.u1} `` | Trả thô giá trị thuộc tính $O(1)$ mở rộng hoàn toàn (không kích hoạt Lazy Cache). | lệnh chung | giữ: `\SeqVal{id.trường}` |  |
| `\SeqValStrict`<br>`` \SeqValStrict{ap1.term.4} `` | Truy xuất thuộc tính (kích hoạt Lazy Cache) và phát lỗi l3msg nếu thiếu id hoặc trường. | lệnh chung | đã thay: `\SeqVal`, luôn báo lỗi khi tên hoặc trường không có |  |

### 6. Bảng biểu, Lời giải & Đề thi THPT

| Lệnh cũ | Công dụng | Gói hiện nay | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- | :--- | :--- |
| `\FinExplainPlan`<br>`` \FinExplainPlan{ssVay} `` | Sinh đoạn phân tích tài chính & so sánh phương án tiếng Việt. | đã bỏ | `\SeqPrint{from=v.steps}` |  |
| `\FinPrintSchedule`<br>`` \FinPrintSchedule{vayDeu}[rows={head-tail:3,2}, unit-scale=1e6] `` | In bảng lịch trả nợ 6 cột, hỗ trợ head-tail:h,t và longtable. | đã bỏ | `\SeqDrawFinance{view=table}` |  |
| `\SeqBuildTrueFalse`<br>`` \SeqBuildTrueFalse{vayDeu}[seed=2026, into=tfFin] `` | Sinh bộ 4 mệnh đề Đúng/Sai THPT 2025+ (NB/TH/VD/VDC) theo seed. | đã bỏ | không giữ trong gói tính: đề thi thuộc kiểu sách (xem câu 4, mục 11 của bản chuẩn) |  |
| `\SeqExplainLimit`<br>`` \SeqExplainLimit{limA}[style=textbook] `` | Sinh lời giải giới hạn theo 6 dạng THPT kèm đơn điệu & mốc $N_0(\varepsilon)$. | đã bỏ | `\SeqPrint{from=u.steps}` |  |
| `\SeqExplainProgression`<br>`` \SeqExplainProgression{ap1} `` | Sinh lời giải tự luận tiếng Việt chuẩn SGK cho cấp số & chỉ số. | đã bỏ | `\SeqPrint{from=u.steps}` |  |
| `\SeqFormatShortAnswer`<br>`` \SeqFormatShortAnswer{tk1.final_amount}[unit-scale=1e6, decimals=0] `` | Làm tròn Half-Away-From-Zero, kiểm tra $\le 4$ ký tự cho phần III THPT. | đã bỏ | không giữ trong gói tính: đề thi thuộc kiểu sách (xem câu 4, mục 11 của bản chuẩn) |  |
| `\SeqPrintInduction`<br>`` \SeqPrintInduction{ind1} `` | Xuất khung chứng minh quy nạp 3 bước Chuyên đề 10.1. | đã bỏ | `\SeqPrint{from=ind.steps}`: ba bước chứng minh; khung trình bày thuộc kiểu sách |  |
| `\SeqPrintTermsTable`<br>`` \SeqPrintTermsTable{ap1}[from=1, to=6, show-sum=true] `` | In bảng số hạng ngang/dọc (tự tách $>10$ cột) hoặc tam giác sai phân. | đã bỏ | `\SeqDrawFormula{view=table}`, `\SeqDrawProgression{view=table}`; bảng sai phân là trường Formula.diffs |  |
| `\SeqPrintTrueFalseItems`<br>`` \SeqPrintTrueFalseItems{tfFin}[mode=student, layout=1col] `` | In 4 mệnh đề theo chế độ student / key / solution, 1col / 2col. | đã bỏ | không giữ trong gói tính: đề thi thuộc kiểu sách (xem câu 4, mục 11 của bản chuẩn) |  |

### 7. Vẽ TikZ — Dãy số & Xuất Tọa độ

| Lệnh cũ | Công dụng | Gói hiện nay | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- | :--- | :--- |
| `\SeqDrawCobweb`<br>`` \SeqDrawCobweb{rec1}[steps=5, range={0, 7}, width=5.5cm] `` | Vẽ biểu đồ mạng nhện $y=x$, $y=f(x)$ (80 điểm mẫu) & điểm bất động. | mất | `\SeqDrawFormula{view=cobweb, draw-step}` |  |
| `\SeqDrawGeometric`<br>`` \SeqDrawGeometric{gp1}[mode=bouncing-ball, steps=4, width=6cm] `` | Vẽ mô hình hình học CSN (bouncing-ball, nested-square, nested-triangle). | mất | `\SeqDrawProgression{view=nested-squares}`; ba kiểu hình ở khóa `view` |  |
| `\SeqDrawPartialSums`<br>`` \SeqDrawPartialSums{gp1}[count=6, show-infinite-line=true, width=6cm, height=3.8cm] `` | Vẽ biểu đồ cột tổng riêng phần $S_n$ và đường tiệm cận $S_\infty$. | một phần: hình có, mọi tùy chọn vẽ đã mất | `\SeqDrawSum{show, show-values}` |  |
| `\SeqDrawPlot`<br>`` \SeqDrawPlot{dayA}[theme=modern-color, count=10, limit=limA, show-epsilon-band=true, width=6.5cm, height=3.8cm] `` | Vẽ đồ thị rời rạc $(n, u_n)$, đường $y=L$, băng $\varepsilon$, hỗ trợ step=beamer. | một phần: hình có, mọi tùy chọn vẽ đã mất | `\SeqDrawFormula{view=points, show, labels}` |  |
| `\SeqExportCoords`<br>`` \SeqExportCoords{dayA}[prefix=pt, count=4, width=5cm, height=3cm] `` | Xuất tọa độ đã co giãn thành \coordinate ( ) trong tikzpicture. | mất | `\SeqExport{format=tikz}` |  |

### 8. Vẽ TikZ — Toán Tài chính

| Lệnh cũ | Công dụng | Gói hiện nay | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- | :--- | :--- |
| `\FinDrawBreakdown`<br>`` \FinDrawBreakdown{vayDeu}[theme=exam-bw, unit-scale=1e6, show-balance-line=true, width=6.5cm] `` | Vẽ cột chồng Gốc + Lãi (hỗ trợ pattern đen trắng) kèm đường dư nợ. | một phần: cột gốc và lãi | `\SeqDrawFinance{view=breakdown}` |  |
| `\FinDrawCashFlow`<br>`` \FinDrawCashFlow{vayDeu}[unit-scale=1e6, width=6.5cm] `` | Vẽ trục thời gian dòng tiền kỳ $0 \dots N$. | mất | `\SeqDrawFinance{view=cash-flow}` |  |
| `\FinDrawCompare`<br>`` \FinDrawCompare{ssVay}[unit-scale=1e6, width=6.5cm] `` | Vẽ biểu đồ cột đối chiếu 2 phương án tài chính. | mất | `\SeqDrawPlans{view=bars}` |  |

### 9. Hệ thống Theme

| Lệnh cũ | Công dụng | Gói hiện nay | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- | :--- | :--- |
| `\SeqDefineTheme`<br>`` \SeqDefineTheme{my-seq}[sgk-vietnam]{bg=white} `` | Định nghĩa theme mới kế thừa (mặc định sgk-vietnam) và ghi đè . | lệnh chung | `\TCDefineTheme`, chung cho mọi gói |  |
| `\SeqTheme`<br>`` \SeqTheme{my-seq} `` | Áp dụng theme cục bộ (\SeqTheme) hoặc toàn cục (\SeqTheme*). | lệnh chung | `\TCTheme{name=…, for=…}`, chung cho mọi gói |  |
| `\SeqThemeStyle`<br>`` \SeqThemeStyle{theme} `` | Truy xuất giá trị tham số style hiện hành (bg, fg, primary, line-width...). | lệnh chung | `\TCToken{…}` để lấy một màu hoặc nét của theme |  |

## 2. Từng khóa cũ

Một họ khóa là một bảng khóa trong mã gói cũ; nhiều lệnh có thể dùng chung một họ. Khóa có gạch dưới và gạch ngang là một.

### Họ khóa `setup`

Dùng ở: `\SeqSetup`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `backend` | không giữ: gói tự chọn cách tính, không để người viết chọn |  |
| `locale` | `locale` |  |
| `on-error` | `on-error` |  |

### Họ khóa `induction`

Dùng ở: `\SeqInduction`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `base` | `start` |  |
| `divisor` | `divisor` |  |
| `expr`, `lhs` | `expr`; với bất đẳng thức là `ineq` |  |
| `k-symbol`, `var` | `var` |  |
| `rel` | dấu viết ngay trong `ineq` |  |
| `rhs` | `rhs` |  |
| `type` | `kind` |  |
| `verify-up-to` | `n` |  |

### Họ khóa `ap`

Dùng ở: `\SeqAP`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `between` | `between` |  |
| `d` | `diff` |  |
| `given` | `given` |  |
| `insert` | `insert` |  |
| `name` | `id` |  |
| `u1` | `first-term` |  |

### Họ khóa `gp`

Dùng ở: `\SeqGP`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `between` | `between` |  |
| `given` | `given` |  |
| `insert` | `insert` |  |
| `name` | `id` |  |
| `q` | `ratio` |  |
| `sign` | `sign` |  |
| `u1` | `first-term` |  |

### Họ khóa `check`

Dùng ở: `\SeqCheck`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `param` | `param` |  |
| `terms` | `terms` |  |
| `type` | không giữ: xét cả hai, đọc trường Progression.is-ap, Progression.is-gp |  |

### Họ khóa `repeat-decimal`

Dùng ở: `\SeqRepeatDecimal`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `value` | `decimal` |  |

### Họ khóa `formula`

Dùng ở: `\SeqFormula`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `expr` | `expr` |  |
| `name` | `id` |  |
| `start-index` | `start` |  |
| `var` | `var` |  |

### Họ khóa `diff`

Dùng ở: `\SeqDiff`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `count` | `n` |  |
| `max-order` | `max-order` |  |
| `of` | `sequence` |  |
| `start-index` | `start` |  |
| `terms` | `terms` |  |

### Họ khóa `transform`

Dùng ở: `\SeqTransform`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `expr` | `expr` |  |
| `first` | `sequence` |  |
| `into` | `\SeqGet` với `into` |  |
| `op` | `op` |  |
| `second` | `second` |  |
| `shift-by` | `shift-by` |  |

### Họ khóa `recurrence`

Dùng ở: `\SeqRecurrence`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `closed-form` | trường Formula.closed-form |  |
| `expr` | `recurrence` |  |
| `init` | `init` |  |
| `name` | `id` |  |

### Họ khóa `limit`

Dùng ở: `\SeqLimit`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `epsilon` | `epsilon` |  |
| `expr` | `expr` |  |
| `into` | `\SeqGet` với `into` |  |
| `method` | không giữ: gói tự nhận dạng, đọc trường Formula.limit-form |  |
| `var` | `var` |  |

### Họ khóa `fin-simple`

Dùng ở: `\FinSimple`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `currency` | không giữ: đơn vị tiền viết trong câu văn hoặc ở `axis-labels` |  |
| `id` | `id` |  |
| `months`, `years` | `periods` với `period-unit` |  |
| `periods` | `periods` |  |
| `principal` | `principal` |  |
| `rate` | `rate` |  |
| `rate-unit` | `rate-unit` |  |
| `round-to` | `round-to` |  |
| `target` | `threshold` |  |

### Họ khóa `fin-compound`

Dùng ở: `\FinCompound`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `compounding` | `compounding` |  |
| `currency` | không giữ: đơn vị tiền viết trong câu văn hoặc ở `axis-labels` |  |
| `id` | `id` |  |
| `inflation` | `inflation` |  |
| `months`, `years` | `periods` với `period-unit` |  |
| `periods` | `periods` |  |
| `principal` | `principal` |  |
| `rate` | `rate` |  |
| `rate-unit` | `rate-unit` |  |
| `round-to` | `round-to` |  |
| `target` | `threshold` |  |

### Họ khóa `fin-savings`

Dùng ở: `\FinSavings`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `currency` | không giữ: đơn vị tiền viết trong câu văn hoặc ở `axis-labels` |  |
| `deposit` | `payment` |  |
| `id` | `id` |  |
| `inflation` | `inflation` |  |
| `initial` | `principal` |  |
| `months` | `periods` với `period-unit` |  |
| `periods` | `periods` |  |
| `rate` | `rate` |  |
| `rate-unit` | `rate-unit` |  |
| `round-to` | `round-to` |  |
| `target` | `threshold` |  |
| `timing` | `timing` |  |

### Họ khóa `fin-loan`

Dùng ở: `\FinLoan`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `currency` | không giữ: đơn vị tiền viết trong câu văn hoặc ở `axis-labels` |  |
| `id` | `id` |  |
| `method` | `method` |  |
| `months` | `periods` với `period-unit` |  |
| `payment` | `payment` |  |
| `periods` | `periods` |  |
| `principal` | `principal` |  |
| `rate` | `rate` |  |
| `rate-unit` | `rate-unit` |  |
| `round-to` | `round-to` |  |

### Họ khóa `fin-annuity`

Dùng ở: `\FinAnnuity`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `currency` | không giữ: đơn vị tiền viết trong câu văn hoặc ở `axis-labels` |  |
| `id` | `id` |  |
| `months` | `periods` với `period-unit` |  |
| `periods` | `periods` |  |
| `principal` | `principal` |  |
| `rate` | `rate` |  |
| `rate-unit` | `rate-unit` |  |
| `round-to` | `round-to` |  |
| `timing` | `timing` |  |
| `withdraw` | `withdraw` |  |

### Họ khóa `fin-compare`

Dùng ở: `\FinCompare`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `first`, `second` | `plans` |  |
| `id` | `id` |  |
| `labels` | `names` |  |

### Họ khóa `find-index`

Dùng ở: `\SeqFindIndex`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `cond` | `where` |  |
| `into` | `\SeqGet` với `into` |  |
| `max-n` | không giữ: giới hạn do gói đặt, quá giới hạn thì báo lỗi rõ |  |

### Họ khóa `sum`

Dùng ở: `\SeqSum`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `closed-form` | trường Sum.closed-form |  |
| `expr` | `expr` |  |
| `from` | `lower` |  |
| `of` | `expr`: tên một Formula đã khai |  |
| `to` | `upper` |  |
| `var` | `var` |  |

### Họ khóa `print`

Dùng ở: `\FinExplainPlan`, `\SeqExplainLimit`, `\SeqExplainProgression`, `\SeqPrint`, `\SeqPrintInduction`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `decimal-mark` | theo `locale`: tiếng Việt dùng dấu phẩy |  |
| `decimals` | `decimals` |  |
| `fmt`, `unit-scale` | `form` |  |
| `id` | `id` |  |

### Họ khóa `get`

Dùng ở: `\SeqGet`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `id` | `id` |  |
| `into` | `\SeqGet` với `into` |  |

### Họ khóa `build-tf`

Dùng ở: `\SeqBuildTrueFalse`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `into` | `\SeqGet` với `into` |  |
| `seed` | `seed` |  |

### Họ khóa `print-tf`

Dùng ở: `\SeqPrintTrueFalseItems`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `layout`, `mode` | không giữ trong gói tính: đề thi thuộc kiểu sách |  |
| `show-levels` | không giữ: thuộc đề thi của kiểu sách |  |

### Họ khóa `short-answer`

Dùng ở: `\SeqFormatShortAnswer`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `decimal-mark` | theo `locale`: tiếng Việt dùng dấu phẩy |  |
| `decimals` | `decimals` |  |
| `into` | `\SeqGet` với `into` |  |
| `unit-scale` | không giữ trong gói tính: đề thi thuộc kiểu sách |  |

### Họ khóa `tikz-plot`

Dùng ở: `\SeqDrawPlot`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `bg` | màu nền lấy từ `theme` |  |
| `connect-dots` | `show`: giá trị `connect` |  |
| `count`, `from` | `n`, `start` |  |
| `height` | `figure-height` |  |
| `limit`, `show-limit-line` | `show`: giá trị `limit` |  |
| `show-epsilon-band` | `show`: giá trị `epsilon-band` |  |
| `step` | `draw-step`; số bước của mạng nhện, số hình lồng nhau là `n` |  |
| `theme` | `theme` |  |
| `width` | `figure-width` |  |

### Họ khóa `tikz-cobweb`

Dùng ở: `\SeqDrawCobweb`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `bg` | màu nền lấy từ `theme` |  |
| `range` | `window` |  |
| `show-arrows` | `show`: giá trị `arrows` |  |
| `show-fixed-point` | `show`: giá trị `fixed-point` |  |
| `steps` | `draw-step`; số bước của mạng nhện, số hình lồng nhau là `n` |  |
| `theme` | `theme` |  |
| `width` | `figure-width` |  |

### Họ khóa `tikz-partial-sums`

Dùng ở: `\SeqDrawPartialSums`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `bg` | màu nền lấy từ `theme` |  |
| `count` | `n`, `start` |  |
| `height` | `figure-height` |  |
| `show-infinite-line` | `show`: giá trị `infinite-sum` |  |
| `show-values` | `show-values` |  |
| `theme` | `theme` |  |
| `width` | `figure-width` |  |

### Họ khóa `tikz-geom`

Dùng ở: `\SeqDrawGeometric`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `bg` | màu nền lấy từ `theme` |  |
| `mode` | `view` |  |
| `show-labels` | `labels` |  |
| `steps` | `draw-step`; số bước của mạng nhện, số hình lồng nhau là `n` |  |
| `theme` | `theme` |  |
| `width` | `figure-width` |  |

### Họ khóa `tikz-cashflow`

Dùng ở: `\FinDrawCashFlow`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `bg` | màu nền lấy từ `theme` |  |
| `max-periods` | `n`, `start` |  |
| `theme` | `theme` |  |
| `unit-label` | `axis-labels` |  |
| `unit-scale` | `form` |  |
| `width` | `figure-width` |  |

### Họ khóa `tikz-breakdown`

Dùng ở: `\FinDrawBreakdown`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `bg` | màu nền lấy từ `theme` |  |
| `height` | `figure-height` |  |
| `show-balance-line` | `show`: giá trị `balance` |  |
| `theme` | `theme` |  |
| `unit-scale` | `form` |  |
| `width` | `figure-width` |  |

### Họ khóa `tikz-compare`

Dùng ở: `\FinDrawCompare`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `bg` | màu nền lấy từ `theme` |  |
| `height` | `figure-height` |  |
| `metric` | `by` |  |
| `theme` | `theme` |  |
| `width` | `figure-width` |  |

### Họ khóa `tikz-export`

Dùng ở: `\SeqExportCoords`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `count` | `n`, `start` |  |
| `height` | `figure-height` |  |
| `prefix` | không giữ: điểm trong TCFigure mang đúng `id` đã đặt |  |
| `width` | `figure-width` |  |

### Họ khóa `print-terms-table`

Dùng ở: `\SeqPrintTermsTable`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `fmt` | `form` |  |
| `from`, `to` | `start`, `n` |  |
| `orientation` | `orientation` |  |
| `show-sum` | `show`: giá trị `sum` |  |

### Họ khóa `explain-progression`

Dùng ở: `\SeqExplainProgression`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `show-system` | có đủ trong trường `steps` |  |
| `style` | không giữ: cách trình bày lời giải thuộc kiểu sách |  |

### Họ khóa `explain-limit`

Dùng ở: `\SeqExplainLimit`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `show-epsilon`, `show-monotone` | có đủ trong trường `steps` |  |
| `style` | không giữ: cách trình bày lời giải thuộc kiểu sách |  |

### Họ khóa `print-induction`

Dùng ở: `\SeqPrintInduction`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `style` | không giữ: cách trình bày lời giải thuộc kiểu sách |  |

### Họ khóa `print-schedule`

Dùng ở: `\FinPrintSchedule`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `page-breaks` | không giữ: bảng dài do kiểu sách lo |  |
| `rows` | `highlight`: các hàng đầu và cuối được in, giữa là dấu ba chấm |  |
| `show-totals` | `show`: giá trị `totals` |  |
| `unit-scale` | `form` |  |

### Họ khóa `explain-plan`

Dùng ở: `\FinExplainPlan`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `show-formula`, `show-inflation` | có đủ trong trường `steps` |  |
| `style` | không giữ: cách trình bày lời giải thuộc kiểu sách |  |

### Họ khóa `tikz-set`

Dùng ở: `\SeqTheme`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `bar-style`, `limit-style`, `line-width`, `point-size`, `point-style` | `style` |  |
| `bg` | màu nền lấy từ `theme` |  |
| `dark-theme`, `preset`, `sketch`, `theme` | `theme` |  |
| `height` | `figure-height` |  |
| `width` | `figure-width` |  |

## 3. Giá trị lựa chọn cũ

### `op` của `\SeqTransform`

| Giá trị cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `combine` | `op=add`, `op=sub`, `op=mul`, `op=div` với `second` |  |
| `diff` | `op=difference` |  |
| `partial-sums` | `op=partial-sum` |  |
| `shift` | `op=shift` với `shift-by` |  |
| `subseq-even` | `op=even-terms` |  |
| `subseq-odd` | `op=odd-terms` |  |

### `method` của `\SeqLimit`

| Giá trị cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `exponential`, `radical-conjugate`, `rational`, `recurrence-weierstrass`, `squeeze`, `telescoping-sum` | không giữ: gói tự nhận dạng, đọc trường Formula.limit-form |  |

### `type` của `\SeqInduction`

| Giá trị cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `div` | `kind=divisibility` |  |
| `ineq` | `kind=inequality` |  |
| `strong` | `kind=strong` |  |
| `sum` | `kind=sum` |  |

### `rate-unit` và `compounding`

| Giá trị cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `continuous` | `compounding=continuous` |  |
| `monthly` | `rate-unit=month`, `compounding=month` |  |
| `quarterly` | `rate-unit=quarter`, `compounding=quarter` |  |
| `semiannual` | `rate-unit=half-year`, `compounding=half-year` |  |
| `yearly` | `rate-unit=year`, `compounding=year` |  |

### `fmt` của `\SeqPrint`

| Giá trị cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `dec`, `frac`, `list`, `money`, `percent`, `raw`, `surd` | `form` |  |

### `mode` của `\SeqDrawGeometric`

| Giá trị cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `bouncing-ball` | `view=bouncing-ball` |  |
| `nested-square` | `view=nested-squares` |  |
| `nested-triangle` | `view=nested-triangles` |  |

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

### khóa `backend`

| Giá trị cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `exact`, `fp` | không giữ: gói tự chọn cách tính |  |

## 4. Trường kết quả cũ

Các trường được đọc trong bài test và tài liệu của gói cũ. `N` là một số bất kỳ.

| Trường cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `base`, `base-lhs`, `base-ok` | trường Induction.base-holds, Induction.base-left, Induction.base-right |  |
| `better-plan` | trường Plans.best |  |
| `big-money`, `money-rat` | `\SeqPrint{from, form}` |  |
| `bouncing-distance` | trường Progression.infinite-sum: quãng đường là hai lần tổng này trừ số hạng đầu, viết thẳng trong `\SeqVal` |  |
| `char-roots` | trường Formula.char-roots |  |
| `closed-form`, `formula` | trường Formula.closed-form, Sum.closed-form |  |
| `denominator` | trường Decimal.denominator |  |
| `deposit` | trường Finance.deposit |  |
| `detected-type`, `is-ap`, `is-gp` | trường Progression.is-ap, Progression.is-gp |  |
| `effective-rate`, `rate`, `rate-rat` | trường Finance.effective-rate |  |
| `final-amount` | trường Finance.future-value |  |
| `final-diff`, `interest-diff` | trường Plans.difference |  |
| `first`, `from`, `max-order`, `max-periods`, `method`, `principal`, `second`, `shift-by`, `start-index`, `timing`, `to` | không giữ: là khóa người viết đã nhập |  |
| `first-fail-index` | trường Induction.first-failure |  |
| `first-n-in-band` | trường Formula.found-index với `epsilon` |  |
| `first-payment` | trường Finance.first-payment |  |
| `fixed-point` | trường Formula.fixed-point |  |
| `frac-rat`, `fraction`, `int-num` | trường Decimal.fraction |  |
| `infinite-sum` | trường Progression.infinite-sum, Sum.infinite-sum |  |
| `inserted-terms` | trường Progression.inserted |  |
| `is-convergent` | trường Formula.converges |  |
| `is-polynomial`, `poly-degree` | trường Formula.poly-degree |  |
| `kind`, `type` | trường chung `type` |  |
| `last-payment` | trường Finance.last-payment |  |
| `limit` | trường Formula.limit |  |
| `limit-form` | trường Formula.limit-form |  |
| `limit-status` | trường Formula.limit-status |  |
| `monotonicity` | trường Formula.trend |  |
| `n` | trường Formula.found-index |  |
| `numerator` | trường Decimal.numerator |  |
| `payment` | trường Finance.payment |  |
| `periods` | trường Finance.found-periods |  |
| `q`, `qr` | trường Progression.ratio |  |
| `real-value` | trường Finance.real-value |  |
| `row.N.end`, `row.N.interest`, `row.N.payment` | trường Finance.schedule |  |
| `solution-count`, `solved-value` | trường Progression.solutions, Progression.param-values |  |
| `step-verified` | trường Induction.step-holds |  |
| `sum`, `sum.N` | trường Sum.total, Sum.partials, Progression.sum-n |  |
| `sum-at-n` | trường Sum.partials |  |
| `sum-type` | trường Sum.sum-kind |  |
| `summary` | trường `steps` |  |
| `term-at-n`, `term.N` | trường Progression.term-n, Formula.terms |  |
| `total-interest` | trường Finance.interest |  |
| `total-paid` | trường Finance.total-paid |  |
| `u1` | trường Progression.first-term |  |
| `use` | không giữ: biến nội bộ |  |

## 5. Gói hiện nay

### `Progression`: `\SeqDefineProgression`, `\SeqSolveProgression`, `\SeqDrawProgression`

| Loại | Hiện nay | Chuẩn mới |
| :--- | :--- | :--- |
| nhập | `kind`, `first-term`, `diff`, `ratio`, `n`, `terms` | giữ |
| trường | `term-n`, `sum-n`, `is-ap`, `is-gp`, `common` | giữ |
| trường | `fraction` | trường Decimal.fraction của `\SeqSolveDecimal{decimal}` |

### `Formula`: `\SeqDefineFormula`, `\SeqSolveFormula`, `\SeqDrawFormula`

| Loại | Hiện nay | Chuẩn mới |
| :--- | :--- | :--- |
| nhập | `expr`, `init`, `n` | giữ |
| trường | `terms`, `diffs`, `limit`, `converges`, `closed-form` | giữ |

### `Sum`: `\SeqDefineSum`, `\SeqSolveSum`, `\SeqDrawSum`

| Loại | Hiện nay | Chuẩn mới |
| :--- | :--- | :--- |
| nhập | `expr` | giữ |
| nhập | `lo` | `lower` |
| nhập | `hi` | `upper` |
| nhập | `target` | `threshold` |
| trường | `total`, `partials`, `found-index` | giữ |

### `Finance`: `\SeqDefineFinance`, `\SeqSolveFinance`, `\SeqDrawFinance`

| Loại | Hiện nay | Chuẩn mới |
| :--- | :--- | :--- |
| nhập | `kind`, `principal`, `rate`, `periods`, `payment` | giữ |
| trường | `future-value`, `present-value`, `interest`, `payment`, `schedule` | giữ |

## 6. Lệnh của chuẩn mới

Kiểu nhập, khóa, trường của từng đối tượng: [phụ lục B](../phu-luc-b_doi-tuong.md#fastseq). Ngoài ra mọi gói có `\SeqSetup`, `SeqScope`, `\SeqVal`, `\SeqGet`, `\SeqPrint`, `\SeqClear`, `\SeqShow`, `\SeqExport`.

| Lệnh | Nghĩa | Kiểu nhập | Khóa | Trường | Gói hiện nay |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `\SeqDefineProgression`, `\SeqSolveProgression`, `\SeqDrawProgression` | Cấp số cộng, cấp số nhân | 5 | 11 | 14 | có, sẽ mở rộng |
| `\SeqDefineFormula`, `\SeqSolveFormula`, `\SeqDrawFormula` | Dãy số | 4 | 14 | 14 | có, sẽ mở rộng |
| `\SeqDefineSum`, `\SeqSolveSum`, `\SeqDrawSum` | Tổng hữu hạn | 1 | 5 | 6 | có, sẽ mở rộng |
| `\SeqDefineInduction`, `\SeqSolveInduction`, `\SeqDrawInduction` | Kiểm một mệnh đề quy nạp: bước cơ sở và bước chuyển | 4 | 10 | 7 | **mới** |
| `\SeqDefineDecimal`, `\SeqSolveDecimal`, `\SeqDrawDecimal` | Số thập phân vô hạn tuần hoàn | 1 | 1 | 4 | **mới** |
| `\SeqDefineFinance`, `\SeqSolveFinance`, `\SeqDrawFinance` | Bài toán lãi suất | 9 | 14 | 13 | có, sẽ mở rộng |
| `\SeqDefinePlans`, `\SeqSolvePlans`, `\SeqDrawPlans` | So sánh các phương án tài chính | 1 | 2 | 4 | **mới** |
