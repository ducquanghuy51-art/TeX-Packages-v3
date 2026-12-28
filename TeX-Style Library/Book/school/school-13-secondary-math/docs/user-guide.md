# Hướng dẫn dùng `school-13-secondary-math`

Gói dàn sách Toán trung học hai cột: tab chạy ở mép trang, mỗi chương một bộ màu, bài tập trên nền xám. Người viết dùng lệnh chung `Book*`; gói lo hình thức, đánh số và ngắt cột.

- Lệnh chung: [hợp đồng `Book*`](../../../../core/docs/contract.md)
- Phần riêng của gói: [api-reference.md](api-reference.md)
- Mẫu đầy đủ: [examples/showcase.tex](../examples/showcase.tex)

## Tài liệu đầu tiên

```latex
\documentclass[style=school-13-secondary-math, mode=teacher]{tsbook}
\BookSetup{title={Toán trung học}}
\begin{document}
\BookCover
\BookToc
\BookChapter{Đếm theo quy luật}
\BookSection{Mảng và các hàng}
\begin{BookExample}
  Tính $4 \times 6$.
  \begin{BookSolution} $4 \times 6 = 24$. \end{BookSolution}
\end{BookExample}
\begin{BookExercise}
  \begin{BookQuestion} Tính $3 \times 8$. \BookAnswer{$24$} \end{BookQuestion}
\end{BookExercise}
\end{document}
```

Chạy `latexmk <tệp>.tex` từ thư mục gói; PDF ra ở `build/`. Gói chỉ chạy bằng LuaLaTeX. Khổ sách nhỏ hơn: thêm `paper=195x255`.

## Thêm thành phần riêng của gói

Đặt thẳng giữa các lệnh `Book*`:

```latex
\begin{mcscallout}{invest}
  \mcsboxhead{Dùng quân đếm}
  \mcsboxpart{a}{Tạo mọi mảng có thể với mười hai quân đếm.}
\end{mcscallout}
```

Hộp, mẩu báo và bảng chiếm chỗ như một đoạn văn, tự co theo nội dung và không ngắt qua cột.

## Hình không chiếm chỗ

Trục số, bảng hai trục và các thang đo vẽ quanh chỗ gọi. Chừa khoảng trước hình, tính bằng đơn vị `\mcsu`:

```latex
\vspace{100\mcsu}
\noindent\hspace*{20\mcsu}\mcsnumberline{38}{0,1,2,3,4,5}{\mcsjump{1}{4}{34}{$+3$}}\par
\vspace{60\mcsu}
```

## Khối theo tọa độ trang

`mcsdual`, `\mcsbubble`, `\mcspinnedphoto`, `\mcshero` và `\mcsindexpage` đặt theo tọa độ trang và không đẩy nội dung khác. Để `mcsdual` và chỉ mục trên trang riêng, giữa hai lệnh `\clearpage`. Panel đôi dài hơn một trang thì chia giữa hai hàng:

```latex
\begin{mcsdual}[part=first, tab=Tóm tắt, lefthead=Cần nhớ, righthead=Kiểm tra]
  \mcspair{Một ý cần nhớ.}{Một câu hỏi.}
\end{mcsdual}
\clearpage
\begin{mcsdual}[part=last, top=101]
  \mcspair{Ý tiếp theo.}{Câu hỏi tiếp theo.}
\end{mcsdual}
\clearpage
```

Khối theo tọa độ cao quá trang thì bản dựng dừng với lỗi, không tràn ngầm.

## Chỉ mục

```latex
\mcstheme{back}\pagestyle{mcs-index}
\mcshero[filled]{Chỉ mục}
\mcsindexpage[top=207, bottom=407]
  {\mcsentry{biểu thức, 8}\mcsentry[1]{rút gọn, 9}}
  {\mcsentry{lưới tọa độ, 16}\mcsseealso{điểm}}
  {\mcsentry{trục số, 11}}
  {\mcsindexragged\mcsentry{thước đo, 12}}
```

Người viết tự chia mục vào bốn cột và tự ghi số trang.

## Đổi hình thức

- Số đo: `src/def/mcs-metrics.def`; đổi tạm trong tài liệu bằng `\mcssetmetric`.
- Màu: `src/def/mcs-colors.def`. Phông: `src/def/mcs-fontprofile-free.def`; đây là phông tự do thay cho phông của sách mẫu (ADR-004).
- Họa tiết giữ chỗ nằm ở `src/assets/`; khung ảnh ghim vẽ trong `src/modules/mcs-opener.sty`.
