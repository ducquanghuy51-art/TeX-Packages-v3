# Hướng dẫn dùng `school-10-alevel-pure`

Sách giáo khoa toán khổ 219 × 276 mm: chương mở bằng ảnh tràn trang, chữ ở cột trong, ghi chú ở cột ngoài, lời giải có chấm dẫn sang lời bình. Người viết dùng lệnh chung `Book*`; gói lo hình thức.

- Lệnh chung: [hợp đồng `Book*`](../../../../core/docs/contract.md)
- Phần riêng của gói: [api-reference.md](api-reference.md)
- Mẫu đầy đủ: [examples/showcase.tex](../examples/showcase.tex)

## Tài liệu đầu tiên

```latex
\documentclass[style=school-10-alevel-pure]{tsbook}
\BookSetup{title={Đại số và Giải tích}}
\begin{document}
\BookCover
\BookToc
\BookChapter{Tam thức bậc hai}
\begin{BookObjectives}
  \item biến đổi tam thức về dạng bình phương đủ.
\end{BookObjectives}
\BookSection{Tách bình phương đủ}
\begin{BookExample}
  Viết $x^2 - 6x + 14$ dưới dạng bình phương đủ.
  \begin{BookSolution}
    \apmsolrow{x^2 - 6x + 14 &= (x-3)^2 - 9 + 14}{Thêm rồi bớt $9$.}
    \apmsolline{&= (x-3)^2 + 5}
  \end{BookSolution}
\end{BookExample}
\end{document}
```

Chạy `latexmk <tệp>.tex` từ thư mục gói; cần ít nhất hai lượt. Gói chỉ chạy bằng LuaLaTeX.

## Mở chương

- Ảnh riêng cho một chương: `\BookChapter[image=tệp.jpg]{…}`. Không khai thì dùng ảnh mẫu của gói.
- Đặt `BookObjectives` ngay sau `\BookChapter` để khung mục tiêu nằm trên ảnh; mỗi mục tiêu tối đa 3 dòng.
- `apmprereq` đứng sau khung mục tiêu, trước mục đầu tiên.

## Hộp, ghi chú, bảng kiểm

- Hộp không ngắt trang. Nội dung dài thì chia thành nhiều hộp.
- `BookNote` nằm ở cột ngoài. Nhiều ghi chú gần nhau được xếp chồng, không đè nhau.
- `BookSummary` chiếm trọn một trang; dùng các lệnh `\apmck…` để chia nhóm.

## Giới hạn

- Công thức không đánh số: `\tag` bị bỏ kèm cảnh báo.
- Phông tự do thay cho phông của sách mẫu nên bề rộng dòng có khác.
- Quyết định thiết kế: [ADR-summary.md](adr/ADR-summary.md). Mọi số đo và màu nằm ở `src/modules/apm-tokens.sty`.
