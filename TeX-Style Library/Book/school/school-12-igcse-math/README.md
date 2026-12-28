# school-12-igcse-math

Giáo khoa Toán Cambridge IGCSE. Định danh trong thư viện: `style=school-12-igcse-math`.

## Dùng

Viết bằng lệnh chung `Book*`, đổi được sang gói khác bằng một khóa:

```latex
\documentclass[style=school-12-igcse-math]{tsbook}
```

Thêm thành phần chỉ gói này có (hộp từ khóa, phần, ô bài làm và giải thích, bảng định nghĩa, khung số, sàng số, trục số, đồ thị, phím máy tính, lời cảm ơn) thẳng vào giữa văn bản, như trong bản mẫu.

Biên dịch bằng LuaLaTeX, ít nhất hai lượt: `latexmk examples/showcase.tex`. PDF ra ở `build/`.

Tùy chọn chung gói này nhận khi nạp:

| Tùy chọn | Giá trị | Ý nghĩa |
| :--- | :--- | :--- |
| `output` | `print`, `screen` | bản in; `screen` thêm liên kết |

Giá trị chung khác bị bỏ qua kèm cảnh báo. Riêng `mode` và `locale`, khi viết bằng `tsbook` thì luôn dùng được đủ giá trị.

Gói cần phông Dax, Formata, Minion Pro do bạn tự có: đặt `\igcfontpath` trước `\documentclass`, xem [Hướng dẫn dùng](docs/user-guide.md).

## Tài liệu

- [Hướng dẫn dùng](docs/user-guide.md)
- [Tra cứu phần riêng của gói](docs/api-reference.md)
- Bản mẫu: [đủ thành phần](examples/showcase.pdf), [văn bản chung của mọi gói](examples/unified-demo.pdf)
- [Lệnh chung `Book*`](../../../core/docs/contract.md)
- [Lịch sử thay đổi](CHANGELOG.md)
