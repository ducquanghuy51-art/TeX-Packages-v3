# Hướng dẫn dùng `university-01-stewart`

Giáo trình khổ A4 có cột ghi chú ở lề ngoài, màu đỏ thẫm và vàng, lời giải kèm lý do từng bước. Người viết dùng lệnh chung `Book*`; gói lo hình thức.

- Lệnh chung: [hợp đồng `Book*`](../../../../core/docs/contract.md)
- Phần riêng của gói: [api-reference.md](api-reference.md)
- Mẫu đầy đủ: [examples/showcase.tex](../examples/showcase.tex)

## Tài liệu đầu tiên

```latex
\documentclass[style=university-01-stewart, theme=oxford]{tsbook}
\BookSetup{title={Giải tích 12}}
\begin{document}
\BookCover
\BookToc
\BookChapter[short={Khảo sát}]{Khảo sát hàm số và ứng dụng}
\BookSection{Cực trị của hàm số}
\begin{BookExample}[title={Cực trị của hàm bậc hai}]
  Tìm cực trị của $y=x^2-4x+3$.
  \begin{BookSolution}
    \BookExplain{y'=2x-4}{Đạo hàm của hàm bậc hai.}
    \stconclusion{hàm số đạt cực tiểu tại $x=2$.}
  \end{BookSolution}
\end{BookExample}
\end{document}
```

Chạy `latexmk <tệp>.tex` từ thư mục gói; cần ít nhất hai lượt, vì cột ghi chú và các dải tràn lề dựa vào vị trí trang.

## In sách

- Gói dàn trang hai mặt: ghi chú ở lề ngoài, chương mở ở trang phải, trang chèn thêm để trắng hoàn toàn.
- Lề gáy 20 mm cộng 4 mm chừa đóng gáy; lề ngoài 52 mm gồm cột ghi chú 38 mm.
- In trên A4, lật cạnh dài, kích thước 100%.

## Đầu trang

- Trang trái ghi tên chương, trang phải ghi tên mục đang đọc.
- Tên dài quá thì bị rút bằng dấu ba chấm: đặt tên ngắn bằng khóa `short`.

## Lời giải

- `\BookExplain` và `\sttwocolsol` tự chọn hai cột hay xếp chồng theo độ dài. Muốn cố định thì dùng khóa `layout`.
- Lời giải, ví dụ và các hộp phương pháp ngắt trang được; `BookExplore` và `\stresult` thì không.

## Giới hạn

- `BookNote` và `BookBiography` nằm ở cột lề. Trong hộp không có cột lề nên cả hai in tại chỗ.
- `BookBiography` đặt được ngay giữa đoạn văn: đoạn văn không bị ngắt.
