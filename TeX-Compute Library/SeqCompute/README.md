# fastseq (SeqCompute)

Cấp số, dãy số, tổng hữu hạn, quy nạp, số thập phân tuần hoàn và toán tài chính. Kết quả giữ phân số; chỉ thành số thập phân khi đề bài hoặc phép tính cần.

## Đối tượng
- `Progression`: cấp số cộng, cấp số nhân; tìm từ hai điều kiện, chèn số, nhận dạng, tham số. Có hình.
- `Formula`: dãy cho bằng công thức, hệ thức truy hồi, dãy khác hoặc vài số hạng; giới hạn, tính tăng giảm, công thức tổng quát. Có hình.
- `Sum`: tổng hữu hạn, công thức của tổng, chỉ số đạt ngưỡng.
- `Induction`: kiểm bước cơ sở và bước chuyển của mệnh đề quy nạp.
- `Decimal`: số thập phân tuần hoàn ra phân số.
- `Finance`: lãi đơn, lãi kép, gửi góp, rút dần, vay trả góp. Có hình.
- `Plans`: so sánh các phương án tài chính. Có hình.

```latex
\usepackage[draw]{fastseq}
\SeqSolveProgression{ id = u, kind = ap, given = {u_3 = 7, u_7 = 15}, n = 10 }
\SeqPrint{ from = u.steps }
\SeqDrawProgression{ id = u, show = connect }
```

## Tài liệu
- Chạy `l3build doc` trong `SeqCompute/` để dựng tài liệu đầy đủ.
