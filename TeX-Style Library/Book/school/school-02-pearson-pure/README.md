# school-02-pearson-pure

Giáo khoa A Level kiểu Pearson Core Pure. Định danh trong thư viện: `style=school-02-pearson-pure`.

## Dùng

Viết bằng lệnh chung `Book*`, đổi được sang gói khác bằng một khóa:

```latex
\documentclass[style=school-02-pearson-pure]{tsbook}
```

Thêm thành phần chỉ gói này có (thẻ kiến thức cũ, khung nhắc, lời giải có nét nối chú thích, hai cách giải song song, huy hiệu câu hỏi) thẳng vào giữa văn bản, như trong bản mẫu.

Biên dịch bằng LuaLaTeX, ít nhất hai lượt: `latexmk examples/showcase.tex`. PDF ra ở `build/`.

Tùy chọn chung gói này nhận khi nạp:

| Tùy chọn | Giá trị | Ý nghĩa |
| :--- | :--- | :--- |
| `paper` | `a4` | khổ giấy; bỏ trống thì theo thiết kế của gói |
| `draft` | `true`, `false` | bản nháp |

Giá trị chung khác bị bỏ qua kèm cảnh báo. Riêng `mode` và `locale`, khi viết bằng `tsbook` thì luôn dùng được đủ giá trị.

## Tài liệu

- [Tra cứu phần riêng của gói](docs/api-reference.md)
- Bản mẫu: [đủ thành phần](examples/showcase.pdf), [văn bản chung của mọi gói](examples/unified-demo.pdf)
- [Lệnh chung `Book*`](../../../core/docs/contract.md)
- [Lịch sử thay đổi](CHANGELOG.md)
