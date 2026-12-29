# fastset: Tập hợp hữu hạn, tập con của R, biểu đồ Venn, logic mệnh đề và bìa Karnaugh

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

- **Finite**: Tập hữu hạn: hợp, giao, hiệu, phần bù, tích Descartes, số tập con.
- **RealSet**: Khoảng, đoạn, nửa khoảng, tia của tập số thực và hình trên trục số.
- **Venn**: Biểu đồ Ven 2 hoặc 3 tập với số phần tử ở từng miền.
- **Logic**: Mệnh đề logic: bảng chân trị, hằng đúng, mâu thuẫn, tương đương.
- **Karnaugh**: Rút gọn hàm Boole 2 đến 4 biến bằng bìa Karnaugh, khoanh nhóm trên hình.

## 4. Từng đối tượng

### Finite: Một hoặc hai tập hữu hạn và các phép toán tập hợp

Lệnh: `\SetSolveFinite`, `\SetDrawFinite`.

- `sets` **bắt buộc**: một hoặc hai tập hợp, viết tên={phần tử}; ví dụ `sets={A={1,2,3,4}, B={3,4,5,6}}`
- `universe-set`: Tập vũ trụ dạng liệt kê phần tử; ví dụ `universe-set={{1,2,3,4,5,6}}`
- `op`: phép toán tập hợp, mặc định là hợp (một trong `union`, `inter`, `diff`, `symdiff`, `comp`, `cartesian`, `powerset`); ví dụ `op=union`

Kết quả: `elements` các phần tử của kết quả; `size` số phần tử; `is-empty` kết quả có rỗng không; `is-subset` tập thứ nhất có là tập con của tập thứ hai không; `pairs` các cặp của tích Descartes; `power-count` số tập con.

Ví dụ: Hợp của hai tập hợp

```latex
\SetSolveFinite{id=h, sets={A={1,2,3,4}, B={3,4,5,6}}, op=union}
$A \cup B = \{\SetPrint{from=h.elements}\}$, có $\SetPrint{from=h.size}$ phần tử.

\begin{center}\SetDrawFinite{id=h}\end{center}
```

### RealSet: Một khoảng, đoạn hoặc nửa khoảng của R

Lệnh: `\SetSolveRealSet`, `\SetDrawRealSet`.

- `expr` **bắt buộc**: khoảng hoặc đoạn; dùng inf cho vô cực; ví dụ `expr={(-2, 5]}`
- `param`: số muốn kiểm tra có thuộc tập không; ví dụ `param=3`

Kết quả: `normalized` tập đã viết gọn; `kind` loại: closed, open, half-open, singleton, empty...; `lower` đầu mút trái; `upper` đầu mút phải; `is-empty` tập có rỗng không; `is-bounded` tập có bị chặn không; `contains` param có thuộc tập không.

Ví dụ: Nửa khoảng trên trục số

```latex
\SetSolveRealSet{id=r, expr={(-2, 5]}, param=3}
Số 3 có thuộc tập này không: \texttt{\SetVal{r.contains}}.

\begin{center}\SetDrawRealSet{id=r}\end{center}
```

### Venn: Biểu đồ Venn và đếm phần tử 2-3 tập hợp

Lệnh: `\SetSolveVenn`, `\SetDrawVenn`.

- `sets` **bắt buộc**: Số lượng phần tử các tập hợp và phần giao (tên:số); ví dụ `sets={A:18, B:14, C:12, A&B:6, A&C:5, B&C:4, A&B&C:2}`
- `universe`: số phần tử của cả tập nền; ví dụ `universe=40`

Kết quả: `universe` số phần tử của cả tập nền; `union` số phần tử thuộc ít nhất một tập; `neither` số phần tử không thuộc tập nào; `regions` số phần tử của từng miền rời nhau.

Ví dụ: Lớp 40 bạn chơi ba môn thể thao

```latex
\SetSolveVenn{id=v, universe=40,
  sets={A:18, B:14, C:12,
        A&B:6, A&C:5, B&C:4, A&B&C:2}}
Có $\SetPrint{from=v.neither}$ bạn không chơi môn nào.

\begin{center}\SetDrawVenn{id=v}\end{center}
```

### Logic: Mệnh đề logic, biến đổi tương đương, lượng từ và điều kiện

Lệnh: `\SetSolveLogic`. Không có lệnh vẽ.

- `expr` **bắt buộc**: mệnh đề logic; ví dụ `expr={(p -> q) <-> (!p | q)}`
- `vars`: các biến mệnh đề; ví dụ `vars={p, q}`

Kết quả: `result` hằng đúng (tautology), hằng sai (contradiction) hoặc tùy giá trị của biến (contingent); `is-tautology` mệnh đề có luôn đúng không; `is-contradiction` mệnh đề có luôn sai không; `is-equiv` hai vế của <-> có tương đương không; `truth-values` cột kết quả của bảng chân trị.

Ví dụ: Kiểm tra một mệnh đề hằng đúng

```latex
\SetSolveLogic{id=l, expr={(p -> q) <-> (!p | q)}, vars={p, q}}
Kết luận: \texttt{\SetVal{l.result}}.
```

### Karnaugh: Rút gọn hàm Boole bằng bìa Karnaugh (2-4 biến)

Lệnh: `\SetSolveKarnaugh`, `\SetDrawKarnaugh`.

- `minterms` **bắt buộc**: Danh sách minterm cho bìa Karnaugh; ví dụ `minterms={0, 2, 5, 7}`
- `vars`: Danh sách tên biến; ví dụ `vars={a, b, c}`

Kết quả: `simplified` biểu thức rút gọn; `implicants` các nhóm được chọn; `literal-count` số lần biến xuất hiện.

Ví dụ: Rút gọn hàm ba biến

```latex
\SetSolveKarnaugh{id=k, minterms={0, 2, 5, 7}, vars={a, b, c}}
$f = \SetPrint{from=k.simplified}$

\begin{center}\SetDrawKarnaugh{id=k}\end{center}
```
