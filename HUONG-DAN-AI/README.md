# Hướng dẫn ngắn cho AI và người dùng

Mỗi gói một tệp, tự đủ: đọc một tệp là viết được mã, không phải đọc cả kho.

1. Chọn tệp theo loại bài ở bảng dưới.
2. Đưa tệp đó cho AI kèm câu: *"Đọc tệp hướng dẫn này rồi viết mã LaTeX cho bài sau, chỉ trả về mã: …"*
3. Biên dịch mã nhận được bằng `lualatex`.

| Tệp | Dùng cho | Cỡ |
| :-- | :-- | --: |
| [`fastfunc.md`](fastfunc.md) | Hàm số, giải tích, đường cong và phương trình vi phân thường | 17 KB |
| [`fastgeo.md`](fastgeo.md) | Hình học phẳng và không gian (điểm, đường, tròn, tam giác, đa giác, conic, biến hình, khối) | 37 KB |
| [`fastlinalg.md`](fastlinalg.md) | Đại số tuyến tính và quy hoạch tuyến tính chính xác | 16 KB |
| [`fastprob.md`](fastprob.md) | Phép đếm, xác suất, cây, phân phối rời rạc và biến ngẫu nhiên | 21 KB |
| [`faststat.md`](faststat.md) | Thống kê mô tả, dữ liệu ghép nhóm, hồi quy, bảng hai chiều và dãy số liệu | 17 KB |
| [`fastseq.md`](fastseq.md) | Cấp số, dãy số, tổng hữu hạn, quy nạp, số thập phân tuần hoàn và toán tài chính | 20 KB |
| [`fasttrig.md`](fasttrig.md) | Góc, phương trình và bất phương trình lượng giác, biến đổi, hàm sóng, giải tam giác | 20 KB |
| [`fastset.md`](fastset.md) | Tập hợp hữu hạn, tập con của R, quan hệ, biểu đồ Ven, mệnh đề logic và bìa Karnaugh | 21 KB |
| [`fastgraph.md`](fastgraph.md) | Đồ thị, đường đi ngắn nhất, cây khung và đồ thị lưới | 36 KB |
| [`fastsample.md`](fastsample.md) | Gói mẫu của TeX-Compute Library | 3 KB |

Các tệp do `TeX-Guide App/tools/ai_guide.py` sinh ra, đừng sửa tay. Mã mẫu trong tệp được chạy thử trên GitHub Actions.
