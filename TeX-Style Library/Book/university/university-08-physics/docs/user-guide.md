# Hướng dẫn dùng `university-08-physics`

Giáo trình vật lý đại học: cột chữ 65,5% kèm cột lề ngoài 31%, trang mở chương có khối ảnh lớn, ví dụ hai cột, trang tóm tắt nền kem. Người viết dùng lệnh chung `Book*`; gói lo hình thức.

- Lệnh chung: [hợp đồng `Book*`](../../../../core/docs/contract.md)
- Phần riêng của gói: [api-reference.md](api-reference.md)
- Mẫu đầy đủ: [examples/showcase.tex](../examples/showcase.tex)

## Tài liệu đầu tiên

```latex
\documentclass[style=university-08-physics]{tsbook}
\BookSetup{title={Vật lý đại cương}}
\begin{document}
\BookCover
\BookToc
\BookChapter[intro={Vật lý bắt đầu từ phép đo.}]{Đo lường}
\begin{BookObjectives}
  \item Đổi được đơn vị.
\end{BookObjectives}
\BookSection{Đơn vị}
\begin{BookExample}[title={Đổi vận tốc}]
  Đổi $90\,\mathrm{km/h}$ sang mét trên giây.
  \begin{BookSolution}
    \BookStep[title={Thực hiện}]{$90/3{,}6=25$, vậy tốc độ là $25\,\mathrm{m/s}$.}
  \end{BookSolution}
\end{BookExample}
\end{document}
```

Chạy `latexmk <tệp>.tex` từ thư mục gói; cần ít nhất hai lượt. Chỉ dùng LuaLaTeX.

## Mở chương

- `image` của `\BookChapter` là ảnh lớn đầu trang; bỏ trống thì để nền xám.
- `BookObjectives` đứng ngay sau `\BookChapter` thì vào cột bên của trang mở chương.
- `intro` mở đầu bằng một chữ cái thì chữ đó thành chữ lớn ba dòng.

## Cột lề

`\BookNote`, `BookCue`, `BookBiography` và `BookFigure` với `place=margin` nằm ở cột lề, tự xếp chồng. Cột lề hết chỗ thì ghi chú chờ sang trang sau, gần đoạn văn đầu tiên. Trong hộp hoặc trong hai cột thì chúng đứng trong dòng chữ. Hình rộng trọn trang dùng `place=wide`.

## Tóm tắt chương

`BookSummary` là trang riêng nền kem. Đoạn chữ thường xếp hai cột; từ `\ptsummaryrow` đầu tiên trở đi, nội dung rộng trọn trang. Vì vậy viết đoạn chữ trước, hàng sau. `\ptkeytermsblock` đặt ngay sau `BookSummary`, ở đầu trang bài tập.

## Bảng và bước

- `BookTable` rộng trọn cột chính. Cột `l`, `c`, `r` rộng theo chữ, cột `X` chia phần còn lại; bảng `l X` giữ tỉ lệ 32 : 68. Gói tự kẻ giữa các hàng, nên nét kẻ viết tay (`\hline`) bị bỏ.
- Bảng dài tự sang trang, hàng đầu lặp lại.
- Tên của `\BookStep` in đỏ, chữ hoa, không số; bước không tên thì ghi "Bước 2".
- `image` của `BookBiography` trỏ tới tệp chưa có, ví dụ `image=none`, thì để khối xám 3:4; bỏ trống thì không có ảnh.

## Giới hạn

- Một hàng `\ptsummaryrow` và khối `\ptkeytermsblock` không ngắt trang; dài hơn một trang thì gói báo lỗi.
- `BookTable` trong hộp hoặc trong hai cột không lặp lại hàng tiêu đề khi sang trang.
- Quyết định thiết kế nằm ở [adr/](adr/).
