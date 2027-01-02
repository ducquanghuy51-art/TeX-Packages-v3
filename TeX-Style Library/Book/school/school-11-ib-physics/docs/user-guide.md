# Hướng dẫn dùng `school-11-ib-physics`

Giáo khoa vật lý theo chương trình IB: cột chữ bên phải, lề trái rộng cho nhãn và chú thích, mỗi chương một màu. Người viết dùng lệnh chung `Book*`; gói lo hình thức.

- Lệnh chung: [hợp đồng `Book*`](../../../../core/docs/contract.md)
- Phần riêng của gói: [api-reference.md](api-reference.md)
- Mẫu đầy đủ: [examples/showcase.tex](../examples/showcase.tex)

## Tài liệu đầu tiên

```latex
\documentclass[style=school-11-ib-physics]{tsbook}
\BookSetup{title={Vật lý IB}}
\begin{document}
\BookCover
\BookToc
\ibtocgroup{Phần chung}
\BookChapter{Đo lường và sai số}
\begin{BookObjectives}
  \item Ghi được kết quả đo kèm sai số.
\end{BookObjectives}
\BookSection[intro={sai số cho biết có thể tin con số tới đâu}]{Sai số của phép đo}
Khi nhân hai đại lượng, các \BookTerm{sai số tương đối} cộng lại:
\begin{ibbandbox}
  \ibbandeq{\frac{\Delta y}{y} = \frac{\Delta a}{a} + \frac{\Delta b}{b}}
\end{ibbandbox}
\begin{ibtok}{Phép đo và sự thật}
  \ibtoklead{Có giá trị thật của một đại lượng hay không?}
  Hãy bàn trong nhóm.
\end{ibtok}
\end{document}
```

Chạy `latexmk <tệp>.tex` từ thư mục gói; cần ít nhất hai lượt vì nhãn ở lề và thanh dọc đặt theo vị trí của lượt trước. Gói chạy bằng LuaLaTeX.

## Hình và bảng

- Hình và bảng không trôi: chúng đứng đúng chỗ bạn viết. Chú thích nằm ở lề trái.
- Bảng có số viết bằng `BookTable`; `ibtable` là bảng không số, `\ibtablepair` là hai bảng cạnh nhau.
- Hai hình nhỏ dùng `\ibfigurepair`; hình đứng cạnh đoạn chữ dùng `ibfigureside`. Đoạn chữ trong `ibfigureside` không ngắt trang, nên giữ nó ngắn.
- Màu của chương lấy theo số chương; dùng màu `ibChapter` trong hình để đi theo.

## Cuối sách

`\BookPrintAnswers` và `\BookPrintSolutions` in đáp án, lời giải. Thuật ngữ và nguồn tư liệu mở bằng `\ibbackmattertitle`, thân đặt trong `ibbackcolumns`. Phần viết thẳng không xếp cột thì mở bằng `\ibbackmattertitle[origin=text]{…}`. Chỉ mục ghi bằng `\BookIndex` trong bài, in bằng `\BookPrintIndex`; số trang tự lấy, cần dịch hai lượt.

## Giới hạn

- Gói chỉ có một khổ sách và một bảng màu.
- Phông tự do thay cho phông của sách mẫu nên bề rộng dòng có khác.
