# Changelog

Tất cả các thay đổi đáng chú ý của dự án được ghi nhận tại đây.

## [Unreleased]
- Hai lệnh riêng thành lệnh chung, nét vẽ giữ nguyên; tên cũ không còn nhận:

  | Tên cũ | Cách viết mới |
  | :--- | :--- |
  | `\apmcite{nguồn}` | `\BookSource{nguồn}` |
  | `\begin{apmexplore}` | `\begin{BookExplore}[title={...}]`; bỏ khóa `wide` |
- `BookSimilar`, `BookExtend`, `BookBiography` vẽ bằng khung có nhãn màu của gói.
- `\BookExplain{công thức}{lý do}` vẽ như một hàng `\apmsolrow` không căn cột; `\apmsolrow`, `\apmsolline` giữ cho lời giải căn theo `&=` và có nhãn ý.
- `\apmterm` thành lệnh chung `\BookTerm`, nét vẽ giữ nguyên; tên cũ không còn nhận.
- `BookCue`: dòng đầu cách dải tiêu đề như ghi chú lề khác, trước chạm vào dải.
- Chỉ biên dịch bằng `lualatex`; máy khác dừng ngay với một dòng báo lỗi của `tsengine`. Chép gói sang máy khác thì chép kèm `core/modules/tsengine.sty` và `tsoptions.sty`.
- Người viết chỉ dùng `Book*` và thành phần riêng của gói. Lệnh trùng `Book*` hoặc chỉ phục vụ dàn trang thành nội bộ (`\apm@…`); danh sách công khai còn lại ở `docs/api-reference.md`.
- `examples/showcase.tex` viết lại bằng `Book*`; bản cũ thành bài thử `tests/cases/native.tex`, trang in không đổi.
- Hộp khám phá, bảng kiến thức cần có, ôn tập liên chủ đề in nhãn tiếng Việt khi `locale=vi`.
- `BookSummary` mở đầu bằng `\apmckgroup` không còn thừa một dòng trống; `\apmmarker` đứng đúng độ cao trong `BookQuestion`.
- Xóa hồ sơ duyệt cũ, bộ kiểm riêng và kế hoạch cũ của gói; bản in không đổi. README theo mẫu chung của thư viện.
- Tên style và thư mục đổi thành `school-10-alevel-pure`; `tsstyle` và `tctheme` đổi theo. Tên cũ trong `style=` không còn nhận; tên gói LaTeX không đổi.
- Bảy tùy chọn chung `mode`, `output`, `theme`, `locale`, `paper`, `fonts`, `draft` đọc thẳng qua `tsoptions` của lõi; chép gói sang máy khác thì chép kèm `core/modules/tsoptions.sty`. Tên cũ không còn nhận: `nobleed, screen` → `output=screen`, `bleed, print` → `output=print`, `fonts=original` → `licensed`.
- Tên gói LaTeX trùng tên style: `\documentclass{school-10-alevel-pure}` thay cho `alevelpm1`. Mọi tệp mô-đun, lệnh, môi trường, bộ đếm, màu bắt đầu bằng tiền tố `apm`, sau tiền tố viết chữ thường (`\chapterimage` → `\apmchapterimage`). Tên cũ không còn nhận; bảng tên hiện hành ở `docs/api-map.json`.
- Khởi tạo từ `_template-book-project`.
- Sửa: chữ trắng của tên chương không còn tràn sang chữ thân ở các trang sau trang mở chương.
- Nối với lõi `tsbook` 2.0: `\documentclass[style=alevel-pm1]{tsbook}` (`src/modules/*-tsbook.sty`), kèm theme `alevel-pm1` cho hình của TeX-Compute.

## 2026-11-27: bản dựng M1–M7

- **M1:** khung lớp, option, token (SSOT), font và hiệu chuẩn, Lua.
- **M2:** khổ giấy, lề gương, header, tab, hộp PDF.
- **M3:** văn xuôi, tiêu đề mục, trang mở chương.
- **M4:** toán, công thức hiển thị, phân số, hình vẽ.
- **M5:** Prerequisite, Explore, Worked Example, Key Point, ghi chú lề.
- **M6:** Exercise, Review, Cross-topic, Checklist.
- **M7:** mục lục, khung tiền/hậu truyện, vá xung đột, lớp phủ gỡ lỗi, demo 13 trang, hồi quy.

Lỗi sửa muộn: `\apmsectionbefore` không có tác dụng trong nhóm (M3, sửa ở M6); ảnh mặc định ở chương đầu và bookmark chương không số (M3, sửa ở M7).

Chưa đạt: so pixel dưới 5% trên mọi trang demo ([DoD.md](DoD.md)).

## 2026-11-27: chỉnh chỗ lệch

- **Lớp:** thêm móc chỉnh tay `\apmfirstbase`, `\apmsolskip`, `\apmanswer[thêm]` (mặc định không đổi gì).
- **Demo:** chỉnh khoảng dọc, vị trí ghi chú; ép chữ một câu; thêm hai hình; chừa trống thay cho chữ bị lược. Số trang dưới 5% pixel: 6/13 → 11/13.
