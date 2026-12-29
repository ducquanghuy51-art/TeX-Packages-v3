# fastset (SetCompute)

Tập hợp hữu hạn, tập con của R, quan hệ, biểu đồ Ven, mệnh đề logic và bìa Karnaugh.

## Đối tượng
- `Finite`: tập hữu hạn, phép toán, tập con. Có hình.
- `Relation`: so sánh hai tập; tính chất của quan hệ trên một tập. Có hình.
- `RealSet`: khoảng, hợp, giao, nghiệm của bất phương trình. Có hình.
- `Condition`: tìm tham số để các tập có quan hệ cho trước.
- `Venn`: đếm bằng biểu đồ Ven. Có hình.
- `Hierarchy`: sơ đồ N, Z, Q, R. Có hình.
- `Logic`: mệnh đề, suy luận, lượng từ, điều kiện cần và đủ. Có bảng chân trị.
- `Karnaugh`: rút gọn hàm Boole 2 đến 4 biến. Có hình.

```latex
\usepackage[draw]{fastset}
\SetSolveRealSet{ id = A, expr = {[0, 3]} }
\SetSolveRealSet{ id = C, op = inter, sets = {A, (1, 5]} }
\SetPrint{ from = C.normalized }
\SetDrawRealSet{ id = A, with = C }
```

## Tài liệu
- Chạy `l3build doc` trong `SetCompute/` để dựng tài liệu đầy đủ.
