# faststat: Thống kê mô tả, dữ liệu ghép nhóm, hồi quy, bảng hai chiều, dãy số liệu và biến ngẫu nhiên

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

- **Dataset**: Mẫu số liệu không ghép nhóm: số liệu đặc trưng, giá trị ngoại lệ, phép biến đổi mẫu và bảy kiểu hình.
- **Grouped**: Mẫu số liệu ghép nhóm: trung bình, trung vị, mốt, tứ phân vị nội suy; biểu đồ tần số, đa giác tần số và đường tích lũy.
- **Bivariate**: Mẫu hai biến: hiệp phương sai, hệ số tương quan, đường hồi quy, giá trị dự báo, phần dư và biểu đồ phân tán.
- **Contingency**: Bảng tần số hai chiều: tổng hàng, tổng cột, tần số kỳ vọng, tỉ lệ theo hàng, theo cột và khi bình phương.
- **Series**: Số liệu theo thời gian hoặc theo nhãn, một hay nhiều dãy: mức tăng, tốc độ tăng, trung bình; hình đường, cột, cột chồng và bảng.
- **RV**: Phân phối nhị thức với xác suất dạng số thập phân.

## 4. Từng đối tượng

### Dataset: Mẫu số liệu một biến, số hoặc phân loại

Lệnh: `\StatSolveDataset`, `\StatDrawDataset`.

- `data`: Các số liệu: số, hoặc tên loại; ví dụ `data={12, 15, 15, 18, 20, 20, 22, 24, 25, 28, 30, 95}`
- `weights`: Trọng số hoặc tần số tương ứng với mẫu; ví dụ `weights={1, 2, 4, 2, 1}`
- `sort`: Thứ tự các giá trị (một trong `none`, `ascending`, `descending`, `most-frequent`, `least-frequent`, `alphabetical`); ví dụ `sort=none`
- `quantile-method`: Cách tính tứ phân vị: sách giáo khoa, hoặc nội suy có hay không kể hai đầu (một trong `school`, `inclusive`, `exclusive`); ví dụ `quantile-method=school`
- `at`: Chỗ đang xét: giá trị cần tính pmf, cdf, sf; đỉnh của tam giác; hoặc điểm đặt nhãn; ví dụ `at=3`
- `outlier-method`: Cách nhận ra giá trị ngoại lệ (một trong `iqr`, `z-score`); ví dụ `outlier-method=iqr`
- `pick`: Chọn theo giá trị hay theo tần số (một trong `highest`, `lowest`, `most-frequent`, `least-frequent`); ví dụ `pick=highest`
- `outlier-threshold`: Hệ số của khoảng tứ phân vị (1.5) hoặc ngưỡng z (3) của giá trị ngoại lệ; ví dụ `outlier-threshold=1.5`
- `freq-table`: Bảng tần số, mỗi mục là giá trị: tần số; ví dụ `freq-table={5: 4, 6: 9, 7: 12, 8: 10, 9: 5}`
- `relative-table`: Bảng tần số tương đối, mỗi mục là giá trị: tần số tương đối; ví dụ `relative-table={5: 0.3, 6: 0.7}`
- `n`: Số phần tử hoặc số phép thử; ví dụ `n=5`
- `cumulative`: Bảng tần số tích lũy, mỗi mục là giá trị: tần số tích lũy; ví dụ `cumulative={1: 3, 2: 7}`
- `relative`: Số đã cho là tần số tương đối; ví dụ `relative=true`
- `lower`: Cận dưới; ví dụ `lower=0`
- `upper`: Cận trên; ví dụ `upper=pi`
- `step-size`: Bước tính số cho PTVP; ví dụ `step-size=0.1`
- `table`: Bảng số liệu thô, hàng cách nhau bởi dấu chấm phẩy; ví dụ `table={An, 7; Bình, 8}`
- `column`: Số thứ tự cột, hoặc tên cột ghi ở hàng đầu của bảng; ví dụ `column=2`
- `dataset`: Mẫu số liệu nguồn đã giải (Dataset); ví dụ `dataset=d`
- `op`: Phép toán cần thực hiện (một trong `filter`, `slice`, `sort`, `map`, `linear`, `center`, `standardize`, `min-max`, `trim`, `trim-outliers`, `top`, `merge`, `append`, `expand`, `round`); ví dụ `op=add`
- `where`: Điều kiện của x, hoặc vị trí cần lấy như 2..5; ví dụ `where=x >= 5`
- `linear`: Hệ số biến đổi tuyến tính a, b cho aX+b; ví dụ `linear={2, 1}`
- `expr`: Biểu thức đại số; ví dụ `expr=2x+3y`
- `with`: Đối tượng, số liệu hoặc nhãn dùng cùng phép toán op; ví dụ `with={d1, d2}`
- `trim`: Tỉ lệ số liệu bị cắt ở mỗi đầu; ví dụ `trim=0.1`
- `sizes`: Ba cạnh của hình hộp chữ nhật theo Ox, Oy, Oz; ví dụ `sizes={3, 4, 5}`
- `round-to`: Làm tròn tới bội của số này; ví dụ `round-to=0.5`
- `grouped`: Mẫu ghép nhóm nguồn đã giải (Grouped); ví dụ `grouped=g`
- `view`: Kiểu hình hoặc bảng; mỗi đối tượng có danh sách riêng (một trong `bars`, `pie`, `box`, `points`, `ogive`, `cdf`, `table`); ví dụ `view=table`
- `by`: Đại lượng vẽ: tần số, tần số tương đối, tích lũy hoặc mật độ (một trong `frequency`, `relative`, `cumulative`, `cumulative-relative`); ví dụ `by=frequency`
- `show`: Các phần vẽ thêm, thay cho phần mặc định của đối tượng; none thì không vẽ phần nào; ví dụ `show=none`
- `show-values`: Có ghi số lên hình hay không; ví dụ `show-values=true`

Kết quả: `n`, `values`, `freqs`, `relative`, `cumulative`, `mean`, `median`, `modes`, `variance`, `sample-variance`, `sd`, `cv`, `quartiles`, `deciles`, `percentiles`, `quantile`, `trimmed-mean`, `fences`, `outliers`, `count-at`, `freq-at`, `sum`, `sum-squares`, `sum-dev-squares`, `min`, `max`, `range`, `iqr`, `mean-abs-dev`, `geometric-mean`, `harmonic-mean`, `skewness`, `kurtosis`, `standard-error`, `quartile-coefficient`, `sample-sd`, `sample-cv`, `outlier-count`, `steps`, `median-abs-dev`.

Ví dụ: Điểm bất thường trong 12 số liệu

```latex
\StatSolveDataset{id=d, data={12, 15, 15, 18, 20, 20, 22, 24, 25, 28, 30, 95}}
Trung vị $\StatPrint{from=d.median}$, trung bình $\StatPrint{from=d.mean, decimals=2}$, ngoại lệ: $\StatPrint{from=d.outliers}$.

\begin{center}\StatDrawDataset{id=d}\end{center}
```

Ví dụ: Bảng tần số và biểu đồ cột

```latex
\StatSolveDataset{id=m, freq-table={5: 4, 6: 9, 7: 12, 8: 10, 9: 5}}
Trung bình $\StatPrint{from=m.mean, decimals=2}$, mốt $\StatPrint{from=m.modes}$, tứ phân vị $\StatPrint{from=m.quartiles}$.

\begin{center}\StatDrawDataset{id=m, view=table}\par\medskip\StatDrawDataset{id=m, view=bars}\end{center}
```

Ví dụ: Biểu đồ hình quạt của số liệu là chữ

```latex
\StatSolveDataset{id=c, freq-table={Đi bộ: 8, Xe đạp: 15, Xe buýt: 12, Xe máy: 5}}
\begin{center}\StatDrawDataset{id=c, view=pie}\qquad\StatDrawDataset{id=c, view=pie, show=donut}\end{center}
```

Ví dụ: Mẫu mới từ mẫu đã đặt tên

```latex
\StatSolveDataset{id=d, data={12, 15, 15, 18, 20, 20, 22, 24, 25, 28, 30, 95}}
\StatSolveDataset{id=e, dataset=d, op=trim-outliers}
Bỏ ngoại lệ, trung bình từ $\StatPrint{from=d.mean, decimals=2}$ còn $\StatPrint{from=e.mean, decimals=2}$.

\begin{center}\StatDrawDataset{id=e, view=box}\end{center}
```

### Grouped: Mẫu số liệu ghép nhóm

Lệnh: `\StatSolveGrouped`, `\StatDrawGrouped`.

- `bins`: Danh sách khoảng lớp cho dữ liệu ghép nhóm; ví dụ `bins={[0,10), [10,20), [20,35), [35,50), [50,80)}`
- `freqs`: Tần số của từng khoảng lớp; ví dụ `freqs={6, 14, 18, 9, 3}`
- `closed`: Đầu mút thuộc nhóm: trái hay phải (một trong `left`, `right`); ví dụ `closed=left`
- `close-last`: Nhóm ở biên lấy cả hai đầu mút; ví dụ `close-last=true`
- `at`: Chỗ đang xét: giá trị cần tính pmf, cdf, sf; đỉnh của tam giác; hoặc điểm đặt nhãn; ví dụ `at=3`
- `relative-freqs`: Tần số tương đối của từng nhóm; ví dụ `relative-freqs={0.4, 0.6}`
- `n`: Số phần tử hoặc số phép thử; ví dụ `n=5`
- `cumulative-freqs`: Tần số tích lũy của từng nhóm; ví dụ `cumulative-freqs={5, 13}`
- `densities`: Mật độ của từng nhóm; ví dụ `densities={0.5, 0.8}`
- `midpoints`: Giá trị đại diện của từng nhóm; ví dụ `midpoints={5, 15}`
- `start`: Đầu mút trái của nhóm thứ nhất; ví dụ `start=0`
- `width`: Độ rộng của mỗi nhóm; ví dụ `width=10`
- `dataset`: Mẫu số liệu nguồn đã giải (Dataset); ví dụ `dataset=d`
- `count`: Số lượng: biến cố (2 hoặc 3), hoặc số vạch, số cung của dấu; ví dụ `count=2`
- `bin-rule`: Luật chọn số nhóm (một trong `sturges`, `rice`, `scott`, `freedman-diaconis`, `equal-count`); ví dụ `bin-rule=sturges`
- `grouped`: Mẫu ghép nhóm nguồn đã giải (Grouped); ví dụ `grouped=g`
- `view`: Kiểu hình hoặc bảng; mỗi đối tượng có danh sách riêng (một trong `histogram`, `polygon`, `ogive`, `table`); ví dụ `view=ogive`
- `by`: Đại lượng vẽ: tần số, tần số tương đối, tích lũy hoặc mật độ (một trong `frequency`, `relative`, `cumulative`, `cumulative-relative`, `density`); ví dụ `by=frequency`
- `show`: Các phần vẽ thêm, thay cho phần mặc định của đối tượng; none thì không vẽ phần nào; ví dụ `show=quartiles`
- `show-values`: Có ghi số lên hình hay không; ví dụ `show-values=true`

Kết quả: `n`, `lowers`, `uppers`, `midpoints`, `widths`, `freqs`, `relative`, `cumulative`, `densities`, `percents`, `mean`, `median`, `mode`, `modal-class`, `variance`, `sd`, `quartiles`, `deciles`, `percentiles`, `quantile`, `quartile-class`, `range`, `iqr`, `cv`, `sample-variance`, `sample-sd`, `is-contiguous`, `is-equal-width`, `steps`, `min`, `max`.

Ví dụ: Thời gian tự học của 50 học sinh

```latex
\StatSolveGrouped{id=g,
  bins={[0,10), [10,20), [20,35), [35,50), [50,80)},
  freqs={6, 14, 18, 9, 3}}
Trung bình $\overline x = \StatPrint{from=g.mean, decimals=2}$; nhóm chứa mốt: $\StatPrint{from=g.modal-class}$.

\begin{center}\StatDrawGrouped{id=g}\end{center}
```

Ví dụ: Đọc tứ phân vị trên đường tần số tích lũy

```latex
\StatSolveGrouped{id=h, bins={0, 10, 20, 30, 40}, freqs={4, 15, 11, 5}}
$Q_1, Q_2, Q_3$ lần lượt là $\StatPrint{from=h.quartiles, decimals=2}$.

\begin{center}\StatDrawGrouped{id=h, view=ogive, show=quartiles}\end{center}
```

Ví dụ: Ghép nhóm một mẫu đã đặt tên

```latex
\StatSolveDataset{id=d, data={3, 7, 8, 12, 14, 15, 21, 22, 24, 26, 29, 33}}
\StatSolveGrouped{id=k, dataset=d, start=0, width=10}
\begin{center}\StatDrawGrouped{id=k, view=table}\end{center}
```

### Bivariate: Mẫu số liệu hai biến, tương quan và hồi quy

Lệnh: `\StatSolveBivariate`, `\StatDrawBivariate`.

- `x-vals`: Danh sách giá trị biến x; ví dụ `x-vals={1, 2, 3, 4, 5, 6}`
- `y-vals`: Danh sách giá trị biến y; ví dụ `y-vals={3, 2, 5, 4, 7, 6}`
- `weights`: Trọng số hoặc tần số tương ứng với mẫu; ví dụ `weights={1, 2, 1, 3, 1}`
- `at`: Chỗ đang xét: giá trị cần tính pmf, cdf, sf; đỉnh của tam giác; hoặc điểm đặt nhãn; ví dụ `at=6`
- `x-data`: Mẫu số liệu cho biến x (Dataset); ví dụ `x-data=gio`
- `y-data`: Mẫu số liệu cho biến y (Dataset); ví dụ `y-data=diem`
- `bivariate`: Mẫu hai biến nguồn đã giải (Bivariate); ví dụ `bivariate=b`
- `x-map`: Phép biến đổi của x; ví dụ `x-map=2x + 1`
- `y-map`: Phép biến đổi của y; ví dụ `y-map=y/10`
- `view`: Kiểu hình hoặc bảng; mỗi đối tượng có danh sách riêng (một trong `scatter`, `regression`); ví dụ `view=variation-table`
- `show`: Các phần vẽ thêm, thay cho phần mặc định của đối tượng; none thì không vẽ phần nào; ví dụ `show={equation, residuals, mean}`

Kết quả: `n`, `mean-x`, `mean-y`, `var-x`, `var-y`, `sd-x`, `sd-y`, `covariance`, `corr`, `slope`, `intercept`, `predicted`, `residuals`, `x-vals`, `y-vals`, `sum-x`, `sum-squares-x`, `sample-covariance`, `r-squared`, `equation`, `steps`, `sample-var-x`, `sample-var-y`, `sample-sd-x`, `sample-sd-y`.

Ví dụ: Đường hồi quy của số giờ học và điểm

```latex
\StatSolveDataset{id=gio, data={1, 2, 3, 4, 5}}
\StatSolveDataset{id=diem, data={2.1, 3.9, 6.2, 7.8, 10.1}}
\StatSolveBivariate{id=c, x-data=gio, y-data=diem, at=6}
$y = \StatPrint{from=c.slope, decimals=2}\,x + \StatPrint{from=c.intercept, decimals=2}$, hệ số tương quan $r \approx \StatPrint{from=c.corr, decimals=3}$, dự báo tại $x=6$: $\StatPrint{from=c.predicted, decimals=2}$.

\begin{center}\StatDrawBivariate{id=c}\end{center}
```

Ví dụ: Phần dư và điểm trung bình

```latex
\StatSolveBivariate{id=b, x-vals={1, 2, 3, 4, 5, 6}, y-vals={3, 2, 5, 4, 7, 6}}
\begin{center}\StatDrawBivariate{id=b, show={equation, residuals, mean}}\end{center}
```

### Contingency: Bảng tần số hai chiều

Lệnh: `\StatSolveContingency`, `\StatDrawContingency`.

- `counts`: bảng tần số, mỗi hàng cách nhau bởi dấu chấm phẩy; ví dụ `counts={18, 12; 24, 6}`
- `row-labels`: Nhãn hiển thị của các hàng; ví dụ `row-labels={Nam, Nữ}`
- `col-labels`: Nhãn hiển thị của các cột; ví dụ `col-labels={Đạt, Chưa đạt}`
- `given`: Biến cố điều kiện; ví dụ `given=Nữ`
- `view`: Kiểu hình hoặc bảng; mỗi đối tượng có danh sách riêng (một trong `table`, `bars`); ví dụ `view=bars`
- `show-values`: Có ghi số lên hình hay không; ví dụ `show-values=true`

Kết quả: `total` tổng số quan sát; `cells` tần số từng ô; `row-totals` tổng từng hàng; `col-totals` tổng từng cột; `expected` tần số kỳ vọng nếu hai biến độc lập; `row-profile` tỉ lệ của từng ô trong hàng; `col-profile` tỉ lệ của từng ô trong cột; `slice` phân phối của hàng hoặc cột ghi ở given; `chi-square` giá trị khi bình phương; `cramers-v` hệ số Cramér; `steps` công thức đã thế số; `cell-probs` tỉ lệ của từng ô trong cả bảng.

Ví dụ: Kết quả thi theo giới tính

```latex
\StatSolveContingency{id=t, counts={18, 12; 24, 6},
  row-labels={Nam, Nữ}, col-labels={Đạt, Chưa đạt}, given=Nữ}
Trong các bạn nữ, tỉ lệ đạt và chưa đạt là $\StatPrint{from=t.slice}$; $\chi^2 = \StatPrint{from=t.chi-square, decimals=2}$.

\begin{center}\StatDrawContingency{id=t}\par\medskip\StatDrawContingency{id=t, view=bars}\end{center}
```

### Series: Một hoặc nhiều dãy số liệu theo thời gian hay nhóm

Lệnh: `\StatSolveSeries`, `\StatDrawSeries`.

- `values`: Danh sách giá trị tham số khi vẽ họ đường; ví dụ `values={120, 150, 135, 180}`
- `labels`: Nhãn các điểm: true, false, hoặc danh sách chữ; ví dụ `labels={2021, 2022, 2023, 2024}`
- `columns`: Nhiều dãy số, cách nhau bởi dấu chấm phẩy; ví dụ `columns={30, 34, 40}`
- `row-labels`: Nhãn hiển thị của các hàng; ví dụ `row-labels={Lớp 10}`
- `series`: Dãy số liệu nguồn đã giải (Series); ví dụ `series=s`
- `op`: Phép toán cần thực hiện (một trong `append`, `slice`, `concat`, `pick`); ví dụ `op=add`
- `with`: Đối tượng, số liệu hoặc nhãn dùng cùng phép toán op; ví dụ `with={d1, d2}`
- `view`: Kiểu hình hoặc bảng; mỗi đối tượng có danh sách riêng (một trong `lines`, `bars`, `stacked`, `table`); ví dụ `view=bars`
- `show-values`: Có ghi số lên hình hay không; ví dụ `show-values=true`

Kết quả: `values` số liệu của từng dãy; `labels` các nhãn; `growth` mức tăng so với kỳ trước; `growth-rate` tốc độ tăng so với kỳ trước; `mean` trung bình từng dãy; `total` tổng từng dãy; `average-growth-rate` tốc độ tăng trung bình.

Ví dụ: Doanh thu bốn năm

```latex
\StatSolveSeries{id=s, values={120, 150, 135, 180}, labels={2021, 2022, 2023, 2024}}
Mức tăng từng năm: $\StatPrint{from=s.growth}$; tốc độ tăng trung bình $\StatPrint{from=s.average-growth-rate, decimals=3}$.

\begin{center}\StatDrawSeries{id=s}\end{center}
```

Ví dụ: So sánh hai dãy

```latex
\StatSolveSeries{id=a, columns={30, 34, 40}, labels={T1, T2, T3}, row-labels={Lớp 10}}
\StatSolveSeries{id=b, columns={28, 36, 33}, labels={T1, T2, T3}, row-labels={Lớp 11}}
\StatSolveSeries{id=u, series=a, op=append, with=b}
\begin{center}\StatDrawSeries{id=u, view=bars}\qquad\StatDrawSeries{id=u, view=stacked}\end{center}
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
