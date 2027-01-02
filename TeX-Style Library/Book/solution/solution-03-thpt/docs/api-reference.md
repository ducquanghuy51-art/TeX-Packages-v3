# Tra cứu lệnh của `solution-03-thpt`

Trang này chỉ ghi phần **riêng** của gói. Bìa, mục lục, chương, định lý, ví dụ, câu hỏi, đáp án, đề thi… viết bằng lệnh chung `Book*`: xem [hợp đồng `Book*`](../../../../core/docs/contract.md). Vị trí từng tên trong mã: [`api-map.json`](api-map.json).

Mẫu dùng đủ mọi tên dưới đây: [`examples/showcase.tex`](../examples/showcase.tex).

## Tùy chọn khi nạp

| Tùy chọn | Giá trị | Ý nghĩa |
| :--- | :--- | :--- |
| theme | `aops`, `zkai`, `cambridge`, `monochrome` | bảng màu |

Các nhãn in sẵn theo `locale` của `tsbook`. Màu theo bảng màu đang dùng, để vẽ hình: `smPrimary` (cấu trúc), `smAnswer` (đúng), `smScore` (sai, điểm trừ), `smHack` (nhấn), `smBg` (nền nhạt).

## Kết luận và hai cách giải

Dùng trong `BookSolution`. Lời giải có `\BookStep`, `\smphase` hay `smtfsolution` thì các khối nối nhau trên nền trang; lời giải thường nằm trong một khối nền nhạt. `\BookStep` đếm lại từ 1 ở mỗi lời giải, mỗi cách trong `smtwoways`, mỗi `\smphase` và mỗi `\smtfitem`.

| Tên | Ý nghĩa |
| :--- | :--- |
| `\smconc{ý}{true hoặc false}{lý do}` | dòng kết luận một ý đúng sai |
| `\begin{smtwoways}{cách 1}{cách 2}` | hai cách giải cạnh nhau |
| `\smwaybreak` | ngăn hai cách trong `smtwoways` |

## Câu đúng sai xét từng ý

| Tên | Ý nghĩa |
| :--- | :--- |
| `\begin{smtfsolution}` | đủ bốn ý; tự in dải tổng kết và quy tắc tính điểm |
| `\smtfitem{a)}{mệnh đề}{true hoặc false}{chứng minh}` | một ý |
| `\smtfstep{số}{tên}` | bước nhỏ trong chứng minh |
| `\smtfwhy{chữ}` | lý do đúng hoặc chỗ sai, tự chọn theo ý |

## Bài toán thực tế

| Tên | Ý nghĩa |
| :--- | :--- |
| `\smphase{1, 2 hoặc 3}{tên}{nội dung}` | một giai đoạn, mỗi giai đoạn một màu |
| `\smcheck{nội dung}` | hộp kiểm tra độ hợp lý |
| `\smplaus{đại lượng}{giá trị}{cách ước lượng}{ok hoặc no}` | một dòng trong `\smcheck` |

## Barem

| Tên | Ý nghĩa |
| :--- | :--- |
| `\smtotalscore{điểm}` | tổng điểm |
| `\begin{smrubric}[tên]{tổng}` | bảng barem, tự kiểm tổng các mốc |
| `\smrubrichead{tên nhóm}` | đầu nhóm |
| `\smrubricitem{điểm}{tiêu chí}` | một mốc điểm |
| `\smrubricdeduct{điểm}{lý do}` | một mức trừ |

## Mẹo và máy tính

| Tên | Ý nghĩa |
| :--- | :--- |
| `\begin{smtip}[time=...]{tên}` | hộp mẹo giải nhanh |
| `\smformula{công thức}` | công thức nổi bật trong dòng |
| `\smopt{chữ cái}{lý do}{ok hoặc no}` | thử một phương án |
| `\begin{smcasio}{tên}` | quy trình bấm máy |
| `\smcstep{số}{nội dung}` | một bước bấm |
| `\smshift{chữ}`, `\smalpha{chữ}` | phím màu SHIFT, phím màu ALPHA |
| `\smthen` | mũi tên nối hai thao tác |
| `\smscreen{nhập}{kết quả}` | màn hình máy tính |

## Bẫy và mở rộng

| Tên | Ý nghĩa |
| :--- | :--- |
| `\begin{smtrap}{tên}` | hộp bẫy mất điểm |
| `\smwrong[điểm trừ]{chữ}`, `\smright{chữ}` | cách làm sai, cách làm chuẩn |
| `\smgeneral[nhãn]{công thức}` | công thức tổng quát, thường đặt trong `BookExtend` |

`BookSimilar` đặt trong `BookExtend` thì được đánh số: TỰ LUYỆN 1, 2…; đứng một mình thì không có số.

## Đồ thị và bảng biến thiên

| Tên | Ý nghĩa |
| :--- | :--- |
| `\smhl{(điểm)}` | chấm nổi bật, trong `TCFigure` hoặc `tikzpicture` |
| `\smnote[rộng]{(đích)}{(chỗ đặt)}{chữ}` | chú thích có mũi tên |

Đồ thị: nạp `\usepackage[draw]{fastfunc}` của TeX-Compute rồi vẽ trong `TCFigure`. Trục và đường cong tự theo nét của gói; `show=monotonicity` tô xanh khoảng đồng biến, đỏ khoảng nghịch biến (theme `monochrome`: nét đứt). `aspect` là chiều cao chia chiều rộng của hình. Tọa độ viết theo trục:

```latex
\begin{TCFigure}[figure-width=5.8cm, aspect=0.75, axes, ticks=false, axis-labels={$x$, $y$}]
  \CalcDrawFunction{expr=-x^3+3x^2-1, domain={[-0.9, 2.9]}, show=monotonicity}
  \smhl{(0,-1)}\smhl{(2,3)}
  \smnote[1.75cm]{(2,3)}{(3.05,3.55)}{Điểm cực đại $(2;3)$}
\end{TCFigure}
```

Bảng biến thiên: nạp `\usepackage[draw]{fastfunc}` của TeX-Compute rồi viết `\CalcDrawVariation{at={-inf, 0, 2, +inf}, signs={-, +, -}, values={+inf, -1, 3, -inf}}`; bảng tự theo nét của gói. Cho công thức thì `\CalcDrawFunction{expr=..., view=variation-table}` tự tính cả bảng.

## Phân tích đề

| Tên | Ý nghĩa |
| :--- | :--- |
| `\begin{smexamreport}[nb=, th=, vd=, vdc=, time=]` | số câu theo mức độ và thời gian (phút); tự chia thời gian |
| `\smstrategy{điểm}{lời khuyên}` | thẻ chiến lược, tối đa ba thẻ |

## Lỗi thường gặp

| Mã | Cách sửa |
| :--- | :--- |
| `TF-VALUE` | giá trị ý phải là `true` hoặc `false` |
| `TF-ITEMS`, `TF-COUNT` | `smtfsolution` cần đúng bốn `\smtfitem` |
| `IMMINI-TALL` | khối cao hơn một trang nên hình bị xếp xuống dưới: chia nhỏ lời giải |
| `EXAM-ZERO`, `STRATEGY` | tổng số câu phải lớn hơn 0; tối đa ba thẻ chiến lược |
| Tổng barem khác tổng khai báo | sửa điểm các mốc hoặc tổng của `smrubric` |
