# Hướng dẫn dùng `exam-05-olympiad`

Tuyển tập đề thi Olympic: đề có khung đầu, câu có thẻ và sao độ khó, lời giải kèm mốc điểm ở lề, cuối sách có bảng thống kê và bảng tra cứu theo chuyên đề. Người viết dùng lệnh chung `Book*`; gói lo hình thức.

- Lệnh chung: [hợp đồng `Book*`](../../../../core/docs/contract.md)
- Phần riêng của gói: [api-reference.md](api-reference.md)
- Mẫu đầy đủ: [examples/showcase.tex](../examples/showcase.tex)

## Tài liệu đầu tiên

```latex
\documentclass[style=exam-05-olympiad, mode=teacher]{tsbook}
\BookSetup{title={Tuyển tập đề thi Olympic}}
\begin{document}
\BookCover
\BookToc
\begin{BookExam}[title={Đề số 1}, time={180 phút}]
  \obtopics{Số học}
  \begin{BookQuestion}[level=apply, marks=7]
    Tìm tất cả số nguyên dương $n$ sao cho $3\obdivides 2^n+1$.
    \begin{BookSolution}
      Ta có $\obequivmod{2^n+1}{(-1)^n+1}{3}$ nên $n$ lẻ.\obscore{7}
    \end{BookSolution}
  \end{BookQuestion}
\end{BookExam}
\BookPrintSolutions
\obprintexamstats
\obprinttopicindex
\end{document}
```

Chạy `latexmk <tệp>.tex` từ thư mục gói; cần ít nhất hai lượt. Nên dùng LuaLaTeX; pdfLaTeX cũng chạy.

## Đề và lời giải tách rời

Mặc định `BookSolution` không in tại chỗ mà gom về `\BookPrintSolutions`, nên phần đầu sách chỉ có đề. Muốn lời giải ngay dưới câu thì dùng `[show=inline]`. Bản học sinh: `mode=student`.

## In một màu

`theme=monochrome` đổi mọi màu sang xám.

## Giới hạn

- `BookFigure` luôn đứng giữa dòng. Muốn hình cạnh đề bài thì dùng `obprobfigure`; khối này không ngắt trang.
- Mốc điểm nằm ở lề ngoài, cần hai lượt biên dịch để đúng bên.
