# fastseq: Cấp số, dãy số, tổng hữu hạn, quy nạp, số thập phân tuần hoàn và toán tài chính

Tệp này đủ để dùng gói `fastseq`. Không cần đọc tệp nào khác trong kho.

**Người dùng:** đưa tệp này cho một AI kèm câu: *"Đọc tệp hướng dẫn này rồi viết mã LaTeX cho bài sau, chỉ trả về mã: …"*. Tự viết tay thì chép một mẫu bên dưới rồi sửa số.

**AI:** chỉ dùng lệnh, khóa và trường có trong tệp này, không tự đặt thêm. Đừng tự tính hay tự viết TikZ khi gói làm được: khai đề bài bằng `Solve`, in số bằng `Print`, vẽ bằng `Draw`. Trả về một tài liệu biên dịch được ngay. Việc gói không có thì nói thẳng là không có.

## 1. Khung tài liệu

```latex
\documentclass{article}
\usepackage{amsmath,fontspec}
\usepackage[draw]{fastseq}
\begin{document}
% mã của bài đặt ở đây
\end{document}
```

Biên dịch bằng `lualatex`. Tệp `.sty` lấy ở https://ducquanghuy51-art.github.io/TeX-Packages-v3/tai-ve/tex-compute.zip, giải nén cạnh tài liệu.

## 2. Ba bước

| Bước | Viết | Ghi nhớ |
| :-- | :-- | :-- |
| Giải | `\SeqSolve<Đối tượng>{id=TÊN, khóa=giá trị, ...}` | không in gì ra trang; `id` tự đặt, mỗi đối tượng một tên |
| In số | `$\SeqPrint{from=TÊN.trường}$` | thêm `decimals=2` để làm tròn |
| Vẽ | `\SeqDraw<Đối tượng>{id=TÊN}` | mỗi lệnh ra một hình |

- Giá trị có dấu phẩy, dấu `=` hoặc ngoặc vuông phải bọc ngoặc nhọn: `khóa={...}`.
- Kết quả có căn, số pi hay góc lẻ: luôn ghi `decimals` và dùng dấu `\approx`.
- Trường là chữ hoặc đúng/sai (`true`, `false`) thì lấy bằng `\SeqVal{TÊN.trường}`, đặt ngoài công thức.
- Đặt chung cho cả tài liệu: `\SeqSetup{decimals=2}`. Đổi màu hình: `\TCTheme{name=sgk-vietnam}`; in đen trắng: `\TCTheme{mode=bw}`.

## 3. Chọn đối tượng

- **Progression**: Cấp số cộng, cấp số nhân: tìm từ số hạng đầu, từ hai điều kiện, chèn số vào giữa, hoặc nhận dạng một dãy số.
- **Formula**: Dãy số cho bằng công thức, hệ thức truy hồi, phép toán trên dãy khác, hoặc vài số hạng: giới hạn, tính tăng giảm, sai phân, công thức tổng quát.
- **Sum**: Tổng hữu hạn: giá trị, công thức theo n, và chỉ số đầu tiên mà tổng đạt một ngưỡng.
- **Induction**: Mệnh đề quy nạp: kiểm bước cơ sở, bước chuyển, và chỉ ra số đầu tiên làm mệnh đề sai.
- **Decimal**: Đổi số thập phân vô hạn tuần hoàn ra phân số.
- **Finance**: Bài toán lãi suất: lãi đơn, lãi kép, gửi góp, rút dần, trả góp; tìm được cả số kì, lãi suất, số tiền góp.
- **Plans**: So sánh các phương án tài chính: gửi thì lãi nhiều hơn là hơn, vay thì trả ít hơn là hơn.

## 4. Từng đối tượng

### Progression: Cấp số cộng, cấp số nhân

Lệnh: `\SeqSolveProgression`, `\SeqDrawProgression`.

- `kind`: cấp số cộng (ap) hoặc cấp số nhân (gp) (một trong `ap`, `gp`); ví dụ `kind=ap`
- `first-term`: Số hạng đầu của cấp số; ví dụ `first-term=12`
- `diff`: công sai, khi kind=ap; ví dụ `diff=-3`
- `ratio`: công bội, khi kind=gp; ví dụ `ratio=1/2`
- `given`: hai điều kiện: u_3 = 7 là số hạng, S_4 = 28 là tổng; cấp số nhân chỉ nhận hai số hạng; ví dụ `given={u_2 + u_5 = 20, S_4 = 28}`
- `sign`: chọn công bội dương hay âm khi có hai đáp số (một trong `positive`, `negative`); ví dụ `sign=positive`
- `between`: hai số ở hai đầu; ví dụ `between={2, 20}`
- `insert`: số các số chèn vào giữa; ví dụ `insert=5`
- `terms`: từ ba số hạng liên tiếp trở lên, để xem có là cấp số không; ví dụ `terms={m-1, 2m+1, m^2+3}`
- `param`: tên tham số có trong các số hạng; ví dụ `param=m`
- `n`: số số hạng; không ghi thì số hạng và tổng viết theo n; ví dụ `n=8`
- `draw-step`: Chỉ vẽ chừng ấy phần đầu tiên: bất phương trình, số hạng, bước của mạng nhện hoặc kì; ví dụ `draw-step=2`
- `window`: Khung cửa sổ vẽ {xmin, xmax, ymin, ymax}; ví dụ `window={-5, 5, -5, 5}`
- `orientation`: Hướng mọc của cây, hoặc hướng của bảng (một trong `right`, `down`); ví dụ `orientation=right`

Kết quả: `first-term`, `diff`, `ratio`, `common`, `terms`, `term-n`, `sum-n`, `is-ap`, `is-gp`, `infinite-sum`, `inserted`, `param-values`, `solutions`, `steps`.

Ví dụ: Số hạng thứ n và tổng

```latex
\SeqSolveProgression{id=a, kind=ap, first-term=12, diff=-3, n=8}
$u_8 = \SeqPrint{from=a.term-n}$, $S_8 = \SeqPrint{from=a.sum-n}$.

\begin{center}\SeqDrawProgression{id=a}\end{center}
```

Ví dụ: Biết hai điều kiện

```latex
\SeqSolveProgression{id=b, kind=ap, given={u_2 + u_5 = 20, S_4 = 28}, n=10}
$u_1 = \SeqPrint{from=b.first-term}$, $d = \SeqPrint{from=b.diff}$, $u_{10} = \SeqPrint{from=b.term-n}$.
```

Ví dụ: Chèn năm số vào giữa 2 và 20

```latex
\SeqSolveProgression{id=c, kind=ap, between={2, 20}, insert=5}
Các số cần chèn: $\SeqPrint{from=c.inserted}$.
```

Ví dụ: Ba số hạng chứa tham số

```latex
\SeqSolveProgression{id=m, terms={m-1, 2m+1, m^2+3}, param=m}
Ba số lập thành cấp số cộng khi $m \in \{\SeqPrint{from=m.param-values}\}$.
```

Ví dụ: Tổng của cấp số nhân lùi vô hạn

```latex
\SeqSolveProgression{id=g, kind=gp, first-term=4, ratio=1/2, n=5}
$S = \SeqPrint{from=g.infinite-sum}$.

\begin{center}\SeqDrawProgression{id=g, show={sum, infinite-sum}}\end{center}
```

Ví dụ: Các hình vuông nối trung điểm

```latex
\SeqSolveProgression{id=v, kind=gp, first-term=4, ratio={sqrt(2)/2}, n=6}
\begin{center}\SeqDrawProgression{id=v, view=nested-squares}\end{center}
```

Ví dụ: Quả bóng nảy

```latex
\SeqSolveProgression{id=q, kind=gp, first-term=8, ratio=3/4, n=5}
\begin{center}\SeqDrawProgression{id=q, view=bouncing-ball, show-values=true, decimals=1}\end{center}
```

### Formula: Dãy số cho bởi công thức, hệ thức truy hồi, dãy khác hoặc vài số hạng

Lệnh: `\SeqSolveFormula`, `\SeqDrawFormula`.

- `expr`: công thức của số hạng thứ n; ví dụ `expr={(3n-2)/(n+1)}`
- `recurrence`: hệ thức như u_(n+1) = 2u_n + 1, lùi nhiều nhất hai số hạng; ví dụ `recurrence={u_(n+1) = u_n/2 + 3}`
- `init`: các số hạng đầu của dãy truy hồi; ví dụ `init=1`
- `sequence`: dãy ban đầu: tên một dãy đã giải, hoặc công thức; ví dụ `sequence=n^2`
- `op`: phép toán trên dãy (một trong `add`, `sub`, `mul`, `div`, `shift`, `reciprocal`, `partial-sum`, `difference`, `even-terms`, `odd-terms`); ví dụ `op=partial-sum`
- `second`: dãy thứ hai khi cộng, trừ, nhân, chia; ví dụ `second=2n + 1`
- `shift-by`: số bậc dời, khi op=shift; ví dụ `shift-by=2`
- `terms`: vài số hạng đầu, để tìm công thức; ví dụ `terms={1, 3, 6, 10, 15}`
- `var`: chữ chỉ số, thường là n; ví dụ `var=x`
- `n`: số số hạng cần tính, mặc định 10; ví dụ `n=9`
- `start`: chỉ số của số hạng đầu, mặc định 1; ví dụ `start=0`
- `where`: điều kiện cần tìm: u_n > 100, hoặc S_n >= 50 với tổng; ví dụ `where={u_n > 100}`
- `epsilon`: khoảng cách tới giới hạn; ví dụ `epsilon=1/2`
- `max-order`: số bậc sai phân, mặc định 3; ví dụ `max-order=3`
- `show-values`: Có ghi số lên hình hay không; ví dụ `show-values=true`
- `draw-step`: Chỉ vẽ chừng ấy phần đầu tiên: bất phương trình, số hạng, bước của mạng nhện hoặc kì; ví dụ `draw-step=2`
- `window`: Khung cửa sổ vẽ {xmin, xmax, ymin, ymax}; ví dụ `window={-5, 5, -5, 5}`
- `orientation`: Hướng mọc của cây, hoặc hướng của bảng (một trong `right`, `down`); ví dụ `orientation=right`

Kết quả: `terms`, `diffs`, `limit`, `limit-status`, `limit-form`, `converges`, `closed-form`, `found-index`, `epsilon-index`, `is-monotonic`, `trend`, `poly-degree`, `char-roots`, `fixed-point`, `steps`.

Ví dụ: Giới hạn, và từ đâu dãy gần giới hạn

```latex
\SeqSolveFormula{id=u, expr={(3n-2)/(n+1)}, n=9, epsilon=1/2}
$\lim u_n = \SeqPrint{from=u.limit}$; từ $n = \SeqPrint{from=u.epsilon-index}$ thì $|u_n - 3| < \frac12$.

\begin{center}\SeqDrawFormula{id=u, show={limit, epsilon-band}}\end{center}
```

Ví dụ: Dãy truy hồi bậc nhất

```latex
\SeqSolveFormula{id=r, recurrence={u_(n+1) = u_n/2 + 3}, init=1, n=5}
$u_n$: $\SeqPrint{from=r.terms}$, giới hạn $\SeqPrint{from=r.limit}$.

\begin{center}\SeqDrawFormula{id=r, view=cobweb, show={arrows, fixed-point}}\end{center}
```

Ví dụ: Dãy Fibonacci

```latex
\SeqSolveFormula{id=f, recurrence={u_(n+2) = u_(n+1) + u_n}, init={1, 1}, n=9}
\begin{center}\SeqDrawFormula{id=f, view=table}\end{center}
```

Ví dụ: Đoán công thức từ vài số hạng

```latex
\SeqSolveFormula{id=t, terms={1, 3, 6, 10, 15}}
$u_n = \SeqPrint{from=t.closed-form}$, sai phân: $\SeqPrint{from=t.diffs}$.
```

Ví dụ: Tổng riêng của một dãy

```latex
\SeqSolveFormula{id=x, expr=n^2}
\SeqSolveFormula{id=s, sequence=x, op=partial-sum, n=6}
$S_n = \SeqPrint{from=s.closed-form}$.
```

Ví dụ: Số hạng đầu tiên lớn hơn 100

```latex
\SeqSolveFormula{id=w, expr={n^2 - 5n}, where={u_n > 100}}
$n = \SeqPrint{from=w.found-index}$.
```

### Sum: Tổng hữu hạn

Lệnh: `\SeqSolveSum`. Không có lệnh vẽ.

- `expr`: số hạng cần cộng, hoặc tên một Formula đã giải; ví dụ `expr=n^2`
- `lower`: chỉ số bắt đầu; ví dụ `lower=1`
- `upper`: chỉ số kết thúc; ví dụ `upper=8`
- `var`: chữ chỉ số, thường là n; ví dụ `var=k`
- `threshold`: số mà tổng cần đạt; ví dụ `threshold=100`

Kết quả: `total` tổng; `partials` các tổng riêng, nhiều nhất 30; `closed-form` tổng viết theo n; `found-index` chỉ số đầu tiên mà tổng đạt threshold; `infinite-sum` số mà tổng tới gần khi cộng mãi; `sum-kind` đa thức (polynomial), cấp số nhân (geometric), rút gọn được (telescoping) hoặc other.

Ví dụ: Tổng bình phương, và khi nào đạt 100

```latex
\SeqSolveSum{id=s, expr=n^2, lower=1, upper=8, threshold=100}
$\sum_{n=1}^{8} n^2 = \SeqPrint{from=s.total}$; tổng đạt 100 từ $n=\SeqPrint{from=s.found-index}$.
```

Ví dụ: Tổng rút gọn được

```latex
\SeqSolveSum{id=t, expr={1/(k(k+1))}, var=k, lower=1, upper=99}
Tổng bằng $\SeqPrint{from=t.total}$; cộng mãi thì tới $\SeqPrint{from=t.infinite-sum}$.
```

### Induction: Mệnh đề quy nạp: bước cơ sở và bước chuyển

Lệnh: `\SeqSolveInduction`. Không có lệnh vẽ.

- `kind`: tổng (sum), chia hết (divisibility), bất đẳng thức (inequality) hoặc dãy truy hồi (strong) (một trong `sum`, `divisibility`, `inequality`, `strong`); ví dụ `kind=sum`
- `expr`: số hạng của tổng, hoặc biểu thức cần chia hết; ví dụ `expr=n^2`
- `rhs`: vế phải cần chứng minh; ví dụ `rhs={n(n+1)(2n+1)/6}`
- `divisor`: số chia; ví dụ `divisor=3`
- `ineq`: bất đẳng thức cần chứng minh; ví dụ `ineq={2^n > n^2}`
- `recurrence`: hệ thức truy hồi của dãy; ví dụ `recurrence=u_(n+1) = u_n/2 + 3`
- `init`: các số hạng đầu của dãy; ví dụ `init={0, 1}`
- `start`: số bắt đầu, mặc định 1; ví dụ `start=0`
- `var`: chữ chỉ số, thường là n; ví dụ `var=x`
- `n`: số trường hợp thử tiếp sau start, mặc định 20; ví dụ `n=5`

Kết quả: `holds` mệnh đề đúng với mọi số đã thử; `base-holds` bước cơ sở có đúng không; `step-holds` đúng ở k thì có đúng ở k + 1 không, với các số đã thử; `base-left` vế trái ở bước cơ sở; `base-right` vế phải ở bước cơ sở; `first-failure` số đầu tiên làm mệnh đề sai; `steps` bước cơ sở, giả thiết và điều cần chứng minh.

Ví dụ: Tổng các bình phương

```latex
\SeqSolveInduction{id=i, kind=sum, expr=n^2, rhs={n(n+1)(2n+1)/6}}
\SeqPrint{from=i.steps}
```

Ví dụ: Chia hết cho 3

```latex
\SeqSolveInduction{id=d, kind=divisibility, expr={n^3 + 2n}, divisor=3}
Mệnh đề đúng với các số đã thử: \SeqPrint{from=d.holds}.
```

Ví dụ: Một mệnh đề sai

```latex
\SeqSolveInduction{id=b, kind=inequality, ineq={2^n > n^2}}
Sai lần đầu ở $n = \SeqPrint{from=b.first-failure}$.
```

### Decimal: Số thập phân vô hạn tuần hoàn

Lệnh: `\SeqSolveDecimal`. Không có lệnh vẽ.

- `decimal` **bắt buộc**: số thập phân, phần lặp lại viết trong ngoặc tròn; dấu thập phân là chấm hoặc phẩy; ví dụ `decimal={2.1(45)}`

Kết quả: `fraction` phân số tối giản; `period` chu kì; `numerator` tử số; `denominator` mẫu số; `steps` lời giải từng bước.

Ví dụ: Số 2,1(45)

```latex
\SeqSolveDecimal{id=x, decimal={2.1(45)}}
$2{,}1(45) = \SeqPrint{from=x.fraction}$, chu kì \SeqPrint{from=x.period}.
```

### Finance: Bài toán lãi suất: gửi tiền, rút dần, vay trả góp

Lệnh: `\SeqSolveFinance`, `\SeqDrawFinance`.

- `kind`: lãi đơn (simple), lãi kép (compound), gửi góp (savings), rút dần (annuity), vay (loan), tìm số còn thiếu (…-goal), vay với tiền trả đã biết (loan-by-payment) (một trong `simple`, `compound`, `savings`, `annuity`, `loan`, `simple-goal`, `compound-goal`, `savings-goal`, `loan-by-payment`); ví dụ `kind=compound`
- `principal`: số tiền ban đầu; ví dụ `principal=10`
- `rate`: lãi suất trong một rate-unit, viết 8% hoặc 0.08; ví dụ `rate=8\%`
- `periods`: số kì; ví dụ `periods=5`
- `payment`: số tiền góp hoặc trả mỗi kì; ví dụ `payment=5`
- `withdraw`: số tiền rút mỗi kì; không ghi thì rút đều cho hết; ví dụ `withdraw=300`
- `threshold`: số tiền cần có; ví dụ `threshold=200`
- `method`: trả đều cả gốc lẫn lãi (equal-payment) hoặc trả gốc đều (equal-principal) (một trong `equal-payment`, `equal-principal`); ví dụ `method=equal-principal`
- `period-unit`: độ dài một kì; không ghi thì bằng rate-unit (một trong `year`, `half-year`, `quarter`, `month`); ví dụ `period-unit=month`
- `rate-unit`: lãi suất tính theo năm, nửa năm, quý hay tháng (một trong `year`, `half-year`, `quarter`, `month`); ví dụ `rate-unit=month`
- `compounding`: bao lâu nhập lãi một lần; không ghi thì mỗi kì một lần (một trong `year`, `half-year`, `quarter`, `month`, `continuous`); ví dụ `compounding=quarter`
- `inflation`: lạm phát mỗi năm; ví dụ `inflation=3%`
- `timing`: góp, rút, trả ở cuối kì (end) hay đầu kì (start) (một trong `end`, `start`); ví dụ `timing=start`
- `round-to`: làm tròn mọi số tiền tới bội của số này; ví dụ `round-to=0.5`
- `draw-step`: Chỉ vẽ chừng ấy phần đầu tiên: bất phương trình, số hạng, bước của mạng nhện hoặc kì; ví dụ `draw-step=2`
- `window`: Khung cửa sổ vẽ {xmin, xmax, ymin, ymax}; ví dụ `window={-5, 5, -5, 5}`
- `highlight`: Phần được làm nổi: tên các mặt của khối, điều kiện của biến cố, số mũ của hạng tử trong khai triển Newton, hoặc số hàng đầu và cuối của bảng trả góp; ví dụ `highlight={SAB, ABCD}`

Kết quả: `future-value`, `present-value`, `interest`, `payment`, `deposit`, `real-value`, `found-periods`, `found-rate`, `schedule`, `effective-rate`, `total-paid`, `first-payment`, `last-payment`, `steps`.

Ví dụ: Gửi 10 triệu, lãi kép 8% mỗi năm

```latex
\SeqSolveFinance{id=f, kind=compound, principal=10, rate=8\%, periods=5}
Sau 5 năm có $\SeqPrint{from=f.future-value, decimals=2}$ triệu đồng.

\begin{center}\SeqDrawFinance{id=f, decimals=2}\end{center}
```

Ví dụ: Trả góp hằng tháng

```latex
\SeqSolveFinance{id=l, kind=loan, principal=60, rate=12\%, periods=12, period-unit=month}
Mỗi tháng trả $\SeqPrint{from=l.payment, decimals=3}$ triệu, tổng lãi $\SeqPrint{from=l.interest, decimals=3}$ triệu.

\begin{center}\SeqDrawFinance{id=l, view=breakdown}\end{center}
```

Ví dụ: Bảng trả góp

```latex
\SeqSolveFinance{id=b, kind=loan, principal=1000, rate=10\%, periods=5, method=equal-principal}
\begin{center}\SeqDrawFinance{id=b, view=table, show=totals}\end{center}
```

Ví dụ: Bao lâu thì tiền tăng gấp đôi?

```latex
\SeqSolveFinance{id=g, kind=compound-goal, principal=100, threshold=200, rate=7\%}
Sau $\SeqPrint{from=g.found-periods}$ năm.
```

Ví dụ: Dòng tiền của gửi góp

```latex
\SeqSolveFinance{id=s, kind=savings, payment=5, rate=1\%, periods=6, rate-unit=month}
\begin{center}\SeqDrawFinance{id=s, view=cash-flow, show-values=true, decimals=1}\end{center}
```

### Plans: So sánh các phương án tài chính

Lệnh: `\SeqSolvePlans`, `\SeqDrawPlans`.

- `plans`: tên các bài toán Finance đã giải; ví dụ `plans={a, b}`
- `names`: tên ghi lên hình và kết quả; không ghi thì dùng tên đối tượng; ví dụ `names={A, B}`
- `by`: Đại lượng vẽ: tần số, tần số tương đối, tích lũy, mật độ; hoặc tiền lãi, tiền trả, tổng tiền (một trong `interest`, `payment`, `total`); ví dụ `by=interest`
- `window`: Khung cửa sổ vẽ {xmin, xmax, ymin, ymax}; ví dụ `window={-5, 5, -5, 5}`

Kết quả: `best` phương án nên chọn; `totals` tổng nhận về hoặc tổng phải trả của từng phương án; `interests` tiền lãi của từng phương án; `difference` tiền lãi chênh nhau nhiều nhất; `steps` phép tính của từng phương án.

Ví dụ: Lãi kép 10% hay lãi đơn 12%

```latex
\SeqSolveFinance{id=a, kind=compound, principal=100, rate=10\%, periods=3}
\SeqSolveFinance{id=b, kind=simple, principal=100, rate=12\%, periods=3}
\SeqSolvePlans{id=p, plans={a, b}, names={A, B}}
Nên chọn phương án \SeqPrint{from=p.best}, hơn $\SeqPrint{from=p.difference, decimals=1}$ triệu đồng.

\begin{center}\SeqDrawPlans{id=p, by=interest, show-values=true, decimals=1}\end{center}
```

Ví dụ: Số dư qua từng năm

```latex
\SeqSolveFinance{id=a, kind=compound, principal=100, rate=10\%, periods=8}
\SeqSolveFinance{id=b, kind=simple, principal=100, rate=12\%, periods=8}
\SeqSolvePlans{id=p, plans={a, b}, names={A, B}}
\begin{center}\SeqDrawPlans{id=p, view=lines}\end{center}
```
