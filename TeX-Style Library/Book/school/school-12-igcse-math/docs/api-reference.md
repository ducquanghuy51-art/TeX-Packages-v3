# Tra cứu lệnh của `school-12-igcse-math`

Trang này chỉ ghi phần **riêng** của gói. Bìa, mục lục, chương, định nghĩa, định lý, ví dụ, bài tập, hình… viết bằng lệnh chung `Book*`: xem [hợp đồng `Book*`](../../../../core/docs/contract.md). Vị trí từng tên trong mã: [`api-map.json`](api-map.json).

Mẫu dùng mọi thành phần dưới đây: [`examples/showcase.tex`](../examples/showcase.tex).

## Tùy chọn khi nạp

| Tùy chọn | Giá trị | Ý nghĩa |
| :--- | :--- | :--- |
| `mode` | student, teacher, answer | ẩn hay hiện lời giải |
| `locale` | vi, en | nhãn in sẵn |
| `output` | print, screen | `screen` thêm liên kết bấm được |
| `fonts` | licensed, free | phông của bạn, hoặc phông tự do trong TeX Live |

Tùy chọn kỹ thuật đặt trước `\documentclass`, ví dụ `\PassOptionsToClass{proof}{school-12-igcse-math}`: `proof` (bỏ tranh nền), `debuggrid` (lưới kiểm tra), `chaptercolor=1` đến `4` (một màu cho mọi chương).

## Phông

Ba tên này khai trước `\documentclass`, chỉ cần khi dùng `fonts=licensed`.

| Tên | Ý nghĩa |
| :--- | :--- |
| `\igcfontpath` | thư mục phông, kết thúc bằng `/` |
| `\igcfontmapoverrides` | các dòng `\igcfontmap` khi tệp phông của bạn có tên khác |
| `\igcfontmap{tên gói cần}{tên tệp}` | nối một tên phông với một tệp |

## Mở chương

| Tên | Ý nghĩa |
| :--- | :--- |
| `\igcunit{số}{tên}` | mở phần mới (1 đến 6), viết trước `\BookChapter`; hiện ở mục lục và chân trang |
| `\igckeywords{\item … \item …}` | hộp từ khóa ở cột lề, viết ngay sau `\BookChapter` và trước `BookObjectives`; mục nâng cao viết `\igcextendeditem` thay cho `\item` |
| `\igcbr` | ép xuống dòng trong một mục từ khóa |

## Trong cột chữ

| Tên | Ý nghĩa |
| :--- | :--- |
| `\igckeyword{chữ}` | thuật ngữ đậm |
| `\igcrunin{chữ}` | chữ đậm đầu đoạn, kèm dấu hai chấm |
| `\igclivingmaths` | tiêu đề nhỏ "Toán trong đời sống" |
| `\igcfastforward{chữ}` | ghi chú lề báo phần sẽ gặp ở sau; chiều ngược lại là `BookRecall` |
| `\igcdefinitiontable{đầu 1}{đầu 2}{đầu 3}{các hàng}` | bảng định nghĩa ba cột |
| `\igcdefrow{ô 1}{ô 2}{ô 3}` | một hàng của bảng |
| `\igcblank` | ô trống để điền |
| `\igccalckey{=}` | phím máy tính cầm tay |

## Ví dụ, bài tập, cuối chương

| Tên | Ý nghĩa |
| :--- | :--- |
| `\igcwecell[nhãn]{bài làm}{giải thích}` | hai ô trắng cạnh nhau trong `BookExample` |
| `\igcnumberbox{2,9,15}` | khung số cho sẵn, đặt đầu `BookExercise` |
| `\igcsummarycolumn{tên cột}{\item …}` | một cột của `BookSummary`; dùng hai lần cho hai cột |
| `\igcexamsection{tên}` | tên nhóm câu trong `BookExam` |
| `\igcexamsource{nguồn}` | nguồn của câu hỏi, chữ nghiêng canh phải |

## Hình

Đặt các hình này trong `BookFigure`.

| Tên | Ý nghĩa |
| :--- | :--- |
| `\igcsieve[khóa]{số khoanh}{số gạch}` | bảng số 1 đến 100; khóa `cellw`, `cellh`, `size` |
| `\igcnumberline{từ}{đến}{khoảng cách}` | trục số, mỗi số nguyên một vạch |
| `\igcbodmasline{…}` | một dòng của khối chữ BODMAS |
| `\igcbodmasword[màu]{B}{rackets}` | một từ, chữ đầu to và có màu: `igcBodmasB`, `igcBodmasO`, `igcBodmasDM`, `igcBodmasAS` |
| `\begin{igcgraph}[khóa]` | đồ thị đường; khóa `w`, `h`, `xmax`, `ymin`, `ymax`, `xfine`, `yfine` |
| `\igcgridlines` | lưới và hai trục |
| `\igcxtick{x}{nhãn}`, `\igcytick{y}{nhãn}` | nhãn trên trục |
| `\igcpolyline{x/y, x/y}` | đường gấp khúc |
| `\igcdots[màu]{x/y, x/y}` | các điểm |

## Cuối sách

| Tên | Ý nghĩa |
| :--- | :--- |
| `\begin{igcacknowledgements}` | trang lời cảm ơn |
| `\igcacklead{câu}`, `\igcacknote{đoạn}` | câu mở đầu in đậm, đoạn thường |
| `\begin{igccredits}`, `\igccredit{nhãn}{nguồn}` | danh sách nguồn viết liền, cách nhau bằng dấu chấm phẩy |
