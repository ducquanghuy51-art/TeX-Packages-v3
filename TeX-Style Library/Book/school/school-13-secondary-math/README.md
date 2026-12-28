# school-13-secondary-math

Giáo khoa Toán Cambridge Secondary. Định danh trong thư viện: `style=school-13-secondary-math`.

## Dùng

Viết bằng lệnh chung `Book*`, đổi được sang gói khác bằng một khóa:

```latex
\documentclass[style=school-13-secondary-math]{tsbook}
```

Thêm thành phần chỉ gói này có (hộp hoạt động, trục số, thang đo, panel đôi…) thẳng vào giữa văn bản, như trong bản mẫu.

Biên dịch bằng LuaLaTeX, ít nhất hai lượt: `latexmk examples/showcase.tex`. PDF ra ở `build/`.

Khổ sách: `paper=210x275` (mặc định) hoặc `paper=195x255`. Gói chỉ có một bảng màu, nên `theme`, `output`, `fonts`, `draft` không đổi gì.

## Tài liệu

- [Hướng dẫn dùng](docs/user-guide.md)
- [Tra cứu phần riêng của gói](docs/api-reference.md)
- Bản mẫu: [đủ thành phần](examples/showcase.pdf), [văn bản chung của mọi gói](examples/unified-demo.pdf)
- [Lệnh chung `Book*`](../../../core/docs/contract.md)
- [Lịch sử thay đổi](CHANGELOG.md)
- [Đặc tả thiết kế](design/master-spec.md)
