# Changelog

Tất cả các thay đổi đáng chú ý của dự án được ghi nhận tại đây.

## [Unreleased]
- `\ibkey` thành lệnh chung `\BookTerm`, nét vẽ giữ nguyên; tên cũ không còn nhận.
- `BookConcept` không có `title` thì không in lặp tên khung ở dòng đầu.
- `BookChapter` không có `intro`: chữ đứng ngay sau không còn chạm tên chương.
- `\ibgllevel` không có `\ibglnote` theo sau thì chữ cái hoặc mục từ kế tiếp tự cách ra, không đè lên tên bậc học.
- Chỉ biên dịch bằng `lualatex`; máy khác dừng ngay với một dòng báo lỗi của `tsengine`. Chép gói sang máy khác thì chép kèm `core/modules/tsengine.sty` và `tsoptions.sty`.
- Người viết chỉ dùng `Book*` và thành phần riêng của gói. Lệnh trùng `Book*` hoặc chỉ phục vụ dàn trang thành nội bộ (`\ib@…`); danh sách công khai còn lại ở `docs/api-reference.md`.
- `examples/showcase.tex` viết lại bằng `Book*`; bản cũ thành bài thử `tests/cases/native.tex`, trang in không đổi.
- Nhãn cố định của gói (Liên hệ ToK, Bản chất khoa học, Bảng, xem, tr.) theo `locale`; hình đôi và hình cạnh chữ đếm chung số với `BookFigure`; `\ibbackmattertitle` tự ghi mục lục và đầu trang.
- Ví dụ tích phân chuyển thành bài thử `tests/cases/tich-phan.tex`. Thêm `docs/user-guide.md`.
- Xóa hồ sơ duyệt cũ, bộ kiểm riêng và kế hoạch cũ của gói; bản in không đổi. README theo mẫu chung của thư viện.
- Tên style và thư mục đổi thành `school-11-ib-physics`; `tsstyle` và `tctheme` đổi theo. Tên cũ trong `style=` không còn nhận; tên gói LaTeX không đổi.
- Bảy tùy chọn chung `mode`, `output`, `theme`, `locale`, `paper`, `fonts`, `draft` đọc thẳng qua `tsoptions` của lõi; chép gói sang máy khác thì chép kèm `core/modules/tsoptions.sty`. Tên cũ không còn nhận: bỏ `fonts=substitute/original`.
- Tên gói LaTeX trùng tên style: `\documentclass{school-11-ib-physics}` thay cho `ib-physics`. Mọi tệp mô-đun, lệnh, môi trường, bộ đếm, màu bắt đầu bằng tiền tố `ib`, sau tiền tố viết chữ thường (`\IfIbCompatTF` → `\ibifcompattf`, `\IfIbOpenerSourceTF` → `\ibifopenersourcetf`). Tên cũ không còn nhận; bảng tên hiện hành ở `docs/api-map.json`.
- Khởi tạo từ `_template-book-project`.
- Nối với lõi `tsbook` 2.0: `\documentclass[style=ib-physics]{tsbook}` (`src/modules/*-tsbook.sty`), kèm theme `ib-physics` cho hình của TeX-Compute.
