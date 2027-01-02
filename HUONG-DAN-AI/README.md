# Hướng dẫn ngắn cho AI và người dùng

Mỗi gói tính toán, mỗi kiểu sách một tệp, tự đủ: đọc một tệp là viết được mã, không phải đọc cả kho.

1. Chọn tệp: giải bài, vẽ hình thì ở bảng thứ nhất; soạn sách, đề thi, sổ ghi chép thì ở bảng thứ hai. Cần cả hai thì đưa hai tệp.
2. Đưa tệp đó cho AI kèm câu: *"Đọc tệp hướng dẫn này rồi viết mã LaTeX cho bài sau, chỉ trả về mã: …"*
3. Biên dịch mã nhận được bằng `lualatex`.

## Giải bài và vẽ hình

| Tệp | Dùng cho | Cỡ |
| :-- | :-- | --: |
| [`fastfunc.md`](fastfunc.md) | Hàm số, giải tích, đường cong và phương trình vi phân thường | 24 KB |
| [`fastgeo.md`](fastgeo.md) | Hình học phẳng và không gian (điểm, đường, tròn, tam giác, đa giác, conic, biến hình, khối) | 37 KB |
| [`fastlinalg.md`](fastlinalg.md) | Đại số tuyến tính và quy hoạch tuyến tính chính xác | 17 KB |
| [`fastprob.md`](fastprob.md) | Phép đếm, xác suất, cây, phân phối rời rạc và biến ngẫu nhiên | 21 KB |
| [`faststat.md`](faststat.md) | Thống kê mô tả, dữ liệu ghép nhóm, hồi quy, bảng hai chiều và dãy số liệu | 18 KB |
| [`fastseq.md`](fastseq.md) | Cấp số, dãy số, tổng hữu hạn, quy nạp, số thập phân tuần hoàn và toán tài chính | 21 KB |
| [`fasttrig.md`](fasttrig.md) | Góc, phương trình và bất phương trình lượng giác, biến đổi, hàm sóng, giải tam giác | 21 KB |
| [`fastset.md`](fastset.md) | Tập hợp hữu hạn, tập con của R, quan hệ, biểu đồ Ven, mệnh đề logic và bìa Karnaugh | 22 KB |
| [`fastgraph.md`](fastgraph.md) | Đồ thị, đường đi ngắn nhất, cây khung và đồ thị lưới | 36 KB |
| [`fastsample.md`](fastsample.md) | Gói mẫu của TeX-Compute Library | 3 KB |

## Soạn sách và đề thi

| Tệp | Kiểu sách | Cỡ |
| :-- | :-- | --: |
| [`exam-04-thpt.md`](exam-04-thpt.md) | Sách luyện thi THPT | 29 KB |
| [`exam-05-olympiad.md`](exam-05-olympiad.md) | Tuyển tập đề thi Olympic | 23 KB |
| [`notebook-07-cornell.md`](notebook-07-cornell.md) | Sổ ghi chép Cornell | 30 KB |
| [`school-02-pearson-pure.md`](school-02-pearson-pure.md) | Giáo khoa A Level kiểu Pearson Core Pure | 23 KB |
| [`school-10-alevel-pure.md`](school-10-alevel-pure.md) | Giáo khoa A Level Pure Mathematics 1 | 22 KB |
| [`school-11-ib-physics.md`](school-11-ib-physics.md) | Giáo khoa Vật lý IB Diploma | 35 KB |
| [`school-12-igcse-math.md`](school-12-igcse-math.md) | Giáo khoa Toán Cambridge IGCSE | 24 KB |
| [`school-13-secondary-math.md`](school-13-secondary-math.md) | Giáo khoa Toán Cambridge Secondary | 28 KB |
| [`school-14-igcse-topics.md`](school-14-igcse-topics.md) | Giáo khoa Toán IGCSE theo chủ đề | 31 KB |
| [`solution-03-thpt.md`](solution-03-thpt.md) | Sách lời giải đề thi THPT | 25 KB |
| [`topic-06-olympiad.md`](topic-06-olympiad.md) | Chuyên đề Olympic | 26 KB |
| [`university-01-stewart.md`](university-01-stewart.md) | Giáo trình STEM kiểu Stewart, tiếng Việt | 30 KB |
| [`university-08-physics.md`](university-08-physics.md) | Giáo trình Vật lý đại học | 21 KB |
| [`university-09-calculus.md`](university-09-calculus.md) | Giáo trình Giải tích | 28 KB |

Các tệp do `TeX-Guide App/tools/ai_guide.py` sinh ra, đừng sửa tay. Mã mẫu trong tệp được chạy thử trên GitHub Actions.
