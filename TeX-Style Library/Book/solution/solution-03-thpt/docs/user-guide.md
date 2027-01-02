# Hướng dẫn dùng `solution-03-thpt`

Sách lời giải đề thi THPT khổ A4: câu hỏi có nhãn, sao mức độ và dạng bài; lời giải theo trục mốc, kèm barem, bẫy mất điểm và cách bấm máy. Người viết dùng lệnh chung `Book*`; gói lo hình thức.

- Lệnh chung: [hợp đồng `Book*`](../../../../core/docs/contract.md)
- Phần riêng của gói: [api-reference.md](api-reference.md)
- Mẫu đầy đủ: [examples/showcase.tex](../examples/showcase.tex)

## Tài liệu đầu tiên

```latex
\documentclass[style=solution-03-thpt, mode=teacher]{tsbook}
\BookSetup{title={Lời giải đề số 1}}
\begin{document}
\BookCover
\begin{BookExam}[title={Đề số 1}, code=101, time={90 phút}]
  \begin{BookQuestion}[type=mcq, level=apply, title={Cực trị hàm số}]
    Tìm $m$ để hàm số $y=x^3-3x^2+mx-1$ có hai điểm cực trị.
    \BookChoice{$m\ge 3$}\BookChoice{$m>3$}\BookChoice[correct]{$m<3$}\BookChoice{$m\le 3$}
    \begin{BookSolution}
      \BookStep[title={Tính đạo hàm}]{\BookExplain{y'=3x^2-6x+m}{Tham số $m$ giữ nguyên.}}
      \BookStep[title={Đặt điều kiện}]{\BookExplain{\Delta'=9-3m>0}{Hai nghiệm phân biệt.}}
    \end{BookSolution}
  \end{BookQuestion}
\end{BookExam}
\BookPrintAnswers
\end{document}
```

Chạy `latexmk <tệp>.tex` từ thư mục gói; cần ít nhất hai lượt. Chỉ dùng LuaLaTeX.

## Trình tự một lời giải

1. `BookHint` cho định hướng.
2. `\BookStep` cho từng bước, `\BookScore` ở cuối mỗi ý được điểm.
3. `\BookAnswer` hoặc phương án `correct` cho kết quả; bảng đáp án cuối sách lấy từ đây.
4. Sau câu hỏi: `smtrap`, `smtip`, `smcasio`, `smrubric`, `BookExtend`, `BookSimilar` khi cần.

## In một màu

`theme=monochrome` đổi mọi màu sang xám; đồ thị phân biệt nhánh bằng nét đứt.

## Giới hạn

- `BookFigure` luôn đứng giữa dòng. Muốn hình cạnh lời giải thì dùng `\BookSideFigure`.
- Khối `\BookSideFigure` và `smtwoways` không ngắt trang.
