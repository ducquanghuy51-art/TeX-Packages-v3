# `fastset`: gói cũ, gói hiện nay, chuẩn mới

Sinh bằng `python3 docs/design/design-001/kiem.py`; sửa ở `cach-viet-moi.txt` và `goi/*.map`, không sửa tay tệp này. Ghi `bỏ` hoặc ý kiến vào cột *Bạn quyết*; để trống là đồng ý.

| Phần | Số lượng |
| :--- | :--- |
| 1. Lệnh cũ | 51: 44 có cách viết mới, 2 đã có cách khác thay, 5 đề nghị không khôi phục |
| 2. Khóa cũ, đếm theo từng họ | 166 |
| 3. Giá trị lựa chọn cũ | 44 |
| 4. Trường kết quả cũ | 78 |
| 5. Gói hiện nay | 5 đối tượng, 14 lệnh, 11 khóa, 25 trường |
| 6. Chuẩn mới | 8 đối tượng |

## 1. Từng lệnh cũ

Dòng thứ hai trong ô đầu là một lời gọi thật ở tài liệu hoặc bài test cũ; không có thì là chữ ký.

### 1. Cấu hình, Phiên bản & Phạm vi

| Lệnh cũ | Công dụng | Gói hiện nay | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- | :--- | :--- |
| `\SetClearWorkspace` | Xóa toàn bộ đối tượng đã đăng ký trong phiên làm việc hiện tại. | lệnh chung | `\SetClear{}`: không ghi `id` thì xóa hết đối tượng của gói |  |
| `\SetRequireVersion`<br>`` \SetRequireVersion{3.0.0} `` | Kiểm tra phiên bản tối thiểu, phát lỗi version-too-old nếu cũ hơn. | đã bỏ | đã thay: ngày tối thiểu viết ở `\usepackage{gói}[năm/tháng/ngày]` của LaTeX |  |
| `\SetScopeBegin` | Mở phạm vi đối tượng cục bộ (đánh dấu số lượng đối tượng hiện có). | lệnh chung | `\begin{SetScope}[…]` |  |
| `\SetScopeEnd` | Đóng phạm vi và dọn các đối tượng được tạo kể từ \SetScopeBegin. | lệnh chung | `\end{SetScope}` |  |
| `\SetSetup`<br>`` \SetSetup{on-error=warning, locale=vi, backend=exact} `` | Thiết lập cấu hình toàn cục (on-error, locale, backend). | lệnh chung | giữ: `\SetSetup{khóa=giá trị}` |  |
| `\SetSetupPop` | Khôi phục trạng thái cấu hình \SetSetup từ đỉnh ngăn xếp. | lệnh chung | `\end{SetScope}` |  |
| `\SetSetupPush` | Lưu trạng thái cấu hình \SetSetup hiện tại lên ngăn xếp. | lệnh chung | `\begin{SetScope}[khóa=giá trị]`: thiết lập chỉ có tác dụng trong môi trường |  |
| `\SetVersion` | Trả về chuỗi phiên bản gói hiện tại (3.0.0). | đã bỏ | không giữ: số phiên bản và ngày có trong tệp log của LaTeX |  |
| `\SetVersionDate` | Trả về ngày phát hành phiên bản gói (2026/11/22). | đã bỏ | không giữ: số phiên bản và ngày có trong tệp log của LaTeX |  |

### 2. Tập Số thực, Bất phương trình & Tham số m

| Lệnh cũ | Công dụng | Gói hiện nay | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- | :--- | :--- |
| `\SetEval`<br>`` \SetEval{C}[expr={A \cap B}] `` | Tính biểu thức tập hợp tổng quát (thực hoặc giao $\mathbb{Z}/\mathbb{N}$). | một phần: chỉ kiểm một số có thuộc khoảng | `\SetSolveFinite{expr}`, `\SetSolveRealSet{expr}`: biểu thức có phép giao, hợp, hiệu của các tập đã khai |  |
| `\SetFromIneq`<br>`` \SetFromIneq{Iq}[expr={2*x - 3 <= 5}] `` | Giải BPT bậc $\le 2$, trị tuyệt đối, phân thức, hệ and/or. | mất | `\SetSolveRealSet{ineq, var, domain}` |  |
| `\SetParamCondition`<br>`` \SetParamCondition{P1}[cond={Am \cap B != empty}, domain-m={[-5; 10]}] `` | Giải điều kiện tham số $m$ (\cap = empty, \subset, length=L, int-count=k, ...). | mất | mỗi điều kiện một giá trị `kind` của Condition: `\SetSolveCondition{kind=subset, sets, param}`, `\SetSolveCondition{kind=disjoint, sets, param}`, `\SetSolveCondition{kind=meets, sets, param}`, `\SetSolveCondition{kind=length, sets, param, value}`, `\SetSolveCondition{kind=integer-count, sets, param, count}`, `\SetSolveCondition{kind=interval, sets, param}` |  |
| `\SetParamInterval`<br>`` \SetParamInterval{Am}[param=m, expr={[m-1; m+3]}, require-nonempty=true] `` | Khai báo khoảng có đầu mút phụ thuộc tuyến tính theo $m$. | mất | `\SetSolveCondition{kind=nonempty, sets, param}` |  |
| `\SetReal`<br>`` \SetReal{B}[expr={[0; 5]}] `` | Khai báo tập số thực từ hợp/hiệu/giao các khoảng. | một phần: chỉ một khoảng; không có hợp, giao | `\SetSolveRealSet{expr}` |  |
| `\SetRelation`<br>`` \SetRelation{Rel}[first=C, second=A, type=subset] `` | Kiểm tra quan hệ subset, equal, disjoint giữa 2 tập thực. | một phần: is-subset của tập hữu hạn | `\SetSolveRelation{sets}` |  |

### 3. Tập Hữu hạn, Phép đếm & Biểu đồ Ven

| Lệnh cũ | Công dụng | Gói hiện nay | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- | :--- | :--- |
| `\SetBetween`<br>`` \SetBetween{Bw}[lower=F1, upper=F2] `` | Đếm và liệt kê các tập $X$ thỏa $A \subseteq X \subseteq B$. | mất | `\SetSolveFinite{lower-set, upper-set, sizes}` |  |
| `\SetCartesian`<br>`` \SetCartesian{Cart}[first=F1, second=F2] `` | Tính tích Đề-các $A \times B$ và 6 cờ tính chất quan hệ nhị phân. | một phần: mất quan hệ trên tích Đề-các | `\SetSolveFinite{op=cartesian, sets}`; quan hệ trên tích: `\SetSolveRelation{sets, rule}`, `\SetSolveRelation{pairs, base-set}` |  |
| `\SetFinite`<br>`` \SetFinite{F1}[elements={1, 2, 3}] `` | Tạo tập hữu hạn bằng liệt kê phần tử hoặc Set-Builder. | một phần: mất khai tập bằng tính chất (rule) | `\SetSolveFinite{elements}`, `\SetSolveFinite{rule, domain}`; thứ tự in chọn ở khóa `sort` |  |
| `\SetPowerSet`<br>`` \SetPowerSet{PF}[of=F2] `` | Tính $\mathcal{P}(A)$ bằng BigInt ($2^n$) và liệt kê có lọc. | một phần: chỉ đếm số tập con | `\SetSolveFinite{powerset-of, sizes, contains, avoids}` |  |
| `\SetVenn`<br>`` \SetVenn{V1}[sets={F1, F2}] `` | Tính các miền nguyên tử Ven từ 2–3 tập hữu hạn cụ thể. | đủ: Venn | `\SetSolveVenn{sets, universe}` |  |
| `\SetVennCount`<br>`` \SetVennCount{VC}[mode=exact, universe=30, sets={A,B}, counts={A:15, B:12, A&B:5}] `` | Giải bài toán đếm Ven 2–3 tập hoặc cận cực trị Fréchet. | một phần: chỉ một chiều; bản cũ có nhiều cách cho số đếm (mode, counts) | `\SetSolveVenn{counts, universe, exact}` |  |

### 4. Logic Mệnh đề, Điều kiện, Lượng từ & Karnaugh

| Lệnh cũ | Công dụng | Gói hiện nay | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- | :--- | :--- |
| `\LogicCondition`<br>`` \LogicCondition{Cd1}[p={x > 2}, q={x^2 > 4}, domain=R] `` | Xác định ĐK cần, ĐK đủ, ĐK cần và đủ kèm phản ví dụ. | mất | `\SetSolveLogic{left, right, domain, var}` |  |
| `\LogicEquiv`<br>`` \LogicEquiv{E1}[lhs={\neg(p \land q)}, rhs={\neg p \lor \neg q}] `` | Kiểm tra tương đương logic hoặc tính hợp lệ của suy diễn. | một phần: mất kiểm suy luận từ tiền đề | `\SetSolveLogic{left, right}`; suy luận: `\SetSolveLogic{premises, conclusion}` |  |
| `\LogicExpr`<br>`` \LogicExpr{L1}[expr={p => q}, normal-forms=true] `` | Lập bảng chân trị $2^n$ hàng, phân loại và sinh DNF/CNF. | một phần: mất dạng chuẩn | `\SetSolveLogic{expr, vars}` |  |
| `\LogicKarnaugh`<br>`` \LogicKarnaugh{K1}[vars={A, B, C, D}, minterms={0, 2, 8, 10}] `` | Rút gọn hàm Boole 2–4 biến bằng Quine–McCluskey. | đủ: Karnaugh | `\SetSolveKarnaugh{minterms, vars}` |  |
| `\LogicQuantifier`<br>`` \LogicQuantifier{Q1}[quant=forall, var=x, domain=R, pred={x^2 + 1 > 0}] `` | Phủ định và kiểm chứng mệnh đề $\forall, \exists$ (kể cả trên $\mathbb{R}$). | mất | `\SetSolveLogic{quantifier=forall, var, domain, expr}` |  |
| `\LogicTransform`<br>`` \LogicTransform{Tr1}[expr={p => q}, op=converse] `` | Biến đổi AST (negate, converse, inverse, contrapositive, demorgan). | mất | `\SetSolveLogic{expr, form-of=contrapositive}` |  |

### 5. Truy xuất Giá trị & Payload

| Lệnh cũ | Công dụng | Gói hiện nay | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- | :--- | :--- |
| `\SetGet`<br>`` \SetGet{A.tex}[into=\AVal] `` | Gán giá trị trường Payload vào macro đích an toàn. | lệnh chung | giữ: `\SetGet{from=id.trường, into=\tên}` |  |
| `\SetPrint`<br>`` \SetPrint{Iq} `` | In biểu diễn tex hoặc raw của đối tượng (dùng trong math mode cho tập hợp). | lệnh chung | giữ: `\SetPrint{from=id.trường, form, decimals}` |  |
| `\SetVal`<br>`` \SetVal{F1.card} `` | Truy xuất giá trị trường Payload hoàn toàn expandable. | lệnh chung | giữ: `\SetVal{id.trường}` |  |
| `\SetValStrict`<br>`` \SetValStrict{F1.card} `` | Truy xuất thuộc tính (làm ấm Lazy Cache) và phát lỗi l3msg nếu thiếu id hoặc trường. | lệnh chung | đã thay: `\SetVal`, luôn báo lỗi khi tên hoặc trường không có |  |

### 6. Bảng biểu, Lời giải & Đề thi THPT

| Lệnh cũ | Công dụng | Gói hiện nay | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- | :--- | :--- |
| `\LogicExplain`<br>`` \LogicExplain{Cd1} `` | Xuất lập luận tự luận tiếng Việt cho các bài toán logic. | đã bỏ | `\SetPrint{from=m.steps}` |  |
| `\LogicPrintTruthTable`<br>`` \LogicPrintTruthTable{L1}[labels=ds] `` | Dựng bảng chân trị tabular nhiều cột với ký hiệu Đ/S, T/F, 1/0. | đã bỏ | `\SetDrawLogic{view=truth-table}` |  |
| `\SetBuildTrueFalse`<br>`` \SetBuildTrueFalse{TF1}[topic=mixed, seed=1] `` | Chọn tất định 4 câu Đúng/Sai (NB–TH–VD–VDC) theo seed. | đã bỏ | không giữ trong gói tính: đề thi thuộc kiểu sách (xem câu 4, mục 11 của bản chuẩn) |  |
| `\SetFormatShortAnswer`<br>`` \SetFormatShortAnswer{5/2}[target=\ShortAns, decimals=0] `` | Làm tròn nửa ra xa $0$, chuẩn hóa -0 $\to$ 0, chặn $\le 4$ ký tự. | đã bỏ | không giữ trong gói tính: đề thi thuộc kiểu sách (xem câu 4, mục 11 của bản chuẩn) |  |
| `\SetPrintBetween`<br>`` \SetPrintBetween{Bw} `` | Trình bày đếm và liệt kê các tập $X$ thỏa $A \subseteq X \subseteq B$. | đã bỏ | `\SetPrint{from=X.subsets}`, `\SetPrint{from=X.power-count}` |  |
| `\SetPrintElements`<br>`` \SetPrintElements{F1} `` | In danh sách phần tử ngăn cách bằng dấu ; chuẩn Việt Nam. | đã bỏ | `\SetPrint{from=A.elements}` |  |
| `\SetPrintSteps`<br>`` \SetPrintSteps{A} `` | Sinh lời giải tự luận từng bước chuẩn SGK tiếng Việt. | đã bỏ | `\SetPrint{from=A.steps}` |  |
| `\SetPrintTrueFalseItems`<br>`` \SetPrintTrueFalseItems{TF1}[mode=student, layout=1col] `` | In đề Đúng/Sai chế độ student (ẩn đáp án) hoặc teacher (1col/2col). | đã bỏ | không giữ trong gói tính: đề thi thuộc kiểu sách (xem câu 4, mục 11 của bản chuẩn) |  |
| `\SetPrintVennReport`<br>`` \SetPrintVennReport{VC} `` | Trình bày công thức cộng/Fréchet kèm bảng kê miền nguyên tử. | đã bỏ | `\SetPrint{from=v.steps}`, `\SetPrint{from=v.regions}` |  |

### 7. Vẽ TikZ — Trục số thực & Xuất Tọa độ

| Lệnh cũ | Công dụng | Gói hiện nay | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- | :--- | :--- |
| `\SetDrawCompareLines`<br>`` \SetDrawCompareLines{A, B}[step=beamer] `` | Vẽ so sánh nhiều trục số trên cùng thang rank (hỗ trợ fallback Beamer). | mất | `\SetDrawRealSet{with}` |  |
| `\SetDrawNumberHierarchy`<br>`` \SetDrawNumberHierarchy{}[samples={3, 0, -2, 1/2, sqrt(2)}] `` | Vẽ 5 tập số lồng nhau $\mathbb{N}^* \subset \mathbb{N} \subset \mathbb{Z} \subset \mathbb{Q} \subset \mathbb{R}$ và chấm điểm mẫu. | mất | `\SetDrawHierarchy{samples}` |  |
| `\SetDrawNumberLine`<br>`` \SetDrawNumberLine{A}[theme=sgk-vietnam] `` | Vẽ trục số thực Z-Order 5 lớp (rank/linear, ngoặc vn/dot, so le nhãn). | một phần: chỉ một khoảng; không có hợp, giao | `\SetDrawRealSet{labels, show}` |  |
| `\SetExportCoords`<br>`` \SetExportCoords{A}[prefix=a_] `` | Xuất các \coordinate TikZ tại đầu mút để người dùng chú thích thêm. | mất | `\SetExport{format=tikz}` |  |

### 8. Vẽ TikZ — Venn, Hasse, Đề-các & Karnaugh

| Lệnh cũ | Công dụng | Gói hiện nay | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- | :--- | :--- |
| `\LogicDrawKarnaugh`<br>`` \LogicDrawKarnaugh{K1} `` | Vẽ bìa Karnaugh mã Gray và khung bo nhóm (kể cả nhóm cuốn 4 góc). | đủ: Karnaugh | `\SetDrawKarnaugh{highlight, labels}` |  |
| `\SetDrawCartesian`<br>`` \SetDrawCartesian{Cart} `` | Vẽ lưới tọa độ Đề-các $A \times B$ và tô nổi các cặp thuộc relation. | đủ: Finite | `\SetDrawFinite{view=grid}` |  |
| `\SetDrawHasse`<br>`` \SetDrawHasse{PF} `` | Vẽ biểu đồ Hasse phân cấp theo lực lượng tập con. | mất | `\SetDrawFinite{view=hasse}` |  |
| `\SetDrawVenn`<br>`` \SetDrawVenn{VC}[show-counts=true] `` | Vẽ biểu đồ Ven 2–3 tập, tô miền logic shade và ghi số lượng có halo. | một phần: mất tô vùng theo biểu thức (shade) | `\SetDrawVenn{highlight, fill, show-values}` |  |

### 9. Hệ thống Theme

| Lệnh cũ | Công dụng | Gói hiện nay | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- | :--- | :--- |
| `\SetDefineTheme`<br>`` \SetDefineTheme{my-set}[sgk-vietnam]{bg=white} `` | Định nghĩa theme con kế thừa từ (\SetDefineTheme{ }[ ]{ }). | lệnh chung | `\TCDefineTheme`, chung cho mọi gói |  |
| `\SetTheme`<br>`` \SetTheme{sgk-vietnam} `` | Áp dụng theme cục bộ (\SetTheme{...}) hoặc toàn cục (\SetTheme*{...}). | lệnh chung | `\TCTheme{name=…, for=…}`, chung cho mọi gói |  |
| `\SetThemeStyle`<br>`` \SetThemeStyle{theme} `` | Truy xuất giá trị tham số style hiện hành (theme, bg, dark, primary...). | lệnh chung | `\TCToken{…}` để lấy một màu hoặc nét của theme |  |

## 2. Từng khóa cũ

Một họ khóa là một bảng khóa trong mã gói cũ; nhiều lệnh có thể dùng chung một họ. Khóa có gạch dưới và gạch ngang là một.

### Họ khóa `real`

Dùng ở: `\SetReal`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `expr` | `expr`; bất phương trình thì `ineq` |  |
| `id` | `id` |  |
| `label` | không giữ: tên hiện trên hình là `labels` |  |
| `sep` | không giữ: dấu ngăn cách in theo `locale` |  |

### Họ khóa `eval`

Dùng ở: `\SetEval`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `expr` | `expr`; bất phương trình thì `ineq` |  |
| `id` | `id` |  |
| `label` | không giữ: tên hiện trên hình là `labels` |  |
| `universe` | `universe` |  |

### Họ khóa `relation`

Dùng ở: `\SetRelation`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `first`, `second` | `sets` |  |
| `id` | `id` |  |
| `type` | không giữ: mọi quan hệ đọc ở trường Relation.is-subset, Relation.is-equal, Relation.is-disjoint |  |

### Họ khóa `venn`

Dùng ở: `\SetVenn`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `id` | `id` |  |
| `sets` | `sets` |  |
| `universe` | `universe` |  |

### Họ khóa `venn_count`

Dùng ở: `\SetVennCount`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `counts` | `counts` |  |
| `id` | `id` |  |
| `labels` | `labels` |  |
| `mode` | `exact`: số đếm của đúng vùng đó, không thì tính cả phần giao |  |
| `sets` | `sets` |  |
| `universe` | `universe` |  |

### Họ khóa `finite`

Dùng ở: `\SetFinite`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `elements` | `elements` |  |
| `id` | `id` |  |
| `label` | không giữ: tên hiện trên hình là `labels` |  |
| `rule` | `rule` và `domain` |  |
| `sort` | `sort` |  |

### Họ khóa `powerset`

Dùng ở: `\SetPowerSet`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `exclude` | `avoids` |  |
| `id` | `id` |  |
| `include` | `contains` |  |
| `of` | `powerset-of` |  |
| `proper-only` | `proper-only` |  |
| `size` | `sizes` |  |

### Họ khóa `between`

Dùng ở: `\SetBetween`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `id` | `id` |  |
| `lower` | `lower-set` |  |
| `size` | `sizes` |  |
| `strict-lower` | `open-ends=lower` |  |
| `strict-upper` | `open-ends=upper` |  |
| `upper` | `upper-set` |  |

### Họ khóa `cartesian`

Dùng ở: `\SetCartesian`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `first`, `second` | `sets` |  |
| `id` | `id` |  |
| `relation` | `rule` của Relation |  |

### Họ khóa `logickarnaugh`

Dùng ở: `\LogicKarnaugh`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `expr` | `expr` |  |
| `id` | `id` |  |
| `label` | không giữ: tên hiện trên hình là `labels` |  |
| `minterms` | `minterms` |  |
| `vars` | `vars` |  |

### Họ khóa `fromineq`

Dùng ở: `\SetFromIneq`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `domain` | `domain` |  |
| `expr` | `expr`; bất phương trình thì `ineq` |  |
| `id` | `id` |  |
| `label` | không giữ: tên hiện trên hình là `labels` |  |
| `var` | `var` |  |

### Họ khóa `logicexpr`

Dùng ở: `\LogicExpr`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `expr` | `expr` |  |
| `id` | `id` |  |
| `label` | không giữ: đặt tên bằng `id` |  |
| `normal-forms` | trường Logic.cnf, Logic.dnf |  |
| `vars` | `vars` |  |

### Họ khóa `logicequiv`

Dùng ở: `\LogicEquiv`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `conclusion` | `conclusion` |  |
| `id` | `id` |  |
| `label` | không giữ: đặt tên bằng `id` |  |
| `lhs` | `left` |  |
| `mode` | không giữ: có `premises` thì là suy luận, có `left`, `right` thì là so sánh |  |
| `premises` | `premises` |  |
| `rhs` | `right` |  |
| `vars` | `vars` |  |

### Họ khóa `logictransform`

Dùng ở: `\LogicTransform`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `expr` | `expr` |  |
| `id` | `id` |  |
| `label` | không giữ: đặt tên bằng `id` |  |
| `op` | `form-of` |  |
| `vars` | `vars` |  |

### Họ khóa `paraminterval`

Dùng ở: `\SetParamInterval`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `expr` | `sets`: viết thẳng khoảng có tham số |  |
| `id` | `id` |  |
| `param` | `param` |  |
| `require-nonempty` | `kind=nonempty` |  |

### Họ khóa `paramcond`

Dùng ở: `\SetParamCondition`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `cond` | `kind` và `sets` |  |
| `domain-m` | `domain` |  |
| `id` | `id` |  |

### Họ khóa `setup`

Dùng ở: `\SetSetup`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `backend` | không giữ: gói tự chọn cách tính, không để người viết chọn |  |
| `locale` | `locale` |  |
| `on-error` | `on-error` |  |

### Họ khóa `print`

Dùng ở: `\SetPrint`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `fmt` | `form` |  |
| `id` | `id` |  |
| `sep` | không giữ: dấu ngăn cách in theo `locale` |  |

### Họ khóa `get`

Dùng ở: `\SetGet`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `id` | `id` |  |
| `into` | `\SetGet` với `into` |  |

### Họ khóa `logiccond`

Dùng ở: `\LogicCondition`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `domain` | `domain` |  |
| `id` | `id` |  |
| `label` | không giữ: đặt tên bằng `id` |  |
| `p` | `left` |  |
| `q` | `right` |  |
| `var` | `var` |  |

### Họ khóa `logicquant`

Dùng ở: `\LogicQuantifier`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `domain` | `domain` |  |
| `id` | `id` |  |
| `label` | không giữ: đặt tên bằng `id` |  |
| `pred` | `expr` |  |
| `quant` | `quantifier` |  |
| `var` | `var` |  |

### Họ khóa `tikztheme`

Dùng ở: `\SetDefineTheme`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `accent`, `dark-theme`, `primary`, `secondary`, `text` | tên vai trò màu trong `\TCDefineTheme` |  |
| `bg` | màu nền lấy từ `theme` |  |
| `parent` | tham số theme cha của `\TCDefineTheme` |  |

### Họ khóa `tikznumline`

Dùng ở: `\SetDrawNumberLine`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `bg` | màu nền lấy từ `theme` |  |
| `bracket-style` | `\TCStyle`: đầu mút kiểu ngoặc hay kiểu chấm |  |
| `id` | `id` |  |
| `scale-mode` | `ticks`: đúng tỉ lệ, hay chia đều theo thứ tự các mốc |  |
| `show-discard` | `outside=hatch` |  |
| `stagger-labels` | `label-position`; không ghi thì tự tránh nét vẽ |  |
| `theme` | `theme` |  |
| `width` | `figure-width` |  |

### Họ khóa `tikzcompare`

Dùng ở: `\SetDrawCompareLines`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `bg` | màu nền lấy từ `theme` |  |
| `bracket-style` | `\TCStyle`: đầu mút kiểu ngoặc hay kiểu chấm |  |
| `id` | `id` |  |
| `row-gap` | `figure-height` |  |
| `step` | `draw-step`, `overlay` |  |
| `theme` | `theme` |  |
| `width` | `figure-width` |  |

### Họ khóa `tikzhier`

Dùng ở: `\SetDrawNumberHierarchy`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `bg` | màu nền lấy từ `theme` |  |
| `samples` | `samples` |  |
| `theme` | `theme` |  |
| `width` | `figure-width` |  |

### Họ khóa `tikzvenn`

Dùng ở: `\SetDrawVenn`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `bg` | màu nền lấy từ `theme` |  |
| `id` | `id` |  |
| `radius` | `figure-width` |  |
| `shade` | `highlight`: viết miền cần tô, ví dụ (T \| L) - H |  |
| `show-counts` | `show-values` |  |
| `theme` | `theme` |  |

### Họ khóa `tikzhasse`

Dùng ở: `\SetDrawHasse`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `bg` | màu nền lấy từ `theme` |  |
| `id` | `id` |  |
| `theme` | `theme` |  |
| `xgap`, `ygap` | `figure-width`, `figure-height` |  |

### Họ khóa `tikzcart`

Dùng ở: `\SetDrawCartesian`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `bg` | màu nền lấy từ `theme` |  |
| `id` | `id` |  |
| `step` | `figure-width` |  |
| `theme` | `theme` |  |

### Họ khóa `tikzkmap`

Dùng ở: `\LogicDrawKarnaugh`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `bg` | màu nền lấy từ `theme` |  |
| `cell` | `figure-width` |  |
| `id` | `id` |  |
| `theme` | `theme` |  |

### Họ khóa `tikzexport`

Dùng ở: `\SetExportCoords`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `id` | `id` |  |
| `prefix` | không giữ: điểm trong TCFigure mang đúng `id` đã đặt |  |
| `width` | `figure-width` |  |

### Họ khóa `shortanswer`

Dùng ở: `\SetFormatShortAnswer`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `decimals` | `decimals` |  |
| `id` | `id` |  |
| `sep`, `target`, `val` | không giữ trong gói tính: đề thi thuộc kiểu sách |  |

### Họ khóa `buildtf`

Dùng ở: `\SetBuildTrueFalse`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `id` | `id` |  |
| `label`, `topic` | không giữ trong gói tính: đề thi thuộc kiểu sách |  |
| `seed` | `seed` |  |

### Họ khóa `printtf`

Dùng ở: `\SetPrintTrueFalseItems`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `id` | `id` |  |
| `layout`, `mode` | không giữ trong gói tính: đề thi thuộc kiểu sách |  |

### Họ khóa `printsteps`

Dùng ở: `\SetPrintSteps`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `id` | `id` |  |

### Họ khóa `printvenn`

Dùng ở: `\SetPrintVennReport`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `id` | `id` |  |

### Họ khóa `printelems`

Dùng ở: `\SetPrintElements`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `id` | `id` |  |
| `sep` | không giữ: dấu ngăn cách in theo `locale` |  |

### Họ khóa `printbetween`

Dùng ở: `\SetPrintBetween`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `id` | `id` |  |
| `max-items` | không giữ: danh sách dài tự rút gọn bằng dấu ba chấm |  |

### Họ khóa `printtruthtable`

Dùng ở: `\LogicPrintTruthTable`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `id` | `id` |  |
| `labels` | `labels`: Đ/S, T/F hay 1/0 |  |

### Họ khóa `logicexplain`

Dùng ở: `\LogicExplain`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `id` | `id` |  |

## 3. Giá trị lựa chọn cũ

### Phép toán trong `expr` của `\SetEval`

| Giá trị cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `cap` | `op=inter`, hoặc dấu giao trong `expr` |  |
| `comp` | `op=comp` với `universe` |  |
| `const`, `id` | không giữ: phần nội bộ của bộ đọc biểu thức; tên tập và tập viết ngay vẫn dùng được trong `expr` |  |
| `cup` | `op=union`, hoặc dấu hợp trong `expr` |  |
| `diff` | `op=diff`, hoặc dấu hiệu trong `expr` |  |
| `symdiff` | `op=symdiff` |  |

### `type` của `\SetRelation`

| Giá trị cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `disjoint` | trường Relation.is-disjoint |  |
| `equal` | trường Relation.is-equal |  |
| `proper-subset` | trường Relation.is-proper-subset |  |
| `subset` | trường Relation.is-subset |  |

### `relation` của `\SetCartesian`

| Giá trị cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `a!=b`, `a<=b`, `a<b`, `a=b`, `a>=b`, `a>b`, `a\|b` | `rule` của Relation, viết nguyên như cũ |  |

### `op` của `\LogicTransform`

| Giá trị cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `contrapositive` | `form-of=contrapositive` |  |
| `converse` | `form-of=converse` |  |
| `demorgan` | `form-of=de-morgan` |  |
| `inverse` | `form-of=inverse` |  |
| `negate` | `form-of=negation` |  |

### Phép nối lôgic

| Giá trị cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `and`, `iff`, `imp`, `not`, `or`, `xor` | giữ trong `expr`: and, <=>, =>, not, or, xor |  |
| `var` | tên biến trong `vars` |  |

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

### khóa `fmt`

| Giá trị cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `auto`, `interval`, `raw`, `set`, `tex` | `form` |  |

### khóa `sep`

| Giá trị cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `comma`, `semicolon` | không giữ: dấu ngăn cách in theo `locale` |  |

## 4. Trường kết quả cũ

Các trường được đọc trong bài test và tài liệu của gói cũ. `N` là một số bất kỳ.

| Trường cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `at-least-N` | trường Venn.at-least |  |
| `card`, `count`, `n` | trường Finite.size |  |
| `classification`, `tautology` | trường Logic.is-tautology, Logic.is-contradiction |  |
| `cnf` | trường Logic.cnf |  |
| `computed`, `result` | trường Logic.result, RealSet.normalized |  |
| `condition-type` | trường Logic.condition-kind |  |
| `counterexample`, `counterexample-pq` | trường Logic.counterexample |  |
| `counterexample-qp` | trường Logic.reverse-counterexample |  |
| `diff-card`, `inter-max`, `inter-min`, `union-card` | trường Venn.regions, Venn.union, Venn.min-inter, Venn.max-inter |  |
| `dnf` | trường Logic.dnf |  |
| `elements`, `elements-clist` | trường Finite.elements |  |
| `equiv`, `is-equiv` | trường Logic.is-equiv |  |
| `exactly-N` | trường Venn.exactly |  |
| `group-count`, `groups` | trường Karnaugh.groups |  |
| `holds` | trường Relation.is-subset, Relation.is-equal, Relation.is-disjoint |  |
| `integer-count` | trường RealSet.integer-count, Condition.integer-count |  |
| `integer-sum` | trường RealSet.integer-sum |  |
| `integers` | trường RealSet.integers, Condition.integers |  |
| `interval-count` | trường RealSet.interval-count |  |
| `intervals` | trường RealSet.intervals, Condition.intervals |  |
| `is-all-reals` | trường RealSet.is-all-reals |  |
| `is-antisymmetric` | trường Relation.is-antisymmetric |  |
| `is-bounded` | trường RealSet.is-bounded |  |
| `is-empty` | trường RealSet.is-empty, Finite.is-empty |  |
| `is-equivalence` | trường Relation.is-equivalence |  |
| `is-partial-order` | trường Relation.is-partial-order |  |
| `is-reflexive` | trường Relation.is-reflexive |  |
| `is-single-interval` | trường RealSet.interval-count: bằng 1 |  |
| `is-symmetric` | trường Relation.is-symmetric |  |
| `is-transitive` | trường Relation.is-transitive |  |
| `is-valid` | trường Logic.is-valid |  |
| `length` | trường RealSet.length |  |
| `max-int` | trường RealSet.max-integer |  |
| `maxterms` | trường Karnaugh.maxterms |  |
| `min-int` | trường RealSet.min-integer |  |
| `minterms` | trường Karnaugh.minterms |  |
| `neg`, `neg-pred`, `neg-quant` | trường Logic.negation |  |
| `neither-card` | trường Venn.neither |  |
| `neither-max` | trường Venn.max-neither |  |
| `neither-min` | trường Venn.min-neither |  |
| `nonempty-intervals` | trường Condition.intervals của `kind=nonempty` |  |
| `p-implies-q` | trường Logic.is-sufficient |  |
| `pairs` | trường Finite.elements của tích Đề-các, Relation.pairs |  |
| `q-implies-p` | trường Logic.is-necessary |  |
| `region.N.card` | trường Venn.regions |  |
| `simplified`, `sop` | trường Karnaugh.simplified |  |
| `subexpr`, `subexpr-cols`, `subexpr-count` | trường Logic.subexpressions |  |
| `subset-count` | trường Finite.power-count |  |
| `subsets` | trường Finite.subsets |  |
| `sum` | trường Finite.sum |  |
| `tex` | `\SetPrint{from}` |  |
| `true-count` | trường Logic.true-count |  |
| `truth`, `truth-value` | trường Logic.is-valid; với lượng từ là Logic.result |  |
| `truth-vector` | trường Logic.truth-values |  |
| `union` | trường Venn.union |  |
| `union-max` | trường Venn.max-union |  |
| `union-min` | trường Venn.min-union |  |
| `universe-card` | trường Venn.universe |  |
| `var`, `var-count` | không giữ: là khóa người viết đã nhập |  |
| `witness` | trường Logic.witness |  |

## 5. Gói hiện nay

### `Finite`: `\SetDefineFinite`, `\SetSolveFinite`, `\SetDrawFinite`

| Loại | Hiện nay | Chuẩn mới |
| :--- | :--- | :--- |
| nhập | `sets`, `op` | giữ |
| nhập | `universe-set` | `universe` |
| trường | `elements`, `size`, `is-empty`, `power-count` | giữ |
| trường | `is-subset` | trường Relation.is-subset |
| trường | `pairs` | trường Finite.elements của tích Đề-các |

### `RealSet`: `\SetDefineRealSet`, `\SetSolveRealSet`, `\SetDrawRealSet`

| Loại | Hiện nay | Chuẩn mới |
| :--- | :--- | :--- |
| nhập | `expr` | giữ |
| nhập | `param` | `param` của `\SetSolveCondition{kind=nonempty, sets, param}` |
| trường | `normalized`, `kind`, `lower`, `upper`, `is-empty`, `is-bounded`, `contains` | giữ |

### `Venn`: `\SetDefineVenn`, `\SetSolveVenn`, `\SetDrawVenn`

| Loại | Hiện nay | Chuẩn mới |
| :--- | :--- | :--- |
| nhập | `sets` | `counts`; tập đã khai thì `sets` |
| nhập | `universe` | giữ |
| trường | `universe`, `union`, `neither`, `regions` | giữ |

### `Logic`: `\SetDefineLogic`, `\SetSolveLogic`

| Loại | Hiện nay | Chuẩn mới |
| :--- | :--- | :--- |
| nhập | `expr`, `vars` | giữ |
| trường | `result`, `is-tautology`, `is-contradiction`, `is-equiv`, `truth-values` | giữ |

### `Karnaugh`: `\SetDefineKarnaugh`, `\SetSolveKarnaugh`, `\SetDrawKarnaugh`

| Loại | Hiện nay | Chuẩn mới |
| :--- | :--- | :--- |
| nhập | `minterms`, `vars` | giữ |
| trường | `simplified`, `implicants`, `literal-count` | giữ |

## 6. Lệnh của chuẩn mới

Kiểu nhập, khóa, trường của từng đối tượng: [phụ lục B](../phu-luc-b_doi-tuong.md#fastset). Ngoài ra mọi gói có `\SetSetup`, `SetScope`, `\SetVal`, `\SetGet`, `\SetPrint`, `\SetClear`, `\SetShow`, `\SetExport`.

| Lệnh | Nghĩa | Kiểu nhập | Khóa | Trường | Gói hiện nay |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `\SetDefineFinite`, `\SetSolveFinite`, `\SetDrawFinite` | Tập hữu hạn | 7 | 17 | 10 | có, sẽ mở rộng |
| `\SetDefineRelation`, `\SetSolveRelation`, `\SetDrawRelation` | Quan hệ giữa hai tập, hoặc quan hệ trên một tập | 3 | 4 | 14 | **mới** |
| `\SetDefineRealSet`, `\SetSolveRealSet`, `\SetDrawRealSet` | Tập con của tập số thực: khoảng, hợp, giao, tập nghiệm | 3 | 7 | 17 | có, sẽ mở rộng |
| `\SetDefineCondition`, `\SetSolveCondition`, `\SetDrawCondition` | Điều kiện của tham số để các tập có quan hệ cho trước | 8 | 7 | 5 | **mới** |
| `\SetDefineVenn`, `\SetSolveVenn`, `\SetDrawVenn` | Đếm bằng biểu đồ Venn | 2 | 4 | 13 | có, sẽ mở rộng |
| `\SetDefineHierarchy`, `\SetSolveHierarchy`, `\SetDrawHierarchy` | Sơ đồ bao hàm N, Z, Q, R | 1 | 1 | 1 | **mới** |
| `\SetDefineLogic`, `\SetSolveLogic`, `\SetDrawLogic` | Mệnh đề | 5 | 10 | 18 | có, sẽ mở rộng |
| `\SetDefineKarnaugh`, `\SetSolveKarnaugh`, `\SetDrawKarnaugh` | Bìa Karnaugh | 2 | 3 | 8 | có, sẽ mở rộng |
