# Changelog

Tất cả các thay đổi đáng chú ý của dự án được ghi nhận tại đây.

## [Unreleased]
- Hộp khám phá và trang chỉ mục thành lệnh chung; tên cũ không còn nhận:

  | Tên cũ | Cách viết mới |
  | :--- | :--- |
  | `\begin{mcscallout}{invest}`, `\mcsboxhead{tiêu đề}` bên trong | `\begin{BookExplore}[title={tiêu đề}]`; hộp như cũ, tab thêm số |
  | `\mcsentry{mục, trang}`, cấp `1`, `2` | `\BookIndex{mục}` tại chỗ nhắc tới; `\BookIndex{mục!mục con}` |
  | `\mcsseealso{đích}` | `\BookIndex[see={đích}]{mục}` |
  | `\mcsindexpage`, `\mcshero` và `\mcstheme{back}` đi kèm | `\BookPrintIndex`: cùng lưới bốn cột, tự xếp, tự chia cột và sang trang |
  | `\mcsindexgap`, `\mcsindexragged` | bỏ; khoảng giữa hai chữ cái tự đặt, các cột cao tự nhiên |
- `\mcsblank` thành lệnh chung `\BookBlank{đáp án}`: ô vuông giữ nguyên, nới khi đáp án dài; bản giáo viên in đáp án. Tên cũ không còn nhận.
- `\mcskey` thành lệnh chung `\BookKey`, nét vẽ giữ nguyên; tên cũ không còn nhận.
- `mcsdual`: có `tab` mà không có tiêu đề hai bên thì hàng đầu nằm dưới tab; đổi `head` thì hàng đầu dời theo. Hàng đã khai dòng đầu bằng tay không đổi.
- Chỉ biên dịch bằng `lualatex`; máy khác dừng ngay với một dòng báo lỗi của `tsengine`. Chép gói sang máy khác thì chép kèm `core/modules/tsengine.sty` và `tsoptions.sty`.
- Câu hỏi trong khung bài tập (`BookExercise`) có đệm phải như tiêu đề của khung.
- Người viết chỉ dùng `Book*` và thành phần riêng của gói. Lệnh trùng `Book*` hoặc chỉ phục vụ dàn trang tay thành nội bộ (`\mcssection` → `\mcs@section`, `mcsexample` → `mcs@example`…); danh sách công khai còn lại ở `docs/api-reference.md`.
- `\ng` → `\mcsneg`. Tùy chọn `trim` → `paper`, dùng được cả qua `tsbook`.
- `examples/showcase.tex` viết lại bằng `Book*`; bản cũ thành bài thử `tests/cases/native.tex`, trang in không đổi.
- Xóa hồ sơ duyệt cũ, bộ kiểm riêng và kế hoạch cũ của gói; bản in không đổi. README theo mẫu chung của thư viện.
- Tên style và thư mục đổi thành `school-13-secondary-math`; `tsstyle` và `tctheme` đổi theo. Tên cũ trong `style=` không còn nhận; tên gói LaTeX không đổi.
- Bảy tùy chọn chung `mode`, `output`, `theme`, `locale`, `paper`, `fonts`, `draft` đọc thẳng qua `tsoptions` của lõi; chép gói sang máy khác thì chép kèm `core/modules/tsoptions.sty`.
- Tên gói LaTeX trùng tên style: `\documentclass{school-13-secondary-math}` thay cho `mcs`. Mọi tệp mô-đun, lệnh, môi trường, bộ đếm, màu bắt đầu bằng tiền tố `mcs`, sau tiền tố viết chữ thường (`\mcsAdjust` → `\mcsadjust`, `\mcsBlank` → `\mcsblank`). Tên cũ không còn nhận; bảng tên hiện hành ở `docs/api-map.json`.
- Khởi tạo từ `_template-book-project`.
- Nối với lõi `tsbook` 2.0: `\documentclass[style=mcs]{tsbook}` (`src/modules/*-tsbook.sty`), kèm theme `mcs` cho hình của TeX-Compute.
- Sửa: chữ viết tay (Comic Neue) và tiêu đề hộp (QTVagaRound) không còn mất chữ Việt; thêm hai phông phụ trong `src/assets/fonts/`.
- Thêm đặc tả bốn phần (`design/parts/`) và đặc tả tổng hợp nhất (`design/master-spec.md`).
- Thêm plan-001 và ba ADR (engine, tên gói và bố trí, đơn vị U và khổ giấy).
- M0: đổi tên file đặc tả phần theo quy ước `pXX_<slug>.md`.
- M1: thêm bộ đo đối chiếu (`tests/scripts/`) và 205 điểm đo (`tests/fixtures/geometry.json`).
- M2: thêm `mcs.cls`, token (`src/def/`), `mcs-core`, `mcs-pagedeco` (dải đầu trang, tab chạy, số trang, sáu page style) và hoạ tiết giữ chỗ.
- Đặc tả: bổ sung quầng trắng của số trang (CMP-10).
- M3: hiệu chỉnh hồ sơ font; đổi slab sang Roboto Slab, riêng chữ trắng trên tab dùng Alfa Slab One; thêm kiểu chữ cho mọi vai trò có mẫu; `verify_type.py`, `survey_fonts.py`, `compare_choices.py`.
- Đổi API nội bộ: `\mcsDeclareFace`, `\mcsDeclareType` nhận mặt chữ và độ giãn ngang.
- Sửa: `\pagestyle{empty}` nay tắt toàn bộ khung trang.
- Đặc tả: TYP-BODY 20,0U, TYP-TOC-SEC 18,97U.
- M4: thêm `mcs-headings` (tiêu đề lớn) và `mcs-toc` (mục lục hai cột); `verify_toc.py` so từng dòng. Baseline và vị trí đạt toàn bộ; bề rộng đạt, trừ 3 ngoại lệ đã ghi.
- Tiêu chí A5, A6: sàn dung sai cho đoạn ngắn đổi từ 1U lên 2U.
- M5: thêm `mcs-lists`, `mcs-exercises` (hộp số câu), tiêu đề trong cột; `verify_intro.py`.
- Sửa: các kiểu chữ của class nay giữ ligature TeX (`--`); khoảng cách sau dấu câu như khoảng cách từ.
- Đặc tả: nhịp dòng của Introduction là 24U, không phải 24,13U.
- M6 (đã dựng, chưa đạt nghiệm thu trang): thêm `mcs-math-figures`, `mcs-boxes` (hộp EXAMPLE), tiêu đề mục CMP-32/11C/11D, khối bài tập CMP-27/28, danh sách chấm CMP-14C, bảng 29A và 29B; `verify_chapter.py`, `detect_lines.py`.
- Toán: dấu `+ − × ÷ = →` lấy từ Latin Modern Math; Termes Math cho phần còn lại.
- Sửa bộ so dòng: đoạn không đo được trên bản dựng trước đây không nằm trong phép đếm nào; nay làm bài nghiệm thu hỏng. Kết quả M4, M5 không đổi.
- M6 chỉnh tiếp: dấu nhân phóng 1,3 (dò trên ba trang); A3 đạt toàn bộ trên tr.9, 15, 33.
- M7 (đã dựng, chưa đạt nghiệm thu trang): hộp CMP-33, mẩu báo CMP-34, bóng thoại CMP-31, phím CMP-35, bảng trục 29C, trục số và lưới ô CMP-30, hộp chú thích CMP-36; `verify_boxes.py`; thêm tr.24 vào fixture.
- Đổi: khoảng giữa "EXAMPLE" và số trên tab; `\mcsSection` nhận vị trí tên (tuỳ chọn).
- Bộ so tự dò: đoạn cao hơn một dòng được tính là không đo được; hỗ trợ chế độ chỉ chấm vị trí.
- M8 (đã dựng, chưa đạt nghiệm thu trang): panel đôi CMP-22B, 23, 24, 25 (`mcsdual`, `\mcsPair`), báo lỗi khi tràn; `verify_dual.py`; thêm điểm đo cho tr.8.
- M8 dựng tiếp: cả trang 8 và trang 32; khoá `norules` của `mcsdual`.
- M9 (đã dựng, chưa đạt nghiệm thu trang): `mcs-opener` (CMP-18…21, 22A, 26, 14B) với hình giữ chỗ; `verify_opener.py`; điểm đo cho tab "Before you start".
- `mcsdual` thêm khoá `tabwidth`, `tabup`, `tabshift`, `head`.
- M10 (đã dựng, chưa đạt nghiệm thu trang): `mcs-index` (CMP-37, tự giãn nhóm cho bằng đáy), `\mcsHero[filled]` (CMP-02B); `verify_index.py`; điểm đo cho chữ tiêu đề.
- M11: thêm `examples/showcase.tex`, `docs/user-guide.md`, `docs/api-reference.md`, báo cáo `reviews/rev-001`; `verify_showcase.py`, `sync_spec.py`.
- M11: thêm `\mcsdial`, `\mcsthermometer`, `\mcsruler` (CMP-30); bỏ vùng che thang đo tr.32.
- Đặc tả: thêm mục 18 sinh từ `src/def/`; cập nhật mục 5, 15, 17.
