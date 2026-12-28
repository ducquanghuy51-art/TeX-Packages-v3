# Tra cứu lệnh của `school-10-alevel-pure`

Trang này chỉ ghi phần **riêng** của gói. Bìa, mục lục, chương, mục tiêu, định lý, ví dụ, bài tập, lời giải… viết bằng lệnh chung `Book*`: xem [hợp đồng `Book*`](../../../../core/docs/contract.md). Vị trí từng tên trong mã: [`api-map.json`](api-map.json).

Mẫu dùng đủ mọi tên dưới đây: [`examples/showcase.tex`](../examples/showcase.tex).

## Tùy chọn khi nạp

| Tùy chọn | Giá trị | Ý nghĩa |
| :--- | :--- | :--- |
| output | screen, print | `screen`: đúng khổ xén; `print`: có tràn lề, chữ đen K100 |
| fonts | free, licensed | `licensed` cần bạn tự có tệp phông |
| draft | false, true | liệt kê trong log các số đo còn là giả định |

Tùy chọn kỹ thuật của lớp đặt trước `\documentclass`, ví dụ `\PassOptionsToClass{debuggrid}{school-10-alevel-pure}`: `proof` (chỉ khổ xén), `debuggrid` (vẽ lưới để kiểm tra).

## Kiến thức cần có và khám phá

| Tên | Ý nghĩa |
| :--- | :--- |
| `\begin{apmprereq}` | bảng ba cột "Kiến thức cần có", đặt sau `BookObjectives` |
| `\apmprereqrow{ở đâu}{cần làm được gì}{câu kiểm tra}` | một hàng của bảng |
| `\apmcellq{số}{câu hỏi}` | câu hỏi trong cột thứ ba |
| `\apmcellpart[thêm]{chữ}{nội dung}` | một ý của câu hỏi; `[thêm]` là khoảng cộng phía trên khi ý có phân số |
| `\begin{apmexplore}[wide]` | hộp khám phá, tự đánh số theo chương; `wide` cho hộp rộng |
| `\apmpills{hàng thẻ}` | hàng thẻ ở đầu hộp khám phá, ngăn bằng `\hfill`; dạng `*` là thẻ lớn |
| `\apmpill[màu]{nội dung}` | một thẻ bo tròn; dạng `*` là thẻ lớn |
| `\apmhandrow{lời}{vế trái}{vế phải}` | một dòng "viết tay", dấu bằng thẳng cột |

## Lời giải có lời bình

Dùng trong `BookSolution` của `BookExample`:

| Tên | Ý nghĩa |
| :--- | :--- |
| `\apmsolrow[ý]{toán}{lời bình}` | một hàng biến đổi, chấm dẫn sang ô lời bình; căn theo `&=`; lời bình tối đa 3 dòng |
| `\apmsolline[ý]{toán}` | như trên, không có lời bình |

## Câu hỏi

| Tên | Ý nghĩa |
| :--- | :--- |
| `\apmmarker{loại}` | dấu tròn ở lề câu hỏi, đặt đầu `BookQuestion`; `ps` là giải quyết vấn đề, `past` là đề thi cũ |
| `\apmcite{nguồn}` | dòng ghi nguồn đề, sát mép phải |
| `\begin{apmcrosstopic}[số]` | khối ôn tập liên chủ đề trên trang riêng, tự vào mục lục; mỗi câu một `\item` |
| `\apmmark{điểm}` | điểm của câu trong `apmcrosstopic` |

## Bảng kiểm cuối chương

`BookSummary` là một trang nền màu. Trong đó dùng thêm:

| Tên | Ý nghĩa |
| :--- | :--- |
| `\apmckgroup{tên}` | tiêu đề nhóm |
| `\apmckitem{nội dung}` | một mục có chấm tròn |
| `\apmckpara{nội dung}` | đoạn không có chấm |
| `\apmckvar{ax + b}` | biểu thức đậm nghiêng trong tiêu đề nhóm |
| `\apmchecktable{cột 1}{cột 2}{cột 3}{các hàng}` | bảng ba cột cuối trang |
| `\apmckrow{…}{…}{…}` | một hàng của bảng |

## Toán và hình

| Tên | Ý nghĩa |
| :--- | :--- |
| `\apmterm{chữ}` | thuật ngữ đậm, có màu |
| `\apmfrac{a}{b}` | phân số cỡ lớn; dạng `*` không đẩy dòng, dùng giữa dòng chữ |
| `\apmarrows` | hai mũi tên chéo, từ một tích tách ra hai trường hợp |
| `\begin{apmfigure}[khóa TikZ]` | `tikzpicture` theo nét và cỡ chữ của gói; đặt trong `BookFigure` để có chú thích |
| `\apmrightangle[góc quay]{(x,y)}` | ký hiệu góc vuông |

## Lỗi thường gặp

| Mã | Ý nghĩa |
| :--- | :--- |
| APM-E05 | hộp cao hơn một trang: hộp của gói không ngắt trang |
| APM-E06 | `BookSummary` dài quá một trang |
| APM-E07 | nạp gói xung đột |
| APM-W03 | ghi chú lề bị đẩy lên vì chạm đáy trang |
| APM-W05 | tên chương quá dài cho đầu trang: dùng khóa `short` |
| APM-W06 | thiếu ảnh mở chương |
| APM-W07 | một mục tiêu dài hơn 3 dòng |
| APM-W10 | lời bình dài hơn 3 dòng |
| APM-W11 | điểm quá rộng so với lề |
| APM-W12 | một câu có hai dấu |
