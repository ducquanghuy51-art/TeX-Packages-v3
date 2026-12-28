# topic-06-olympiad

Chuyên đề Olympic. Định danh trong thư viện: `style=topic-06-olympiad`.

## Dùng

Viết bằng lệnh chung `Book*`, đổi được sang gói khác bằng một khóa:

```latex
\documentclass[style=topic-06-olympiad]{tsbook}
```

Thêm thành phần chỉ gói này có (khẳng định trong chứng minh, độ khó, hình học TikZ, bàn cờ, bảng ký hiệu) thẳng vào giữa văn bản, như trong bản mẫu.

Biên dịch bằng LuaLaTeX (cũng khai hỗ trợ pdfLaTeX), ít nhất hai lượt: `latexmk examples/showcase.tex`. PDF ra ở `build/`.

Tùy chọn chung gói này nhận khi nạp:

| Tùy chọn | Giá trị | Ý nghĩa |
| :--- | :--- | :--- |
| `theme` | `egmo`, `springer`, `aops`, `classicbw` | bảng màu; đầu là mặc định |
| `mode` | `student`, `teacher` | bản học sinh, bản giáo viên |
| `paper` | `a4`, `a5`, `b5`, `letter` | khổ giấy; bỏ trống thì theo thiết kế của gói |

Giá trị chung khác bị bỏ qua kèm cảnh báo. Riêng `mode` và `locale`, khi viết bằng `tsbook` thì luôn dùng được đủ giá trị.

Gói còn có hai chế độ riêng: `mode=hintsonly` chỉ in gợi ý, `mode=inline` in lời giải ngay dưới đề; đổi được sau khi nạp bằng `\olsetup{mode=hintsonly}`. Nền trang mặc định trắng, `pagecolor=true` cho nền kem.

## Tài liệu

- [Tra cứu phần riêng của gói](docs/api-reference.md)
- Bản mẫu: [đủ thành phần](examples/showcase.pdf), [văn bản chung của mọi gói](examples/unified-demo.pdf)
- [Lệnh chung `Book*`](../../../core/docs/contract.md)
- [Lịch sử thay đổi](CHANGELOG.md)
