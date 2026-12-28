# university-09-calculus

Giáo trình Giải tích. Định danh trong thư viện: `style=university-09-calculus`.

## Dùng

Viết bằng lệnh chung `Book*`, đổi được sang gói khác bằng một khóa:

```latex
\documentclass[style=university-09-calculus]{tsbook}
```

Thêm thành phần chỉ gói này có (kiểm tra nhanh, khung khái niệm, trang liên hệ, tiểu sử, đồ thị có lưới…) thẳng vào giữa văn bản, như trong bản mẫu.

Biên dịch bằng LuaLaTeX (cũng khai hỗ trợ XeLaTeX), ít nhất hai lượt: `latexmk examples/showcase.tex`. PDF ra ở `build/`.

Tùy chọn chung gói này nhận khi nạp:

| Tùy chọn | Giá trị | Ý nghĩa |
| :--- | :--- | :--- |
| `mode` | `student`, `teacher` | bản học sinh, bản giáo viên |
| `output` | `screen`, `print` | đọc màn hình hay in |
| `locale` | `vi`, `en` | ngôn ngữ nhãn |
| `fonts` | `free`, `licensed` | phông tự do hay bản quyền |
| `draft` | `true`, `false` | bản nháp |

Giá trị chung khác bị bỏ qua kèm cảnh báo. Riêng `mode` và `locale`, khi viết bằng `tsbook` thì luôn dùng được đủ giá trị.

`fonts=licensed` cần bạn tự có tệp phông bản quyền.

## Tài liệu

- [Tra cứu phần riêng của gói](docs/api-reference.md)
- Bản mẫu: [đủ thành phần](examples/showcase.pdf), [văn bản chung của mọi gói](examples/unified-demo.pdf)
- [Lệnh chung `Book*`](../../../core/docs/contract.md)
- [Lịch sử thay đổi](CHANGELOG.md)
