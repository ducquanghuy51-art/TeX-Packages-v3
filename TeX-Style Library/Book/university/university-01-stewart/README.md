# university-01-stewart

Giáo trình STEM kiểu Stewart, tiếng Việt. Định danh trong thư viện: `style=university-01-stewart`.

## Dùng

Viết bằng lệnh chung `Book*`, đổi được sang gói khác bằng một khóa:

```latex
\documentclass[style=university-01-stewart]{tsbook}
```

Thêm thành phần chỉ gói này có (bảng biến thiên, lời giải có giải thích, hộp phương pháp, mô hình hóa, dự án, sơ đồ tổng kết) thẳng vào giữa văn bản, như trong bản mẫu.

Biên dịch bằng pdfLaTeX, ít nhất hai lượt: `latexmk examples/showcase.tex`. PDF ra ở `build/`.

Tùy chọn chung gói này nhận khi nạp:

| Tùy chọn | Giá trị | Ý nghĩa |
| :--- | :--- | :--- |
| `theme` | `stewart`, `cambridge`, `oxford`, `monochrome` | bảng màu; đầu là mặc định |
| `mode` | `student`, `teacher`, `keyonly` | bản học sinh, giáo viên, chỉ đáp án |
| `paper` | `a4` | khổ giấy; bỏ trống thì theo thiết kế của gói |

Giá trị chung khác bị bỏ qua kèm cảnh báo. Riêng `mode` và `locale`, khi viết bằng `tsbook` thì luôn dùng được đủ giá trị.

## Tài liệu

- [Hướng dẫn dùng](docs/user-guide.md)
- [Tra cứu phần riêng của gói](docs/api-reference.md)
- Bản mẫu: [đủ thành phần](examples/showcase.pdf), [văn bản chung của mọi gói](examples/unified-demo.pdf)
- [Lệnh chung `Book*`](../../../core/docs/contract.md)
- [Lịch sử thay đổi](CHANGELOG.md)
