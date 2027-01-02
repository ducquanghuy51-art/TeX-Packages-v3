# Changelog

Tất cả các thay đổi đáng chú ý của dự án được ghi nhận tại đây.

## [Unreleased]
- Tập bài, đề thi bắt đầu gần cuối trang: câu đầu không vừa phần còn lại thì đầu đề và câu cùng sang trang sau (kéo theo tên mục đứng ngay trên); trước đây câu rơi vào cột phải và tràn xuống số trang. Câu mở đầu cột phải mà cao hơn phần còn lại thì cũng vậy. Câu cao hơn cả cột dưới đầu đề thì được phép gãy. Bài thử: `tests/cases/exercise-page-end.tex`, `tests/cases/exercise-right-column.tex`.
- `\calcetterm` thành lệnh chung `\BookTerm`, nét vẽ giữ nguyên; tên cũ không còn nhận.
- Trang mở chương: khoảng cách giữa các chữ của tên chương theo đúng cỡ chữ, trước quá hẹp.
- Chỉ biên dịch bằng `lualatex`; máy khác dừng ngay với một dòng báo lỗi của `tsengine`. Chép gói sang máy khác thì chép kèm `core/modules/tsengine.sty` và `tsoptions.sty`.
- Người viết chỉ dùng `Book*` và thành phần riêng của gói. Lệnh trùng `Book*` hoặc chỉ phục vụ dàn trang thành nội bộ (`\calcet@…`); danh sách công khai còn lại ở `docs/api-reference.md`.
- `examples/showcase.tex` viết lại bằng `Book*`; bản cũ thành bài thử `tests/cases/native.tex`, trang in không đổi.
- Khối bài riêng của gói nhận `BookQuestion`; đáp án kiểm tra nhanh theo `mode` của `tsbook`.
- Xóa hồ sơ duyệt cũ, bộ kiểm riêng và kế hoạch cũ của gói; bản in không đổi. README theo mẫu chung của thư viện.
- Tên style và thư mục đổi thành `university-09-calculus`; `tsstyle` và `tctheme` đổi theo. Tên cũ trong `style=` không còn nhận; tên gói LaTeX không đổi.
- Bảy tùy chọn chung `mode`, `output`, `theme`, `locale`, `paper`, `fonts`, `draft` đọc thẳng qua `tsoptions` của lõi; chép gói sang máy khác thì chép kèm `core/modules/tsoptions.sty`. Tên cũ không còn nhận: `print`/`screen` → `output=`, `solutions=on/off` → `mode=teacher/student`, `lang=english/vietnamese` → `locale=en/vi`, `fonts=libre` → `free`, bỏ `final`.
- Tên gói LaTeX trùng tên style: `\documentclass{university-09-calculus}` thay cho `calcet`. Mọi tệp mô-đun, lệnh, môi trường, bộ đếm, màu bắt đầu bằng tiền tố `calcet`, sau tiền tố viết chữ thường (`\biography` → `\calcetbiography`, `\biographycredit` → `\calcetbiographycredit`). Tên cũ không còn nhận; bảng tên hiện hành ở `docs/api-map.json`.
- Khởi tạo từ `_template-book-project`.
- Nối với lõi `tsbook` 2.0: `\documentclass[style=calcet]{tsbook}`. Thay adapter v1: bỏ `\BookTitlePage`, `\BookItem`; `\BookQuestion{...}` thành môi trường `BookQuestion`.
- Thêm theme `calcet` cho hình của TeX-Compute (`src/def/tctheme-calcet.code.tex`): màu và nét hình của gói.
