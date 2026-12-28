# `fasttrig`: gói cũ, gói hiện nay, chuẩn mới

Sinh bằng `python3 docs/design/design-001/kiem.py`; sửa ở `cach-viet-moi.txt` và `goi/*.map`, không sửa tay tệp này. Ghi `bỏ` hoặc ý kiến vào cột *Bạn quyết*; để trống là đồng ý.

| Phần | Số lượng |
| :--- | :--- |
| 1. Lệnh cũ | 53: 46 có cách viết mới, 2 đã có cách khác thay, 5 đề nghị không khôi phục |
| 2. Khóa cũ, đếm theo từng họ | 191 |
| 3. Giá trị lựa chọn cũ | 34 |
| 4. Trường kết quả cũ | 75 |
| 5. Gói hiện nay | 5 đối tượng, 13 lệnh, 9 khóa, 27 trường |
| 6. Chuẩn mới | 8 đối tượng |

## 1. Từng lệnh cũ

Dòng thứ hai trong ô đầu là một lời gọi thật ở tài liệu hoặc bài test cũ; không có thì là chữ ký.

### 1. Cấu hình, Phiên bản & Phạm vi

| Lệnh cũ | Công dụng | Gói hiện nay | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- | :--- | :--- |
| `\TrigClearWorkspace` | Xóa toàn bộ đối tượng đã đăng ký trong phiên làm việc hiện tại. | lệnh chung | `\TrigClear{}`: không ghi `id` thì xóa hết đối tượng của gói |  |
| `\TrigRequireVersion`<br>`` \TrigRequireVersion{3.0.0} `` | Kiểm tra phiên bản tối thiểu, phát lỗi version-too-old nếu cũ hơn. | đã bỏ | đã thay: ngày tối thiểu viết ở `\usepackage{gói}[năm/tháng/ngày]` của LaTeX |  |
| `\TrigScopeBegin` | Mở phạm vi đối tượng cục bộ. | lệnh chung | `\begin{TrigScope}[…]` |  |
| `\TrigScopeEnd` | Đóng phạm vi và dọn các đối tượng được tạo kể từ \TrigScopeBegin. | lệnh chung | `\end{TrigScope}` |  |
| `\TrigSetup`<br>`` \TrigSetup{on-error=warning, locale=vi, backend=exact} `` | Thiết lập cấu hình toàn cục (on-error, locale, backend). | lệnh chung | giữ: `\TrigSetup{khóa=giá trị}` |  |
| `\TrigSetupPop` | Khôi phục trạng thái cấu hình \TrigSetup từ đỉnh ngăn xếp. | lệnh chung | `\end{TrigScope}` |  |
| `\TrigSetupPush` | Lưu trạng thái cấu hình \TrigSetup hiện tại lên ngăn xếp. | lệnh chung | `\begin{TrigScope}[khóa=giá trị]`: thiết lập chỉ có tác dụng trong môi trường |  |
| `\TrigVersion` | Trả về chuỗi phiên bản gói hiện tại (3.0.0). | đã bỏ | không giữ: số phiên bản và ngày có trong tệp log của LaTeX |  |
| `\TrigVersionDate` | Trả về ngày phát hành phiên bản gói (2026-11-23). | đã bỏ | không giữ: số phiên bản và ngày có trong tệp log của LaTeX |  |

### 2. Góc, Biến đổi & Kiểm chứng Lượng giác

| Lệnh cũ | Công dụng | Gói hiện nay | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- | :--- | :--- |
| `\TrigAngle`<br>`` \TrigAngle{angA}[angle={30deg}] `` | Khởi tạo đối tượng góc, tính giá trị lượng giác chính xác, góc chính và số vòng quay. | đủ: Angle | `\TrigSolveAngle{angle, unit}` |  |
| `\TrigConvert`<br>`` \TrigConvert{cv1}[angle={150deg}, to=rad] `` | Chuyển đổi tương hỗ giữa radian, độ thập phân và độ-phút-giây (DMS). | đủ: Angle | `\TrigSolveAngle{angle, unit}` |  |
| `\TrigFromValue`<br>`` \TrigFromValue{fv1}[given={sin=3/5}, quadrant=2, var=a, eval={sin(2*a)}] `` | Tính các giá trị lượng giác còn lại khi biết một giá trị lượng giác và góc phần tư/miền. | mất | `\TrigSolveAngle{ratio-name=sin, value, quadrant, domain}` |  |
| `\TrigIdentity`<br>`` \TrigIdentity{id1}[op=harmonic, expr={sin(x) + sqrt(3)*cos(x)}] `` | Áp dụng 6 nhóm hằng đẳng thức lượng giác (hòa âm, tích thành tổng, tổng thành tích,...). | một phần: chỉ mười đồng nhất thức có sẵn | `\TrigSolveTransform{expr, form-of=reduced}` |  |
| `\TrigReduce`<br>`` \TrigReduce{rd1}[expr={sin(pi/2 + x) + cos(pi - x) - tan(3*pi - x)}, var=x] `` | Rút gọn biểu thức lượng giác chứa các cung góc liên quan ($k\pi, k\frac{\pi}{2}$). | một phần: chỉ mười đồng nhất thức có sẵn | `\TrigSolveTransform{expr, form-of=reduced}` |  |
| `\TrigVerify`<br>`` \TrigVerify{vf1}[lhs={sin(2*x)/(1 + cos(2*x))}, rhs={tan(x)}, var=x] `` | Tự động kiểm chứng đẳng thức lượng giác tổng quát hoặc trong tam giác và tìm phản ví dụ. | một phần: chỉ mười đồng nhất thức có sẵn | `\TrigSolveTransform{left, right}` |  |

### 3. Họ nghiệm, Phương trình, Bất phương trình & Tham số

| Lệnh cũ | Công dụng | Gói hiện nay | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- | :--- | :--- |
| `\TrigCombineRoots`<br>`` \TrigCombineRoots{comb1}[families={pi/6 + k*pi, 5*pi/6 + k*pi}, var=x] `` | Gộp nhiều họ nghiệm từ các phương trình/tập nghiệm khác nhau thành họ nghiệm tối giản. | mất | `\TrigSolveRootSet{roots-of}` |  |
| `\TrigExcludeRoots`<br>`` \TrigExcludeRoots{eq1}[exclude={sin(x) = 0}, into=eqEx] `` | Loại trừ các điểm ngọn nghiệm vi phạm điều kiện xác định trên đường tròn lượng giác. | mất | `\TrigSolveRootSet{roots-of, exclude}` |  |
| `\TrigFilterDomain`<br>`` \TrigFilterDomain{eq1}[interval={[0, 2*pi]}, into=eqDom] `` | Lọc các nghiệm thuộc một khoảng/đoạn số thực hữu hạn, tính tổng nghiệm chính xác. | một phần: range-spec | `\TrigSolveRootSet{roots-of, domain}` |  |
| `\TrigParamEq`<br>`` \TrigParamEq{pm1}[expr={sin(x) + sqrt(3)*cos(x) = m}, param=m, cond={has-solution}] `` | Biện luận điều kiện tham số $m$ để phương trình có nghiệm, vô nghiệm hoặc có đúng $k$ nghiệm. | mất | `\TrigSolveCondition{eq, param, count, domain}` |  |
| `\TrigRootSet`<br>`` \TrigRootSet{rs1}[families={pi/4 + k*pi}] `` | Định nghĩa trực tiếp tập hợp họ nghiệm lượng giác từ danh sách các họ $\{u + kT\}$. | một phần: chỉ sin x = c, cos x = c, tan x = c; nghiệm in số thập phân | `\TrigSolveRootSet{families}` |  |
| `\TrigSolveEq`<br>`` \TrigSolveEq{eqS}[expr={cos(3*x) = 0}, var=x] `` | Giải 6 lớp phương trình lượng giác, tự động kết hợp và rút gọn họ nghiệm trên đường tròn. | một phần: chỉ sin x = c, cos x = c, tan x = c; nghiệm in số thập phân | `\TrigSolveEquation{eq, var, domain, unit}` |  |
| `\TrigSolveIneq`<br>`` \TrigSolveIneq{iq1}[expr={sin(x) > 1/2}, var=x] `` | Giải bất phương trình lượng giác cơ bản, biểu diễn tập nghiệm dạng hợp cung trên $[0, 2\pi)$. | mất | `\TrigSolveInequality{ineq, var, domain}` |  |

### 4. Hàm sóng, Cực trị, Tam giác & Mô hình

| Lệnh cũ | Công dụng | Gói hiện nay | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- | :--- | :--- |
| `\TrigExtrema`<br>`` \TrigExtrema{ex1}[expr={sin(x) + cos(x)}, var=x] `` | Tìm GTLN, GTNN của biểu thức bậc nhất, bậc hai hoặc phân thức hữu tỉ trên $\mathbb{R}$ hoặc đoạn. | một phần: min-val, max-val của Wave | trường Wave.min-val, Wave.max-val |  |
| `\TrigModel`<br>`` \TrigModel{ferris}[type=ferris-wheel, radius=25, center-height=28, period=120, start-pos=bottom, target-height=40] `` | Giải mô hình toán học thực tế: bánh xe đu quay (Ferris wheel) và đo chiều cao tháp từ xa. | mất | `\TrigSolveWave{radius, center-height, period, at}`, `\TrigSolveWave{amplitude, period, phase}`, `\TrigSolveWave{eye-height, distance, angles}` |  |
| `\TrigTriangle`<br>`` \TrigTriangle{triA}[b=8, c=5, A=60deg] `` | Giải tam giác (SSS, SAS, ASA, SSA, tam giác vuông), tính $S, R, r, h, m$ chính xác dạng căn thức. | một phần: mất cho đỉnh, góc vuông, chọn nghiệm khi có hai tam giác | `\TrigSolveTriangle{sides, angles, branch}` |  |
| `\TrigWave`<br>`` \TrigWave{wSin}[expr={2*sin(2*x - pi/3) + 1}, var=x] `` | Khảo sát hàm sóng điều hòa $y = A\sin(\omega x + \varphi) + d$, xác định biên độ, chu kỳ, tiệm cận. | đủ: Wave | `\TrigSolveWave{expr, domain}` |  |

### 5. Truy xuất Giá trị & Xuất Tọa độ

| Lệnh cũ | Công dụng | Gói hiện nay | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- | :--- | :--- |
| `\TrigExportCoords`<br>`` \TrigExportCoords{triA}[prefix=t] `` | Xuất các điểm mốc tọa độ \coordinate để sử dụng linh hoạt trong tikzpicture ngoài. | mất | `\TrigExport{format=tikz}` |  |
| `\TrigGet`<br>`` \TrigGet{angA.deg}[into=\DegVal] `` | Gán giá trị thuộc tính vào một macro LaTeX, bảo vệ chống ghi đè 15 macro hệ thống. | lệnh chung | giữ: `\TrigGet{from=id.trường, into=\tên}` |  |
| `\TrigPrint`<br>`` \TrigPrint{angA.rad} `` | In thuộc tính đối tượng với các chế độ định dạng: auto, raw, dec, exact, rad, deg, dms. | lệnh chung | giữ: `\TrigPrint{from=id.trường, form, decimals}` |  |
| `\TrigVal`<br>`` \TrigVal{angA.sin} `` | Truy xuất trực tiếp giá trị của thuộc tính đối tượng với độ phức tạp $O(1)$. | lệnh chung | giữ: `\TrigVal{id.trường}` |  |
| `\TrigValStrict`<br>`` \TrigValStrict{angA.rad_tex} `` | Truy xuất thuộc tính (làm ấm Lazy Cache) và phát lỗi l3msg nếu thiếu id hoặc trường. | lệnh chung | đã thay: `\TrigVal`, luôn báo lỗi khi tên hoặc trường không có |  |

### 6. Bảng, Lời giải & Đề thi THPT

| Lệnh cũ | Công dụng | Gói hiện nay | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- | :--- | :--- |
| `\TrigBuildTrueFalse`<br>`` \TrigBuildTrueFalse{eq1}[domain=eqDom, seed=0, into=tfA] `` | Tự động sinh câu hỏi trắc nghiệm Đúng/Sai 4 ý phân hóa 4 mức độ (NB-TH-VD-VDC). | đã bỏ | không giữ trong gói tính: đề thi thuộc kiểu sách (xem câu 4, mục 11 của bản chuẩn) |  |
| `\TrigExplainAngle`<br>`` \TrigExplainAngle{fv1} `` | In diễn giải từng bước phân tích góc, cung liên quan hoặc chứng minh đẳng thức. | đã bỏ | ? |  |
| `\TrigExplainEq`<br>`` \TrigExplainEq{eq1}[domain=eqDom, style=textbook] `` | In lời giải chi tiết chuẩn SGK cho phương trình, bất phương trình hoặc bài toán tham số. | đã bỏ | ? |  |
| `\TrigExplainExtrema`<br>`` \TrigExplainExtrema{exA} `` | In lời giải tìm giá trị lớn nhất, nhỏ nhất của biểu thức hoặc mô hình thực tế. | đã bỏ | ? |  |
| `\TrigFormatShortAnswer`<br>`` \TrigFormatShortAnswer{eqDom.count}[into=\AnsInt] `` | Định dạng số trả lời ngắn cho phiếu trả lời trắc nghiệm (tối đa 4 ký tự, làm tròn chuẩn). | đã bỏ | không giữ trong gói tính: đề thi thuộc kiểu sách (xem câu 4, mục 11 của bản chuẩn) |  |
| `\TrigPrintDomainRoots`<br>`` \TrigPrintDomainRoots{eqDom}[show-sum=true] `` | In danh sách các nghiệm nằm trên khoảng hữu hạn và giá trị tổng các nghiệm. | đã bỏ | ? |  |
| `\TrigPrintSignTable`<br>`` \TrigPrintSignTable{wS}[range={0, 2*pi}, show-extrema=true] `` | In bảng xét dấu và bảng biến thiên cho hàm sóng trên đoạn khảo sát với mũi tên dốc. | đã bỏ | ? |  |
| `\TrigPrintSolutions`<br>`` \TrigPrintSolutions{eqS} `` | In tập nghiệm của phương trình lượng giác dưới dạng hệ tuyển (cases) hoặc tập hợp (set). | đã bỏ | ? |  |
| `\TrigPrintTriangleReport`<br>`` \TrigPrintTriangleReport{triA}[show-steps=true, fmt=exact] `` | In báo cáo chi tiết các bước giải tam giác và bảng tổng hợp yếu tố hình học. | đã bỏ | ? |  |
| `\TrigPrintTrueFalseItems`<br>`` \TrigPrintTrueFalseItems{tfA}[mode=student, layout=1col] `` | Xuất 4 ý trắc nghiệm theo chế độ học sinh (student), đáp án (key) hoặc lời giải (solution). | đã bỏ | không giữ trong gói tính: đề thi thuộc kiểu sách (xem câu 4, mục 11 của bản chuẩn) |  |
| `\TrigPrintValueTable`<br>`` \TrigPrintValueTable[angles={0, pi/6, pi/4, pi/3, pi/2, pi}, funcs={sin,cos,tan,cot}, show-deg=true] `` | In bảng giá trị lượng giác chuẩn sách giáo khoa cho các góc đặc biệt. | đã bỏ | ? |  |

### 7. Vẽ TikZ — Đường tròn, Sóng, Tam giác & Mô hình

| Lệnh cũ | Công dụng | Gói hiện nay | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- | :--- | :--- |
| `\TrigDrawAxisLine`<br>`` \TrigDrawAxisLine[func=sin, value=1/2] `` | Vẽ đường dóng giá trị lượng giác $y=m$ hoặc $x=m$ cắt đường tròn lượng giác. | mất | `\TrigDrawAngle{view=axis-line}` |  |
| `\TrigDrawBaseCircle`<br>`` \TrigDrawBaseCircle[radius=2cm] `` | Vẽ vòng tròn lượng giác cơ sở gồm hệ trục tọa độ, vạch chia đặc biệt và trục tiếp tuyến. | một phần: vẽ chung trong Angle | `\TrigDrawAngle{view=unit-circle, show, labels}` |  |
| `\TrigDrawDirectedArc`<br>`` \TrigDrawDirectedArc[start=0, end={pi/3}] `` | Vẽ cung lượng giác định hướng có mũi tên (tự chuyển thành xoắn ốc Archimedes khi $>2\pi$). | một phần: vẽ chung trong Angle | `\TrigDrawAngle{view=arc}` |  |
| `\TrigDrawModel`<br>`` \TrigDrawModel{ferris}[width=5cm, theme=sgk-vietnam] `` | Vẽ hình minh họa mô hình thực tế (đu quay Ferris với nan hoa hoặc tháp đo chiều cao). | mất | `\TrigDrawWave{view=scene}` |  |
| `\TrigDrawPoints`<br>`` \TrigDrawPoints{eqU} `` | Vẽ các điểm biểu diễn nghiệm trên vòng tròn lượng giác với thuật toán đẩy nhãn chống đè. | một phần: vẽ chung trong Angle | `\TrigDrawRootSet{show, labels}` |  |
| `\TrigDrawTriangle`<br>`` \TrigDrawTriangle{triA}[width=4.5cm] `` | Vẽ tam giác chính xác theo tỉ lệ, vẽ đường cao, đường tròn ngoại tiếp và nhãn đỉnh. | một phần: hình có, mọi tùy chọn vẽ đã mất (góc đặc biệt, trục tang, đường cao, đường tròn ngoại tiếp…) | `\TrigDrawTriangle{show, labels}` |  |
| `\TrigDrawUnitCircle`<br>`` \TrigDrawUnitCircle{eqU}[theme=sgk-vietnam] `` | Vẽ biểu đồ vòng tròn lượng giác tích hợp đầy đủ (nghiệm, cung nghiệm BPT, tia góc, beamer). | một phần: hình có, mọi tùy chọn vẽ đã mất (góc đặc biệt, trục tang, đường cao, đường tròn ngoại tiếp…) | `\TrigDrawAngle{view=unit-circle, show, labels}` |  |
| `\TrigDrawWave`<br>`` \TrigDrawWave{wS}[theme=sgk-vietnam, range={-pi, pi}, width=6cm, height=3cm] `` | Vẽ đồ thị hàm sóng điều hòa, chia vạch trục $\pi$, ngắt đường vẽ tại tiệm cận đứng. | một phần: hình có, mọi tùy chọn vẽ đã mất (góc đặc biệt, trục tang, đường cao, đường tròn ngoại tiếp…) | `\TrigDrawWave{view=graph, with, fill, show}` |  |

### 8. Hệ thống Theme

| Lệnh cũ | Công dụng | Gói hiện nay | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- | :--- | :--- |
| `\TrigDefineTheme`<br>`` \TrigDefineTheme{my-trig}[sgk-vietnam]{bg=white} `` | Định nghĩa phong cách/chủ đề đồ họa TikZ tùy chỉnh kế thừa từ . | lệnh chung | `\TCDefineTheme`, chung cho mọi gói |  |
| `\TrigTheme`<br>`` \TrigTheme{my-trig} `` | Kích hoạt theme cục bộ (\TrigTheme) hoặc toàn cục (\TrigTheme*). | lệnh chung | `\TCTheme{name=…, for=…}`, chung cho mọi gói |  |
| `\TrigThemeStyle`<br>`` \TrigThemeStyle{theme} `` | Truy xuất tham số theme hiện hành (theme, bg, dark, radius). | lệnh chung | `\TCToken{…}` để lấy một màu hoặc nét của theme |  |

## 2. Từng khóa cũ

Một họ khóa là một bảng khóa trong mã gói cũ; nhiều lệnh có thể dùng chung một họ. Khóa có gạch dưới và gạch ngang là một.

### Họ khóa `angle`

Dùng ở: `\TrigAngle`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `angle`, `principal-range`, `unit` | ? |  |

### Họ khóa `convert`

Dùng ở: `\TrigConvert`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `angle`, `to` | ? |  |
| `id` | `id` |  |
| `print` | không giữ: muốn in thì gọi `\TrigPrint` |  |

### Họ khóa `from-value`

Dùng ở: `\TrigFromValue`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `eval`, `given`, `quadrant`, `range`, `var` | ? |  |

### Họ khóa `rootset`

Dùng ở: `\TrigCombineRoots`, `\TrigRootSet`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `families`, `k-symbol`, `prefer-pm`, `source`, `var` | ? |  |

### Họ khóa `exclude-roots`

Dùng ở: `\TrigExcludeRoots`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `exclude`, `prefer-pm` | ? |  |
| `into` | `\TrigGet` với `into` |  |

### Họ khóa `filter-domain`

Dùng ở: `\TrigFilterDomain`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `interval` | ? |  |
| `into` | `\TrigGet` với `into` |  |

### Họ khóa `equation`

Dùng ở: `\TrigSolveEq`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `auto-domain`, `expr`, `k-symbol`, `unit`, `var` | ? |  |

### Họ khóa `triangle`

Dùng ở: `\TrigTriangle`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `A`, `B`, `C`, `a`, `b`, `branch`, `c`, `right-at`, `vertices` | ? |  |

### Họ khóa `wave`

Dùng ở: `\TrigWave`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `expr`, `var` | ? |  |

### Họ khóa `extrema`

Dùng ở: `\TrigExtrema`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `domain`, `expr`, `var` | ? |  |

### Họ khóa `param-eq`

Dùng ở: `\TrigParamEq`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `cond`, `expr`, `interval`, `param` | ? |  |

### Họ khóa `model`

Dùng ở: `\TrigModel`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `amplitude`, `angle1`, `angle2`, `base-dist`, `center-height`, `eye-height`, `period`, `phase`, `radius`, `shift`, `start-pos`, `target-height`, `target-val`, `type` | ? |  |

### Họ khóa `verify`

Dùng ở: `\TrigVerify`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `context` | không giữ: trong TCFigure thì vẽ chung, ngoài thì ra hình riêng |  |
| `lhs`, `rhs`, `var` | ? |  |

### Họ khóa `inequality`

Dùng ở: `\TrigSolveIneq`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `expr`, `k-symbol`, `unit`, `var` | ? |  |

### Họ khóa `reduce`

Dùng ở: `\TrigReduce`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `expr`, `var` | ? |  |

### Họ khóa `identity`

Dùng ở: `\TrigIdentity`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `expr`, `op`, `target` | ? |  |

### Họ khóa `setup`

Dùng ở: `\TrigSetup`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `backend` | không giữ: gói tự chọn cách tính, không để người viết chọn |  |
| `locale` | `locale` |  |
| `on-error` | `on-error` |  |

### Họ khóa `print`

Dùng ở: `\TrigPrint`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `decimal-mark` | theo `locale`: tiếng Việt dùng dấu phẩy |  |
| `decimals` | `decimals` |  |
| `fmt` | `form` |  |
| `id` | `id` |  |

### Họ khóa `get`

Dùng ở: `\TrigGet`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `id` | `id` |  |
| `into` | `\TrigGet` với `into` |  |

### Họ khóa `tikz-set`

Dùng ở: `\TrigTheme`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `bg` | màu nền lấy từ `theme` |  |
| `dark-theme`, `radius` | ? |  |
| `theme` | `theme` |  |

### Họ khóa `tikz-define-style`

Dùng ở: `\TrigDefineTheme`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `accept-color`, `arc-color`, `axis-color`, `circle-color`, `dark-theme`, `exclude-color`, `label-color`, `radius`, `wave-color` | ? |  |
| `bg` | màu nền lấy từ `theme` |  |
| `preset` | `theme` |  |

### Họ khóa `tikz-base-circle`

Dùng ở: `\TrigDrawBaseCircle`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `axes`, `axis-labels`, `quadrants`, `radius`, `show-special-ticks`, `tangent-axes` | ? |  |
| `context` | không giữ: trong TCFigure thì vẽ chung, ngoài thì ra hình riêng |  |
| `theme` | `theme` |  |

### Họ khóa `tikz-directed-arc`

Dùng ở: `\TrigDrawDirectedArc`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `context` | không giữ: trong TCFigure thì vẽ chung, ngoài thì ra hình riêng |  |
| `end`, `label`, `radius`, `spiral`, `start` | ? |  |
| `theme` | `theme` |  |

### Họ khóa `tikz-plot-points`

Dùng ở: `\TrigDrawPoints`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `connect-polygon`, `label-angles`, `radius`, `show-excluded`, `show-projections` | ? |  |
| `context` | không giữ: trong TCFigure thì vẽ chung, ngoài thì ra hình riêng |  |
| `theme` | `theme` |  |

### Họ khóa `tikz-axis-line`

Dùng ở: `\TrigDrawAxisLine`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `context` | không giữ: trong TCFigure thì vẽ chung, ngoài thì ra hình riêng |  |
| `func`, `radius`, `value` | ? |  |
| `theme` | `theme` |  |

### Họ khóa `tikz-unit-circle`

Dùng ở: `\TrigDrawUnitCircle`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `axes`, `axis-labels`, `connect-polygon`, `label-angles`, `quadrants`, `radius`, `show-arc`, `show-excluded`, `show-projections`, `show-special-ticks`, `step`, `tangent-axes` | ? |  |
| `context` | không giữ: trong TCFigure thì vẽ chung, ngoài thì ra hình riêng |  |
| `theme` | `theme` |  |

### Họ khóa `tikz-draw-wave`

Dùng ở: `\TrigDrawWave`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `context` | không giữ: trong TCFigure thì vẽ chung, ngoài thì ra hình riêng |  |
| `height` | `figure-height` |  |
| `intersect`, `range`, `shade-ineq`, `show-asymptotes`, `show-roots`, `x-tick` | ? |  |
| `theme` | `theme` |  |
| `width` | `figure-width` |  |

### Họ khóa `tikz-draw-triangle`

Dùng ở: `\TrigDrawTriangle`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `context` | không giữ: trong TCFigure thì vẽ chung, ngoài thì ra hình riêng |  |
| `show-altitude`, `show-angles`, `show-circumcircle`, `show-sides` | ? |  |
| `theme` | `theme` |  |
| `width` | `figure-width` |  |

### Họ khóa `tikz-draw-model`

Dùng ở: `\TrigDrawModel`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `context` | không giữ: trong TCFigure thì vẽ chung, ngoài thì ra hình riêng |  |
| `show-annotations`, `show-target` | ? |  |
| `theme` | `theme` |  |
| `width` | `figure-width` |  |

### Họ khóa `tikz-export-coords`

Dùng ở: `\TrigExportCoords`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `prefix` | không giữ: điểm trong TCFigure mang đúng `id` đã đặt |  |
| `radius` | ? |  |
| `width` | `figure-width` |  |

### Họ khóa `build-tf`

Dùng ở: `\TrigBuildTrueFalse`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `domain` | ? |  |
| `into` | `\TrigGet` với `into` |  |
| `seed` | `seed` |  |

### Họ khóa `print-tf`

Dùng ở: `\TrigPrintTrueFalseItems`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `layout`, `mode` | ? |  |
| `show-levels` | không giữ: thuộc đề thi của kiểu sách |  |

### Họ khóa `short-answer`

Dùng ở: `\TrigFormatShortAnswer`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `decimal-mark` | theo `locale`: tiếng Việt dùng dấu phẩy |  |
| `decimals` | `decimals` |  |
| `into` | `\TrigGet` với `into` |  |

### Họ khóa `value-table`

Dùng ở: `\TrigPrintValueTable`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `angles`, `funcs`, `show-deg`, `show-rad` | ? |  |

### Họ khóa `sign-table`

Dùng ở: `\TrigPrintSignTable`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `range`, `show-asymptotes`, `show-extrema` | ? |  |

### Họ khóa `triangle-report`

Dùng ở: `\TrigPrintTriangleReport`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `fmt` | `form` |  |
| `show-steps` | trường `steps` |  |
| `show-table` | ? |  |

### Họ khóa `print-solutions`

Dùng ở: `\TrigExplainEq`, `\TrigPrintSolutions`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `k-symbol`, `style` | ? |  |

### Họ khóa `explain-eq`

Dùng ở: `\TrigExplainEq`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `domain`, `show-excluded`, `style` | ? |  |

### Họ khóa `print-domain-roots`

Dùng ở: `\TrigPrintDomainRoots`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `sep`, `show-k-ineq`, `show-sum` | ? |  |

### Họ khóa `explain-angle`

Dùng ở: `\TrigExplainAngle`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `style` | ? |  |

### Họ khóa `explain-extrema`

Dùng ở: `\TrigExplainExtrema`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `style` | ? |  |

## 3. Giá trị lựa chọn cũ

### `to` của `\TrigConvert`

| Giá trị cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `deg`, `dms`, `rad` | ? |  |

### Tỉ số của `\TrigFromValue`

| Giá trị cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `cos`, `cot`, `sin`, `tan` | ? |  |

### `type` của `\TrigModel`

| Giá trị cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `ferris-wheel`, `harmonic`, `tower-height` | ? |  |

### `op` của `\TrigIdentity`

| Giá trị cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `addition`, `double-angle`, `harmonic`, `power-reduce`, `product-to-sum`, `sum-to-product` | ? |  |

### `fmt` của `\TrigPrint`

| Giá trị cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `auto`, `dec`, `deg`, `dms`, `exact`, `rad`, `raw` | ? |  |

### `func` của `\TrigDrawAxisLine`

| Giá trị cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `cos`, `cot`, `sin`, `tan` | ? |  |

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
| `A`, `R`, `a`, `accepted`, `accepted-count`, `amplitude`, `arc-count`, `arcs-principal`, `area`, `asymptotes`, `b`, `c`, `condition`, `cos`, `cot`, `count`, `counterexample`, `deg`, `distance`, `dms`, `eval`, `excluded`, `excluded-count`, `family-count`, `first-time`, `general-solution`, `ha`, `has-two-solutions`, `hb`, `hc`, `height`, `holds`, `integer-count`, `integer-sum`, `integers`, `is-right`, `m-set`, `ma`, `max`, `max-at`, `max-at-first`, `max-height`, `max-negative`, `mb`, `mc`, `min`, `min-at`, `min-at-first`, `min-positive`, `parity`, `perimeter`, `period`, `phase`, `point-count`, `principal-pos`, `principal-rad`, `quadrant`, `r`, `rad`, `range`, `result`, `roots`, `semiperimeter`, `shift`, `sin`, `sum`, `sum-pi-coeff`, `tan`, `target-times`, `turns`, `var`, `x`, `y`, `y-max`, `y-min` | ? |  |

## 5. Gói hiện nay

### `Angle`: `\TrigDefineAngle`, `\TrigSolveAngle`, `\TrigDrawAngle`

| Loại | Hiện nay | Chuẩn mới |
| :--- | :--- | :--- |
| nhập | `angle`, `unit` | giữ |
| trường | `rad`, `deg`, `sin`, `cos`, `tan`, `cot`, `quadrant` | giữ |

### `Equation`: `\TrigDefineEquation`, `\TrigSolveEquation`

| Loại | Hiện nay | Chuẩn mới |
| :--- | :--- | :--- |
| nhập | `eq` | giữ |
| nhập | `range-spec` | ? |
| trường | `status`, `roots`, `count`, `general` | giữ |

### `Transform`: `\TrigDefineTransform`, `\TrigSolveTransform`

| Loại | Hiện nay | Chuẩn mới |
| :--- | :--- | :--- |
| nhập | `expr` | giữ |
| trường | `result`, `is-valid` | giữ |

### `Wave`: `\TrigDefineWave`, `\TrigSolveWave`, `\TrigDrawWave`

| Loại | Hiện nay | Chuẩn mới |
| :--- | :--- | :--- |
| nhập | `expr` | giữ |
| nhập | `range-spec` | ? |
| trường | `amplitude`, `period`, `phase`, `min-val`, `max-val` | giữ |

### `Triangle`: `\TrigDefineTriangle`, `\TrigSolveTriangle`, `\TrigDrawTriangle`

| Loại | Hiện nay | Chuẩn mới |
| :--- | :--- | :--- |
| nhập | `sides`, `angles` | giữ |
| trường | `a`, `b`, `c`, `angle-a`, `angle-b`, `angle-c`, `area`, `circumradius`, `inradius` | giữ |

## 6. Lệnh của chuẩn mới

Kiểu nhập, khóa, trường của từng đối tượng: [phụ lục B](../phu-luc-b_doi-tuong.md#fasttrig). Ngoài ra mọi gói có `\TrigSetup`, `TrigScope`, `\TrigVal`, `\TrigGet`, `\TrigPrint`, `\TrigClear`, `\TrigShow`, `\TrigExport`.

| Lệnh | Nghĩa | Kiểu nhập | Khóa | Trường | Gói hiện nay |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `\TrigDefineAngle`, `\TrigSolveAngle`, `\TrigDrawAngle` | Góc lượng giác | 2 | 6 | 13 | có, sẽ mở rộng |
| `\TrigDefineEquation`, `\TrigSolveEquation`, `\TrigDrawEquation` | Phương trình lượng giác | 1 | 6 | 6 | có, sẽ mở rộng |
| `\TrigDefineInequality`, `\TrigSolveInequality`, `\TrigDrawInequality` | Bất phương trình lượng giác | 1 | 4 | 3 | **mới** |
| `\TrigDefineRootSet`, `\TrigSolveRootSet`, `\TrigDrawRootSet` | Họ nghiệm: gộp, loại, lọc theo khoảng | 3 | 5 | 8 | **mới** |
| `\TrigDefineCondition`, `\TrigSolveCondition`, `\TrigDrawCondition` | Điều kiện của tham số để phương trình có nghiệm | 1 | 5 | 5 | **mới** |
| `\TrigDefineTransform`, `\TrigSolveTransform`, `\TrigDrawTransform` | Biến đổi và kiểm đẳng thức lượng giác | 2 | 6 | 3 | có, sẽ mở rộng |
| `\TrigDefineWave`, `\TrigSolveWave`, `\TrigDrawWave` | Hàm dạng sin và mô hình dao động | 4 | 14 | 15 | có, sẽ mở rộng |
| `\TrigDefineTriangle`, `\TrigSolveTriangle`, `\TrigDrawTriangle` | Giải tam giác từ cạnh và góc | 3 | 4 | 17 | có, sẽ mở rộng |
