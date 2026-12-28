# Tra cứu lệnh của `exam-05-olympiad`

Trang này chỉ ghi phần **riêng** của gói. Bìa, mục lục, chương, định lý, câu hỏi, lời giải, đề thi… viết bằng lệnh chung `Book*`: xem [hợp đồng `Book*`](../../../../core/docs/contract.md). Vị trí từng tên trong mã: [`api-map.json`](api-map.json).

Mẫu dùng đủ mọi tên dưới đây: [`examples/showcase.tex`](../examples/showcase.tex).

## Tùy chọn khi nạp

| Tùy chọn | Giá trị | Ý nghĩa |
| :--- | :--- | :--- |
| theme | `navy`, `crimson`, `emerald`, `monochrome` | bảng màu |
| paper | `a4`, `b5` | khổ giấy; bỏ trống thì dùng khổ 17 × 24 cm |

## Lời giải

| Tên | Ý nghĩa |
| :--- | :--- |
| `\begin{obclaim}[tên]` | khẳng định, đánh số lại ở mỗi lời giải |
| `\begin{obproofofclaim}[tên]` | chứng minh khẳng định, kết thúc bằng hình thoi |
| `\obscore{điểm}` | mốc điểm ở lề ngoài; tổng các mốc được so với `marks` của câu |
| `\begin{obmarkscheme}` | thang điểm, tự cộng tổng |
| `\obmarkitem{điểm}{ý chấm}` | một dòng của thang điểm |

## Ghi chú sau câu hỏi

Mỗi môi trường nhận `[tên]` để thay nhãn mặc định.

| Tên | Ý nghĩa |
| :--- | :--- |
| `\begin{obremark}` | nhận xét |
| `\begin{obextension}` | mở rộng |
| `\begin{obcommentary}` | bình luận |
| `\begin{obgeneralization}` | bài toán tổng quát |
| `\begin{obsimilarprob}[tieude=..., dapso=...]` | bài toán tương tự, có đáp số ngắn |

## Hình cạnh đề

| Tên | Ý nghĩa |
| :--- | :--- |
| `\begin{obprobfigure}[tỉ lệ]{hình}` | chữ bên trái, hình bên phải; tỉ lệ bề rộng của hình, mặc định `0.38` |

## Chuyên đề và thống kê

Gói tự ghi lại mọi `BookExam` và các `BookQuestion` bên trong. Số sao lấy từ `level`: 1, 2, 3 và 5 sao.

| Tên | Ý nghĩa |
| :--- | :--- |
| `\obtopics{A, B}` | chuyên đề của câu; đặt ngay trước `BookQuestion` |
| `\obsettopicorder{A, B, C}` | thứ tự chuyên đề trong bảng tra cứu |
| `\obprintexamstats` | bảng số câu, tổng điểm, độ khó trung bình của từng đề |
| `\obprinttopicindex` | bảng tra cứu câu theo chuyên đề |

## Ký hiệu toán

| Tên | Ý nghĩa |
| :--- | :--- |
| `\obsumcyc`, `\obprodcyc`, `\obsumsym` | tổng hoán vị, tích hoán vị, tổng đối xứng |
| `\obdivides`, `\obndivides` | chia hết, không chia hết |
| `\obequivmod{a}{b}{m}`, `\obnequivmod{a}{b}{m}` | đồng dư, không đồng dư |
| `\oblcm`, `\obord` | bội chung nhỏ nhất, cấp |
| `\obfloor{x}`, `\obceil{x}` | phần nguyên dưới, phần nguyên trên |
| `\obabs{x}`, `\obnorm{x}` | giá trị tuyệt đối, chuẩn; bản có `*` tự giãn theo nội dung |
| `\obang{60}` | số đo góc theo độ |

## Lỗi thường gặp

| Hiện tượng | Cách sửa |
| :--- | :--- |
| Cảnh báo tổng mốc điểm lệch | sửa các `\obscore` hoặc `marks` của câu cho khớp |
| Mốc điểm hay số trang hiện sai chỗ, hiện `?` | biên dịch thêm một lượt |
| Câu không có trong bảng tra cứu | đặt `\obtopics` ngay trước câu; câu phải nằm trong `BookExam` |
