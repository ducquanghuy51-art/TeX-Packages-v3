# faststat: Thống kê mô tả, dữ liệu ghép nhóm, bảng chéo, hồi quy và biến ngẫu nhiên

Tệp này đủ để dùng gói `faststat`. Không cần đọc tệp nào khác trong kho.

**Người dùng:** đưa tệp này cho một AI kèm câu: *"Đọc tệp hướng dẫn này rồi viết mã LaTeX cho bài sau, chỉ trả về mã: …"*. Tự viết tay thì chép một mẫu bên dưới rồi sửa số.

**AI:** chỉ dùng lệnh, khóa và trường có trong tệp này, không tự đặt thêm. Đừng tự tính hay tự viết TikZ khi gói làm được: khai đề bài bằng `Solve`, in số bằng `Print`, vẽ bằng `Draw`. Trả về một tài liệu biên dịch được ngay. Việc gói không có thì nói thẳng là không có.

## 1. Khung tài liệu

```latex
\documentclass{article}
\usepackage{amsmath,fontspec}
\usepackage[draw]{faststat}
\begin{document}
% mã của bài đặt ở đây
\end{document}
```

Biên dịch bằng `lualatex`. Tệp `.sty` lấy ở https://ducquanghuy51-art.github.io/TeX-Packages-v3/tai-ve/tex-compute.zip, giải nén cạnh tài liệu.

## 2. Ba bước

| Bước | Viết | Ghi nhớ |
| :-- | :-- | :-- |
| Giải | `\StatSolve<Đối tượng>{id=TÊN, khóa=giá trị, ...}` | không in gì ra trang; `id` tự đặt, mỗi đối tượng một tên |
| In số | `$\StatPrint{from=TÊN.trường}$` | thêm `decimals=2` để làm tròn |
| Vẽ | `\StatDraw<Đối tượng>{id=TÊN}` | mỗi lệnh ra một hình |

- Giá trị có dấu phẩy, dấu `=` hoặc ngoặc vuông phải bọc ngoặc nhọn: `khóa={...}`.
- Kết quả có căn, số pi hay góc lẻ: luôn ghi `decimals` và dùng dấu `\approx`.
- Trường là chữ hoặc đúng/sai (`true`, `false`) thì lấy bằng `\StatVal{TÊN.trường}`, đặt ngoài công thức.
- Đặt chung cho cả tài liệu: `\StatSetup{decimals=2}`. Đổi màu hình: `\TCTheme{name=sgk-vietnam}`; in đen trắng: `\TCTheme{mode=bw}`.

## 3. Chọn đối tượng

- **Dataset**: Mẫu số liệu: trung bình, trung vị, tứ phân vị, độ lệch chuẩn, giá trị ngoại lệ và biểu đồ hộp.
- **Grouped**: Mẫu số liệu ghép nhóm: trung bình, trung vị, nhóm chứa mốt và biểu đồ tần số.
- **Contingency**: Tương quan và hồi quy tuyến tính của hai dãy số liệu, kèm biểu đồ phân tán.
- **RV**: Phân phối nhị thức với xác suất dạng số thập phân.

## 4. Từng đối tượng

### Dataset: Mẫu dữ liệu rời rạc và thống kê mô tả

Lệnh: `\StatSolveDataset`, `\StatDrawDataset`.

- `data` **bắt buộc**: Mẫu dữ liệu số thực; ví dụ `data={12, 15, 15, 18, 20, 20, 22, 24, 25, 28, 30, 95}`
- `weights`: Trọng số hoặc tần số tương ứng với mẫu; ví dụ `weights={1, 2, 4, 2, 1}`

Kết quả: `n` cỡ mẫu; `mean` số trung bình; `median` trung vị; `modes` các mốt; `variance` phương sai, chia cho n; `sd` độ lệch chuẩn; `cv` hệ số biến thiên; `quartiles` ba tứ phân vị; `outliers` các giá trị ngoại lệ.

Ví dụ: Điểm bất thường trong 12 số liệu

```latex
\StatSolveDataset{id=d, data={12, 15, 15, 18, 20, 20, 22, 24, 25, 28, 30, 95}}
Trung vị $\StatPrint{from=d.median}$, trung bình $\StatPrint{from=d.mean}$, ngoại lệ: $\StatPrint{from=d.outliers}$.

\begin{center}\StatDrawDataset{id=d}\end{center}
```

### Grouped: Mẫu dữ liệu ghép nhóm

Lệnh: `\StatSolveGrouped`, `\StatDrawGrouped`.

- `bins` **bắt buộc**: Danh sách khoảng lớp cho dữ liệu ghép nhóm; ví dụ `bins={[0,10), [10,20), [20,35), [35,50), [50,80)}`
- `freqs` **bắt buộc**: Tần số của từng khoảng lớp; ví dụ `freqs={6, 14, 18, 9, 3}`

Kết quả: `n` cỡ mẫu; `midpoints` giá trị đại diện của từng nhóm; `widths` độ dài từng nhóm; `mean` số trung bình; `median` trung vị; `modal-class` nhóm chứa mốt: nhóm có mật độ tần số cao nhất; `variance` phương sai, chia cho n; `sd` độ lệch chuẩn.

Ví dụ: Thời gian tự học của 50 học sinh

```latex
\StatSolveGrouped{id=g,
  bins={[0,10), [10,20), [20,35), [35,50), [50,80)},
  freqs={6, 14, 18, 9, 3}}
Trung bình $\overline x = \StatPrint{from=g.mean, decimals=2}$; nhóm chứa mốt: $\StatPrint{from=g.modal-class}$.

\begin{center}\StatDrawGrouped{id=g}\end{center}
```

### Contingency: Bảng chéo, tương quan và hồi quy tuyến tính

Lệnh: `\StatSolveContingency`, `\StatDrawContingency`.

- `x-vals`: Danh sách giá trị biến x; ví dụ `x-vals={1, 2, 3, 4, 5}`
- `y-vals`: Danh sách giá trị biến y; ví dụ `y-vals={2.1, 3.9, 6.2, 7.8, 10.1}`
- `counts`: bảng tần số, mỗi hàng cách nhau bởi dấu chấm phẩy; ví dụ `counts={10, 20; 30, 40}`

Kết quả: `total` tổng số quan sát; `row-totals` tổng từng hàng, có khi dùng counts; `col-totals` tổng từng cột, có khi dùng counts; `mean-x` trung bình của x; `mean-y` trung bình của y; `sd-x` độ lệch chuẩn của x; `sd-y` độ lệch chuẩn của y; `corr` hệ số tương quan; `slope` hệ số góc của đường hồi quy; `intercept` tung độ gốc của đường hồi quy.

Ví dụ: Đường hồi quy của số giờ học và điểm

```latex
\StatSolveContingency{id=c,
  x-vals={1, 2, 3, 4, 5},
  y-vals={2.1, 3.9, 6.2, 7.8, 10.1}}
$y = \StatPrint{from=c.slope, decimals=2}\,x + \StatPrint{from=c.intercept, decimals=2}$, hệ số tương quan $r \approx \StatPrint{from=c.corr, decimals=3}$.

\begin{center}\StatDrawContingency{id=c}\end{center}
```

### RV: Biến ngẫu nhiên rời rạc: phân phối nhị thức hoặc bảng phân phối

Lệnh: `\StatSolveRV`, `\StatDrawRV`.

- `kind` **bắt buộc**: phân phối nhị thức (binomial) hoặc bảng phân phối (discrete) (một trong `binomial`, `discrete`); ví dụ `kind=binomial`
- `x-vals`: các giá trị của biến; với kind=binomial là hai mốc a, b để tính P(a ≤ X ≤ b); ví dụ `x-vals={0, 1, 2}`
- `y-vals`: xác suất tương ứng, dùng với kind=discrete; ví dụ `y-vals={0.2, 0.5, 0.3}`
- `n`: số phép thử; ví dụ `n=10`
- `prob`: Xác suất thành công dạng số thực; ví dụ `prob=0.35`

Kết quả: `mean` kỳ vọng; `variance` phương sai; `sd` độ lệch chuẩn; `cdf` xác suất tích lũy; `query-prob` xác suất biến nằm giữa hai mốc ở x-vals.

Ví dụ: Phân phối nhị thức 10 lần thử

```latex
\StatSolveRV{id=r, kind=binomial, n=10, prob=0.35}
$\mu = \StatPrint{from=r.mean, decimals=1}$, $\sigma \approx \StatPrint{from=r.sd, decimals=2}$

\begin{center}\StatDrawRV{id=r}\end{center}
```
