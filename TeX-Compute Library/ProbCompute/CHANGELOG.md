# Changelog — fastprob

## Chưa phát hành

### Chuẩn lệnh mới (design-001)
- `SampleSpace` là đối tượng mới: không gian mẫu dạng bảng ô, vẽ cặp số, tổng, chấm hoặc kí hiệu.
- Nhập theo dạng `tên: số`: `branches = {A: 1/3, B: 2/3}`, `children = {A/T: 1/2}`, `probabilities = {0: 1/4}`.
- Đổi tên khóa: `parts` thành `sizes`, `draw` thành `draws`, `sets` thành `counts`, `event-probs`, `dist` và `probs` thành `probabilities`, `mutually-exclusive` thành `exclusive`, `pop` và `success` thành `population` và `successes`, `order` thành `descending`. `Tree` bỏ `ask`: có `event` thì tính xác suất toàn phần, có `hypothesis` và `evidence` thì tính Bayes.
- `event`, `query`, `given` dùng chung một ngôn ngữ điều kiện: `and`, `or`, `not`, dấu so sánh và phép tính.
- `Tree` nhiều tầng, cây đảo (`reverse-of`), hướng và kiểu nhánh, bảng các nhánh. `Table` vẽ được thành bảng hoặc cây.
- `Newton` có khai triển, số hạng tổng quát, lời giải và tam giác Pascal.
- `Distribution` thêm Bernoulli, phân phối đều, `query`, độ lệch chuẩn; hàm phân phối vẽ bậc thang.
- `RV` dựng từ biến khác (`of`, `linear`, `copies`, `summands`) hoặc từ hàm phân phối (`cumulative`); có chặn Markov và Chebyshev.
- `IncExc` nhận tới 6 tập (vẽ 2 hoặc 3 tập); `Events` nhận 1 đến 3 biến cố và mọi hệ dữ kiện đủ xác định.

### Sửa đổi (review-018 đợt 3)
- `Distribution`: `support` nay cách nhau bằng dấu phẩy.
- `IncExc`, `Events`: hình ba tập rộng hơn, phân số không chạm đường tròn, tên tập nằm ngoài đường tròn.
- `Newton`: số của hệ số âm nằm phía trên trục, không đè lên cột.
- `Tree`: khung ôm sát cây.

### Đối tượng
- `Count`: `\ProbDefineCount`, `\ProbSolveCount`.
- `Newton`: `\ProbDefineNewton`, `\ProbSolveNewton`, `\ProbDrawNewton`.
- `Classical`: `\ProbDefineClassical`, `\ProbSolveClassical`, `\ProbDrawClassical`.
- `Urn`: `\ProbDefineUrn`, `\ProbSolveUrn`, `\ProbDrawUrn`.
- `SampleSpace`: `\ProbDefineSampleSpace`, `\ProbSolveSampleSpace`, `\ProbDrawSampleSpace`.
- `IncExc`: `\ProbDefineIncExc`, `\ProbSolveIncExc`, `\ProbDrawIncExc`.
- `Events`: `\ProbDefineEvents`, `\ProbSolveEvents`, `\ProbDrawEvents`.
- `Tree`: `\ProbDefineTree`, `\ProbSolveTree`, `\ProbDrawTree`.
- `Table`: `\ProbDefineTable`, `\ProbSolveTable`, `\ProbDrawTable`.
- `Distribution`: `\ProbDefineDistribution`, `\ProbSolveDistribution`, `\ProbDrawDistribution`.
- `RV`: `\ProbDefineRV`, `\ProbSolveRV`, `\ProbDrawRV`.

### Cổng (sha `c39171e1`)
| Cổng | Kết quả |
| :--- | :--- |
| G1 | oracle 10/10 `--self-test` + `oracle.py` đạt; `legacy.py` 800 ca (8/10 đối tượng) đang chạy CI |
| G2 | nạp ≤ 0,5s |
| G3 | không chậm hơn gói cũ |
| G4 | có mốc `bench/solve.tex` |
| G5–G7 | đạt (`l3build doc`/`ctan`, `cài sạch`, `images.py` 8/8 trang, **0 cảnh báo `[G6]`**, 6/6 engine xanh) |

### Lệnh cũ bỏ hoặc hoãn
| Lệnh cũ | Kết luận | Lý do |
| :--- | :--- | :--- |
| Các lệnh giải từng bước / in bảng / đề thi | bỏ | trình bày và sư phạm (plan-010 §6.3) |
| Các lệnh tiện ích workspace/theme | lõi | dùng lệnh chung của `tccore` |
