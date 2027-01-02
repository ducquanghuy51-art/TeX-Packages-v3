# Chuẩn gói tính toán

Áp dụng cho `TeX-Compute Library/`. Chạy được trên cả `pdflatex`, `xelatex`, `lualatex`. Mã trong ngoặc như (O3) là luật mà `tools/check.py` kiểm, xem [mục 11](#11-luật-và-chỗ-kiểm).

## 1. Ba tầng

| Tầng | Nơi | Được biết | Không được |
| :--- | :--- | :--- | :--- |
| T1: lõi `tccore` | `core/src/` | số học, đọc khóa, kho, lớp vẽ, theme | biết về một môn cụ thể |
| T2: mười gói | `<Gói>/src/`, `<Gói>/drivers/` | lõi và chính nó | nạp hay gọi nội bộ của gói khác (A2, A3) |
| T3: lệnh người dùng | máy sinh, `src/<gói>-api.dtx` | gọi T2 | bị T2 gọi ngược lại (A1) |

Gói không biết gì về sách. Kiểu sách chỉ nối với hình qua một tệp theme.

## 2. Thư mục một gói

| Nơi | Nội dung |
| :--- | :--- |
| `package.toml` | khai mọi đối tượng, khóa, trường: nguồn duy nhất |
| `src/<gói>-<mô-đun>.dtx` | kiểm đầu vào và tính. Không vẽ, không màu (L6) |
| `src/<gói>-common.dtx`, các tệp trong `shared` | hàm dùng chung của gói |
| `src/<gói>-api.dtx` | máy sinh, không sửa tay (S2) |
| `drivers/<gói>-draw-<mô-đun>.dtx` | vẽ từ kết quả đã tính. Chỉ nạp khi có `[draw]`, nên chỉ tính thì không nạp TikZ |
| `oracle/<mô-đun>.py` | lời giải Python viết độc lập |
| `testfiles/<mô-đun>-NN.lvt`, `.tlg` | bài thử và kết quả đã chốt |
| `testfiles/contract-*` | bài thử máy sinh |
| `bench/` | bài đo tốc độ; `figures.tex` là nguồn của ảnh chuẩn |

Không thêm mục khác vào gốc gói (S1). Tên tệp không chứa từ chỉ đợt làm như `new`, `old`, `tmp`, `v2` (S5).

## 3. Khai đối tượng

```toml
[objects.Point]
module  = "point"                 # tên tệp và tên hàm: \fastgeo_point_solve:
meaning = "Điểm trong mặt phẳng hoặc không gian"
own     = ["at", "domain"]        # khóa đối tượng tự kiểm giá trị
input   = ["coords", "foot-of", "onto"]          # hợp của mọi kiểu nhập (K9)
solve   = { keys = [], fields = { x = "real", y = "real", coords = "point" } }
draw    = { keys = ["labels"], reads = ["x", "y"] }   # driver chỉ đọc các trường này (O2)
limits  = {}
uses    = []                      # mô-đun khác của gói mà tệp này gọi (A4)

[objects.Point.forms]             # "khóa phải có ; khóa có thể thêm"
coords = "coords"
foot   = "foot-of, onto"
```

- `by = "kind"`: khóa `kind` chọn kiểu nhập, bắt buộc viết.
- `[objects.X.choices]`: giá trị hợp lệ của khóa **riêng cho đối tượng này**. Giá trị đã khai thì phải làm được.
- `only = "draw"`: đối tượng chỉ có lệnh vẽ, như `Mark`.
- `order_example`: một lời gọi hợp lệ để sinh bài thử.
- `[words.X]`: chữ tiếng Việt mà `Print` in thay từ gốc. Xem [bảng từ](../design/design-001/tu-tieng-viet.md).

## 4. Lệnh

| Lệnh | Việc |
| :--- | :--- |
| `\<P>Define<X>{id, …}` | khai đối tượng, kiểm dữ kiện |
| `\<P>Solve<X>{id, …}` | tính mọi trường; có khóa nhập thì tự khai trước |
| `\<P>Draw<X>{id, …}` | vẽ; có khóa nhập thì tự khai và tính trước |
| `\<P>Setup`, `<P>Scope` | giá trị mặc định cho cả bài, cho một đoạn |
| `\<P>Val{id.trường}` | giá trị thô, khai triển được |
| `\<P>Print{from=id.trường}` | giá trị in ra: công thức, chữ tiếng Việt, làm tròn nếu có `decimals` |
| `\<P>Get`, `Clear`, `Show`, `Export` | lấy vào macro, xóa, xem trong log, ghi `json`, `csv`, `tikz` |
| `TCFigure`, `\TCIf` | hình chung cho mọi gói; rẽ nhánh theo trường đúng/sai |

- Tiền tố: `Geo`, `Calc`, `Graph`, `LP`, `Prob`, `Seq`, `Set`, `Stat`, `Trig`.
- Mọi lệnh nhận **một** đối số gồm các cặp `khóa = giá trị`. Ngoại lệ: `\<P>Val`, `\TCIf`.
- Mỗi đối tượng có tối đa ba lệnh `Define`, `Solve`, `Draw` (K7). Cần thêm việc thì thêm kiểu nhập, trường hoặc giá trị `view`; không đặt lệnh mới.
- Không viết `\NewDocumentCommand` trong gói; lõi làm (K1).
- Giá trị gộp theo thứ tự, sau đè trước: mặc định và `Setup`/`Scope` → `preset` → khóa viết trong lệnh.

## 5. Khóa

1. Khai trong `keys.toml` với `type`, `meaning`, `example` (K5, K6). Tên viết thường, nối bằng gạch ngang.
2. **Một tên một nghĩa** ở mọi gói. Tra `keys.toml` trước khi đặt khóa mới: cận là `lower`, `upper`; khoảng đang xét là `domain`; chỗ cần tính là `at`.
3. **Không** có khóa đổi nghĩa theo khóa khác. Bộ khóa đã viết phải khớp đúng một kiểu nhập; hai kiểu không lẫn nhau (K9).
4. **Tham số là đối tượng thì nhận đối tượng**, kiểu `obj<…>`. Trục đối xứng là đường thẳng, không phải ba con số. Khóa ấy nhận tên (`axis=d`), trường (`center=T.incenter`), dựng nhanh (`axis={B, C}`) và giá trị viết thẳng (`axis={x - 2y + 2 = 0}`).
5. Mẫu trong web và tài liệu có **cả hai cách**: `points={B, C}` và `points={(-2, -1), (4, 3)}`. Nếu một kết quả khác nhau giữa hai cách thì CI báo lỗi.
6. Cặp viết `tên: giá trị`, cách nhau bởi dấu phẩy; hàng của bảng cách nhau bởi dấu chấm phẩy. Dấu `/` là phân số, trừ cây xác suất viết `cha/con`.
7. Đổi tên khóa thì bỏ tên cũ và ghi tên mới vào `[renamed]` của `keys.toml`; ai còn viết tên cũ sẽ gặp lỗi `renamed-key` chỉ tên mới.

## 6. Trường và số

- Loại của trường khai trong `fields`. Tính đúng được thì dùng `int`, `rat`, căn thức; chỉ dùng `real` khi bản chất là số thực. Đối tượng không có trường `real` thì không dùng `\fp_` (E2).
- Dùng số học của lõi (`\tc_rat_…`, `bigint`, `surd`, `exact`), không viết lại (E1).
- Kết quả in giữ phân số; muốn thập phân thì người viết thêm `decimals`.
- Không biểu diễn đúng được thì báo `not-exact`; vượt sức thì `limit-exceeded`. Không trả số gần đúng thay thế.
- Không gọi `\fp_` trong vòng `\int_step_…` (P2): vòng dài chậm rõ rệt.
- Nhánh Lua chỉ để nhanh hơn: phải cho đúng kết quả của nhánh TeX, và gói vẫn chạy đủ khi không có Lua.

## 7. Viết phần tính

```latex
\cs_new_protected:Npn \fastgeo_arc_define: { \tc_object_copy: }
\cs_new_protected:Npn \fastgeo_arc_solve:
  {
    \str_case:en { \tc_object_form: }
      { { points } { \@@_ar_points: } { chord } { \@@_ar_chord: } }
    \tc_object_if_ok:T { \@@_ar_emit: }
  }
```

| Hàm lõi | Việc |
| :--- | :--- |
| `\tc_object_form:` | tên kiểu nhập đã khớp |
| `\tc_object_get:nN`, `\tc_object_item:n` | đọc khóa hay trường |
| `\tc_object_put:nn` | ghi trường đã khai |
| `\tc_object_fail:nn` | báo lỗi có tên |
| `\tc_object_limit:nn` | chặn dữ liệu quá lớn |
| `\tc_object_copy:` | chép mọi khóa nhập đã viết |

Mỗi lệnh là một giao dịch: chỉ ghi kho khi không có lỗi nào. Không gọi `\tc_store_set` trực tiếp (O6). Thông báo có cả tiếng Việt và tiếng Anh, theo `locale`.

## 8. Viết phần vẽ

- Driver chỉ gọi `\tc_draw_…` với **vai trò** (`curve`, `tree.edge`), không viết TikZ, tên màu hay số đo (H1). Vai trò phải có trong lõi hoặc khai ở `[roles]` của gói (H2).
- Driver không ghi kho, không gọi phần tính (O3).
- Mọi lệnh vẽ phải chạy được cả đứng một mình lẫn trong `TCFigure`. `TCFigure` có `aspect` thì hai trục khác đơn vị: khoảng cách tính theo đơn vị trục ngang, đem sang trục dọc thì nhân với `\tc_draw_ratio:`.
- Đường có chiều hay có nghĩa riêng thì dùng vai trò riêng, không mượn: `curve.up`, `curve.down` (đồng biến, nghịch biến), `plot.identity` (đường y = x), `plot.cobweb` (các bậc mạng nhện), `geo.circle`, `geo.point`, `geo.mark` (đường tròn, chấm điểm, dấu góc và dấu đoạn của hình học).
- Màu, nét, cỡ chữ là token của theme: `color.primary`, `line.thick`, `font.label`, `mark.radius` (bán kính chấm điểm). Theme mới khai phần khác với theme cha bằng `\TCDefineTheme`. Bản đầy đủ: `core/src/tctheme-default.dtx`.
- Thứ tự ghép: theme `default` → theme con → `\TCStyle` và khóa `style`. Trong mỗi lớp, vai trò chung đứng trước vai trò riêng.

## 9. Mã nguồn

- expl3; không dùng `\def`, `\newcommand`, `\makeatletter` (L1). Tên biến không chứa chữ số (L2).
- Mỗi `.dtx` có phần `documentation`, `implementation`, dấu `%<@@=gói>` và `%<*code>` (L4). Mỗi hàm có tài liệu ghi rõ khai triển được hay không (L8).
- Tối đa 600 dòng mã một tệp, 60 dòng một hàm (S6), 80 ký tự một dòng (S7).
- Đối tượng lớn thì tách tệp theo kiểu nhập và thêm vào `shared`.

## 10. Quy trình

### Thêm đối tượng

1. Khai trong `package.toml`; khóa mới thêm vào `keys.toml`.
2. Từ `TeX-Compute Library/`: `python tools/tcgen.py --package <Gói> --stubs`. Lệnh tạo tệp còn thiếu, không đè tệp viết tay.
3. Viết `oracle/<mô-đun>.py` **từ định nghĩa toán, trước hoặc độc lập với mã TeX**; chạy `python <tệp> --self-test`.
4. Viết phần tính, rồi phần vẽ.
5. Viết bài thử `.lvt`: mỗi trường, mỗi kiểu nhập, trường hợp biên và lỗi.
6. Thêm kịch bản vào `docs/draw-atlas/scenarios.py`: máy chấm từng nét vẽ theo toán.
7. Thêm ví dụ vào `TeX-Guide App/content/compute/<gói>.tex` (đủ hai cách viết), nghĩa trường vào `notes.toml`, dòng mẫu cho từng kiểu nhập vào `content/ai/<gói>.txt`; chạy `ai_guide.py`.
8. `python tools/check.py fast`, ghi `CHANGELOG.md`, đẩy lên nhánh, đọc CI.

### Thêm khóa, trường, giá trị

Khai → `tcgen.py` → oracle → mã → bài thử → ví dụ. Thiếu một bước thì khóa thành "có tên mà không có tác dụng", là lỗi nặng nhất từng gặp ở thư viện này.

### Chốt kết quả mới

| Lời ghi trong commit | Việc |
| :--- | :--- |
| `[only GeoCompute]` | CI chỉ chạy gói ấy. Bắt buộc dùng khi chỉ sửa một gói |
| `[bless pdftex GeoCompute arc-01]` | sinh `.tlg` cho bài thử mới; `all` cho mọi bài |
| `[bless images GeoCompute]` | sinh `figures.md5` mới |

`bless` chỉ xuất tệp ra nhánh `ci-report`, thư mục `bless/`. Đọc kỹ từng dòng khác rồi mới chép về. `figures.md5` chỉ chép sau khi chủ dự án duyệt hình. Trước khi gộp `main` hoặc khi sửa `core/`: chạy đủ, không dùng `[only]`.

## 11. Luật và chỗ kiểm

| Nhóm | Máy kiểm trong vài giây (`check.py fast`) | CI kiểm bằng TeX | Người duyệt |
| :--- | :--- | :--- | :--- |
| Cấu trúc, tầng | S1–S8, A1–A5 | | |
| Khóa | K1, K5–K7, K9 | K2–K4, K8: bài thử `contract-*` | khóa có đúng nghĩa, có nên là đối tượng |
| Đối tượng | O1–O6 | O7: `contract-atomic` | |
| Số | E1, E2 | `oracle.py` so với Python | E3, E4: giới hạn và báo lỗi |
| Tốc độ | P2 | job `perf` | P1, P6, P8, P9 |
| Hình | H1, H2 | H6; H7 và ảnh chuẩn: `images.py`; Atlas: `tc-audit.yml` | hình đẹp, nhãn không đè |
| Mã nguồn | L1, L2, L4, L6, L8 | L7 | L3, L5 |
| Bài thử | T1, T2, T10 | `.tlg` trên ba máy; mọi ví dụ của web: `tg-app.yml` | T11: oracle độc lập |

**Chưa có máy kiểm**, người sửa phải tự nhớ:

- bỏ một khóa hay trường so với `main` mà chưa được duyệt;
- mọi lệnh vẽ đều chạy trong `TCFigure`;
- mỗi khóa và giá trị, không chỉ mỗi trường, đều có bài thử.

## 12. Lỗi đã gặp

| Lỗi | Cách tránh |
| :--- | :--- |
| Tài liệu có khóa, mã không đọc | bài thử phải thấy kết quả **đổi** khi khóa đổi |
| Oracle chép thuật toán TeX nên sai cùng nhau | viết từ định nghĩa, dùng cách tính khác |
| Hình đẹp nhưng sai toán | thêm kịch bản Atlas |
| `\fp_` hiện số dư kiểu `2.0000001` | giữ phân số, căn thức tới lúc in |
| Chữ in ra còn từ tiếng Anh | thêm vào `[words]`, đưa bảng từ cho chủ dự án duyệt |
| Nhãn đè nét ở hình nhỏ | xem ảnh thật ở nhánh `ci-report`, đừng chỉ đọc log |
