# Plan 014 · Kiểm định Toàn diện & Nâng chuẩn `TeX-Compute Library`

> **Ngày:** 2026-12-26 · **Phạm vi:** 100% `TeX-Compute Library` (`core` + 9 gói toán + `SampleCompute`, **230 lệnh người dùng**, **43 lệnh vẽ**).  
> **Nguyên tắc:** Tách hoàn toàn khỏi `TeX-Style Library` (`tsbook`), biên dịch trên lớp chuẩn `article` bằng `pdflatex` trên GitHub Actions. Không chọn kịch bản dễ để pass.

## Giai đoạn A · Audit nguyên trạng
Mục tiêu: giữ nguyên mã nguồn thư viện, đo trung thực rồi in ra PDF để duyệt bằng mắt.

| Thẻ | Nội dung | Trạng thái |
| :--- | :--- | :--- |
| C-A1 | Hạ tầng `docs/compute-audit/`, `scripts/audit-compute.py`, `.github/workflows/tc-audit.yml` | xong |
| C-A2, C-A3 | 11 tài liệu kiểm định 230 lệnh + biên bản `review-014` | xong |
| C-A4 | **Atlas lệnh vẽ**: 43 lệnh × ít nhất 4 kịch bản, có hình chuẩn đối chiếu, PDF để duyệt | xong, chờ người dùng duyệt PDF |

### 3 Theme thống nhất (phủ các semantic roles hợp lệ của `tccore-theme.dtx`)
- **`audit-academic`** — Sách giáo khoa / in ấn học thuật (nền `#FFFFFF`, chính `#0F4C81`, phụ `#B83227`, nhấn `#1B7A4E`).
- **`audit-blueprint`** — Kỹ thuật / bản vẽ hiện đại (nền `#F4F7FA`, chính `#1D4ED8`, phụ `#C2410C`, nhấn `#6D28D9`).
- **`audit-chalkboard`** — Bảng tối / trình chiếu (nền `#18222D`, chữ `#F1F5F9`, chính `#FBBF24`, phụ `#38BDF8`, nhấn `#FB7185`).

### 3 cổng của bộ kiểm 230 lệnh (C-A1 đến C-A3)
1. **Độ phủ:** kiểm tự động 230/230 lệnh người dùng.
2. **Anti-stub:** mỗi lệnh vẽ chạy 3 kịch bản trên 3 theme, nét hình học phải đổi theo dữ liệu.
3. **In ra PDF và đối chiếu log:** mọi `AUDIT-CHECK` được in và chấm `PASS`/`EMPTY`/`MISMATCH`.

## Atlas lệnh vẽ (C-A4)
Cổng anti-stub chỉ biết hình có **đổi** theo dữ liệu, không biết hình có **đúng**. Atlas bù chỗ đó.

- **Đầu ra:** một tệp `atlas-lenh-ve.pdf`. Trang đầu là bảng tổng quan, mỗi trang sau có 2 kịch bản.
- **Mỗi kịch bản gồm:** hình thư viện vẽ, hình chuẩn vẽ độc lập từ định nghĩa toán, mã lệnh, lý do máy chấm và ô "Bạn duyệt".
- **Nguồn đặc tả:** `docs/draw-atlas/scenarios.py`. Cùng một đặc tả vừa sinh hình chuẩn vừa chấm trace, không đọc mã TeX của thư viện.
- **Lấy PDF:** nhánh `ci-report`, thư mục `previews/<nhánh>/`, hoặc artifact `atlas-lenh-ve` của workflow `tc-audit.yml`. CI in lại mỗi khi `src/` hoặc `drivers/` đổi.

### Tiêu chí chấm
| Nhóm hình | Phải đúng |
| :--- | :--- |
| Đồ thị, đường cong, ODE, sóng | điểm mẫu trên nét đúng công thức (sai số 1,5% khung), nghiệm, cực trị, tiệm cận, trục |
| Hình học, miền LP | tọa độ đỉnh, tâm, bán kính, cạnh, nhãn, điểm max/min |
| Đồ thị rời rạc, cây | đủ và không thừa cạnh, trọng số, cạnh được tô nổi |
| Cột, histogram, dãy số | số cột, tỉ lệ chiều cao, bề rộng lớp, mật độ |
| Venn, Karnaugh, tập hợp | số ở từng vùng, phần tử, số ô mang 1, đầu mút |

### Kết quả từng kịch bản
`ĐẠT TOÁN` · `THIẾU TRỤC` (nội dung đúng, trục không hiện) · `SAI` · `HÌNH CỨNG` (mọi kịch bản cùng một hình) · `TRỐNG` · `LỖI TEX`.

- Trục được đếm ở nơi thật sự vẽ, không tin dòng trace `axes`.
- Bộ chấm có unit test riêng: đưa hình sai, hình cứng, hình trống, trục giả vào thì phải bị bắt.
- **Giới hạn:** máy không chấm thẩm mỹ (chữ đè nét, chữ chìm nền tối, tràn khung) và chưa chấm vị trí ô Karnaugh, vị trí số trong vùng Venn, đầu mút mở/đóng, chiều mũi tên. Những mục này duyệt bằng mắt trên PDF.
- CI ở giai đoạn A chỉ đỏ khi bộ kiểm hỏng. Số liệu hình sai nằm trong báo cáo, không bị che.

### Kết quả nền
Commit `3f60dee`, 175 kịch bản: **24 ĐẠT TOÁN · 31 THIẾU TRỤC · 2 SAI · 113 HÌNH CỨNG · 4 TRỐNG · 1 LỖI TEX**.

| Gói | Kịch bản | Kết quả |
| :--- | :---: | :--- |
| `fastprob` | 32 | 24 đạt toán, 8 thiếu trục |
| `fastlinalg` | 15 | 15 thiếu trục, nội dung đúng |
| `fastsample` | 4 | 4 thiếu trục, nội dung đúng |
| `fasttrig` | 12 | 4 thiếu trục (Angle), 2 sai và 2 trống (Wave), 4 hình cứng (Triangle) |
| `fastfunc` | 16 | 14 hình cứng, 1 trống, 1 lỗi TeX |
| `fastgeo` | 32 | 31 hình cứng, 1 trống (đường thẳng cho bằng `eq=`) |
| `fastgraph`, `fastseq`, `fastset`, `faststat` | 64 | 64 hình cứng |

Lỗi thẩm mỹ thấy khi xem PDF, máy không chấm: chữ A/B/C chìm trong ô đen (GRAPH-02), nhãn đỉnh tối trên nền tối (LP-02-C), dòng chú thích sát mép dưới (PROB-03-C), xác suất đè lên nhánh (PROB-06), cột quá dẹt (PROB-08), cung 420° thành vòng kín (TRIG-01-B), chữ `6` rò ra trang (TRIG-01-A).

## Giai đoạn B · Sửa triệt để (chờ người dùng duyệt)
Mỗi thẻ chỉ xong khi mọi kịch bản Atlas của các lệnh trong thẻ là `ĐẠT TOÁN` **và** người dùng duyệt trang PDF tương ứng.

| Thẻ | Nội dung | Kịch bản phải đạt | Trạng thái |
| :--- | :--- | :--- | :--- |
| C-B1 | Lõi `tccore`: `\tc_draw_axes:n`, màu chữ trên nền tối, lề khung | LP, PROB, SAMPLE, TRIG-01 | xong, 55/55 đạt toán, đã duyệt |
| C-B2 | Vẽ thật và bổ sung solver `FuncCompute`, `TrigCompute` | CALC-01 đến 04, TRIG-02, TRIG-03 | xong, 24/24 đạt toán, đã duyệt |
| C-B3 | Vẽ thật và bổ sung solver `GeoCompute`, `GraphCompute` | GEO-01 đến 08, GRAPH-01 đến 04 | xong, 48/48 đạt toán, đã duyệt |
| C-B4 | Vẽ thật và bổ sung solver `SeqCompute`, `SetCompute`, `StatCompute` | SEQ, SET, STAT | xong, 48/48 đạt toán, đã duyệt |
| C-B5 | Bật `--strict` cho Atlas trong CI, nghiệm thu cùng `tc-library.yml` | 175/175 | xong, CI xanh toàn bộ |

### Kết quả C-B1
Atlas: **55 ĐẠT TOÁN · 0 THIẾU TRỤC · 2 SAI · 113 HÌNH CỨNG · 4 TRỐNG · 1 LỖI TEX**.
- Đã sửa: trục và vạch số, chữ trên nền tối, nền phủ hết nhãn, nhãn xác suất trên nhánh cây, tỉ lệ biểu đồ cột.
- Bộ đếm trục của Atlas ở kết quả nền gắn sai tên hàm nên luôn báo thiếu trục. Đã sửa; CI đỏ nếu không gắn được. Kết luận "thiếu trục" ở kết quả nền vẫn đúng nhờ ảnh PNG.
- Để lại cho C-B2: chữ `6` rò ra ở TRIG-01-A, cung 420° ở TRIG-01-B. Để lại cho C-B3: chữ chìm trong ô đen ở GRAPH-02.

### Kết quả C-B2

- Mọi kịch bản CALC-01 đến 04, TRIG-02, TRIG-03 đạt toán; cả Atlas tăng từ 55 lên 79 đạt, không còn `SAI` và `LỖI TEX`.
- `FuncCompute`: bộ giải tìm nghiệm, cực trị, điểm thủng, tiệm cận; tính giới hạn dạng `0/0`, Taylor tới bậc 8; đọc mọi conic và đường tham số. Hình vẽ từ kết quả giải, khung tự chọn.
- `TrigCompute`: sóng nhận `pi` và phân số; tam giác vẽ đúng cạnh, có số đo; hết chữ lạ ở TRIG-01-A, góc quá một vòng vẽ cung xoắn.
- `LinAlgCompute`: miền không bị chặn (LP-02-D) được tô đúng phần trong khung.
- Oracle Python của `Function`, `Calculus`, `Curve` viết lại theo cách tính khác bộ giải (phân thức chính xác, tích phân Cauchy, bất biến conic).

### Kết quả C-B3

- GEO-01 đến 08 và GRAPH-01 đến 04 đạt toán; cả Atlas tăng từ 79 lên 127 đạt. 48 hình cứng còn lại thuộc SEQ, SET, STAT (C-B4).
- `GeoCompute`: đường thẳng theo phương trình, đường tròn qua các điểm, các góc và tâm của tam giác, tính lồi của đa giác, tiêu điểm và chu vi elip. Chữ của điểm né trục và số trên trục.
- `GraphCompute`: luồng cực đại, cặp ghép, chu trình Hamilton, tô màu. Đỉnh xếp ít cạnh cắt nhau; chữ ở GRAPH-02 hết chìm.
- Lõi: thêm vai trò `vector`, `graph.arc`.
- Chưa có: `Point` với `refs` và `barycentric`; `Conic` ngoài elip; `Transform` ngoài tịnh tiến; `Solid` ngoài mặt cầu; `Tree` với `prufer` và `op`.

### Kết quả C-B4

- SEQ-01 đến 04, SET-01 đến 04, STAT-01 đến 04 đạt toán; cả Atlas đạt 175/175, không còn hình cứng.
- `SeqCompute`: `terms`, dãy truy hồi `init`, giới hạn tính thật, tổng vô hạn. `StatCompute`: `weights`, `counts`, bảng phân phối rời rạc, `query-prob`. `SetCompute`: sơ đồ theo quan hệ thật, nhóm Karnaugh.
- Test vẽ thêm 22 ca ngoài Atlas; nhờ đó thấy `RealSet` dùng một hàm expl3 đã bị loại bỏ, đã thay.
- Chưa có: `Finite` với hơn hai tập; `RealSet` với hợp nhiều khoảng; phân phối ngoài nhị thức và bảng rời rạc. Khóa `op` của `Formula`, `Dataset`, `RealSet` chưa có tác dụng.

### Kết quả C-B5

- Commit `8ac5f91`: Atlas chạy `--strict` đạt 175/175; `tc-audit.yml` và `tc-library.yml` xanh toàn bộ (51 job đạt, `bless` bỏ qua vì không yêu cầu).
- Từ nay job `atlas` đỏ khi có hình không `ĐẠT TOÁN`, thiếu kịch bản hoặc lỗi nạp TeX.
- Job `tools` hết đỏ: `test_ci.py` tìm `.github` sai thư mục từ khi tách repo.

### Cách chạy CI
- Đang sửa: chỉ chờ Atlas và gói liên quan, dùng thẻ `[only <Gói>]` trong thông điệp commit.
- Chốt thẻ có sửa lõi, và C-B5: chạy đầy đủ một lần.

Không được sửa đặc tả trong `scenarios.py` để cho hình sai thành đạt. Nếu đặc tả sai thì sửa ở commit riêng và nêu lý do toán học.
