# Changelog

Tất cả các thay đổi đáng chú ý của dự án được ghi nhận tại đây.

## [Unreleased]
- Bỏ `\cnvariationcard`: bảng biến thiên dùng `\CalcDrawVariation` hoặc `\CalcDrawFunction` của TeX-Compute (`\usepackage[draw]{fastfunc}`), nét theo theme của gói.
- Theme của gói khai thêm nét cho bảng biến thiên của TeX-Compute (`\CalcDrawVariation`, `\CalcDrawFunction`): khung, nền, dấu, mũi tên, cực trị.
- `\cnfillblank[rộng]{đáp án}` thành lệnh chung `\BookBlank[width=rộng]{đáp án}`, nét vẽ giữ nguyên; bản học sinh cũng nới theo đáp án dài. Tên cũ không còn nhận.
- `\cncskey` thành lệnh chung `\BookKey`, nét vẽ giữ nguyên; tên cũ không còn nhận.
- `BookFigure`: công thức trong chú thích không còn bị giãn.
- `\cncscubiccurve` có hai cực trị: vẽ đủ hai nhánh ngoài, trước bị cắt ngay sau cực trị nên trông ngược chiều.
- `\cnvariationcard`: giá trị của f(x) xếp cao thấp theo dấu đạo hàm, có mũi tên giữa các mốc; bản học sinh để trống thì không vẽ mũi tên.
- `cncheatsheet`: thước ở đầu tờ chia theo `scan`, trước luôn ghi 3 phút.
- `\cncsdecisiontree`, `\cnprintflashcards`: công thức không còn bị giãn.
- `\cngraphsketchpad`: chữ y nằm trọn trong khung; nhãn dài tự xuống dòng trước trục.
- Chỉ biên dịch bằng `lualatex`; máy khác dừng ngay với một dòng báo lỗi của `tsengine`. Chép gói sang máy khác thì chép kèm `core/modules/tsengine.sty` và `tsoptions.sty`.
- Câu `type=short` đã in đáp án thì không in thêm hàng ô điền.
- Người viết chỉ dùng `Book*` và thành phần riêng của gói. Lệnh trùng `Book*` hoặc chỉ phục vụ dàn trang thành nội bộ (`\cn@…`); danh sách công khai còn lại ở `docs/api-reference.md`.
- `examples/showcase.tex` viết lại bằng `Book*`; bản cũ thành bài thử `tests/cases/native.tex`, trang in không đổi.
- Bỏ 42 tên viết tắt trùng (`\CueTag`, `FormulaCard`, `\CSItem`…) và tùy chọn `shortnames`; chỉ còn tên có tiền tố `cn`.
- Bỏ phần nối với gói `olympcalc` cũ, không có trong thư viện: `\cngraphsketchpad` và `\cncsmicrograph` không còn khóa vẽ hàm; `\cnvariationcard` nhận thẳng `x`, `signs`, `values`.
- Nhãn cố định của các thành phần riêng đổi theo `locale`.
- Xóa hồ sơ duyệt cũ, bộ kiểm riêng và kế hoạch cũ của gói; bản in không đổi. README theo mẫu chung của thư viện.
- `\CornellGeoPad` và `\CornellGeoSplit` giữ nguyên hình thức, không còn nối với `fastgeo-draw` cũ: bỏ khóa `scope`, `fit-objects`, `padding`, `auto-fit`, `geo-theme` và môi trường đệm `geofigure`.
- Tên style và thư mục đổi thành `notebook-07-cornell`; `tsstyle` và `tctheme` đổi theo. Tên cũ trong `style=` không còn nhận; tên gói LaTeX không đổi.
- `cornellnote.sty` tách thành 13 mô-đun `cn-*.sty`. Cách nạp gói và bản in không đổi; chép gói sang máy khác thì chép cả thư mục `src/`.
- Bảy tùy chọn chung `mode`, `output`, `theme`, `locale`, `paper`, `fonts`, `draft` đọc thẳng qua `tsoptions` của lõi; chép gói sang máy khác thì chép kèm `core/modules/tsoptions.sty`. Tên cũ không còn nhận: `print=true` → `output=print`.
- Nối với lõi `tsbook` 2.0: `\documentclass[style=cornell]{tsbook}` (`src/modules/cn-tsbook.sty`), kèm theme `cornell` cho hình của TeX-Compute.
- Sửa lỗi chia cho 0 ở `\CornellChapterDivider` khi `topics` chỉ có một mục.
- Thêm khổ `paper=a5` và chỗ thay nhãn cố định `\cn@tx` (`\cn@text@<tên>`); nhãn mặc định và hình của tài liệu cũ không đổi.
- Tên gói LaTeX trùng tên style: `\usepackage{notebook-07-cornell}` thay cho `cornellnote`. Mọi tệp mô-đun, lệnh, môi trường, bộ đếm, màu bắt đầu bằng tiền tố `cn`, sau tiền tố viết chữ thường (`\CornellAuxIndexEntry` → `\cnauxindexentry`, `\CornellAuxTagEntry` → `\cnauxtagentry`). Tên cũ không còn nhận; bảng tên hiện hành ở `docs/api-map.json`.
- Khởi tạo từ `_template-book-project`.
