# ADR-023 — D-07: chính sách pdfLaTeX

> Phần nói về pdfLaTeX và XeLaTeX hết hiệu lực từ 30/12/2026: mọi gói style chỉ dùng LuaLaTeX, xem [chuẩn gói style](../../../../../../docs/standards/style.md).

- **Trạng thái:** ĐÃ DUYỆT
- **Nguồn duyệt:** chủ dự án trả lời "Theo đề xuất, làm" ngày 2026-11-27 cho câu hỏi chốt D-07.
- **Hình thức:** duyệt đúng đề xuất của plan-004.

## Quyết định
Với pdfTeX, gói dừng bằng **một** lỗi nêu engine cần dùng. Tài liệu **không dấu** có thể xin dùng nhánh dự phòng bằng tuỳ chọn gói `allowpdftex`. XeLaTeX và LuaLaTeX là engine xuất bản; tuỳ chọn này không ảnh hưởng đến chúng.
