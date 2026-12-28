# @id@

@meaning@. Định danh trong thư viện: `style=@id@`.

## Dùng

Viết bằng lệnh chung `Book*`, đổi được sang gói khác bằng một khóa:

```latex
\documentclass[style=@id@, mode=teacher]{tsbook}
```

Thêm thành phần chỉ gói này có thẳng vào giữa văn bản, như trong bản mẫu.

Biên dịch bằng LuaLaTeX, ít nhất hai lượt: `latexmk examples/showcase.tex` (PDF ra ở `build/`).

| Tùy chọn | Giá trị |
| :--- | :--- |
| `mode` | `student`, `teacher` |
| `theme` | `blue` (mặc định), `green` |
| `paper` | `a4` (mặc định), `a5`, `b5`, `letter` |

## Tài liệu

- [Tra cứu phần riêng của gói](docs/api-reference.md)
- Bản mẫu: [đủ thành phần](examples/showcase.tex), [văn bản chung của mọi gói](examples/unified-demo.tex)
- [Lệnh chung `Book*`](../../../core/docs/contract.md) và [cách viết adapter](../../../core/README.md)
- [Lịch sử thay đổi](CHANGELOG.md)
