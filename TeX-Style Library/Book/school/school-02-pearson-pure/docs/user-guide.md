# Hướng dẫn dùng `school-02-pearson-pure`

Sách giáo khoa toán khổ 195 × 265 mm: trang mở chương có thẻ mục tiêu và thẻ kiến thức cũ, ví dụ giữa hai vạch với chú thích nối bằng nét có chấm. Người viết dùng lệnh chung `Book*`; gói lo hình thức.

- Lệnh chung: [hợp đồng `Book*`](../../../../core/docs/contract.md)
- Phần riêng của gói: [api-reference.md](api-reference.md)
- Mẫu đầy đủ: [examples/showcase.tex](../examples/showcase.tex)

## Tài liệu đầu tiên

```latex
\documentclass[style=school-02-pearson-pure]{tsbook}
\BookSetup{title={Số phức}}
\begin{document}
\BookCover
\BookToc
\BookChapter{Số phức}
\begin{BookObjectives}
  \item Dùng đơn vị ảo để viết số phức. \cplink{Mục 1.1}
\end{BookObjectives}
\BookSection{Đơn vị ảo}
\begin{BookExample}
  Viết $\sqrt{-36}$ theo $\mathrm{i}$.
  \begin{BookSolution}
    \BookExplain{\sqrt{-36} = 6\mathrm{i}}{Dùng $\sqrt{-1} = \mathrm{i}$.}
  \end{BookSolution}
\end{BookExample}
\end{document}
```

Chạy `latexmk <tệp>.tex` từ thư mục gói; cần ít nhất hai lượt. Gói chỉ chạy bằng LuaLaTeX.

## Trang mở chương

- Đặt `BookObjectives` ngay sau `\BookChapter` thì khung mục tiêu nằm trên trang mở chương.
- Lời dẫn `intro` là thẻ ở góc dưới bên trái, `\cpprior` là thẻ ở góc dưới bên phải.
- Ảnh nền nửa dưới trang: khóa `image` của `\BookChapter`. Không có ảnh thì gói vẽ nền.

## Giới hạn

- Gói không có cột lề: `BookFigure` luôn đứng giữa dòng, `BookNote` rộng bằng dòng.
- `BookQuestion` không in mức độ; dùng `\cptag` để ghi loại câu.
