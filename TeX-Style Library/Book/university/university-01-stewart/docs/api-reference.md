# Tra cứu lệnh của `university-01-stewart`

Trang này chỉ ghi phần **riêng** của gói. Bìa, mục lục, chương, định lý, ví dụ, bài tập, lời giải… viết bằng lệnh chung `Book*`: xem [hợp đồng `Book*`](../../../../core/docs/contract.md). Vị trí từng tên trong mã: [`api-map.json`](api-map.json).

Mẫu dùng đủ mọi tên dưới đây: [`examples/showcase.tex`](../examples/showcase.tex).

## Tùy chọn khi nạp

| Tùy chọn | Giá trị | Ý nghĩa |
| :--- | :--- | :--- |
| theme | `stewart`, `cambridge`, `oxford`, `monochrome` | bảng màu |

Các nhãn in sẵn theo `locale` của `tsbook`. Màu theo bảng màu đang dùng, để vẽ hình: `stCrimson`, `stSlate`, `stBlue`, `stGold`, `stWarmBg`, `stPastel`.

## Lý thuyết

| Tên | Ý nghĩa |
| :--- | :--- |
| `\begin{stdiscovery}{tên}` | hộp khám phá; không ngắt trang |
| `\stformula[nhãn]{số hoặc auto}{công thức}` | công thức đóng khung, có số; `auto` là tự đánh số |
| `\stbiobox{tên}{năm}{đóng góp}` | hộp tiểu sử ở cột lề; đặt trong đoạn văn, không đặt trong hộp khác |

## Lời giải có giải thích

Dùng trong `BookSolution`.

| Tên | Ý nghĩa |
| :--- | :--- |
| `\stsolstep{tên bước}` | tên bước, luôn đi cùng dòng sau |
| `\stexplain[khóa]{công thức}{lý do}` | một dòng biến đổi, lý do ở cột phải |
| `\sttwocolsol[tên cột phải][khóa]{bài làm}{phân tích}` | hai cột: bài làm và phân tích |
| `\stconclusion{chữ}` | dòng "Kết luận", không tách khỏi dòng trước |
| `\stresult{tính toán}{kết luận}` | bước tính cuối và kết luận trong một khối không ngắt trang |
| `\stpractice{đề}{đáp số}` | bài luyện tương tự, đặt cuối `BookExample`; đáp số in ở mọi chế độ |

Khóa của `\stexplain` và `\sttwocolsol`:

| Khóa | Giá trị | Mặc định | Ý nghĩa |
| :--- | :--- | :--- | :--- |
| layout | `auto`, `columns`, `stacked` | `auto` | `auto` đo thử: vừa thì xếp hai cột, dài quá thì xếp chồng và ngắt trang được |
| trial | `true`, `false` | `true` | tắt phép đo thử; khi đó `auto` là `stacked` |

Nội dung có `layout=auto` được dựng hai lần để đo. Lệnh ghi ra tệp hay đổi giá trị toàn cục thì đặt `layout=columns` hoặc `stacked`.

## Hộp phương pháp

| Tên | Ý nghĩa |
| :--- | :--- |
| `\begin{ststrategy}{tên}` | phương pháp từng bước; mỗi bước là `\ststep{số}{tên bước}{nội dung}` |
| `\begin{stpitfall}{tên}` | sai lầm thường gặp |
| `\stcompare{sai}{đúng}` | một cặp trong `stpitfall`, lặp lại được |
| `\stwhy{chữ}` | giải thích trong `stpitfall` |
| `\begin{sttip}{tên}` | mẹo giải nhanh |
| `\sttipitem{điều kiện}{công thức}` | một dòng trong `sttip` |
| `\sttipcasio{phím}{ghi chú}` | cách bấm máy trong `sttip` |
| `\stkey{chữ}` | một phím máy tính |

## Bài toán thực tế

| Tên | Ý nghĩa |
| :--- | :--- |
| `\begin{stmodeling}[linhvuc=...]{tên}` | bài mô hình hóa; lĩnh vực `Kinh tế` (mặc định), `Vật lý`, `Sinh học`, `Kỹ thuật` quyết định màu và nhãn |
| `\stmodelphase{số}{tên}` | một giai đoạn trong `stmodeling` |
| `\begin{stproject}[nhãn]{tên}` | dự án, có dòng trong mục lục |
| `\stprojfig[cao]{mã TikZ}{chú thích}` | hình của dự án, gốc tọa độ ở tâm khung; cao mặc định `4.6cm` |
| `\begin{stprojq}` | danh sách câu hỏi của dự án, mỗi câu là một `\item` |

## Bảng biến thiên và đồ thị

| Tên | Ý nghĩa |
| :--- | :--- |
| `\stbbt[khóa]{mốc x}{dấu}{giá trị}` | bảng tổng quát: $n$ mốc, $n-1$ dấu, $n$ giá trị, ngăn bằng dấu phẩy |
| `\stbbtquad[khóa]{x0}{y0}` | hàm bậc hai |
| `\stbbtcubic[khóa]{x1}{x2}{y1}{y2}` | hàm bậc ba có hai cực trị |
| `\stbbtquartic[khóa]{x1}{x2}{x3}{y1}{y2}{y3}` | hàm bậc bốn có ba cực trị |
| `\begin{stgraph}[xmin=, xmax=, ymin=, ymax=, unit=, ticks=]` | hệ trục có lưới; bên trong là mã TikZ |
| `\stimmini[ratio=, align=, gap=]{chữ}{hình}` | chữ bên trái, hình bên phải; `align` nhận `auto`, `t`, `c`, `b` |

Thêm dấu `*` ngay sau tên lệnh bảng (`\stbbt*`) để căn giữa cả bảng.

| Khóa của bảng | Mặc định | Ý nghĩa |
| :--- | :--- | :--- |
| colw, lw | `1.7`, `1.15` | bề rộng một khoảng và cột nhãn (cm) |
| xlabel, dlabel, flabel | $x$, $y'$, $y$ | nhãn ba hàng |
| a | `+` | dấu hệ số cao nhất, chỉ ở ba lệnh tắt |

## Bài tập và tổng kết

| Tên | Ý nghĩa |
| :--- | :--- |
| `\stexpart{nhãn}{tên}{lời dẫn}` | thanh chia phần trong `BookExercise` |
| `\sticon[tỉ lệ]{tên}` | biểu tượng loại bài: `graph`, `cas`, `real` |
| `\sticonlegend` | dòng chú giải ba biểu tượng |
| `\begin{stchapterreview}[lời dẫn]` | trang tự kiểm tra cuối chương, sang trang mới |
| `\stconcept{câu hỏi}{trả lời}` | một khái niệm |
| `\stcformula{tên}{công thức}` | một công thức |
| `\stmindmap{tâm}{tên 1}{ý 1}…{tên 4}{ý 4}` | sơ đồ bốn nhánh, đặt cuối `stchapterreview` |
| `\stmmitem{chữ}` | một ý trong nhánh |

## Lỗi thường gặp

| Mã | Cách sửa |
| :--- | :--- |
| `STV-CHOICE` | giá trị không có trong danh sách, ví dụ `linhvuc` hay tên biểu tượng; gói dùng giá trị mặc định |
| `STV-NUMBER`, `STV-POSITIVE`, `STV-DIMENSION` | số đo phải là số dương, ví dụ chiều cao hình, tỉ lệ biểu tượng |
