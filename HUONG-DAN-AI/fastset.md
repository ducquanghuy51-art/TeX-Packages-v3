# fastset: Tập hợp hữu hạn, tập con của R, quan hệ, biểu đồ Ven, mệnh đề logic và bìa Karnaugh

Tệp này đủ để dùng gói `fastset`. Không cần đọc tệp nào khác trong kho.

**Người dùng:** đưa tệp này cho một AI kèm câu: *"Đọc tệp hướng dẫn này rồi viết mã LaTeX cho bài sau, chỉ trả về mã: …"*. Tự viết tay thì chép một mẫu bên dưới rồi sửa số.

**AI:** chỉ dùng lệnh, khóa và trường có trong tệp này, không tự đặt thêm. Đừng tự tính hay tự viết TikZ khi gói làm được: khai đề bài bằng `Solve`, in số bằng `Print`, vẽ bằng `Draw`. Trả về một tài liệu biên dịch được ngay. Việc gói không có thì nói thẳng là không có.

## 1. Khung tài liệu

```latex
\documentclass{article}
\usepackage{amsmath,fontspec}
\usepackage[draw]{fastset}
\begin{document}
% mã của bài đặt ở đây
\end{document}
```

Biên dịch bằng `lualatex`. Tệp `.sty` lấy ở https://ducquanghuy51-art.github.io/TeX-Packages-v3/tai-ve/tex-compute.zip, giải nén cạnh tài liệu.

## 2. Ba bước

| Bước | Viết | Ghi nhớ |
| :-- | :-- | :-- |
| Giải | `\SetSolve<Đối tượng>{id=TÊN, khóa=giá trị, ...}` | không in gì ra trang; `id` tự đặt, mỗi đối tượng một tên |
| In số | `$\SetPrint{from=TÊN.trường}$` | thêm `decimals=2` để làm tròn |
| Vẽ | `\SetDraw<Đối tượng>{id=TÊN}` | mỗi lệnh ra một hình |

- Giá trị có dấu phẩy, dấu `=` hoặc ngoặc vuông phải bọc ngoặc nhọn: `khóa={...}`.
- Kết quả giữ dạng đúng: phân số, căn, số pi. Muốn số thập phân thì ghi `decimals=2` và dùng dấu `\approx`.
- Khóa cần một đối tượng khác thì nhận tên đã khai (`id`) hoặc giá trị viết thẳng. Dùng lại từ hai lần trở lên thì khai trước rồi gọi tên.
- Trường đúng/sai: `$\SetPrint{from=TÊN.trường}$` in ra "đúng" hoặc "sai". Muốn tự chọn chữ: `\TCIf{TÊN.trường}{chữ khi đúng}{chữ khi sai}`.
- Trường là từ tiếng Anh (`none`, `increasing`, `unique`...): `\SetPrint{from=TÊN.trường}` in ra tiếng Việt (vô nghiệm, đồng biến, nghiệm duy nhất...). `\SetVal{TÊN.trường}` cho từ gốc, dùng để so sánh.
- Trường là chữ thì lấy bằng `\SetVal{TÊN.trường}`, đặt ngoài công thức.
- Đặt chung cho cả tài liệu: `\SetSetup{decimals=2}`. Đổi màu hình: `\TCTheme{name=sgk-vietnam}`; in đen trắng: `\TCTheme{mode=bw}`.

## 3. Chọn đối tượng

- **Finite**: Tập hữu hạn: viết phần tử, cho bằng quy tắc, hợp, giao, hiệu, phần bù, tích Descartes, các tập con.
- **Relation**: So sánh hai tập; quan hệ trên một tập: phản xạ, đối xứng, bắc cầu, tương đương, thứ tự.
- **RealSet**: Khoảng, đoạn, nửa khoảng, tia; hợp, giao, hiệu, phần bù; nghiệm của bất phương trình; hình trên trục số.
- **Condition**: Tìm tham số để hai tập có quan hệ cho trước.
- **Venn**: Biểu đồ Ven 2 hoặc 3 tập: số phần tử từng vùng, từ số liệu hoặc từ chính các tập.
- **Hierarchy**: Sơ đồ bao hàm N, Z, Q, R và chỗ đứng của từng số.
- **Logic**: Mệnh đề logic: bảng chân trị, phủ định, tương đương, suy luận, lượng từ, điều kiện cần và đủ.
- **Karnaugh**: Rút gọn hàm Boole 2 đến 4 biến bằng bìa Karnaugh, khoanh nhóm trên hình.

## 4. Từng đối tượng

### Finite: Tập hữu hạn: viết phần tử, cho bằng quy tắc, phép toán, các tập con

Lệnh: `\SetSolveFinite`, `\SetDrawFinite`.

Khai một trong các cách:

- `elements={3, 1, 2, 3}, sort=ascending`: liệt kê phần tử; {2..6} là các số nguyên từ 2 đến 6
- `rule={x^2 < 10}, domain={-5..5}`: các phần tử của domain thỏa điều kiện; nhận cả {3 | n} (chia hết)
- `rule=2n + 1, domain={0..4}`: các giá trị của biểu thức
- `op=union, sets={A, B}`: phép toán trên tập đã khai: union, inter, diff, symdiff, cartesian
- `op=comp, sets={{1, 2, 3}}, universe={{1..6}}`: phần bù; tập viết thẳng thì mỗi tập một cặp ngoặc nhọn
- `op=cartesian, sets={{1..4}, {1..4}}, where={a + b = 5}`: tích Descartes có điều kiện trên cặp (a, b)
- `expr={({1, 2} U {3}) \ {1}}`: biểu thức: U hợp, & giao, \ hiệu, ' phần bù (cần universe)
- `powerset-of={{a, b, c}}`: mọi tập con; thêm sizes=2 là chỉ tập 2 phần tử
- `powerset-of={{1..5}}, contains={{1}}, avoids={{2}}`: tập con chứa 1, không chứa 2
- `lower-set={{1, 2}}, upper-set={{1..4}}, open-ends=lower`: các tập X nằm giữa hai tập; open-ends: bên nào là con thực sự

`op` nhận: `union`, `inter`, `diff`, `symdiff`, `cartesian`, `comp`.

`open-ends` nhận: `none`, `lower`, `upper`, `both`.

`sort` nhận: `none`, `ascending`, `descending`.

Thêm vào lệnh vẽ:

- `view`: Kiểu hình hoặc bảng; mỗi đối tượng có danh sách riêng (một trong `list`, `hasse`, `grid`); ví dụ `view=variation-table`
- `labels`: Nhãn các điểm: true, false, hoặc danh sách chữ; ví dụ `labels=true`
- `fill`: Có tô phần trong hay không; ví dụ `fill=true`

Kết quả: `elements` các phần tử của kết quả; empty là tập rỗng; `size` số phần tử; `subsets` các tập con; `power-count` số tập con; `is-empty` kết quả có rỗng không; `sum` tổng các phần tử, khi đều là số; `min` phần tử nhỏ nhất; `max` phần tử lớn nhất; `groups` số tập con theo từng cỡ; `steps` từng bước tính.

Ví dụ: Hợp của hai tập hợp

```latex
\SetSolveFinite{id=A, elements={1, 2, 3, 4}}
\SetSolveFinite{id=B, elements={3, 4, 5, 6}}
\SetSolveFinite{id=h, op=union, sets={A, B}}
$A \cup B = \{\SetPrint{from=h.elements}\}$, có $\SetPrint{from=h.size}$ phần tử.

\begin{center}\SetDrawFinite{id=h}\end{center}
```

Ví dụ: Tập cho bằng tính chất đặc trưng

```latex
\SetSolveFinite{id=q, rule={x^2 < 10}, domain={-5..5}}
$\{x \in \mathbb{Z} \mid x^2 < 10\} = \{\SetPrint{from=q.elements}\}$.
```

Ví dụ: Phần bù trong không gian mẫu

```latex
\SetSolveFinite{id=c, op=comp, sets={{1, 2, 3}}, universe={{1..6}}}
\begin{center}\SetDrawFinite{id=c}\end{center}
```

Ví dụ: Tích Descartes

```latex
\SetSolveFinite{id=t, op=cartesian, sets={{1, 2, 3}, {a, b}}}
Có $\SetPrint{from=t.size}$ cặp.

\begin{center}\SetDrawFinite{id=t}\end{center}
```

Ví dụ: Mọi tập con của một tập

```latex
\SetSolveFinite{id=p, powerset-of={{a, b, c}}}
Có $\SetPrint{from=p.size}$ tập con.

\begin{center}\SetDrawFinite{id=p}\end{center}
```

Ví dụ: Các tập X nằm giữa hai tập

```latex
\SetSolveFinite{id=x, lower-set={{1, 2}}, upper-set={{1..4}}, open-ends=lower}
Có $\SetPrint{from=x.size}$ tập: $\SetPrint{from=x.subsets}$.
```

### Relation: Quan hệ giữa hai tập, hoặc quan hệ trên một tập

Lệnh: `\SetSolveRelation`, `\SetDrawRelation`.

Khai một trong các cách:

- `sets={A, B}`: so sánh hai tập: is-subset, is-disjoint; nhận cả hai khoảng
- `sets={{1, 2, 3, 4, 6, 12}}, rule={a | b}`: quan hệ hai ngôi trên một tập: phản xạ, đối xứng, bắc cầu, thứ tự
- `sets={{1..4}, {2, 3}}, rule={a >= b}`: quan hệ giữa hai tập
- `pairs={(1, 1), (2, 2), (1, 2), (2, 1)}, base-set={{1, 2}}`: quan hệ cho bằng các cặp

Thêm vào lệnh vẽ:

- `labels`: Nhãn các điểm: true, false, hoặc danh sách chữ; ví dụ `labels=true`

Kết quả: `is-equal` hai tập có bằng nhau không; `is-subset` tập thứ nhất có là tập con của tập thứ hai không; `is-superset` tập thứ nhất có chứa tập thứ hai không; `is-disjoint` hai tập có rời nhau không; `is-reflexive` có phản xạ không; `is-symmetric` có đối xứng không; `is-transitive` có bắc cầu không; `is-proper-subset` có là tập con thực sự không; `is-antisymmetric` có phản đối xứng không; `is-equivalence` có là quan hệ tương đương không; `is-partial-order` có là quan hệ thứ tự không; `pairs` các cặp của quan hệ; `size` số cặp; `steps` giao và hiệu của hai tập, hoặc cặp làm hỏng từng tính chất.

Ví dụ: Hai khoảng, tập nào chứa tập nào

```latex
\SetSolveRealSet{id=A, expr={[0, 2]}}
\SetSolveRealSet{id=B, expr={(-1, 3)}}
\SetSolveRelation{id=r, sets={A, B}}
$A$ là tập con của $B$: \SetPrint{from=r.is-subset}.

\begin{center}\SetDrawRelation{id=r}\end{center}
```

Ví dụ: Quan hệ chia hết

```latex
\SetSolveRelation{id=d, sets={{1, 2, 3, 4, 6, 12}}, rule={a | b}}
Là quan hệ thứ tự: \SetPrint{from=d.is-partial-order}.

\begin{center}\SetDrawRelation{id=d}\end{center}
```

Ví dụ: Từng tính chất và phản ví dụ

```latex
\SetSolveRelation{id=q, pairs={(1, 1), (2, 2), (3, 3), (1, 2), (2, 1)}, base-set={{1, 2, 3}}}
\SetPrint{from=q.steps}
```

### RealSet: Tập con của tập số thực: khoảng, hợp, giao, tập nghiệm

Lệnh: `\SetSolveRealSet`, `\SetDrawRealSet`.

Khai một trong các cách:

- `expr={(-2, 5]}, at=3`: khoảng, đoạn; at kiểm một số có thuộc tập không; vô cực viết -inf, +inf
- `expr={[0, 5] \ (2, 3)}`: biểu thức với U, &, \, '; R là tập số thực
- `ineq={x^2 - 5x + 6 <= 0}`: tập nghiệm của bất phương trình; nối bằng and, or
- `ineq={x^2 >= 4}, domain={[-3, 5)}`: tập nghiệm trong một miền
- `op=inter, sets={I, J}`: union, inter, diff trên các tập đã khai; comp với một tập là phần bù trong R

`op` nhận: `union`, `inter`, `diff`, `comp`.

Thêm vào lệnh vẽ:

- `with`: Đối tượng, số liệu hoặc nhãn dùng cùng phép toán op; ví dụ `with={B, C}`
- `outside`: Cách đánh dấu phần ngoài miền nghiệm (một trong `none`, `hatch`); ví dụ `outside=hatch`
- `labels`: Nhãn các điểm: true, false, hoặc danh sách chữ; ví dụ `labels=true`
- `window`: Khung cửa sổ vẽ {xmin, xmax, ymin, ymax}; ví dụ `window={-5, 5, -5, 5}`

Kết quả: `normalized` tập đã viết gọn; `intervals` từng khoảng rời nhau; `kind` loại: closed, open, half-open, ray, line, singleton, finite, union, empty; `lower` đầu mút trái; `upper` đầu mút phải; `length` tổng độ dài; `is-empty` tập có rỗng không; `is-bounded` tập có bị chặn không; `contains` từng số ở at có thuộc tập không; `integers` các số nguyên trong tập; `integer-count` số các số nguyên; `integer-sum` tổng các số nguyên; `min-integer` số nguyên nhỏ nhất; `max-integer` số nguyên lớn nhất; `interval-count` số khoảng rời nhau; `is-all-reals` có là cả tập số thực không; `steps` từng bước tính.

Ví dụ: Nửa khoảng trên trục số

```latex
\SetSolveRealSet{id=r, expr={(-2, 5]}, at=3}
Số 3 \TCIf{r.contains}{thuộc}{không thuộc} tập này.

\begin{center}\SetDrawRealSet{id=r}\end{center}
```

Ví dụ: Giao của hai khoảng

```latex
\SetSolveRealSet{id=A, expr={[0, 3]}}
\SetSolveRealSet{id=B, expr={(1, 5]}}
\SetSolveRealSet{id=C, op=inter, sets={A, B}}
$A \cap B = \SetPrint{from=C.normalized}$.

\begin{center}\SetDrawRealSet{id=C}\end{center}
```

Ví dụ: Nhiều tập trên cùng một trục

```latex
\SetSolveRealSet{id=A, expr={[0, 3]}}
\SetSolveRealSet{id=B, expr={(1, 5]}}
\SetSolveRealSet{id=C, op=union, sets={A, B}}
\begin{center}\SetDrawRealSet{id=A, with={B, C}}\end{center}
```

Ví dụ: Tập nghiệm của bất phương trình

```latex
\SetSolveRealSet{id=n, ineq={x^2 - 5x + 4 >= 0}}
Tập nghiệm: $\SetPrint{from=n.normalized}$.

\begin{center}\SetDrawRealSet{id=n, outside=hatch}\end{center}
```

Ví dụ: Tập nghiệm là loại tập nào

```latex
\SetSolveRealSet{id=a, expr={[0, 2) U (1, 5]}}
\SetSolveRealSet{id=b, expr={(3, 1)}}
$\SetPrint{from=a.normalized}$ là \SetPrint{from=a.kind}; $(3; 1)$ là \SetPrint{from=b.kind}: $\SetPrint{from=b.normalized}$.
```

### Condition: Điều kiện của tham số để các tập có quan hệ cho trước

Lệnh: `\SetSolveCondition`. Không có lệnh vẽ.

Khai một trong các cách:

- `kind=subset, sets={[m-1, m+3], [0, 10]}, param=m`: tìm m để tập thứ nhất là con của tập thứ hai
- `kind=disjoint, sets={[m-1, m+3], [0, 5]}, param=m`: để giao rỗng
- `kind=meets, sets={[m, m+2], (1, 4)}, param=m, domain={[0, 10]}`: để giao khác rỗng, m thuộc domain
- `kind=nonempty, sets={(2m-1, m+3)}, param=m`: để khoảng khác rỗng
- `kind=equal, sets={[m, 2m+1], [3, 7]}, param=m`: để hai tập bằng nhau
- `kind=interval, sets={[m, m+2], (1, 4)}, op=union, param=m`: để hợp là một khoảng
- `kind=length, sets={[m, m+4], [0, 5]}, value=3, param=m`: để giao có độ dài 3
- `kind=integer-count, sets={[m, m+4], [0, 5]}, count=3, param=m`: để giao có đúng 3 số nguyên

`op` nhận: `inter`, `union`.

Kết quả: `condition` điều kiện của tham số; `intervals` điều kiện viết thành khoảng; `integers` các giá trị nguyên của tham số; `integer-count` số giá trị nguyên; `steps` các mốc mà kết luận có thể đổi.

Ví dụ: Tìm m để A là tập con của B

```latex
\SetSolveCondition{id=m, kind=subset, sets={[m-1, m+3], [0, 10]}, param=m}
Điều kiện: $\SetPrint{from=m.condition}$, có $\SetPrint{from=m.integer-count}$ giá trị nguyên của $m$.
```

Ví dụ: Tìm m để hai tập rời nhau

```latex
\SetSolveCondition{id=m, kind=disjoint, sets={[m-1, m+3], [0, 5]}, param=m}
Điều kiện: $\SetPrint{from=m.condition}$.
```

Ví dụ: Không có giá trị nào của tham số

```latex
\SetSolveCondition{id=c, kind=equal, sets={[m, 2m], [3, 7]}, param=m}
Điều kiện: \SetPrint{from=c.condition}.
```

### Venn: Đếm bằng biểu đồ Ven, 2 hoặc 3 tập

Lệnh: `\SetSolveVenn`, `\SetDrawVenn`.

Khai một trong các cách:

- `counts={A:10, B:8, A&B:3}, universe=20`: số phần tử của các tập và phần chung (đã tính cả phần ba tập chung)
- `counts={T:20, L:18, H:15, T&L:9, T&H:7, L&H:6, neither:2}, universe=36`: tìm phần chung của cả ba: neither là số không thuộc tập nào
- `counts={A:7, B:5, A&B:3}, exact=true, universe=18`: exact: các số chỉ đếm riêng từng vùng
- `sets={A, B}, universe=8`: đếm từ hai hoặc ba tập đã khai

Thêm vào lệnh vẽ:

- `highlight`: Phần được làm nổi: tên các mặt của khối, điều kiện của biến cố, số mũ của hạng tử trong khai triển Newton, hoặc số hàng đầu và cuối của bảng trả góp; ví dụ `highlight={(T | L) - H}`
- `fill`: Có tô phần trong hay không; ví dụ `fill=true`
- `show-values`: Có ghi số lên hình hay không; ví dụ `show-values=true`
- `labels`: Nhãn các điểm: true, false, hoặc danh sách chữ; ví dụ `labels=true`

Kết quả: `universe` số phần tử của cả tập nền; `union` số phần tử thuộc ít nhất một tập; `neither` số phần tử không thuộc tập nào; `regions` số phần tử từng vùng: chỉ A, chỉ B, A và B, chỉ C, A và C, B và C, cả ba; `min-inter` phần chung ít nhất; `max-inter` phần chung nhiều nhất; `at-least` số phần tử thuộc ít nhất 1, 2, 3 tập; `exactly` số phần tử thuộc đúng 1, 2, 3 tập; `min-union` phần hợp ít nhất; `max-union` phần hợp nhiều nhất; `min-neither` phần ngoài ít nhất; `max-neither` phần ngoài nhiều nhất; `steps` từng bước tính.

Ví dụ: Lớp 40 bạn chơi ba môn thể thao

```latex
\SetSolveVenn{id=v, universe=40,
  counts={A:18, B:14, C:12,
          A&B:6, A&C:5, B&C:4, A&B&C:2}}
Có $\SetPrint{from=v.neither}$ bạn không chơi môn nào.

\begin{center}\SetDrawVenn{id=v}\end{center}
```

Ví dụ: Tìm phần chung còn thiếu

```latex
\SetSolveVenn{id=v, universe=36,
  counts={T:20, L:18, H:15, T&L:9, T&H:7, L&H:6, neither:2}}
\begin{center}\SetDrawVenn{id=v, highlight={(T | L) - H}}\end{center}
```

Ví dụ: Từ hai tập đã khai

```latex
\SetSolveFinite{id=A, elements={1, 2, 3, 4}}
\SetSolveFinite{id=B, elements={3, 4, 5}}
\SetSolveVenn{id=v, sets={A, B}, universe=8}
\begin{center}\SetDrawVenn{id=v}\end{center}
```

Ví dụ: Lời giải từng bước

```latex
\SetSolveVenn{id=v, counts={A:10, B:8, A&B:3}, universe=20}
\SetPrint{from=v.steps}
```

### Hierarchy: Sơ đồ bao hàm N, Z, Q, R

Lệnh: `\SetSolveHierarchy`, `\SetDrawHierarchy`.

Khai một trong các cách:

- `samples={0, -3, 1/2, sqrt(2), pi}`: mỗi số thuộc N, Z, Q hay R

Kết quả: `smallest` tập nhỏ nhất trong N, Z, Q, R chứa từng số.

Ví dụ: Mỗi số thuộc tập nào

```latex
\SetSolveHierarchy{id=s, samples={0, -3, 1/2, sqrt(2), sqrt(9)}}
\begin{center}\SetDrawHierarchy{id=s}\end{center}
```

Ví dụ: Tập nhỏ nhất chứa từng số

```latex
\SetSolveHierarchy{id=h, samples={0, 7, -3, 1/2, sqrt(2), pi}}
Lần lượt là \SetPrint{from=h.smallest}.
```

### Logic: Mệnh đề, so sánh hai mệnh đề, suy luận, lượng từ và điều kiện

Lệnh: `\SetSolveLogic`, `\SetDrawLogic`.

Khai một trong các cách:

- `expr={(p -> q) <-> (!p | q)}`: bảng chân trị; & và, | hoặc, ! phủ định, -> kéo theo, <-> tương đương, xor
- `expr={p -> (q | r)}, form-of=negation`: phủ định; form-of còn nhận các dạng ở dưới
- `left={!(p & q)}, right={!p | !q}`: hai mệnh đề có tương đương không
- `premises={p -> q, p}, conclusion=q`: suy luận có đúng không
- `left={x > 2}, right={x^2 > 4}, var=x, domain=R`: left có là điều kiện đủ, điều kiện cần của right không (không có hình)
- `quantifier=forall, expr={x^2 > x}, var=x, domain=R`: mệnh đề với mọi (exists: tồn tại); có phản ví dụ và phủ định (không có hình)

`form-of` nhận: `simplified`, `negation`, `de-morgan`, `cnf`, `dnf`, `converse`, `contrapositive`, `inverse`.

`quantifier` nhận: `forall`, `exists`.

Thêm vào lệnh vẽ:

- `labels`: Nhãn các điểm: true, false, hoặc danh sách chữ; ví dụ `labels={Đ, S}`

Kết quả: `result` kết luận, hoặc mệnh đề đã viết lại theo form-of; `is-tautology` mệnh đề có luôn đúng không; `is-contradiction` mệnh đề có luôn sai không; `is-equiv` hai vế có tương đương không; `is-valid` suy luận có đúng không; `is-necessary` vế thứ nhất có là điều kiện cần của vế thứ hai không; `is-sufficient` vế thứ nhất có là điều kiện đủ không; `truth-values` cột kết quả của bảng chân trị; `negation` mệnh đề phủ định; `counterexample` phản ví dụ; `subexpressions` các mệnh đề thành phần; `true-count` số dòng đúng; `cnf` dạng chuẩn tắc hội; `dnf` dạng chuẩn tắc tuyển; `witness` một giá trị làm mệnh đề đúng; `condition-kind` cần, đủ, cần và đủ, hoặc không cả hai; `reverse-counterexample` phản ví dụ của chiều ngược lại; `steps` từng bước, hoặc các cột của bảng.

Ví dụ: Kiểm tra một mệnh đề hằng đúng

```latex
\SetSolveLogic{id=l, expr={(p -> q) <-> (!p | q)}, vars={p, q}}
Mệnh đề \TCIf{l.is-tautology}{luôn đúng}{không luôn đúng}.

\begin{center}\SetDrawLogic{id=l}\end{center}
```

Ví dụ: Phủ định một mệnh đề có lượng từ

```latex
\SetSolveLogic{id=l, quantifier=forall, var=x, domain=R, expr={x^2 > x}}
Mệnh đề sai, phản ví dụ $x = \SetPrint{from=l.counterexample}$. Phủ định: \texttt{\SetVal{l.negation}}.
```

Ví dụ: Điều kiện cần, điều kiện đủ

```latex
\SetSolveLogic{id=l, left={x > 2}, right={x^2 > 4}, var=x, domain=R}
$x > 2$ là điều kiện đủ của $x^2 > 4$: \SetPrint{from=l.is-sufficient}; là điều kiện cần: \SetPrint{from=l.is-necessary}.
```

Ví dụ: Kết luận và ký hiệu lôgic

```latex
\SetSolveLogic{id=a, expr={(p -> q) <-> (!p | q)}}
\SetSolveLogic{id=b, expr={p -> (q | r)}, form-of=negation}
\SetSolveLogic{id=c, quantifier=forall, expr={x^2 > x}, var=x, domain=R}
\SetSolveLogic{id=d, left={x > 2}, right={x^2 > 4}, var=x, domain=R}
Mệnh đề thứ nhất: \SetPrint{from=a.result}; phủ định: \SetPrint{from=a.negation}.

Mệnh đề thứ hai: phủ định là \SetPrint{from=b.result}.

Mệnh đề thứ ba: phủ định là \SetPrint{from=c.negation}.

Mệnh đề thứ tư: \SetPrint{from=d.result}, vì \SetPrint{from=d.steps}.
```

### Karnaugh: Rút gọn hàm Boole bằng bìa Karnaugh

Lệnh: `\SetSolveKarnaugh`, `\SetDrawKarnaugh`.

Khai một trong các cách:

- `minterms={0, 2, 5, 7}, vars={a, b, c}`: rút gọn từ các ô bằng 1; 2 đến 4 biến
- `expr={ab + a'c + bc}`: rút gọn từ biểu thức: ab là a và b, a' là phủ định của a

Thêm vào lệnh vẽ:

- `highlight`: Phần được làm nổi: tên các mặt của khối, điều kiện của biến cố, số mũ của hạng tử trong khai triển Newton, hoặc số hàng đầu và cuối của bảng trả góp; ví dụ `highlight=1`
- `labels`: Nhãn các điểm: true, false, hoặc danh sách chữ; ví dụ `labels=true`

Kết quả: `simplified` biểu thức rút gọn; `implicants` các nhóm được chọn; `literal-count` số lần biến xuất hiện; `minterms` các ô bằng 1; `maxterms` các ô bằng 0; `groups` các ô của từng nhóm; `product-of-sums` dạng tích các tổng; `steps` từng nhóm và tích của nó.

Ví dụ: Rút gọn hàm ba biến

```latex
\SetSolveKarnaugh{id=k, minterms={0, 2, 5, 7}, vars={a, b, c}}
$f = \SetPrint{from=k.simplified}$

\begin{center}\SetDrawKarnaugh{id=k}\end{center}
```

Ví dụ: Từ biểu thức

```latex
\SetSolveKarnaugh{id=k, expr={ab + a'c + bc}}
$f = \SetPrint{from=k.simplified}$

\begin{center}\SetDrawKarnaugh{id=k, highlight=1}\end{center}
```
