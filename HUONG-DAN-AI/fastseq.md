# fastseq: Cấp số, dãy số tổng quát, tổng riêng và toán tài chính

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

- **Progression**: Cấp số cộng và cấp số nhân: số hạng thứ n, tổng n số hạng, công sai hoặc công bội.
- **Formula**: Dãy số cho bằng công thức hoặc truy hồi: các số hạng, sai phân, giới hạn.
- **Sum**: Tổng riêng của dãy và chỉ số đầu tiên vượt một ngưỡng.
- **Finance**: Toán tài chính: lãi đơn, lãi kép, gửi định kỳ, vay trả góp.

## 4. Từng đối tượng

### Progression: Cấp số cộng (AP), cấp số nhân (GP), kiểm tra dãy số hạng và tổng vô hạn

Lệnh: `\SeqSolveProgression`, `\SeqDrawProgression`.

- `kind` **bắt buộc**: cấp số cộng (ap) hoặc cấp số nhân (gp) (một trong `ap`, `gp`); ví dụ `kind=ap`
- `first-term`: Số hạng đầu của cấp số; ví dụ `first-term=12`
- `diff`: Công sai của cấp số cộng; ví dụ `diff=-3`
- `ratio`: Tỉ số; với cấp số nhân là công bội; ví dụ `ratio=-1/2`
- `n`: số số hạng; ví dụ `n=8`
- `terms`: Danh sách số hạng đã biết của dãy; ví dụ `terms={1, 3, 5, 7}`

Kết quả: `term-n` số hạng thứ n; `sum-n` tổng n số hạng đầu; `is-ap` dãy có là cấp số cộng không; `is-gp` dãy có là cấp số nhân không; `common` công sai hoặc công bội; `fraction` tổng của cấp số nhân lùi vô hạn.

Ví dụ: Cấp số cộng giảm dần

```latex
\SeqSolveProgression{id=a, kind=ap, first-term=12, diff=-3, n=8}
$u_8 = \SeqPrint{from=a.term-n}$, $S_8 = \SeqPrint{from=a.sum-n}$

\begin{center}\SeqDrawProgression{id=a}\end{center}
```

Ví dụ: Cấp số nhân đan dấu

```latex
\SeqSolveProgression{id=g, kind=gp, first-term=16, ratio=-1/2, n=6}
$u_6 = \SeqPrint{from=g.term-n}$, $S_6 = \SeqPrint{from=g.sum-n}$

\begin{center}\SeqDrawProgression{id=g}\end{center}
```

### Formula: Dãy số cho bởi công thức hoặc truy hồi, sai phân và giới hạn số

Lệnh: `\SeqSolveFormula`, `\SeqDrawFormula`.

- `expr`: công thức theo n; với dãy truy hồi, u là số hạng liền trước và v là số hạng trước nữa; ví dụ `expr={n/(n+1)}`
- `init`: các số hạng đầu của dãy truy hồi; ví dụ `init={0, 1}`
- `n`: số số hạng cần tính; ví dụ `n=8`

Kết quả: `terms` các số hạng; `diffs` hiệu của hai số hạng liên tiếp; `limit` giới hạn của dãy, tìm bằng số; `converges` dãy có hội tụ không; `closed-form` công thức của số hạng tổng quát.

Ví dụ: Liệt kê và vẽ dãy số

```latex
\SeqSolveFormula{id=u, expr={n/(n+1)}, n=8}
$u_n = \frac{n}{n+1}$: $\SeqPrint{from=u.terms}$

\begin{center}\SeqDrawFormula{id=u}\end{center}
```

### Sum: Tính tổng riêng và tìm chỉ số thỏa điều kiện

Lệnh: `\SeqSolveSum`, `\SeqDrawSum`.

- `expr` **bắt buộc**: số hạng tổng quát theo n; ví dụ `expr={n^2}`
- `lo`: chỉ số bắt đầu; ví dụ `lo=1`
- `hi`: chỉ số kết thúc; ví dụ `hi=8`
- `target`: ngưỡng mà tổng cần đạt; ví dụ `target=100`

Kết quả: `total` tổng; `partials` các tổng riêng; `found-index` chỉ số đầu tiên mà tổng đạt target; 0 khi chưa đạt.

Ví dụ: Tổng bình phương, và khi nào vượt 100?

```latex
\SeqSolveSum{id=s, expr={n^2}, lo=1, hi=8, target=100}
$\sum_{n=1}^{8} n^2 = \SeqPrint{from=s.total}$; tổng đạt 100 từ $n=\SeqPrint{from=s.found-index}$.

\begin{center}\SeqDrawSum{id=s}\end{center}
```

### Finance: Toán tài chính (lãi đơn, lãi kép, gửi định kỳ, vay trả góp)

Lệnh: `\SeqSolveFinance`, `\SeqDrawFinance`.

- `kind` **bắt buộc**: lãi đơn (simple), lãi kép (compound), gửi định kỳ (annuity), vay trả góp (loan) (một trong `simple`, `compound`, `annuity`, `loan`); ví dụ `kind=compound`
- `principal`: Vốn gốc trong bài toán tài chính; ví dụ `principal=10000`
- `rate`: Lãi suất mỗi kỳ; ví dụ `rate=8/100`
- `periods`: Số kỳ tính lãi hoặc trả góp; ví dụ `periods=5`
- `payment`: Khoản đóng hoặc trả định kỳ; ví dụ `payment=500`

Kết quả: `future-value` số tiền cuối kỳ; với khoản vay là tổng tiền phải trả; `present-value` vốn gốc; `interest` tiền lãi; `payment` số tiền gửi hoặc trả mỗi kỳ; `schedule` số dư sau từng kỳ.

Ví dụ: Gửi 10 triệu, lãi kép 8% trong 5 năm

```latex
\SeqSolveFinance{id=f, kind=compound,
  principal=10000, rate=8/100, periods=5}
Số tiền sau 5 năm: $\SeqPrint{from=f.future-value, decimals=2}$ nghìn đồng.

\begin{center}\SeqDrawFinance{id=f}\end{center}
```
