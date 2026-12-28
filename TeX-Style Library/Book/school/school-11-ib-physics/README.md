# school-11-ib-physics

Giáo khoa Vật lý IB Diploma. Định danh trong thư viện: `style=school-11-ib-physics`.

## Dùng

Viết bằng lệnh chung `Book*`, đổi được sang gói khác bằng một khóa:

```latex
\documentclass[style=school-11-ib-physics]{tsbook}
```

Thêm thành phần chỉ gói này có (dải công thức, hộp ToK, Bản chất khoa học, hộp chuyên đề, bảng và hình đôi, đồ thị có ô sai số, thuật ngữ, chỉ mục) thẳng vào giữa văn bản, như trong bản mẫu.

Biên dịch bằng LuaLaTeX, ít nhất hai lượt: `latexmk examples/showcase.tex`. PDF ra ở `build/`.

Gói chỉ có một bảng màu và một khổ sách, nên các tùy chọn chung `theme`, `paper`, `output`, `fonts`, `draft` không đổi gì. `mode` và `locale` dùng được khi viết bằng `tsbook`.

## Tài liệu

- [Hướng dẫn dùng](docs/user-guide.md)
- [Tra cứu phần riêng của gói](docs/api-reference.md)
- Bản mẫu: [đủ thành phần](examples/showcase.pdf), [văn bản chung của mọi gói](examples/unified-demo.pdf)
- [Lệnh chung `Book*`](../../../core/docs/contract.md)
- [Lịch sử thay đổi](CHANGELOG.md)
