# Review-023: chuẩn hóa lệnh riêng của các gói style, và lệnh tính toán chưa dùng TeX-Compute

> **Trạng thái:** hướng đã chọn (2026-12-31): làm phần A trước; ở phần B, bỏ hẳn lệnh riêng và dùng thẳng lệnh compute.
> **Đã đánh giá trên:** commit `b06e118`, 14 gói style, 10 gói compute; đọc mã, PDF chuẩn và ảnh ở `ci-report`.
> **Liên quan:** `plan-016` (thẻ N-5), `review-019`.

## Tiến độ

| Việc | Trạng thái |
| :--- | :--- |
| `\BookKey`, `\BookTerm` (A2) | xong, đã gộp vào `main` (2026-12-31) |
| Duyệt 14 ảnh `book--textbook` | đã duyệt cả 14 ảnh (2026-12-31), đã thay bản chuẩn |
| `\BookSideFigure` (A2) | xong, đã gộp vào `main` (2026-12-31): chỉ một khóa `width`; `align`, `gap` của `\stimmini` và tên cỡ của `\smimmini` bỏ. Đã duyệt 14 ảnh `book--textbook` (2026-12-31), đã thay bản chuẩn |
| `\BookBlank` (A2) | xong, đã gộp vào `main` (2027-01-02); đã duyệt 18 ảnh |
| Thống nhất cú pháp (A3) | xong, đã gộp `main` (`d129c754`); không ảnh chuẩn nào đổi |
| Phần B, bảng biến thiên | hình đã duyệt (2027-01-02); đã bỏ 6 lệnh cũ, mọi nơi dùng `\CalcDrawVariation` hoặc `\CalcDrawFunction`; đã duyệt, thay 14 bản chuẩn và gộp `main` (2027-01-02) |
| Phần B, đồ thị và hình học | đã bỏ cả 11 lệnh, mọi nơi dùng lệnh tính toán trong `TCFigure`; đã duyệt và thay 11 bản chuẩn cùng ảnh mặt cầu GeoCompute (2027-01-02); trên nhánh, chưa gộp `main` |

## Bàn giao để làm tiếp

**Mốc (2027-01-02).** `main` ở `d129c754`, đã có `\BookKey`, `\BookTerm`, `\BookSideFigure`, `\BookExplain`, `\BookBlank`. A3 đã gộp `main` (`d129c754`).

**Khuôn đã dùng, làm lại y như vậy** (xem commit `908d403`, `f8b2490`, `159bc6d`):

1. Khai ở `contract.toml` (`inline`: chữ trong câu; `pair`: hai nội dung, không chữ ký, chỉ dàn trang), `check.py contract`.
2. Bản dự phòng ở `core/modules/tsbook-fallback.sty`; nét cũ của từng gói đổi thành tên nội bộ `\<tiền tố>@…`, nối trong `<tiền tố>-tsbook.sty`. Tên cũ bỏ hẳn, không bí danh.
3. Sửa hết chỗ dùng: `showcase.tex` (viết bằng `Book*`), `tests/cases/` (tên nội bộ), `api-reference.md`, `user-guide.md`, `CHANGELOG.md`, `TeX-Guide App/content/book/commands.tex` và `styles/*.tex`, `FILLED` trong `ai_guide.py`; tìm cả trong `test_guide.py`, `browser_check.js`.
4. Thêm lệnh vào `conformance/textbook.tex`. Chạy `check.py api-map`, `check.py fast`, unit test ở `TeX-Style Library/tools` và `TeX-Guide App/tools`, `ai_guide.py`, `guide.py check` (cần `pip install markdown`).
5. Đẩy lên nhánh. `ts-style` sẽ đỏ vì ảnh `book--textbook` đổi; mọi ảnh khác phải giữ nguyên.
6. Lấy ảnh ở nhánh `ci-report`, `previews/claude_style-bookkey-bookterm/style/build-*/book-*/changed/`. Xem đủ 14 ảnh, và trang của ví dụ web ở `guide-check/logs/<kiểu>/lenh.pdf`, rồi mới gửi chủ dự án.
7. Được duyệt mới chạy `build.py bless <thư mục style đã tải>`, commit, chờ CI xanh. Gộp `main` là một lần hỏi riêng.

**Bẫy đã gặp ở bản dự phòng:** bề ngang thật là `\linewidth` trừ `\leftskip`, `\rightskip`, `\hangindent`, đo sau `\noindent`; khối phải kết thúc với `\prevdepth` như dòng chữ thường, vì nhiều gói đặt nét kẻ theo số này; mã vẽ chạy trong nhóm nên thiết lập cho đoạn kế tiếp phải qua `\aftergroup`.

**Để ngỏ, chưa ai yêu cầu làm:** `\BookSideFigure` đứng ngay đầu câu hỏi thì ở một số gói số câu nằm riêng một dòng phía trên. Ở `university-09`, tập bài bắt đầu gần cuối trang mà câu đầu cao hơn phần còn lại thì câu tràn xuống chân trang, vì mỗi câu là một hộp không ngắt (`\calcet@explace`); cần chuyển cả đầu đề và câu sang trang sau.

Hai điểm giữ nguyên khi duyệt, đều là nét gốc của gói: thuật ngữ cam trên nền cam nhạt ở `school-10-alevel-pure`; phím `=` thấp hơn phím `2` ở `university-01-stewart`.

Đây là **hai việc độc lập**:

- **A. Chuẩn hóa các lệnh riêng** ngay trong TeX-Style, không liên quan tới compute.
- **B. Một số lệnh thuộc phần tính toán, như `\smbbt`, lại tự vẽ** thay vì dùng TeX-Compute.

# Phần A. Chuẩn hóa lệnh riêng

## A1. Ba mức

| Mức | Khi nào | Cách làm |
| :--- | :--- | :--- |
| 1 | cùng nghĩa ở từ ba gói | gộp thành một lệnh `Book*`; mỗi gói vẽ theo nét riêng qua adapter |
| 2 | cùng nghĩa ở hai gói | giữ lệnh riêng, thống nhất cú pháp |
| 3 | chỉ một gói có | giữ nguyên |

## A2. Mức 1: năm lệnh `Book*` mới

Tên là đề xuất. Mã của 5 nhóm đã được đối chiếu.

| Lệnh đề xuất | Thay cho | Điều phải quyết định khi gộp |
| :--- | :--- | :--- |
| `\BookKey{chữ}` | `\smkey`, `\stkey`, `\cncskey`, `\igccalckey`, `\mcskey` | không vướng: cả năm nhận một đối số. `\smshift`, `\smalpha` vẫn riêng |
| `\BookTerm{chữ}` | `\apmterm`, `\ibkey`, `\igckeyword`, `\calcetterm`, `\igmkeyterm` | không vướng: cả năm chỉ đổi kiểu chữ |
| `\BookSideFigure[width=]{chữ}{hình}` | `\smimmini`, `\vnthptimmini`, `\stimmini`, `\olimmini` | cùng thứ tự đối số. `\stimmini` có thêm `align`, `gap`; `\smimmini` nhận tên cỡ `small`, `medium`, `wide` |
| `\BookExplain{công thức}{lý do}` | `\smexplain`, `\smexplainwide`, `\stexplain`, `\cpexstep` | xong, đã gộp vào `main` (2027-01-02); đã duyệt 15 ảnh (2027-01-02). Chủ dự án đã chọn (2027-01-02): giữ `\apmsolrow`, `\apmsolline` cho lời giải căn theo `&=`; lý do tự xuống dưới khi công thức dài, không có khóa; giữ `\cpexstepcont`, `\cpextextstep` |
| `\BookBlank[width=]{đáp án}` | `\cnfillblank`, `\igcblank`, `\mcsblank`, `\calcetexblank` | chỉ `\cnfillblank` nhận đáp án và hiện ở bản giáo viên; `\igcblank`, `\mcsblank` là ô vuông, `\calcetexblank` là nét gạch, đều không có đối số. Chủ dự án đã chọn (2027-01-02): mọi gói in đáp án ở bản giáo viên; chỗ trống nới theo đáp án ở cả hai bản; trong `BookQuestion`, đáp án tự vào bảng đáp án khi câu không có `\BookAnswer` |

`\BookKey` và `\BookTerm` nên làm đầu tiên. Các gói chưa có lệnh tương ứng sẽ dùng bản dự phòng của lõi. Theo `style.md` mục 6, mỗi lệnh mới cần khai ở `contract.toml`, có bản dự phòng, adapter và ví dụ trong văn bản chung.

## A3. Mức 2: thống nhất cú pháp

Chủ dự án đã chọn (2027-01-02) bảng tên ngắn, chỉ nhận `true`/`false`, và giá trị lĩnh vực bằng tiếng Anh.

| Lệch | Tên cũ | Tên mới |
| :--- | :--- | :--- |
| Giá trị đúng, sai | `\smtfitem`, `\smconc` nhận `Đ`/`S`; `\vnthpttfitem` nhận `D`/`S` | `true`/`false`, như `correct` của `\BookChoice`; giá trị khác báo lỗi |
| Tên khóa | `tieude`, `dapso` (`obsimilarprob`); `linhvuc` (`stmodeling`) | `title`, `answer`; `field` với `economics`, `physics`, `biology`, `engineering` |
| Chứng minh khẳng định | `obproofofclaim`; `olsubproof` | `obclaimproof`; `olclaimproof` |
| Thang điểm | `obmarkscheme`, `\obmarkitem` | `obrubric`, `\obrubricitem`, như `smrubric` |
| Mẹo nhanh; sai lầm thường gặp | `smfasttip`; `stpitfall` | `smtip`, như `sttip`; `sttrap`, như `smtrap` |
| Ký hiệu toán | `\olcyc`, `\olsym` | `\olsumcyc`, `\olsumsym`, như gói `ob`; `lcm`, `ord` vốn đã trùng đuôi |

Khóa tiếng Việt còn ở môi trường nội bộ `sm@realworldsol` (`linhvuc`, `mucdo`, `phan`); người viết không gọi tới nên chưa đổi. Mẫu cũ của `university-01` in tên lệnh cũ ra giấy, giữ nguyên để không đổi ảnh.

Theo quy tắc của kho, đổi tên thì bỏ hẳn tên cũ, không giữ bí danh, nên tài liệu cũ phải sửa theo. Ảnh chuẩn của mẫu cũ phải giữ nguyên, vì phần này chỉ đổi tên và cú pháp.

# Phần B. Lệnh tính toán chưa dùng TeX-Compute

## B1. Hiện trạng

`\smbbt` tự vẽ bằng TikZ, không gọi FuncCompute, dù FuncCompute đã có bảng biến thiên. Cùng tình trạng (17 lệnh, phân loại theo nghĩa trong `api-reference.md`):

| Nhóm | Lệnh | Compute đã có |
| :--- | :--- | :--- |
| Bảng biến thiên (6) | `\smbbt`, `\stbbt`, `\stbbtquad`, `\stbbtcubic`, `\stbbtquartic`, `\cnvariationcard` | `\CalcDrawFunction{view=variation-table}` |
| Đồ thị (4) | `\smaxes`, `\smplot`, `\oltangent`, `\olcobweb` | `Function`, `Calculus` (`op=tangent`), SeqCompute (`view=cobweb`) |
| Hình học (7) | `\olpoint`, `\olright`, `\olangle`, `\olcircumcenter`, `\olorthocenter`, `\olfoot`, `\olcircumcircle` | GeoCompute: `Point`, `Mark`, `Triangle`, `Circle` |

**Vì sao còn tách riêng:** `style.md` mục 8 không cho kiểu sách gọi lệnh compute, chỉ cho cung cấp theme; và bảng của compute chưa đủ nét, chưa nhận bảng gõ tay (B3).

Khung vẽ tự do như `igcgraph`, `stgraph`, `olplot` không thuộc nhóm này: chúng không tính gì.

## B2. Bốn cách vẽ bảng biến thiên đang có

| | `\smbbt` (`solution-03`) | `\stbbt…` (`university-01`) | `\cnvariationcard` (`notebook-07`) | `\CalcDrawFunction{view=variation-table}` |
| :--- | :--- | :--- | :--- | :--- |
| Dữ liệu | gõ tay mốc, dấu, giá trị | gõ tay; ba lệnh rút gọn cho bậc 2, 3, 4 | gõ tay | **tính từ công thức** |
| Chỉ cho bảng, không có công thức | được | được | được | **không được** |
| Tiệm cận đứng | `asym=` | không | không | tự nhận |
| Khoảng không xác định, bước nhảy | không | không | không | tự nhận |
| Bản để trống cho học sinh | không | không | có | không |
| Bề rộng | đầy dòng | `colw` | đầy dòng | 2 cm mỗi mốc, chỉ co lại |

Compute mạnh hơn về toán: người viết không thể gõ sai cực trị hay dấu. Ba lệnh của style mạnh hơn ở hình thức và ở dạng đề "cho hàm số có bảng biến thiên như hình", rất hay gặp trong đề THPT.

## B3. Compute còn thiếu gì để ra đúng hình `\smbbt`

| Nét của `\smbbt` | Compute hiện nay | Việc cần thêm |
| :--- | :--- | :--- |
| Mũi tên xanh khi tăng, đỏ khi giảm | mọi mũi tên chung vai trò `vector` | vai trò `table.arrow.up`, `table.arrow.down` |
| Khoanh tròn vàng ở cực trị | mọi chữ chung vai trò `label` | vai trò `table.extremum` |
| Dấu `+`, `−` có màu | như trên | `table.sign.plus`, `table.sign.minus` |
| Nền nhạt ở hàng đầu và cột đầu | không vẽ nền | `table.head`, mặc định trong suốt |
| Khung bo góc, nét ngoài đậm hơn nét trong | khung và nét trong chung vai trò `line` | `table.frame`, `table.rule` |
| Nét chấm dọc tại mốc | không vẽ | `table.guide`, mặc định ẩn |
| Trải hết dòng, chiều cao hàng riêng | bước cột cố định 2 cm | khóa bề rộng; token chiều cao hàng |
| Nhãn `y`, `y'` | luôn là `f(x)`, `f'(x)`, hoặc tên một chữ cái | khóa đặt nhãn |
| Giá trị tại mốc `y' = 0` không đổi dấu | mũi tên chạy thẳng qua, không ghi giá trị | tùy chọn hiện mốc này |
| Mốc, dấu, giá trị gõ tay | không nhận | kiểu nhập mới |

Cơ chế theme đã đủ: vai trò có thừa kế, mỗi gói style đã có sẵn tệp `tctheme-<id>`. Vai trò mới thừa kế `line`, `vector`, `label` nên 13 kiểu kia và hình mặc định không đổi. Cần sửa `fastfunc-draw-table.dtx`, phần khai vai trò và `package.toml`; các bài thử `.tlg` ghi vết lệnh vẽ sẽ phải chốt lại.

**Mức giống:** cùng màu, khung, vòng khoanh, bố cục là làm được. Trùng từng điểm ảnh thì không nên hứa: chỗ đặt mũi tên và cỡ hàng tính khác nhau, nên các trang chuẩn có bảng này phải được duyệt lại.

### Lỗi của FuncCompute gặp trên đường

Bảng của `(2x-1)/(x+1)` **thiếu vạch đôi ở hàng `f'(x)`** tại `x = -1`; vạch chỉ có ở hàng `f(x)`. Thấy trên ảnh `CALC-01-K` của Atlas, dù ảnh này được máy chấm "ĐẠT TOÁN". Nguyên nhân: `\@@_tab_sign_join:nnn` bỏ vạch khi giới hạn của đạo hàm ở hai bên bằng nhau, mà ở đây cả hai đều là `+∞`. `\smbbt` vẽ đúng. Phải sửa lỗi này trước khi thay.

## B4. Cách làm

**Không** để `\smbbt` gọi ngầm lệnh `\Calc…`: `style.md` mục 8 cấm kiểu sách gọi compute. Người viết dùng thẳng lệnh compute; style chỉ góp theme. Khi đủ chức năng thì xóa hẳn `\smbbt`, không giữ bí danh.

1. **Sửa lỗi vạch đôi** ở hàng `f'(x)`.
2. **Thêm vai trò, bề rộng, nhãn** cho bảng ở FuncCompute; hình mặc định không đổi.
3. **Thêm đối tượng bảng gõ tay**, ví dụ (tên minh họa, chưa có thật):

   ```latex
   \CalcDrawVariation{places={-inf, 0, 2, +inf}, signs={-, +, -}, values={+inf, -1, 3, -inf}}
   ```

   Nên là đối tượng riêng thay vì thêm kiểu nhập cho `Function`: không có công thức thì `roots`, `derivative`… không tính được, trái luật "mỗi trường phải được tính thật". Đối tượng này kiểm thêm được điều `\smbbt` không kiểm: giá trị có tăng, giảm đúng theo dấu hay không.
4. **Khai nét của ba gói** trong `tctheme-solution-03-thpt`, `tctheme-university-01-stewart`, `tctheme-notebook-07-cornell`.
5. **Dựng bản thử trên CI**, đặt ảnh cũ và mới cạnh nhau để chủ dự án duyệt.
6. **Được duyệt thì cắt chuyển:** đổi mẫu, tài liệu, web, `HUONG-DAN-AI`; xóa 6 lệnh; chốt lại trang chuẩn. Sau đó mới xét nhóm đồ thị và hình học.

## B5. Trạng thái đích và rủi ro

| Vấn đề | Đích | Bằng chứng |
| :--- | :--- | :--- |
| 3 bộ mã cho một bảng | 1 bộ ở FuncCompute | tìm trong `src/` của style không còn 6 lệnh |
| Hình thức riêng | giữ qua theme | ảnh cũ và mới được duyệt |
| Bảng không có công thức | nhập tay được, có kiểm | bài thử và oracle |
| Vạch đôi ở `f'(x)` | có | `CALC-01-K` dựng lại |

- **Thời gian dịch tăng** khi nạp `fastfunc` cho sách chỉ cần một bảng: chưa đo, nên đo ở bước 5.
- **Bản để trống cho học sinh** của `\cnvariationcard` phụ thuộc `mode`, mà compute không biết gì về sách. Cần một khóa ẩn ở compute và người viết tự đặt, hoặc để `tsbook` đặt mặc định. Đây là điểm thiết kế còn mở.
- **Tài liệu cũ** dùng 6 lệnh này sẽ không dịch được sau khi cắt chuyển.
