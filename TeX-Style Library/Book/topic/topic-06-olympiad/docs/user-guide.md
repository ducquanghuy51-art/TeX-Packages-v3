# Hướng dẫn dùng `topic-06-olympiad`

Chuyên đề bồi dưỡng học sinh giỏi: mỗi chương là một chuyên đề có trang mở và tóm tắt, định lý có vạch màu theo loại, bài toán ghi nguồn và độ khó, hình vẽ bằng TikZ. Người viết dùng lệnh chung `Book*`; gói lo hình thức.

- Lệnh chung: [hợp đồng `Book*`](../../../../core/docs/contract.md)
- Phần riêng của gói: [api-reference.md](api-reference.md)
- Mẫu đầy đủ: [examples/showcase.tex](../examples/showcase.tex)

## Tài liệu đầu tiên

```latex
\documentclass[style=topic-06-olympiad, mode=teacher]{tsbook}
\BookSetup{title={Chuyên đề Số học}}
\begin{document}
\BookCover
\BookToc
\BookChapter[intro={Tính chia hết và cấp của một số.}]{Số học}
\olrating{mohs=10, tag={Chia hết}}
\begin{BookExample}[title={Khởi động}]
  Tìm $n$ nguyên dương để $n+1\mid n^2+1$.
  \begin{BookSolution} $n^2+1=(n+1)(n-1)+2$ nên $n=1$. \end{BookSolution}
\end{BookExample}
\end{document}
```

Chạy `latexmk <tệp>.tex` từ thư mục gói; cần ít nhất hai lượt. Nên dùng LuaLaTeX; pdfLaTeX cũng chạy.

## Chứng minh nhiều bước

Trong `BookProof` hoặc `BookSolution`, tách từng ý bằng `olclaim` rồi `olsubproof`. Dấu kết thúc của `olsubproof` là tam giác rỗng, của chứng minh lớn là ô vuông đặc.

## In một màu

`theme=classicbw` đổi mọi màu sang xám; loại định lý phân biệt bằng dấu hình trước tên.

## Giới hạn

- `\olcircumcenter` báo lỗi khi ba điểm thẳng hàng.
- `BookFigure` luôn đứng giữa dòng; hình cạnh chữ dùng `\olimmini`, khối này không ngắt trang và không đánh số hình.
