# Changelog

Tất cả các thay đổi đáng chú ý của dự án được ghi nhận tại đây.

## [Unreleased]
- Lưới bài tập gần hết trang: câu không vừa thì sang trang sau, trước có thể tràn một dòng xuống chân trang.
- Chỉ biên dịch bằng `lualatex`; máy khác dừng ngay với một dòng báo lỗi của `tsengine`. Chép gói sang máy khác thì chép kèm `core/modules/tsengine.sty` và `tsoptions.sty`. Bỏ tùy chọn `allowpdftex`.
- Người viết chỉ dùng `Book*` và thành phần riêng của gói. Lệnh trùng `Book*` hoặc chỉ phục vụ dàn trang thành nội bộ (`\pt@…`); danh sách công khai còn lại ở `docs/api-reference.md`.
- `examples/showcase.tex` viết lại bằng `Book*`; bản cũ thành bài thử `tests/cases/native.tex`, trang in không đổi.
- Khung nhà nghiên cứu tự vào cột lề; hàng tóm tắt và hộp thuật ngữ đặt được trong `BookSummary` và giữa trang thường.
- Nhãn cố định của các thành phần riêng đổi theo `locale`. Thêm kiểu TikZ `labelserif` cho nhãn công thức.
- Hai tài liệu ví dụ cũ chuyển thành bài thử ở `tests/cases/`.
- Xóa hồ sơ duyệt cũ, bộ kiểm riêng và kế hoạch cũ của gói; bản in không đổi. README theo mẫu chung của thư viện.
- Tên style và thư mục đổi thành `university-08-physics`; `tsstyle` và `tctheme` đổi theo. Tên cũ trong `style=` không còn nhận; tên gói LaTeX không đổi.
- Hình `figures/*.tikz` chuyển từ `src/` sang `examples/`; tệp thử `qg_phase*_test.tex` và `tests/edge/` vào `tests/cases/`.
- Bảy tùy chọn chung `mode`, `output`, `theme`, `locale`, `paper`, `fonts`, `draft` đọc thẳng qua `tsoptions` của lõi; chép gói sang máy khác thì chép kèm `core/modules/tsoptions.sty`.
- Tên gói LaTeX trùng tên style: `\usepackage{university-08-physics}` thay cho `pearson_physics_pages`. Mọi tệp mô-đun, lệnh, môi trường, bộ đếm, màu bắt đầu bằng tiền tố `pt`, sau tiền tố viết chữ thường (`\AcademicZebraTable` → `\ptacademiczebratable`, `\BodyRow` → `\ptbodyrow`). Tên cũ không còn nhận; bảng tên hiện hành ở `docs/api-map.json`.
- Khởi tạo từ `_template-book-project`.
- Nối với lõi `tsbook` 2.0: `\documentclass[style=university-physics]{tsbook}` (`src/modules/*-tsbook.sty`), kèm theme `university-physics` cho hình của TeX-Compute.
