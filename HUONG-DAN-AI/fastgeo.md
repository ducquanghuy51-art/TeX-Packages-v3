# fastgeo: Hình học phẳng và không gian (điểm, đường, tròn, tam giác, đa giác, conic, biến hình, khối)

Tệp này đủ để dùng gói `fastgeo`. Không cần đọc tệp nào khác trong kho.

**Người dùng:** đưa tệp này cho một AI kèm câu: *"Đọc tệp hướng dẫn này rồi viết mã LaTeX cho bài sau, chỉ trả về mã: …"*. Tự viết tay thì chép một mẫu bên dưới rồi sửa số.

**AI:** chỉ dùng lệnh, khóa và trường có trong tệp này, không tự đặt thêm. Đừng tự tính hay tự viết TikZ khi gói làm được: khai đề bài bằng `Solve`, in số bằng `Print`, vẽ bằng `Draw`. Trả về một tài liệu biên dịch được ngay. Việc gói không có thì nói thẳng là không có.

## 1. Khung tài liệu

```latex
\documentclass{article}
\usepackage{amsmath,fontspec}
\usepackage[draw]{fastgeo}
\begin{document}
% mã của bài đặt ở đây
\end{document}
```

Biên dịch bằng `lualatex`. Tệp `.sty` lấy ở https://ducquanghuy51-art.github.io/TeX-Packages-v3/tai-ve/tex-compute.zip, giải nén cạnh tài liệu.

## 2. Ba bước

| Bước | Viết | Ghi nhớ |
| :-- | :-- | :-- |
| Giải | `\GeoSolve<Đối tượng>{id=TÊN, khóa=giá trị, ...}` | không in gì ra trang; `id` tự đặt, mỗi đối tượng một tên |
| In số | `$\GeoPrint{from=TÊN.trường}$` | thêm `decimals=2` để làm tròn |
| Vẽ | `\GeoDraw<Đối tượng>{id=TÊN}` | mỗi lệnh ra một hình |

- Giá trị có dấu phẩy, dấu `=` hoặc ngoặc vuông phải bọc ngoặc nhọn: `khóa={...}`.
- Kết quả giữ dạng đúng: phân số, căn, số pi. Muốn số thập phân thì ghi `decimals=2` và dùng dấu `\approx`.
- Khóa cần một đối tượng khác thì nhận tên đã khai (`id`) hoặc giá trị viết thẳng. Dùng lại từ hai lần trở lên thì khai trước rồi gọi tên.
- Trường đúng/sai: `$\GeoPrint{from=TÊN.trường}$` in ra "đúng" hoặc "sai". Muốn tự chọn chữ: `\TCIf{TÊN.trường}{chữ khi đúng}{chữ khi sai}`.
- Trường là chữ thì lấy bằng `\GeoVal{TÊN.trường}`, đặt ngoài công thức.
- Đặt chung cho cả tài liệu: `\GeoSetup{decimals=2}`. Đổi màu hình: `\TCTheme{name=sgk-vietnam}`; in đen trắng: `\TCTheme{mode=bw}`.

## 3. Cách ghi đối tượng

Khóa nào cần điểm, đường, đường tròn, tam giác, mặt phẳng thì nhận một trong bốn cách:

| Cách | Ví dụ |
| :-- | :-- |
| Tên đã khai (nên dùng) | `points={A, B}`, `axis=d`, `circle=c` |
| Trường của đối tượng | `center=T.incenter`, `radius=T.inradius` |
| Dựng nhanh từ các điểm | đường thẳng `{B, C}`, tam giác hoặc mặt phẳng `{A, B, C}` |
| Giá trị viết thẳng | điểm `{(3, 4)}`, `{(1, 2, 3)}`; đường `{x - 2y + 2 = 0}`; đường tròn `{x^2 + y^2 = 9}` |

- Khai điểm trước, rồi gọi tên điểm ở các lệnh sau. Khai nhanh ngay trong lệnh: `points={A = (0, 4), B = (-2, 0), C = (4, 0)}`.
- Đề không cho tọa độ thì tự chọn tọa độ thuận tiện thỏa giả thiết, ví dụ đặt cạnh đáy trên trục Ox.
- Góc tính bằng độ. Bài có nhiều nghiệm thì `index=1, 2, ...` chọn nghiệm.
- Tên phân biệt chữ hoa, chữ thường: `H` và `h` là hai đối tượng.

## 4. Vẽ hình

Vẽ một đối tượng: gọi thẳng `\GeoDrawTriangle{id=T}`, hình tự có trục, nhãn, màu nền. Vẽ **từ hai đối tượng trở lên trong một hình**: đặt các lệnh `Draw` vào `TCFigure`; ở đó hình không tự có nhãn, trục, nền nên phải ghi rõ.

```latex
\GeoSolvePoint{id=A, coords={(0, 4)}}
\GeoSolvePoint{id=B, coords={(-2, 0)}}
\GeoSolvePoint{id=C, coords={(4, 0)}}
\GeoSolveTriangle{id=T, points={A, B, C}}
\GeoSolvePoint{id=H, foot-of=A, onto={B, C}}
\GeoSolveCircle{id=w, triangle=T, which=circumcircle}
Diện tích $S = \GeoPrint{from=T.area}$, bán kính $R \approx \GeoPrint{from=w.radius, decimals=2}$.

\begin{center}
\begin{TCFigure}[figure-height=6cm]
  \GeoDrawCircle{id=w}
  \GeoDrawTriangle{id=T, labels}
  \GeoDrawLine{points={A, H}, extent=segment}
  \GeoDrawPoint{id=H, labels, label-position=below}
  \GeoDrawMark{kind=right-angle, points={A, H, C}}
\end{TCFigure}
\end{center}
```

- Tùy chọn của `TCFigure`: `axes`, `grid` (hoặc `grid={1, 0.5}`: bước chính, bước phụ), `ticks=1` (hoặc `ticks={pi/2, 1}`: bước trên Ox ghi theo π, bước trên Oy), `axis-labels={$x$, $y$}`, `title={...}`, `legend={w: đường tròn, T: tam giác}`, `figure-width=8cm`, `figure-height=6cm`, `window={xmin, xmax, ymin, ymax}`, `file=tên` (ghi mã TikZ ra tệp).
- Khóa của lệnh `Draw`: `labels` (hoặc `labels={A, B, C}` để tự đặt chữ, `labels=false` để tắt), `label-position=above left`, `fill`, `extent=line|segment|ray|vector` cho `Line`, `camera=isometric|cabinet|cavalier|perspective` hoặc `camera={30, 20}` cho hình không gian; `camera={30, 20, 12}` là phối cảnh, mắt cách 12.
- Trong `TCFigure`, mỗi điểm đã khai cũng là tọa độ TikZ cùng tên, nên thêm được nét riêng: `\draw[dashed] (A) -- (H);`.
- Khóa `show` chọn các phần vẽ thêm, `show=none` là không vẽ phần nào: `Conic` có `axes, center, foci, vertices, directrices, asymptotes`; `Circle` có `center, radius, points`; `Sphere` có `center, radius, equator`; `Polygon` có `vertices, centroid`; nón và trụ có `axis, radius`; `Locus` có `direction`. Ví dụ `\GeoDrawConic{id=e, show={axes, foci}}`.
- Hình không gian: cạnh khuất tự vẽ nét đứt; `highlight={SAB, ABCD}` làm nổi các mặt; `axes` của `TCFigure` vẽ ba trục Ox, Oy, Oz.

## 5. Chọn đối tượng

- **Point**: Một điểm trong mặt phẳng: cho tọa độ, dựng hình, giao điểm hoặc tâm đặc biệt.
- **Line**: Đường thẳng qua hai điểm hoặc theo phương trình: hệ số, hệ số góc, độ dài đoạn.
- **Circle**: Đường tròn cho bằng tâm và bán kính, hoặc đi qua ba điểm: tâm, bán kính, chu vi, diện tích.
- **Arc**: Cung tròn, hình quạt, hình viên phân, hình vành khăn: độ dài, diện tích, dây cung, điểm chính giữa.
- **Triangle**: Tam giác cho bằng ba đỉnh: cạnh, góc, diện tích và bốn tâm đặc biệt.
- **Polygon**: Đa giác bất kỳ theo danh sách đỉnh, hoặc đa giác đều: diện tích, chu vi, trọng tâm, lồi hay lõm.
- **Conic**: Elip, hyperbol, parabol theo sáu cách cho: tâm sai, tiêu điểm, đường chuẩn, tiệm cận, phương trình.
- **Transform**: Ảnh của điểm, đường thẳng, đường tròn hoặc tam giác qua bảy phép biến hình, kèm hình. Chọn phép bằng khóa kind.
- **Plane**: Mặt phẳng: phương trình, pháp tuyến; viết theo điểm, đường, mặt khác hoặc mặt cầu.
- **Sphere**: Mặt cầu: tâm, bán kính, thể tích, diện tích, phương trình.
- **Solid**: Khối: tứ diện, hộp, chóp, lăng trụ, nón, trụ, đa diện lồi. Cạnh khuất tự vẽ nét đứt.
- **Measure**: Khoảng cách, góc, phương tích, độ dài tiếp tuyến giữa các đối tượng.
- **Relation**: Kiểm tra một quan hệ hình học đúng hay sai: thẳng hàng, đồng quy, song song, tiếp xúc, nằm trong.
- **Mark**: Dấu vẽ thêm lên hình: góc, góc vuông, đoạn bằng nhau, song song, độ dài, nhãn. Chỉ có lệnh vẽ.
- **Theorem**: Cấu hình nhiều điểm: Desargues, Pappus, Pascal, Newton, Miquel, Monge, Poncelet, con bướm.
- **Locus**: Điểm phụ thuộc tham số: quỹ tích, giá trị lớn nhất hoặc nhỏ nhất.

## 6. Từng đối tượng

### Point: Điểm trong mặt phẳng hoặc không gian: tọa độ, dựng hình, giao điểm, điểm đặc biệt của tam giác

Lệnh: `\GeoSolvePoint`, `\GeoDrawPoint`.

Khai một trong các cách:

- `coords={(3, 4)}`: điểm theo tọa độ
- `radius=2, angle=60, center=I`: tọa độ cực quanh I
- `midpoint-of={A, B}`: trung điểm AB
- `centroid-of={A, B, C}`: trọng tâm các điểm; thêm weights={1, 2, 3} thì thành tâm tỉ cự
- `divides={A, B}, ratio=-1/2`: điểm N trên AB có vectơ NA = -1/2 vectơ NB (âm: nằm giữa A và B)
- `on={A, B}, position=1/3`: điểm N trên AB có AN = 1/3 AB
- `on=c, position=60`: điểm trên đường tròn c ở góc 60 độ
- `parallelogram-of={A, B, C}`: đỉnh D của hình bình hành ABCD
- `foot-of=A, onto={B, C}`: chân đường vuông góc hạ từ A xuống BC (onto nhận cả tên đường)
- `meet={d, e}`: giao điểm của hai đường
- `meet={d, c}, index=2`: giao điểm thứ hai của đường và đường tròn (xếp theo x tăng dần)
- `meet={{x^2/25 + y^2/9 = 1}, {x^2 + y^2 = 16}}, index=4`: giao điểm của hai conic, hoặc conic với đường, đường tròn
- `meet={d, c}, nearest-to=A`: giao điểm gần A nhất; tương tự farthest-from=A, other-than=A, within=segment
- `triangle=T, which=orthocenter`: điểm đặc biệt của tam giác T
- `triangle=T, which=orthopole, line=d`: trực cực của đường d
- `weights={1, 2, 3}, triangle=T`: tọa độ tỉ cự đối với T; thêm system=trilinear thì là tam tuyến
- `conjugate-of=M, triangle=T, conjugate=isogonal`: điểm liên hợp của M
- `harmonic-of={B, C, I}`: điểm liên hợp điều hòa của I đối với B, C
- `pole-of=d, circle=c`: cực của đường d đối với đường tròn c
- `limit-of={c, k}`: điểm giới hạn của chùm đường tròn sinh bởi hai đường tròn không cắt nhau; index=2 là điểm thứ hai
- `similarity-of={c, k}, side=external`: tâm vị tự ngoài của hai đường tròn (internal: trong)
- `arc-midpoint-of={U, V}, circle=c, avoids-point=W`: điểm chính giữa cung UV không chứa W; luôn ghi avoids-point, vì bỏ đi thì có thể ra cung còn lại
- `random-on=c, seed=7`: điểm ngẫu nhiên trên đối tượng (seed cố định thì kết quả cố định)
- `random-in=T, seed=7`: điểm ngẫu nhiên trong đường tròn, tam giác, đa giác, elip, mặt cầu hoặc khối
- `random-box={0, 5, 0, 3}, seed=7`: điểm ngẫu nhiên trong hộp

`which=orthopole` cần thêm `line`; `which=terquem` cần thêm `at` là một điểm.

Không gian:

- `coords={(1, 2, 3)}`: điểm Oxyz; các cách khai ở phần phẳng (midpoint-of, foot-of, meet...) dùng được cho không gian
- `foot-of=A, onto=P`: hình chiếu của A lên mặt phẳng P
- `meet={{S, A}, Q}`: giao của đường SA và mặt phẳng Q
- `cylindrical={(2, 90, 3)}`: tọa độ trụ (r, góc, z)
- `spherical={(2, 90, 30)}`: tọa độ cầu (r, góc quanh Oz, góc nâng)

`which` nhận: `centroid`, `circumcenter`, `incenter`, `orthocenter`, `nine-point`, `excenter-a`, `excenter-b`, `excenter-c`, `gergonne`, `nagel`, `symmedian`, `spieker`, `mittenpunkt`, `bevan`, `de-longchamps`, `feuerbach`, `fermat-1`, `fermat-2`, `isodynamic-1`, `isodynamic-2`, `brocard-1`, `brocard-2`, `brocard-center`, `brocard-midpoint`, `schiffler`, `kosnita`, `taylor`, `musselman`, `johnson`, `soddy-inner`, `soddy-outer`, `orthopole`, `terquem`.

`within` nhận: `line`, `ray`, `segment`.

`system` nhận: `barycentric`, `trilinear`.

`conjugate` nhận: `isogonal`, `isotomic`, `cyclocevian`.

`side` nhận: `internal`, `external`.

Kết quả: `x` hoành độ; `y` tung độ; `z` cao độ; điểm trong mặt phẳng thì không có; `coords` tọa độ của điểm; `barycentric` tọa độ tỉ cự đối với tam giác ở khóa triangle, tổng bằng 1; `trilinear` khoảng cách có dấu tới ba cạnh của tam giác ở khóa triangle.

Ví dụ: Chân đường cao hạ từ A xuống BC

```latex
\GeoSolvePoint{id=A, coords={(0, 4)}}
\GeoSolvePoint{id=B, coords={(-2, 0)}}
\GeoSolvePoint{id=C, coords={(4, 0)}}
\GeoSolvePoint{id=H, foot-of=A, onto={B, C}}
Chân đường cao là $H\GeoPrint{from=H.coords}$.

\begin{center}
\begin{TCFigure}
  \GeoDrawTriangle{points={A, B, C}, labels}
  \GeoDrawLine{points={A, H}}
  \GeoDrawPoint{id=H, labels}
\end{TCFigure}
\end{center}
```

### Line: Đường thẳng, đoạn thẳng, tia và vectơ

Lệnh: `\GeoSolveLine`, `\GeoDrawLine`.

Khai một trong các cách:

- `points={A, B}`: đường thẳng AB (cũng dùng cho đoạn, tia, vectơ: chọn ở khóa extent khi vẽ)
- `eq={x - 2y + 2 = 0}`: theo phương trình
- `through=A, parallel-to=d`: qua A, song song d (nhận cả {B, C})
- `through=A, perpendicular-to={B, C}`: qua A, vuông góc BC
- `through=A, slope=1/2`: qua A, hệ số góc 1/2
- `through=A, angle=135`: qua A, nghiêng 135 độ; thêm length=3 để có đoạn dài 3
- `through=A, direction={(2, 1)}`: qua A, vectơ chỉ phương (2, 1)
- `bisects={B, A, C}`: phân giác trong của góc BAC; thêm side=external là phân giác ngoài
- `bisects={d, e}, index=2`: phân giác thứ hai của hai đường thẳng
- `midperp-of={A, B}`: trung trực của AB
- `tangent-to=c, through=P`: tiếp tuyến của c qua P; index=2 là tiếp tuyến thứ hai
- `tangent-to=c, parallel-to=d`: tiếp tuyến của c song song d
- `tangent-to={c, k}, side=external`: tiếp tuyến chung ngoài (internal: chung trong); index=2 là đường thứ hai
- `circle=c, chord-length=4, through=P`: cát tuyến qua P cắt c theo dây dài 4
- `circle=c, chord-length=4, parallel-to=d`: dây dài 4 song song d
- `circle=c, chord-length=4, angle=45`: dây dài 4 nghiêng 45 độ
- `radical-axis-of={c, k}`: trục đẳng phương của hai đường tròn
- `polar-of=P, circle=c`: đường đối cực của P
- `isogonal-of={A, M}, points={B, A, C}`: đường đẳng giác của AM trong góc BAC
- `triangle=T, which=altitude, at=A`: đường cao từ A; median, internal-bisector, external-bisector, symmedian viết tương tự
- `triangle=T, which=euler`: đường thẳng Euler

`at` là tên đỉnh (`A`, `B`, `C` hoặc 1, 2, 3) với `altitude`, `median`, `internal-bisector`, `external-bisector`, `symmedian`, `splitter`, `cleaver`; là một điểm với `simson`, `steiner`, `droz-farny`, `trilinear-polar`; các giá trị `which` còn lại không nhận `at`. Điểm của `simson` và `steiner` phải nằm trên đường tròn ngoại tiếp.

Không gian:

- `points={S, A}`: đường SA
- `through=S, perpendicular-to=Q`: qua S, vuông góc mặt phẳng Q
- `meet={P, Q}`: giao tuyến hai mặt phẳng
- `common-perp-of={{S, A}, {B, C}}`: đường vuông góc chung của hai đường chéo nhau

`which` nhận: `euler`, `altitude`, `median`, `internal-bisector`, `external-bisector`, `symmedian`, `splitter`, `cleaver`, `simson`, `steiner`, `lemoine`, `orthic`, `droz-farny`, `trilinear-polar`, `external-bisector-axis`.

`side` nhận: `internal`, `external`.

Kết quả: `a` hệ số a trong ax + by + c = 0; `b` hệ số b; `c` hệ số c; `slope` hệ số góc; `angle` góc nghiêng, tính bằng độ; `direction` vectơ chỉ phương; khi biết hai đầu thì đi từ đầu thứ nhất tới đầu thứ hai; `length` độ dài đoạn khi biết hai đầu, còn lại là undefined; `midpoint` trung điểm của đoạn khi biết hai đầu; `contacts` tiếp điểm, khi đường thẳng là tiếp tuyến.

Ví dụ: Một hình có tiêu đề, trục, chú giải

```latex
\GeoSolvePoint{id=I, coords={(1, 1)}}
\GeoSolvePoint{id=M, coords={(3, 1)}}
\GeoSolveCircle{id=c, center=I, radius=2}
\GeoSolveLine{id=d, tangent-to=c, through=M}

\begin{center}
\begin{TCFigure}[axes, grid, ticks=1, axis-labels={$x$, $y$}, title={Tiếp tuyến của đường tròn},
    legend={c: đường tròn, d: tiếp tuyến}, figure-height=6cm]
  \GeoDrawCircle{id=c}
  \GeoDrawLine{id=d, extent=line}
\end{TCFigure}
\end{center}
```

### Circle: Đường tròn theo tâm, qua các điểm, theo phương trình hoặc gắn với tam giác

Lệnh: `\GeoSolveCircle`, `\GeoDrawCircle`.

Khai một trong các cách:

- `center=I, radius=3`: tâm và bán kính
- `center=I, through=A`: tâm I, đi qua A
- `points={A, B, C}`: qua ba điểm
- `diameter={A, B}`: đường kính AB
- `eq={x^2 + y^2 - 2x = 8}`: theo phương trình
- `triangle=T, which=incircle`: đường tròn gắn với tam giác T
- `center=A, tangent-to={B, C}`: tâm A, tiếp xúc đường BC
- `tangent-to={d, e}, radius=1`: tiếp xúc hai đường, bán kính 1; index chọn nghiệm
- `tangent-to={c, k, w}, contact=external`: tiếp xúc ngoài cả ba đường tròn
- `tangent-to=c, through={P, D}`: tiếp xúc c, qua hai điểm
- `divides={A, B}, ratio=2`: đường tròn Apollonius: tập hợp N có NA = 2 NB
- `coaxial-with={c, k}, position=2`: đường tròn của chùm đồng trục
- `orthogonal-to={c, k}, through=D`: trực giao với hai đường tròn, qua D

`which=hagge` và `which=terquem` cần thêm `at` là một điểm.

Không gian:

- `meet={m, {z = 1}}`: đường tròn giao của mặt cầu với mặt phẳng, hoặc của hai mặt cầu

`which` nhận: `circumcircle`, `incircle`, `nine-point`, `excircle-a`, `excircle-b`, `excircle-c`, `mixtilinear-a`, `mixtilinear-b`, `mixtilinear-c`, `ex-mixtilinear-a`, `ex-mixtilinear-b`, `ex-mixtilinear-c`, `hagge`, `terquem`, `spieker`, `brocard`, `taylor`, `apollonius-a`, `apollonius-b`, `apollonius-c`.

`contact` nhận: `external`, `internal`, `soddy-inner`, `soddy-outer`.

Kết quả: `center` tâm; `radius` bán kính; `area` diện tích hình tròn; `circumference` chu vi; `eq` phương trình đường tròn; `contacts` các tiếp điểm, khi đường tròn tiếp xúc với đối tượng đã cho.

Ví dụ: Thiết diện của mặt cầu

```latex
\GeoSolvePoint{id=I, coords={(0, 0, 0)}}
\GeoSolveSphere{id=m, center=I, radius=5}
\GeoSolvePlane{id=P, eq={z = 3}}
\GeoSolveCircle{id=c, meet={m, P}}
Tâm $\GeoPrint{from=c.center}$, bán kính $\GeoPrint{from=c.radius}$.

\begin{center}
\begin{TCFigure}
  \GeoDrawSphere{id=m}
  \GeoDrawCircle{id=c}
\end{TCFigure}
\end{center}
```

### Arc: Cung tròn, hình quạt, hình viên phân, hình vành khăn

Lệnh: `\GeoSolveArc`, `\GeoDrawArc`.

Khai một trong các cách:

- `circle=c, from-angle=0, to-angle=120`: cung từ 0 đến 120 độ
- `circle=c, from-angle=0, to-angle=120, shape=sector`: hình quạt
- `circle=c, from-angle=0, to-angle=120, shape=annulus, inner-radius=1`: hình vành khăn
- `points={U, V, W}, shape=segment`: hình viên phân, cung đi từ U qua V tới W
- `circle=c, chord={U, V}`: cung UV của đường tròn c
- `chord={B, C}, inscribed-angle=60`: cung nhìn BC dưới góc 60 độ; thêm side=left hoặc right

`side` nhận: `left`, `right`.

Kết quả: `length` độ dài cung; `area` diện tích hình; không có khi chỉ là cung; `chord` độ dài dây cung; `midpoint` điểm chính giữa cung.

Ví dụ: Quỹ tích điểm nhìn đoạn AB dưới góc 60 độ

```latex
\GeoSolvePoint{id=A, coords={(0, 0)}}
\GeoSolvePoint{id=B, coords={(4, 0)}}
\GeoSolveArc{id=l, chord={A, B}, inscribed-angle=60}
Điểm chính giữa cung: $\GeoPrint{from=l.midpoint, decimals=2}$.

\begin{center}\GeoDrawArc{id=l}\end{center}
```

### Triangle: Tam giác, số đo và các tâm đặc biệt

Lệnh: `\GeoSolveTriangle`, `\GeoDrawTriangle`.

Khai một trong các cách:

- `points={A, B, C}`: tam giác ABC
- `sides={3, 4, 5}`: ba cạnh a, b, c; máy tự đặt tọa độ
- `sides={b: 5, c: 8}, angles={A: 60}`: hai cạnh và góc xen giữa; một cạnh hai góc viết tương tự
- `triangle=T, which=medial`: tam giác sinh từ T; cevian, pedal, antipedal cần thêm at=M; polar cần thêm circle=c

`which` nhận: `medial`, `orthic`, `intouch`, `extouch`, `tangential`, `euler`, `polar`, `anticomplementary`, `cevian`, `pedal`, `antipedal`, `cevian-nest`, `morley`, `excentral`, `symmedian`, `macbeath`, `napoleon-outer`, `napoleon-inner`, `johnson`.

Kết quả: `vertices`, `area`, `perimeter`, `semiperimeter`, `sides`, `angles`, `circumradius`, `inradius`, `exradii`, `centroid`, `circumcenter`, `incenter`, `orthocenter`, `nine-point`, `excenter-a`, `excenter-b`, `excenter-c`, `gergonne`, `nagel`, `symmedian`, `spieker`, `mittenpunkt`, `bevan`, `de-longchamps`, `feuerbach`, `fermat-1`, `fermat-2`, `isodynamic-1`, `isodynamic-2`, `brocard-1`, `brocard-2`, `brocard-center`, `brocard-midpoint`, `schiffler`, `kosnita`, `taylor`, `musselman`, `johnson`, `soddy-inner`, `soddy-outer`, `feuerbach-points`, `apollonius-centers`, `contacts`, `midpoints`, `altitude-feet`, `bisector-feet`, `symmedian-feet`, `euler-points`.

Ví dụ: Diện tích và trọng tâm của tam giác

```latex
\GeoSolvePoint{id=A, coords={(-1, -1)}}
\GeoSolvePoint{id=B, coords={(3, 0)}}
\GeoSolvePoint{id=C, coords={(1, 4)}}
\GeoSolveTriangle{id=abc, points={A, B, C}}
$S = \GeoPrint{from=abc.area}$, trọng tâm $G\GeoPrint{from=abc.centroid}$.

\begin{center}\GeoDrawTriangle{id=abc}\end{center}
```

### Polygon: Đa giác phẳng, kể cả đa giác đều: đỉnh, diện tích, trọng tâm, tính lồi

Lệnh: `\GeoSolvePolygon`, `\GeoDrawPolygon`.

Khai một trong các cách:

- `points={A, B, C, D}`: đa giác theo thứ tự các đỉnh
- `center=I, radius=2, n=6`: lục giác đều nội tiếp đường tròn tâm I, bán kính 2

Kết quả: `vertices` các đỉnh; `area` diện tích; `signed-area` diện tích có dấu: dương khi đi ngược chiều kim đồng hồ; `perimeter` chu vi; `is-convex` đa giác có lồi không; `centroid` trọng tâm của miền đa giác.

Ví dụ: Lục giác đều

```latex
\GeoSolvePoint{id=I, coords={(0, 0)}}
\GeoSolvePolygon{id=h, center=I, radius=2, n=6}
Diện tích: $\approx \GeoPrint{from=h.area, decimals=2}$.

\begin{center}\GeoDrawPolygon{id=h}\end{center}
```

### Conic: Elip, hyperbol, parabol: tâm, tiêu điểm, đường chuẩn, tiệm cận, phương trình

Lệnh: `\GeoSolveConic`, `\GeoDrawConic`.

Khai một trong các cách:

- `kind=ellipse, center=I, semi-axes={5, 3}`: elip; thêm angle=30 để xoay
- `kind=hyperbola, semi-axes={3, 2}`: hyperbol tâm gốc tọa độ
- `vertex=I, focal-parameter=2`: parabol y^2 = 4x (đỉnh I, tham số tiêu p = 2)
- `focus=U, directrix={x = -3}, eccentricity=1/2`: tiêu điểm, đường chuẩn, tâm sai (bỏ eccentricity: parabol)
- `foci={W, U}, semi-major=5`: hai tiêu điểm và nửa trục
- `eq={4x^2 - 9y^2 = 36}`: theo phương trình
- `points={(0, 0), (1, 1), (-1, 1), (2, 4), (-2, 4)}`: qua năm điểm

Kết quả: `kind` loại đường: ellipse, circle, hyperbola hoặc parabola; `center` tâm; parabol thì không có; `foci` các tiêu điểm; `vertices` các đỉnh; `directrices` các đường chuẩn; `asymptotes` hai tiệm cận của hyperbol; `eccentricity` tâm sai; `area` diện tích của elip; `arc-length` chu vi của elip; `eq` phương trình tổng quát; `canonical-eq` phương trình chính tắc, trong hệ trục của đường.

Ví dụ: Parabol đi qua năm điểm

```latex
\GeoSolvePoint{id=A, coords={(0, 0)}}
\GeoSolvePoint{id=B, coords={(1, 1)}}
\GeoSolvePoint{id=C, coords={(-1, 1)}}
\GeoSolvePoint{id=D, coords={(2, 4)}}
\GeoSolvePoint{id=E, coords={(-2, 4)}}
\GeoSolveConic{id=b, points={A, B, C, D, E}}
Phương trình: $\GeoPrint{from=b.eq}$, tiêu điểm $\GeoPrint{from=b.foci, decimals=2}$.
```

### Transform: Ảnh của điểm, đường, đường tròn, đa giác, conic, mặt phẳng, mặt cầu, khối qua một phép biến hình

Lệnh: `\GeoSolveTransform`, `\GeoDrawTransform`.

Khai một trong các cách:

- `kind=translation, object=T, vector={A, B}`: tịnh tiến theo vectơ AB, hoặc vector={(3, 4)}
- `kind=rotation, object=T, center=I, angle=60`: quay quanh I góc 60 độ, ngược chiều kim đồng hồ
- `kind=line-reflection, object=T, axis=d`: đối xứng qua đường thẳng
- `kind=point-reflection, object=T, center=I`: đối xứng qua điểm
- `kind=homothety, object=T, center=I, ratio=2`: vị tự
- `kind=glide-reflection, object=T, axis={B, C}, vector={B, C}`: đối xứng trượt
- `kind=spiral, object=T, center=I, angle=90, ratio=2`: vị tự quay
- `kind=inversion, object=M, circle=c`: nghịch đảo
- `kind=between, from-object={I, A}, to-object={J, D}`: tìm phép đồng dạng biến đoạn này thành đoạn kia

Không gian:

- `kind=plane-reflection, object=A, plane=P`: đối xứng qua mặt phẳng
- `kind=axis-rotation, object=S, axis={A, B}, angle=90`: quay quanh một trục
- `kind=glide-reflection, object=S, axis=Q, vector={(1, 2, 0)}`: đối xứng trượt qua mặt phẳng, vectơ song song với mặt phẳng
- `kind=spiral, object=S, center=A, axis={(0, 0, 1)}, angle=90, ratio=2`: vị tự quay quanh trục
- `kind=inversion, object=S, circle=m`: nghịch đảo qua mặt cầu

Kết quả: `image` ảnh: tọa độ điểm, hoặc phương trình của đường; `matrix` phần tuyến tính của phép biến hình: bốn phần tử của ma trận 2×2, theo hàng; `center` tâm hoặc điểm bất động của phép; `angle` góc quay, tính bằng độ; `ratio` tỉ số đồng dạng.

Ví dụ: Ảnh của điểm qua phép đối xứng trục

```latex
\GeoSolvePoint{id=M, coords={(3, 0)}}
\GeoSolveLine{id=d, eq={x - 2y + 2 = 0}}
\GeoSolveTransform{id=s, kind=line-reflection, object=M, axis=d}
Ảnh của $M(3;0)$ là $M'\GeoPrint{from=s.image}$.

\begin{center}\GeoDrawTransform{id=s}\end{center}
```

### Plane: Mặt phẳng trong không gian

Lệnh: `\GeoSolvePlane`, `\GeoDrawPlane`.

Khai một trong các cách:

- `points={S, B, C}`: mặt phẳng (SBC)
- `eq={x + 2y + 2z = 9}`: theo phương trình
- `through=A, normal={(1, 2, 2)}`: qua A, có vectơ pháp tuyến
- `through=A, directions={(1, 0, 0), (0, 1, 1)}`: qua A, có hai vectơ chỉ phương
- `through=S, parallel-to=Q`: qua S, song song mặt phẳng Q
- `through=A, perpendicular-to={S, C}`: qua A, vuông góc đường SC
- `lines={{A, B}, {A, S}}`: chứa hai đường cắt nhau hoặc song song
- `midperp-of={A, S}`: mặt phẳng trung trực của AS
- `bisects={P, Q}`: mặt phân giác; index=2 là mặt thứ hai
- `tangent-to={x^2 + y^2 + z^2 = 9}, through={(1, 2, 2)}`: tiếp diện của mặt cầu tại điểm trên nó
- `radical-axis-of={m, n}`: mặt đẳng phương của hai mặt cầu

Kết quả: `a` hệ số của x; `b` hệ số của y; `c` hệ số của z; `d` số hạng tự do; `normal` vectơ pháp tuyến; `eq` phương trình dạng ax + by + cz + d = 0.

Ví dụ: Mặt phẳng tiếp xúc với mặt cầu

```latex
\GeoSolvePoint{id=I, coords={(0, 0, 0)}}
\GeoSolvePoint{id=M, coords={(1, 2, 2)}}
\GeoSolveSphere{id=S, center=I, radius=3}
\GeoSolvePlane{id=Q, tangent-to=S, through=M}
Tiếp diện tại $(1, 2, 2)$: $\GeoPrint{from=Q.eq}$.
```

### Sphere: Mặt cầu

Lệnh: `\GeoSolveSphere`, `\GeoDrawSphere`.

Khai một trong các cách:

- `center=S, radius=3`: tâm và bán kính
- `center=S, through=A`: tâm S, qua A
- `points={A, B, C, S}`: qua bốn điểm
- `diameter={A, S}`: đường kính AS
- `eq={(x - 1)^2 + y^2 + (z + 2)^2 = 9}`: theo phương trình
- `center=S, tangent-to=Q`: tâm S, tiếp xúc mặt phẳng Q

Kết quả: `center` tâm; `radius` bán kính; `volume` thể tích khối cầu; `surface-area` diện tích mặt cầu; `eq` phương trình.

Ví dụ: Thể tích khối cầu bán kính 2,5

```latex
\GeoSolvePoint{id=I, coords={(0, 0, 0)}}
\GeoSolveSphere{id=s, center=I, radius=2.5}
$V \approx \GeoPrint{from=s.volume, decimals=2}$,
$S \approx \GeoPrint{from=s.surface-area, decimals=2}$.

\begin{center}\GeoDrawSphere{id=s}\end{center}
```

### Solid: Khối trong không gian: đa diện lồi, nón, trụ

Lệnh: `\GeoSolveSolid`, `\GeoDrawSolid`.

Khai một trong các cách:

- `kind=pyramid, base={A, B, C, D}, apex=S`: hình chóp S.ABCD
- `kind=tetrahedron, points={S, A, B, C}`: tứ diện
- `kind=box, sizes={3, 4, 2}`: hộp chữ nhật; thêm at=A để đặt chỗ
- `kind=prism, base={A, B, C}, height=4`: lăng trụ đứng
- `kind=prism, base={A, B, C}, vector={(1, 1, 4)}`: lăng trụ xiên, vectơ là cạnh bên
- `kind=cone, center=A, radius=2, height=4`: hình nón; thêm direction={(1, 0, 1)} thì trục nghiêng
- `kind=cylinder, center=A, radius=2, height=3`: hình trụ
- `kind=polyhedron, faces={{A, B, C}, {A, B, S}, {B, C, S}, {C, A, S}}`: đa diện lồi theo các mặt

Kết quả: `volume` thể tích; `surface-area` diện tích toàn phần; `lateral-area` diện tích xung quanh; `center` tâm mặt cầu ngoại tiếp; với nón và trụ là tâm đáy; `radius` bán kính mặt cầu ngoại tiếp; với nón và trụ là bán kính đáy.

Ví dụ: Hình nón nhìn theo phép chiếu xiên

```latex
\GeoSolvePoint{id=O, coords={(0, 0, 0)}}
\GeoSolveSolid{id=N, kind=cone, center=O, radius=3, height=4}
$S_{xq} \approx \GeoPrint{from=N.lateral-area, decimals=2}$.

\begin{center}\GeoDrawSolid{id=N, camera=cabinet}\end{center}
```

### Measure: Khoảng cách, góc, phương tích, độ dài tiếp tuyến giữa các đối tượng

Lệnh: `\GeoSolveMeasure`. Không có lệnh vẽ.

Khai một trong các cách:

- `kind=distance, objects={A, d}`: khoảng cách (điểm, đường, đường tròn, mặt phẳng)
- `kind=angle, objects={B, A, C}`: góc BAC theo độ; thêm unit=rad, directed
- `kind=angle, objects={d, e}`: góc giữa hai đường
- `kind=power, objects={P, c}`: phương tích của P đối với c
- `kind=tangent-length, objects={P, c}`: độ dài tiếp tuyến từ P

Không gian:

- `kind=angle, objects={{S, A}, Q}`: góc giữa đường và mặt phẳng
- `kind=angle, objects={P, Q}`: góc giữa hai mặt phẳng
- `kind=distance, objects={{S, A}, {B, C}}`: khoảng cách hai đường chéo nhau
- `kind=distance, objects={m, Q}`: khoảng cách tới mặt cầu tính tới mặt, không phải tới tâm

`unit` nhận: `deg`, `rad`.

Kết quả: `value` giá trị đo được; `sin` sin của góc; đại lượng khác thì không có; `cos` cos của góc; đại lượng khác thì không có.

Ví dụ: Khoảng cách và góc

```latex
\GeoSolvePoint{id=A, coords={(0, 4)}}
\GeoSolvePoint{id=B, coords={(-2, 0)}}
\GeoSolvePoint{id=C, coords={(4, 0)}}
\GeoSolveLine{id=a, points={B, C}}
\GeoSolveMeasure{id=d, kind=distance, objects={A, a}}
\GeoSolveMeasure{id=g, kind=angle, objects={B, A, C}}
Khoảng cách từ $A$ tới $BC$ là $\GeoPrint{from=d.value}$, góc $A$ bằng $\GeoPrint{from=g.value, decimals=1}^\circ$.
```

### Relation: Kiểm tra một quan hệ hình học là đúng hay sai

Lệnh: `\GeoSolveRelation`. Không có lệnh vẽ.

Khai một trong các cách:

- `kind=collinear, objects={T.centroid, T.orthocenter, T.circumcenter}`: thẳng hàng
- `kind=concyclic, objects={U, V, W, (0, -3)}`: cùng nằm trên một đường tròn
- `kind=concurrent, objects={{A, I}, {B, M}, {C, M}}`: đồng quy
- `kind=between, objects={I, B, C}`: I nằm giữa B và C
- `kind=midpoint, objects={I, W, U}`: I là trung điểm WU
- `kind=bisector, objects={{A, I}, B, A, C}`: đường AI là phân giác góc BAC
- `kind=parallel, objects={d, {A, D}}`: song song
- `kind=perpendicular, objects={{A, I}, {B, C}}`: vuông góc
- `kind=supplementary, objects={B, A, C, B, I, V}`: hai góc (ba điểm mỗi góc) bù nhau
- `kind=equal-distances, objects={I, U, I, V}`: IU = IV
- `kind=equal-power, objects={M, c, k}`: cùng phương tích
- `kind=has-power, objects={P, c}, value=73`: có phương tích bằng value
- `kind=tangent, objects={{V, (1, 3)}, c}`: tiếp xúc
- `kind=inside, objects={M, T}`: nằm trong; thêm strict để không tính biên

Kết quả: `holds` quan hệ có đúng không; `error` độ sai lệch.

Ví dụ: Ba điểm của đường thẳng Euler

```latex
\GeoSolvePoint{id=A, coords={(0, 4)}}
\GeoSolvePoint{id=B, coords={(-2, 0)}}
\GeoSolvePoint{id=C, coords={(4, 0)}}
\GeoSolveTriangle{id=T, points={A, B, C}}
\GeoSolveRelation{id=r, kind=collinear, objects={T.centroid, T.orthocenter, T.circumcenter}}
Trọng tâm, trực tâm và tâm ngoại tiếp thẳng hàng: \GeoPrint{from=r.holds}.
```

### Mark: Dấu trên hình: góc, góc vuông, đoạn bằng nhau, song song, độ dài, nhãn

Lệnh: `\GeoDrawMark`.

Khai một trong các cách:

- `kind=angle, points={B, A, C}, label={$\alpha$}`: cung đánh dấu góc BAC; count=2 là hai cung; reflex, directed
- `kind=right-angle, points={A, I, C}`: dấu vuông tại I
- `kind=equal, segments={I-U, I-V}, count=2`: gạch hai đoạn bằng nhau; độ dài khác nhau thì báo lỗi
- `kind=parallel, segments={M-D, J-P}`: dấu song song
- `kind=length, points={A, B}, label={$c$}, offset=0.5`: ghi độ dài; bỏ label thì tự ghi số đo
- `kind=label, at=A, label={$A_1$}, label-position=left`: ghi chữ cạnh một điểm

`side` nhận: `left`, `right`.

Ví dụ: Tam giác, đường cao và đường tròn ngoại tiếp

```latex
\GeoSolvePoint{id=A, coords={(0, 4)}}
\GeoSolvePoint{id=B, coords={(-2, 0)}}
\GeoSolvePoint{id=C, coords={(4, 0)}}
\GeoSolveTriangle{id=T, points={A, B, C}}
\GeoSolveLine{id=h, through=A, perpendicular-to={B, C}}
\GeoSolvePoint{id=H, foot-of=A, onto={B, C}}
\GeoSolveCircle{id=w, triangle=T, which=circumcircle}
Trực tâm là $\GeoPrint{from=T.orthocenter}$.

\begin{center}
\begin{TCFigure}[grid]
  \GeoDrawCircle{id=w}
  \GeoDrawTriangle{id=T, labels}
  \GeoDrawLine{id=h, extent=line}
  \GeoDrawMark{kind=right-angle, points={A, H, C}}
\end{TCFigure}
\end{center}
```

### Theorem: Đường, điểm, đường tròn của một cấu hình nhiều điểm: Desargues, Pappus, Pascal, Newton, Miquel, Monge, Poncelet, con bướm

Lệnh: `\GeoSolveTheorem`, `\GeoDrawTheorem`.

Khai một trong các cách:

- `kind=newton, points={A, B, I, D}`: đường thẳng Newton của tứ giác
- `kind=pascal, points={(5, 0), (-3, 4), (-3, -4), (3, 4), (3, -4), (-5, 0)}`: sáu điểm trên conic, theo thứ tự lục giác
- `kind=pappus, points={(0, 0), (2, 0), (5, 0), (0, 3), (1, 4), (4, 7)}`: ba điểm trên đường này, ba điểm trên đường kia
- `kind=desargues, objects={{(0, 0), (4, 0), (1, 3)}, {(2, 1), (16, 2), (2.5, 5)}}`: hai tam giác phối cảnh
- `kind=monge, objects={c, k, w}`: ba đường tròn
- `kind=miquel, objects={{(0, 0), (1, 0)}, {(0, 0), (1, 2)}, {(4, 0), (3, 2)}, {(0, 1), (5, 2)}}`: bốn đường thẳng
- `kind=poncelet, points={A, B, C, D}`: điểm Poncelet của bốn điểm
- `kind=butterfly, circle=c, midpoint=M, lines={{M, I}, {M, D}}`: định lý con bướm, M là trung điểm dây

Kết quả: `line` đường thẳng của định lý: Newton, Pascal, Pappus, trục phối cảnh, trục Monge; `point` điểm của định lý: Miquel, Poncelet, tâm phối cảnh; `circle` đường tròn qua các tâm (Miquel), hoặc đường tròn đã cho (con bướm); `radius` bán kính của đường tròn ấy; `points` các điểm mà định lý nói tới, ví dụ ba giao điểm của Pascal.

Ví dụ: Đường thẳng Newton của tứ giác

```latex
\GeoSolvePoint{id=A, coords={(0, 0)}}
\GeoSolvePoint{id=B, coords={(4, 0)}}
\GeoSolvePoint{id=C, coords={(3, 2)}}
\GeoSolvePoint{id=D, coords={(1, 3)}}
\GeoSolveTheorem{id=N, kind=newton, points={A, B, C, D}}
Trung điểm ba đường chéo của tứ giác toàn phần nằm trên $\GeoPrint{from=N.line}$.

\begin{center}\GeoDrawTheorem{id=N}\end{center}
```

### Locus: Điểm phụ thuộc tham số: quỹ tích, giá trị lớn nhất hoặc nhỏ nhất

Lệnh: `\GeoSolveLocus`, `\GeoDrawLocus`.

Khai một trong các cách:

- `point={(3cos(t), 2sin(t))}, var=t, domain={[0, 2pi]}, is-cycle`: quỹ tích của điểm phụ thuộc t
- `measure={t*(6 - t)}, var=t, domain={[0, 6]}, goal=max`: giá trị lớn nhất của một đại lượng, đọc ở trường value và at; min là nhỏ nhất
- `measure={t*(6 - t)}, var=t, domain={[0, 5]}, goal=both`: cả hai, đọc ở max, max-at, min, min-at

`goal` nhận: `max`, `min`, `both`.

Kết quả: `points` các vị trí của điểm theo từng bước; `value` giá trị lớn nhất hoặc nhỏ nhất; `at` giá trị của biến tại đó; `max` giá trị lớn nhất, khi goal=both; `min` giá trị nhỏ nhất, khi goal=both; `max-at` giá trị của biến tại chỗ lớn nhất; `min-at` giá trị của biến tại chỗ nhỏ nhất.

Ví dụ: Đường xoắn ốc trong không gian

```latex
\GeoSolveLocus{id=L, point={(2cos(t), 2sin(t), t/pi)}, var=t, domain={[0, 4pi]}, steps=72}

\begin{center}
\begin{TCFigure}[axes]
  \GeoDrawLocus{id=L}
\end{TCFigure}
\end{center}
```
