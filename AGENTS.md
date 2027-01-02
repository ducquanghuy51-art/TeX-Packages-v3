# Quy tắc Workspace `TeX-Packages-v3`

Kho độc lập gồm `TeX-Compute Library/` và `TeX-Style Library/`. Ưu tiên chuẩn chung hơn tương thích với bản cũ, nhưng không được làm đổi thẩm mỹ của các gói.

- **Chuẩn thiết kế**, đọc trước khi sửa mã: [`docs/standards/compute.md`](docs/standards/compute.md) cho gói tính toán, [`docs/standards/style.md`](docs/standards/style.md) cho kiểu sách. Đổi quy tắc thì sửa tệp chuẩn trong cùng commit. Kiểu sách chỉ chạy bằng `lualatex`; gói tính toán chạy trên cả ba máy.
- Khi làm việc trong `TeX-Compute Library/`, tuân thủ thêm [`TeX-Compute Library/AGENTS.md`](TeX-Compute%20Library/AGENTS.md).
- Tiến độ nền kiểm định `TeX-Compute Library`: [`docs/reviews/review-014_compute-audit-baseline.md`](docs/reviews/review-014_compute-audit-baseline.md) và [`docs/plans/plan-014_compute-full-audit.md`](docs/plans/plan-014_compute-full-audit.md).
- PDF duyệt lệnh vẽ (Atlas): đặc tả ở `docs/draw-atlas/scenarios.py`, bộ chấm `scripts/draw_atlas.py`, kết quả trên nhánh `ci-report` thư mục `previews/`.
- Khi làm việc trong `TeX-Style Library/`: theo [`docs/plans/plan-016_clean-standard.md`](docs/plans/plan-016_clean-standard.md); giữ nguyên thiết kế riêng của từng gói. Trang chuẩn ở `tests/expected/baseline/` của mỗi gói khóa hình thức: thêm bản mới thì xem ảnh trước, thay bản cũ thì phải được người dùng duyệt. Tra lệnh ở `docs/api-map.json` của gói trước khi đọc mã; sửa `src/` xong thì chạy `python "TeX-Style Library/tools/check.py" api-map` rồi `fast`. Lệnh `Book*` chung: khai ở `contract.toml`, xem `core/README.md`; sửa xong chạy `check.py contract`. Tùy chọn chung của gói: `\BookPackageOptions` trong tệp điểm vào. Tạo gói mới: `tools/new_style.py`, xem [`TeX-Style Library/README.md`](TeX-Style%20Library/README.md).
- Khi làm việc trong `TeX-Guide App/` (app trình bày dự án): theo [`docs/plans/plan-018_tex-guide-app.md`](docs/plans/plan-018_tex-guide-app.md) và [`TeX-Guide App/README.md`](TeX-Guide%20App/README.md); sửa xong chạy `python "TeX-Guide App/tools/guide.py" check`.
- `HUONG-DAN-AI/` do máy sinh, không sửa tay: sửa `package.toml`, `keys.toml`, `contract.toml`, lệnh riêng của kiểu sách hay ví dụ xong thì chạy `python "TeX-Guide App/tools/ai_guide.py"`.
- `docs/design/design-002_draw-themes.md` do máy sinh: thêm hay sửa `\TCDefineTheme`, `tctheme-*` hoặc `TeX-Guide App/content/themes.toml` xong thì chạy `python "TeX-Guide App/tools/theme_page.py"`.
- **Không** chạy biên dịch TeX/test nặng cục bộ: mọi bài test TeX và kiểm định PDF/PNG chạy trên GitHub Actions (`ts-style.yml`, `tc-library.yml`, `tc-audit.yml`, `tg-app.yml` trong `.github/workflows/`).
- Trả lời người dùng bằng tiếng Việt ngắn gọn, trực diện.
