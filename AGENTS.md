# Quy tắc Workspace `TeX-Packages-v3`

Repo này tách riêng `TeX-Compute Library/` và `TeX-Style Library/` để phát triển độc lập với `TeX Editor`.

- Khi làm việc trong `TeX-Compute Library/`, tuân thủ thêm [`TeX-Compute Library/AGENTS.md`](TeX-Compute%20Library/AGENTS.md).
- Tiến độ nền kiểm định `TeX-Compute Library`: [`docs/reviews/review-014_compute-audit-baseline.md`](docs/reviews/review-014_compute-audit-baseline.md) và [`docs/plans/plan-014_compute-full-audit.md`](docs/plans/plan-014_compute-full-audit.md).
- PDF duyệt lệnh vẽ (Atlas): đặc tả ở `docs/draw-atlas/scenarios.py`, bộ chấm `scripts/draw_atlas.py`, kết quả trên nhánh `ci-report` thư mục `previews/`.
- **Không** chạy biên dịch TeX/test nặng cục bộ: mọi bài test TeX và kiểm định PDF/PNG chạy trên GitHub Actions (`.github/workflows/tc-library.yml` và `.github/workflows/tc-audit.yml`).
- Trả lời người dùng bằng tiếng Việt ngắn gọn, trực diện.
