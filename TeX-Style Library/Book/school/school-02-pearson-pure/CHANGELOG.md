# Changelog

Tất cả các thay đổi đáng chú ý của dự án được ghi nhận tại đây.

## [Unreleased]
- Hộp thử thách thành lệnh chung, nét vẽ giữ nguyên; tên cũ không còn nhận:

  | Tên cũ | Cách viết mới |
  | :--- | :--- |
  | `\begin{cpchallenge}` | `\begin{BookExtend}[kind=challenge]` |
  | `\begin{cpchallenge}[nhãn]` | `\begin{BookExtend}[kind=challenge, title={nhãn}]`; `title` in trong khung, viên nhãn giữ chữ "Thử thách" |
- `BookExtend` thường dùng cùng khung với màu chính của sách; `BookExplore`, `BookSimilar`, `BookBiography` dùng khung kiến thức.
- `\cpexstep` thành lệnh chung `\BookExplain{công thức}{lý do}`, nét vẽ giữ nguyên; công thức dài hơn cột trái thì khung chú thích xuống dưới. Tên cũ không còn nhận.
- Bìa: khoảng cách giữa các chữ của tên sách theo đúng cỡ chữ, trước quá hẹp.
- Mục lục ghi đủ số tiểu mục (1.2.1), trước chỉ ghi phần cuối; tiểu mục `number=none` vào mục lục không kèm số.
- Chỉ biên dịch bằng `lualatex`; máy khác dừng ngay với một dòng báo lỗi của `tsengine`. Chép gói sang máy khác thì chép kèm `core/modules/tsengine.sty` và `tsoptions.sty`.
- Người viết chỉ dùng `Book*` và thành phần riêng của gói. Lệnh trùng `Book*` hoặc chỉ phục vụ dàn trang thành nội bộ (`\cp@…`); danh sách công khai còn lại ở `docs/api-reference.md`.
- `examples/showcase.tex` viết lại bằng `Book*`; bản cũ thành bài thử `tests/cases/native.tex`, trang in không đổi.
- Lệnh mới `\cpprior` (thẻ kiến thức cũ ở trang mở chương) và `\cptag` (huy hiệu `P`, `E`, `E/P` cạnh số câu); nhãn riêng của gói đổi theo `locale`.
- Xóa hồ sơ duyệt cũ, bộ kiểm riêng và kế hoạch cũ của gói; bản in không đổi. README theo mẫu chung của thư viện.
- Tên style và thư mục đổi thành `school-02-pearson-pure`; `tsstyle` và `tctheme` đổi theo. Tên cũ trong `style=` không còn nhận; tên gói LaTeX không đổi.
- `pearson-cp1.sty` nạp tám mô-đun `cp-*.sty` thay vì chứa bản chép của chúng; `tests/visual/` chuyển vào `tests/cases/visual/`. Cách nạp gói và bản in không đổi; chép gói sang máy khác thì chép cả thư mục `src/`.
- Bảy tùy chọn chung `mode`, `output`, `theme`, `locale`, `paper`, `fonts`, `draft` đọc thẳng qua `tsoptions` của lõi; chép gói sang máy khác thì chép kèm `core/modules/tsoptions.sty`. Tên cũ không còn nhận: `a4` → `paper=a4`.
- Tên gói LaTeX trùng tên style: `\documentclass{school-02-pearson-pure}` thay cho `pearson-cp1`. Mọi tệp mô-đun, lệnh, môi trường, bộ đếm, màu bắt đầu bằng tiền tố `cp`, sau tiền tố viết chữ thường (`\Challenge` → `\cpchallenge`, `\ChapterSummary` → `\cpchaptersummary`). Tên cũ không còn nhận; bảng tên hiện hành ở `docs/api-map.json`.
- Khởi tạo từ `_template-book-project`.
- Nối với lõi `tsbook` 2.0: `\documentclass[style=pearson-cp1]{tsbook}` (`src/modules/*-tsbook.sty`), kèm theme `pearson-cp1` cho hình của TeX-Compute.
