# Hướng dẫn dùng `school-12-igcse-math`

Giáo khoa toán theo chương trình Cambridge IGCSE: cột chữ kèm cột lề bên trái cho từ khóa, mục tiêu và ghi chú; mỗi chương một màu. Người viết dùng lệnh chung `Book*`; gói lo hình thức.

- Lệnh chung: [hợp đồng `Book*`](../../../../core/docs/contract.md)
- Phần riêng của gói: [api-reference.md](api-reference.md)
- Mẫu đầy đủ: [examples/showcase.tex](../examples/showcase.tex)
- Quyết định thiết kế: [design/blueprint.md](../design/blueprint.md)

## Tài liệu đầu tiên

```latex
\documentclass[style=school-12-igcse-math]{tsbook}
\BookSetup{title={Toán IGCSE}}
\begin{document}
\BookCover
\BookToc
\igcunit{1}{Số học}
\BookChapter[intro={Chương này ôn lại các loại số.}]{Số và phép tính}
\igckeywords{\item số nguyên tố \item ước số}
\begin{BookObjectives}
  \item nhận ra số nguyên tố
\end{BookObjectives}
\BookSection{Các loại số}
Số lớn hơn 1 chỉ có hai ước gọi là \igckeyword{số nguyên tố}.
\begin{BookExample}
  Rút gọn tỉ số $24 : 36$.
  \igcwecell{$24 : 36 = 2 : 3$}{Chia cả hai số cho 12.}
\end{BookExample}
\end{document}
```

Chạy `latexmk <tệp>.tex` từ thư mục gói; cần ít nhất hai lượt. Gói chạy bằng LuaLaTeX.

## Phông

Sách mẫu dùng Dax, Formata và Minion Pro, là phông bản quyền. Có phông thì đặt `\newcommand\igcfontpath{D:/phong/}` trước `\documentclass`. Không có thì nạp với `fonts=free`.

## Cột lề

- `BookRecall`, `BookCue`, `BookNote`, `\igcfastforward` và `BookFigure` với `place=margin` nằm ở cột lề. Chúng tự xếp chồng và tự né ví dụ, tên bài tập, số mục.
- Viết ghi chú ngay trước đoạn văn liên quan. Trang hết chỗ thì ghi chú sang trang sau.
- Mục trong `\igckeywords` tự xuống dòng; `\igcbr` để ép ngắt.

## Giới hạn

- Sách luôn in hai mặt; cỡ chữ cố định.
- Có sáu màu phần và bốn màu chương, dùng xoay vòng theo số chương.
- Hình và bảng không trôi: chúng đứng đúng chỗ bạn viết.
