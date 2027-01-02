# Hướng dẫn dùng `notebook-07-cornell`

Sổ ghi chép Cornell: cột gợi nhớ bên trái, cột ghi chép bên phải, vùng tóm tắt cuối trang. Người viết dùng lệnh chung `Book*`; gói lo hình thức.

- Lệnh chung: [hợp đồng `Book*`](../../../../core/docs/contract.md)
- Phần riêng của gói: [api-reference.md](api-reference.md)
- Mẫu đầy đủ: [examples/showcase.tex](../examples/showcase.tex)

## Tài liệu đầu tiên

```latex
\documentclass[style=notebook-07-cornell]{tsbook}
\BookSetup{title={Sổ tay Toán 12}}
\begin{document}
\BookCover
\BookChapter[short={Giải tích}]{Khảo sát hàm số}
\BookSection{Đạo hàm}
\begin{BookCue} Đạo hàm của một thương tính thế nào? \end{BookCue}
\begin{cnformulacard}[GT-01]{Đạo hàm của thương}
  $\bigl(\frac uv\bigr)'=\frac{u'v-uv'}{v^2}$
\end{cnformulacard}
\begin{BookSummary} Mẫu phải khác $0$. \end{BookSummary}
\end{document}
```

Chạy `latexmk <tệp>.tex` từ thư mục gói; cần ít nhất hai lượt để cột gợi nhớ và các bảng tra cứu đúng chỗ. Chỉ dùng LuaLaTeX.

## Bản học sinh, bản giáo viên

`mode=student` để trống chỗ điền; `mode=teacher` điền sẵn. Bảng biến thiên không theo `mode`: viết `show=none` để trống bảng.

## Thẻ ghi nhớ

Mỗi `\cncueflashcard` in một thẻ nhỏ ở cột gợi nhớ. Cuối sách dùng `\cnprintflashcards` để in thẻ cắt rời, hoặc bật `\cnsetup{export-anki=true}` để lấy tệp `-anki.csv`.

## In một màu

`theme=classicbw` hoặc `output=print` đổi mọi màu sang xám.

## Giới hạn

- Cột gợi nhớ hẹp: câu hỏi nên dưới 15 từ. Các thẻ liền nhau tự đẩy xuống, thẻ quá nhiều có thể chạm vùng tóm tắt.
- `cncheatsheet` và `\cnprintflashcards` luôn mở trang mới.
