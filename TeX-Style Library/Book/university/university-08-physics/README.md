# university-08-physics

Giáo trình Vật lý đại học. Định danh trong thư viện: `style=university-08-physics`.

## Dùng

Viết bằng lệnh chung `Book*`, đổi được sang gói khác bằng một khóa:

```latex
\documentclass[style=university-08-physics]{tsbook}
```

Thêm thành phần chỉ gói này có (bước giải có nhãn, bảng tô xen kẽ, khung nhà nghiên cứu, hàng tóm tắt, hộp thuật ngữ, kiểu nét vectơ) thẳng vào giữa văn bản, như trong bản mẫu.

Biên dịch bằng LuaLaTeX, ít nhất hai lượt: `latexmk examples/showcase.tex`. PDF ra ở `build/`.

Gói chỉ có một bảng màu và một khổ sách, nên các tùy chọn chung `theme`, `paper`, `output`, `fonts`, `draft` không đổi gì. `mode` và `locale` dùng được khi viết bằng `tsbook`.

## Tài liệu

- [Tra cứu phần riêng của gói](docs/api-reference.md)
- Bản mẫu: [đủ thành phần](examples/showcase.pdf), [văn bản chung của mọi gói](examples/unified-demo.pdf)
- [Lệnh chung `Book*`](../../../core/docs/contract.md)
- [Lịch sử thay đổi](CHANGELOG.md)
