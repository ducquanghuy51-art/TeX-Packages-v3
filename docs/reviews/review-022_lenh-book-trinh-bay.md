# Review 022: lỗi thấy khi soi 60 ví dụ của 27 lệnh `Book*` ở 14 kiểu

Lỗi có sẵn trong gói, chưa sửa: sửa sẽ đổi hình thức nên chờ chủ dự án duyệt.

## Sai hoặc không nhất quán nội dung

| # | Gói | Lệnh | Hiện tượng |
|---|---|---|---|
| 1 | university-01 | `\BookChapter`, `\BookSection` | Mục lục in tên đầy đủ, không dùng tên ngắn `short` như hợp đồng ghi |
| 2 | school-02 | `\BookSubsection` | Đặt `number=3` thì `\BookRef` gọi là 1.3 nhưng mục lục ghi `.1` |
| 3 | school-11 | `BookConcept` | Không đặt tên thì in "Kiến thức trọng tâm" hai lần cạnh nhau |
| 4 | topic-06 | `BookQuestion` | Mức `advanced` in "Vận dụng cao" hai lần trong một khung |

## Trình bày

| # | Gói | Lệnh | Hiện tượng |
|---|---|---|---|
| 5 | school-10 | `BookCue` | Dòng đầu chạm dải tiêu đề của khung |
| 6 | notebook-07 | `BookFigure` | Công thức trong chú thích bị giãn rời: `y   =   sin x` |
| 7 | university-01 | `BookQuestion` | Mức `advanced`: bốn sao đẩy chữ VDC xuống dòng, ba mức kia nằm một dòng |
| 8 | school-14 | `BookQuestion` | Số câu có hai chữ số dính vào chữ đầu câu |
| 9 | school-11 | `\BookChapter` | Chương không có lời dẫn thì chữ ngay sau chạm tên chương |
