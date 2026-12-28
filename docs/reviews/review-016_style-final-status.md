# Review 016: tình trạng 14 gói style sau plan-015

> **Ngày:** 2026-12-27 · **Mã được kiểm:** `b295b216`, [lượt CI 52040609659](https://github.com/ducquanghuy51-art/TeX-Packages-v3/actions/runs/52040609659), TeX Live 2025. Các commit sau đó chỉ sửa `docs/`.
>
> **Cập nhật cùng ngày:** đổi tên style và thư mục (mục 6), đo lại tốc độ và engine phụ. Mã `302ba9a6`, [lượt CI 52052300439](https://github.com/ducquanghuy51-art/TeX-Packages-v3/actions/runs/52052300439) xanh. Các bảng dưới đã dùng tên mới.

## 1. Kết luận

Cả 14 gói dùng chung được một văn bản: đổi `style=...` là đổi giao diện, còn số thứ tự, tham chiếu và cấu trúc giữ nguyên. Thiết kế riêng của từng gói được giữ. Còn các việc ở mục 5; đáng chú ý nhất là cầu nối hình học cũ của hai gói.

| Yêu cầu ban đầu | Kết quả | Mức |
| :--- | :--- | :--- |
| Môi trường cùng tên | 14/14 gói nhận bộ lệnh `Book*`, 27 thành phần | đạt |
| Đổi style nhanh, một văn bản chung | 5 văn bản thử cho cùng chữ ký ở cả 14 gói | đạt |
| Giữ thiết kế riêng | tài liệu gốc: 69 tài liệu, 769 trang khớp ảnh chuẩn | đạt, có 1 ngoại lệ đã duyệt |
| Thư mục thống nhất | kiểm tĩnh 14/14, nợ cũ từ 36 mục về 0 | đạt |
| Cú pháp key-value giống nhau | một hợp đồng `contract.toml`; 7 tùy chọn chung | đạt ở `Book*` và lúc nạp gói; lệnh cài đặt riêng vẫn dùng tên cũ |
| Theme cho TeX-Compute | 14/14 gói có `tctheme` | đạt, trừ cầu nối cũ ở mục 5 |
| Biên dịch nhanh | lõi thêm 0,03 giây lúc nạp; tổng một lượt showcase của 14 gói 55,5 giây, mốc S-A2 là 55,9 giây | đạt về tổng thể; từng gói chưa kết luận được |

Ngoại lệ đã duyệt: `alevel-pm1` từng in trắng chữ thân sau trang mở chương; sửa lỗi này làm đổi ảnh chuẩn.

## 2. Từng gói

Cột "Lệnh chưa phủ": số lệnh có trong tài liệu nhưng chưa xuất hiện trong tài liệu ảnh chuẩn, trên tổng số lệnh có tài liệu. Hỏng ở các lệnh này thì phép so ảnh không thấy.

| `style=` | Gói | Engine | Theme | Dòng mã | Tài liệu chuẩn | Lệnh chưa phủ |
| :--- | :--- | :--- | :---: | ---: | ---: | ---: |
| `university-01-stewart` | `stewartvn` | pdfLaTeX | 4 | 3.734 | 7 | 24/112 |
| `school-02-pearson-pure` | `pearson-cp1` | LuaLaTeX | 1 | 1.990 | 6 | 12/56 |
| `solution-03-thpt` | `vnsolmanual` | LuaLaTeX, pdfLaTeX | 4 | 3.096 | 5 | 21/81 |
| `exam-04-thpt` | `vnthptbook` | LuaLaTeX, XeLaTeX | 4 | 2.662 | 3 | 51/122 |
| `exam-05-olympiad` | `olympiadbook` | LuaLaTeX, pdfLaTeX | 4 | 2.266 | 5 | 20/51 |
| `topic-06-olympiad` | `vnolympiad` | LuaLaTeX, pdfLaTeX | 4 | 2.547 | 7 | 32/104 |
| `notebook-07-cornell` | `cornellnote` | LuaLaTeX | 2 | 5.312 | 5 | 12/58 |
| `university-08-physics` | `pearson_physics_pages` | LuaLaTeX | 1 | 2.239 | 3 | 6/66 |
| `university-09-calculus` | `calcet` | LuaLaTeX, XeLaTeX | 1 | 2.587 | 3 | 45/116 |
| `school-10-alevel-pure` | `alevelpm1` | LuaLaTeX | 1 | 3.847 | 6 | 21/75 |
| `school-11-ib-physics` | `ib-physics` | LuaLaTeX | 1 | 3.490 | 7 | 42/130 |
| `school-12-igcse-math` | `igcsemath` | LuaLaTeX | 1 | 4.521 | 6 | 48/112 |
| `school-13-secondary-math` | `mcs` | LuaLaTeX | 1 | 2.727 | 2 | 0/73 |
| `school-14-igcse-topics` | `igcsebook` | LuaLaTeX | 1 | 6.864 | 4 | 28/78 |

Dòng mã gồm mọi tệp TeX và Lua trong `src/`, kể cả adapter và tệp sinh. Engine đầu là mặc định.

### Giới hạn riêng

| Gói | Giới hạn |
| :--- | :--- |
| `university-01-stewart` | nhiều ghi chú lề dồn cuối trang có thể đè đường kẻ của khối ví dụ |
| `solution-03-thpt` | gói gốc không có bìa và chương; adapter dựng các trang này từ chi tiết sẵn có |
| `exam-05-olympiad`, `exam-04-thpt` | chỉ có khổ của gói gốc khi dùng qua lõi |
| `topic-06-olympiad` | cầu nối hình học cũ không dùng được (mục 5) |
| `notebook-07-cornell` | đáp số ngắn dài quá bốn ô không vào phiếu trả lời của bản giáo viên; 37 tên lệnh trong tài liệu chưa đối chiếu được; cầu nối hình học cũ (mục 5) |
| `school-10-alevel-pure` | khối và trang tóm tắt không ngắt trang, như gói gốc |
| `school-12-igcse-math` | ảnh chuẩn dùng phông tự do; diện mạo với Dax, Formata, Minion chưa kiểm |
| `school-14-igcse-topics` | đề bài của ví dụ không ngắt trang; `BookCue`, `BookRecall` dùng bản dự phòng của lõi |

## 3. Tùy chọn chung

`mode` và `locale` dùng được đủ giá trị ở mọi gói khi viết bằng `tsbook`. Bảng này nói về việc **nạp thẳng gói gốc**. Giá trị không có thì gói cảnh báo rồi bỏ qua.

| `style=` | `mode` | `output=print` | `locale` | `paper` | `fonts=licensed` | `draft` |
| :--- | :--- | :---: | :--- | :--- | :---: | :---: |
| `university-01-stewart` | cả ba | – | vi | a4 | – | – |
| `school-02-pearson-pure` | student | – | en | a4 | – | có |
| `solution-03-thpt` | teacher | – | vi | a4, a5, b5, letter | – | – |
| `exam-04-thpt` | cả ba | có | vi | a4 | – | – |
| `exam-05-olympiad` | student, teacher | có | vi, en | a4, b5 | – | – |
| `topic-06-olympiad` | student, teacher | – | vi | a4, a5, b5, letter | – | – |
| `notebook-07-cornell` | student, teacher | có | vi | a4, a5, b5, letter | – | – |
| `university-08-physics` | student | – | en | khổ gốc | – | – |
| `university-09-calculus` | student, teacher | có | vi, en | khổ gốc | có | có |
| `school-10-alevel-pure` | student | có | en | khổ gốc | có | có |
| `school-11-ib-physics` | student | – | en | khổ gốc | – | – |
| `school-12-igcse-math` | student | có | en | khổ gốc | có | – |
| `school-13-secondary-math` | student | – | en | khổ gốc | – | – |
| `school-14-igcse-topics` | student | có | en | khổ gốc | có | có |

`fonts=licensed` mới kiểm được tới bước báo thiếu phông. `output=print` đã thử nạp nhưng chưa có văn bản kiểm riêng.

## 4. Những gì đang được kiểm

- **Kiểm tĩnh (T0):** cấu trúc thư mục, hợp đồng, bảng tùy chọn, tệp sinh. 14 gói, 0 lỗi, 0 nợ; 55 bài thử công cụ đạt.
- **Tài liệu gốc (T1):** 14/14 xanh, dựng mới toàn bộ, không dùng kết quả nhớ.
- **Văn bản chung:** 5 văn bản (sách, bản mẫu, đề thi, sổ ghi chép, hình compute), 0 lỗi ở 14 gói, lõi trơn và gói thử từ khung mẫu.
- **Tùy chọn:** 255 lần thử, gồm 238 của 14 gói và 17 của gói thử.
- **Hằng tuần:** lịch dựng lại đủ 14 gói; GitHub chỉ chạy lịch từ nhánh mặc định.

CI chỉ chạy khi `TeX-Style Library/`, `TeX-Compute Library/core/src/` hoặc tệp CI thay đổi. Commit chỉ sửa `docs/` không tạo lượt chạy.

## 5. Còn lại, theo thứ tự nên làm

1. **Cầu nối hình học cũ.** Mục 8 của plan-015 có ghi việc này nhưng chưa làm. `vnolympiad` với `geo=fastgeo` cần `fastgeo-draw.sty`, và `\CornellGeoPad`, `\CornellGeoSplit` của `cornellnote` dựa trên các lệnh `\Geo...`; thư viện compute trong kho không còn các tệp và lệnh này. Mặc định `geo=tikz` và hình compute qua `tctheme` không bị ảnh hưởng.
2. **Ngưỡng tốc độ 10% cho từng gói.** Đã đo lại, nhưng hai lần đo ở hai máy khác nhau, từng gói lệch từ −19% đến +26% cả lên lẫn xuống nên không tách được khỏi nhiễu. Muốn kết luận thì phải đo bản cũ và bản mới trên cùng một máy. Năm lượt thử engine phụ đều qua.
3. **Phủ ảnh chuẩn.** Bổ sung trước cho `thpt`, `igcse-math`, `calcet`, `ib-physics`.
4. **Kịch bản kiểm cục bộ** của `book-02`, `03`, `05`, `06`, `08` còn tìm tệp theo cách xếp cũ nên không chạy được. CI không dùng chúng.
5. **Lệnh cài đặt trong văn bản** (`\smsetup`, `\olympsetup`, `\CornellSetup`) chưa nhận tên tùy chọn chung.
6. **Khung mẫu** chỉ tạo gói `.sty`, chưa có mẫu `.cls`.
7. **`TeX-Docs-v2`:** hoãn theo quyết định của người dùng.

## 6. Tên style

Mẫu `<loại>-<số>-<đặc điểm>`, trùng tên thư mục `Book/<loại>/<tên>/`. Quy tắc và bộ kiểm: `TeX-Style Library/README.md`, `tools/check.py`.

| Tên cũ | Tên mới |
| :--- | :--- |
| `stewart` | `university-01-stewart` |
| `pearson-cp1` | `school-02-pearson-pure` |
| `solution-manual` | `solution-03-thpt` |
| `thpt` | `exam-04-thpt` |
| `contest` | `exam-05-olympiad` |
| `olympiad` | `topic-06-olympiad` |
| `cornell` | `notebook-07-cornell` |
| `university-physics` | `university-08-physics` |
| `calcet` | `university-09-calculus` |
| `alevel-pm1` | `school-10-alevel-pure` |
| `ib-physics` | `school-11-ib-physics` |
| `igcse-math` | `school-12-igcse-math` |
| `mcs` | `school-13-secondary-math` |
| `igcse-book` | `school-14-igcse-topics` |

Tên cũ trong `style=` vẫn chạy và được nhắc đổi trong log. Tên theme hình khi gọi tay (`\TCTheme{name=...}`) phải dùng tên mới. Tên tệp `.sty`, `.cls` không đổi. Plan-015 và các báo cáo trước đó giữ tên cũ.
