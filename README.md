# TeX-Packages v3

Kho độc lập chứa hai thư viện LaTeX:

| Thư mục | Vai trò |
| :--- | :--- |
| [`TeX-Style Library/`](TeX-Style%20Library/README.md) | 14 kiểu sách dùng chung bộ lệnh `Book*`: viết văn bản một lần, đổi kiểu bằng `style=` |
| `TeX-Compute Library/` | Tính toán và vẽ hình (hình học, đồ thị, xác suất, dãy số...); mỗi kiểu sách có sẵn theme cho hình |

Tài liệu và công cụ quanh hai thư viện:

| Đường dẫn | Vai trò |
| :--- | :--- |
| [`HUONG-DAN-AI/`](HUONG-DAN-AI/README.md) | Mỗi gói tính toán, mỗi kiểu sách một tệp ngắn, tự đủ: đưa cho AI kèm đề bài là viết được mã |
| [`docs/standards/`](docs/standards/README.md) | Chuẩn thiết kế của gói tính toán và kiểu sách: đọc trước khi sửa mã |
| `docs/plans/` | Kế hoạch đang làm; bản hiện hành của phần style là `plan-016_clean-standard.md` |
| [`docs/design/`](docs/design/design-002_draw-themes.md) | Danh mục theme hình có ảnh minh họa; chuẩn lệnh compute |
| `docs/reviews/` | Báo cáo tình trạng |
| `docs/draw-atlas/`, `docs/compute-audit/`, `scripts/` | Đặc tả và bộ chấm hình của TeX-Compute |
| `.github/workflows/` | Kiểm bằng TeX Live 2025: `ts-style.yml` (style), `tc-library.yml` và `tc-audit.yml` (compute) |

## Kiểm tra tại máy (vài giây, không cần TeX)

```bash
python3 "TeX-Style Library/tools/check.py" fast
```

```bash
python3 "TeX-Compute Library/tools/check.py" fast
```

Phần cần TeX chạy trên GitHub Actions; kết quả và PDF nằm ở nhánh `ci-report`, thư mục `previews/`.

Lịch sử trước 2026-12-28 lưu ở kho riêng tư [tex-packages-v3-archive](https://github.com/ducquanghuy51-art/tex-packages-v3-archive).
