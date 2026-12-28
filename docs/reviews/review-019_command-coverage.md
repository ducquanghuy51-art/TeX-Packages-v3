# Review 019. Lệnh bị mất, lệnh chưa trình bày, mẫu sai

Ngày 28/12/2026, trên `main` ở `1f17ad5`. Báo cáo này chỉ nêu hiện trạng và đề xuất; chưa sửa gì trong các gói hay web.

Phụ lục để bạn đối chiếu từng lệnh:

- [A. Lệnh cũ](review-019/phu-luc-a_lenh-cu.md): 743 lệnh của chín gói cũ, mỗi lệnh một dòng, có cột trống *Bạn quyết*.
- [B. Gói tính toán](review-019/phu-luc-b_goi-tinh-toan.md): mọi lệnh, khóa, giá trị, trường hiện có, và web đã minh họa hay chưa.
- [C. Kiểu sách](review-019/phu-luc-c_kieu-sach.md): 27 lệnh chung và 453 lệnh riêng của 14 kiểu.

## 1. Trả lời thẳng

| Câu hỏi | Trả lời |
| :--- | :--- |
| Đã liệt kê hết lệnh của mỗi gói chưa? | **Chưa.** Web minh họa 105 trên 223 lệnh của các gói tính toán. Họ lệnh `Define…`, `Get`, `Clear`, `Scope`, `Show`, `Export` chưa có ví dụ nào. |
| Mẫu có `>=` sai, có phải bịa không? | **Sai thật, nhưng không bịa.** Mã gốc đúng là `>=`; phông chữ của web tự ghép hai ký tự thành `⩾`. Các hình và số đều do TeX chạy ra. Tuy vậy, soát 199 mẫu thì còn những mẫu sai hoặc gây hiểu sai, ở mục 4. |
| `fastgeo` thiếu rất nhiều lệnh? | **Đúng, và nặng hơn bạn nghĩ.** Không phải web in thiếu mà là gói đã mất: trong 155 lệnh cũ, chỉ 4 còn đủ, 26 còn một phần, 108 mất hẳn. |
| Các gói khác cũng vậy? | **Có, mức khác nhau.** `faststat` và `fastfunc` mất nhiều; `fastlinalg` và `fastprob` gần như nguyên vẹn. |
| Đã liệt kê lệnh riêng của từng kiểu sách chưa? | **Mới có bảng chữ, chưa có hình nào.** 453 lệnh riêng, trong đó 445 đã có trong tệp PDF mẫu của gói nhưng web không đưa lên. |
| Lệnh chung `Book*` đã in hết cách hiển thị chưa? | **Chưa.** 27 lệnh đều có mẫu, nhưng mẫu chỉ dùng 25 trên 64 khóa và 7 trên 29 giá trị. |

## 2. Mức nghiêm trọng

| Mã | Mức | Vấn đề |
| :--- | :---: | :--- |
| N-01 | S | Bản viết lại làm mất 324 trên 743 lệnh cũ, mà hồ sơ ghi là đã xử lý đủ |
| N-02 | S | Không vẽ được nhiều đối tượng trong một hình, nên `fastgeo` không dựng được một hình bài tập bình thường |
| N-03 | A | Tài liệu nói có những chức năng không tồn tại |
| N-04 | A | Lệnh `Export` không xuất gì: chỉ ghi nhật ký, giống `Show` |
| N-05 | A | Một số mẫu sai hoặc gây hiểu sai (mục 4) |
| N-06 | A | Web không cho biết cái gì chưa được minh họa, nên bạn không kiểm soát được |
| N-07 | B | Lệnh riêng của kiểu sách không có hình |
| N-08 | B | Lệnh chung `Book*` thiếu phần lớn khóa và giá trị |
| N-09 | B | Mã nguồn cũ nằm ở kho khác, README chỉ sai chỗ |

S: ảnh hưởng tới giá trị của cả dự án. A: người dùng bị dẫn sai. B: thiếu.

## 3. Các gói tính toán đã mất gì (N-01, N-02, N-04)

### 3.1. Số liệu

Nguồn so sánh là bản kê lệnh cũ của kế hoạch viết lại (`plan-010`, kho `TeX-Docs-v2`) và mã cũ ở tag `compute-ref-2026-12-22` của kho `TeX-Docs`.

| Gói | Lệnh cũ | Còn đủ | Một phần | Mất | Thay bằng lệnh chung | Bỏ có chủ ý |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| `fastgeo` | 155 | 4 | 26 | **108** | 13 | 4 |
| `faststat` | 195 | 24 | 20 | **131** | 16 | 4 |
| `fastfunc` | 97 | 13 | 16 | **42** | 22 | 4 |
| `fastgraph` | 54 | 10 | 9 | 13 | 13 | 9 |
| `fastset` | 51 | 10 | 5 | 11 | 13 | 12 |
| `fasttrig` | 53 | 7 | 10 | 9 | 13 | 14 |
| `fastseq` | 51 | 11 | 6 | 8 | 13 | 13 |
| `fastlinalg` | 38 | 14 | 0 | 1 | 13 | 10 |
| `fastprob` | 49 | 22 | 2 | 1 | 13 | 11 |
| Cộng | 743 | 115 | 94 | **324** | 129 | 81 |

Trong 324 lệnh mất, 64 là tiện ích lập trình (43 của `faststat`), 260 còn lại là phép toán, phép dựng, lệnh vẽ hoặc lệnh kiểm tra. *Bỏ có chủ ý* là lời giải từng bước, đề thi, in bảng, số phiên bản, đúng theo kế hoạch khi đó.

### 3.2. `fastgeo` cụ thể

Bản hiện nay có 8 đối tượng với 16 khóa, và cả 16 khóa đều đã có mẫu trên web. Trang `fastgeo` trông nghèo vì gói nghèo. Bản cũ:

- Lệnh `\GeoPoint` có hơn 60 khóa; nay chỉ còn `coords`.
- Lệnh `\GeoSolve` giải hơn 50 loại bài toán chọn bằng `type`; nay không có lệnh nào tương đương.
- Có hơn 25 tâm đặc biệt của tam giác; nay còn 4.

| Nhóm | Đã mất |
| :--- | :--- |
| Dựng cơ bản | trung điểm hai điểm, chia đoạn theo tỉ số, phân giác, trung trực, đường vuông góc, đường song song, chân đường cao, vectơ |
| Giao điểm | đường với đường, đường với đường tròn, hai đường tròn, đường với conic |
| Đường tròn | tiếp tuyến, tiếp tuyến chung, tiếp điểm, trục và tâm đẳng phương, cực và đối cực, đường tròn tiếp xúc |
| Conic | hyperbol, parabol, cung tròn, hình quạt, conic theo tiêu điểm hoặc phương trình |
| Không gian | mặt phẳng, khối đa diện, nón, trụ, đường trong không gian, thể tích tứ diện |
| Biến hình | biến cả hình thay vì một điểm; nghịch đảo, đối xứng trượt, đồng dạng xoắn |
| Kiểm tra | 14 lệnh `Assert…` và các lệnh `If…`: thẳng hàng, đồng quy, đồng viên, song song, vuông góc, tiếp xúc |
| Trang trí hình | dấu góc, góc vuông, đoạn bằng nhau, song song, độ dài, nhãn tự tránh, khung nhìn |
| Vẽ | đoạn, tia, vectơ, cung, quạt, mặt phẳng, khối, quỹ tích |
| Hình học nâng cao | Simson, Steiner, Miquel, Pascal, Pappus, Desargues, Monge, Gergonne, Nagel… |

**Mất nặng nhất là cách ghép hình (N-02).** Bản cũ đặt tên điểm `A`, `B`, `C` rồi dùng các tên đó để dựng tiếp và vẽ chung một hình. Bản mới mỗi lệnh `Draw` tự mở và đóng một hình riêng, và không khóa nào nhận tên của một điểm đã khai. Vì vậy hiện nay không vẽ được tam giác cùng đường tròn ngoại tiếp. Bản cũ còn xuất tọa độ sang TikZ để vẽ tiếp; `\GeoExport` hiện nay chỉ ghi vào nhật ký (N-04), và điều này đúng với cả mười gói.

### 3.3. Những thứ đáng tiếc nhất ở các gói khác

| Gói | Đã mất |
| :--- | :--- |
| `fastfunc` | hàm cho bởi nhiều công thức, hàm hợp, đường cong cực, spline; **bảng biến thiên, bảng xét dấu**; pháp tuyến, độ dài cung, thể tích khối tròn xoay, tổng Riemann, hàm ngược, giao hai đồ thị, điều kiện tham số |
| `faststat` | dữ liệu phân loại, chuỗi thời gian, tần số tích lũy; bách phân vị, thập phân vị, trung bình cắt; biểu đồ hình quạt, đường tích lũy, hàm phân phối bậc thang; tám cách nhập số liệu ghép nhóm |
| `fastset` | hợp và giao các khoảng, tập nghiệm bất phương trình, điều kiện tham số; mệnh đề có lượng từ; sơ đồ Hasse; so sánh nhiều trục số |
| `fasttrig` | bất phương trình, phương trình có tham số, gộp và loại nghiệm; mô hình dao động thực tế |
| `fastgraph` | Floyd–Warshall, dựng cây từ mã Prüfer, đồ thị từ điểm, lát gạch, dãy Farey, giải đấu |
| `fastseq` | biểu đồ mạng nhện, so sánh phương án vay, dòng tiền; đổi số thập phân tuần hoàn ra phân số |

### 3.4. Vì sao không ai biết

1. Kế hoạch viết lại buộc mỗi lệnh cũ phải có một dòng kết luận. Bảng đó có được lập (`GeoCompute/catalog.md`), và tiến độ ghi **"162/162 lệnh cũ"** là xong.
2. Nhưng bảng chỉ xếp tên lệnh vào một đối tượng, không kiểm đối tượng có làm được việc đó không. Ví dụ: `\GeoAngleBisector` xếp vào `Conic`; `\GeoAssertCollinear` ghi "lệnh chung của lõi" trong khi lõi không có lệnh nào như vậy.
3. Các thẻ làm đối tượng ghi thật là chỉ làm "elip", "hình cầu", "tịnh tiến", nhưng vẫn được đánh "xong".
4. Bước so kết quả với gói cũ không được làm cho `fastgeo`; tiến độ có ghi "chưa viết `legacy.py`".
5. Bảng kết luận bị xóa ngày 25/12. `CHANGELOG.md` đáng ra phải chép lại từng lệnh thì chỉ còn hai dòng chung chung, giống nhau ở tám trong chín gói.
6. Từ đó, mọi phép kiểm chỉ hỏi "những gì đang có, chạy đúng không", nên luôn xanh.

### 3.5. Phần lỗi của tôi

- Tôi báo "không còn việc nào dở dang" khi chỉ dựa vào CI xanh và danh sách lỗi tự lập, chưa so với gói cũ.
- `plan-014` đã ghi "`Conic` ngoài elip, `Solid` ngoài mặt cầu" là chưa có. Tôi không nêu rõ điều đó với bạn.
- Ở đợt 1 và 2, tôi đề nghị **bỏ** các trường luôn trống như `inverse`, `param-condition`, `intersections`, `line-relation`, `differentiability`, `barycentric`, và khóa `prufer`. Tôi mô tả chúng là khai thừa. Thực ra mỗi cái là dấu vết của một chức năng cũ (`\CalcGetInverse`, `\CalcGetCurveIntersections`, `\GraphFromPrufer`…). Bạn đã duyệt khi thiếu thông tin này.
- Tôi viết lại README của thư viện mà giữ nguyên dòng chỉ tới một tag không có trong kho.

## 4. Mẫu sai trên web (N-05)

Tôi xem cả 199 mẫu, đối chiếu mã, số và hình bằng mắt. Phần lớn đúng. Những mẫu sau có vấn đề:

| Mã | Mẫu | Sai ở đâu | Nguyên nhân |
| :--- | :--- | :--- | :--- |
| M-01 | mọi khung mã có `>=`, `<=` | Hiện thành `⩾`, `⩽`; người đọc gõ theo sẽ sai | Phông JetBrains Mono ghép chữ. `app.css` dòng 10 có tắt, nhưng các dòng `font:` phía sau bật lại. Đã thử tắt đúng chỗ trong trình duyệt: hiện đúng `>=` |
| M-02 | `Curve`, đường Lissajous | Mã ghi `eq={x^2 + y^2 = 1}` nhưng hình là đường hình số 8 | `eq` bị bắt buộc dù không dùng khi đã có `x-expr`, `y-expr`. Lỗi thiết kế khóa |
| M-03 | `Distribution`, cả bốn hình | Hàm phân phối vẽ bằng các đoạn xiên; với biến rời rạc phải là bậc thang | Lệnh vẽ sai toán. `RV` vẽ đúng |
| M-04 | `Calculus`, "Diện tích dưới đường cong" | Đáp số 45/4 là tích phân có dấu, không phải diện tích | Giá trị `op=area` đặt tên sai; thiếu phép tính diện tích thật |
| M-05 | `Region`, "Ngũ giác, có hai điểm thử" | Hình không có điểm thử nào | `points` chỉ dùng để tính, lệnh vẽ không đọc |
| M-06 | `Region`, "Dựng từng bước, step=2" | Chỉ thấy hai trục, không có miền | Bước 2 chỉ kẻ hai đường đầu, trùng hai trục. Chọn ví dụ tồi |
| M-07 | `Point`, `System`, `Transform`, `Equation` | Số in `2.5`, `(-1.32,2.79)`, `0.523599` trong khi chỗ khác in `2,5` | Lỗi C-19 tôi ghi "đã sửa" mới sửa được số trên trục, chưa sửa nhãn điểm và danh sách |
| M-08 | `Equation`, sin x = 1/2 | Nghiệm in 0.523599 thay vì π/6 | Bộ giải chỉ trả số thập phân |
| M-09 | `Sum` | Cùng một hình có cột ghi phân số, cột ghi số làm tròn (`63/32` rồi `1,98`), không có dấu ≈ | Lệnh vẽ đổi cách viết khi phân số dài |
| M-10 | trang lệnh riêng của Stewart | Bảng hiện nguyên chữ `$n$`, `$x$` | Web chưa dựng công thức trong bảng |

Không tìm thấy số nào do người gõ tay vào phần kết quả. Phần viết tay là tiêu đề, lời giới thiệu và ghi chú; M-05 và M-06 sai ở chính phần này. Tôi soát bằng mắt trên ảnh thu nhỏ, nhiều ảnh bị cắt phần dưới, nên có thể còn sót lỗi; đợt 1 phải soát lại từng mẫu ở cỡ đầy đủ.

## 5. Web chưa trình bày gì (N-06, N-07, N-08)

### 5.1. Gói tính toán, chỉ tính những gì gói đang có

| Gói | Lệnh | Khóa | Giá trị lựa chọn | Trường kết quả |
| :--- | :--- | :--- | :--- | :--- |
| `fastfunc` | 9 / 20 | 16 / 18 | 6 / 14 | 5 / 18 |
| `fastgeo` | 17 / 32 | 16 / 16 | 3 / 4 | 12 / 35 |
| `fastgraph` | 9 / 20 | 8 / 8 | không có | 8 / 22 |
| `fastlinalg` | 9 / 21 | 16 / 27 | 3 / 18 | 10 / 42 |
| `fastprob` | 19 / 36 | 39 / 56 | 7 / 18 | 19 / 82 |
| `fastsample` | 3 / 11 | 2 / 2 | không có | 3 / 3 |
| `fastseq` | 9 / 20 | 16 / 18 | 5 / 6 | 6 / 19 |
| `fastset` | 11 / 22 | 11 / 11 | 4 / 7 | 6 / 25 |
| `faststat` | 9 / 20 | 9 / 12 | 1 / 2 | 10 / 32 |
| `fasttrig` | 10 / 21 | 8 / 9 | 2 / 2 | 12 / 27 |
| Cộng | **105 / 223** | **141 / 177** | **31 / 71** | **91 / 305** |

Nặng nhất là `Matrix`: cộng, trừ, nhân, lũy thừa, chuyển vị đều chưa có ví dụ. Các khóa dùng chung `style`, `preset`, `limit`, `on-error`, `into`, `locale` cũng chưa có ví dụ nào.

### 5.2. Kiểu sách

- **Lệnh chung:** 27 lệnh, mỗi lệnh đúng một mẫu, chỉ ở bản `student`. Chưa có mẫu theo từng loại câu hỏi (`mcq`, `tf`, `short`, `essay`), từng mức độ, từng vị trí hình, từng loại định lý, hay bản `teacher`. Demo đề thi có dùng vài loại câu hỏi, nhưng trang tra lệnh thì không.
- **Lệnh riêng:** 453 lệnh có bảng chữ, không có hình. 445 lệnh đã có trong `examples/showcase.tex` của gói, nên lấy hình được mà không phải viết mẫu mới. 8 lệnh còn lại thuộc `exam-04-thpt` (3), `school-12-igcse-math` (4), `school-13-secondary-math` (1).

## 6. Tài liệu nói sai (N-03, N-09)

| Tệp | Nói | Thực tế |
| :--- | :--- | :--- |
| `GeoCompute/README.md`, `Circle` | tiếp tuyến, trục đẳng phương | không có |
| `GeoCompute/README.md`, `Conic` | elip, hyperbol, parabol, cung tròn, hình quạt | chỉ elip |
| `GeoCompute/README.md`, `Solid` | mặt phẳng, mặt cầu, khối đa diện | chỉ mặt cầu |
| `StatCompute/README.md`, `RV` | phân phối chuẩn | chỉ nhị thức và bảng rời rạc |
| `SeqCompute/README.md`, `Progression` | thập phân tuần hoàn | không có |
| `GraphCompute/README.md`, `Tree` | mã Prüfer | không có |
| `SetCompute/README.md`, `RealSet` | bất phương trình | chỉ một khoảng |
| `CHANGELOG.md` của tám gói | "các lệnh giải từng bước, in bảng, đề thi: bỏ" | còn hàng trăm lệnh tính toán bị mất không ghi |
| `TeX-Compute Library/README.md` | bản cũ ở tag `compute-ref-2026-12-22` | tag này ở kho `TeX-Docs`, không ở kho này |

Tin tốt: **mã cũ còn nguyên** ở tag đó, đủ cả chín gói. Khôi phục là chuyển mã đã có sang chuẩn mới, không phải viết lại từ đầu.

## 7. Đề xuất

Nguyên tắc: chỉ gọi là xong khi so được với danh sách, không phải khi CI xanh.

| Đợt | Việc | Xong khi |
| :---: | :--- | :--- |
| 1 | Sửa mọi mẫu sai ở mục 4 và mọi câu sai ở mục 6 | Bạn xem lại M-01 đến M-10 trên web |
| 2 | Web có trang **Danh mục lệnh**: mỗi lệnh, khóa, giá trị, trường một dòng, bấm vào thấy mã và kết quả thật; cái chưa có hiện màu đỏ. CI báo lỗi khi một mục không có mẫu | Bốn cột ở 5.1 đạt 100% |
| 3 | Kiểu sách: hình cho 453 lệnh riêng, lấy từ showcase; hình cho mọi khóa và giá trị của `Book*` | Phụ lục C không còn ô "chưa" |
| 4 | `fastgeo`: ghép nhiều đối tượng vào một hình, dùng tên điểm để dựng tiếp, `Export` thật. Rồi khôi phục theo nhóm ở 3.2, từ dựng cơ bản tới nâng cao | Mỗi lệnh ở phụ lục A có mẫu chạy được và khớp kết quả gói cũ, hoặc có chữ *bỏ* của bạn |
| 5 | Các gói còn lại, bắt đầu từ `fastfunc` (bảng biến thiên, hàm nhiều công thức) và `faststat` | Như đợt 4 |

Đợt 4 nên chuyển thuật toán từ mã cũ sang lõi mới. Cách khác là đưa nguyên `fastgeo` cũ trở lại: có đủ lệnh ngay, nhưng thư viện sẽ có hai chuẩn lệnh, hai hệ màu, và trùng tên lệnh nên không nạp chung được.

Việc cần bạn quyết ở phụ lục A là lệnh nào **không** cần khôi phục. Mặc định của tôi: khôi phục mọi phép toán, phép dựng và lệnh vẽ; không khôi phục 64 lệnh tiện ích.

## 8. Cách làm và giới hạn

- Con số ở mục 5 và phụ lục B, C do [`lap_bang.py`](review-019/lap_bang.py) đếm từ nguồn trong kho, chạy lại được.
- Cột *Hiện nay* ở phụ lục A là phán quyết của tôi, lập bằng cách so tên và chữ ký lệnh cũ với khóa, trường và mã hiện nay, ghi ở [`lenh-cu.tsv`](review-019/lenh-cu.tsv). Tôi chưa chạy gói cũ. Vài dòng giữa "một phần" và "mất" có thể bàn lại; thấy dòng nào không đúng, bạn sửa thẳng.
- "Còn đủ" nghĩa là có chức năng tương ứng, chưa phải đã chứng minh cho cùng kết quả với gói cũ. Riêng `fastlinalg` đã từng được so 500 trường hợp theo hồ sơ cũ.
- Chưa rà lệnh của kiểu sách so với bản cũ của chúng; mục 5.2 chỉ xét các lệnh đang có.
