# Tra cứu lệnh của `university-09-calculus`

Trang này chỉ ghi phần **riêng** của gói. Bìa, mục lục, chương, định nghĩa, định lý, ví dụ, bài tập, hình… viết bằng lệnh chung `Book*`: xem [hợp đồng `Book*`](../../../../core/docs/contract.md). Vị trí từng tên trong mã: [`api-map.json`](api-map.json).

Mẫu dùng đủ mọi tên dưới đây: [`examples/showcase.tex`](../examples/showcase.tex).

## Tùy chọn khi nạp

| Tùy chọn | Giá trị | Ý nghĩa |
| :--- | :--- | :--- |
| output | screen, print | màu RGB hay CMYK |
| locale | vi, en | nhãn in sẵn |
| fonts | free, licensed | `licensed` cần bạn tự có tệp phông |
| draft | false, true | bản nháp |

Tùy chọn kỹ thuật của lớp đặt trước `\documentclass`, ví dụ `\PassOptionsToClass{math=stix}{university-09-calculus}`: `math` (`termes`, `stix`), `exset` (`flow`, `newpage`: tập bài sang trang mới), `oneside`, `twoside`, `grid=on` (lưới kiểm tra), `trim=crop` (dấu cắt).

## Đầu sách và mở chương

| Tên | Ý nghĩa |
| :--- | :--- |
| `\begin{calcetreviewers}` | danh sách người đọc phản biện, ba cột |
| `\calcetreviewer{tên}[cơ quan]` | một người trong danh sách |
| `\begin{calcetwidepar}` | đoạn rộng hết khối chữ |
| `\calcetchapternote{chữ}` | lời ghi ở trang mở chương, viết trước `\BookChapter` |

## Trong cột chữ

| Tên | Ý nghĩa |
| :--- | :--- |
| `\calcetrunin{tiêu đề}` | tiêu đề nhỏ nằm ngay đầu đoạn |
| `\calcetterm{chữ}` | thuật ngữ đậm nghiêng |
| `\calcetann{biểu thức}{lời}` | lời chú dưới một phần của công thức |
| `\calcetexampledisplayend` | đặt sau công thức riêng dòng khi ví dụ kết thúc bằng công thức đó, để dấu kết nằm đúng chỗ |
| `\begin{calcetbiography}` | khung tiểu sử hai cột |
| `\calcetbiographyimage{tệp}` | chân dung, viết trước khung |
| `\calcetbiographycredit{chữ}` | nguồn ảnh, viết trước khung |
| `\calcetbioname{tên}` | tên nhân vật trong khung |
| `\calcetbioyears{năm}` | năm sinh, năm mất trong khung |

## Bảng, đồ thị, ảnh lề

| Tên | Ý nghĩa |
| :--- | :--- |
| `\begin{calcettable}[khóa]{cột}` | bảng có khung, tự đánh số; khóa `align` (`left`, `center`, `right`, `block`), `width`, `size`, `caption` |
| `\begin{calcetopentable}[khóa]{cột}` | bảng chỉ có nét ngang, dùng `\toprule`, `\midrule`, `\bottomrule` |
| `\calcetvdots` | ba chấm dọc trong ô |
| `\begin{calcetgraphpanel}[khóa]` | nền lưới có hai trục, vẽ tiếp bằng TikZ, đơn vị bp; khóa `width`, `height`, `step`, `ox`, `oy`, `frame` |
| `\calcetsubfig{(a)}{hình}` | hình con có nhãn, đặt trong `BookFigure` |
| `\calcetmarginphoto[lệch]{nguồn}{chú thích}` | ảnh ở lề |
| `\calcetmarginphotoimage{tệp}` | tệp của ảnh lề kế tiếp; không khai thì in khung xám |
| `\calcettechmastery[lệch]{chữ}` | hộp lề về công cụ tính |

Kiểu nét dùng trong `calcetgraphpanel`: `calcet curve`, `calcet area`, `calcet arrow`, `calcet dot`, `calcet open dot`, `calcet figtext`.

## Khối bài riêng

Câu hỏi bên trong vẫn viết bằng `BookQuestion`, đếm lại từ 1 ở mỗi khối.

| Tên | Ý nghĩa |
| :--- | :--- |
| `\begin{calcetquickcheck}[title=, accent=]` | kiểm tra nhanh cuối mục |
| `\begin{calcetquickcheckanswers}` | dòng đáp án của khối trên; chỉ in khi `mode=teacher` |
| `\calcetqcanswer{số}{đáp án}` | một đáp án trong dòng đó |
| `\begin{calcetmakingconnections}[title=, accent=]` | trang bài liên hệ, có dải nền |
| `\begin{calcetfocusonconcepts}` | khung câu hỏi khái niệm, đặt trong `BookExercise` |
| `\calcetexgroup[biểu tượng]{1--4}{đề chung}` | dòng dẫn cho một nhóm câu trong `BookExercise` |
| `\calcetexblank` | chỗ trống để điền |
| `\calcetexwriting` | nhãn "Viết" ở đầu câu tự luận |
| `\calcettechicon{loại}` | biểu tượng `graph` (vẽ đồ thị) hoặc `cas` (đại số ký hiệu) |

`accent` nhận `red`, `blue`, `teal`, `orange`.

## Lỗi thường gặp

| Thông báo | Cách sửa |
| :--- | :--- |
| `Rerun to get the Focus on Concepts frames`, `Making Connections band` | biên dịch thêm một lượt |
| `focusonconcepts outside an exercise block` | đặt trong `BookExercise` hoặc một khối bài |
| `margin item pushed above the page bottom` | lề hết chỗ: chuyển bớt sang trang khác |
| `Exercise … is taller than a column` | câu quá dài, gói cho phép ngắt cột |
