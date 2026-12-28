# school-10-alevel-pure

Giáo khoa A Level Pure Mathematics 1. Định danh trong thư viện: `style=school-10-alevel-pure`.

## Dùng

Viết bằng lệnh chung `Book*`, đổi được sang gói khác bằng một khóa:

```latex
\documentclass[style=school-10-alevel-pure]{tsbook}
```

Thêm thành phần chỉ gói này có (bảng kiến thức cần có, hộp khám phá, lời giải có lời bình, bảng kiểm…) thẳng vào giữa văn bản, như trong bản mẫu.

Biên dịch bằng LuaLaTeX, ít nhất hai lượt: `latexmk examples/showcase.tex`. PDF ra ở `build/`.

Tùy chọn chung gói này nhận khi nạp:

| Tùy chọn | Giá trị | Ý nghĩa |
| :--- | :--- | :--- |
| `output` | `screen`, `print` | đọc màn hình hay in |
| `fonts` | `free`, `licensed` | phông tự do hay bản quyền |
| `draft` | `true`, `false` | bản nháp |

Giá trị chung khác bị bỏ qua kèm cảnh báo. Riêng `mode` và `locale`, khi viết bằng `tsbook` thì luôn dùng được đủ giá trị.

`fonts=licensed` cần bạn tự có tệp phông bản quyền.

## Tài liệu

- [Hướng dẫn dùng](docs/user-guide.md)
- [Tra cứu phần riêng của gói](docs/api-reference.md)
- Bản mẫu: [đủ thành phần](examples/showcase.pdf), [văn bản chung của mọi gói](examples/unified-demo.pdf)
- [Lệnh chung `Book*`](../../../core/docs/contract.md)
- [Lịch sử thay đổi](CHANGELOG.md)
