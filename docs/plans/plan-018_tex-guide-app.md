# Plan 018 · TeX Guide: app trình bày dự án

> **Ngày:** 2026-12-28 · **Trạng thái:** người dùng duyệt ngày 2026-12-28; G-1 đến G-7 đã duyệt và gộp vào `main`. Lỗi thư viện gặp khi làm: review-018, chờ thảo luận.
> **Yêu cầu:** một app nằm ngang hàng với hai thư viện, giúp chủ dự án hiểu dự án, giúp người dùng cuối biết cách dùng, giúp nhà phát triển biết chỗ cần sửa. Đẹp, sang, tiện.

## 1. Tóm tắt

- Một trang web tĩnh trong `TeX-Guide App/`, xem online trên GitHub Pages, không cần cài gì; tải về vẫn mở được ngoại tuyến.
- Phần tra cứu sinh từ mã nguồn. Chỉ lời giải thích và ví dụ là viết tay.
- Mã hiện trên trang chính là mã đã biên dịch ra hình và số liệu đặt cạnh nó.
- Làm trọn một lát mỏng trước, bạn duyệt trên app thật rồi mới nhân ra toàn bộ.

## 2. Ba nhóm người đọc

| Người đọc | Câu hỏi của họ | App trả lời bằng |
| :--- | :--- | :--- |
| Chủ dự án | Dự án có gì, đang ở đâu, còn dở gì? | Trang Tổng quan: số liệu, sơ đồ hai thư viện, tình trạng kiểm định, việc còn lại |
| Người dùng cuối | Viết thế nào, ra cái gì? | Mã mẫu, kết quả thật, bảng khóa, demo |
| Nhà phát triển | Nó chạy ra sao, sửa ở đâu, kiểm thế nào? | Kiến trúc, hàm nội bộ kèm vị trí, kỹ thuật, quy trình sửa |

## 3. Cấu trúc app

### Tổng quan
Tủ bìa sách, bốn số liệu chính, ba lối vào (dùng, xem thành phẩm, sửa mã), sơ đồ hai thư viện nối với nhau, tình trạng CI kèm mã commit và ngày, danh sách kế hoạch và việc còn dở.

### Tính toán (người dùng cuối)
- Bắt đầu nhanh: nạp gói, giải, in kết quả, vẽ hình.
- 10 gói, 50 đối tượng, mỗi đối tượng một trang gồm:
  1. Dùng khi nào, viết bằng lời thường.
  2. Ví dụ thực tế: mã bên trái, kết quả bên phải, nút sao chép.
  3. Bảng "Bạn khai gì": khóa, ý nghĩa, giá trị nhận, mặc định, bắt buộc hay không.
  4. Bảng "Bạn lấy được gì": trường và giá trị thật của ví dụ đang xem.
  5. Với 43 đối tượng có lệnh vẽ: thêm các hình lấy từ 175 kịch bản Atlas đã được chấm toán học.
- Theme của hình: cùng một hình ở 6 theme và bản đen trắng.

### Kiểu sách (người dùng cuối)
- Tủ 14 kiểu, lọc theo loại sách.
- Trang từng kiểu: bìa và mục lục, so các bảng màu, bản giáo viên và học sinh, lệnh riêng, tùy chọn.
- 32 lệnh chung `Book*`: mã và hình của cùng một lệnh ở các kiểu sách khác nhau.
- Lệnh riêng của mọi kiểu: bảng đối chiếu theo nhu cầu (`content/book/compare.toml`), mỗi nhu cầu một trang đặt hình các kiểu cạnh nhau.

### Demo
Tài liệu hoàn chỉnh, xem từng trang cạnh mã nguồn, đổi được kiểu sách và bản giáo viên/học sinh:

| Demo | Dùng | Cho thấy |
| :--- | :--- | :--- |
| Phiếu học tập xác suất | compute | Đề, lời giải và sơ đồ cây lấy từ cùng một phép tính |
| Báo cáo điểm kiểm tra | compute | Số liệu thống kê và biểu đồ tự cập nhật |
| Kế hoạch sản xuất | compute | Quy hoạch tuyến tính có hình |
| Chương sách về hàm số | compute + style | Hình đổi màu theo từng kiểu sách |
| Đề thi có đáp án tự tính | compute + style | Đáp án không gõ tay; bản học sinh giấu đáp án |

### Nhà phát triển
- **Hiểu dự án:** kiến trúc, đường đi của một lệnh, kho đối tượng và giao dịch, số chính xác (số nguyên lớn, phân số, căn), nhánh tăng tốc LuaTeX, theme và vai trò, cách compute nhận màu của style.
- **Tra mã:** 232 mục hàm có tài liệu trong tệp `.dtx`, 134 khóa, hợp đồng `Book*`, bản đồ lệnh của 14 gói. Mỗi mục dẫn tới đúng tệp và dòng trên GitHub.
- **Thay đổi:** các bước thêm đối tượng, thêm kiểu sách, sửa lệnh `Book*`; phép kiểm nào bắt lỗi nào; báo cáo CI đọc ở đâu.
- Mô tả hàm trong `.dtx` đang bằng tiếng Anh: app hiện nguyên văn, phần kỹ thuật viết bằng tiếng Việt.

### Tiện ích chung
Tìm kiếm một ô cho lệnh, khóa, ví dụ và hàm nội bộ (phím `/`); sao chép mã; liên kết trực tiếp tới từng mục; phóng to hình; dùng được trên điện thoại.

## 4. Giao diện: mẫu A

![Tổng quan](../../TeX-Guide%20App/design/tong-quan.webp)

![Trang lệnh](../../TeX-Guide%20App/design/trang-lenh.webp)

![Kiểu sách](../../TeX-Guide%20App/design/kieu-sach.webp)

![Nhà phát triển](../../TeX-Guide%20App/design/nha-phat-trien.webp)

<img src="../../TeX-Guide%20App/design/dien-thoai.webp" alt="Trang lệnh trên điện thoại" width="300">

Ảnh là bản mẫu. Bìa, trang sách, đồ thị và sơ đồ cây là hình thật; dòng chữ kết quả và các phân số ở trang lệnh được gõ tay, app thật lấy từ lần biên dịch.

| Thành phần | Quy định |
| :--- | :--- |
| Màu | đỏ mận `#6b1230`, nền trắng, nền phụ `#f8f1f0`, chữ `#241419`, chữ phụ `#6f5d63`, đường kẻ `#e6d9d8` |
| Khối mã | nền `#2b0b18`, chữ `#f7e9ec`, lệnh `#ffb7c5`, khóa `#e8cfa0` |
| Tiêu đề | Playfair Display 500 |
| Nội dung | Be Vietnam Pro, 16px |
| Mã | JetBrains Mono |
| Hình khối | góc bo 4px, kẻ mảnh; chỉ trang sách có bóng đổ |
| Bố cục | thanh trên năm khu, cột trái liệt kê mục, nội dung bên phải; điện thoại xếp một cột, mục lục thu vào nút |

Phông đi kèm app để mở ngoại tuyến vẫn đúng hình. Bản đầu chỉ có nền sáng.

## 5. Nội dung lấy từ đâu

| Nội dung | Nguồn | Cách có |
| :--- | :--- | :--- |
| Đối tượng, khóa, trường | `package.toml`, `keys.toml` | sinh tự động |
| Hàm nội bộ | khối `function` trong `.dtx` | sinh tự động |
| Lệnh `Book*`, tùy chọn | `contract.toml` | sinh tự động |
| Lệnh riêng của style | `docs/api-map.json`, `docs/api-reference.md` | sinh tự động |
| Hình nhiều kịch bản | `docs/draw-atlas/scenarios.py` | biên dịch trên CI |
| Trang của 14 kiểu | `examples/*.pdf` có sẵn trong kho | chuyển thành ảnh |
| Tình trạng kiểm định | nhánh `ci-report` | sinh tự động |
| Lời giải thích, ví dụ, demo | `TeX-Guide App/content/` | viết tay |
| Bài kỹ thuật cho dev | `TeX-Guide App/content/` | viết tay, dẫn tới mã nguồn |

## 6. Cách dựng

```text
TeX-Guide App/
├── README.md
├── content/     # ví dụ, demo, bài viết
├── design/      # ảnh mẫu đã duyệt
├── site/        # HTML, CSS, JavaScript thuần
└── tools/       # đọc mã nguồn, dựng ví dụ, ghép trang, tự kiểm
```

1. `tools/` đọc hai thư viện, tạo dữ liệu tra cứu.
2. GitHub Actions (`tg-app.yml`, tệp mới) biên dịch ví dụ và demo, lấy hình cùng giá trị từng trường.
3. `tools/` ghép dữ liệu, hình và `site/` thành app hoàn chỉnh.
4. Trên `main`: CI đưa app lên GitHub Pages. Trên nhánh khác: app nằm ở `ci-report`, thư mục `previews/<nhánh>/guide/`, để xem trước khi gộp. `main` không chứa tệp sinh ra.

### Cập nhật theo các gói

- Địa chỉ dự kiến: `https://ducquanghuy51-art.github.io/TeX-Packages-v3/`.
- Mỗi lần `main` đổi ở một trong hai thư viện, ở `TeX-Guide App/` hoặc ở kịch bản Atlas, CI dựng lại app rồi thay bản online.
- Khóa, lệnh, hàm, hình, số liệu tự đổi theo mã. Lời giải thích viết tay thì không; CI báo lỗi khi đối tượng mới chưa có lời giới thiệu hoặc ví dụ.
- Dựng lỗi thì bản online cũ giữ nguyên. App ghi mã commit và ngày dựng ở chân trang.
- Bật một lần trong GitHub: Settings, Pages, mục Source chọn "GitHub Actions".

Không dùng framework, không có bước đóng gói JavaScript. Dữ liệu và hình chia theo gói, chỉ tải khi mở. App không sửa tệp nào trong hai thư viện.

## 7. Giữ cho app luôn đúng

CI báo lỗi khi:
- một đối tượng mới không có lời giới thiệu hoặc ví dụ;
- một ví dụ hay demo không biên dịch được, hoặc báo lỗi tính toán;
- một liên kết trong app trỏ tới mục hay tệp không tồn tại;
- trang bị tràn ngang ở khổ điện thoại, hoặc JavaScript có lỗi.

App ghi rõ mã commit đã dùng để dựng, để biết số liệu thuộc phiên bản nào.

## 8. Các thẻ

| Thẻ | Nội dung | Xong khi |
| :--- | :--- | :--- |
| **G-1** | Đường ống: đọc mã nguồn, biên dịch ví dụ trên CI, ghép app | gói xác suất có hình và số liệu thật |
| **G-2** | Lát mỏng theo mẫu A, đưa lên online: Tổng quan, gói xác suất, 3 kiểu sách (01, 04, 07), 1 demo kết hợp, trang đường đi của lệnh | **bạn duyệt trên app thật** |
| **G-3** | Đủ 10 gói tính toán, hình Atlas, theme | 50/50 đối tượng có ví dụ chạy được |
| **G-4** | Đủ 14 kiểu sách và 27 lệnh `Book*` | kiểu nào cũng xem được trang, bảng màu, lệnh riêng |
| **G-5** | Đủ 5 demo | đổi được kiểu sách và bản giáo viên/học sinh |
| **G-6** | Phần nhà phát triển đầy đủ | mọi mục dẫn tới đúng tệp và dòng |
| **G-7** | Tìm kiếm toàn app, các phép kiểm ở mục 7, README | CI xanh, bạn duyệt lần cuối |

**Đã có:** 54 ví dụ nháp cho đủ 50 đối tượng ở `TeX-Guide App/content/compute/`, chưa biên dịch thử; ảnh mẫu A ở `TeX-Guide App/design/`.

## 9. Giới hạn và rủi ro

- **Không chạy được mã bạn tự gõ.** Việc đó cần máy chủ có TeX. App chỉ hiện kết quả của ví dụ có sẵn.
- **Kho đang công khai.** Mọi thứ đẩy lên nhánh nào, kể cả app trên `ci-report`, ai cũng xem được.
- **Ví dụ nháp có thể lộ lỗi của thư viện.** Khi đó tôi báo lại riêng, không sửa thư viện trong kế hoạch này.
- **Thời gian CI:** cài TeX Live lần đầu lâu, các lần sau dùng bộ nhớ đệm. Workflow của app chạy riêng, không chặn hai thư viện.

## 10. Cần bạn duyệt

| # | Điểm | Đề xuất |
| :--- | :--- | :--- |
| 1 | Giao diện | mẫu A (**đã chốt**) |
| 2 | Người xem trước mắt | làm cho bạn trước, viết phần người dùng đủ rõ để giới thiệu rộng sau |
| 3 | Nơi xem | online trên GitHub Pages, ai có địa chỉ cũng xem được (**theo yêu cầu của bạn ngày 2026-12-28**) |
| 4 | Bản đầu | lát mỏng ở G-2, duyệt xong mới làm G-3 trở đi |
| 5 | Tên thư mục và tên app | `TeX-Guide App`, "TeX Guide" |
| 6 | Danh sách demo | 5 demo ở mục 3; bạn có thể thêm hoặc đổi |

Duyệt nguyên trạng thì trả lời "duyệt plan-018". Muốn đổi thì ghi số thứ tự và ý bạn, ví dụ "6: thêm demo về hình học".
