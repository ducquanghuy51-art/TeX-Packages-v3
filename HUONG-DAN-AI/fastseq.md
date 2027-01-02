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
- Kết quả giữ dạng đúng: phân số, căn, số pi. Muốn số thập phân thì ghi `decimals=2` và dùng dấu `\approx`.
- Khóa cần một đối tượng khác thì nhận tên đã khai (`id`) hoặc giá trị viết thẳng. Dùng lại từ hai lần trở lên thì khai trước rồi gọi tên.
- Trường đúng/sai: `$\SeqPrint{from=TÊN.trường}$` in ra "đúng" hoặc "sai". Muốn tự chọn chữ: `\TCIf{TÊN.trường}{chữ khi đúng}{chữ khi sai}`.
- Trường là từ tiếng Anh (`none`, `increasing`, `unique`...): `\SeqPrint{from=TÊN.trường}` in ra tiếng Việt (vô nghiệm, đồng biến, nghiệm duy nhất...). `\SeqVal{TÊN.trường}` cho từ gốc, dùng để so sánh.
- Trường là chữ thì lấy bằng `\SeqVal{TÊN.trường}`, đặt ngoài công thức.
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

Khai một trong các cách:

- `kind=ap, first-term=12, diff=-3, n=8`: cấp số cộng cho u1 và công sai; n là số số hạng
- `kind=gp, first-term=4, ratio=1/2, n=5`: cấp số nhân cho u1 và công bội; |q| < 1 thì có trường infinite-sum
- `kind=ap, given={u_2 + u_5 = 20, S_4 = 28}, n=10`: hai điều kiện về số hạng (u_k) và tổng (S_k); tìm được first-term và diff
- `kind=gp, given={u_2 = 6, u_4 = 24}, sign=positive, n=5`: cấp số nhân từ hai số hạng; sign chọn dấu của công bội
- `kind=ap, between={2, 20}, insert=5`: chèn 5 số vào giữa 2 và 20 (kind=gp cũng được)
- `terms={3, 6, 12}`: xét ba số hạng trở lên có lập thành cấp số không: is-ap, is-gp
- `terms={m-1, 2m+1, m^2+3}, param=m`: tìm m để ba số lập thành cấp số cộng: param-values (không có hình)

`sign` nhận: `positive`, `negative`.

Thêm vào lệnh vẽ:

- `draw-step`: Chỉ vẽ chừng ấy phần đầu tiên: bất phương trình, số hạng, bước của mạng nhện hoặc kì; ví dụ `draw-step=2`
- `window`: Khung cửa sổ vẽ {xmin, xmax, ymin, ymax}; ví dụ `window={-5, 5, -5, 5}`
- `orientation`: Hướng mọc của cây, hoặc hướng của bảng (một trong `right`, `down`); ví dụ `orientation=right`

Kết quả: `first-term` số hạng đầu; `diff` công sai; `ratio` công bội; `common` công sai hoặc công bội; `terms` các số hạng đầu, nhiều nhất 30; `term-n` số hạng thứ n; `sum-n` tổng n số hạng đầu; `is-ap` dãy có là cấp số cộng không; `is-gp` dãy có là cấp số nhân không; `infinite-sum` tổng của cấp số nhân lùi vô hạn; `inserted` các số được chèn vào; `param-values` các giá trị của tham số; `solutions` số đáp số; `steps` lời giải từng bước.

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

Khai một trong các cách:

- `expr={(3n-2)/(n+1)}, n=8`: dãy cho bằng công thức: terms, limit, is-monotonic
- `expr={(3n-2)/(n+1)}, epsilon=1/100`: từ n nào thì u_n cách giới hạn chưa tới 1/100: epsilon-index
- `expr=2n - 1, where={S_n >= 50}`: n nhỏ nhất thỏa điều kiện trên u_n hoặc S_n: found-index
- `expr=k^2, var=k, start=0, n=4`: đổi chữ chỉ số, đổi chỉ số đầu
- `recurrence={u_(n+1) = u_n/2 + 3}, init=2, n=5`: dãy truy hồi: closed-form, limit
- `recurrence={u_(n+2) = u_(n+1) + u_n}, init={1, 1}, n=8`: truy hồi cấp hai, cho hai số hạng đầu
- `sequence=s, op=partial-sum, n=5`: dãy mới từ dãy s; sequence nhận cả công thức như n^2
- `sequence=n^2, op=shift, shift-by=2, n=4`: dời chỉ số
- `sequence=1/n, op=add, second=3, n=4`: add, sub, mul, div cần thêm second
- `terms={1, 3, 6, 10, 15}`: đoán công thức từ vài số hạng: closed-form

`op` nhận: `add`, `sub`, `mul`, `div`, `shift`, `reciprocal`, `partial-sum`, `difference`, `even-terms`, `odd-terms`.

Thêm vào lệnh vẽ:

- `show-values`: Có ghi số lên hình hay không; ví dụ `show-values=true`
- `draw-step`: Chỉ vẽ chừng ấy phần đầu tiên: bất phương trình, số hạng, bước của mạng nhện hoặc kì; ví dụ `draw-step=2`
- `window`: Khung cửa sổ vẽ {xmin, xmax, ymin, ymax}; ví dụ `window={-5, 5, -5, 5}`
- `orientation`: Hướng mọc của cây, hoặc hướng của bảng (một trong `right`, `down`); ví dụ `orientation=right`

Kết quả: `terms` các số hạng; `diffs` các sai phân, mỗi bậc trong một ngoặc vuông; `limit` giới hạn; `limit-status` hữu hạn (finite), vô cực (infinite), không có (none) hoặc chưa kết luận được (unknown); `limit-form` dạng của dãy: rational, radical, exponential, power, trig, logarithm, constant, recurrence; `converges` dãy có giới hạn hữu hạn không; `closed-form` công thức của số hạng thứ n; `found-index` chỉ số đầu tiên thỏa where; `epsilon-index` chỉ số đầu tiên mà dãy cách giới hạn chưa tới epsilon; `is-monotonic` dãy có chỉ tăng hoặc chỉ giảm không, xét 200 số hạng đầu; `trend` tăng (increasing), giảm (decreasing), không đổi (constant), non-decreasing, non-increasing, hoặc none; `poly-degree` bậc, khi dãy là đa thức của n; `char-roots` nghiệm của phương trình đặc trưng; `fixed-point` các số L mà u_n = L thì dãy đứng yên; `steps` lời giải từng bước.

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

Ví dụ: Hình mạng nhện trong một khung chung

```latex
\SeqSolveFormula{id=r, recurrence={u_(n+1) = sqrt(3u_n + 4)}, init=1, n=5}
\begin{center}
\begin{TCFigure}[axes, aspect=0.65, window={-0.5, 5.5, -0.5, 5}]
  \SeqDrawFormula{id=r, view=cobweb, show=none}
  \draw[dashed] (4, 0) -- (4, 4);
  \node[above left] at (4, 4) {$L = 4$};
\end{TCFigure}
\end{center}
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

Ví dụ: Kết luận về dãy số, in bằng chữ

```latex
\SeqSolveFormula{id=u, expr={(3n-2)/(n+1)}}
\SeqPrint{from=u.trend}, \SeqPrint{from=u.limit-status}, dạng \SeqPrint{from=u.limit-form}.

$\SeqPrint{from=u.steps}$
```

### Sum: Tổng hữu hạn

Lệnh: `\SeqSolveSum`. Không có lệnh vẽ.

Khai một trong các cách:

- `expr=n^2, lower=1, upper=5`: tổng có số hạng thứ n là n^2, n từ 1 đến 5
- `expr={1/(k*(k+1))}, var=k, lower=1, upper=9`: chữ chỉ số khác
- `expr={3*2^n}, lower=0, upper=8, threshold=1000`: chỉ số đầu tiên mà tổng đạt 1000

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

Ví dụ: Loại tổng

```latex
\SeqSolveSum{id=t, expr={1/(k(k+1))}, var=k, lower=1, upper=99}
Tổng này thuộc loại \SeqPrint{from=t.sum-kind}.
```

### Induction: Mệnh đề quy nạp: bước cơ sở và bước chuyển

Lệnh: `\SeqSolveInduction`. Không có lệnh vẽ.

Khai một trong các cách:

- `kind=sum, expr=n^2, rhs={n(n+1)(2n+1)/6}`: chứng minh tổng các số hạng expr bằng rhs
- `kind=divisibility, expr={n^3 + 2n}, divisor=3`: expr chia hết cho divisor
- `kind=inequality, ineq={2^n > n^2}, start=5`: bất đẳng thức với mọi n từ start; sai thì chỉ ra n sai đầu tiên
- `kind=strong, recurrence={u_(n+2) = 3u_(n+1) - 2u_n}, init={3, 5}, rhs={2^n + 1}`: công thức tổng quát của dãy truy hồi

Kết quả: `holds` mệnh đề đúng với mọi số đã thử; `base-holds` bước cơ sở có đúng không; `step-holds` đúng ở k thì có đúng ở k + 1 không, với các số đã thử; `base-left` vế trái ở bước cơ sở; `base-right` vế phải ở bước cơ sở; `first-failure` số đầu tiên làm mệnh đề sai; `steps` bước cơ sở, giả thiết và điều cần chứng minh.

Ví dụ: Tổng các bình phương

```latex
\SeqSolveInduction{id=i, kind=sum, expr=n^2, rhs={n(n+1)(2n+1)/6}}
\SeqPrint{from=i.steps}
```

Ví dụ: Chia hết cho 3

```latex
\SeqSolveInduction{id=d, kind=divisibility, expr={n^3 + 2n}, divisor=3}
Các số đã thử \TCIf{d.holds}{đều chia hết}{không cùng chia hết} cho 3.
```

Ví dụ: Một mệnh đề sai

```latex
\SeqSolveInduction{id=b, kind=inequality, ineq={2^n > n^2}}
Sai lần đầu ở $n = \SeqPrint{from=b.first-failure}$.
```

### Decimal: Số thập phân vô hạn tuần hoàn

Lệnh: `\SeqSolveDecimal`. Không có lệnh vẽ.

Khai một trong các cách:

- `decimal={0.(3)}`: phần tuần hoàn đặt trong ngoặc tròn
- `decimal={2.1(45)}`: 2,1454545...

Kết quả: `fraction` phân số tối giản; `period` chu kì; `numerator` tử số; `denominator` mẫu số; `steps` lời giải từng bước.

Ví dụ: Số 2,1(45)

```latex
\SeqSolveDecimal{id=x, decimal={2.1(45)}}
$2{,}1(45) = \SeqPrint{from=x.fraction}$, chu kì \SeqPrint{from=x.period}.
```

### Finance: Bài toán lãi suất: gửi tiền, rút dần, vay trả góp

Lệnh: `\SeqSolveFinance`, `\SeqDrawFinance`.

Khai một trong các cách:

- `kind=simple, principal=1000, rate=6\%, periods=3`: lãi đơn
- `kind=compound, principal=1000, rate=8\%, periods=2, compounding=quarter`: lãi kép, nhập lãi theo quý; không ghi compounding thì nhập lãi mỗi kì
- `kind=compound, principal=1000, rate=6\%, periods=5, inflation=3\%`: có lạm phát
- `kind=savings, payment=100, rate=1/10, periods=5`: mỗi kì gửi thêm 100; timing=start là gửi đầu kì
- `kind=annuity, principal=1000, rate=1/10, withdraw=300`: rút dần mỗi kì 300: rút được mấy kì
- `kind=annuity, principal=1000, rate=1/10, periods=5`: rút dần hết trong 5 kì: mỗi kì bao nhiêu
- `kind=loan, principal=1000, rate=1/10, periods=4`: trả góp đều; method=equal-principal là trả gốc đều
- `kind=loan, principal=1000, rate=12\%, periods=3, period-unit=month, round-to=1`: kì theo tháng, lãi suất theo năm, làm tròn đến đơn vị
- `kind=loan-by-payment, principal=1000, rate=1/100, payment=300`: biết tiền trả mỗi kì, tìm số kì
- `kind=simple-goal, threshold=1500, principal=1000, periods=5`: thiếu một trong principal, rate, periods thì tìm cái đó
- `kind=compound-goal, threshold=200, principal=100, rate=1/10`: sau mấy kì thì đủ 200
- `kind=savings-goal, threshold=331, rate=1/10, periods=3`: mỗi kì gửi bao nhiêu để đủ 331; ghi payment thay periods thì tìm số kì

`method` nhận: `equal-payment`, `equal-principal`.

`period-unit` nhận: `year`, `half-year`, `quarter`, `month`.

`rate-unit` nhận: `year`, `half-year`, `quarter`, `month`.

`compounding` nhận: `year`, `half-year`, `quarter`, `month`, `continuous`.

`timing` nhận: `end`, `start`.

Thêm vào lệnh vẽ:

- `draw-step`: Chỉ vẽ chừng ấy phần đầu tiên: bất phương trình, số hạng, bước của mạng nhện hoặc kì; ví dụ `draw-step=2`
- `window`: Khung cửa sổ vẽ {xmin, xmax, ymin, ymax}; ví dụ `window={-5, 5, -5, 5}`
- `highlight`: Phần được làm nổi: tên các mặt của khối, điều kiện của biến cố, số mũ của hạng tử trong khai triển Newton, hoặc số hàng đầu và cuối của bảng trả góp; ví dụ `highlight={SAB, ABCD}`

Kết quả: `future-value` số tiền ở cuối; `present-value` số tiền ban đầu, hoặc giá trị ban đầu của các khoản góp; `interest` tổng tiền lãi; `payment` số tiền góp hoặc trả mỗi kì; `deposit` tổng tiền đã gửi vào; `real-value` số tiền cuối tính theo giá lúc đầu, khi có inflation; `found-periods` số kì tìm được; infinity là không bao giờ đạt; `found-rate` lãi suất tìm được; `schedule` số dư sau từng kì; `effective-rate` lãi suất thực của một năm; `total-paid` tổng tiền phải trả, hoặc tổng tiền rút ra; `first-payment` khoản đầu tiên; `last-payment` khoản cuối cùng; `steps` từng kì: số dư đầu, lãi, tiền trả, số dư cuối.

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

Khai một trong các cách:

- `plans={p, q}, names={Trả đều, Gốc đều}`: so sánh các bài toán Finance đã giải, gọi theo tên

Thêm vào lệnh vẽ:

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
