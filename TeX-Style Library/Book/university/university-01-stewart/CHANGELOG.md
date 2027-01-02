# Changelog

Tất cả các thay đổi đáng chú ý của dự án được ghi nhận tại đây.

## [Unreleased]
- Năm lệnh riêng thành lệnh chung `Book*`, nét vẽ giữ nguyên; tên cũ không còn nhận:

  | Tên cũ | Cách viết mới |
  | :--- | :--- |
  | `\stpractice{đề}{đáp số}` | `\begin{BookSimilar}[title=, answer={đáp số}] đề \end{BookSimilar}` |
  | `\begin{stdiscovery}{tên}` | `\begin{BookExplore}[title={tên}, label=]`; nay có số theo chương |
  | `\stbiobox{tên}{năm}{đóng góp}` | `\begin{BookBiography}[name=, years=, role=, image=, credit=] đóng góp \end{BookBiography}`; trong hộp thì in tại chỗ |
  | `\stsolstep{Bước 1. Tên}` | `\BookStep[title={Tên}]{nội dung}`; số tự đếm |
  | `\ststep{1}{tên}{nội dung}` trong `ststrategy` | `\BookStep[title={tên}]{nội dung}` |
- Bỏ `\stbbt`, `\stbbtquad`, `\stbbtcubic`, `\stbbtquartic`: bảng biến thiên dùng `\CalcDrawVariation` hoặc `\CalcDrawFunction` của TeX-Compute (`\usepackage[draw]{fastfunc}`), nét theo theme của gói.
- Theme của gói khai thêm nét cho bảng biến thiên của TeX-Compute (`\CalcDrawVariation`, `\CalcDrawFunction`): khung, nền, dấu, mũi tên, cực trị.
- `stpitfall` → `sttrap`; khóa `linhvuc` của `stmodeling` → `field`, nhận `economics`, `physics`, `biology`, `engineering`. Nhãn in ra không đổi; tên cũ không còn nhận.
- Ví dụ hết đúng cuối trang thì nét kết không rơi sang trang sau; nhãn "Tư duy" không rời dòng công thức.
- `\stexplain` thành lệnh chung `\BookExplain{công thức}{lý do}`, nét vẽ giữ nguyên; tên cũ không còn nhận. Bỏ khóa `layout`, `trial` của lệnh này, gói luôn tự chọn cách xếp; `\sttwocolsol` vẫn có hai khóa đó.
- `\stimmini` thành lệnh chung `\BookSideFigure[width=]{chữ}{hình}`, nét vẽ giữ nguyên; tên cũ không còn nhận. Khóa `align`, `gap` bỏ; gói tự canh như trước.
- `\stkey` thành lệnh chung `\BookKey`, nét vẽ giữ nguyên; tên cũ không còn nhận.
- `BookSummary` hết đúng cuối trang thì nét vàng kết thúc không rơi sang trang sau.
- Mục lục dùng tên ngắn `short` của chương và mục, như đầu trang.
- Câu hỏi mức vận dụng cao: bốn sao và chữ VDC nằm trên một dòng.
- Chỉ biên dịch bằng `lualatex`; máy khác dừng ngay với một dòng báo lỗi của `tsengine`. Chép gói sang máy khác thì chép kèm `core/modules/tsengine.sty` và `tsoptions.sty`. Phần chữ chuyển sang TeX Gyre Termes và TeX Gyre Heros; công thức giữ phông cũ.
- Chữ “Chứng minh” không còn nằm một mình ở cuối trang: khối chứng minh sang trang mới khi chỗ còn lại không đủ bốn dòng.
- `stgraph`: chữ $x$, $y$ nằm ngoài đầu mũi tên, không đè lên số trên trục. `stpitfall`: hai cột sai, đúng cách nhau. `stconcept`: câu hỏi thẳng hàng với câu trả lời.
- Tên tiểu mục không còn nằm trơ ở cuối trang khi ngay sau nó là một khung.
- Câu hỏi ngắn hơn nhãn ở lề (có cả `level` và `marks`) được chừa thêm chỗ, để nhãn của câu sau không đè lên.
- Người viết chỉ dùng `Book*` và thành phần riêng của gói. Lệnh trùng `Book*` hoặc chỉ phục vụ dàn trang thành nội bộ (`\st@…`); danh sách công khai còn lại ở `docs/api-reference.md`.
- `examples/showcase.tex` viết lại bằng `Book*`; bản cũ thành bài thử `tests/cases/native.tex`, trang in không đổi.
- Nhãn của các thành phần riêng đổi theo `locale`.
- Xóa hồ sơ duyệt cũ, bộ kiểm riêng và kế hoạch cũ của gói; bản in không đổi. README theo mẫu chung của thư viện.
- Tên style và thư mục đổi thành `university-01-stewart`; `tsstyle` và `tctheme` đổi theo. Tên cũ trong `style=` không còn nhận; tên gói LaTeX không đổi.
- `stewartvn.sty` tách thành 13 mô-đun `stewartvn-*.sty`. Cách nạp gói và bản in không đổi; chép gói sang máy khác thì chép cả thư mục `src/`.
- Bảy tùy chọn chung `mode`, `output`, `theme`, `locale`, `paper`, `fonts`, `draft` đọc thẳng qua `tsoptions` của lõi; chép gói sang máy khác thì chép kèm `core/modules/tsoptions.sty`.
- Tên gói LaTeX trùng tên style: `\usepackage{university-01-stewart}` thay cho `stewartvn`. Mọi tệp mô-đun, lệnh, môi trường, bộ đếm, màu bắt đầu bằng tiền tố `st`, sau tiền tố viết chữ thường (`\choices` → `\stchoices`, `\immini` → `\stimmini`). Tên cũ không còn nhận; bảng tên hiện hành ở `docs/api-map.json`.
- Khởi tạo từ `_template-book-project`.
- Nối với lõi `tsbook` 2.0: `\documentclass[style=stewart]{tsbook}`. Thay adapter v1: bỏ `\BookTitlePage`, `\BookItem`; `\BookQuestion{...}` thành môi trường `BookQuestion`.
- Thêm `\stsetlabel{<khóa>}{<chữ>}`: đổi được các nhãn vốn viết cứng (Chương, Định nghĩa, Ví dụ...).
- Thêm theme `stewart` cho hình của TeX-Compute (`src/def/tctheme-stewart.code.tex`): bốn bảng màu của gói; `monochrome` tự dùng nét đứt.
