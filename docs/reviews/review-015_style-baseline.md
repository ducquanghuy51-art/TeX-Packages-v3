# Review 015: mốc nền của 14 gói TeX-Style (thẻ S-A2)

Môi trường: TeX Live 2025 (kho đã đóng băng), Ubuntu, GitHub Actions. Tài liệu chuẩn của mỗi gói khai ở `[baseline]` trong `package.toml`; bản chuẩn ở `tests/expected/baseline/`.

## Kết luận

- **Cả 14 gói biên dịch được**: 67 tài liệu chuẩn lúc chốt, sau thêm hai trang thử chữ Việt. Thêm 5 lượt thử engine khác, đều qua: pdfLaTeX cho `book-03`, `book-05`, `book-06`; XeLaTeX cho `book-04`, `book-09`.
- **Giữ nguyên thiết kế:** 12/14 `showcase.tex` cho ảnh trùng mọi trang với PDF gốc. Hai gói còn lại: `book-12` chưa từng có PDF gốc; `book-14` chỉ khác ở phần chỉ mục, vì PDF gốc in sai.
- **Phủ:** mọi môi trường công khai mà `api-map.json` thấy đều có trong tài liệu chuẩn hoặc được mã gói tự mở. Lệnh thì chưa phủ hết, xem cột cuối bảng dưới.
- **Bộ kiểm** bắt đủ bốn lỗi gài sẵn (sai số chương, đổi màu, lệch khung 3pt, mất lời giải) và không báo nhầm bản không sửa.
- **Ổn định:** dựng lại từ đầu trên máy khác, 763 trang trùng bản chuẩn.

## Mốc tốc độ

Giây, trung vị; máy dùng chung của GitHub nên chỉ so các bản đo trên cùng một máy trong cùng lượt.

| Gói | Engine | Lớp gốc | Nạp gói | Một lượt showcase | Lệnh có tài liệu chưa phủ |
| :--- | :--- | ---: | ---: | ---: | ---: |
| book-01 stewartvn | pdfLaTeX | 0,13 | 0,67 | 6,73 | 24 |
| book-02 pearson-cp1 | LuaLaTeX | 0,47 | 1,69 | 2,57 | 12 |
| book-03 vnsolmanual | LuaLaTeX | 0,33 | 1,44 | 6,94 | 21 |
| book-04 vnthptbook | LuaLaTeX | 0,37 | 1,62 | 5,56 | 51 |
| book-05 olympiadbook | LuaLaTeX | 0,36 | 0,95 | 1,76 | 20 |
| book-06 vnolympiad | LuaLaTeX | 0,34 | 3,64 | 3,65 | 32 |
| book-07 cornellnote | LuaLaTeX | 0,41 | 1,31 | 6,93 | 12 |
| book-08 pearson_physics_pages | LuaLaTeX | 0,33 | 1,79 | 2,76 | 7 |
| book-09 calcet | LuaLaTeX | 0,37 | 2,00 | 2,64 | 45 |
| book-10 alevelpm1 | LuaLaTeX | 0,35 | 2,81 | 3,18 | 21 |
| book-11 ib-physics | LuaLaTeX | 0,35 | 2,17 | 2,93 | 42 |
| book-12 igcsemath | LuaLaTeX | 0,42 | 1,45 | 2,04 | 48 |
| book-13 mcs | LuaLaTeX | 0,33 | 1,48 | 2,97 | 0 |
| book-14 igcsebook | LuaLaTeX | 0,37 | 3,02 | 5,27 | 29 |

Nạp chậm nhất: `book-06`, `book-14`, `book-10`. Đây là nơi nên tối ưu trước.

## Lỗi có sẵn đã tìm ra

| Gói | Lỗi | Xử lý |
| :--- | :--- | :--- |
| book-14 | `.latexmkrc` mất bước `igm-index.lua`, chỉ mục in rác hoặc không biên dịch được | đã sửa; thay `showcase.pdf` |
| book-12 | `test-m4-toc.tex` trỏ tới `data/toc-data.tex` không còn tồn tại | đã sửa |
| book-13, book-14 | mất chữ tiếng Việt ở bóng thoại, chú thích viết tay (Comic Neue) và tiêu đề hộp của `book-13` (QTVagaRound) | đã sửa: phông phụ trong `src/assets/fonts/` bù đúng các chữ còn thiếu, ghép từ nét của chính phông gốc; `tests/cases/vietnamese.tex` thử các kiểu chữ |
| book-05, 07, 08 | PDF trong `examples/example-*` cũ hơn mã nguồn | giữ nguyên; bản chuẩn dựng từ mã hiện tại |
| book-04 | hai PDF trong `tests/cases` cũ hơn mã nguồn | như trên |

## Giới hạn

- `book-12` kiểm bằng phông tự do thay cho Dax, Formata, Minion. Ảnh chuẩn bảo vệ bố cục khi kiểm, không phải diện mạo với phông bản quyền.
- 37 tên `unresolved` của `cornellnote` chưa được đối chiếu.
- **Mất ký tự thì CI đỏ:** log có `Missing character` là gói không xanh.
- PDF bản chuẩn chụp hiện trạng, kể cả khuyết điểm có sẵn; không phải xác nhận rằng mọi trang đều đẹp.
