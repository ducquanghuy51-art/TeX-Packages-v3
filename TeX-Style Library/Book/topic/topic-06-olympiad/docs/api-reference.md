# Tra cứu lệnh của `topic-06-olympiad`

Trang này chỉ ghi phần **riêng** của gói. Bìa, mục lục, chương, định lý, chứng minh, ví dụ, bài tập, lời giải… viết bằng lệnh chung `Book*`: xem [hợp đồng `Book*`](../../../../core/docs/contract.md). Vị trí từng tên trong mã: [`api-map.json`](api-map.json).

Mẫu dùng đủ mọi tên dưới đây: [`examples/showcase.tex`](../examples/showcase.tex).

## Tùy chọn

| Tùy chọn | Giá trị | Ý nghĩa |
| :--- | :--- | :--- |
| `theme` (ở lớp `tsbook`) | `egmo`, `springer`, `aops`, `classicbw` | bảng màu |
| `paper` (ở lớp `tsbook`) | `a4`, `a5`, `b5`, `letter` | khổ giấy |

## Bìa và đầu sách

| Tên | Ý nghĩa |
| :--- | :--- |
| `\olcoverfigure{hình}` | hình giữa bìa; đặt trước `\BookCover` |
| `\ollistoftheorems` | danh mục mọi `BookTheorem` có số |
| `\begin{olnotationtable}` | bảng quy ước ký hiệu |
| `\olnotationgroup{nhóm}`, `\olnotation{ký hiệu}{nghĩa}` | tên nhóm và một dòng của bảng |

## Bài toán

| Tên | Ý nghĩa |
| :--- | :--- |
| `\olrating{mohs=30, stars=3, tag={...}}` | độ khó MOHS hoặc số sao, và phân môn; đặt ngay trước `BookExample` hoặc `BookQuestion`, dùng cho một bài |
| `\begin{olmotivation}[tên]` | phân tích cách nghĩ |
| `\olwalkstep{số}{tên bước}` | một bước trong `olmotivation` |
| `\begin{olpostmortem}[tên]` | bình luận sau lời giải |
| `\begin{olclaim}[tên]` | khẳng định trung gian, đếm lại ở mỗi `BookProof` và `BookSolution` |
| `\begin{olclaimproof}[tên]` | chứng minh của khẳng định |
| `\begin{olfeqlist}[P(x,y)]` | bảng các phép thế của phương trình hàm |
| `\olfeqsub[nhãn]{phép thế}{hệ quả}` | một dòng của bảng; nhãn dùng với `\ref` |
| `\begin{olconstruction}{mục tiêu}` | bài cực trị tổ hợp gồm chặn và cấu hình |
| `\olconbound[tên]{chặn}`, `\olconattain[tên]{giá trị}`, `\olconconclude{kết luận}` | ba phần trong `olconstruction` |
| `\begin{oltechniqueatlas}{tên}` | bảng tổng kết phương pháp |
| `\olatlasrow{dấu hiệu}{định lý}{kỹ thuật}` | một dòng của bảng |

## Hình học phẳng

Dùng trong `tikzpicture`; đổi cỡ bằng `[olympscale=1cm]` để chấm điểm và cung góc giữ nguyên cỡ.

| Tên | Ý nghĩa |
| :--- | :--- |
| `\olpoint{điểm}{nhãn}{hướng}` | chấm và ghi tên điểm |
| `\olright[cạnh]{P}{Q}{R}` | góc vuông tại `Q` |
| `\olangle[số cung]{P}{Q}{R}{bán kính}` | góc tại `Q`, ngược chiều kim đồng hồ từ `QP` tới `QR` |
| `\olcircumcenter{O}{A}{B}{C}`, `\olorthocenter{H}{A}{B}{C}` | tâm ngoại tiếp, trực tâm |
| `\olfoot{D}{A}{B}{C}` | chân đường vuông góc từ `A` xuống `BC` |
| `\olcircumcircle[kiểu]{A}{B}{C}` | vẽ đường tròn ngoại tiếp |

Kiểu nét: `olympline`, `olympaux`, `olympcircle`, `olympconcyclic`, `olympradaxis`, `olymppolygon`.

## Đồ thị, bàn cờ, đồ thị tổ hợp

| Tên | Ý nghĩa |
| :--- | :--- |
| `\begin{olplot}[tùy chọn pgfplots]` | hệ trục của gói; nét `olympcurve`, `olympidentity` |
| `\olgrid[cell, chess, swap, dark, light, font]{hàng}{cột}{r/c/màu/chữ, ...}` | lưới ô vuông |
| `\olgridmod[...]{hàng}{cột}{k}` | tô màu theo `(r+c) mod k`, `k` tối đa 4 |
| `\olbrick[kiểu]{r1}{c1}{r2}{c2}` | viên gạch phủ các ô |
| `\olngon[kiểu]{n}{R}{tên}`, `\olngonat[kiểu]{góc}{n}{R}{tên}` | `n` đỉnh đều trên đường tròn |
| `\olngonlabel{số}` | nhãn đỉnh, đổi bằng `\renewcommand` |

Tiếp tuyến và đường mạng nhện: nạp `\usepackage[draw]{fastseq}`, `\usepackage[draw]{fastfunc}` của TeX-Compute; hình tự theo nét của gói. Ngoài `tsbook` thì gọi `\TCTheme{name=topic-06-olympiad}` sau `\begin{document}`. `view=cobweb` vẽ luôn đường cong và đường thẳng `y=x`, nên tiếp tuyến chỉ cần `show=points`; `n` số hạng cho `n-1` bậc.

```latex
\begin{TCFigure}[aspect=0.85, figure-width=7cm, window={0, 1, 0, 0.8}, axes, grid, axis-labels={$x$, $y$}]
  \SeqDrawFormula{recurrence={u_(n+1) = 2.8*u_n*(1 - u_n)}, init=0.2, n=8, view=cobweb, show=none}
  \CalcDrawCalculus{op=tangent, function=2.8*x*(1 - x), at=0.3, show=points}
\end{TCFigure}
```

Kiểu đỉnh và cạnh: `gvertex`, `gvertex A`, `gvertex B`, `gedge`, `garc`, `ghighlight`, `gweak`.

## Ký hiệu toán

| Tên | Ý nghĩa |
| :--- | :--- |
| `\olord`, `\ollcm`, `\olvp[p]`, `\ollegendre{a}{p}` | cấp, bội chung nhỏ nhất, số mũ của `p`, ký hiệu Legendre |
| `\olpow`, `\olradaxis`, `\olcrossratio{A}{B}{C}{D}`, `\oldirectedangle` | phương tích, trục đẳng phương, tỉ số kép, góc định hướng |
| `\olsumcyc`, `\olsumsym` | tổng hoán vị vòng quanh, tổng đối xứng |

## Tài liệu tham khảo

| Tên | Ý nghĩa |
| :--- | :--- |
| `\begin{olbib}` | danh sách tài liệu |
| `\olbibitem{khóa}{tác giả}{tên}{nơi in, năm}` | một mục; trích dẫn bằng `\cite{khóa}` |
