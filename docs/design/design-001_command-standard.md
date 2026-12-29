# Design 001. Chuẩn lệnh mới của `TeX-Compute Library`

> **Ngày:** 28/12/2026 · **Trạng thái:** **đã duyệt** ngày 29/12/2026, gồm năm đề nghị ở mục 11. Lõi và toàn bộ `fastgeo` đã viết xong trên nhánh làm việc; chưa gộp `main`, chờ duyệt theo [review-020](../reviews/review-020_fastgeo-ban-duyet.md). Đã có gì, chưa có gì: [bảng tiến độ](design-001/tien-do.md).
> **Căn cứ:** [review-019](../reviews/review-019_command-coverage.md), mục 5, 8, 9, 10. Khi được duyệt, bản này thay phần luật khóa và đối tượng của chuẩn cũ (`design-001` ở kho `TeX-Docs-v2`).

Đi kèm:

- [Bảng từng gói](design-001/goi/README.md): chín tệp, mỗi tệp liệt kê mọi lệnh, khóa, giá trị, trường của gói cũ và gói hiện nay, kèm chỗ trong chuẩn mới và cột *Bạn quyết*. Trang đầu gom riêng mọi thứ đề nghị bỏ.
- [Phụ lục B](design-001/phu-luc-b_doi-tuong.md): mọi đối tượng, kiểu nhập, trường, khóa của chuẩn mới.
- Nguồn máy đọc: [`doi-tuong.toml`](design-001/doi-tuong.toml), [`khoa.tsv`](design-001/khoa.tsv), [`khoa-ve.tsv`](design-001/khoa-ve.tsv), [`cach-viet-moi.txt`](design-001/cach-viet-moi.txt). [`kiem.py`](design-001/kiem.py) kiểm chúng khớp nhau rồi sinh các bảng và phụ lục B. Phần viết tay của bảng từng gói ở `goi/*.map`.

## 1. Tóm tắt

Khôi phục chức năng của gói cũ, viết theo một cách duy nhất. Bốn thay đổi lớn:

1. **Tham số là đối tượng thì viết bằng đối tượng.** Trục đối xứng là một đường thẳng, không phải ba con số.
2. **Mỗi cách nhập có một bộ khóa rõ ràng.** Thiếu hoặc thừa khóa thì báo lỗi, không đoán.
3. **Nhiều lệnh vẽ ghép được vào một hình**, kể cả từ các gói khác nhau.
4. **Không gì biến mất trong im lặng.** Muốn bỏ một lệnh, khóa, giá trị hay trường phải có chữ *bỏ* của chủ dự án.

| | Hiện nay | Chuẩn mới |
| :--- | ---: | ---: |
| Đối tượng (không kể gói mẫu) | 49 | 79 |
| Trường kết quả | 302 | 809 |
| Khóa vẽ, ngoài `theme` và `style` | 6 | 36 |
| Trong 743 lệnh cũ | 71 đủ, 138 một phần | 629 có cách viết mới, 45 đã có cách khác thay, 69 đề nghị bỏ |

## 2. Một ví dụ đủ

Tam giác, đường cao và ảnh của đỉnh A qua đường thẳng BC:

```tex
\GeoSolveTriangle{id=T, points={A = (0, 4), B = (-2, 0), C = (4, 0)}}
\GeoSolveLine{id=h, through=A, perpendicular-to={B, C}}
\GeoSolvePoint{id=H, foot-of=A, onto={B, C}}
\GeoSolveCircle{id=O, triangle=T, which=circumcircle}
\GeoSolveTransform{id=s, kind=line-reflection, object=A, axis={B, C}}

Trực tâm là $\GeoPrint{from=T.orthocenter}$, ảnh của $A$ là $\GeoPrint{from=s.image}$.

\begin{TCFigure}[grid]
  \GeoDrawCircle{id=O}
  \GeoDrawTriangle{id=T, labels}
  \GeoDrawLine{id=h, extent=line}
  \GeoDrawMark{kind=right-angle, points={A, H, C}}
\end{TCFigure}
```

Hiện nay không viết được bài này: không dựng được đường cao, không vẽ chung được các hình, và trục phải đổi ra hệ số bằng tay.

## 3. Lệnh

### 3.1. Dạng lệnh

| Lệnh | Việc |
| :--- | :--- |
| `\<P>Define<X>{id, …}` | Khai đối tượng, kiểm dữ kiện |
| `\<P>Solve<X>{id, …}` | Tính mọi trường. Có khóa nhập thì tự `Define` trước |
| `\<P>Draw<X>{id, …}` | Vẽ. **Mới:** có khóa nhập thì tự `Define` và `Solve` trước; khi đó không cần `id` |
| `\<P>Setup`, `Scope`, `Val`, `Get`, `Print`, `Clear`, `Show` | Giữ nguyên |
| `\<P>Export{id, file, format}` | **Làm thật:** ghi ra tệp `json`, `csv` hoặc `tikz` |
| `\begin{TCFigure}[…]` | **Mới:** một hình chung cho mọi gói |
| `\TCIf{id.trường}{đúng}{sai}` | **Mới:** rẽ nhánh theo một trường đúng/sai |

Tiền tố giữ nguyên: `Geo`, `Calc`, `Graph`, `LP`, `Prob`, `Seq`, `Set`, `Stat`, `Trig`.

`\TCIf` là ngoại lệ thứ hai của luật "một đối số", sau `\<P>Val`. Lý do: hai nhánh là văn bản, không phải tùy chọn.

### 3.2. Viết một đối tượng ở chỗ cần đối tượng

Khóa kiểu `obj<Line>`, `obj<Point>`… nhận bốn cách viết:

| Cách viết | Ví dụ | Nghĩa |
| :--- | :--- | :--- |
| Tên | `axis=d` | đối tượng đã khai |
| Trường của đối tượng | `center=T.incenter` | tâm nội tiếp của tam giác `T` |
| Dựng nhanh từ điểm | `axis={B, C}` | đường thẳng qua `B`, `C` |
| Giá trị trực tiếp | `axis={x - 2y + 2 = 0}`, `object={(3, 0)}` | phương trình, tọa độ |

- Mẫu trên web, trong tài liệu và bản duyệt phải có **cả hai cách**: gọi theo tên (`points={B, C}`) và viết thẳng giá trị (`points={(-2, -1), (4, 3)}`), cho cùng kết quả.
- Sai loại thì báo `wrong-type`, nói rõ cần gì và nhận được gì.
- Tên chưa khai thì báo `unknown-id`, kèm tên gần đúng.
- `points={A = (0, 4), B = (-2, 0)}` khai luôn các điểm `A`, `B` để dùng tiếp.
- Khóa nhận số cũng nhận trường của đối tượng: `radius=O.radius`.
- Đối tượng nguồn đổi sau đó thì kết quả đã tính **không** tự đổi; muốn đổi thì gọi lại lệnh.

### 3.3. Kiểu nhập

Mỗi đối tượng khai danh sách **kiểu nhập**. Một kiểu gồm khóa phải có và khóa có thể thêm. Ví dụ `Circle`:

| Kiểu | Phải có | Có thể thêm |
| :--- | :--- | :--- |
| tâm và bán kính | `center`, `radius` | |
| tâm và một điểm | `center`, `through` | |
| ba điểm | `points` | |
| đường kính | `diameter` | |
| gắn với tam giác | `triangle`, `which` | `at` |
| tiếp xúc | `tangent-to` | `through`, `index` |

- Bộ khóa đã viết phải khớp **đúng một** kiểu. Không khớp thì báo lỗi và in các kiểu hợp lệ.
- Đối tượng có khóa `kind` hoặc `op` thì giá trị của khóa ấy chọn kiểu nhập. Ở đó khóa này là bắt buộc, không có giá trị ngầm.

Nhờ vậy, `\GeoSolveTransform` thiếu `axis` sẽ báo lỗi, không còn lặng lẽ thành phép khác. `Curve` có `x-expr`, `y-expr` cũng không còn đòi thêm `eq`.

### 3.4. Phép biến hình, trước và sau

| Phép | Hiện nay | Chuẩn mới |
| :--- | :--- | :--- |
| Tịnh tiến | `geo-params={3, 4}` | `kind=translation, object=M, vector={(3, 4)}` |
| Quay | `kind=rotate, geo-params=60` | `kind=rotation, object=M, center=I, angle=60` |
| Đối xứng trục | `kind=reflect, geo-params={1, -2, 2}` | `kind=line-reflection, object=M, axis=d` |
| Đối xứng tâm | `kind=reflect`, không có `geo-params` | `kind=point-reflection, object=M, center=I` |
| Vị tự | `kind=homothety, geo-params=5/2` | `kind=homothety, object=M, center=I, ratio=5/2` |
| Đối xứng trượt, xoắn, nghịch đảo | không có | `glide-reflection`, `spiral`, `inversion` |

`object` nhận điểm, đường, đường tròn, tam giác, đa giác, conic. Trường `image` là một đối tượng cùng loại, dùng tiếp được: `object=s.image` ở phép biến hình sau, hoặc `\GeoDrawTriangle{id=s.image}` (khóa `id` của lệnh `Draw` nhận cả trường là đối tượng). Riêng nghịch đảo có thể biến đường thành đường tròn; khi đó `image` mang loại mới.

## 4. Khóa

1. **Một tên, một nghĩa** trong cả thư viện. Nghĩa ghi ở `khoa.tsv`.
2. **Cấm khóa đổi nghĩa theo khóa khác**, như `geo-params`.
3. **Một ý, một tên.** Cận là `lower`, `upper` ở mọi gói. Khoảng đang xét là `domain`. Chỗ cần tính là `at`. Ngưỡng là `threshold`.
4. **Danh sách giá trị khai riêng cho từng đối tượng.** `kind` của `Transform` chỉ có các phép biến hình. Giá trị nào khai thì phải làm được.
5. **Một cách viết cặp:** `tên: giá trị`, cách nhau bởi dấu phẩy; hàng của bảng cách nhau bởi dấu chấm phẩy. Hiện nay có chỗ viết `x/p`, có chỗ `tên:số`. Dấu `/` chỉ còn là phân số, trừ cây xác suất dùng `cha/con`.
6. Không giới hạn cứng số khóa hay số trường. Đối tượng lớn thì chia theo kiểu nhập.

Các khóa phải đổi tên ghi ở mục 9.

## 5. Hình

### 5.1. Ghép hình

- Ngoài `TCFigure`, mỗi lệnh `Draw` ra một hình như hiện nay.
- Trong `TCFigure`, các lệnh `Draw` vẽ chung một hệ trục, theo thứ tự viết. Gói nào cũng vào chung được: đồ thị của `fastfunc` cùng điểm của `fastgeo`.
- Khung nhìn tự tính để chứa hết các đối tượng. Muốn đặt tay thì dùng `window`.
- Mỗi điểm đã khai là một tọa độ TikZ cùng tên, nên thêm được nét vẽ riêng: `\draw (A) -- (H);`.

### 5.2. Khóa vẽ

| Nhóm | Khóa |
| :--- | :--- |
| Khung, đặt ở `TCFigure` | `window`, `figure-width`, `figure-height`, `grid`, `axes`, `ticks`, `axis-labels`, `title`, `legend`, `padding`, `fit` (đối tượng quyết định khung; `focus` đã là tiêu điểm của conic), `camera` (góc nhìn không gian) |
| Chung cho mọi lệnh `Draw` | `labels`, `show`, `highlight`, `fill`, `show-values`, `draw-step` |
| Chọn kiểu hình | `view`: ví dụ `histogram`, `polygon`, `ogive`; hoặc `graph`, `variation-table`, `sign-table` |
| Riêng | theo từng đối tượng, ở phụ lục B |

Màu, nét và cỡ chữ vẫn chỉ đi qua `theme` và `style`. Hình mặc định của các lệnh đang có **không đổi**; khóa mới chỉ thêm lựa chọn. Hình sai toán ở review-019 (M-03) là ngoại lệ, sẽ gửi ảnh trước và sau để bạn duyệt.

## 6. Đối tượng thuộc gói nào

- **Thêm:** `fastgeo` có `Sphere` (tách khỏi `Solid`), `Arc`, `Plane`, `Measure`, `Relation`, `Theorem`, `Mark`, `Locus`. `fastfunc` có `Condition`, `Surface`. Các gói khác xem phụ lục B.
- **Tách:** `Tree` của `fastgraph` đang ôm cả chu trình Euler, Hamilton và tô màu, nay thành `Tree`, `Circuit`, `Coloring`. `Path` tách phần luồng và ghép cặp thành `Flow`, `Matching`.
- **Chuyển:** biến ngẫu nhiên chỉ ở `fastprob`. `RV` của `faststat` trùng việc, bỏ và thay bằng `Distribution`, `RV` của `fastprob`.
- **Gộp:** hồi quy hai biến ra khỏi `Contingency`, thành `Bivariate`.
- **Giữ song song:** `Triangle` có ở `fasttrig` (giải tam giác từ cạnh, góc) và `fastgeo` (dựng hình có tọa độ). Khóa `sides`, `angles` viết như nhau.

## 7. Luật và cách kiểm

Giữ mọi luật cũ không nêu ở đây. Các luật sửa hoặc thêm:

| Mã | Luật | Máy kiểm bằng |
| :--- | :--- | :--- |
| K5 | Một khóa một nghĩa; giá trị lựa chọn khai theo đối tượng | bảng khóa; giá trị khai mà không có mã thì lỗi |
| K9 | Bộ khóa phải khớp đúng một kiểu nhập; hai kiểu của một đối tượng không được lẫn nhau | `kiem.py`; test cho từng kiểu |
| K10 | Tham số là đối tượng toán học thì có kiểu `obj<…>` | người duyệt; test sai loại cho từng khóa `obj` |
| O2 | `Draw` đọc trường của mình và của đối tượng nó tham chiếu | `check.py` |
| O4 | Mỗi trường, **khóa, giá trị và kiểu nhập** có ít nhất một test | `check.py` |
| H8 | Mọi lệnh `Draw` chạy được cả trong và ngoài `TCFigure` | test sinh tự động |
| C1 | Không lệnh, khóa, giá trị, trường nào biến mất khi sổ lệnh chưa ghi *đã bỏ, chủ dự án duyệt* | CI so sổ lệnh với bản ở `main` |
| C2 | Mỗi mục trong sổ có mẫu trên web, gồm một mẫu lỗi cố ý cho mỗi đối tượng; khóa nhận đối tượng thì mẫu có cả cách gọi tên và cách viết thẳng | `guide.py check`; CI so kết quả hai cách |
| C3 | Chức năng khôi phục phải khớp gói cũ trên cùng đầu vào; lệch thì ghi lý do | `legacy.py` trên CI |

Trong `TeX-Compute Library/AGENTS.md`, câu "không làm được thì bỏ" đổi thành: "không làm được thì ghi *chưa có* vào sổ lệnh và báo chủ dự án".

`doi-tuong.toml` và `khoa.tsv` sẽ thành sổ lệnh thật: `package.toml` và `keys.toml` của các gói chuyển sang đúng cấu trúc này, còn README, web và test đọc từ đó.

## 8. Thứ tự làm

1. **Lõi:** kiểu nhập, khóa `obj`, `TCFigure`, `TCIf`, khóa vẽ chung, `Export`.
2. **Thử trên một lát mỏng:** `Point`, `Line`, `Circle`, `Triangle`, `Transform`, `Mark` của `fastgeo`, đủ để chạy ví dụ ở mục 2. **Dừng lại để bạn xem hình và cách viết thật.** Sai ở đây thì chỉ phải sửa một chỗ.
3. Phần còn lại của `fastgeo`, rồi `fastfunc`, `faststat`, rồi sáu gói kia.

Trang Danh mục lệnh trên web làm cùng bước 1, để từ bước 2 trở đi bạn thấy từng ô chuyển từ *chưa có* sang *đạt*.

## 9. Khóa đang dùng sẽ đổi

Khóa cũ không chạy song song. Gặp khóa cũ, gói báo lỗi kèm tên mới. Ví dụ, Atlas, demo và kiểu sách trong kho sửa cùng lúc.

| Hiện nay | Chuẩn mới |
| :--- | :--- |
| `geo-params` | `vector`, `angle`, `ratio`, `axis`; ở `Conic` là `semi-axes` |
| `target-obj` | `object` |
| `center-3d` | `center`, điểm có ba tọa độ |
| `func` | `function` |
| `range-spec`, `t-range` | `domain` |
| `lower-bound`, `upper-bound`, `lo`, `hi` | `lower`, `upper` |
| `eval-at` | `at` |
| `init-point` | `initial` |
| `target-node` | `target` |
| `target` của `Sum` | `threshold` |
| `domain=integer` của `Objective` | `integer` |
| `points` của `Region` | `test-points` |
| `parts` của `Count` | `sizes` |
| `order` của `Newton` | `descending` |
| `draw`, `pop`, `success` | `draws`, `population`, `successes` |
| `event-probs`, `probs`, `dist` | `probabilities` |
| `sets` của `IncExc`, `Venn` | `counts` |
| `sum` của `RV` | `copies` |
| `rows`, `cols` của `Table` | `row-labels`, `col-labels` |
| `mutually-exclusive` | `exclusive` |
| `universe-set` | `universe` |
| `param` của `Function`, `RealSet` | `params`; tìm điều kiện thì dùng đối tượng `Condition` |
| `count` của `Events`, `ask` của `Tree` | bỏ: suy ra từ các khóa khác |
| `step`, `values` khi vẽ | `draw-step`, `param-values` |
| `show-projections`, `beamer` | giá trị `projections` của `show`; khóa `overlay` |

Một số trường cũng chuyển chỗ, ví dụ `distance` và `midpoint` của `Point` sang `Measure` và kiểu nhập `midpoint-of`; `max-flow` của `Path` sang `Flow`.

## 10. Phần đã kiểm và phần chưa

**Đã kiểm bằng `kiem.py`:** 743 lệnh, 2148 khóa (đếm theo từng họ), 730 giá trị, 622 trường của gói cũ và mọi đối tượng, khóa, trường của gói hiện nay đều có một dòng; khóa, giá trị, trường viết trong bảng đều có trong sổ; mọi lời gọi `Define`, `Solve` khớp một kiểu nhập; không đối tượng nào có hai kiểu nhập lẫn nhau.

**Chưa chắc:**

- Bản này chưa chạy trong TeX. Khó nhất ở lõi là khung nhìn tự tính của `TCFigure`: phải biết cỡ mọi đối tượng trước khi vẽ. Bước 2 ở mục 8 là để thử chỗ này.
- Máy kiểm được *có dòng hay không* và *viết đúng chuẩn hay không*, không kiểm được *đúng nghĩa hay không*. Nghĩa do tôi đọc và ghép; bạn thấy dòng nào sai thì ghi vào cột *Bạn quyết*.
- Danh sách khóa, giá trị, trường trích bằng máy từ mã, tài liệu và bài test cũ. Chỗ mã cũ đọc khóa theo cách khác thường có thể còn sót. Khi làm từng gói sẽ chạy lại mọi bài test cũ để bắt phần này.
- Vài chức năng cũ có thể không giữ được độ chính xác hoặc tốc độ theo luật mới, như tìm quỹ tích và tối ưu. Khi đó tôi ghi *chưa có* và báo bạn, không tự bỏ.

## 11. Điều cần bạn quyết

| | Câu hỏi | Tôi đề nghị |
| :---: | :--- | :--- |
| 1 | Đổi tên khóa dứt điểm, không giữ khóa cũ chạy song song? | Có. Hai cách viết cùng tồn tại sẽ lại gây lẫn |
| 2 | Bỏ `RV` của `faststat`, dùng `fastprob`? | Có |
| 3 | Bỏ những gì gom ở trang đầu của [bảng từng gói](design-001/goi/README.md)? Gồm 69 lệnh và các khóa, giá trị, trường không còn cần | Có. Dòng nào bạn cần thì ghi `giữ` |
| 4 | Lời giải từng bước, bảng, đề thi đặt ở đâu? | Khôi phục lời giải thành trường `steps`, bảng thành `view=table`. Riêng câu đúng/sai, trả lời ngắn và khung trình bày để cho kiểu sách |
| 5 | Làm lát mỏng ở mục 8 trước khi làm rộng? | Có |
