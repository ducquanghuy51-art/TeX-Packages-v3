# Review 021: lỗi trình bày cũ của các gói style

Thấy khi soi 300 hình của trang lệnh riêng (13 kiểu, chưa kể Stewart). Đây là lỗi có sẵn trong gói. Chủ dự án đã giao sửa cả 12; **mã đã sửa, chờ duyệt hình** rồi mới thay ảnh chuẩn.

## Sai hoặc gây hiểu nhầm nội dung

| # | Gói | Lệnh | Hiện tượng |
|---|---|---|---|
| 1 | notebook-07 | `\cncscubiccurve` | Đồ thị bậc ba có hai cực trị bị cắt gần như ngay tại hai cực trị, nên `a > 0` trông như hàm nghịch biến, `a < 0` như hàm đồng biến |
| 2 | notebook-07 | `\cnvariationcard` | Bảng biến thiên không có mũi tên; mọi giá trị của `f(x)` nằm cùng một độ cao |
| 3 | solution-03 | `smexamreport` | Làm tròn từng mức riêng nên tổng lệch: đề 60 phút in 8 + 12 + 20 + 21 = 61 phút; tỉ lệ cộng lại 99% |
| 4 | notebook-07 | `cncheatsheet` | Đổi `scan=5 phút` thì tiêu đề đổi nhưng thước bên dưới vẫn ghi 0, 1, 3 phút |

## Trình bày

| # | Gói | Lệnh | Hiện tượng |
|---|---|---|---|
| 5 | notebook-07 | `\cncsdecisiontree`, `\cnprintflashcards` | Công thức trong ô canh giữa bị giãn rời: `a   >   0` |
| 6 | notebook-07 | `\cngraphsketchpad` | Chữ `y` của trục bị mép trên khung cắt; nhãn dài chạm trục |
| 7 | topic-06 | `oltechniqueatlas` | Nền của hàng che viền trái, không tới viền phải; hàng tiêu đề thừa khoảng trống phía trên |
| 8 | exam-04 | `\vnthptprintanswersheet` | Đề không khai môn thì đầu phiếu in thừa dấu gạch: `/ LUYỆN TẬP` |
| 9 | school-13 | `mcsdual` | Có `tab` mà không có tiêu đề hai bên thì tab đè lên hàng đầu; tăng `head` thì tiêu đề đè lên hàng đầu vì hàng không dời theo |
| 10 | school-11 | `\ibgllevel` | Không có `\ibglnote` theo sau thì chữ cái đầu nhóm đè lên tên bậc học |
| 11 | school-14 | `\igmcallout` | Nuốt khoảng trắng phía sau, câu tiếp theo dính vào câu trước |
| 12 | solution-03 | `smcheck` | Dấu đúng, sai dính sát chữ theo sau |

## Cách sửa

| # | Sửa |
|---|---|
| 1 | Co ngang đồ thị, vẽ từ x = −2,05 tới 2,05 nên thấy đủ hai nhánh ngoài |
| 2 | Độ cao và mũi tên suy từ `signs`; bản học sinh để trống thì không vẽ, để không lộ chiều biến thiên |
| 3 | Chia theo phần dư lớn nhất, nên tổng luôn đúng `time` và 100% |
| 4 | Thước lấy số phút từ `scan`; `scan` không tính bằng phút thì thước không chia |
| 5 | Canh giữa bằng `flush center`, không giãn khoảng cách trong dòng |
| 6 | Chữ y hạ xuống dưới đầu mũi tên; nhãn dài xuống dòng trước trục |
| 7 | Bề rộng cột tính từ khung, bỏ lề trong của khung |
| 8 | Không có môn thì không in dấu gạch |
| 9 | Có tab không có tiêu đề thì hàng đầu tính từ đáy tab; có tiêu đề thì hàng đầu dời theo `head` |
| 10 | Dòng ngay sau tên bậc học tự chừa khoảng như sau lời ghi |
| 11 | Xử lý dấu cách như `\label`: không nuốt, không sinh hai dấu cách |
| 12 | Khe 4pt sau dấu đúng, sai; dùng chung cho `\smplaus`, `\smwrong`, `\smright` |

## Tài liệu đã sửa

- notebook-07, `docs/api-reference.md`: đối số thứ hai của `\cncsquarticcurve` là dấu của tích `ab`, trước ghi nhầm là dấu của `b`. Mã không đổi.
