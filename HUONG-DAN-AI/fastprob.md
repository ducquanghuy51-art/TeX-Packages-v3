# fastprob: Tổ hợp, xác suất và phân phối rời rạc

Tệp này đủ để dùng gói `fastprob`. Không cần đọc tệp nào khác trong kho.

**Người dùng:** đưa tệp này cho một AI kèm câu: *"Đọc tệp hướng dẫn này rồi viết mã LaTeX cho bài sau, chỉ trả về mã: …"*. Tự viết tay thì chép một mẫu bên dưới rồi sửa số.

**AI:** chỉ dùng lệnh, khóa và trường có trong tệp này, không tự đặt thêm. Đừng tự tính hay tự viết TikZ khi gói làm được: khai đề bài bằng `Solve`, in số bằng `Print`, vẽ bằng `Draw`. Trả về một tài liệu biên dịch được ngay. Việc gói không có thì nói thẳng là không có.

## 1. Khung tài liệu

```latex
\documentclass{article}
\usepackage{amsmath,fontspec}
\usepackage[draw]{fastprob}
\begin{document}
% mã của bài đặt ở đây
\end{document}
```

Biên dịch bằng `lualatex`. Tệp `.sty` lấy ở https://ducquanghuy51-art.github.io/TeX-Packages-v3/tai-ve/tex-compute.zip, giải nén cạnh tài liệu.

## 2. Ba bước

| Bước | Viết | Ghi nhớ |
| :-- | :-- | :-- |
| Giải | `\ProbSolve<Đối tượng>{id=TÊN, khóa=giá trị, ...}` | không in gì ra trang; `id` tự đặt, mỗi đối tượng một tên |
| In số | `$\ProbPrint{from=TÊN.trường}$` | thêm `decimals=2` để làm tròn |
| Vẽ | `\ProbDraw<Đối tượng>{id=TÊN}` | mỗi lệnh ra một hình |

- Giá trị có dấu phẩy, dấu `=` hoặc ngoặc vuông phải bọc ngoặc nhọn: `khóa={...}`.
- Kết quả có căn, số pi hay góc lẻ: luôn ghi `decimals` và dùng dấu `\approx`.
- Trường là chữ hoặc đúng/sai (`true`, `false`) thì lấy bằng `\ProbVal{TÊN.trường}`, đặt ngoài công thức.
- Đặt chung cho cả tài liệu: `\ProbSetup{decimals=2}`. Đổi màu hình: `\TCTheme{name=sgk-vietnam}`; in đen trắng: `\TCTheme{mode=bw}`.

## 3. Chọn đối tượng

- **Count**: Đếm: hoán vị, chỉnh hợp, tổ hợp (có và không lặp), hệ số đa thức, xáo trộn, Stirling, Catalan.
- **Newton**: Khai triển nhị thức: các hệ số, hệ số của một lũy thừa, hệ số lớn nhất.
- **Classical**: Xác suất cổ điển: số kết quả thuận lợi chia cho số phần tử không gian mẫu. Hai số có thể là biểu thức đếm như C(5,2).
- **Urn**: Rút bóng từ hộp: có hoặc không hoàn lại, có hoặc không kể thứ tự.
- **IncExc**: Nguyên lý bao hàm và loại trừ cho 2 hoặc 3 tập: phần hợp, phần ngoài, đúng một, ít nhất hai.
- **Events**: Hai hoặc ba biến cố với xác suất cho trước: hợp, giao, độc lập, xác suất có điều kiện.
- **Tree**: Sơ đồ cây hai tầng, công thức xác suất toàn phần và công thức Bayes.
- **Table**: Bảng chéo hai chiều: tổng hàng, tổng cột, kiểm tra độc lập.
- **Distribution**: Phân phối nhị thức, siêu bội, hình học, Poisson: bảng xác suất, kỳ vọng, phương sai, giá trị tại một điểm.
- **RV**: Biến ngẫu nhiên cho bằng bảng phân phối: kỳ vọng, phương sai, trung vị; tự điền xác suất còn thiếu.

## 4. Từng đối tượng

### Count: Phép đếm tổ hợp

Lệnh: `\ProbSolveCount`. Không có lệnh vẽ.

- `op` **bắt buộc**: Phép toán cần thực hiện (một trong `fact`, `perm`, `comb`, `comb-rep`, `multinomial`, `derangement`, `stirling2`, `catalan`); ví dụ `op=comb`
- `n`: Số phần tử hoặc số phép thử; ví dụ `n=12`
- `k`: Số phần tử được chọn; ví dụ `k=5`
- `parts`: Danh sách cỡ các nhóm trong hệ số đa thức; ví dụ `parts={2, 3}`

Kết quả: `value` kết quả đếm, đủ mọi chữ số.

Ví dụ: Chọn 5 học sinh từ 12 bạn

```latex
\ProbSolveCount{id=c, op=comb, n=12, k=5}
\ProbSolveCount{id=g, op=fact, n=30}
$C_{12}^5 = \ProbPrint{from=c.value}$

$30! = \ProbPrint{from=g.value}$
```

### Newton: Khai triển nhị thức Newton

Lệnh: `\ProbSolveNewton`, `\ProbDrawNewton`.

- `expr` **bắt buộc**: lũy thừa của một nhị thức, ví dụ (2*x-3)^5; ví dụ `expr={(2*x-3)^5}`
- `var`: biến dùng để xếp số mũ; ví dụ `var=x`
- `find-power`: Số mũ cần tìm hệ số trong khai triển Newton; ví dụ `find-power=3`
- `find-max-coeff`: Tìm hệ số lớn nhất trong khai triển Newton; ví dụ `find-max-coeff=false`
- `order`: xếp số mũ tăng hay giảm (một trong `asc`, `desc`); ví dụ `order=desc`

Kết quả: `n` số mũ của nhị thức; `term-count` số hạng tử; `other` biến thứ hai, nếu có; `coeffs` các hệ số; `powers` số mũ của biến ở từng hạng tử; `powers2` số mũ của biến thứ hai; `found` có hạng tử với số mũ cần tìm hay không; `found-index` vị trí k của hạng tử tìm được; `found-coeff` hệ số của hạng tử tìm được; `max-coeff` hệ số lớn nhất; `max-coeff-index` vị trí k của hệ số lớn nhất; `max-coeff-power` số mũ đi cùng hệ số lớn nhất.

Ví dụ: Hệ số của một lũy thừa trong khai triển

```latex
\ProbSolveNewton{id=n, expr={(2*x-3)^5}, find-power=3}
Hệ số của $x^3$ trong $(2x-3)^5$ là $\ProbPrint{from=n.found-coeff}$.

\begin{center}\ProbDrawNewton{id=n}\end{center}
```

### Classical: Xác suất cổ điển từ biểu thức đếm

Lệnh: `\ProbSolveClassical`, `\ProbDrawClassical`.

- `favorable` **bắt buộc**: Biểu thức đếm số kết quả thuận lợi; ví dụ `favorable={C(5,2)}`
- `omega` **bắt buộc**: Biểu thức đếm số phần tử không gian mẫu; ví dụ `omega={C(10,2)}`
- `complement`: Tính kèm biến cố đối; ví dụ `complement=true`

Kết quả: `n-a` số kết quả thuận lợi; `n-omega` số phần tử không gian mẫu; `prob` xác suất của biến cố; `complement-count` số kết quả của biến cố đối; `complement-prob` xác suất của biến cố đối.

Ví dụ: Rút 2 quả cùng đỏ

```latex
\ProbSolveClassical{id=p, favorable={C(5,2)},
  omega={C(10,2)}, complement=true}
$P(A) = \ProbPrint{from=p.prob}$,
$P(\overline A) = \ProbPrint{from=p.complement-prob}$.

\begin{center}\ProbDrawClassical{id=p}\end{center}
```

### Urn: Bài toán rút bóng từ hộp

Lệnh: `\ProbSolveUrn`, `\ProbDrawUrn`.

- `items` **bắt buộc**: Danh sách loại phần tử và số lượng (tên:số); ví dụ `items={red:4, blue:3, green:2}`
- `draw` **bắt buộc**: Số phần tử rút ra trong bài toán hộp bóng hoặc siêu bội; ví dụ `draw=3`
- `replace`: Rút có hoàn lại; ví dụ `replace=true`
- `ordered`: Rút có phân biệt thứ tự; ví dụ `ordered=true`
- `event` **bắt buộc**: Biểu thức mô tả biến cố cần tính xác suất; ví dụ `event={red=2}`

Kết quả: `n-a` số cách rút thuận lợi; `n-omega` tổng số cách rút; `prob` xác suất của biến cố; `complement-count` số cách rút của biến cố đối; `complement-prob` xác suất của biến cố đối.

Ví dụ: Rút 3 viên bi, đúng 2 viên đỏ

```latex
\ProbSolveUrn{id=u, items={red:4, blue:3, green:2},
  draw=3, event={red=2}}
$P = \dfrac{\ProbPrint{from=u.n-a}}{\ProbPrint{from=u.n-omega}}
   = \ProbPrint{from=u.prob}$

\begin{center}\ProbDrawUrn{id=u}\end{center}
```

### IncExc: Nguyên lý bao hàm - loại trừ

Lệnh: `\ProbSolveIncExc`, `\ProbDrawIncExc`.

- `sets` **bắt buộc**: Số lượng phần tử các tập hợp và phần giao (tên:số); ví dụ `sets={A:45, B:38, C:30, A&B:14, A&C:10, B&C:8, A&B&C:4}`
- `universe`: Kích thước không gian mẫu hữu hạn; ví dụ `universe=100`

Kết quả: `universe` tổng số phần tử; `union` số phần tử thuộc ít nhất một tập; `neither` số phần tử không thuộc tập nào; `prob-union` tỉ lệ của phần hợp; `prob-neither` tỉ lệ của phần ngoài; `at-least` số phần tử thuộc ít nhất 1, 2, 3 tập; `exactly` số phần tử thuộc đúng 1, 2, 3 tập; `exactly-zero` số phần tử không thuộc tập nào.

Ví dụ: Khảo sát 100 học sinh học ba môn

```latex
\ProbSolveIncExc{id=i, universe=100,
  sets={A:45, B:38, C:30,
        A&B:14, A&C:10, B&C:8, A&B&C:4}}
Có $\ProbPrint{from=i.union}$ bạn học ít nhất một môn,
$\ProbPrint{from=i.neither}$ bạn không học môn nào.

\begin{center}\ProbDrawIncExc{id=i}\end{center}
```

### Events: Hệ 2 hoặc 3 biến cố và truy vấn xác suất

Lệnh: `\ProbSolveEvents`, `\ProbDrawEvents`.

- `count`: Số lượng: biến cố (2 hoặc 3), hoặc số vạch, số cung của dấu; ví dụ `count=3`
- `names`: Tên các biến cố; ví dụ `names={A, B, C}`
- `event-probs` **bắt buộc**: Các xác suất cho trước dạng tên:giá-trị; ví dụ `event-probs={A:3/4, B:2/3}`
- `independent`: Giả thiết các biến cố độc lập; ví dụ `independent=true`
- `mutually-exclusive`: Giả thiết các biến cố xung khắc; ví dụ `mutually-exclusive=true`
- `query`: Biểu thức biến cố cần truy vấn; ví dụ `query={A or B}`
- `given`: Biến cố điều kiện; ví dụ `given=B`

Kết quả: `names` tên các biến cố; `regions` số miền rời nhau; `region-probs` xác suất từng miền rời nhau; `is-independent` các biến cố có độc lập không; `is-exclusive` các biến cố có xung khắc không; `p-union` xác suất có ít nhất một biến cố xảy ra; `p-neither` xác suất không biến cố nào xảy ra; `p-given` xác suất của điều kiện given; `query-prob` xác suất của biến cố ở khóa query; `query-regions` các miền tạo nên biến cố query (1: xảy ra, 0: không).

Ví dụ: Ít nhất một xạ thủ bắn trúng

```latex
\ProbSolveEvents{id=e, event-probs={A:3/4, B:2/3},
  independent=true, query={A or B}}
$P(A \cup B) = \ProbPrint{from=e.query-prob}$

\begin{center}\ProbDrawEvents{id=e}\end{center}
```

### Tree: Sơ đồ cây xác suất, xác suất toàn phần và Bayes

Lệnh: `\ProbSolveTree`, `\ProbDrawTree`.

- `branches` **bắt buộc**: Danh sách nhánh cấp một (tên/xác-suất); ví dụ `branches={D/0.01, H/0.99}`
- `children`: Danh sách nhánh cấp hai (cha/con/xác-suất); ví dụ `children={D/T/0.95, D/K/0.05, H/T/0.1, H/K/0.9}`
- `root-label`: Nhãn gốc của cây xác suất; ví dụ `root-label=S`
- `ask`: Loại câu hỏi trên cây xác suất (một trong `total`, `bayes`); ví dụ `ask=bayes`
- `event`: tên kết quả ở nhánh cấp hai cần tính, dùng với ask=total; ví dụ `event=W`
- `hypothesis`: Giả thiết cần tính xác suất hậu nghiệm Bayes; ví dụ `hypothesis=D`
- `evidence`: Bằng chứng quan sát được; ví dụ `evidence=T`

Kết quả: `prob` xác suất cần tìm; `complement` 1 trừ xác suất cần tìm; `numerator` tử số trong công thức Bayes; `denominator` mẫu số: xác suất toàn phần của bằng chứng; `posterior` xác suất hậu nghiệm; `branch-names` tên các nhánh cấp một; `branch-probs` xác suất các nhánh cấp một; `child-parents` nhánh cha của từng nhánh cấp hai; `child-names` tên các nhánh cấp hai; `child-probs` xác suất có điều kiện ở nhánh cấp hai.

Ví dụ: Xét nghiệm dương tính thì khả năng mắc bệnh là bao nhiêu?

```latex
\ProbSolveTree{id=b,
  branches={D/0.01, H/0.99},
  children={D/T/0.95, D/K/0.05,
            H/T/0.1,  H/K/0.9},
  ask=bayes, hypothesis=D, evidence=T}
$P(D \mid T) = \ProbPrint{from=b.posterior}
  \approx \ProbPrint{from=b.posterior, decimals=3}$

\begin{center}\ProbDrawTree{id=b}\end{center}
```

### Table: Bảng chéo số lượng hoặc xác suất

Lệnh: `\ProbSolveTable`. Không có lệnh vẽ.

- `counts`: Bảng số lượng theo hàng cách nhau bởi dấu chấm phẩy; ví dụ `counts={10, 20; 30, 40}`
- `probs`: Bảng xác suất theo hàng cách nhau bởi dấu chấm phẩy; ví dụ `probs={1/4, 1/4; 1/4, 1/4}`
- `rows`: Tên các hàng của bảng chéo; ví dụ `rows={R1, R2}`
- `cols`: Tên các cột của bảng chéo; ví dụ `cols={C1, C2}`
- `row-labels`: Nhãn hiển thị của các hàng; ví dụ `row-labels={Male, Female}`
- `col-labels`: Nhãn hiển thị của các cột; ví dụ `col-labels={Pass, Fail}`
- `first`: Chiều phân nhánh đầu tiên khi chuyển bảng thành cây (một trong `row`, `col`); ví dụ `first=row`

Kết quả: `nrows` số hàng; `ncols` số cột; `total` tổng của cả bảng; `independent` hai chiều có độc lập không; `row-sums` tổng từng hàng; `col-sums` tổng từng cột; `cells` các ô, đọc theo hàng; `branch-names` tên nhánh khi chuyển bảng thành cây; `branch-probs` xác suất nhánh khi chuyển bảng thành cây.

Ví dụ: Bảng chéo giới tính và kết quả thi

```latex
\ProbSolveTable{id=t, counts={10, 20; 30, 40}}
Tổng số: $\ProbPrint{from=t.total}$;
tổng theo hàng: $\ProbPrint{from=t.row-sums}$;
theo cột: $\ProbPrint{from=t.col-sums}$.
```

### Distribution: Phân phối xác suất rời rạc chuẩn

Lệnh: `\ProbSolveDistribution`, `\ProbDrawDistribution`.

- `kind` **bắt buộc**: Loại; mỗi đối tượng có danh sách riêng (một trong `binomial`, `hypergeom`, `geometric`, `poisson`); ví dụ `kind=binomial`
- `n`: số phép thử; ví dụ `n=10`
- `p`: Xác suất thành công trong mỗi phép thử; ví dụ `p=3/10`
- `pop`: Cỡ tổng thể trong phân phối siêu bội; ví dụ `pop=20`
- `success`: Số phần tử thành công trong tổng thể siêu bội; ví dụ `success=7`
- `draw`: số phần tử rút ra, dùng với kind=hypergeom; ví dụ `draw=5`
- `lambda`: Tham số trung bình của phân phối Poisson; ví dụ `lambda=3.2`
- `max-k`: Giá trị k lớn nhất khi lập bảng phân phối; ví dụ `max-k=10`
- `var`: Tên biến hoặc biến ngẫu nhiên; ví dụ `var=x`
- `at`: Chỗ đang xét: giá trị cần tính pmf, cdf, sf; đỉnh của tam giác; hoặc điểm đặt nhãn; ví dụ `at=4`

Kết quả: `support` các giá trị của biến; `pmf` xác suất tại từng giá trị; `cdf` xác suất tích lũy; `mass` tổng xác suất đã liệt kê; `tail` phần xác suất ngoài bảng; `mean` kỳ vọng; `variance` phương sai; `median` trung vị; `mode` giá trị có xác suất lớn nhất; `pmf-at` xác suất biến bằng at; `cdf-at` xác suất biến không vượt quá at; `sf-at` xác suất biến lớn hơn at.

Ví dụ: Số câu đúng khi đoán mò 10 câu

```latex
\ProbSolveDistribution{id=d, kind=binomial, n=10, p=3/10, at=4}
$E(X)=\ProbPrint{from=d.mean}$, $V(X)=\ProbPrint{from=d.variance}$,
$P(X=4) \approx \ProbPrint{from=d.pmf-at, decimals=4}$

\begin{center}\ProbDrawDistribution{id=d}\end{center}
```

### RV: Biến ngẫu nhiên rời rạc tổng quát

Lệnh: `\ProbSolveRV`, `\ProbDrawRV`.

- `dist` **bắt buộc**: Bảng phân phối xác suất rời rạc dạng x/p hoặc x/auto; ví dụ `dist={-3/0.2, -1/0.15, 2/0.4, 6/auto}`
- `var`: Tên biến hoặc biến ngẫu nhiên; ví dụ `var=X`
- `linear`: Hệ số biến đổi tuyến tính a, b cho aX+b; ví dụ `linear={2, 1}`
- `sum`: Số bản sao độc lập cùng phân phối cần cộng; ví dụ `sum=2`
- `markov-a`: Ngưỡng a trong bất đẳng thức Markov; ví dụ `markov-a=2`
- `chebyshev-k`: Hệ số k trong bất đẳng thức Chebyshev; ví dụ `chebyshev-k=2`

Kết quả: `n` số giá trị; `x` các giá trị; `p` xác suất từng giá trị; `cdf` xác suất tích lũy; `mean` kỳ vọng; `mean-square` kỳ vọng của bình phương; `variance` phương sai; `sd` độ lệch chuẩn; `median` trung vị; `modes` các giá trị có xác suất lớn nhất.

Ví dụ: Trò chơi có thưởng, kỳ vọng là bao nhiêu?

```latex
\ProbSolveRV{id=x, dist={-3/0.2, -1/0.15, 2/0.4, 6/auto}, var=X}
$E(X) = \ProbPrint{from=x.mean}$,
$V(X) = \ProbPrint{from=x.variance, decimals=2}$

\begin{center}\ProbDrawRV{id=x}\end{center}
```
