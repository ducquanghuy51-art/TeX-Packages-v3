# notebook-07-cornell

Sổ ghi chép Cornell. Định danh trong thư viện: `style=notebook-07-cornell`.

## Dùng

Viết bằng lệnh chung `Book*`, đổi được sang gói khác bằng một khóa:

```latex
\documentclass[style=notebook-07-cornell]{tsbook}
```

Thêm thành phần chỉ gói này có (thẻ công thức, thẻ ghi nhớ, khung vẽ, tờ tra cứu nhanh, bìa sau) thẳng vào giữa văn bản, như trong bản mẫu.

Biên dịch bằng LuaLaTeX, ít nhất hai lượt: `latexmk examples/showcase.tex`. PDF ra ở `build/`.

Tùy chọn chung gói này nhận khi nạp:

| Tùy chọn | Giá trị | Ý nghĩa |
| :--- | :--- | :--- |
| `theme` | `obsidian`, `classicbw` | bảng màu; đầu là mặc định |
| `mode` | `student`, `teacher` | bản học sinh, bản giáo viên |
| `output` | `screen`, `print` | đọc màn hình hay in |
| `paper` | `a4`, `a5`, `b5`, `letter` | khổ giấy; bỏ trống thì theo thiết kế của gói |

Giá trị chung khác bị bỏ qua kèm cảnh báo. Riêng `mode` và `locale`, khi viết bằng `tsbook` thì luôn dùng được đủ giá trị.

## Tài liệu

- [Tra cứu phần riêng của gói](docs/api-reference.md)
- Bản mẫu: [đủ thành phần](examples/showcase.pdf), [văn bản chung của mọi gói](examples/unified-demo.pdf)
- [Lệnh chung `Book*`](../../../core/docs/contract.md)
- [Lịch sử thay đổi](CHANGELOG.md)
