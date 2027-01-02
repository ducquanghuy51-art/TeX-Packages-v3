# Changelog — tccore

## Chưa phát hành

### Đồ thị hai trục khác đơn vị, vai trò mới
- `TCFigure` có khóa `aspect` (số dương, chiều cao chia chiều rộng): hai trục co giãn riêng, khung tự đo lấy lề theo từng trục. Có thêm `figure-height` thì hai cạnh không vượt hai số ấy. Không có `aspect` thì hình như cũ.
- Chữ của điểm trong `TCFigure` giữ khoảng cách in ra khi hai trục khác đơn vị; lưới có bước cho trước bỏ các đường ngang khi chúng nhiều hơn 200.
- Vai trò mới: `curve.up`, `curve.down` (nền `curve`, bản đen trắng thì `curve.down` nét đứt), `plot.identity` (nền `line`), `plot.cobweb` (nền `graph.edge.2`).
- Vai trò mới cho hình học phẳng: `geo.circle` (nền `curve`), `geo.point` (nền `point`), `geo.mark` (nền `line`). Theme mặc định không đặt gì thêm cho chúng.
- Bán kính chấm điểm, cả trong chú giải, lấy từ token `mark.radius`, trước đây vẽ cứng 2pt. Giá trị mặc định của token đổi từ 1.5pt thành 2pt nên hình như cũ.
- Hàm mới `\tc_draw_ratio:`: tỉ số đơn vị in ra của trục ngang và trục dọc, để driver đặt nhãn đúng khoảng cách khi hai trục khác đơn vị.
- Sửa lỗi đường cong nét đứt trông như nét liền: các đoạn nối tiếp của đường cong có kiểu `dashed`, `dotted` nay là một nét. Đường cong nét liền và đường gióng một, hai đoạn vẽ như cũ.
- Sửa khóa `style` của lệnh vẽ: `style={plot.cobweb={draw=blue, line width=1pt}}` trước báo lỗi khóa TikZ lạ; nay nhận mọi khóa TikZ, tên vai trò sai thì báo `unknown-role`.

### Chuẩn lệnh mới, bản làm thử (design-001)
- Đối tượng khai kiểu nhập (`forms`) trong `package.toml`; lõi chọn đúng một kiểu theo khóa đã viết, không khớp thì báo `no-form` kèm các kiểu viết được.
- Khóa kiểu `obj` nhận tên đối tượng, trường của đối tượng hoặc giá trị viết trực tiếp.
- `TCFigure`: nhiều lệnh vẽ chung một hình, tự đo khung; tùy chọn `axes`, `grid`, `window`, `figure-width`. Chữ của điểm vẽ sau cùng và tự xoay quanh điểm để tránh mọi nét (`\tc_draw_letter:nnnnn`).
- `\TCIf` rẽ nhánh theo giá trị; lệnh `Export` ghi tệp `json` hoặc `csv`.
- Đọc từng phần của một trường: `h.solution.2`, `h.solution.x`, `M.entries.2.1`, `G.degrees.count`.
- `Print` có khóa `form`: `fraction`, `mixed`, `decimal`, `percent`; ma trận `paren`, `bracket`, `bar`, `table`; hệ `cases`. Chữ `[a, b; c, d]` in thành ma trận.

### In và vẽ (review-018 đợt 3)
- Lệnh `Print` nhận dạng căn viết dạng chữ (`sqrt(3)/2`, `2*sqrt(5)`) và in thành căn thật; có `decimals` thì in số thập phân.
- Số thập phân trong hình theo khóa `locale` như lệnh in: mặc định là dấu phẩy. Cặp tọa độ trong nhãn giữ dấu chấm.
- Số trên trục đặt sau cùng và tự tránh đường, đường tròn, nhãn đi qua: dời sang bên cạnh vạch, hoặc sang phía kia của trục.
- Nền hình trong suốt khi màu nền của theme là trắng. Muốn ô trắng thì đặt vai trò `background={fill=white}`.

### Màu lấy từ tài liệu
- Token màu nhận dạng `{named}{<tên màu>}`: hình theo màu đang dùng của tài liệu, kể cả khi màu đổi theo chương. `mode=bw` đổi được các màu này sang xám.

### C-B3: vai trò cho vectơ và đồ thị
- Vai trò mới `vector` (nền `line`) và `graph.arc` (nền `graph.edge`), có mũi tên.
- Chủ đề mặc định có kiểu riêng cho `graph.node`, `graph.arc`, `graph.label`.

### C-B2: lưới theo vạch trục, giá trị không xác định
- `\tc_draw_grid:n { auto }` vẽ lưới trùng vạch của từng trục.
- `0/0`, `ln(-1)`… trong `\tc_expr_fp:nnN`, `\tc_expr_table:nnnnN` và `\tc_expr_root:nnnnN` cho thông báo hoặc `nan`, không còn dừng bằng lỗi TeX.
- Khóa `order` nhận thêm `1`…`8` (bậc của đa thức Taylor).

### C-B1: trục, nền và màu chữ của lớp vẽ
- Sửa `\tc_draw_axes:n` không vẽ trục (so chuỗi khác catcode). Trục nằm trong khung cả khi gốc tọa độ ở ngoài, vạch chia theo kích thước in.
- Nhãn điểm, nút và cạnh lấy màu `tcInk`, nên đọc được trên nền tối. Nền phủ cả nhãn nằm ngoài khung.
- Thêm `\tc_draw_axes_chart:n` (trục cho biểu đồ cột) và `\tc_draw_aspect:n` (tỉ lệ cao/rộng cho một khung).

### Hoàn thiện lõi (R2-01 đến R2-16)
- **R2-01** (`01daf4d`): Khởi tạo `package.toml` và tệp vào `src/tccore.dtx` sinh bởi `tools/tcgen.py`.
- **R2-02** (`1216ef0`): `tccore-msg.dtx` — bổ sung `wrong-type`, `not-solved`, `not-implemented`.
- **R2-03** (`aae754c`): `tccore-number.dtx` — đọc, làm tròn, định dạng số `vi`/`en`.
- **R2-04** (`1d4477c`): `tccore-bigint.dtx` — thêm `pow`, nhân theo khối 4 chữ số, oracle 500 ca.
- **R2-05** (`96e17fa`): `tccore-rat.dtx` — thêm `neg`, `abs`, `sign`, `pow`, `floor`, điều kiện và biến thể `V`.
- **R2-06** (`01d94d0`): `tccore-surd.dtx` — rút gọn căn thức chính xác.
- **R2-07** (`39de815`): `tccore-value.dtx` — ba dạng giá trị cho mọi kiểu, oracle 300 ca/kiểu.
- **R2-08** (`0182eec`): `tccore-parse.dtx` — đọc khóa an toàn với `babel`, `map<T>`, `ref`.
- **R2-09** (`d9cb165`): `tccore-setup.dtx`, `tccore-command.dtx` — `\tc_key_get:nN`, `\tc_key_if_given:nTF`, `Show`, `Export`.
- **R2-10** (`30cf863`): `tccore-store.dtx`, `tccore-object.dtx` — giao dịch `define`/`solve`/`draw`, rollback O7, `limit`, `debug`.
- **R2-11** (`2a3f03c`): `tccore-expr.dtx` — ngữ pháp biểu thức `design-001` §8.3.
- **R2-12** (`3ff83a3`): `tccore-eval.dtx`, `tccore-lua.dtx` — thêm `\tc_expr_table:nnnnN`, `\tc_expr_root:nnnnN`.
- **R2-13** (`688a198`): `tccore-theme.dtx` — bỏ `explain`/`table`/`palette`, đủ vai trò lõi B13; sửa `\tc_parse_keyval:nN`.
- **R2-14** (`ac41b53`): `tccore-draw.dtx` — lớp vẽ `design-001` §9.1, Liang–Barsky, hook, renderer, trace; miễn L6 trong `check.py`, sửa `tcgen.py`.
- **R2-15** (`068745e`): Sáu theme `tctheme-*.dtx` (tương phản `ink`/`canvas` 10.91:1 – 18.88:1).
- **R2-16**: Thêm `core/bench/solve.tex`, hoàn thiện `README.md` và `CHANGELOG.md`.

### Cổng (kiểm trên GitHub Actions, nhánh `rebuild`)
| Cổng | Kết quả |
| :--- | :--- |
| G1 (oracle) | `bigint`, `rat`, `value` `--self-test` và `oracle.py` đều đạt trên CI (`core-rest-latest`, run `51580701091`) |
| G2 (tốc độ nạp) | Đạt trong job `perf` (run `51580701091`, `status: success`) |
| G4 (bench `solve`) | Đã thêm `core/bench/solve.tex` (`bigint`, `rat`, `expr`, `eval`, `draw` trace) |
| G5–G6 (cài sạch, doc) | `l3build doc` (0 cảnh báo `Overfull \hbox`), `l3build ctan`, cài sạch đạt trên 3 engine (`pdftex`, `xetex`, `luatex`) |
| G7 (theme) | 6/6 theme dùng API công khai, tương phản ≥ 4,5:1 |

### Ghi chú cho R3 / R5
- `core/bench/figures.tex` và `tools/templates/tctheme-probe.code.tex` (cập nhật cú pháp `tokens={}`) sẽ đồng bộ khi bật kiểm ảnh chuẩn `images.py` cho lõi.
