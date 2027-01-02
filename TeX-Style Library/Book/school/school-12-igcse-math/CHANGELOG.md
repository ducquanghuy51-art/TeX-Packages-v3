# Changelog

Tất cả các thay đổi đáng chú ý của dự án được ghi nhận tại đây.

## [Unreleased]
- Dòng nguồn thành lệnh chung, nét vẽ giữ nguyên; tên cũ không còn nhận:

  | Tên cũ | Cách viết mới |
  | :--- | :--- |
  | `\igcexamsource{nguồn}` | `\BookSource{nguồn}` |
- `\BookPrintIndex` in trên trang hai cột như lời giải cuối sách.
- `\igcblank` thành lệnh chung `\BookBlank{đáp án}`: ô vuông giữ nguyên, nới khi đáp án dài; bản giáo viên in đáp án. Tên cũ không còn nhận.
- `\igckeyword` thành lệnh chung `\BookTerm`, nét vẽ giữ nguyên; tên cũ không còn nhận.
- `\igccalckey` thành lệnh chung `\BookKey`, nét vẽ giữ nguyên; tên cũ không còn nhận.
- Đầu đề tập bài luôn ở cùng trang với câu đầu tiên; đoạn ngắn trong `BookSummary` không bị chia sang hai cột.
- Chỉ biên dịch bằng `lualatex`; máy khác dừng ngay với một dòng báo lỗi của `tsengine`. Chép gói sang máy khác thì chép kèm `core/modules/tsengine.sty` và `tsoptions.sty`.
- Khung ở lề đặt ngay trước chỗ sang trang nay in ở trang đó, không trôi sang trang sau.
- Nạp `amsmath` và `amssymb`, nên `\dfrac`, `\mathbb` dùng được như ở các style khác; `align`, `gather` giữ nhịp dòng thường.
- Người viết chỉ dùng `Book*` và thành phần riêng của gói. Lệnh trùng `Book*` hoặc chỉ phục vụ dàn trang thành nội bộ (`\igc@…`); danh sách công khai còn lại ở `docs/api-reference.md`.
- `examples/showcase.tex` viết lại bằng `Book*`; bản cũ thành bài thử `tests/cases/native.tex`, trang in không đổi.
- Nhãn cố định của gói (Từ khóa, Sẽ gặp lại, Toán trong đời sống, Nâng cao, Lời cảm ơn, Phần) theo `locale`. `\igcunit` hiện ở mục lục và chân trang; `\igcwecell`, `\igcsummarycolumn`, `\igcexamsection` dùng được trong `BookExample`, `BookSummary`, `BookExam`.
- Mục nâng cao trong hộp từ khóa viết `\igcextendeditem` (tên cũ: `\extendeditem`).
- Xóa hồ sơ duyệt cũ, bộ kiểm riêng và kế hoạch cũ của gói; bản in không đổi. README theo mẫu chung của thư viện.
- Tên style và thư mục đổi thành `school-12-igcse-math`; `tsstyle` và `tctheme` đổi theo. Tên cũ trong `style=` không còn nhận; tên gói LaTeX không đổi.
- Bảy tùy chọn chung `mode`, `output`, `theme`, `locale`, `paper`, `fonts`, `draft` đọc thẳng qua `tsoptions` của lõi; chép gói sang máy khác thì chép kèm `core/modules/tsoptions.sty`. Tên cũ không còn nhận: `links` → `output=screen`. Thêm `fonts=free`: dùng phông tự do trong TeX Live.
- Tên gói LaTeX trùng tên style: `\documentclass{school-12-igcse-math}` thay cho `igcsemath`. Mọi tệp mô-đun, lệnh, môi trường, bộ đếm, màu bắt đầu bằng tiền tố `igc`, sau tiền tố viết chữ thường (`\acknowledgements` → `\igcacknowledgements`, `\bodmasline` → `\igcbodmasline`). Tên cũ không còn nhận; bảng tên hiện hành ở `docs/api-map.json`.
- Khởi tạo từ `_template-book-project`.
- Nối với lõi `tsbook` 2.0: `\documentclass[style=igcse-math]{tsbook}` (`src/modules/*-tsbook.sty`), kèm theme `igcse-math` cho hình của TeX-Compute.
- `\igcFontPath` để rỗng thì tìm phông theo tên tệp trong hệ thống TeX (dùng với `\igcFontMapOverrides`).
