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
- Kết quả giữ dạng đúng: phân số, căn, số pi. Muốn số thập phân thì ghi `decimals=2` và dùng dấu `\approx`.
- Khóa cần một đối tượng khác thì nhận tên đã khai (`id`) hoặc giá trị viết thẳng. Dùng lại từ hai lần trở lên thì khai trước rồi gọi tên.
- Trường đúng/sai: `$\ProbPrint{from=TÊN.trường}$` in ra "đúng" hoặc "sai". Muốn tự chọn chữ: `\TCIf{TÊN.trường}{chữ khi đúng}{chữ khi sai}`.
- Trường là từ tiếng Anh (`none`, `increasing`, `unique`...): `\ProbPrint{from=TÊN.trường}` in ra tiếng Việt (vô nghiệm, đồng biến, nghiệm duy nhất...). `\ProbVal{TÊN.trường}` cho từ gốc, dùng để so sánh.
- Trường là chữ thì lấy bằng `\ProbVal{TÊN.trường}`, đặt ngoài công thức.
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

Khai một trong các cách:

- `op=fact, n=5`: giai thừa
- `op=perm, n=5, k=3`: chỉnh hợp
- `op=comb, n=12, k=5`: tổ hợp
- `op=comb-rep, n=3, k=4`: tổ hợp lặp
- `op=multinomial, sizes={2, 2, 1}`: hoán vị lặp
- `op=derangement, n=5`: số cách xếp không phần tử nào đúng chỗ
- `op=stirling2, n=5, k=3`: số cách chia 5 phần tử thành 3 nhóm
- `op=catalan, n=5`: số Catalan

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

Khai một trong các cách:

- `expr={(2x - 3)^5}, find-power=3`: khai triển nhị thức, hệ số của x^3
- `expr={(x + 2/x)^4}, find-power=0`: số hạng không chứa x

Thêm vào lệnh vẽ:

- `view`: Kiểu hình hoặc bảng; mỗi đối tượng có danh sách riêng (một trong `coefficients`, `pascal`); ví dụ `view=pascal`
- `highlight`: Phần được làm nổi: tên các mặt của khối, điều kiện của biến cố, số mũ của hạng tử trong khai triển Newton, hoặc số hàng đầu và cuối của bảng trả góp; ví dụ `highlight=3`

Kết quả: `n` số mũ của nhị thức; `term-count` số hạng tử; `other` biến thứ hai, nếu có; `coeffs` các hệ số; `powers` số mũ của biến ở từng hạng tử; `powers2` số mũ của biến thứ hai; `found` có hạng tử với số mũ cần tìm hay không; `found-index` vị trí k của hạng tử tìm được; `found-coeff` hệ số của hạng tử tìm được; `max-coeff` hệ số lớn nhất; `max-coeff-index` vị trí k của hệ số lớn nhất; `max-coeff-power` số mũ đi cùng hệ số lớn nhất; `expansion` khai triển viết đầy đủ; `general-term` số hạng tổng quát; `steps` lời giải tìm hệ số, có khi dùng find-power.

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

Khai một trong các cách:

- `favorable={C(5,2)}, omega={C(10,2)}`: số kết quả thuận lợi và số kết quả có thể; nhận C(n,k), A(n,k), P(n), n!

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

Khai một trong các cách:

- `items={red: 4, blue: 3, green: 2}, draws=3, event={red = 2}`: lấy 3 viên cùng lúc, có đúng 2 viên đỏ
- `items={red: 3, blue: 5}, draws=2, replace=true, event={red >= 1}`: lấy lần lượt có hoàn lại
- `items={red: 3, blue: 2, green: 4}, draws=3, event=all-different`: ba viên khác màu; all-same là cùng màu

Tên màu trong items viết không dấu và không có khoảng trắng.

Kết quả: `n-a` số cách rút thuận lợi; `n-omega` tổng số cách rút; `prob` xác suất của biến cố; `complement-count` số cách rút của biến cố đối; `complement-prob` xác suất của biến cố đối.

Ví dụ: Lấy 3 viên bi, đúng 2 viên đỏ

```latex
\ProbSolveUrn{id = u, items = {red: 4, blue: 3, green: 2}, draws = 3, event = {red = 2}}
$P = \dfrac{\ProbPrint{from = u.n-a}}{\ProbPrint{from = u.n-omega}} = \ProbPrint{from = u.prob}$

\begin{center}\ProbDrawUrn{id = u}\end{center}
```

### SampleSpace: Không gian mẫu dạng bảng ô, ví dụ gieo hai xúc xắc

Lệnh: `\ProbSolveSampleSpace`, `\ProbDrawSampleSpace`.

Khai một trong các cách:

- `row-labels={1, 2, 3, 4, 5, 6}, col-labels={1, 2, 3, 4, 5, 6}, event={x + y >= 10}`: bảng hai lần thử; x là hàng, y là cột

Thêm vào lệnh vẽ:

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

Khai một trong các cách:

- `counts={A: 45, B: 38, C: 30, A&B: 14, A&C: 10, B&C: 8, A&B&C: 4}, universe=100`: đếm phần hợp của hai hoặc ba tập

Thêm vào lệnh vẽ:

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

Khai một trong các cách:

- `probabilities={A: 1/2, B: 1/3, A&B: 1/6}, query={A and not B}`: xác suất của một biến cố ghép bằng and, or, not
- `probabilities={A: 3/4, B: 2/3}, independent=true, query={A or B}`: hai biến cố độc lập
- `probabilities={B: 1/4, A/B: 1/2, A/not B: 1/3}, query=B, given=A`: A/B là xác suất của A khi có B; given là điều kiện

Thêm vào lệnh vẽ:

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

Khai một trong các cách:

- `branches={A: 0.6, B: 0.4}, children={A/X: 0.3, A/Y: 0.7, B/X: 0.5, B/Y: 0.5}`: sơ đồ cây hai tầng
- `branches={A: 0.6, B: 0.4}, children={A/X: 0.3, A/Y: 0.7, B/X: 0.5, B/Y: 0.5}, event=X`: xác suất toàn phần của X
- `branches={D: 0.01, H: 0.99}, children={D/T: 0.95, D/K: 0.05, H/T: 0.1, H/K: 0.9}, hypothesis=D, evidence=T`: Bayes: xác suất của D khi có T
- `reverse-of=b`: cây đảo của cây b

Thêm vào lệnh vẽ:

- `orientation`: Hướng mọc của cây, hoặc hướng của bảng (một trong `right`, `down`); ví dụ `orientation=right`
- `layout`: Kiểu nét nối trong cây, cách bố trí đỉnh của đồ thị (một trong `straight`, `orthogonal`, `curved`); ví dụ `layout=straight`
- `show-values`: Có ghi số lên hình hay không; ví dụ `show-values=true`
- `highlight`: Phần được làm nổi: tên các mặt của khối, điều kiện của biến cố, số mũ của hạng tử trong khai triển Newton, hoặc số hàng đầu và cuối của bảng trả góp; ví dụ `highlight={SAB, ABCD}`

Kết quả: `prob` xác suất cần tìm; `complement` 1 trừ xác suất cần tìm; `numerator` tử số trong công thức Bayes; `denominator` mẫu số: xác suất toàn phần của bằng chứng; `posterior` xác suất hậu nghiệm; `branch-names` tên các nhánh cấp một; `branch-probs` xác suất các nhánh cấp một; `child-parents` đường dẫn tới nhánh cha của từng nhánh con; `child-names` tên các nhánh con; `child-probs` xác suất có điều kiện ghi trên nhánh con; `node-probs` xác suất tới từng nút, theo thứ tự các tầng; `leaf-probs` xác suất tới từng lá; `joint-probs` xác suất các lá thuộc biến cố đang xét; `cond-probs` xác suất từng nhánh cấp một khi biết biến cố đang xét; `steps` lời giải bằng công thức đã thế số.

Ví dụ: Xét nghiệm dương tính thì khả năng mắc bệnh là bao nhiêu?

```latex
\ProbSolveTree{id = b, branches = {D: 0.01, H: 0.99}, children = {D/T: 0.95, D/K: 0.05, H/T: 0.1, H/K: 0.9}, hypothesis = D, evidence = T}
$P(D \mid T) = \ProbPrint{from = b.posterior} \approx \ProbPrint{from = b.posterior, decimals = 3}$

\begin{center}\ProbDrawTree{id = b}\end{center}
```

Ví dụ: Lời giải bằng công thức đã thế số

```latex
\ProbSolveTree{id = a, branches = {A: 0.6, B: auto}, children = {A/X: 0.2, A/Y: 0.8, B/X: 0.5, B/Y: 0.5}, event = {A and X}}
$\ProbPrint{from=a.steps}$
```

### Table: Bảng xác suất hai chiều

Lệnh: `\ProbSolveTable`, `\ProbDrawTable`.

Khai một trong các cách:

- `counts={10, 20; 30, 40}, row-labels={Nam, Nữ}, col-labels={Đạt, Trượt}`: bảng số đếm; dấu chấm phẩy hết một hàng
- `probabilities={0.2, 0.3; 0.1, 0.4}, row-labels={A, B}, col-labels={X, Y}`: bảng xác suất

`first` nhận: `row`, `col`.

Thêm vào lệnh vẽ:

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

Khai một trong các cách:

- `kind=binomial, n=10, p=3/10, query={X >= 5}`: nhị thức; at=3 cho P(X = 3)
- `kind=bernoulli, p=2/3`: Bernoulli
- `kind=geometric, p=1/2, max-k=5`: hình học; max-k là giá trị cuối được liệt kê
- `kind=poisson, lambda=2, max-k=6`: Poisson
- `kind=hypergeom, population=20, successes=5, draws=4`: siêu bội: 20 vật có 5 vật tốt, lấy 4
- `kind=uniform, lower=1, upper=6, query={X = 1 or X = 6}`: đều trên các số nguyên

Thêm vào lệnh vẽ:

- `show-values`: Có ghi số lên hình hay không; ví dụ `show-values=true`
- `highlight`: Phần được làm nổi: tên các mặt của khối, điều kiện của biến cố, số mũ của hạng tử trong khai triển Newton, hoặc số hàng đầu và cuối của bảng trả góp; ví dụ `highlight={SAB, ABCD}`

Kết quả: `support` các giá trị của biến; `pmf` xác suất tại từng giá trị; `cdf` xác suất tích lũy; `mass` tổng xác suất đã liệt kê; `tail` phần xác suất ngoài bảng; `mean` kỳ vọng; `variance` phương sai; `median` trung vị; `mode` giá trị có xác suất lớn nhất; `pmf-at` xác suất biến bằng at; `cdf-at` xác suất biến không vượt quá at; `sf-at` xác suất biến lớn hơn at; `query-prob` xác suất của điều kiện ở khóa query; `mean-square` kỳ vọng của bình phương; `sd` độ lệch chuẩn.

Ví dụ: Đoán mò 10 câu, đúng ít nhất 5 câu

```latex
\ProbSolveDistribution{id = d, kind = binomial, n = 10, p = 3/10, query = {X >= 5}}
$E(X)=\ProbPrint{from = d.mean}$, $V(X)=\ProbPrint{from = d.variance}$,
$P(X \ge 5) \approx \ProbPrint{from = d.query-prob, decimals = 4}$

\begin{center}\ProbDrawDistribution{id = d}\end{center}
```

### RV: Biến ngẫu nhiên rời rạc cho bằng bảng, hoặc dựng từ biến khác

Lệnh: `\ProbSolveRV`, `\ProbDrawRV`.

Khai một trong các cách:

- `probabilities={-3: 0.2, -1: 0.15, 2: 0.4, 6: auto}`: bảng phân bố; auto là phần còn thiếu
- `probabilities={0: 1/4, 1: 1/2, 2: 1/4}, query={X >= 1}`: xác suất của một điều kiện
- `cumulative={1: 1/4, 2: 3/4, 3: 1}`: cho hàm phân bố tích lũy
- `of=x, linear={2, -1}`: biến 2X - 1
- `of=x, copies=3`: tổng của 3 biến độc lập cùng phân bố với x
- `summands={x, y}`: tổng hai biến độc lập

Thêm vào lệnh vẽ:

- `show-values`: Có ghi số lên hình hay không; ví dụ `show-values=true`
- `highlight`: Phần được làm nổi: tên các mặt của khối, điều kiện của biến cố, số mũ của hạng tử trong khai triển Newton, hoặc số hàng đầu và cuối của bảng trả góp; ví dụ `highlight={SAB, ABCD}`

Kết quả: `n` số giá trị; `x` các giá trị; `p` xác suất từng giá trị; `cdf` xác suất tích lũy; `mean` kỳ vọng; `mean-square` kỳ vọng của bình phương; `variance` phương sai; `sd` độ lệch chuẩn; `median` trung vị; `modes` các giá trị có xác suất lớn nhất; `pmf-at` xác suất biến bằng at; `cdf-at` xác suất biến không vượt quá at; `sf-at` xác suất biến lớn hơn at; `query-prob` xác suất của điều kiện ở khóa query; `markov-bound` chặn trên của P(X ≥ markov-a) theo Markov; `chebyshev-bound` chặn trên của P(|X - E(X)| ≥ kσ) theo Chebyshev.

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
