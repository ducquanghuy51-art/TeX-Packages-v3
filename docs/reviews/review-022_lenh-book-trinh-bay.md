# Review 022: lỗi thấy khi soi 60 ví dụ của 27 lệnh `Book*` ở 14 kiểu

Lỗi có sẵn trong gói. Đã sửa cả chín, chủ dự án đã duyệt hình.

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

## Cách sửa

| # | Sửa |
|---|---|
| 1 | Mục lục lấy tên ngắn đã dùng cho đầu trang; không có `short` thì vẫn là tên đầy đủ |
| 2 | Số tiểu mục trong mục lục lấy từ lõi, nên trùng với `\BookRef`; `number=none` thì không kèm số. Đầu đề trong trang vẫn không in số như thiết kế gốc |
| 3 | Không có `title` thì bỏ dòng tên; nhãn nằm trên một dòng để vừa khung ngắn |
| 4 | Mức cao nhất chỉ ghi ở nhãn trên viền khung |
| 5 | Dòng đầu lấy cùng khoảng cách với ghi chú lề khác |
| 6 | Canh giữa bằng `flush center`, không giãn khoảng cách trong dòng |
| 7 | Sao và mức nằm trong một dòng, rộng hơn nhãn thì thu vừa |
| 8 | Số từ 10 trở lên lùi sang trái, chữ số cuối thẳng cột |
| 9 | Chữ đứng ngay sau tên chương được chừa khoảng như khi có lời dẫn; mục và khung giữ nguyên khoảng cách |

## Thấy thêm khi dựng mẫu cho HUONG-DAN-AI

| # | Gói | Chỗ | Hiện tượng |
|---|---|---|---|
| 10 | school-02 | Bìa, tên sách | Khoảng cách giữa các chữ quá hẹp so với cỡ chữ: `Hàm số và đồ thị` nhìn như dính nhau |
| 11 | university-09 | Tên chương ở trang mở chương | Như trên |
| 12 | university-01 | `BookSummary` | Tóm tắt nằm sát cuối trang thì nét vàng kết thúc rơi sang trang sau, thành một trang gần trống |
| 13 | school-12 | `BookExercise` | Đầu đề tập bài nằm trơ ở cuối trang, câu 1 sang trang sau |
| 14 | school-12 | `BookSummary` | Nội dung ngắn bị chia hai cột giữa câu |

Đã sửa cả năm, chủ dự án đã duyệt hình và chín trang ảnh chuẩn của 10, 11:

| # | Sửa |
|---|---|
| 10, 11 | Khoảng cách chữ theo cỡ chữ của tên; TikZ giữ nó theo cỡ 10pt. Tên chương dài của university-09 có thể xuống dòng |
| 12 | Nét kết bị bỏ khi rơi đúng chỗ sang trang |
| 13 | Không cho sang trang giữa đầu đề và câu đầu tiên |
| 14 | Đoạn văn hai, ba dòng không bị chia sang hai cột |

## Thấy thêm khi soi ba văn bản chung (`book--*`)

Lỗi có sẵn; đã sửa, chờ chủ dự án duyệt hình:

| # | Gói | Chỗ | Hiện tượng |
|---|---|---|---|
| 15 | university-01 | Ghi chú lề cạnh `BookExample` | Đường kẻ đầu ví dụ chạy hết cả cột lề, cắt ngang đầu đề của ghi chú |
| 16 | solution-03 | Tab lề trang | Chữ dọc nằm đè lên viền cam, không nằm trong phần xanh. Đã có trong ảnh chuẩn cũ `showcase.pdf` |
| 17 | topic-06 | Thanh đầu đề Mục lục | Chữ `MỤC LỤC` dính mép trên của thanh, mép dưới thừa |

| # | Sửa |
|---|---|
| 15 | Có ghi chú lề nằm ngang tầm thì đường kẻ dừng ở mép cột chữ; không có thì vẫn kẻ hết cột lề như thiết kế gốc. Cần ba lần biên dịch, `latexmk` tự chạy đủ |
| 16 | Tab rộng thêm đúng bằng đoạn chữ được đẩy vào trong; chữ vẫn giữ khoảng cách in an toàn tới mép giấy |
| 17 | Phần chừa phía trên chữ hoa bằng phần chừa phía dưới dòng chân |

Đã xem và không tính là lỗi: school-10 không đánh số công thức (gói cảnh báo W13); chữ "Mục lục" ở chân trang exam-04 là nút quay về mục lục; bảy kiểu không in mức độ câu hỏi vì đã khai `ignores={level}`.
