# Review 019. Lệnh bị mất, lệnh chưa trình bày, mẫu sai

Ngày 28/12/2026, trên `main` ở `1f17ad5`. Báo cáo này chỉ nêu hiện trạng và đề xuất; chưa sửa gì trong các gói hay web. Bản 2, cùng ngày: thêm tùy chọn của tám gói còn lại (3.4), lỗi thiết kế lệnh (mục 5), quy tắc cần sửa (mục 8) và cách giữ công khai (mục 9).

Phụ lục để bạn đối chiếu từng lệnh:

- [A. Lệnh cũ](review-019/phu-luc-a_lenh-cu.md): 743 lệnh của chín gói cũ, mỗi lệnh một dòng, có cột trống *Bạn quyết*.
- [B. Gói tính toán](review-019/phu-luc-b_goi-tinh-toan.md): mọi lệnh, khóa, giá trị, trường hiện có, và web đã minh họa hay chưa.
- [C. Kiểu sách](review-019/phu-luc-c_kieu-sach.md): 27 lệnh chung và 453 lệnh riêng của 14 kiểu.
- [D. Tùy chọn cũ](review-019/phu-luc-d_tuy-chon-cu.md): tùy chọn của từng nhóm lệnh cũ, tên nào còn, tên nào không.

## 1. Trả lời thẳng

| Câu hỏi | Trả lời |
| :--- | :--- |
| Đã liệt kê hết lệnh của mỗi gói chưa? | **Chưa.** Web minh họa 105 trên 223 lệnh của các gói tính toán. Họ lệnh `Define…`, `Get`, `Clear`, `Scope`, `Show`, `Export` chưa có ví dụ nào. |
| Mẫu có `>=` sai, có phải bịa không? | **Sai thật, nhưng không bịa.** Mã gốc đúng là `>=`; phông chữ của web tự ghép hai ký tự thành `⩾`. Các hình và số đều do TeX chạy ra. Tuy vậy, soát 199 mẫu thì còn những mẫu sai hoặc gây hiểu sai, ở mục 4. |
| `fastgeo` thiếu rất nhiều lệnh? | **Đúng, và nặng hơn bạn nghĩ.** Không phải web in thiếu mà là gói đã mất: trong 155 lệnh cũ, chỉ 4 còn đủ, 26 còn một phần, 108 mất hẳn. |
| Đã soát các gói khác `fastgeo` chưa? | **Bản 1 mới soát tên lệnh, chưa soát tùy chọn.** Nay đã đếm tùy chọn cả chín gói. Kết quả xấu hơn: 44 lệnh tôi từng xếp "còn đủ" thật ra chỉ còn một phần, và tám trên chín gói không còn tùy chọn vẽ nào của riêng mình. |
| Lệnh đối xứng nhận trục không phải là đường? | **Đúng, là lỗi thiết kế.** Trục phải viết thành ba con số. Lỗi này không riêng một lệnh, xem mục 5. |
| Các gói khác cũng vậy? | **Có, mức khác nhau.** `faststat` và `fastfunc` mất nhiều; `fastlinalg` và `fastprob` còn gần đủ phần tính, nhưng mất phần lớn tùy chọn vẽ. |
| Đã liệt kê lệnh riêng của từng kiểu sách chưa? | **Mới có bảng chữ, chưa có hình nào.** 453 lệnh riêng, trong đó 445 đã có trong tệp PDF mẫu của gói nhưng web không đưa lên. |
| Lệnh chung `Book*` đã in hết cách hiển thị chưa? | **Chưa.** 27 lệnh đều có mẫu, nhưng mẫu chỉ dùng 25 trên 64 khóa và 7 trên 29 giá trị. Đã bổ sung: 60 ví dụ, đủ 64 khóa và 29 giá trị, dựng ở cả 14 kiểu; `guide.py check` báo lỗi khi thiếu. |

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
| N-10 | S | Lệnh không nhận đối tượng đã khai; tham số hình học viết thành dãy số vô danh (mục 5) |
| N-11 | A | Mất tùy chọn ở cả chín gói, nhất là tùy chọn vẽ (3.4) |
| N-12 | A | Một số quy tắc của thư viện cản việc làm đúng, hoặc có ghi mà không được kiểm (mục 8) |

S: ảnh hưởng tới giá trị của cả dự án. A: người dùng bị dẫn sai. B: thiếu.

## 3. Các gói tính toán đã mất gì (N-01, N-02, N-04)

### 3.1. Số liệu

Nguồn so sánh là bản kê lệnh cũ của kế hoạch viết lại (`plan-010`, kho `TeX-Docs-v2`) và mã cũ ở tag `compute-ref-2026-12-22` của kho `TeX-Docs`.

| Gói | Lệnh cũ | Còn đủ | Một phần | Mất | Thay bằng lệnh chung | Bỏ có chủ ý |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| `fastgeo` | 155 | 4 | 26 | **108** | 13 | 4 |
| `faststat` | 195 | 21 | 23 | **131** | 16 | 4 |
| `fastfunc` | 97 | 10 | 19 | **42** | 22 | 4 |
| `fastgraph` | 54 | 1 | 18 | 13 | 13 | 9 |
| `fastset` | 51 | 4 | 11 | 11 | 13 | 12 |
| `fasttrig` | 53 | 3 | 14 | 9 | 13 | 14 |
| `fastseq` | 51 | 0 | 17 | 8 | 13 | 13 |
| `fastlinalg` | 38 | 10 | 4 | 1 | 13 | 10 |
| `fastprob` | 49 | 18 | 6 | 1 | 13 | 11 |
| Cộng | 743 | 71 | 138 | **324** | 129 | 81 |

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

### 3.4. Tùy chọn đã mất ở cả chín gói (N-11)

Một lệnh còn tên mà mất tùy chọn thì cũng là mất chức năng. Bảng dưới đếm **tên tùy chọn khác nhau**, rút bằng máy từ mã cũ; chi tiết từng nhóm lệnh ở phụ lục D.

| Gói | Tính, cũ | Tính, nay | Vẽ, cũ | Vẽ, nay |
| :--- | ---: | ---: | ---: | ---: |
| `fastfunc` | 67 | 15 | 50 | 2 |
| `fastgeo` | 216 | 9 | 126 | 2 |
| `fastgraph` | 72 | 7 | 42 | 2 |
| `fastlinalg` | 24 | 17 | 34 | 8 |
| `fastprob` | 40 | 51 | 56 | 2 |
| `fastseq` | 54 | 15 | 24 | 2 |
| `fastset` | 42 | 8 | 16 | 2 |
| `faststat` | 56 | 10 | 29 | 2 |
| `fasttrig` | 48 | 7 | 34 | 2 |

Số tính giảm một phần là do gộp tên trùng nghĩa, việc đó đúng. Phần vẽ thì không giải thích được như vậy: trừ `fastlinalg`, không gói nào còn tùy chọn vẽ ngoài `theme` và `style`. Hình ra sao người dùng phải chịu vậy.

| Gói | Tùy chọn tính đã mất, tiêu biểu | Tùy chọn vẽ đã mất, tiêu biểu |
| :--- | :--- | :--- |
| `fastfunc` | giới hạn một phía (`direction`), nhiều tham số (`params`), tập xác định tự khai, conic theo tâm và bán trục | tiệm cận, tiếp tuyến, tô miền, nhiều đồ thị, chú thích, khung nhìn, chia vạch |
| `faststat` | cách tính tứ phân vị (`quantile-method`), khoảng đóng trái hay phải, đơn vị, phép biến đổi mẫu | đường hồi quy, đa giác tần số, ghi giá trị, bảng màu |
| `fastgraph` | chọn thuật toán, rừng và cây lớn nhất, nhãn đỉnh, đa cạnh, nhập bằng ma trận, bố cục | hiện trọng số, bậc đỉnh, làm nổi đường đi, tô màu, vẽ từng bước |
| `fastset` | khai tập bằng tính chất (`rule`), quan hệ trên tích Đề-các, dạng chuẩn, kiểm suy luận | tô vùng theo biểu thức, kiểu ngoặc, nhãn so le |
| `fasttrig` | tam giác theo từng cạnh, góc hoặc đỉnh, chọn nghiệm khi có hai tam giác, loại nghiệm | góc đặc biệt, trục tang, hình chiếu, đường cao, đường tròn ngoại tiếp |
| `fastseq` | tìm cấp số từ hai số hạng bất kỳ (`given`), chèn số hạng, kỳ theo tháng hoặc năm, lạm phát, làm tròn tiền, trả đầu kỳ | đường giới hạn, dải epsilon, nối điểm, ghi giá trị |
| `fastlinalg` | gần đủ | nhãn đường, tọa độ đỉnh, lưới, gạch phần bỏ, vectơ gradient, họ đường mức |
| `fastprob` | gần đủ | hướng cây, cỡ cây, ghi giá trị, làm nổi hàng Pascal, đường trung bình, dải độ lệch chuẩn |
| `fastgeo` | xem 3.2 | gần như toàn bộ, 126 tùy chọn |

Vì vậy phụ lục A đã sửa: 44 lệnh chuyển từ "đủ" sang "một phần", kèm lý do ở từng dòng.

### 3.5. Vì sao không ai biết

1. Kế hoạch viết lại buộc mỗi lệnh cũ phải có một dòng kết luận. Bảng đó có được lập (`GeoCompute/catalog.md`), và tiến độ ghi **"162/162 lệnh cũ"** là xong.
2. Nhưng bảng chỉ xếp tên lệnh vào một đối tượng, không kiểm đối tượng có làm được việc đó không. Ví dụ: `\GeoAngleBisector` xếp vào `Conic`; `\GeoAssertCollinear` ghi "lệnh chung của lõi" trong khi lõi không có lệnh nào như vậy.
3. Các thẻ làm đối tượng ghi thật là chỉ làm "elip", "hình cầu", "tịnh tiến", nhưng vẫn được đánh "xong".
4. Bước so kết quả với gói cũ không được làm cho `fastgeo`; tiến độ có ghi "chưa viết `legacy.py`".
5. Bảng kết luận bị xóa ngày 25/12. `CHANGELOG.md` đáng ra phải chép lại từng lệnh thì chỉ còn hai dòng chung chung, giống nhau ở tám trong chín gói.
6. Từ đó, mọi phép kiểm chỉ hỏi "những gì đang có, chạy đúng không", nên luôn xanh.

### 3.6. Phần lỗi của tôi

- Tôi báo "không còn việc nào dở dang" khi chỉ dựa vào CI xanh và danh sách lỗi tự lập, chưa so với gói cũ.
- `plan-014` đã ghi "`Conic` ngoài elip, `Solid` ngoài mặt cầu" là chưa có. Tôi không nêu rõ điều đó với bạn.
- Ở đợt 1 và 2, tôi đề nghị **bỏ** các trường luôn trống như `inverse`, `param-condition`, `intersections`, `line-relation`, `differentiability`, `barycentric`, và khóa `prufer`. Tôi mô tả chúng là khai thừa. Thực ra mỗi cái là dấu vết của một chức năng cũ (`\CalcGetInverse`, `\CalcGetCurveIntersections`, `\GraphFromPrufer`…). Bạn đã duyệt khi thiếu thông tin này.
- Khi thêm phép đối xứng vào `Transform` ở đợt 2 của review-018, chính tôi chọn cách viết trục bằng ba hệ số và viết ví dụ đó lên web. Toán đúng nên tôi cho là xong, không thấy cách viết là sai.
- Bản 1 của báo cáo này xếp 115 lệnh là "còn đủ" khi mới so tên lệnh.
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
| M-11 | `Transform`, đối xứng trục | Trục viết là `geo-params={1, -2, 2}`, không phải một đường thẳng. Toán đúng, cách viết sai | Lỗi thiết kế khóa, xem mục 5 |

Không tìm thấy số nào do người gõ tay vào phần kết quả. Phần viết tay là tiêu đề, lời giới thiệu và ghi chú; M-05 và M-06 sai ở chính phần này. Tôi soát bằng mắt trên ảnh thu nhỏ, nhiều ảnh bị cắt phần dưới, nên có thể còn sót lỗi; đợt 1 phải soát lại từng mẫu ở cỡ đầy đủ.

## 5. Lỗi thiết kế lệnh: đối tượng không được dùng như đối tượng (N-10)

Lệnh bạn nêu:

```tex
\GeoSolveTransform{id=s, kind=reflect, target-obj={(3, 0)}, geo-params={1, -2, 2}}
```

Có bốn chỗ sai trong một dòng:

1. **Trục không phải là đường.** `1, -2, 2` là hệ số của x − 2y + 2 = 0. Gói có đối tượng `Line`, nhưng khóa này không nhận nó, cũng không nhận phương trình.
2. **`geo-params` đổi nghĩa theo khóa khác.** Nó là vectơ khi tịnh tiến, góc khi quay, tỉ số khi vị tự, hệ số đường khi đối xứng, hai bán trục khi ở `Conic`. Vì vậy gói không phát hiện được khi viết nhầm: chỉ cần quên `kind=reflect` trong dòng trên, theo mã nguồn, gói sẽ tịnh tiến theo vectơ (1; −2), bỏ qua số thứ ba, và cho ra (4; −2) mà không báo lỗi.
3. **`target-obj` tên là "đối tượng" nhưng chỉ nhận một điểm.** Bản cũ biến được điểm, đường thẳng và đường tròn, gọi bằng tên: `object=<id>`.
4. **`kind=reflect` là hai phép khác nhau.** Có `geo-params` thì là đối xứng trục, không có thì lặng lẽ thành đối xứng tâm. Quên một khóa là ra phép khác.

Cách viết đúng, đề xuất:

```tex
\GeoSolvePoint{id=M, coords={(3, 0)}}
\GeoSolveLine{id=d, eq={x - 2y + 2 = 0}}
\GeoSolveTransform{id=s, kind=line-reflection, object=M, axis=d}
```

`object` nhận điểm, đường, đường tròn, đa giác, conic đã khai. `axis` nhận tên một đường, hoặc phương trình viết thẳng. Nếu `axis` trỏ tới thứ không phải đường, gói báo lỗi `wrong-type`. Các phép khác dùng `vector`, `angle`, `ratio`, `center`.

**Lỗi này có ở toàn thư viện:**

| Vấn đề | Bằng chứng |
| :--- | :--- |
| Đối tượng không dùng lại được | Trong 177 lượt khai khóa, chỉ **ba** nhận tên đối tượng khác, đều ở `fastlinalg`: `region` của `Objective`, `left` và `right` của `Matrix`. Tám gói kia không có khóa nào như vậy |
| Một ý, nhiều tên | Biểu thức hàm: `expr` ở `Function`, `func` ở `Calculus`. Cận: `lower-bound`, `upper-bound` ở `fastfunc`, `lo`, `hi` ở `fastseq`. Xác suất thành công: `p` ở `fastprob`, `prob` ở `faststat` |
| Một tên, nhiều ý | `n`: số phép thử hoặc số thứ tự số hạng. `eq` mô tả là "danh sách phương trình tuyến tính" nhưng dùng cho cả đường cong, phương trình vi phân, phương trình lượng giác |
| Khai mà không làm | Danh sách `op` dùng chung có 46 giá trị, 18 giá trị không đối tượng nào làm được: `normal`, `arc-length`, `riemann`, `optimum`, `cnf`, `dnf`, `tautology`… Thêm `savings`, `compare` của `kind`. Dùng vào thì báo lỗi |
| Khóa bắt buộc mà vô dụng | `eq` của `Curve` khi đã có `x-expr`, `y-expr` (M-02) |

## 6. Web chưa trình bày gì (N-06, N-07, N-08)

### 6.1. Gói tính toán, chỉ tính những gì gói đang có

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

### 6.2. Kiểu sách

- **Lệnh chung:** 27 lệnh, mỗi lệnh đúng một mẫu, chỉ ở bản `student`. Chưa có mẫu theo từng loại câu hỏi (`mcq`, `tf`, `short`, `essay`), từng mức độ, từng vị trí hình, từng loại định lý, hay bản `teacher`. Demo đề thi có dùng vài loại câu hỏi, nhưng trang tra lệnh thì không.
- **Lệnh riêng:** 453 lệnh có bảng chữ, không có hình. 445 lệnh đã có trong `examples/showcase.tex` của gói, nên lấy hình được mà không phải viết mẫu mới. 8 lệnh còn lại thuộc `exam-04-thpt` (3), `school-12-igcse-math` (4), `school-13-secondary-math` (1).

- **So với bản cũ của kiểu sách** (kiểm ngày 28/12, sau bản 2): **không thấy mất thành phần nào.** Bản gốc có 1.611 tên lệnh và môi trường trong mã. 1.592 tên còn trong mã hoặc trong nhật ký đổi tên của gói, phần lớn dưới tên mới hoặc thành nội bộ. 19 tên còn lại đều là tên phụ của bộ đếm (`\theHexam`, `\theclaim`…), không phải thành phần. Số tên công khai giảm từ 1.605 xuống 455 là do đợt chuẩn hóa ở `plan-016`, có ghi từng gói. Đây là phép so tên; hình thức thì do trang chuẩn của từng gói giữ.

## 7. Tài liệu nói sai (N-03, N-09)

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

## 8. Khôi phục chức năng cũ theo một chuẩn: quy tắc nào giữ, quy tắc nào sửa (N-12)

Đồng ý với hướng của bạn: **khôi phục chức năng, không khôi phục cú pháp cũ**. Bản cũ mạnh nhưng rối: 155 lệnh `Geo`, nhiều bí danh, cú pháp mỗi gói một kiểu. Bản mới gọn nhưng rỗng. Phần khung của bản mới nên giữ, phần quy tắc đã ép người viết cắt bớt chức năng thì phải sửa.

**Giữ nguyên:** ba động từ `Define`, `Solve`, `Draw`; mọi khóa viết trong một cặp ngoặc; tên khóa tiếng Anh, không bí danh; số chính xác trước, số thực sau; màu và nét lấy từ `theme`; lỗi thì dừng và báo rõ, không âm thầm đoán.

**Sửa:**

| Quy tắc hiện nay | Hậu quả | Đề xuất |
| :--- | :--- | :--- |
| `AGENTS.md`: "không làm được thì bỏ" | Chức năng cũ bị xóa dần mà vẫn đúng luật | Không được bỏ lệnh, khóa, giá trị hay trường nào khi chưa có chữ *bỏ* của chủ dự án trong sổ lệnh |
| K5: một khóa một nghĩa trong cả thư viện. `check.py` chỉ kiểm khóa có được khai không, không kiểm nghĩa | Sinh ra khóa gom chung mơ hồ như `geo-params`, `op`, `kind` | Tên khóa chung giữ một nghĩa; giá trị lựa chọn khai **riêng cho từng đối tượng**. Cấm khóa đổi nghĩa theo khóa khác |
| Kiểu `ref` có sẵn nhưng chỉ `fastlinalg` dùng, không quy tắc nào bắt buộc | Người dùng gõ lại tọa độ, hệ số | Tham số nào là một đối tượng toán học thì **phải** nhận tên đối tượng đã khai, và nhận cả cách viết trực tiếp |
| G4 của kế hoạch viết lại: tối đa 12 trường, 10 khóa mỗi đối tượng | Đối tượng lớn bị gọt cho vừa | Bỏ giới hạn cứng; thay bằng yêu cầu chia khóa thành nhóm có tên |
| O2: `Draw` chỉ đọc trường của chính đối tượng | Không ghép được hình | `Draw` được đọc thêm đối tượng mà nó tham chiếu |
| Mỗi `Draw` tự mở một hình | Như trên | Thêm môi trường hình chung cho cả mười gói; ở trong đó các lệnh `Draw` vẽ chung một hệ trục, ngoài thì như cũ |
| Không có quy tắc cho tùy chọn vẽ | Mất gần hết | Một bộ khóa vẽ chuẩn dùng ở mọi gói: `labels`, `show`, `highlight`, `fill`, `grid`, `window`, `width`, `step`. Khóa riêng khai thêm |
| Không có lệnh hỏi đúng hay sai | Mất 14 lệnh `Assert…` và các lệnh `If…` | Một đối tượng `Relation` (thẳng hàng, đồng viên, song song…) và một lệnh chung `If` cho mọi gói |
| O4 chỉ bắt mỗi **trường** có test | Khóa, giá trị khai mà không chạy vẫn xanh | Mỗi khóa và mỗi giá trị cũng phải có test |

Ví dụ hình bài tập theo chuẩn mới (cú pháp dự kiến, chưa có trong gói):

```tex
\GeoSolveTriangle{id=T, points={A(0, 0), B(5, 0), C(1, 4)}}
\GeoSolveCircle{id=O, circumscribes=T}
\GeoSolveLine{id=h, through=T.A, perpendicular-to=T.BC}
\begin{GeoFigure}{grid=true}
  \GeoDrawCircle{id=O}
  \GeoDrawTriangle{id=T, labels=true}
  \GeoDrawLine{id=h, show=right-angle}
\end{GeoFigure}
```

Đổi tên khóa làm mã đang dùng khóa cũ bị hỏng. Kho này ưu tiên chuẩn chung hơn tương thích, nên tôi đề nghị đổi dứt điểm một lần. Khóa cũ thì báo lỗi kèm tên mới. Các mẫu, demo và kiểu sách trong kho được sửa cùng lúc.

## 9. Để lệnh luôn đủ mạnh, công khai và minh bạch

Tám đề xuất, xếp theo giá trị:

1. **Một sổ lệnh duy nhất.** Mỗi lệnh, khóa, giá trị, trường một dòng: trạng thái (*đạt*, *một phần*, *chưa có*, *đã bỏ*), tương ứng lệnh cũ nào, mẫu nào, test nào. Mã, README, web và phép kiểm đều sinh hoặc đọc từ sổ này, nên không thể nói khác nhau.
2. **Trang Danh mục lệnh trên web.** Lọc theo gói và trạng thái; mỗi dòng mở ra mã, kết quả, hình thật. Cái chưa có vẫn hiện, màu đỏ. Bạn đối chiếu từng lệnh ở đây, không cần đọc mã.
3. **CI chặn, không chỉ báo.** Không cho gộp khi: một mục có trong sổ mà không có mẫu hoặc test; một mục biến mất mà chưa có dòng *đã bỏ* do bạn duyệt; README nhắc chức năng không có.
4. **So với gói cũ bằng số.** Mỗi chức năng khôi phục phải chạy cùng đầu vào ở cả hai bản và khớp kết quả. Chỗ bản cũ sai thì ghi rõ. Đây là cách duy nhất chứng minh "đã khôi phục".
5. **Mỗi lệnh có mẫu sai cố ý.** Ví dụ trục không phải đường, tam giác suy biến. Web in đúng thông báo lỗi người dùng sẽ gặp. Phép kiểm này bắt được lỗi như lệnh đối xứng.
6. **Thử bằng bài thật.** Mỗi gói có 10 đến 20 bài lấy từ sách giáo khoa hoặc đề thi, viết bằng chính các lệnh. Bài không viết được thì chức năng còn thiếu, dù sổ lệnh đã xanh.
7. **Nhật ký thay đổi lệnh, tự sinh.** So sổ lệnh giữa hai lần gộp: thêm gì, đổi gì, bỏ gì. Mỗi lần xin gộp, bạn thấy đúng ba danh sách đó.
8. **Áp cả cho kiểu sách.** 27 lệnh chung và 453 lệnh riêng vào cùng một sổ. Đồng thời so với bản kiểu sách cũ, đã so, không thấy mất thành phần nào (6.2).

## 10. Kế hoạch

Nguyên tắc: chỉ gọi là xong khi so được với sổ lệnh, không phải khi CI xanh.

| Đợt | Việc | Xong khi |
| :---: | :--- | :--- |
| 0 | **Đã duyệt 29/12/2026:** [design-001](../design/design-001_command-standard.md). Bản chuẩn mới (mục 8) kèm [bảng đối chiếu từng gói](../design/design-001/goi/README.md): mọi lệnh, khóa, giá trị, trường. So kiểu sách với bản cũ của chúng | Xong. Đang làm thử lõi và sáu đối tượng của `fastgeo`, chờ duyệt hình |
| 1 | Sửa mẫu sai (mục 4), câu sai (mục 7). Dựng sổ lệnh, trang Danh mục lệnh và CI chặn, ở mức hiện trạng | Bạn thấy đủ các ô đỏ trên web |
| 2 | Lõi: khóa nhận đối tượng, giá trị theo từng đối tượng, hình chung, bộ khóa vẽ chuẩn, `If`, `Export` thật | Ví dụ hình ở mục 8 chạy được |
| 3 | `fastgeo`: sửa `Transform` trước, rồi khôi phục theo nhóm ở 3.2 | Mỗi lệnh ở phụ lục A khớp gói cũ hoặc có chữ *bỏ* của bạn |
| 4 | `fastfunc`, `faststat`, rồi sáu gói còn lại, gồm cả tùy chọn vẽ | Như đợt 3, thêm phụ lục D |
| 5 | Kiểu sách: hình cho 453 lệnh riêng, mọi khóa và giá trị của `Book*` | Phụ lục C không còn ô "chưa" |

Đợt 0 phải đi trước. Nếu khôi phục `fastgeo` ngay theo quy tắc hiện nay thì sẽ có thêm nhiều lệnh viết sai kiểu `geo-params`, rồi phải sửa lại.

Khôi phục là chuyển thuật toán từ mã cũ sang lõi mới. Không nên đưa nguyên gói cũ trở lại: có đủ lệnh ngay, nhưng thư viện sẽ có hai chuẩn lệnh, hai hệ màu, và trùng tên lệnh nên không nạp chung được.

Việc cần bạn quyết ở phụ lục A là lệnh nào **không** cần khôi phục. Mặc định của tôi: khôi phục mọi phép toán, phép dựng, lệnh vẽ; không khôi phục 64 lệnh tiện ích lập trình.

## 11. Cách làm và giới hạn

- Con số ở mục 6 và phụ lục B, C, D do [`lap_bang.py`](review-019/lap_bang.py) đếm từ nguồn trong kho, chạy lại được.
- Cột *Hiện nay* ở phụ lục A là phán quyết của tôi, lập bằng cách so tên và chữ ký lệnh cũ với khóa, trường và mã hiện nay, ghi ở [`lenh-cu.tsv`](review-019/lenh-cu.tsv). Tôi chưa chạy gói cũ. Vài dòng giữa "một phần" và "mất" có thể bàn lại; thấy dòng nào không đúng, bạn sửa thẳng.
- "Còn đủ" nghĩa là có chức năng tương ứng, chưa phải đã chứng minh cho cùng kết quả với gói cũ. Tôi chỉ đối chiếu tùy chọn của các lệnh "đủ" theo nhóm, chưa thử từng tùy chọn. Riêng phần tính của `fastlinalg` đã từng được so 500 trường hợp theo hồ sơ cũ.
- Phụ lục D so tên tùy chọn bằng máy, nên có tên chỉ đổi cách gọi mà vẫn nằm ở cột *không còn*. Con số cho biết độ lớn, không phải số chức năng mất chính xác. `fastprob` và phần vẽ của `fastlinalg` khai tùy chọn theo cách khác, phải rút bằng mẫu riêng.
- Kiểu sách: đã so tên với bản gốc ở kho lưu (`bf8dbd1`), xem mục 6.2.
