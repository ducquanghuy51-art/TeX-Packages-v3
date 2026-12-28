# Hướng dẫn dùng `exam-04-thpt`

Sách luyện thi THPT: mỗi đề có câu nhiều lựa chọn, Đúng/Sai, trả lời ngắn và tự luận, kèm phiếu trả lời, bảng đáp án, ma trận mức độ và lời giải. Người viết dùng lệnh chung `Book*`; gói lo hình thức.

- Lệnh chung: [hợp đồng `Book*`](../../../../core/docs/contract.md)
- Phần riêng của gói: [api-reference.md](api-reference.md)
- Mẫu đầy đủ: [examples/showcase.tex](../examples/showcase.tex)

## Đề đầu tiên

```latex
\documentclass[style=exam-04-thpt, mode=student]{tsbook}
\BookSetup{title={Luyện thi THPT môn Toán}, year=2026}
\begin{document}
\BookCover
\BookToc
\begin{BookExam}[title={Đề số 1}, code=101, time={90 phút}]
  \begin{BookExercise}[title={Nhiều lựa chọn}]
    \begin{BookQuestion}[type=mcq, level=recall]
      Nghiệm của $\log_2x=3$ là
      \BookChoice{$6$} \BookChoice[correct]{$8$} \BookChoice{$9$} \BookChoice{$16$}
      \begin{BookSolution} $x=2^3=8$. \end{BookSolution}
    \end{BookQuestion}
  \end{BookExercise}
  \vnthptprintanswersheet
\end{BookExam}
\BookPrintAnswers
\BookPrintSolutions
\end{document}
```

Chạy `latexmk <tệp>.tex` từ thư mục gói; cần ít nhất hai lượt. Dùng LuaLaTeX hoặc XeLaTeX.

## Ba bản từ một nguồn

| `mode` | Kết quả |
| :--- | :--- |
| `student` | đề sạch; đáp án và lời giải in ở `\BookPrintAnswers`, `\BookPrintSolutions` |
| `teacher` | đáp án, mức độ và lời giải ngay dưới câu; phiếu trả lời tô sẵn |
| `keyonly` | đề kèm bảng đáp án, không có lời giải |

## Phiếu trả lời

`\vnthptprintanswersheet` xếp câu theo `type`: `mcq` có bốn vòng tròn, `tf` có hai vòng cho mỗi ý, `short` có bốn ô chữ. Câu `open` và `essay` không vào phiếu. Đáp số ngắn nên có tối đa bốn ký tự, ví dụ `\BookAnswer{$-1{,}5$}`; đáp số chứa phân số thì ô để trống. Phiếu chỉ dùng để luyện tập, không dành cho máy chấm.

## Bản in và bìa

`output=print` bỏ nền màu, chừa gáy 8 mm và mở mỗi đề ở trang phải. Bìa áo là một tệp riêng: đặt `\vnthptbookjacketlayout` ở phần khai báo, trong thân chỉ gọi `\vnthptmakebookjacket`; xem [tests/cases/jacket-long.tex](../tests/cases/jacket-long.tex). Độ rộng gáy lấy theo số liệu của nhà in.

## Giới hạn

- Mô tả hình và cách đọc công thức chỉ hỗ trợ trình đọc màn hình, không phải chứng nhận PDF/UA.
- Tên bìa quá dài thì gói báo lỗi; đặt tên gọn bằng `\vnthptsetbookcovertitle`.
