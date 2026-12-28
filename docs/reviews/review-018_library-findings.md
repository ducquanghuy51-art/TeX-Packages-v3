# Review 018: lỗi thư viện gặp khi dựng TeX Guide

> **Ngày mở:** 2026-12-28 · **Trạng thái:** đã sửa hết các lỗi trong bảng, qua ba đợt.
> **Phạm vi:** những gì lộ ra khi viết ví dụ và chạy thật cho app (plan-018). Đây không phải một đợt kiểm định đủ.

Cách dùng: gặp lỗi thì thêm một dòng vào bảng, không sửa thư viện trong lúc làm app. Khi thảo luận xong, ghi quyết định vào cột cuối.

Mức: **A** cho kết quả sai · **B** nhận đầu vào hoặc hứa kết quả mà không làm · **C** in hay vẽ xấu · **D** tài liệu.

Cách biết: **chạy** là đã thấy ở kết quả biên dịch trên CI; **mã** là đọc mã nguồn, chưa chạy thử riêng.

## 1. TeX-Compute

| Mã | Mức | Gói, đối tượng | Hiện tượng | Cách biết | Hướng sửa gợi ý | Quyết định |
| :--- | :---: | :--- | :--- | :--- | :--- | :--- |
| C-01 | A | fastfunc Function | `differentiability` luôn là `smooth`, kể cả với \|x\| (`fastfunc-function.dtx:515`) | mã | Tính thật, hoặc bỏ trường | Đã sửa đợt 1: bỏ trường |
| C-02 | B | fastgeo Transform | `matrix` luôn là `1,0,0,1` (`fastgeo-transform.dtx:59`); `center` nhận nhưng không dùng. Đối tượng mới chỉ làm phép tịnh tiến | mã, chạy | Làm thêm quay, đối xứng, vị tự; hoặc ghi rõ chỉ tịnh tiến và bỏ hai mục này | Đã sửa đợt 2: thêm `kind` (tịnh tiến, quay, đối xứng, vị tự), `center` và `matrix` tính thật |
| C-03 | B | fastfunc Function | `inverse`, `param-condition` luôn trống (`fastfunc-function.dtx:509`, `:520`) | mã, chạy | Tính, hoặc bỏ trường | Đã sửa đợt 2: bỏ hai trường |
| C-04 | B | fastfunc Calculus | `inflections` luôn trống (`fastfunc-calculus.dtx:296`) | mã, chạy | Tính điểm uốn: dùng nhiều ở phổ thông, nên làm | Đã sửa đợt 2: thêm `op=concavity`, tính điểm uốn thật |
| C-05 | B | fastfunc Curve | `intersections` luôn trống, `line-relation` luôn `none` (`fastfunc-curve.dtx:69`, `:70`) | mã | Tính, hoặc bỏ trường | Đã sửa đợt 2: bỏ hai trường |
| C-06 | B | fastgeo Point | `barycentric` luôn trống (`fastgeo-point.dtx:50`); `refs` nhận nhưng không dùng | mã, chạy | Hai mục này đi cùng nhau: làm cả hai hoặc bỏ cả hai | Đã sửa đợt 2: bỏ cả hai |
| C-07 | B | fastfunc ODE | `status` luôn là `ok` (`fastfunc-ode.dtx:164`) | mã, chạy | Có thể chấp nhận nếu lỗi đã báo bằng thông báo; cần xem lại nghĩa của trường | Đã sửa đợt 2: giữ trường, ghi rõ nghĩa trong tài liệu |
| C-08 | B | 11 đối tượng | `op` nhận nhưng không dùng: Dataset, Formula, Angle, Equation, Transform (lượng giác), RealSet, Logic, Graph, Path, Tree và Lattice (đồ thị) | mã | Bỏ khóa khỏi `package.toml`, hoặc cho nó chọn phần cần tính | Đã sửa đợt 2: bỏ khóa ở cả 11 đối tượng |
| C-09 | B | fasttrig Equation | `range-spec` và `param` không có tác dụng: luôn giải trên [0; 2π) | mã | Nên làm `range-spec`: đề thi hay cho khoảng nghiệm | Đã sửa đợt 2: làm `range-spec`; bỏ `param` |
| C-10 | B | fasttrig Triangle | `angles` không có tác dụng: chỉ giải được khi biết ba cạnh | mã | Làm các trường hợp g-c-g, c-g-c; hoặc bỏ khóa | Đã sửa đợt 2: giải cạnh–góc–cạnh và một cạnh hai góc |
| C-11 | B | fastgraph Tree, Lattice | `prufer` (Tree), `n` (Lattice) không có tác dụng | mã | Bỏ khóa, hoặc làm | Đã sửa đợt 2: bỏ hai khóa |
| C-12 | B | fasttrig Transform | Chỉ tra bảng đồng nhất thức có sẵn; biểu thức khác trả lại nguyên vẹn, `is-valid=false` | mã | Ghi rõ giới hạn trong tài liệu | Đã sửa đợt 2: ghi rõ giới hạn trong tài liệu |
| C-13 | C | fasttrig Angle | Giá trị căn là chữ `sqrt(3)/2`, in bằng `\TrigPrint` ra *sqrt(3)/2* thay vì √3/2 | chạy | Cho lệnh in chung nhận dạng căn (lõi đã có `tccore-surd`) | Đã sửa đợt 3: lệnh `Print` in căn thật; có `decimals` thì in số thập phân |
| C-14 | C | fastlinalg Reaction | `coefficients` in dính nhau: `2162285`; không có lệnh in cả phương trình | chạy | Thêm dấu ngăn; thêm trường phương trình đã cân bằng | Đã sửa đợt 3: cách nhau bằng dấu phẩy; thêm trường `equation` |
| C-15 | C | fastprob Distribution | `support` lưu dạng `{0}{1}{2}…`, in ra sẽ dính nhau như C-14 | mã | Sửa cùng C-14 | Đã sửa đợt 3: cách nhau bằng dấu phẩy |
| C-16 | C | fastprob IncExc, Events | Venn ba tập: chữ C đè lên đường tròn. `fastset` Venn đặt đúng chỗ | chạy | Dùng chung cách đặt nhãn của `fastset` | Đã sửa đợt 3: dùng chung một hình ba tập, tên tập nằm ngoài đường tròn |
| C-17 | C | fastprob Events | Venn ba tập: phân số như 3/20 chạm đường tròn vì vùng quá hẹp | chạy | Thu nhỏ chữ hoặc nới hình khi nhãn dài | Đã sửa đợt 3: nới hình ba tập |
| C-18 | C | fastprob Newton | Số hệ số nằm đè lên cột âm | chạy | Đưa nhãn lên phía trên trục ở cột âm, như `fastseq` Progression | Đã sửa đợt 3: số của cột âm nằm trên trục |
| C-19 | C | mọi hình có số lẻ | Chữ in dấu phẩy (2,236) nhưng hình in dấu chấm (2.236) trong cùng một ví dụ | chạy | Cho hình theo khóa `locale` như lệnh in | Đã sửa đợt 3: số trong hình theo `locale` |
| C-20 | C | fastfunc, fastgeo | Đồ thị đi qua số trên trục hoặc nhãn điểm nằm sát số trên trục, ví dụ Circle qua (0; 2) | chạy | Dời số trên trục khi có điểm hay đường đi qua | Đã sửa đợt 3: số trên trục tự tránh đường và nhãn |
| C-21 | C | fastlinalg Objective | Không khai `window` thì khung luôn là từ −5 đến 5 (`fastlinalg-draw-objective.dtx:151`). Miền có đỉnh (2; 6) vẽ tràn ra ngoài lưới | chạy, mã | Lấy khung theo các đỉnh của miền | Đã sửa đợt 3: khung lấy theo các đỉnh |
| C-22 | C | mọi hình, thấy ở fastprob Tree | Hình có nền trắng riêng, nên trong hộp có màu nó thành một ô trắng; hình cây còn thừa nhiều chỗ trống trên và dưới | chạy | Để nền trong suốt khi theme không yêu cầu; khung cây ôm sát các nút | Đã sửa đợt 3: nền trong suốt khi màu nền là trắng; khung cây ôm sát. Nhãn trên nhánh cây và cạnh đồ thị vẫn có nền riêng để che nét |
| C-23 | B | fastfunc ODE | `lower-bound` nhận nhưng không dùng: x luôn bắt đầu từ hoành độ của `init-point` (`fastfunc-ode.dtx`) | mã | Bỏ khóa, hoặc báo lỗi khi hai giá trị khác nhau | Đã sửa đợt 3: báo `bad-input` khi hai giá trị khác nhau |

## 2. TeX-Style

Gặp khi dựng 27 lệnh `Book*` và demo đề thi ở cả 14 kiểu sách.

| Mã | Mức | Gói | Hiện tượng | Cách biết | Hướng sửa gợi ý | Quyết định |
| :--- | :---: | :--- | :--- | :--- | :--- | :--- |
| S-01 | A | school-12-igcse-math | `BookObjectives` và `BookNote` đặt ở lề và đợi đoạn văn kế tiếp. Nếu sang trang mà chưa có đoạn văn nào thì khung trôi sang chỗ khác: trong lần thử, khung mục tiêu hiện sau 3 trang, cạnh một định nghĩa không liên quan | chạy | `igc-sidenotes.sty:92`–`:103`: trước khi sang trang, nếu còn khung đang đợi thì in ra ngay | Đã sửa đợt 1: khung đang đợi được đặt trước khi sang trang; bài thử `side-breaks` |
| S-02 | C | school-13-secondary-math | Trong khung bài tập, chữ của câu hỏi có điểm chạy sát mép phải khung, trong khi mép trái có khoảng đệm | chạy | Đối chiếu thiết kế gốc; nếu không cố ý thì thêm đệm phải | Đã sửa đợt 3: câu hỏi trong khung lấy lại đệm phải |
| S-03 | C | exam-04-thpt, notebook-07-cornell | Câu `type=short` khi bật in đáp án vẫn in thêm hàng ô trống để điền | chạy | Đã in đáp án thì bỏ hàng ô, hoặc điền đáp án vào ô | Đã sửa đợt 3: câu đã in đáp án thì bỏ hàng ô |
| S-04 | B | school-12-igcse-math | Không nạp `amsmath` và `amssymb`: `\mathbb`, `\dfrac` là lỗi biên dịch, và mọi lệnh khác của hai gói này cũng thiếu. Demo đề thi dựng được ở 13 kiểu kia, nên đổi sang kiểu này thì tài liệu hỏng | chạy, mã | Nạp hai gói đó, hoặc để lõi `tsbook` bảo đảm bộ lệnh toán chung cho mọi kiểu | Đã sửa đợt 1: nạp hai gói; sửa thêm `align`, `gather` bị đẩy khỏi trang do `\lineskiplimit` rất âm |
| S-05 | C | university-01-stewart | Câu hỏi có cả `level` và `marks` mà lời chỉ một dòng: nhãn ở lề của câu sau đè lên số điểm của câu trước | chạy | Giữ chiều cao tối thiểu của câu bằng nhãn ở lề | Đã sửa đợt 3: câu ngắn hơn nhãn thì chừa thêm chỗ |

## 3. Tài liệu

| Mã | Mức | Tệp | Hiện tượng | Hướng sửa gợi ý | Quyết định |
| :--- | :---: | :--- | :--- | :--- | :--- |
| D-01 | D | `TeX-Compute Library/README.md`, `AGENTS.md` | Trỏ tới `docs/design/design-001…` và `docs/plans/plan-010_rebuild.md`, không còn trong kho | Trỏ sang plan-014 và app TeX Guide, hoặc khôi phục hai tệp từ lịch sử git | Đã sửa đợt 3: trỏ sang plan-014, review-018 và app; luật làm việc ghi thẳng trong `AGENTS.md` |

## 4. Ghi chú

- C-02 đến C-11 được app dò tự động: khóa khai trong `package.toml` mà mã không đọc, trường chỉ được ghi một lần bằng một giá trị có sẵn. Sửa thư viện xong thì ghi chú trên app tự mất.
- Nên sửa trước: C-01, vì người dùng có thể in kết quả sai vào tài liệu.
