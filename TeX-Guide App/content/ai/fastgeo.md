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

