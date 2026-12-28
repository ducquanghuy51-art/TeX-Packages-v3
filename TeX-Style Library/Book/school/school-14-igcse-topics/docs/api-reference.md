# Tra cứu lệnh của `school-14-igcse-topics`

Trang này chỉ ghi phần **riêng** của gói. Bìa, mục lục, chương, định lý, ví dụ, bài tập, lời giải… viết bằng lệnh chung `Book*`: xem [hợp đồng `Book*`](../../../../core/docs/contract.md). Vị trí từng tên trong mã: [`api-map.json`](api-map.json).

Mẫu dùng đủ mọi tên dưới đây: [`examples/showcase.tex`](../examples/showcase.tex).

## Tùy chọn khi nạp

| Tùy chọn | Giá trị | Ý nghĩa |
| :--- | :--- | :--- |
| output | screen, print | `print`: giấy lớn hơn khổ xén, có TrimBox, BleedBox và dấu cắt |
| fonts | free, licensed | `licensed` cần bạn tự có tệp phông |
| draft | false, true | ảnh thành khung, bỏ bóng; vị trí không đổi |

Tùy chọn kỹ thuật của lớp đặt trước `\documentclass`, ví dụ `\PassOptionsToClass{pagegroup=cmyk}{school-14-igcse-topics}`:

| Tùy chọn | Giá trị | Ý nghĩa |
| :--- | :--- | :--- |
| pagegroup | none, cmyk | nhóm màu trang khi in |
| marginrule | true, false | đường chấm ở cột lề |
| showframe | false, true | vẽ khung để kiểm tra |

## Chủ đề

| Tên | Ý nghĩa |
| :--- | :--- |
| `\begin{igmtopicopener}[khóa]{tên}` | trang đôi mở chủ đề, luôn bắt đầu ở trang chẵn; khóa `photo`, `photo-y`, `width`, `height`, `rule-right` |
| `\igmpanelchapter[tên]{mã yêu cầu}` | một dòng chương trên bảng nội dung của trang mở |
| `\begin{igmsyllabus}[open=, chamfer-y=]` | bảng yêu cầu; `open=bottom` là mảnh ở chân trang trái, `open=top` là mảnh nối ở trang phải |
| `\igmsylentry{mã}{nội dung}` | một yêu cầu |
| `\igmsylcolumnbreak` | sang cột của bảng yêu cầu |
| `\begin{igmhistorycard}[khóa]{tiêu đề}` | thẻ lịch sử toán học; khóa `top`, `bottom`, `narrow`, `pad` |
| `\igmportrait[khóa]{tệp}{chú thích}` | chân dung trong thẻ, viết đầu tiên; khóa `width`, `height`, `right`, `top` |
| `\igmhistvar{x}` | biến trong thẻ lịch sử |
| `\igmhistop{=}` | dấu phép tính trong thẻ lịch sử |
| `\igmtopic{tên}` | mở chủ đề không có trang đôi; tối đa 9 chủ đề, mỗi chủ đề một màu |
| `\begin{igmcore}` | phần chung: đường lề xanh |
| `\begin{igmextended}` | phần mở rộng: đường lề tím |

## Trang khám phá

| Tên | Ý nghĩa |
| :--- | :--- |
| `\igminvestigation` | trang khám phá cuối chủ đề; cần có chủ đề trước đó |
| `\igminvestigationstep{số}{tên bước}` | tiêu đề một bước |
| `\begin{igminvquestions}[spaced]` | câu hỏi đánh số, mỗi câu một `\item`; lồng được hai cấp |

## Lời ghi lề và hình

| Tên | Ý nghĩa |
| :--- | :--- |
| `\igmcalloutanchor{tên}` | đặt mốc trên dòng chữ |
| `\igmcallout[khóa]{lời}` | lời ghi tay ở lề, có mũi tên tới mốc; khóa `to` (bắt buộc), `shift`, `bend`, `width`, `at`, `tail`, `tip` |
| `\igmmarginfig[khóa]{tệp}` | hình ở cột lề, viết ngay trước đoạn liên quan; khóa `width`, `height`, `x`, `shift` |
| `\begin{igmquestionfigure}[khóa]` | lưới hình của một câu hỏi, mỗi hình một `\figitem[width=,height=]{tệp}{chú thích}`; khóa `columns`, `labels` |
| `\igmimage{tệp}{rộng}{cao}` | ảnh theo cỡ định sẵn; thiếu tệp thì vẽ khung giữ chỗ |
| `\begin{igmfullwidth}` | nội dung rộng hết khối chữ thay vì cột thân |

## Bảng và ký hiệu

| Tên | Ý nghĩa |
| :--- | :--- |
| `\begin{igmdottedtable}[khóa]` | bảng kẻ chấm; dạng sẵn `xy`, `bank`, `ladder`, hoặc `widths={{52bp},{44bp}}`; khóa khác `align`, `x`, `rowheight`, `headheight`, `headrow`, `headcol`; không ngắt trang |
| `\begin{igmfactorladder}` | bậc thang phân tích thừa số |
| `\igmtblvar{x}` | biến ở ô tiêu đề của bảng |
| `\begin{igmeqrow}` | một hàng nhiều phương trình |
| `\igmeqsep` | khoảng ngăn trong `igmeqrow` |
| `\igmbookfrac[thin, nolead]{a}{b}` | phân số đậm kiểu của sách, dùng cả ngoài toán |
| `\igmrecur{3}` | dấu chấm trên chữ số tuần hoàn |
| `\igmnset` | tập số tự nhiên; tương tự với ba lệnh dưới |
| `\igmzset` | tập số nguyên |
| `\igmqset` | tập số hữu tỉ |
| `\igmrset` | tập số thực |
| `\igmminus` | dấu trừ trong dòng chữ |
| `\igmdegreesc` | độ C, viết sau số |
| `\igmkeyterm{chữ}` | thuật ngữ in đậm |
| `\igmleadin{chữ}` | câu dẫn vào danh sách |
| `\igmdim{tên}` | số đo của gói, ví dụ `\igmdim{col/body-w}` là bề rộng cột thân |

## Chỉ mục

| Tên | Ý nghĩa |
| :--- | :--- |
| `\igmidx[sort=, range=]{mục!mục con}` | ghi một mục; tiếng Việt phải có `sort=` viết không dấu; `range=begin` và `range=end` cho dải trang |
| `\igmidxsee{mục}{đích}` | dòng "xem thêm" |
| `\igmprintbookindex` | in trang chỉ mục |
| `\igmtocback{tên}{trang}` | thêm dòng cuối sách vào mục lục; trang để trống là trang hiện tại |

Không dùng `\index` chuẩn.

## Lỗi thường gặp

| Thông báo | Cách sửa |
| :--- | :--- |
| `no-topic` | gọi `\igmtopic` hoặc `igmtopicopener` trước trang khám phá |
| `no-target`, `anchor-lost` | mốc và lời ghi lề phải cùng trang, sau mốc phải có chữ |
| `widths`, `too-wide` | khai `widths` đủ số cột, hoặc thu hẹp bảng |
| `overflow` ở trang mở chủ đề | rút bớt chữ: các khối này không tự co |
| `empty` ở chỉ mục | biên dịch bằng `latexmk` để chạy bước sắp chỉ mục |
| `amssymb` xung đột | bỏ gói đó: `unicode-math` đã có các ký hiệu |
