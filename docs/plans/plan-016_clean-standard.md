# Plan 016 · Kho độc lập, một chuẩn duy nhất

> **Ngày:** 2026-12-27 · **Trạng thái:** chờ duyệt · **Thay thế:** các điều khoản tương thích ngược của plan-015.
> **Yêu cầu:** kho phát triển độc lập, theo chuẩn mới, không mang cái cũ theo. Ưu tiên chuẩn hóa hơn tương thích ngược.

## 1. Nguyên tắc

1. **Một việc, một cách viết.** Không bí danh, không lớp quy đổi, không tên thứ hai.
2. **Thẩm mỹ từng gói giữ nguyên, đây là điều kiện bắt buộc.** Chỉ đổi *tên và cú pháp*; bố cục, màu, phông, khung, biểu tượng, họa tiết không đổi. Ảnh 769 trang phải khớp sau mỗi thẻ, lệch là đỏ và không gộp. Không thẻ nào được thay ảnh chuẩn; muốn đổi hình phải có ảnh trước/sau và được bạn duyệt riêng.
3. **Kho chỉ chứa cái đang dùng.** Tệp phải thuộc mã, tài liệu, bản mẫu hoặc phép kiểm mà CI chạy.
4. **CI giữ chuẩn.** Mỗi quy tắc dưới đây có một phép kiểm T0.

## 2. Cái cũ còn ở đâu

| Chỗ | Hiện trạng | Đích |
| :--- | :--- | :--- |
| Tên style | `tsbook` còn nhận 14 tên cũ | chỉ một tên |
| Tên gói | 14 tên không theo quy tắc: `stewartvn`, `calcet`, `pearson_physics_pages`... | trùng tên style |
| Tiền tố | 9 gói dùng hai tiền tố trở lên (`vnthptbook` và `thpt`, `pearson` và `ptp`, `ib` và `ibp`...) | một tiền tố chữ cái mỗi gói cho tệp, lệnh, màu, bộ đếm |
| Tùy chọn | 12 gói có bảng quy đổi sang tên riêng (`solutions=on`, `mode=full`, `fontprofile=`...) | gói đọc thẳng 7 tên chung; bỏ tệp quy đổi |
| Lệnh nội dung | mỗi gói có bộ lệnh riêng song song với `Book*` | người viết chỉ dùng `Book*`; lệnh vẽ thành nội bộ; thành phần chỉ gói đó có thì giữ, theo tiền tố gói |
| Cầu nối hình học | `vnolympiad-geo`, `\CornellGeo*` gọi thư viện không còn tồn tại | xóa; hình đi qua TeX-Compute |
| Tài liệu | 5 báo cáo cũ trong `Book/`, đường dẫn ổ đĩa `d:/`, README nói sẽ nhập lại `TeX-Docs-v2` | một bộ tài liệu của kho này |
| Tệp tồn | xem mục 3 | xóa |

## 3. Đề xuất xóa

Số đo theo tệp Git theo dõi, 14 gói. Khung mẫu không tính.

| Nhóm | Tệp | MB | Bên trong |
| :--- | ---: | ---: | :--- |
| `reviews/` | 4.053 | 105 | ảnh, log, PDF, bản chép mã của các đợt duyệt cũ; 3.268 tệp ở `exam-04`, 721 ở `school-02` |
| `tests/expected/` ngoài `baseline/` | 858 | 24 | ảnh và log chuẩn của bộ kiểm cũ, CI không đọc |
| `tests/cases/` không khai trong `package.toml` | tối đa 815 | 9 | bài thử cũ |
| `tests/scripts/` | 161 | 1 | kịch bản kiểm cũ, nhiều cái đã không chạy được |
| `plans/`, tệp lẻ trong `tests/` | 36 | 1 | kế hoạch và báo cáo cũ |
| `examples/` ngoài bản mẫu | tối đa 125 | 14 | ví dụ cũ |
| 5 báo cáo trong `Book/` | 5 | 0,6 | `BAO_CAO_*`, `KE_HOACH_*`, `CHUAN_HOA_*`, `API-UNIFICATION-MATRIX` |

- **Giữ:** `design/` (đặc tả đo đạc của từng gói), `CHANGELOG.md`, ảnh chuẩn trong `baseline/`.
- **Trước khi xóa** `tests/cases/` và `examples/`: đối chiếu với danh sách tệp mà CI thật sự nạp (`.fls`), giữ mọi hình, dữ liệu, phần được nạp. Bài thử cũ nào phủ lệnh chưa có trong ảnh chuẩn thì đưa vào `[baseline]` thay vì xóa.
- **Lịch sử Git** vẫn giữ các tệp này, nên lấy lại được; nhưng `.git` vẫn nặng khoảng 700 MB. Muốn nhẹ phải tạo lịch sử mới, xem N-6.

## 4. Quy ước đích

```text
Book/school/school-12-igcse-math/
├── package.toml                       # id, prefix, tùy chọn
├── src/school-12-igcse-math.cls       # điểm vào trùng tên style
├── src/modules/<tiền tố>-*.sty        # một tiền tố
├── src/def/tsstyle-…  tctheme-…
├── docs/  design/  examples/
└── tests/cases/  tests/expected/baseline/
```

| Đối tượng | Quy tắc |
| :--- | :--- |
| Điểm vào | `src/<tên style>.sty` hoặc `.cls` |
| Tiền tố | 2–5 chữ cái thường, khai ở `prefix` trong `package.toml`, không trùng trong thư viện |
| Lệnh, môi trường công khai | bắt đầu bằng tiền tố (2-6 chữ thường, khai ở `prefix` trong `package.toml`), viết liền chữ thường: `\igcprogresscheck` |
| Lệnh nội bộ | `\<tiền tố>@...` hoặc `\__<tiền tố>_...:` |
| Màu, bộ đếm | bắt đầu bằng tiền tố |
| Tùy chọn khi nạp | 7 tên chung; tùy chọn chỉ gói đó có thì khai trong `package.toml` |
| Lệnh cài đặt | `\BookSetup`; mỗi gói tối đa một lệnh `\<tiền tố>setup` cho phần riêng |

## 5. Các thẻ

| Thẻ | Nội dung | Xong khi |
| :--- | :--- | :--- |
| **N-0** | Khóa thẩm mỹ: chụp ảnh chuẩn cho các lệnh vẽ chưa được phủ (hiện 362 trên 1.234 lệnh và môi trường có tài liệu), lấy từ bài thử và ví dụ cũ hoặc viết trang mẫu, dựng bằng mã **hiện tại** | mọi lệnh có vẽ ra trang đều có trong ảnh chuẩn; lệnh không vẽ được liệt kê kèm lý do |
| **N-1** | Bỏ bí danh tên style; xóa cầu nối hình học hỏng; README, AGENTS và tài liệu chung viết lại cho kho độc lập | T0 không còn tên cũ; CI xanh |
| **N-2** | Xóa tệp tồn ở mục 3 | mọi tệp trong gói có vai trò; ảnh không đổi |
| **N-3** | Gói đọc thẳng 7 tùy chọn chung, bỏ tên riêng và tệp `*-options.sty` | 238 lần thử tùy chọn xanh, không còn `[options.map]` |
| **N-4** | Đổi tên điểm vào và gom về một tiền tố (tệp, lệnh, màu, bộ đếm) | T0 kiểm tiền tố 14/14; ảnh không đổi |
| **N-5** | Lệnh nội dung trùng `Book*` thành nội bộ; viết lại `api-reference.md` chỉ gồm phần riêng của gói | bản mẫu viết bằng `Book*` và thành phần riêng |
| **N-6** | Tùy chọn: lịch sử Git mới, chỉ còn trạng thái sạch | cần quyết định riêng, vì ghi đè lịch sử trên GitHub; phương án ở [plan-017](plan-017_git-history.md) |

N-0 làm đầu tiên, vì so ảnh chỉ bảo vệ được những gì có trong ảnh. N-2 làm trước N-3 đến N-5 để không phải đổi tên trong hàng nghìn tệp sắp xóa. Ở N-5, trang mẫu chuyển sang `Book*` là trang thêm mới; trang chuẩn cũ vẫn dựng và so như trước.

## Kết quả N-0

- Thêm 21 tài liệu chuẩn (103 trang) cho 12 gói; tổng cộng 90 tài liệu, 872 trang. Đã xem ảnh từng trang mới trước khi chốt; không bản chuẩn cũ nào bị sửa.
- Mọi lệnh có tài liệu đều được trang chuẩn gọi tới, trừ 61 lệnh ghi kèm lý do ở `[baseline.exempt]` trong `package.toml` (lệnh không vẽ, hoặc cầu nối hình học hỏng sẽ xóa ở N-1).
- T0 (luật B2) báo lỗi khi có lệnh mới chưa được phủ, nên độ phủ không tụt lại sau này.
- Giới hạn: độ phủ tính từ mã nguồn, biết lệnh có được gọi nhưng không biết từng nhánh tùy chọn bên trong đã chạy hay chưa.
- Sửa tài liệu gói 07: đáp án đúng/sai viết nối bằng gạch ngang (`Đ-S-Đ-Đ`), không phải dấu phẩy.

## Kết quả N-1

- Lõi không còn nhận tên style cũ: `style=stewart` nay báo `style-missing`.
- Gói 06: xóa `vnolympiad-geo.sty`, tùy chọn `geo`, `geo-degenerate`, các lệnh chỉ có ở `geo=fastgeo` và `docs/user-guide.md` (chỉ viết về cầu nối đó). Bảy lệnh dựng hình bằng TikZ giữ nguyên.
- Gói 07: **giữ** `\CornellGeoPad` và `\CornellGeoSplit`, khác với thẻ ban đầu: kiểm lại thì hai lệnh này không hỏng, chúng là khung vẽ và bố cục thuộc thiết kế. Chỉ gỡ phần nối với `fastgeo-draw` cũ, và thêm trang chuẩn `geo-pad`.
- README và AGENTS ở gốc viết lại cho kho độc lập.
- Bỏ mục "Dựng hình bằng backend fastgeo" trong tài liệu mẫu gói 06 và thay 5 bản chuẩn (người dùng duyệt); màu, nét không đổi, chỉ có vị trí dồn lên.

## Kết quả N-2

- Xóa 5.946 tệp theo danh sách người dùng duyệt (5.950 tệp, 148,7 MB): `reviews/`, bộ kiểm cũ của từng gói, kế hoạch cũ, tệp sinh khi biên dịch và báo cáo cũ ở gốc `Book/`. Một tệp chỉ được giữ khi CI nạp nó lúc dựng tài liệu chuẩn, hoặc là bản mẫu, ảnh chuẩn, mã nguồn tạo ảnh của ví dụ.
- Bốn kế hoạch được khôi phục từ danh sách và chuyển thành `design/blueprint.md` (gói 09, 10, 12, 14), vì chứa sổ quyết định thiết kế mà tài liệu còn dẫn tới. `02-decisions.md` của gói 03 chuyển thành `design/decisions.md`.
- README của 14 gói cùng một mẫu. Phần hướng dẫn trong README cũ của gói 12, 13, 14 chuyển sang `docs/user-guide.md`.
- T0 chỉ còn nhận `design/` là thư mục tùy chọn; `plans/`, `reviews/`, `tests/scripts/` trong gói bị báo lỗi.
- `docs/adr/` và `CHANGELOG.md` là ghi chép lịch sử nên còn nhắc tên vài tệp đã xóa.

## Kết quả N-3

- Mô-đun lõi `core/modules/tsoptions.sty` đọc bảy tùy chọn chung cho mọi gói. Tệp điểm vào khai giá trị bằng `\BookPackageOptions` và lấy ra bằng `\BookPackageOption`; đây là nơi khai duy nhất. Đã xóa 14 tệp `*-options.sty`, bảng `[options]` trong `package.toml` và lệnh `check.py options`.
- Tên riêng cùng nghĩa không còn nhận; `CHANGELOG.md` của từng gói ghi tên thay thế. Tài liệu và bản mẫu đã đổi theo.
- Giữ giá trị riêng khi không có tên chung cùng nghĩa: `mode=inline` (05, 06), `mode=hintsonly` (06), `paper=19x27` (04), `paper=17x24` (05), `output=auto` (05, 10: mặc định không trùng hẳn `screen` hay `print`).
- Lệnh đổi cài đặt giữa văn bản (`\smsetup`, `\olympsetup`, `\CornellSetup`) cũng dùng giá trị mới của `mode`, `output`.
- CI 52066568525: 14/14 gói, 91 tài liệu, 874 trang, không trang nào đổi; 255 lần thử tùy chọn xanh (238 của 14 gói, 17 của gói tạo từ khung mẫu).
- 9 bản chép `vnthptbook-*.code.tex` trong `tests/cases/` của gói 04 đã xóa theo quyết định của người dùng.

## Kết quả N-4

- Tên style là tên duy nhất của gói: `\documentclass{<style>}` hoặc `\usepackage{<style>}`, tệp điểm vào `src/<style>.cls|.sty`. `package.toml` bỏ `name`, `entry`, thêm `prefix`.
- Tiền tố: `st`, `cp`, `sm`, `vnthpt`, `ob`, `ol`, `cn`, `pt`, `calcet`, `apm`, `ib`, `igc`, `mcs`, `igm` (theo số thứ tự gói). Mọi tệp mô-đun, lệnh, môi trường, bộ đếm, màu mang tiền tố; tên nội bộ của adapter (`tsXX@`) thành `<tiền tố>@ts@`.
- Luật P1 trong `tools/check.py` kiểm quy tắc này ở mọi gói. Ngoại lệ có hai loại: tên của LaTeX và gói ngoài mà style định nghĩa lại (danh sách `FOREIGN`), và bảng số đo thiết kế có mã nhóm viết hoa (`\apmTYPbody`, `\igcTYPSECOne`).
- Khung mẫu và `tools/new_style.py` theo cùng quy tắc: chỉ còn hỏi `--prefix`, bỏ `--name`.
- 28 tệp PDF chuẩn (109 trang) in tên lệnh, tên màu hoặc tên gói đã thay bằng bản mới, người dùng duyệt ngày 2026-12-27. So chữ từng trang: chỉ tên đổi và chỗ xuống dòng kéo theo; số trang giữ nguyên.

## Cách làm N-5 (chốt ở gói 13)

1. **Giữ công khai** thành phần không có trong `Book*` (hộp hoạt động, trục số, panel đôi…) và lệnh đổi màu, số đo. **Thành nội bộ** (`\<px>@tên`) mọi lệnh trùng `Book*` và lệnh chỉ phục vụ dàn trang tay.
2. Bản mẫu cũ chuyển thành `tests/cases/native.tex` cùng PDF chuẩn của nó, không sửa nội dung: đây là chốt giữ hình thức.
3. `examples/showcase.tex` viết mới bằng `\documentclass[style=…]{tsbook}`, dùng đủ mọi tên còn công khai. Trang chuẩn của nó là bản thêm mới.
4. `docs/api-reference.md` chỉ liệt kê phần riêng; `docs/user-guide.md` viết theo `Book*`.
5. Thành phần riêng phải đứng được giữa văn bản tự chảy: không dính khối bên cạnh, không để tên mục ở lại cuối trang, nhãn theo `locale`.
6. Tùy chọn riêng không đi qua được `tsbook` thì gộp vào tùy chọn chung. `paper` trong hợp đồng nhận cả khổ riêng của gói.
7. Luật P2 trong `tools/check.py`: tên công khai nào cũng phải có trong `docs/api-reference.md`. Bảng số đo thiết kế cũng là tên nội bộ (`\apm@TYPbody`, `\igc@TYPSECOne`), nên P1 không còn ngoại lệ chữ hoa.

| Gói | Tên công khai trước | sau | Trạng thái |
| :--- | :--- | :--- | :--- |
| 13 | 79 | 32 | xong |
| 14 | 112 | 41 | xong |
| 10 | 92 | 25 | xong |
| 09 | 136 | 30 | xong |
| 01 | 139 | 36 | xong |
| 02 | 76 | 18 | xong |
| 03 | 100 | 43 | xong |
| 04 | 154 | 29 | xong |
| 05 | 74 | 29 | xong |
| 07 | 69 | 34 | xong |
| 06 | 111 | 48 | xong |
| 08 | 167 | 13 | xong |
| 11 | 157 | 44 | xong |
| 12 | 139 | 34 | xong |

## Kết quả N-5

- Tên công khai của 14 gói giảm từ 1.605 xuống 455: chỉ còn thành phần mà `Book*` không có và lệnh chỉnh màu, số đo. Mọi tên còn lại đều có trong `docs/api-reference.md` của gói (luật P2).
- Mỗi gói có `examples/showcase.tex` viết bằng `Book*`, dùng đủ phần riêng của gói. Bản mẫu cũ nằm ở `tests/cases/native.tex`, vẫn dựng và so ảnh như trước.
- Nhãn in sẵn trong thành phần riêng đổi theo `locale`.
- Khung mẫu của gói mới cũng viết bằng `Book*`; `tools/build.py` đặt được `theme=` cho tài liệu dùng `tsbook`.
- Bỏ hẳn, không có tên thay: xem `CHANGELOG.md` của từng gói.
