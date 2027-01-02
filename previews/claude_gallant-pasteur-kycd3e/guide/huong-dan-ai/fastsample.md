# fastsample: Gói mẫu của TeX-Compute Library

Tệp này đủ để dùng gói `fastsample`. Không cần đọc tệp nào khác trong kho.

**Người dùng:** đưa tệp này cho một AI kèm câu: *"Đọc tệp hướng dẫn này rồi viết mã LaTeX cho bài sau, chỉ trả về mã: …"*. Tự viết tay thì chép một mẫu bên dưới rồi sửa số.

**AI:** chỉ dùng lệnh, khóa và trường có trong tệp này, không tự đặt thêm. Đừng tự tính hay tự viết TikZ khi gói làm được: khai đề bài bằng `Solve`, in số bằng `Print`, vẽ bằng `Draw`. Trả về một tài liệu biên dịch được ngay. Việc gói không có thì nói thẳng là không có.

## 1. Khung tài liệu

```latex
\documentclass{article}
\usepackage{amsmath,fontspec}
\usepackage[draw]{fastsample}
\begin{document}
% mã của bài đặt ở đây
\end{document}
```

Biên dịch bằng `lualatex`. Tệp `.sty` lấy ở https://ducquanghuy51-art.github.io/TeX-Packages-v3/tai-ve/tex-compute.zip, giải nén cạnh tài liệu.

## 2. Ba bước

| Bước | Viết | Ghi nhớ |
| :-- | :-- | :-- |
| Giải | `\SampleSolve<Đối tượng>{id=TÊN, khóa=giá trị, ...}` | không in gì ra trang; `id` tự đặt, mỗi đối tượng một tên |
| In số | `$\SamplePrint{from=TÊN.trường}$` | thêm `decimals=2` để làm tròn |
| Vẽ | `\SampleDraw<Đối tượng>{id=TÊN}` | mỗi lệnh ra một hình |

- Giá trị có dấu phẩy, dấu `=` hoặc ngoặc vuông phải bọc ngoặc nhọn: `khóa={...}`.
- Kết quả giữ dạng đúng: phân số, căn, số pi. Muốn số thập phân thì ghi `decimals=2` và dùng dấu `\approx`.
- Khóa cần một đối tượng khác thì nhận tên đã khai (`id`) hoặc giá trị viết thẳng. Dùng lại từ hai lần trở lên thì khai trước rồi gọi tên.
- Trường đúng/sai: `$\SamplePrint{from=TÊN.trường}$` in ra "đúng" hoặc "sai". Muốn tự chọn chữ: `\TCIf{TÊN.trường}{chữ khi đúng}{chữ khi sai}`.
- Trường là từ tiếng Anh (`none`, `increasing`, `unique`...): `\SamplePrint{from=TÊN.trường}` in ra tiếng Việt (vô nghiệm, đồng biến, nghiệm duy nhất...). `\SampleVal{TÊN.trường}` cho từ gốc, dùng để so sánh.
- Trường là chữ thì lấy bằng `\SampleVal{TÊN.trường}`, đặt ngoài công thức.
- Đặt chung cho cả tài liệu: `\SampleSetup{decimals=2}`. Đổi màu hình: `\TCTheme{name=sgk-vietnam}`; in đen trắng: `\TCTheme{mode=bw}`.

## 3. Chọn đối tượng

- **Pair**: Gói mẫu cho người viết gói mới: hai số hữu tỉ, tổng, tích, thương.

## 4. Từng đối tượng

### Pair: Hai số hữu tỉ

Lệnh: `\SampleSolvePair`, `\SampleDrawPair`.

Khai một trong các cách:

- `a=3/4, b=-2`: hai số cần cộng

Kết quả: `sum` tổng; `product` tích; `quotient` thương.

Ví dụ: Ba phép tính với hai phân số

```latex
\SampleSolvePair{id=p, a=3/4, b=-2}
Tổng $\SamplePrint{from=p.sum}$, tích $\SamplePrint{from=p.product}$, thương $\SamplePrint{from=p.quotient}$.

\begin{center}\SampleDrawPair{id=p}\end{center}
```
