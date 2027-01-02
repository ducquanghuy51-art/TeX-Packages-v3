# Changelog

Tất cả các thay đổi đáng chú ý của dự án được ghi nhận tại đây.

## [Unreleased]
- Điểm thành phần thành lệnh chung, nét vẽ giữ nguyên; tên cũ không còn nhận. Tổng các mốc được so với `marks` của câu.

  | Tên cũ | Cách viết mới |
  | :--- | :--- |
  | `\vnthptscoring{0,5 điểm}` | `\BookScore{0,5}`: chỉ ghi số, chữ "điểm" do gói thêm; số âm là mức trừ |

- `\vnthpttfitem`: giá trị ý là `true` hoặc `false` thay cho `D`, `S`; giá trị khác báo lỗi.
- `\vnthptimmini` thành lệnh chung `\BookSideFigure[width=]{chữ}{hình}`, nét vẽ giữ nguyên; tên cũ không còn nhận.
- `\vnthptprintanswersheet`: đề không khai môn thì đầu phiếu không in dấu gạch thừa.
- Chỉ biên dịch bằng `lualatex`; máy khác dừng ngay với một dòng báo lỗi của `tsengine`. Chép gói sang máy khác thì chép kèm `core/modules/tsengine.sty` và `tsoptions.sty`.
- Câu `type=short` đã in đáp án thì không in thêm hàng ô điền.
- Người viết chỉ dùng `Book*` và thành phần riêng của gói. Lệnh trùng `Book*` hoặc chỉ phục vụ dàn trang thành nội bộ (`\vnthpt@…`); danh sách công khai còn lại ở `docs/api-reference.md`.
- `examples/showcase.tex` viết lại bằng `Book*`; bản cũ thành bài thử `tests/cases/native.tex`, trang in không đổi.
- `\vnthptprintanswersheet`, `\vnthptprintmatrix`, `\vnthptprintscorecard` dùng được trong `BookExam`; số đề là tham số tùy chọn.
- Bìa, trang tên sách và trang xuất bản lấy thông tin từ `\BookSetup`.
- Bỏ tệp phụ `.vndata`: công cụ đọc nó không có trong kho.
- Nhãn cố định của các thành phần riêng đổi theo `locale`.
- Xóa hồ sơ duyệt cũ, bộ kiểm riêng và kế hoạch cũ của gói; bản in không đổi. README theo mẫu chung của thư viện.
- Tên style và thư mục đổi thành `exam-04-thpt`; `tsstyle` và `tctheme` đổi theo. Tên cũ trong `style=` không còn nhận; tên gói LaTeX không đổi.
- Bảy tùy chọn chung `mode`, `output`, `theme`, `locale`, `paper`, `fonts`, `draft` đọc thẳng qua `tsoptions` của lõi; chép gói sang máy khác thì chép kèm `core/modules/tsoptions.sty`. Tên cũ không còn nhận: `print` → `output=print`.
- Nối với lõi `tsbook` 2.0: `\documentclass[style=thpt]{tsbook}` (`src/modules/thpt-tsbook.sty`), kèm theme `thpt` cho hình của TeX-Compute.
- Tên gói LaTeX trùng tên style: `\usepackage{exam-04-thpt}` thay cho `vnthptbook`. Mọi tệp mô-đun, lệnh, môi trường, bộ đếm, màu bắt đầu bằng tiền tố `vnthpt`, sau tiền tố viết chữ thường (`\BookJacketLayout` → `\vnthptbookjacketlayout`, `\SetBookAuthor` → `\vnthptsetbookauthor`). Tên cũ không còn nhận; bảng tên hiện hành ở `docs/api-map.json`.
- Khởi tạo từ `_template-book-project`.
