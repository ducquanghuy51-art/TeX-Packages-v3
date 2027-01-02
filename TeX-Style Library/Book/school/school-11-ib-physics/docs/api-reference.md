# Tra cứu lệnh của `school-11-ib-physics`

Trang này chỉ ghi phần **riêng** của gói. Bìa, mục lục, chương, định nghĩa, định lý, ví dụ, bài tập, hình… viết bằng lệnh chung `Book*`: xem [hợp đồng `Book*`](../../../../core/docs/contract.md). Vị trí từng tên trong mã: [`api-map.json`](api-map.json).

Mẫu dùng đủ mọi tên dưới đây: [`examples/showcase.tex`](../examples/showcase.tex).

## Tùy chọn khi nạp

| Tùy chọn | Giá trị | Ý nghĩa |
| :--- | :--- | :--- |
| `mode` | student, teacher, answer | ẩn hay hiện lời giải |
| `locale` | vi, en | nhãn in sẵn |

Gói chỉ có một bảng màu và một khổ sách, nên `theme`, `paper`, `output`, `fonts`, `draft` không đổi gì. Tùy chọn kỹ thuật đặt trước `\documentclass`, ví dụ `\PassOptionsToClass{draftgrid}{school-11-ib-physics}`: `draftgrid` (lưới kiểm tra), `compat-source` (dàn đầu trang đúng như sách mẫu).

Số đo trong các bảng dưới là px của sách mẫu: 1569 px bằng bề ngang trang 612 bp.

## Trong cột chữ

| Tên | Ý nghĩa |
| :--- | :--- |
| `\ibhthree{tên}`, `\ibhfour{tên}` | tiêu đề nhỏ dưới `\BookSubsection`, bậc ba và bậc bốn |
| `\begin{ibbullets}` | danh sách đầu dòng ô vuông màu chương |
| `\ibvec{F}` | ký hiệu vectơ, dùng trong công thức |
| `\ibeq[thụt]{công thức}` | công thức riêng dòng thụt theo đoạn |
| `\ibboxeq[thụt]{công thức}` | như trên, dùng trong lời giải và trong hộp |
| `\begin{ibbandbox}[eq hoặc def]` | dải nền cho công thức hoặc định nghĩa quan trọng |
| `\ibbandeq{công thức}` | một công thức trong dải |

## Hộp

| Tên | Ý nghĩa |
| :--- | :--- |
| `\begin{ibnos}[nhãn][rộng]{chủ đề}` | mục "Bản chất khoa học": nhãn và thanh dọc ở lề |
| `\begin{ibtok}[wide]{chủ đề}` | hộp "Liên hệ ToK"; `wide` cho hộp rộng hết khối |
| `\ibtoklead{câu hỏi}` | câu hỏi dẫn, chữ nghiêng, đứng đầu hộp |
| `\begin{ibpanel}{nhãn}{tiêu đề}` | hộp chuyên đề rộng hết khối; nhãn hai dòng ngắt bằng `\\` |
| `\begin{ibpanelq}` | câu hỏi trong hộp chuyên đề, đánh số riêng từng hộp |
| `\begin{ibpanelparts}` | các ý a, b của một câu trong hộp |

## Bảng

Bảng có số viết bằng `BookTable`: nét ngang, chú thích ở lề. Bảng rộng hơn cột chữ thì trải ra hết khối, chú thích xuống dưới; trong hộp hoặc trang nhiều cột, chú thích nằm ngay dưới bảng. Bảng đôi đếm chung một dãy số với nó. Khóa `columns` nhận thêm kiểu cột rộng cố định của `ibtable` (`L{340}`…); dùng thì đổi kiểu sách phải viết lại khóa này.

| Tên | Ý nghĩa |
| :--- | :--- |
| `\begin{ibtable}[khóa]{cột}{tiêu đề & …}` | bảng dữ liệu; mọi hàng kết thúc bằng `\\`, kể cả hàng cuối |
| `\ibtablepair[khóa]{chú thích}{bảng}{chú thích}{bảng}` | hai bảng cạnh nhau |

- Khóa của `ibtable`: `dense` là `compact`, `relaxed` hoặc `exam`; `width` là `natural`, `column`, `full`, `pair` hoặc một số px.
- Cột rộng theo nội dung: `q` trái, `k` giữa, `v` phải. Cột rộng cố định tính bằng px: `L{..}`, `C{..}`, `R{..}`.

## Hình và đồ thị

Hình đơn viết bằng `BookFigure`. Hình đôi và hình cạnh chữ đếm chung một dãy số với nó.

| Tên | Ý nghĩa |
| :--- | :--- |
| `\ibfigurepair[khóa]{chú thích}{hình}{chú thích}{hình}` | hai hình cạnh nhau, chú thích thẳng hàng |
| `\begin{ibfigureside}[khóa]{chú thích}{hình}` | hình đứng cạnh đoạn chữ; không ngắt trang |
| `\ibpart[màu]{a}{hình}` | nhãn a, b ở góc trên trái của hình ghép |
| `\iberrorpoint{x}{y}{dx}{dy}` | điểm đo có ô sai số, dùng trong `axis` |
| `\iberrorcross{x}{y}{dx}{dy}` | điểm đo đen trắng cho đồ thị đề thi |

- Khóa chung: `before`, `after` (khoảng trên, dưới), `shift` (dời ngang), tính bằng px.
- Khóa của cặp: `span=full` (hết khối, mặc định) hoặc `span=column` (trong cột chữ), `offset` (khoảng giữa hai mép trái).
- Khóa của `ibfigureside`: `mode=M4` hình bên trái, `M5` bên phải, `M6` trong hộp; `split`, `gap`, `drop`.
- Kiểu pgfplots: `ibplot` (đồ thị màu), `ibplot exam` (đồ thị đề thi), `ibsize={rộng}{cao}`, `ibdata` (đường đỏ), `ibfit` (đường xanh).

## Đề thi

Nguồn của câu hỏi viết bằng `\BookSource` ở cuối câu: dòng nghiêng sát phải, có dấu ©.

| Tên | Ý nghĩa |
| :--- | :--- |
| `\ibexampaper{tên}` | tên phần đề trong `BookExam` |

## Mục lục

| Tên | Ý nghĩa |
| :--- | :--- |
| `\ibtocgroup[khoảng]{tên}` | tên nhóm chương trong mục lục; viết trước `\BookChapter` |
| `\ibtocoption{A}` | thẻ "Lựa chọn A" ở lề mục lục, cho chương tự chọn |
| `\ibtocnote{chữ}` | dòng ghi chú trong mục lục |
| `\iburl{địa chỉ}` | địa chỉ mạng |

## Cuối sách

Chỉ mục ghi bằng `\BookIndex` trong bài và in bằng `\BookPrintIndex`: trang riêng ba cột, tự ghi mục lục và đầu trang.

| Tên | Ý nghĩa |
| :--- | :--- |
| `\ibbackmattertitle[khóa]{tên}` | mở một phần cuối sách; tự ghi mục lục và đầu trang. Tên có `\\` thì ghi thêm `toc={tên một dòng}`. Phần không xếp cột, như `ibcredits`, thì ghi `origin=text` |
| `\begin{ibbackcolumns}{2 hoặc 3}` | thân phần cuối sách, xếp 2 hoặc 3 cột |
| `\ibglletter{A}`, `\ibgl{từ}{nghĩa}`, `\ibglsub{chữ}` | chữ cái, mục từ, dòng thêm của bảng thuật ngữ |
| `\ibglnote{chữ}`, `\ibgllevel{chữ}` | lời ghi đầu bảng, tên bậc học |
| `\begin{ibcredits}` | đoạn ghi nguồn chạy liền |
| `\ibcreditentry{trang}{vị trí}{nguồn}`, `\ibcreditalso{vị trí}{nguồn}` | một nguồn; nguồn khác ở cùng trang |

Màu dùng được trong hình: `ibC1` đến `ibC8` (màu theo chương), `ibChapter` (màu chương hiện tại), `ibCyan`, `ibPlotRed`, `ibPlotBlue`, `ibPlotGreen`.
