# Plan-017: Lịch sử Git gọn (thẻ N-6 của plan-016)

Trạng thái: người dùng duyệt phần A, B ngày 2026-12-28 và phần C. Số đo ngày 2026-12-28, tại `d7c5590e`.

## 1. Dung lượng nằm ở đâu

| Phần | Commit | Dung lượng | Ghi chú |
| :--- | ---: | ---: | :--- |
| Nhánh `ci-report` (báo cáo, PDF của CI) | 1.074 | 1.031 MB | chỉ 25 MB là báo cáo mới nhất |
| Lịch sử mã (`main` và nhánh làm việc) | 135 | 150 MB | 34 MB là bản hiện tại; phần còn lại chủ yếu là ảnh, PDF kiểm định đã xóa ở N-2 |

- `ci-report` tăng khoảng 16 MB mỗi lần CI đẩy báo cáo (757 MB sau 48 lần từ 2026-12-27). Chỉ viết lại lịch sử mã thì kho vẫn nặng và tiếp tục phình.
- Kho đang **công khai**. Quét chuỗi có dạng khóa truy cập (GitHub, Anthropic, AWS, Google, khóa SSH) trong lịch sử các tệp văn bản: không thấy.
- `main` chậm hơn nhánh làm việc 98 commit, nên người tải kho về vẫn nhận bản cũ. Nối thẳng được, không xung đột.
- GitHub giữ lịch sử của PR 1 ở `refs/pull/1/head`. Sau khi ghi đè, commit cũ vẫn mở được bằng mã của nó. Muốn xóa hẳn phải nhờ GitHub hỗ trợ hoặc dùng kho mới.

## 2. Ba phần, làm độc lập được

| Phần | Việc | Tải toàn bộ kho còn | Mất gì |
| :--- | :--- | ---: | :--- |
| **A** | `ci-report` chỉ giữ một commit mới nhất, và CI giữ như vậy mãi | ~160 MB (từ ~1.180 MB) | báo cáo CI cũ; mã nguồn không đụng tới |
| **B** | Đưa `main` lên bằng nhánh làm việc | như trên | không |
| **C** | `main` thành lịch sử mới, một commit | ~55 MB | xem lại từng bước cũ ngay trong kho này |

**Đề xuất:** làm A và B. Hai phần này đã giảm khoảng 86% và không mất lịch sử mã. Phần C chỉ thêm khoảng 100 MB, nên lý do chính để chọn là muốn kho bắt đầu lại từ trạng thái sạch.

## 3. Các bước

### Phần A: `ci-report` một commit

1. Sửa `.github/scripts/report.sh`: sau khi chép báo cáo, tạo commit không có cha từ toàn bộ thư mục rồi đẩy bằng `--force-with-lease=ci-report:<mã vừa tải>`. Hai job đẩy cùng lúc thì job sau bị từ chối và thử lại trên bản mới, như vòng lặp hiện nay, nên không mất báo cáo của nhau.
2. Đẩy lên nhánh làm việc. Lần báo cáo kế tiếp tự thu `ci-report` về một commit, giữ nguyên mọi tệp đang có.
3. Kiểm: `ci-report` có một commit; số tệp không giảm ngoài phần CI vốn thay mỗi lượt; cả ba workflow xanh.

### Phần B: cập nhật `main`

1. Xác nhận CI xanh ở commit cuối của nhánh làm việc.
2. Đẩy nối thẳng (fast-forward) lên `main`, không ghi đè.
3. Xóa nhánh `claude/adoring-cori-v7wdw4`: đã nằm trọn trong `main` qua PR 1.

### Phần C: lịch sử mới (tùy chọn, sau A và B)

1. **Sao lưu:** người dùng tạo kho riêng tư `tex-packages-v3-archive`; đẩy vào đó `main` và nhánh làm việc với đủ lịch sử. Tải lại kho lưu trữ, chạy `git fsck`, so mã commit cuối. Không đạt thì dừng.
2. **CI chịu được commit gốc:** bước "Chọn commit gốc" của `tc-library.yml` dùng `HEAD~1`, sẽ lỗi khi commit không có cha. Sửa để bỏ qua việc đo trong trường hợp đó, và đẩy trước khi viết lại lịch sử.
3. **Tạo commit mới** không có cha từ đúng cây tệp của `main`. So hai cây tệp: phải trùng tuyệt đối.
4. **Ghi đè** `main` bằng `--force-with-lease` theo mã commit đã sao lưu, rồi đặt nhánh làm việc về cùng commit.
5. **Kiểm:** tải mới từ GitHub, so cây tệp, đo dung lượng; chạy đủ ba workflow; 14/14 gói phải khớp bản chuẩn.
6. Ghi địa chỉ kho lưu trữ vào `README.md`. Mã commit trong các `CHANGELOG.md` không cần sửa: phần lớn thuộc kho cũ và vốn đã không tra được ở đây.

## 4. Rủi ro và cách lùi

| Rủi ro | Xử lý |
| :--- | :--- |
| Bản tải cũ ở máy khác không nối được với `main` mới (chỉ phần C) | tải lại kho; không `git pull` hay đẩy từ bản cũ, vì có thể đưa lịch sử cũ trở lại |
| Có người hoặc phiên khác đẩy lên giữa chừng | `--force-with-lease` từ chối; dừng, sao lưu lại rồi mới làm tiếp |
| Muốn quay về sau phần C | đẩy `main` từ kho lưu trữ về |
| Dung lượng GitHub hiển thị chưa giảm ngay | bình thường: GitHub dọn sau, và vẫn giữ phần của PR 1. Bản tải mới thì nhẹ ngay |

## 5. Điểm cần người dùng quyết định

- **Phần A và B:** cho phép ghi đè `ci-report`, đẩy lên `main` và xóa nhánh `claude/adoring-cori-v7wdw4`.
- **Phần C:** có làm hay không. Nếu làm, người dùng tạo kho lưu trữ, và phải hỏi lại lần nữa ngay trước bước ghi đè `main`.

## 6. Kết quả (2026-12-28)

- **Phần A xong:** `ci-report` từ 1.074 commit còn một. Chỉ mất tệp trong `previews/<nhánh>/style/`, là phần CI vốn thay mỗi lượt. Ba workflow xanh tại `8fe0105d`.
- **Phần B:** `main` đã nối thẳng tới `8fe0105d`, không ghi đè. Nhánh `claude/adoring-cori-v7wdw4` đã xóa.
- Tải mới toàn bộ kho: `.git` 174 MB, mất 6 giây.
- **Phần C:** lịch sử đầy đủ (139 commit, tới `6cf4c149`) đã lưu ở kho riêng tư `tex-packages-v3-archive`; tải lại, `git fsck` sạch, danh sách đối tượng trùng hoàn toàn. `main` bắt đầu lại từ một commit có cùng nội dung.
