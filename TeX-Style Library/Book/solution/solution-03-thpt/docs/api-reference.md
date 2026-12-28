# Tra cứu lệnh của `solution-03-thpt`

Trang này chỉ ghi phần **riêng** của gói. Bìa, mục lục, chương, định lý, ví dụ, câu hỏi, đáp án, đề thi… viết bằng lệnh chung `Book*`: xem [hợp đồng `Book*`](../../../../core/docs/contract.md). Vị trí từng tên trong mã: [`api-map.json`](api-map.json).

Mẫu dùng đủ mọi tên dưới đây: [`examples/showcase.tex`](../examples/showcase.tex).

## Tùy chọn khi nạp

| Tùy chọn | Giá trị | Ý nghĩa |
| :--- | :--- | :--- |
| theme | `aops`, `zkai`, `cambridge`, `monochrome` | bảng màu |

Các nhãn in sẵn theo `locale` của `tsbook`. Màu theo bảng màu đang dùng, để vẽ hình: `smPrimary` (cấu trúc), `smAnswer` (đúng), `smScore` (sai, điểm trừ), `smHack` (nhấn), `smBg` (nền nhạt).

## Lời giải từng bước

Dùng trong `BookSolution`. Lời giải có `\smstep`, `\smphase` hay `smtfsolution` thì các khối nối nhau trên nền trang; lời giải thường nằm trong một khối nền nhạt.

| Tên | Ý nghĩa |
| :--- | :--- |
| `\smstep{số}{tên}{nội dung}` | một bước trên trục mốc |
| `\smexplain{công thức}{lý do}` | công thức bên trái, lý do bên phải |
| `\smexplainwide{công thức}{lý do}` | công thức dài hoặc nhiều dòng, lý do ở dưới |
| `\smconc{ý}{Đ hoặc S}{lý do}` | dòng kết luận một ý đúng sai |
| `\begin{smtwoways}{cách 1}{cách 2}` | hai cách giải cạnh nhau |
| `\smwaybreak` | ngăn hai cách trong `smtwoways` |
| `\smimmini[rộng]{lời giải}{hình}` | lời giải bên trái, hình bên phải; rộng là tỉ lệ của hình, hoặc `small`, `medium`, `wide` |

## Câu đúng sai xét từng ý

| Tên | Ý nghĩa |
| :--- | :--- |
| `\begin{smtfsolution}` | đủ bốn ý; tự in dải tổng kết và quy tắc tính điểm |
| `\smtfitem{a)}{mệnh đề}{Đ hoặc S}{chứng minh}` | một ý |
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
| `\smscore{điểm}` | huy hiệu điểm; số âm là điểm trừ |
| `\smtotalscore{điểm}` | tổng điểm |
| `\begin{smrubric}[tên]{tổng}` | bảng barem, tự kiểm tổng các mốc |
| `\smrubrichead{tên nhóm}` | đầu nhóm |
| `\smrubricitem{điểm}{tiêu chí}` | một mốc điểm |
| `\smrubricdeduct{điểm}{lý do}` | một mức trừ |

## Mẹo và máy tính

| Tên | Ý nghĩa |
| :--- | :--- |
| `\begin{smfasttip}[time=...]{tên}` | hộp mẹo giải nhanh |
| `\smformula{công thức}` | công thức nổi bật trong dòng |
| `\smopt{chữ cái}{lý do}{ok hoặc no}` | thử một phương án |
| `\begin{smcasio}{tên}` | quy trình bấm máy |
| `\smcstep{số}{nội dung}` | một bước bấm |
| `\smkey{chữ}`, `\smshift{chữ}`, `\smalpha{chữ}` | phím thường, phím màu SHIFT, phím màu ALPHA |
| `\smthen` | mũi tên nối hai thao tác |
| `\smscreen{nhập}{kết quả}` | màn hình máy tính |

## Bẫy và mở rộng

| Tên | Ý nghĩa |
| :--- | :--- |
| `\begin{smtrap}{tên}` | hộp bẫy mất điểm |
| `\smwrong[điểm trừ]{chữ}`, `\smright{chữ}` | cách làm sai, cách làm chuẩn |
| `\begin{smextend}{tên}` | hộp mở rộng |
| `\smgeneral[nhãn]{công thức}` | công thức tổng quát |
| `\smsimilar{đề}{đáp số}` | bài tự luyện |

## Đồ thị và bảng biến thiên

| Tên | Ý nghĩa |
| :--- | :--- |
| `\smaxes{xmin}{xmax}{ymin}{ymax}` | hệ trục, trong `tikzpicture` |
| `\smplot[màu]{từ}{đến}{biểu thức theo \x}` | một nhánh đồ thị |
| `\smhl{(điểm)}` | chấm nổi bật |
| `\smnote[rộng]{(đích)}{(chỗ đặt)}{chữ}` | chú thích có mũi tên |
| `\smbbt[tên hàm, asym={…}, zero={…}]{mốc x}{dấu}{giá trị}` | bảng biến thiên; `asym` là số thứ tự mốc có tiệm cận, mỗi tiệm cận cần hai giá trị |

## Phân tích đề

| Tên | Ý nghĩa |
| :--- | :--- |
| `\begin{smexamreport}[nb=, th=, vd=, vdc=, time=]` | số câu theo mức độ và thời gian (phút); tự chia thời gian |
| `\smstrategy{điểm}{lời khuyên}` | thẻ chiến lược, tối đa ba thẻ |

## Lỗi thường gặp

| Mã | Cách sửa |
| :--- | :--- |
| `TF-VALUE` | giá trị ý phải là `Đ` hoặc `S` |
| `TF-ITEMS`, `TF-COUNT` | `smtfsolution` cần đúng bốn `\smtfitem` |
| `BBT-LIST` | bảng có $n$ mốc thì cần $n-1$ dấu và $n$ giá trị, cộng một giá trị cho mỗi tiệm cận |
| `IMMINI-TALL` | khối cao hơn một trang nên hình bị xếp xuống dưới: chia nhỏ lời giải |
| `EXAM-ZERO`, `STRATEGY` | tổng số câu phải lớn hơn 0; tối đa ba thẻ chiến lược |
| Tổng barem khác tổng khai báo | sửa điểm các mốc hoặc tổng của `smrubric` |
