# Hướng dẫn dùng `school-14-igcse-topics`

Sách giáo khoa toán chia theo **chủ đề**: mỗi chủ đề một màu, mở bằng trang đôi; chữ nằm ở cột thân, còn cột lề chứa nhãn, hình nhỏ và lời ghi tay. Người viết dùng lệnh chung `Book*`; gói lo hình thức.

- Lệnh chung: [hợp đồng `Book*`](../../../../core/docs/contract.md)
- Phần riêng của gói: [api-reference.md](api-reference.md)
- Mẫu đầy đủ: [examples/showcase.tex](../examples/showcase.tex)

## Tài liệu đầu tiên

```latex
\documentclass[style=school-14-igcse-topics]{tsbook}
\BookSetup{title={Toán theo chủ đề}}
\begin{document}
\BookCover
\BookToc
\igmtopic{Số}
\BookChapter{Số nguyên tố}
\BookSection{Các loại số}
\begin{BookDefinition}
  Số nguyên tố\igmidx[sort=so nguyen to]{số nguyên tố} chỉ có hai ước.
\end{BookDefinition}
\begin{BookExercise}
  \begin{BookQuestion} Liệt kê các số nguyên tố nhỏ hơn $20$. \end{BookQuestion}
\end{BookExercise}
\backmatter
\igmtocback{Chỉ mục}{}
\igmprintbookindex
\end{document}
```

Chạy `latexmk <tệp>.tex` từ thư mục gói; bước sắp chỉ mục được chạy tự động. PDF ra ở `build/`. Gói chỉ chạy bằng LuaLaTeX và luôn in hai mặt.

## Chủ đề và chương

- Có chủ đề thì mọi chương trong đó mang màu của chủ đề. Sách không chia chủ đề thì mỗi chương một màu.
- `igmtopicopener` chiếm đúng hai trang. Các khối trong đó không tự co: chữ dài quá thì log báo tên khối và phần tràn.
- `igmcore`, `igmextended` đổi màu đường lề, bọc được cả `\BookSection` và các khối bên trong.

## Lời ghi lề

```latex
\igmcalloutanchor{mot}Số $1$ không là số nguyên tố.%
\igmcallout[to=mot]{chỉ có một ước}
```

Mốc và lời phải ở cùng trang. Đường mũi tên cắt qua chữ thì chỉnh bằng `shift`, `bend`, `tail`, `tip`.

## Chỉ mục tiếng Việt

Mục có dấu phải kèm khóa xếp không dấu: `\igmidx[sort=hop so]{hợp số}`. Mục con viết sau dấu `!`. Hai trang liền nhau không tự gộp thành khoảng: dùng `range=begin` và `range=end`.

## Giới hạn

- Trong cột thân, `\linewidth` vẫn là bề rộng cả khối chữ. Cần bề rộng cột thì dùng `\igmdim{col/body-w}`.
- `titlesec`, `fancyhdr`, `microtype` làm lệch bố cục; gói sẽ cảnh báo.
- Phông tự do thay cho phông của sách mẫu nên hình chữ và bề rộng dòng có khác.
- Màu là RGB; chưa có giá trị CMYK của nhà in.
- Quyền dùng thiết kế và nội dung của sách thương mại khi phát hành là việc bạn cần tự xác nhận (ADR-23 trong [design/blueprint.md](../design/blueprint.md)).

Mọi số đo và màu nằm ở `src/modules/igm-tokens.sty`.
