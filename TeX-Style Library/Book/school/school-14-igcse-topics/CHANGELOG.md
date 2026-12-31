# Changelog

Tất cả các thay đổi đáng chú ý của dự án được ghi nhận tại đây.

## [Unreleased]
- `\igmkeyterm` thành lệnh chung `\BookTerm`, nét vẽ giữ nguyên; tên cũ không còn nhận.
- Số câu từ 10 trở lên lùi sang trái, không chạm chữ của câu.
- `\igmcallout` không nuốt dấu cách phía sau nữa.
- Chỉ biên dịch bằng `lualatex`; máy khác dừng ngay với một dòng báo lỗi của `tsengine`. Chép gói sang máy khác thì chép kèm `core/modules/tsengine.sty` và `tsoptions.sty`.
- Người viết chỉ dùng `Book*` và thành phần riêng của gói. Lệnh trùng `Book*` hoặc chỉ phục vụ dàn trang thành nội bộ (`\igm@…`); danh sách công khai còn lại ở `docs/api-reference.md`.
- `examples/showcase.tex` viết lại bằng `Book*`; bản cũ thành bài thử `tests/cases/native.tex`, trang in không đổi.
- Trang mở chủ đề, trang khám phá và chỉ mục in nhãn tiếng Việt khi `locale=vi`.
- Xóa hồ sơ duyệt cũ, bộ kiểm riêng và kế hoạch cũ của gói; bản in không đổi. README theo mẫu chung của thư viện.
- Tên style và thư mục đổi thành `school-14-igcse-topics`; `tsstyle` và `tctheme` đổi theo. Tên cũ trong `style=` không còn nhận; tên gói LaTeX không đổi.
- Bảy tùy chọn chung `mode`, `output`, `theme`, `locale`, `paper`, `fonts`, `draft` đọc thẳng qua `tsoptions` của lõi; chép gói sang máy khác thì chép kèm `core/modules/tsoptions.sty`. Tên cũ không còn nhận: `mode` → `output`, `fontprofile=substitute/licensed` → `fonts=free/licensed`.
- Tên gói LaTeX trùng tên style: `\documentclass{school-14-igcse-topics}` thay cho `igcsebook`. Mọi tệp mô-đun, lệnh, môi trường, bộ đếm, màu bắt đầu bằng tiền tố `igm`, sau tiền tố viết chữ thường (`\assessment` → `\igmassessment`, `\bookfrac` → `\igmbookfrac`). Tên cũ không còn nhận; bảng tên hiện hành ở `docs/api-map.json`.
- Khởi tạo từ `_template-book-project`.
- Sửa: chữ viết tay (Comic Neue) không còn mất chữ Việt; thêm phông phụ `src/assets/fonts/ComicNeueViet-Regular.otf` (SIL OFL).
- Nối với lõi `tsbook` 2.0: `\documentclass[style=igcse-book]{tsbook}`. Thay adapter v1: bỏ `\BookTitlePage`, `\BookItem`; `\BookQuestion{...}` thành môi trường `BookQuestion`.
- Thêm theme `igcse-book` cho hình của TeX-Compute (`src/def/tctheme-igcse-book.code.tex`): màu chính là màu chương đang mở; thêm màu `igmFigSecond`, `igmFigThird`.
