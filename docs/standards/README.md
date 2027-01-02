# Chuẩn thiết kế

Đọc phần này trước khi sửa mã hay thêm gói. Hai tệp mô tả đúng mã hiện có ngày 30/12/2026. Mã đổi quy tắc thì sửa tệp chuẩn trong cùng commit.

| Tệp | Dùng khi |
| :--- | :--- |
| [compute.md](compute.md) | sửa `TeX-Compute Library/`: gói tính toán và vẽ hình |
| [style.md](style.md) | sửa `TeX-Style Library/`: lõi `tsbook` và 14 kiểu sách |

## Nguyên tắc chung

1. **Một việc, một cách viết.** Không bí danh, không giữ tên cũ chạy song song.
2. **Khai trước, mã sau.** Điều gì người dùng thấy được thì khai trong tệp TOML; phần lặp lại, tài liệu và một số bài thử do máy sinh từ đó. Không sửa tay tệp máy sinh.
3. **Nội dung tách khỏi hình thức.** Gói tính toán không biết màu; lõi sách không biết khung, phông.
4. **Hỏng thì báo, không đoán.** Khóa sai, thiếu dữ kiện, không tính được đều là lỗi có tên. Không âm thầm làm tròn hay chọn thay.
5. **Hình thức do chủ dự án duyệt.** Ảnh chuẩn chỉ thay sau khi chủ dự án xem ảnh cũ và mới.
6. **Không bỏ chức năng trong im lặng.** Bỏ lệnh, khóa, giá trị hay trường đều phải được chủ dự án duyệt. Phần chưa làm được ghi *chưa có*.
7. **Chỉ viết điều đã chạy.** Mẫu lệnh, hình, số liệu trong tài liệu phải do CI dựng ra từ mã thật.

## Máy biên dịch

| Phần | Chạy bằng | Lý do |
| :--- | :--- | :--- |
| 14 kiểu sách và lõi `tsbook` | chỉ `lualatex` | thiết kế cần phông OpenType và Lua; một máy thì mỗi kiểu chỉ có một nhánh mã và một bộ ảnh chuẩn |
| `tccore` và 10 gói tính toán | cả `pdflatex`, `xelatex`, `lualatex` | gói nhúng được vào tài liệu bất kỳ của người khác |

Không có trường hợp thứ ba: gói chỉ chạy được hai trong ba máy là sai chuẩn.

## Từ dùng trong kho

| Từ | Nghĩa |
| :--- | :--- |
| đối tượng | thứ được khai, tính, vẽ: `Triangle`, `Tree`… |
| khóa | tên đứng trước dấu `=` khi gọi lệnh |
| trường | một kết quả đọc được của đối tượng: `T.orthocenter` |
| kiểu nhập | một bộ khóa đủ để xác định đối tượng |
| theme, vai trò, token | bảng màu và nét; tên của một loại nét; một giá trị gốc |
| adapter | tệp khai cách một kiểu sách vẽ các lệnh `Book*` |
| trang chuẩn, ảnh chuẩn | bản đã duyệt, CI so mọi lần dựng với bản này |

## Tài liệu khác

- [design-001](../design/design-001_command-standard.md): lý do của chuẩn lệnh compute, tên khóa cũ và mới, danh sách đối tượng. Khi khác nhau, `compute.md` và mã là bản hiện hành.
- [design-002](../design/design-002_draw-themes.md): hình mẫu và phân loại mọi theme hình, chỗ các sách chưa đồng bộ. Tệp máy sinh.
- [plan-016](../plans/plan-016_clean-standard.md): vì sao thư viện style có cấu trúc hiện nay.
- App [TeX Guide](../../TeX-Guide%20App/README.md): mẫu lệnh kèm kết quả chạy, bản đồ mã nguồn.
