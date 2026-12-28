# exam-05-olympiad

Tuyển tập đề thi Olympic. Định danh trong thư viện: `style=exam-05-olympiad`.

## Dùng

Viết bằng lệnh chung `Book*`, đổi được sang gói khác bằng một khóa:

```latex
\documentclass[style=exam-05-olympiad]{tsbook}
```

Thêm thành phần chỉ gói này có (khẳng định, mốc điểm và thang điểm, ghi chú sau câu, hình cạnh đề, bảng thống kê, bảng tra cứu chuyên đề, ký hiệu toán) thẳng vào giữa văn bản, như trong bản mẫu.

Biên dịch bằng LuaLaTeX (cũng khai hỗ trợ pdfLaTeX), ít nhất hai lượt: `latexmk examples/showcase.tex`. PDF ra ở `build/`.

Tùy chọn chung gói này nhận khi nạp:

| Tùy chọn | Giá trị | Ý nghĩa |
| :--- | :--- | :--- |
| `theme` | `navy`, `crimson`, `emerald`, `monochrome` | bảng màu; đầu là mặc định |
| `mode` | `student`, `teacher` | bản học sinh, bản giáo viên |
| `output` | `screen`, `print` | đọc màn hình hay in |
| `locale` | `vi`, `en` | ngôn ngữ nhãn |
| `paper` | `a4`, `b5` | khổ giấy; bỏ trống thì theo thiết kế của gói |

Giá trị chung khác bị bỏ qua kèm cảnh báo. Riêng `mode` và `locale`, khi viết bằng `tsbook` thì luôn dùng được đủ giá trị.

## Tài liệu

- [Hướng dẫn dùng](docs/user-guide.md)
- [Tra cứu phần riêng của gói](docs/api-reference.md)
- Bản mẫu: [đủ thành phần](examples/showcase.pdf), [văn bản chung của mọi gói](examples/unified-demo.pdf)
- [Lệnh chung `Book*`](../../../core/docs/contract.md)
- [Lịch sử thay đổi](CHANGELOG.md)
