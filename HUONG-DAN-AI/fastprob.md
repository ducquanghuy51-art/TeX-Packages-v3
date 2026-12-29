# fastprob: Phép đếm, xác suất, cây, phân phối rời rạc và biến ngẫu nhiên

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

- **Count**: Đếm: hoán vị, chỉnh hợp, tổ hợp (có và không lặp), hoán vị lặp, xáo trộn, Stirling, Catalan.
- **Newton**: Khai triển nhị thức: các hệ số, số hạng tổng quát, hệ số của một lũy thừa, hệ số lớn nhất, tam giác Pascal.
- **Classical**: Xác suất cổ điển: số kết quả thuận lợi chia cho số phần tử không gian mẫu. Hai số có thể là biểu thức đếm như C(5,2).
- **Urn**: Lấy vật từ hộp: có hoặc không hoàn lại, có hoặc không kể thứ tự.
- **SampleSpace**: Không gian mẫu dạng bảng ô: gieo hai xúc xắc, tung hai đồng xu.
- **IncExc**: Nguyên lý bù trừ cho 2 đến 6 tập: phần hợp, phần ngoài, đúng một, ít nhất hai.
- **Events**: Một đến ba biến cố với xác suất cho trước: hợp, giao, độc lập, xác suất có điều kiện.
- **Tree**: Sơ đồ cây nhiều tầng, công thức xác suất toàn phần và công thức Bayes.
- **Table**: Bảng xác suất hai chiều: tổng hàng, tổng cột, kiểm tra độc lập; vẽ thành bảng hoặc thành cây.
- **Distribution**: Phân phối nhị thức, Bernoulli, siêu bội, hình học, Poisson, đều: bảng xác suất, kỳ vọng, phương sai, xác suất của một điều kiện.
- **RV**: Biến ngẫu nhiên cho bằng bảng phân phối, hoặc dựng từ biến đã đặt tên: aX + b, tổng các biến độc lập.

## 4. Từng đối tượng

### Count: Phép đếm tổ hợp

Lệnh: `\ProbSolveCount`. Không có lệnh vẽ.

- `n`: Số phần tử hoặc số phép thử; ví dụ `n=12`
- `k`: Số phần tử được chọn; ví dụ `k=5`
- `sizes`: Các cỡ: ba cạnh của hình hộp theo Ox, Oy, Oz; cỡ các nhóm khi đếm; ví dụ `sizes={3, 4, 5}`

Kết quả: `value` kết quả đếm, đủ mọi chữ số; `steps` công thức đã thế số.

Ví dụ: Chọn 5 học sinh từ 12 bạn

```latex
\ProbSolveCount{id = c, op = comb, n = 12, k = 5}
\ProbSolveCount{id = g, op = fact, n = 30}
$C_{12}^5 = \ProbPrint{from = c.value}$

$30! = \ProbPrint{from = g.value}$
```

### Newton: Khai triển nhị thức Newton

Lệnh: `\ProbSolveNewton`, `\ProbDrawNewton`.

- `expr`: lũy thừa của một nhị thức, ví dụ (2*x-3)^5; ví dụ `expr={(2*x-3)^5}`
- `var`: biến dùng để xếp số mũ; ví dụ `var=x`
- `find-power`: Số mũ cần tìm hệ số trong khai triển Newton; ví dụ `find-power=3`
- `find-max-coeff`: Tìm hệ số lớn nhất trong khai triển Newton; ví dụ `find-max-coeff=false`
- `descending`: Xếp các hạng tử theo số mũ giảm dần; ví dụ `descending=true`
- `view`: Kiểu hình hoặc bảng; mỗi đối tượng có danh sách riêng (một trong `coefficients`, `pascal`); ví dụ `view=pascal`
- `highlight`: Phần được làm nổi: tên các mặt của khối, điều kiện của biến cố, số mũ của hạng tử trong khai triển Newton, hoặc số hàng đầu và cuối của bảng trả góp; ví dụ `highlight=3`

Kết quả: `n`, `term-count`, `other`, `coeffs`, `powers`, `powers2`, `found`, `found-index`, `found-coeff`, `max-coeff`, `max-coeff-index`, `max-coeff-power`, `expansion`, `general-term`, `steps`.

Ví dụ: Hệ số của một lũy thừa trong khai triển

```latex
\ProbSolveNewton{id = n, expr = {(2*x-3)^5}, find-power = 3}
Hệ số của $x^3$ trong $(2x-3)^5$ là $\ProbPrint{from = n.found-coeff}$.

\begin{center}\ProbDrawNewton{id = n, highlight = 3}\end{center}
```

Ví dụ: Tam giác Pascal

```latex
\ProbSolveNewton{id = t, expr = {(x+1)^5}}
\begin{center}\ProbDrawNewton{id = t, view = pascal, highlight = 4}\end{center}
```

### Classical: Xác suất cổ điển từ biểu thức đếm

Lệnh: `\ProbSolveClassical`, `\ProbDrawClassical`.

- `favorable`: Biểu thức đếm số kết quả thuận lợi; ví dụ `favorable={C(5,2)}`
- `omega`: Biểu thức đếm số phần tử không gian mẫu; ví dụ `omega={C(10,2)}`
- `complement`: favorable đếm biến cố đối; ví dụ `complement=false`

Kết quả: `n-a` số kết quả thuận lợi; `n-omega` số phần tử không gian mẫu; `prob` xác suất của biến cố; `complement-count` số kết quả của biến cố đối; `complement-prob` xác suất của biến cố đối.

Ví dụ: Rút 2 quả cùng đỏ

```latex
\ProbSolveClassical{id = p, favorable = {C(5,2)}, omega = {C(10,2)}}
$P(A) = \ProbPrint{from = p.prob}$,
$P(\overline A) = \ProbPrint{from = p.complement-prob}$.

\begin{center}\ProbDrawClassical{id = p}\end{center}
```

### Urn: Lấy vật từ hộp

Lệnh: `\ProbSolveUrn`, `\ProbDrawUrn`.

- `items`: Danh sách loại phần tử và số lượng (tên:số); ví dụ `items={red: 4, blue: 3, green: 2}`
- `draws`: Số vật lấy ra từ hộp hoặc từ tổng thể; ví dụ `draws=3`
- `event`: Điều kiện mô tả biến cố cần tính; ví dụ `event={red = 2}`
- `replace`: Rút có hoàn lại; ví dụ `replace=true`
- `ordered`: Rút có phân biệt thứ tự; ví dụ `ordered=true`

Kết quả: `n-a` số cách rút thuận lợi; `n-omega` tổng số cách rút; `prob` xác suất của biến cố; `complement-count` số cách rút của biến cố đối; `complement-prob` xác suất của biến cố đối.

Ví dụ: Lấy 3 viên bi, đúng 2 viên đỏ

```latex
\ProbSolveUrn{id = u, items = {red: 4, blue: 3, green: 2}, draws = 3, event = {red = 2}}
$P = \dfrac{\ProbPrint{from = u.n-a}}{\ProbPrint{from = u.n-omega}} = \ProbPrint{from = u.prob}$

\begin{center}\ProbDrawUrn{id = u}\end{center}
```

### SampleSpace: Không gian mẫu dạng bảng ô, ví dụ gieo hai xúc xắc

Lệnh: `\ProbSolveSampleSpace`, `\ProbDrawSampleSpace`.

- `row-labels`: Nhãn hiển thị của các hàng; ví dụ `row-labels={1, 2, 3, 4, 5, 6}`
- `col-labels`: Nhãn hiển thị của các cột; ví dụ `col-labels={1, 2, 3, 4, 5, 6}`
- `event`: Điều kiện mô tả biến cố cần tính; ví dụ `event={x + y >= 10}`
- `view`: Kiểu hình hoặc bảng; mỗi đối tượng có danh sách riêng (một trong `pair`, `sum`, `dot`, `symbol`); ví dụ `view=sum`

Kết quả: `n-a` số ô thuộc biến cố; `n-omega` số ô của cả bảng; `prob` xác suất của biến cố; `elements` các kết quả thuộc biến cố; không ghi event thì là mọi kết quả.

Ví dụ: Gieo hai xúc xắc, tổng không nhỏ hơn 10

```latex
\ProbSolveSampleSpace{id = s, row-labels = {1, 2, 3, 4, 5, 6}, col-labels = {1, 2, 3, 4, 5, 6}, event = {x + y >= 10}}
Có $\ProbPrint{from = s.n-a}$ kết quả thuận lợi trên $\ProbPrint{from = s.n-omega}$, nên $P = \ProbPrint{from = s.prob}$.

\begin{center}\ProbDrawSampleSpace{id = s, view = sum}\end{center}
```

### IncExc: Nguyên lý bù trừ cho 2 đến 6 tập hợp

Lệnh: `\ProbSolveIncExc`, `\ProbDrawIncExc`.

- `counts`: Các số lượng: tên tập hợp: số phần tử, hoặc bảng các hàng cách nhau bởi dấu chấm phẩy; ví dụ `counts={A: 45, B: 38, C: 30, A&B: 14, A&C: 10, B&C: 8, A&B&C: 4}`
- `universe`: Số phần tử của cả tập nền; ví dụ `universe=100`
- `highlight`: Phần được làm nổi: tên các mặt của khối, điều kiện của biến cố, số mũ của hạng tử trong khai triển Newton, hoặc số hàng đầu và cuối của bảng trả góp; ví dụ `highlight={A or B}`

Kết quả: `universe` tổng số phần tử; `union` số phần tử thuộc ít nhất một tập; `neither` số phần tử không thuộc tập nào; `prob-union` tỉ lệ của phần hợp; `prob-neither` tỉ lệ của phần ngoài; `at-least` số phần tử thuộc ít nhất 1, 2, 3… tập; `exactly` số phần tử thuộc đúng 1, 2, 3… tập; `exactly-zero` số phần tử không thuộc tập nào.

Ví dụ: Khảo sát 100 học sinh học ba môn

```latex
\ProbSolveIncExc{id = i, universe = 100, counts = {A: 45, B: 38, C: 30, A&B: 14, A&C: 10, B&C: 8, A&B&C: 4}}
Có $\ProbPrint{from = i.union}$ bạn học ít nhất một môn,
$\ProbPrint{from = i.neither}$ bạn không học môn nào.

\begin{center}\ProbDrawIncExc{id = i}\end{center}
```

### Events: Xác suất của 1 đến 3 biến cố

Lệnh: `\ProbSolveEvents`, `\ProbDrawEvents`.

- `probabilities`: Các xác suất đã cho: tên hoặc giá trị kèm xác suất, hoặc bảng các hàng cách nhau bởi dấu chấm phẩy; ví dụ `probabilities={A: 3/4, B: 2/3}`
- `names`: Tên các biến cố; ví dụ `names={A, B}`
- `independent`: Giả thiết các biến cố độc lập; ví dụ `independent=true`
- `exclusive`: Giả thiết các biến cố đôi một xung khắc; ví dụ `exclusive=true`
- `query`: Điều kiện mô tả biến cố cần hỏi; ví dụ `query={A and not B}`
- `given`: Điều đã biết: biến cố điều kiện, hoặc hai hệ thức của cấp số; ví dụ `given=B`
- `highlight`: Phần được làm nổi: tên các mặt của khối, điều kiện của biến cố, số mũ của hạng tử trong khai triển Newton, hoặc số hàng đầu và cuối của bảng trả góp; ví dụ `highlight={SAB, ABCD}`

Kết quả: `names` tên các biến cố; `regions` số miền rời nhau; `region-probs` xác suất từng miền rời nhau; `is-independent` các biến cố có độc lập không; `is-exclusive` các biến cố có xung khắc không; `p-union` xác suất có ít nhất một biến cố xảy ra; `p-neither` xác suất không biến cố nào xảy ra; `p-given` xác suất của điều kiện given; `query-prob` xác suất của biến cố ở khóa query; `query-regions` các miền tạo nên biến cố query (1: xảy ra, 0: không); `p-only` xác suất chỉ riêng từng biến cố xảy ra.

Ví dụ: Chỉ xạ thủ thứ nhất bắn trúng

```latex
\ProbSolveEvents{id = e, probabilities = {A: 3/4, B: 2/3}, independent = true, query = {A and not B}}
$P(A \cap \overline B) = \ProbPrint{from = e.query-prob}$

\begin{center}\ProbDrawEvents{id = e}\end{center}
```

### Tree: Sơ đồ cây xác suất nhiều tầng, xác suất toàn phần và Bayes

Lệnh: `\ProbSolveTree`, `\ProbDrawTree`.

- `branches`: Các nhánh tầng một, mỗi mục là tên: xác suất; auto là phần còn lại; ví dụ `branches={D: 0.01, H: 0.99}`
- `children`: Các nhánh tầng sau, mỗi mục là đường đi: xác suất; ví dụ `children={D/T: 0.95, D/K: 0.05, H/T: 0.1, H/K: 0.9}`
- `root-label`: Nhãn gốc của cây xác suất; ví dụ `root-label=S`
- `event`: Điều kiện mô tả biến cố cần tính; ví dụ `event=U`
- `hypothesis`: Giả thiết cần tính xác suất hậu nghiệm Bayes; ví dụ `hypothesis=D`
- `evidence`: Bằng chứng quan sát được; ví dụ `evidence=T`
- `reverse-of`: Cây hai tầng cần đảo thứ tự hai tầng; ví dụ `reverse-of=T`
- `orientation`: Hướng mọc của cây, hoặc hướng của bảng (một trong `right`, `down`); ví dụ `orientation=right`
- `layout`: Kiểu nét nối trong cây, cách bố trí đỉnh của đồ thị (một trong `straight`, `orthogonal`, `curved`); ví dụ `layout=straight`
- `show-values`: Có ghi số lên hình hay không; ví dụ `show-values=true`
- `highlight`: Phần được làm nổi: tên các mặt của khối, điều kiện của biến cố, số mũ của hạng tử trong khai triển Newton, hoặc số hàng đầu và cuối của bảng trả góp; ví dụ `highlight={SAB, ABCD}`

Kết quả: `prob`, `complement`, `numerator`, `denominator`, `posterior`, `branch-names`, `branch-probs`, `child-parents`, `child-names`, `child-probs`, `node-probs`, `leaf-probs`, `joint-probs`, `cond-probs`, `steps`.

Ví dụ: Xét nghiệm dương tính thì khả năng mắc bệnh là bao nhiêu?

```latex
\ProbSolveTree{id = b, branches = {D: 0.01, H: 0.99}, children = {D/T: 0.95, D/K: 0.05, H/T: 0.1, H/K: 0.9}, hypothesis = D, evidence = T}
$P(D \mid T) = \ProbPrint{from = b.posterior} \approx \ProbPrint{from = b.posterior, decimals = 3}$

\begin{center}\ProbDrawTree{id = b}\end{center}
```

### Table: Bảng xác suất hai chiều

Lệnh: `\ProbSolveTable`, `\ProbDrawTable`.

- `counts`: Các số lượng: tên tập hợp: số phần tử, hoặc bảng các hàng cách nhau bởi dấu chấm phẩy; ví dụ `counts={10, 20; 30, 40}`
- `row-labels`: Nhãn hiển thị của các hàng; ví dụ `row-labels={Nam, Nữ}`
- `col-labels`: Nhãn hiển thị của các cột; ví dụ `col-labels={Đạt, Trượt}`
- `first`: Chiều phân nhánh đầu tiên khi chuyển bảng thành cây (một trong `row`, `col`); ví dụ `first=row`
- `probabilities`: Các xác suất đã cho: tên hoặc giá trị kèm xác suất, hoặc bảng các hàng cách nhau bởi dấu chấm phẩy; ví dụ `probabilities={0.1, 0.2; 0.3, 0.4}`
- `show-values`: Có ghi số lên hình hay không; ví dụ `show-values=true`

Kết quả: `nrows` số hàng; `ncols` số cột; `total` tổng của cả bảng; `independent` hai chiều có độc lập không; `row-sums` tổng từng hàng; `col-sums` tổng từng cột; `cells` các ô, đọc theo hàng; `branch-names` tên nhánh khi chuyển bảng thành cây; `branch-probs` xác suất nhánh khi chuyển bảng thành cây; `joint-probs` các ô chia cho tổng, đọc theo hàng; `cond-probs` xác suất có điều kiện theo chiều ghi ở first.

Ví dụ: Bảng chéo giới tính và kết quả thi

```latex
\ProbSolveTable{id = t, counts = {10, 20; 30, 40}, row-labels = {Nam, Nữ}, col-labels = {Đạt, Trượt}}
Tổng số: $\ProbPrint{from = t.total}$;
tổng theo hàng: $\ProbPrint{from = t.row-sums}$;
theo cột: $\ProbPrint{from = t.col-sums}$.

\begin{center}\ProbDrawTable{id = t}\end{center}
```

### Distribution: Phân phối rời rạc có tên

Lệnh: `\ProbSolveDistribution`, `\ProbDrawDistribution`.

- `n`: số phép thử; ví dụ `n=10`
- `p`: Xác suất thành công trong mỗi phép thử; ví dụ `p=3/10`
- `at`: Chỗ đang xét: giá trị của biến; đỉnh của tam giác; hoặc điểm đặt nhãn; ví dụ `at=3`
- `max-k`: Giá trị k lớn nhất khi lập bảng phân phối; ví dụ `max-k=10`
- `var`: Tên biến hoặc biến ngẫu nhiên; ví dụ `var=x`
- `query`: Điều kiện mô tả biến cố cần hỏi; ví dụ `query={X >= 5}`
- `lambda`: Tham số của phân phối Poisson; ví dụ `lambda=3.2`
- `population`: Số phần tử của tổng thể; ví dụ `population=20`
- `successes`: Số phần tử loại cần đếm trong tổng thể; ví dụ `successes=7`
- `draws`: Số vật lấy ra từ hộp hoặc từ tổng thể; ví dụ `draws=5`
- `lower`: Cận dưới; ví dụ `lower=1`
- `upper`: Cận trên; ví dụ `upper=4`
- `show-values`: Có ghi số lên hình hay không; ví dụ `show-values=true`
- `highlight`: Phần được làm nổi: tên các mặt của khối, điều kiện của biến cố, số mũ của hạng tử trong khai triển Newton, hoặc số hàng đầu và cuối của bảng trả góp; ví dụ `highlight={SAB, ABCD}`

Kết quả: `support`, `pmf`, `cdf`, `mass`, `tail`, `mean`, `variance`, `median`, `mode`, `pmf-at`, `cdf-at`, `sf-at`, `query-prob`, `mean-square`, `sd`.

Ví dụ: Đoán mò 10 câu, đúng ít nhất 5 câu

```latex
\ProbSolveDistribution{id = d, kind = binomial, n = 10, p = 3/10, query = {X >= 5}}
$E(X)=\ProbPrint{from = d.mean}$, $V(X)=\ProbPrint{from = d.variance}$,
$P(X \ge 5) \approx \ProbPrint{from = d.query-prob, decimals = 4}$

\begin{center}\ProbDrawDistribution{id = d}\end{center}
```

### RV: Biến ngẫu nhiên rời rạc cho bằng bảng, hoặc dựng từ biến khác

Lệnh: `\ProbSolveRV`, `\ProbDrawRV`.

- `probabilities`: Các xác suất đã cho: tên hoặc giá trị kèm xác suất, hoặc bảng các hàng cách nhau bởi dấu chấm phẩy; ví dụ `probabilities={-3: 0.2, -1: 0.15, 2: 0.4, 6: auto}`
- `var`: Tên biến hoặc biến ngẫu nhiên; ví dụ `var=X`
- `at`: Chỗ đang xét: giá trị của biến; đỉnh của tam giác; hoặc điểm đặt nhãn; ví dụ `at=3`
- `query`: Điều kiện mô tả biến cố cần hỏi; ví dụ `query=A|B`
- `markov-a`: Ngưỡng a trong bất đẳng thức Markov; ví dụ `markov-a=2`
- `chebyshev-k`: Hệ số k trong bất đẳng thức Chebyshev; ví dụ `chebyshev-k=2`
- `cumulative`: Bảng tích lũy, mỗi mục là giá trị: tần số hoặc xác suất tích lũy; ví dụ `cumulative={1: 3, 2: 7}`
- `of`: Tên biến ngẫu nhiên hoặc phân phối dùng để dựng biến mới; ví dụ `of=X`
- `linear`: Biến đổi aX + b, viết 2X + 1 hoặc hai số 2, 1; ví dụ `linear={2X + 1}`
- `copies`: Số bản sao độc lập được cộng lại; ví dụ `copies=2`
- `summands`: Tên các biến ngẫu nhiên độc lập được cộng lại; ví dụ `summands={X, Y}`
- `show-values`: Có ghi số lên hình hay không; ví dụ `show-values=true`
- `highlight`: Phần được làm nổi: tên các mặt của khối, điều kiện của biến cố, số mũ của hạng tử trong khai triển Newton, hoặc số hàng đầu và cuối của bảng trả góp; ví dụ `highlight={SAB, ABCD}`

Kết quả: `n`, `x`, `p`, `cdf`, `mean`, `mean-square`, `variance`, `sd`, `median`, `modes`, `pmf-at`, `cdf-at`, `sf-at`, `query-prob`, `markov-bound`, `chebyshev-bound`.

Ví dụ: Trò chơi có thưởng, kỳ vọng là bao nhiêu?

```latex
\ProbSolveRV{id = x, probabilities = {-3: 0.2, -1: 0.15, 2: 0.4, 6: auto}}
$E(X) = \ProbPrint{from = x.mean}$,
$V(X) = \ProbPrint{from = x.variance, decimals = 2}$

\begin{center}\ProbDrawRV{id = x}\end{center}
```

Ví dụ: Tổng số chấm của hai xúc xắc

```latex
\ProbSolveRV{id = g, probabilities = {1: 1/6, 2: 1/6, 3: 1/6, 4: 1/6, 5: 1/6, 6: 1/6}}
\ProbSolveRV{id = s, of = g, copies = 2, query = {X >= 10}}
$P(X \ge 10) = \ProbPrint{from = s.query-prob}$

\begin{center}\ProbDrawRV{id = s}\end{center}
```
