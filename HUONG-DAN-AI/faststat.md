# faststat: Thống kê mô tả, dữ liệu ghép nhóm, hồi quy, bảng hai chiều và dãy số liệu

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
- Kết quả giữ dạng đúng: phân số, căn, số pi. Muốn số thập phân thì ghi `decimals=2` và dùng dấu `\approx`.
- Khóa cần một đối tượng khác thì nhận tên đã khai (`id`) hoặc giá trị viết thẳng. Dùng lại từ hai lần trở lên thì khai trước rồi gọi tên.
- Trường đúng/sai: `$\StatPrint{from=TÊN.trường}$` in ra "đúng" hoặc "sai". Muốn tự chọn chữ: `\TCIf{TÊN.trường}{chữ khi đúng}{chữ khi sai}`.
- Trường là từ tiếng Anh (`none`, `increasing`, `unique`...): `\StatPrint{from=TÊN.trường}` in ra tiếng Việt (vô nghiệm, đồng biến, nghiệm duy nhất...). `\StatVal{TÊN.trường}` cho từ gốc, dùng để so sánh.
- Trường là chữ thì lấy bằng `\StatVal{TÊN.trường}`, đặt ngoài công thức.
- Đặt chung cho cả tài liệu: `\StatSetup{decimals=2}`. Đổi màu hình: `\TCTheme{name=sgk-vietnam}`; in đen trắng: `\TCTheme{mode=bw}`.

## 3. Chọn đối tượng

- **Dataset**: Mẫu số liệu không ghép nhóm: số liệu đặc trưng, giá trị ngoại lệ, phép biến đổi mẫu và bảy kiểu hình.
- **Grouped**: Mẫu số liệu ghép nhóm: trung bình, trung vị, mốt, tứ phân vị nội suy; biểu đồ tần số, đa giác tần số và đường tích lũy.
- **Bivariate**: Mẫu hai biến: hiệp phương sai, hệ số tương quan, đường hồi quy, giá trị dự báo, phần dư và biểu đồ phân tán.
- **Contingency**: Bảng tần số hai chiều: tổng hàng, tổng cột, tần số kỳ vọng, tỉ lệ theo hàng, theo cột và khi bình phương.
- **Series**: Số liệu theo thời gian hoặc theo nhãn, một hay nhiều dãy: mức tăng, tốc độ tăng, trung bình; hình đường, cột, cột chồng và bảng.

## 4. Từng đối tượng

### Dataset: Mẫu số liệu một biến, số hoặc phân loại

Lệnh: `\StatSolveDataset`, `\StatDrawDataset`.

Khai một trong các cách:

- `data={12, 15, 15, 18, 20}`: số liệu liệt kê
- `data={5, 6, 7}, weights={4, 9, 12}`: mỗi giá trị kèm số lần
- `freq-table={5: 3, 6: 7, 8: 2}`: bảng tần số; giá trị nhận cả chữ, ví dụ {Đi bộ: 8, Xe đạp: 15}
- `relative-table={5: 0.3, 6: 0.7}, n=20`: bảng tần số tương đối
- `cumulative={1: 3, 2: 7, 4: 10}`: bảng tần số tích lũy
- `lower=1, upper=9, step-size=2`: các số cách đều
- `table={ten, diem; An, 7; Bình, 8}, column=diem`: lấy một cột của bảng; dòng đầu là tên cột
- `dataset=d, op=trim-outliers`: mẫu mới từ mẫu d: bỏ giá trị ngoại lệ
- `dataset=d, op=filter, where={x >= 20}`: giữ các giá trị thỏa điều kiện trên x
- `dataset=d, op=linear, linear={2x + 1}`: đổi mỗi giá trị theo công thức bậc nhất; op=map, expr={x^2} là công thức bất kì
- `dataset=d, op=top, sizes=3`: ba giá trị lớn nhất
- `dataset=d, op=append, with={1, 2}`: thêm số liệu; op=merge, with=x là gộp với mẫu khác
- `dataset=d, op=slice, where=2..4`: lấy các số liệu từ thứ 2 đến thứ 4
- `grouped=g`: mẫu gồm các giá trị giữa của một bảng ghép nhóm

`op` nhận: `filter`, `slice`, `sort`, `map`, `linear`, `center`, `standardize`, `min-max`, `trim`, `trim-outliers`, `top`, `merge`, `append`, `expand`, `round`.

`sort` nhận: `none`, `ascending`, `descending`, `most-frequent`, `least-frequent`, `alphabetical`.

`quantile-method` nhận: `school`, `inclusive`, `exclusive`.

`outlier-method` nhận: `iqr`, `z-score`.

`pick` nhận: `highest`, `lowest`, `most-frequent`, `least-frequent`.

Thêm vào lệnh vẽ:

- `view`: Kiểu hình hoặc bảng; mỗi đối tượng có danh sách riêng (một trong `bars`, `pie`, `box`, `points`, `ogive`, `cdf`, `table`); ví dụ `view=table`
- `by`: Đại lượng vẽ: tần số, tần số tương đối, tích lũy, mật độ; hoặc tiền lãi, tiền trả, tổng tiền (một trong `frequency`, `relative`, `cumulative`, `cumulative-relative`); ví dụ `by=frequency`

Kết quả: `n` cỡ mẫu; `values` các giá trị khác nhau, đã xếp; `freqs` tần số của từng giá trị; `relative` tần số tương đối của từng giá trị; `cumulative` tần số tích lũy; `mean` số trung bình; `median` trung vị; `modes` các mốt; không xác định khi mọi tần số bằng nhau; `variance` phương sai, chia cho n; `sample-variance` phương sai hiệu chỉnh, chia cho n - 1; `sd` độ lệch chuẩn; `cv` hệ số biến thiên; `quartiles` ba tứ phân vị; `deciles` chín thập phân vị; `percentiles` 99 bách phân vị; `quantile` phân vị ở mức ghi tại at; `trimmed-mean` trung bình sau khi cắt hai đầu, có khi dùng op=trim; `fences` hai ngưỡng ngoại lệ; `outliers` các giá trị ngoại lệ; `count-at` số số liệu không vượt quá at; `freq-at` tần số của giá trị at; `sum` tổng; `sum-squares` tổng bình phương; `sum-dev-squares` tổng bình phương độ lệch; `min` giá trị nhỏ nhất; `max` giá trị lớn nhất; `range` khoảng biến thiên; `iqr` khoảng tứ phân vị; `mean-abs-dev` độ lệch tuyệt đối trung bình; `geometric-mean` trung bình nhân; `harmonic-mean` trung bình điều hòa; `skewness` độ lệch của phân phối; `kurtosis` độ nhọn của phân phối; `standard-error` sai số chuẩn của số trung bình; `quartile-coefficient` hệ số tứ phân vị; `sample-sd` độ lệch chuẩn hiệu chỉnh; `sample-cv` hệ số biến thiên theo độ lệch chuẩn hiệu chỉnh; `outlier-count` số số liệu ngoại lệ; `steps` công thức đã thế số; `median-abs-dev` trung vị của độ lệch tuyệt đối quanh trung vị.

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

Ví dụ: Lời giải từng bước

```latex
\StatSolveDataset{id=s, data={2, 4, 4, 6}}
\StatPrint{from=s.steps}
```

### Grouped: Mẫu số liệu ghép nhóm

Lệnh: `\StatSolveGrouped`, `\StatDrawGrouped`.

Khai một trong các cách:

- `bins={0, 10, 20, 30, 40}, freqs={4, 15, 11, 5}`: các đầu mút của nhóm và tần số
- `bins={0, 10, 20}, relative-freqs={0.4, 0.6}, n=50`: tần số tương đối
- `bins={0, 10, 20}, cumulative-freqs={4, 10}`: tần số tích lũy
- `bins={0, 10, 20}, densities={0.05, 0.05}, n=40`: mật độ
- `midpoints={5, 15, 25}, freqs={2, 6, 1}`: các giá trị giữa
- `start=0, width=10, freqs={4, 15, 11, 5}`: các nhóm rộng bằng nhau
- `dataset=d, start=0, width=20`: ghép nhóm một mẫu; hoặc cho bins, count, bin-rule=sturges
- `grouped=g, bins={0, 20, 40}`: gộp lại các nhóm

`closed` nhận: `left`, `right`.

`bin-rule` nhận: `sturges`, `rice`, `scott`, `freedman-diaconis`, `equal-count`.

Thêm vào lệnh vẽ:

- `by`: Đại lượng vẽ: tần số, tần số tương đối, tích lũy, mật độ; hoặc tiền lãi, tiền trả, tổng tiền (một trong `frequency`, `relative`, `cumulative`, `cumulative-relative`, `density`); ví dụ `by=frequency`

Kết quả: `n` cỡ mẫu; `lowers` đầu mút trái của từng nhóm; `uppers` đầu mút phải của từng nhóm; `midpoints` giá trị đại diện của từng nhóm; `widths` độ dài từng nhóm; `freqs` tần số từng nhóm; `relative` tần số tương đối; `cumulative` tần số tích lũy; `densities` mật độ tần số: tần số chia cho độ dài nhóm; `percents` phần trăm của từng nhóm; `mean` số trung bình; `median` trung vị; `mode` mốt, nội suy trong nhóm chứa mốt; `modal-class` nhóm chứa mốt: nhóm có mật độ tần số cao nhất; `variance` phương sai, chia cho n; `sd` độ lệch chuẩn; `quartiles` ba tứ phân vị; `deciles` chín thập phân vị; `percentiles` 99 bách phân vị; `quantile` phân vị ở mức ghi tại at; `quartile-class` ba nhóm chứa tứ phân vị; `range` khoảng biến thiên; `iqr` khoảng tứ phân vị; `cv` hệ số biến thiên; `sample-variance` phương sai hiệu chỉnh, chia cho n - 1; `sample-sd` độ lệch chuẩn hiệu chỉnh; `is-contiguous` các nhóm có liền nhau không; `is-equal-width` các nhóm có dài bằng nhau không; `steps` công thức đã thế số; `min` đầu mút trái của nhóm đầu; `max` đầu mút phải của nhóm cuối.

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

Khai một trong các cách:

- `x-vals={1, 2, 3, 4, 5}, y-vals={2.1, 3.9, 6.2, 7.8, 10.1}, at=6`: hai dãy số liệu, hệ số tương quan, đường hồi quy, dự báo tại at
- `x-data=x, y-data=y`: hai mẫu đã khai
- `bivariate=b, x-map={2x + 1}, y-map={y/2}`: đổi đơn vị của hai dãy

Kết quả: `n` cỡ mẫu; `mean-x` trung bình của x; `mean-y` trung bình của y; `var-x` phương sai của x; `var-y` phương sai của y; `sd-x` độ lệch chuẩn của x; `sd-y` độ lệch chuẩn của y; `covariance` hiệp phương sai; `corr` hệ số tương quan; `slope` hệ số góc của đường hồi quy; `intercept` tung độ gốc của đường hồi quy; `predicted` giá trị dự báo tại các x ghi ở at; `residuals` phần dư của từng điểm; `x-vals` các giá trị x; `y-vals` các giá trị y; `sum-x` tổng các x; `sum-squares-x` tổng bình phương các x; `sample-covariance` hiệp phương sai hiệu chỉnh; `r-squared` hệ số xác định: bình phương hệ số tương quan; `equation` phương trình đường hồi quy; `steps` công thức đã thế số; `sample-var-x` phương sai hiệu chỉnh của x; `sample-var-y` phương sai hiệu chỉnh của y; `sample-sd-x` độ lệch chuẩn hiệu chỉnh của x; `sample-sd-y` độ lệch chuẩn hiệu chỉnh của y.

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

Ví dụ: Lời giải từng bước

```latex
\StatSolveBivariate{id=s, x-vals={1, 2, 3}, y-vals={1, 3, 2}}
\StatPrint{from=s.steps}
```

### Contingency: Bảng tần số hai chiều

Lệnh: `\StatSolveContingency`, `\StatDrawContingency`.

Khai một trong các cách:

- `counts={18, 12; 24, 6}, row-labels={Nam, Nữ}, col-labels={Thích, Không}`: bảng hai chiều; dấu chấm phẩy hết một hàng

Kết quả: `total` tổng số quan sát; `cells` tần số từng ô; `row-totals` tổng từng hàng; `col-totals` tổng từng cột; `expected` tần số kỳ vọng nếu hai biến độc lập; `row-profile` tỉ lệ của từng ô trong hàng; `col-profile` tỉ lệ của từng ô trong cột; `slice` phân phối của hàng hoặc cột ghi ở given; `chi-square` giá trị khi bình phương; `cramers-v` hệ số Cramér; `steps` công thức đã thế số; `cell-probs` tỉ lệ của từng ô trong cả bảng.

Ví dụ: Kết quả thi theo giới tính

```latex
\StatSolveContingency{id=t, counts={18, 12; 24, 6},
  row-labels={Nam, Nữ}, col-labels={Đạt, Chưa đạt}, given=Nữ}
Trong các bạn nữ, tỉ lệ đạt và chưa đạt là $\StatPrint{from=t.slice}$; $\chi^2 = \StatPrint{from=t.chi-square, decimals=2}$.

\begin{center}\StatDrawContingency{id=t}\par\medskip\StatDrawContingency{id=t, view=bars}\end{center}
```

Ví dụ: Lời giải từng bước

```latex
\StatSolveContingency{id=s, counts={18, 12; 24, 6}, row-labels={Nam, Nữ}, col-labels={Có, Không}}
\StatPrint{from=s.steps}
```

### Series: Một hoặc nhiều dãy số liệu theo thời gian hay nhóm

Lệnh: `\StatSolveSeries`, `\StatDrawSeries`.

Khai một trong các cách:

- `values={120, 150, 135, 180}, labels={2021, 2022, 2023, 2024}`: một dãy theo thời gian
- `columns={30, 34, 40; 28, 36, 33}, labels={T1, T2, T3}, row-labels={Lớp 10, Lớp 11}`: nhiều dãy, mỗi dãy một hàng
- `series=s, op=append, with=u`: thêm dãy u vào hình của s; op=slice, with={T1, T2} là lấy vài nhãn

`op` nhận: `append`, `slice`, `concat`, `pick`.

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
