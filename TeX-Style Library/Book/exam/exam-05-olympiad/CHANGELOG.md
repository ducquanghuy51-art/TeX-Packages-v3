# Nhật ký thay đổi `olympiadbook.sty`

## [Unreleased]
- Ba lệnh riêng thành lệnh chung, nét vẽ giữ nguyên; tên cũ không còn nhận:

  | Tên cũ | Cách viết mới |
  | :--- | :--- |
  | `\obscore{2}` | `\BookScore{2}`; số âm là mức trừ, in dấu trừ ở lề |
  | `\begin{obextension}[tên]` | `\begin{BookExtend}[title={tên}]`; thêm `kind=challenge` cho phần thử thách |
  | `\begin{obsimilarprob}[title=..., answer=...]` | `\begin{BookSimilar}[title=..., answer=...]` |

  `title` nay in sau nhãn có sẵn, không thay nhãn. Tổng các mốc điểm do lõi so với `marks`; gói chỉ còn so tổng của `obrubric`.
- `obproofofclaim` → `obclaimproof`; `obmarkscheme`, `\obmarkitem` → `obrubric`, `\obrubricitem`. Khóa của `obsimilarprob`: `tieude`, `dapso` → `title`, `answer`; khóa lạ báo lỗi. Tên cũ không còn nhận.
- Chỉ biên dịch bằng `lualatex`; máy khác dừng ngay với một dòng báo lỗi của `tsengine`. Chép gói sang máy khác thì chép kèm `core/modules/tsengine.sty` và `tsoptions.sty`.
- Người viết chỉ dùng `Book*` và thành phần riêng của gói. Lệnh trùng `Book*` hoặc chỉ phục vụ dàn trang thành nội bộ (`\ob@…`); danh sách công khai còn lại ở `docs/api-reference.md`.
- `examples/showcase.tex` viết lại bằng `Book*`; bản cũ thành bài thử `tests/cases/native.tex`, trang in không đổi.
- Bảng thống kê và bảng tra cứu chuyên đề chạy được với `BookExam`, `BookQuestion`; chuyên đề khai bằng `\obtopics`. Tổng các mốc `\BookScore` được so với `marks` của câu.
- Tên gói LaTeX trùng tên style: `\usepackage{exam-05-olympiad}` thay cho `olympiadbook`. Mọi tệp mô-đun, lệnh, môi trường, bộ đếm, màu bắt đầu bằng tiền tố `ob`, sau tiền tố viết chữ thường (`\bookauthor` → `\obbookauthor`, `\bookedition` → `\obbookedition`). Tên cũ không còn nhận; bảng tên hiện hành ở `docs/api-map.json`.
- Xóa hồ sơ duyệt cũ, bộ kiểm riêng và kế hoạch cũ của gói; bản in không đổi. README theo mẫu chung của thư viện.
- Tên style và thư mục đổi thành `exam-05-olympiad`; `tsstyle` và `tctheme` đổi theo. Tên cũ trong `style=` không còn nhận; tên gói LaTeX không đổi.

- `olympiadbook.sty` tách thành 10 mô-đun `ob-*.sty`. Cách nạp gói và bản in không đổi; chép gói sang máy khác thì chép cả thư mục `src/`.
- Bảy tùy chọn chung `mode`, `output`, `theme`, `locale`, `paper`, `fonts`, `draft` đọc thẳng qua `tsoptions` của lõi; chép gói sang máy khác thì chép kèm `core/modules/tsoptions.sty`. Tên cũ không còn nhận: `mode=full/examonly` → `teacher/student`, `lang` → `locale`, `print`/`screen` → `output=print/screen`.
- Nối với lõi `tsbook` 2.0: `\documentclass[style=contest]{tsbook}` (`src/modules/ob-tsbook.sty`), kèm theme `contest` cho hình của TeX-Compute.

## v2.1 — 2026-11-09

Chi tiết từng lỗi và cách kiểm chứng: `DanhGia_olympiadbook_2026-11-09_0952.md`, `DanhGiaLai_olympiadbook_2026-11-09_1223.md`.

### Tuỳ chọn mới

`bleed`, `cropmarks`, `screen`, `mathmacros`, `auxdir`, `fullref`. Khoá mới của `examset`: `tenngan`/`shorttitle`.

### Sửa lỗi nội dung

- `[` ở đầu lời giải không còn bị coi là tiêu đề.
- `similarprob` giữ đúng tiêu đề và đáp số ở mọi chế độ.
- `mode=examonly` không còn lộ lời giải đặt ngoài `problem`.
- Liên kết tới bài toán đúng trang.
- `table`/`figure` trong đề và trong các hộp không còn làm mất nội dung; được đặt tại chỗ.

### In ấn

- TrimBox/BleedBox, phần tràn lề, dấu xén.
- `print=true` có tác dụng cả khi `xcolor` đã nạp trước.
- Tăng tương phản khi in xám.
- PDF có `/Lang`.

### Thiết kế

- Khoảng cách từ đúng trên bìa và trang Phần; tên sách tự giảm cỡ cho vừa bìa; tên Phần ngắt dòng cân đối.
- Mục lục mỗi đề một dòng.
- `font=pagella` đồng bộ chữ và toán trên XeTeX/LuaTeX.
- Đầu trang đúng ở `examstart=flow`; `examstart=right` áp dụng cả Phần 2; lớp `oneside` có bố cục riêng.

### Chịu lỗi

- Kiểm tra giá trị tuỳ chọn, độ khó, điểm, `tongdiem`, độ dài; kiểm tra ngữ cảnh sử dụng.
- Thông báo tập trung trong một bảng, theo `lang`.
- Nhận `diem=1,5`, `tongdiem=20,5` không cần ngoặc.
- Lệnh và định lý do người dùng tự định nghĩa được ưu tiên.

### Bảo trì

- Tài liệu `HuongDan_olympiadbook.md`, bộ kiểm thử `tests/run_tests.py`.
- Dọn mã, thống nhất tên expl3.

### Thay đổi có thể ảnh hưởng tài liệu đã viết

- `[…]` làm tiêu đề phải nằm trên dòng `\begin{solution}`.
- `problem` ngoài `examset`, lồng `examset` hoặc `problem` báo lỗi.
- `table`/`figure` trong đề và các hộp không còn trôi.
- `bleed`, `binding` chỉ nhận độ dài không âm với đơn vị tuyệt đối.
- `font=pagella` nạp `unicode-math` và dùng TeX Gyre Heros.
- `examstart=right` tạo thêm trang trắng ở Phần 2 để lời giải mở ở trang lẻ.

## v2.0 — 2026-10-30

Bản gốc (Master Edition).
