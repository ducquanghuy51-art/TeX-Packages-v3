# solution-03-thpt

Sách lời giải đề thi THPT. Định danh trong thư viện: `style=solution-03-thpt`.

## Dùng

Viết bằng lệnh chung `Book*`, đổi được sang gói khác bằng một khóa:

```latex
\documentclass[style=solution-03-thpt]{tsbook}
```

Thêm thành phần chỉ gói này có (trục mốc lời giải, xét từng ý đúng sai, barem, mẹo và máy tính, bẫy mất điểm, bảng biến thiên, phân tích đề) thẳng vào giữa văn bản, như trong bản mẫu.

Biên dịch bằng LuaLaTeX (cũng khai hỗ trợ pdfLaTeX), ít nhất hai lượt: `latexmk examples/showcase.tex`. PDF ra ở `build/`.

Tùy chọn chung gói này nhận khi nạp:

| Tùy chọn | Giá trị | Ý nghĩa |
| :--- | :--- | :--- |
| `theme` | `aops`, `zkai`, `cambridge`, `monochrome` | bảng màu; đầu là mặc định |
| `paper` | `a4`, `a5`, `b5`, `letter` | khổ giấy; bỏ trống thì theo thiết kế của gói |

Giá trị chung khác bị bỏ qua kèm cảnh báo. Riêng `mode` và `locale`, khi viết bằng `tsbook` thì luôn dùng được đủ giá trị.

Khi gõ URL cho mã QR, viết `%` là `\%` và `#` là `\#`.

## Tài liệu

- [Hướng dẫn dùng](docs/user-guide.md)
- [Tra cứu phần riêng của gói](docs/api-reference.md)
- Bản mẫu: [đủ thành phần](examples/showcase.pdf), [văn bản chung của mọi gói](examples/unified-demo.pdf)
- [Lệnh chung `Book*`](../../../core/docs/contract.md)
- [Lịch sử thay đổi](CHANGELOG.md)
- Giấy phép LPPL 1.3c: [LICENSE](LICENSE)
