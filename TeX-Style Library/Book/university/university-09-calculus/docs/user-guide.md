# Hướng dẫn dùng `university-09-calculus`

Giáo trình giải tích: cột chữ kèm cột lề hẹp, trang mở chương có ảnh và khung tóm tắt, bài tập xếp hai cột. Người viết dùng lệnh chung `Book*`; gói lo hình thức.

- Lệnh chung: [hợp đồng `Book*`](../../../../core/docs/contract.md)
- Phần riêng của gói: [api-reference.md](api-reference.md)
- Mẫu đầy đủ: [examples/showcase.tex](../examples/showcase.tex)

## Tài liệu đầu tiên

```latex
\documentclass[style=university-09-calculus]{tsbook}
\BookSetup{title={Giải tích một biến}}
\begin{document}
\BookCover
\BookToc
\BookChapter[intro={Chương này trình bày giới hạn.}]{Giới hạn}
\BookSection{Giới hạn của hàm số}
\begin{BookDefinition}[title={Giới hạn}]
  Ta viết $\lim_{x \to a} f(x) = L$ nếu $f(x)$ gần $L$ tùy ý khi $x$ đủ gần $a$.
\end{BookDefinition}
\begin{calcetquickcheck}
  \begin{BookQuestion} $\lim_{x \to 3} (2x - 1) =$ \calcetexblank. \end{BookQuestion}
\end{calcetquickcheck}
\begin{calcetquickcheckanswers}
  \calcetqcanswer{1}{$5$}
\end{calcetquickcheckanswers}
\end{document}
```

Chạy `latexmk <tệp>.tex` từ thư mục gói; cần ít nhất hai lượt. Gói chạy bằng LuaLaTeX hoặc XeLaTeX.

## Phần lề

- `BookNote`, `\calcettechmastery`, `\calcetmarginphoto` và `BookFigure` với `place=margin` cùng nằm ở lề. Chúng tự xếp chồng, không đè nhau.
- Viết các phần này giữa hai đoạn văn. Tham số `[lệch]` dời xuống thêm vài bp.
- Khối rộng hết khổ như bài tập, tiểu sử tự đứng dưới hình lề gần nhất.

## Bài tập

- `BookExercise` xếp hai cột; một câu không bị tách giữa hai cột trừ khi dài hơn cả cột.
- Cuối mục dùng `calcetquickcheck`; cuối chương dùng `BookExam` hoặc `calcetmakingconnections`.
- Đáp án của `calcetquickcheck` viết riêng trong `calcetquickcheckanswers` và ẩn ở bản học sinh.

## Giới hạn

- Bảng và hình không trôi: chúng đứng đúng chỗ bạn viết.
- Phông tự do thay cho phông của sách mẫu nên bề rộng dòng có khác.
- Mọi số đo và màu nằm ở `src/modules/calcet-tokens.sty`. Quyết định thiết kế nằm ở [adr/](adr/).
