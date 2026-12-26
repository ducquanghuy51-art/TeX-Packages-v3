# TeX-Packages v3

Repository phát triển độc lập cho hai thư viện gói LaTeX (`TeX-Compute Library` và `TeX-Style Library`), tách khỏi `TeX Editor` để dễ lặp nhanh và kiểm định, sau này sẽ hợp nhất lại vào `TeX-Docs-v2` (tại thư mục `TeX Packages/`).

## Cấu trúc thư mục

| Đường dẫn | Nguồn gốc | Vai trò |
| :--- | :--- | :--- |
| `TeX-Compute Library/` | `TeX-Docs-v2@main` (`c00cff0`) | Thư viện tính toán & vẽ hình (`core` + 10 gói) |
| `TeX-Style Library/` | `TeX-Docs@main` (`75a8c1f`, `TeX-Style Packages/`) | Bộ `Book/` + `Test/` gốc để phát triển lại |
| `docs/plans/plan-014_compute-full-audit.md` | `TeX-Docs-v2@feat/compute-audit-phase-a` (`483bd27`) | Kế hoạch kiểm định toàn diện `TeX-Compute Library` |
| `docs/compute-audit/` | `TeX-Docs-v2@feat/compute-audit-phase-a` (`483bd27`) | 11 tài liệu kiểm định + harness + 3 theme thống nhất |
| `docs/reviews/review-014_compute-audit-baseline.md` | `TeX-Docs-v2@feat/compute-audit-phase-a` (`483bd27`) | Báo cáo nền Đỏ/Xanh Giai đoạn A (`230/230` lệnh, `43/43` triplet vẽ) |
| `scripts/audit-compute.py` & `scripts/test_audit_compute.py` | `TeX-Docs-v2@feat/compute-audit-phase-a` (`483bd27`) | Kiểm tra độ phủ API & phân tích Anti-Stub từ log CI |
| `.github/workflows/tc-library.yml` | `TeX-Docs-v2@main` | CI kiểm tra `TeX-Compute Library` |
| `.github/workflows/tc-audit.yml` | `TeX-Docs-v2@feat/compute-audit-phase-a` | CI biên dịch 11 PDF/PNG kiểm định & xuất artifact `compute-full-audit` |

## Kiểm tra cục bộ (nhanh, không biên dịch TeX)

```bash
python3 "TeX-Compute Library/tools/check.py" fast
python3 scripts/audit-compute.py --check-coverage
python3 -m unittest scripts/test_audit_compute.py -v
```

## Hợp nhất lại vào `TeX-Docs-v2` sau này

Hai thư mục gốc `TeX-Compute Library/` và `TeX-Style Library/` tương ứng trực tiếp với:
- `TeX-Docs-v2/TeX Packages/TeX-Compute Library/`
- `TeX-Docs-v2/TeX Packages/TeX-Style Library/`

Có thể hợp nhất bằng `git subtree` hoặc đồng bộ hai thư mục trên vào nhánh mới của `TeX-Docs-v2`, sau đó chạy lại đồng bộ sang `TeX Editor` bằng `node scripts/sync-packages.mjs`.
