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
- Kết quả có căn, số pi hay góc lẻ: luôn ghi `decimals` và dùng dấu `\approx`.
- Trường là chữ hoặc đúng/sai (`true`, `false`) thì lấy bằng `\SetVal{TÊN.trường}`, đặt ngoài công thức.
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

- `elements`: các phần tử; 1..9 là các số từ 1 tới 9; ví dụ `elements={1, 2, 3, 4}`
- `rule`: điều kiện chọn phần tử như x^2 < 10, hoặc công thức sinh phần tử như 2n + 1; ví dụ `rule={x^2 < 10}`
- `domain`: tập các giá trị được thử với rule (một trong `real`, `integer`); ví dụ `domain={-5..5}`
- `op`: phép toán giữa các tập trong sets (một trong `union`, `inter`, `diff`, `symdiff`, `cartesian`, `comp`); ví dụ `op=comp`
- `sets`: các tập: viết thẳng {1, 2} hoặc ghi tên đối tượng đã giải; ví dụ `sets={{1, 2, 3}}`
- `where`: chỉ giữ các phần tử thỏa điều kiện này; với tích Descartes viết theo a và b; ví dụ `where=x >= 5`
- `universe`: không gian mẫu, cần cho phần bù; ví dụ `universe={{1..6}}`
- `powerset-of`: tập cần liệt kê các tập con; ví dụ `powerset-of={{a, b, c}}`
- `sizes`: chỉ lấy tập con có từng này phần tử; ví dụ `sizes={3, 4, 5}`
- `contains`: phần tử mà tập con phải có; ví dụ `contains={1}`
- `avoids`: phần tử mà tập con không được có; ví dụ `avoids={2}`
- `proper-only`: bỏ chính tập ban đầu; ví dụ `proper-only=true`
- `lower-set`: tập nhỏ: tìm mọi tập nằm giữa nó và upper-set; ví dụ `lower-set={{1, 2}}`
- `upper-set`: tập lớn; ví dụ `upper-set={{1..4}}`
- `open-ends`: không lấy tập ở đầu dưới, đầu trên, hoặc cả hai (một trong `none`, `lower`, `upper`, `both`); ví dụ `open-ends=lower`
- `expr`: biểu thức tập hợp: U là hợp, & là giao, \ là hiệu, ' là phần bù; ví dụ `expr=2x+3y`
- `sort`: thứ tự khi in (một trong `none`, `ascending`, `descending`); ví dụ `sort=none`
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

- `sets`: hai tập cần so sánh, hoặc một tập có quan hệ rule; ví dụ `sets={A, B}`
- `pairs`: các cặp của quan hệ; ví dụ `pairs={(1, 1), (1, 2)}`
- `base-set`: tập có quan hệ pairs; ví dụ `base-set={1, 2, 3}`
- `rule`: quy tắc của cặp (a, b), như a | b là a chia hết b; ví dụ `rule={a | b}`
- `labels`: Nhãn các điểm: true, false, hoặc danh sách chữ; ví dụ `labels=true`

Kết quả: `is-equal`, `is-subset`, `is-superset`, `is-disjoint`, `is-reflexive`, `is-symmetric`, `is-transitive`, `is-proper-subset`, `is-antisymmetric`, `is-equivalence`, `is-partial-order`, `pairs`, `size`, `steps`.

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

### RealSet: Tập con của tập số thực: khoảng, hợp, giao, tập nghiệm

Lệnh: `\SetSolveRealSet`, `\SetDrawRealSet`.

- `expr`: biểu thức: [0, 2) là nửa khoảng, U là hợp, & là giao, \ là hiệu, ' là phần bù, inf là vô cực; ví dụ `expr={(-2, 5]}`
- `ineq`: bất phương trình cần giải; nối bằng and, or; ví dụ `ineq={x^2 - 5x + 4 >= 0}`
- `var`: chữ của ẩn, không ghi là x; ví dụ `var=x`
- `domain`: chỉ lấy nghiệm trong tập này (một trong `real`, `integer`); ví dụ `domain=real`
- `op`: phép toán giữa các tập trong sets (một trong `union`, `inter`, `diff`, `comp`); ví dụ `op=add`
- `sets`: các tập: viết thẳng hoặc ghi tên đối tượng đã giải; ví dụ `sets={A:40, B:30, A&B:12}`
- `at`: các số cần xem có thuộc tập không; ví dụ `at=3`
- `with`: Đối tượng, số liệu hoặc nhãn dùng cùng phép toán op; ví dụ `with={B, C}`
- `outside`: Cách đánh dấu phần ngoài miền nghiệm (một trong `none`, `hatch`); ví dụ `outside=hatch`
- `labels`: Nhãn các điểm: true, false, hoặc danh sách chữ; ví dụ `labels=true`
- `window`: Khung cửa sổ vẽ {xmin, xmax, ymin, ymax}; ví dụ `window={-5, 5, -5, 5}`

Kết quả: `normalized`, `intervals`, `kind`, `lower`, `upper`, `length`, `is-empty`, `is-bounded`, `contains`, `integers`, `integer-count`, `integer-sum`, `min-integer`, `max-integer`, `interval-count`, `is-all-reals`, `steps`.

Ví dụ: Nửa khoảng trên trục số

```latex
\SetSolveRealSet{id=r, expr={(-2, 5]}, at=3}
Số 3 có thuộc tập này không: \SetPrint{from=r.contains}.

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

### Condition: Điều kiện của tham số để các tập có quan hệ cho trước

Lệnh: `\SetSolveCondition`. Không có lệnh vẽ.

- `kind`: quan hệ cần có: subset (A nằm trong B), disjoint (rời nhau), meets (có phần chung), equal, nonempty, interval (hợp hoặc giao là một khoảng), length, integer-count (một trong `subset`, `disjoint`, `nonempty`, `equal`, `meets`, `interval`, `length`, `integer-count`); ví dụ `kind=subset`
- `sets`: các tập có tham số; ví dụ `sets={[m-1, m+3], [0, 10]}`
- `param`: chữ của tham số; ví dụ `param=m`
- `op`: phép nối hai tập trước khi xét, không ghi là giao (một trong `inter`, `union`); ví dụ `op=add`
- `value`: độ dài cần có, khi kind=length; ví dụ `value=9`
- `count`: số các số nguyên cần có, khi kind=integer-count; ví dụ `count=2`
- `domain`: chỉ xét tham số trong tập này (một trong `real`, `integer`); ví dụ `domain=real`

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

### Venn: Đếm bằng biểu đồ Ven, 2 hoặc 3 tập

Lệnh: `\SetSolveVenn`, `\SetDrawVenn`.

- `counts`: số phần tử đã biết: A:10, A&B:3 là phần chung, A|B:15 là phần hợp, neither:5 là phần ngoài; ví dụ `counts={A:18, B:14, C:12, A&B:6, A&C:5, B&C:4, A&B&C:2}`
- `sets`: hai hoặc ba tập liệt kê phần tử; ví dụ `sets={A, B}`
- `universe`: số phần tử của cả tập nền; ví dụ `universe=40`
- `exact`: mỗi số là của đúng vùng đó, không tính cả phần chung; ví dụ `exact=true`
- `highlight`: Phần được làm nổi: tên các mặt của khối, điều kiện của biến cố, số mũ của hạng tử trong khai triển Newton, hoặc số hàng đầu và cuối của bảng trả góp; ví dụ `highlight={(T | L) - H}`
- `fill`: Có tô phần trong hay không; ví dụ `fill=true`
- `show-values`: Có ghi số lên hình hay không; ví dụ `show-values=true`
- `labels`: Nhãn các điểm: true, false, hoặc danh sách chữ; ví dụ `labels=true`

Kết quả: `universe`, `union`, `neither`, `regions`, `min-inter`, `max-inter`, `at-least`, `exactly`, `min-union`, `max-union`, `min-neither`, `max-neither`, `steps`.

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

### Hierarchy: Sơ đồ bao hàm N, Z, Q, R

Lệnh: `\SetSolveHierarchy`, `\SetDrawHierarchy`.

- `samples` **bắt buộc**: các số cần xếp chỗ; ví dụ `samples={0, -3, 1/2, sqrt(2), sqrt(9)}`

Kết quả: `smallest` tập nhỏ nhất trong N, Z, Q, R chứa từng số.

Ví dụ: Mỗi số thuộc tập nào

```latex
\SetSolveHierarchy{id=s, samples={0, -3, 1/2, sqrt(2), sqrt(9)}}
\begin{center}\SetDrawHierarchy{id=s}\end{center}
```

### Logic: Mệnh đề, so sánh hai mệnh đề, suy luận, lượng từ và điều kiện

Lệnh: `\SetSolveLogic`, `\SetDrawLogic`.

- `expr`: mệnh đề: & và, | hoặc, ! không, -> kéo theo, <-> tương đương, xor; với quantifier là điều kiện của ẩn; ví dụ `expr={(p -> q) <-> (!p | q)}`
- `vars`: các biến, theo thứ tự cột; ví dụ `vars={p, q}`
- `form-of`: dạng cần viết: rút gọn, phủ định, De Morgan, cnf, dnf, đảo, phản đảo, phản (một trong `simplified`, `negation`, `de-morgan`, `cnf`, `dnf`, `converse`, `contrapositive`, `inverse`); ví dụ `form-of=negation`
- `left`: vế thứ nhất: mệnh đề hoặc điều kiện của ẩn; ví dụ `left={x > 2}`
- `right`: vế thứ hai; ví dụ `right={x^2 > 4}`
- `premises`: các tiền đề; ví dụ `premises={p -> q, q -> r}`
- `conclusion`: kết luận; ví dụ `conclusion={p -> r}`
- `quantifier`: forall là với mọi, exists là tồn tại (một trong `forall`, `exists`); ví dụ `quantifier=forall`
- `var`: chữ của ẩn, không ghi là x; ví dụ `var=x`
- `domain`: tập của ẩn: R, Z, N hoặc một tập viết thẳng (một trong `real`, `integer`); ví dụ `domain=R`
- `labels`: Nhãn các điểm: true, false, hoặc danh sách chữ; ví dụ `labels={Đ, S}`

Kết quả: `result`, `is-tautology`, `is-contradiction`, `is-equiv`, `is-valid`, `is-necessary`, `is-sufficient`, `truth-values`, `negation`, `counterexample`, `subexpressions`, `true-count`, `cnf`, `dnf`, `witness`, `condition-kind`, `reverse-counterexample`, `steps`.

Ví dụ: Kiểm tra một mệnh đề hằng đúng

```latex
\SetSolveLogic{id=l, expr={(p -> q) <-> (!p | q)}, vars={p, q}}
Luôn đúng: \SetPrint{from=l.is-tautology}.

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

### Karnaugh: Rút gọn hàm Boole bằng bìa Karnaugh

Lệnh: `\SetSolveKarnaugh`, `\SetDrawKarnaugh`.

- `minterms`: số của các ô bằng 1; ví dụ `minterms={0, 2, 5, 7}`
- `expr`: hàm Boole: ab + a'c, dấu ' là phủ định; ví dụ `expr={ab + a'c + bc}`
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
