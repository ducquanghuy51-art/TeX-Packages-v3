# fasttrig (TrigCompute)

Góc lượng giác, phương trình và bất phương trình lượng giác, biến đổi biểu thức, hàm lượng giác và giải tam giác.

## Đối tượng
- `Angle`: đổi độ và radian, giá trị lượng giác, tìm góc từ một giá trị. Có hình.
- `Equation`: phương trình lượng giác, nghiệm tổng quát và nghiệm trên một khoảng.
- `Inequality`: bất phương trình lượng giác.
- `RootSet`: gộp họ nghiệm, loại điều kiện, tính tổng. Có hình.
- `Condition`: tìm tham số để phương trình có nghiệm hoặc có đúng số nghiệm cho trước.
- `Transform`: biến đổi biểu thức, kiểm đẳng thức.
- `Wave`: chu kỳ, tập giá trị, đồ thị, bảng dấu; dao động, vòng quay, đo chiều cao. Có hình.
- `Triangle`: giải tam giác. Có hình.

```latex
\usepackage[draw]{fasttrig}
\TrigSolveEquation{ id = p, eq = {sin(x) = 0} }
\TrigSolveRootSet{ id = s, roots-of = {p}, domain = {[0, 4pi]} }
$\TrigPrint{ from = s.roots }$
\TrigDrawRootSet{ id = s }
```

## Tài liệu
- Chạy `l3build doc` trong `TrigCompute/` để dựng tài liệu đầy đủ.
