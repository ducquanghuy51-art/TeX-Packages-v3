# Từng gói: gói cũ và chuẩn mới

Mỗi tệp liệt kê mọi lệnh, khóa, giá trị, trường của gói cũ và của gói hiện nay, kèm chỗ của nó trong chuẩn mới. Sinh bằng `kiem.py`.

| Gói | Lệnh cũ | Có cách viết mới | Đã có cách khác thay | Đề nghị không khôi phục | Khóa cũ | Giá trị cũ | Trường cũ | Đối tượng: nay → mới |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| [`fastgeo`](fastgeo.md) | 155 | 137 | 6 | 12 | 713 | 311 | 30 | 8 → 16 |
| [`fastfunc`](fastfunc.md) | 97 | 88 | 7 | 2 | 194 | 54 | 92 | 4 → 6 |
| [`fastgraph`](fastgraph.md) | 54 | 46 | 2 | 6 | 277 | 101 | 140 | 4 → 13 |
| [`fastlinalg`](fastlinalg.md) | 38 | 34 | 2 | 2 | 86 | 44 | 28 | 5 → 5 |
| [`fastprob`](fastprob.md) | 49 | 42 | 2 | 5 | 137 | 47 | 48 | 10 → 11 |
| [`fastseq`](fastseq.md) | 51 | 44 | 2 | 5 | 219 | 38 | 75 | 4 → 7 |
| [`fastset`](fastset.md) | 51 | 44 | 2 | 5 | 166 | 44 | 78 | 5 → 8 |
| [`faststat`](faststat.md) | 195 | 148 | 20 | 27 | 165 | 57 | 56 | 4 → 5 |
| [`fasttrig`](fasttrig.md) | 53 | 46 | 2 | 5 | 191 | 34 | 75 | 5 → 8 |
| **Cộng** | 743 | 629 | 45 | 69 | 2148 | 730 | 622 | 49 → 79 |

## Mọi thứ đề nghị bỏ

Gom từ chín tệp trên. Đây là phần cần bạn đọc kỹ nhất: ghi `giữ` vào cột *Bạn quyết* ở dòng nào thì dòng đó được khôi phục.

### `fastgeo`

| Loại | Đề nghị bỏ | Lý do hoặc cách khác | Bạn quyết |
| :--- | :--- | :--- | :--- |
| lệnh | `\GeoActivateLayers` | TCFigure tự xếp lớp, tô trước, nét sau, nhãn sau cùng |  |
| lệnh | `\GeoCalc`, `\GeoNum` | tính số bằng `\fpeval` của LaTeX; tham chiếu id.trường viết thẳng được trong mọi khóa số |  |
| lệnh | `\GeoClipVal`, `\GeoIfClipActive` | khung đặt tay bằng khóa window của TCFigure nên không cần đọc lại |  |
| lệnh | `\GeoCodeRule`, `\GeoVerbatimSetup` | trình bày mã nguồn, không thuộc hình học |  |
| lệnh | `\GeoIfThemesOn` | theme luôn sẵn |  |
| lệnh | `\GeoValCheck` | Val tự báo lỗi khi không có trường |  |
| lệnh | `\GeoValP` | thêm ngoặc quanh số âm khi ghép vào biểu thức; khóa số tự lo |  |
| lệnh | `\GeoVersion`, `\GeoVersionDate` | số phiên bản và ngày có trong tệp log của LaTeX |  |
| khóa | `convention` | `ratio` luôn là khoảng cách tới điểm đầu chia cho khoảng cách tới điểm sau |  |
| khóa | `prefix` | điểm trong TCFigure mang đúng `id` đã đặt |  |
| khóa | `register` | kết quả luôn được lưu dưới `id` |  |
| khóa | `err-out`, `error-out`, `status-out` | đọc trường `holds`, `error` bằng `\TCIf` hoặc `\GeoVal` |  |
| khóa | `print` | muốn in thì gọi `\GeoPrint` |  |
| khóa | `max-iter` | số vòng tinh chỉnh tự tính theo dung sai của gói |  |
| khóa | `tol`, `tolerance` | dùng dung sai chung của gói |  |
| khóa | `strict` | mọi lệnh luôn kiểm chặt; cách báo chọn bằng `on-error` |  |
| khóa | `gap`, `size`, `mark`, `tilt`, `pos` | cỡ, độ nghiêng, loại dấu là `style` |  |
| khóa | `eccentricity`, `gap` | chỗ đặt nhãn và khoảng cách cung tự tính |  |
| khóa | `label-margin` | khung tự tính luôn chừa chỗ cho nhãn |  |
| khóa | `outlier-arrows`, `outlier-factor`, `outlier-style` | chọn phần cần thấy bằng `focus`; đường ra ngoài khung bị cắt đúng mép |  |
| khóa | `avoid`, `avoid-circles`, `avoid-lines` | nhãn luôn tự tránh mọi nét của hình |  |
| khóa | `leader`, `leader-style` | kéo nhãn ra xa bằng `label-position` |  |
| khóa | `align`, `header`, `label-obj`, `label-type`, `label-val`, `label-value`, `lang` | bảng chú giải viết bằng bảng LaTeX với `\GeoPrint` |  |
| khóa | `dim` | số tọa độ cho biết phẳng hay không gian |  |
| khóa | `power`, `project` | đặt tên kết quả bằng `id` ở `\GeoSolveMeasure{kind=power, objects}`, `\GeoSolvePoint{foot-of, onto}` |  |
| khóa | `assert-legacy`, `compat`, `legacy-zero` | chỉ để chạy tài liệu của các bản trước nữa |  |
| khóa | `overwrite` | khai lại một `id` thì thay hẳn đối tượng cũ |  |
| khóa | `preamble-commands` | lệnh luôn dùng được ở phần đầu tài liệu |  |
| khóa | `snap-zero`, `surd-search` | số học chính xác nên không cần làm tròn về 0 hay dò căn |  |
| khóa | `themes` | `\TCTheme` luôn sẵn |  |
| khóa | `triangle-objects` | mọi tâm là trường của Triangle |  |
| khóa | `all-derived`, `centers`, `circles`, `derived`, `level`, `objects` | mọi tâm, tam giác dẫn xuất có sẵn dưới dạng trường hoặc `which`, tính khi được hỏi |  |
| khóa | `baseline` | đặt hình bằng LaTeX |  |
| khóa | `layers` | thứ tự lớp cố định, tô trước nét sau |  |
| khóa | `center`, `size`, `through` | miền vẽ mặt phẳng tự tính từ các điểm trong hình |  |
| khóa | `mark` | góc vuông luôn dùng dấu vuông, theo sách giáo khoa |  |
| khóa | `samples` | đường cong vẽ bằng công thức, không lấy mẫu |  |
| khóa | `jump-threshold` | chỗ nhảy tự nhận ra và ngắt nét |  |
| khóa | `aspect` | hai trục luôn cùng tỉ lệ trong hình học |  |
| giá trị | `pa-pb`, `pb-pa` | một quy ước duy nhất cho `ratio` |  |
| giá trị | `allow`, `error`, `warn` | khai lại thì thay hẳn |  |
| giá trị | `false`, `true` | lệnh luôn dùng được ở phần đầu tài liệu |  |
| giá trị | `all`, `lean`, `core` | mọi tâm là trường |  |
| giá trị | `undefined` | hai đường chéo nhau mà lấy giao điểm thì báo lỗi |  |

### `fastfunc`

| Loại | Đề nghị bỏ | Lý do hoặc cách khác | Bạn quyết |
| :--- | :--- | :--- | :--- |
| lệnh | `\CalcVersion`, `\CalcVersionDate` | số phiên bản và ngày có trong tệp log của LaTeX |  |
| khóa | `cols`, `headers` | chọn cột khi đọc tệp csv đã xuất |  |
| khóa | `adaptive`, `samples` | gói tự chọn số điểm lấy mẫu |  |
| khóa | `radius` | phần dư Taylor tính theo khoảng đang xét |  |
| khóa | `with-concavity` | bảng biến thiên có hàng lồi lõm khi `show`: giá trị `concavity` |  |
| khóa | `func` | nhánh nào cũng khai ngay trong `pieces` |  |
| khóa | `backend`, `eval-engine` | gói tự chọn cách tính, không để người viết chọn |  |
| khóa | `cols` | xếp nhiều hình bằng bảng của LaTeX |  |
| giá trị | `eq`, `ge`, `gt`, `le`, `lt`, `ne` | viết thẳng dấu so sánh trong điều kiện, ví dụ x >= 0 |  |
| giá trị | `l3fp`, `lua` | gói tự chọn cách tính |  |
| trường | `attained` | không đạt thì trường Calculus.result báo không có |  |
| trường | `exact`, `pi-coefficient` | `\CalcPrint{from, form}` in dạng đúng, kể cả bội của pi |  |
| trường | `has-surface` | diện tích mặt là phép riêng `surface-area` |  |
| trường | `lower`, `mode`, `of`, `order`, `upper` | là khóa người viết đã nhập |  |
| trường | `radius` | bán kính hội tụ không dùng ở phổ thông |  |

### `fastgraph`

| Loại | Đề nghị bỏ | Lý do hoặc cách khác | Bạn quyết |
| :--- | :--- | :--- | :--- |
| lệnh | `\GraphBuildTrueFalse`, `\GraphFormatShortAnswer`, `\GraphPrintTrueFalseItems` | đề thi thuộc kiểu sách (xem câu 4, mục 11 của bản chuẩn) |  |
| lệnh | `\GraphPrintProofBox` | khung chứng minh thuộc kiểu sách; lí do đọc ở các trường `hall-violation`, `witness`, `reason` |  |
| lệnh | `\GraphVersion`, `\GraphVersionDate` | số phiên bản và ngày có trong tệp log của LaTeX |  |
| khóa | `fields` | trường được tính khi được hỏi |  |
| khóa | `strict` | mọi lệnh luôn kiểm chặt; cách báo chọn bằng `on-error` |  |
| khóa | `tol` | sai số do gói quản lí |  |
| khóa | `search-limit` | giới hạn tìm kiếm do gói đặt, quá giới hạn thì báo lỗi rõ |  |
| khóa | `trace-into` | đọc cây dựng được ở trường Graph.edges |  |
| khóa | `forest` | đồ thị rời thì tự ra rừng, đếm ở trường Tree.components |  |
| khóa | `odd-limit`, `search-limit`, `vertex-limit` | giới hạn do gói đặt, quá giới hạn thì báo lỗi rõ |  |
| khóa | `scope` | duyệt thành phần chứa `source`; các thành phần đọc ở Graph.components |  |
| khóa | `result`, `layout`, `mode`, `value` | đề thi thuộc kiểu sách |  |
| khóa | `show-levels` | thuộc đề thi của kiểu sách |  |
| khóa | `context` | trong TCFigure thì vẽ chung, ngoài thì ra hình riêng |  |
| khóa | `prefix` | điểm trong TCFigure mang đúng `id` đã đặt |  |
| khóa | `inf-symbol` | vô cực in bằng kí hiệu quen thuộc |  |
| khóa | `detail`, `highlight-fixed` | bảng từng bước chỉ có một dạng đầy đủ |  |
| khóa | `page-breaks` | bảng dài do kiểu sách lo |  |
| khóa | `show-formula` | thuộc hộp chứng minh |  |
| giá trị | `auto`, `columns`, `rows` | bảng bậc tự chọn hàng hay cột theo số đỉnh |  |
| giá trị | `compact`, `olympiad`, `textbook` | dáng bảng theo `theme` |  |
| giá trị | `compact`, `full` | bảng từng bước chỉ có một dạng đầy đủ |  |
| giá trị | `auto`, `false`, `true` | có thì đọc trường Circuit.duplicate-edges |  |
| trường | `algorithm`, `order` | là khóa người viết đã nhập; thứ tự duyệt là Path.order |  |
| trường | `corners-k1N` | chi tiết riêng của một bài lát thanh, thay bằng Tiling.reason |  |
| trường | `diameter-sq`, `jung-radius-sq` | bình phương tính thẳng bằng `\GraphVal` |  |
| trường | `directed`, `weighted` | là điều người viết đã khai |  |
| trường | `frobenius-a`, `frobenius-b` | là `coins` người viết đã nhập |  |
| trường | `optimal`, `optimize` | kết quả luôn tối ưu theo `goal` |  |
| trường | `reduction-count` | các bước Havel–Hakimi in ở `steps` |  |
| trường | `spacing` | tham số vẽ |  |

### `fastlinalg`

| Loại | Đề nghị bỏ | Lý do hoặc cách khác | Bạn quyết |
| :--- | :--- | :--- | :--- |
| lệnh | `\LPVersion`, `\LPVersionDate` | số phiên bản và ngày có trong tệp log của LaTeX |  |
| khóa | `solve` | `\LPDefine…` chỉ khai, `\LPSolve…` là khai và giải |  |
| khóa | `print` | muốn in thì gọi `\LPPrint` |  |
| khóa | `strict` | mọi lệnh luôn kiểm chặt; cách báo chọn bằng `on-error` |  |
| khóa | `display` | đặt lệnh trong môi trường công thức của LaTeX |  |
| khóa | `model` | dãy phím viết cho dòng máy đang dùng phổ biến ở Việt Nam |  |
| khóa | `sep` | danh sách in theo `locale` |  |
| khóa | `align`, `aspect-ratio` | tỉ lệ hai trục luôn bằng nhau, đặt hình bằng LaTeX |  |
| khóa | `boundary-mode` | bờ lấy dấu bằng vẽ liền, không lấy vẽ đứt |  |
| khóa | `mode` | vẽ miền luôn có cả bờ và phần bị loại; chỉ vẽ đường thì dùng `\LPDrawSystem{show}` |  |
| khóa | `prefix` | điểm trong TCFigure mang đúng `id` đã đặt |  |
| giá trị | `center`, `left`, `right` | đặt hình bằng LaTeX |  |
| giá trị | `unknown` | báo lỗi khi viết sai |  |

### `fastprob`

| Loại | Đề nghị bỏ | Lý do hoặc cách khác | Bạn quyết |
| :--- | :--- | :--- | :--- |
| lệnh | `\ProbBuildTrueFalse`, `\ProbFormatShortAnswer`, `\ProbPrintTrueFalseItems` | đề thi thuộc kiểu sách (xem câu 4, mục 11 của bản chuẩn) |  |
| lệnh | `\ProbVersion`, `\ProbVersionDate` | số phiên bản và ngày có trong tệp log của LaTeX |  |
| khóa | `strict` | mọi lệnh luôn kiểm chặt; cách báo chọn bằng `on-error` |  |
| khóa | `orientation` | bảng phân bố viết ngang như sách giáo khoa |  |
| khóa | `show-levels` | thuộc đề thi của kiểu sách |  |
| khóa | `value` | đề thi thuộc kiểu sách |  |
| khóa | `context` | trong TCFigure thì vẽ chung, ngoài thì ra hình riêng |  |
| khóa | `prefix` | điểm trong TCFigure mang đúng `id` đã đặt |  |
| khóa | `print` | muốn in thì gọi `\ProbPrint` |  |
| khóa | `sep` | kí hiệu tổ hợp, chỉnh hợp in theo `locale` |  |
| khóa | `count` | số biến cố đếm từ dữ liệu đã khai |  |
| giá trị | `legacy`, `tidy` | chỉ còn một cách xếp, luôn cân đối |  |
| giá trị | `compact`, `textbook` | dáng bảng theo `theme` |  |
| giá trị | `horizontal`, `vertical` | bảng phân bố viết ngang như sách giáo khoa |  |

### `fastseq`

| Loại | Đề nghị bỏ | Lý do hoặc cách khác | Bạn quyết |
| :--- | :--- | :--- | :--- |
| lệnh | `\SeqBuildTrueFalse`, `\SeqFormatShortAnswer`, `\SeqPrintTrueFalseItems` | đề thi thuộc kiểu sách (xem câu 4, mục 11 của bản chuẩn) |  |
| lệnh | `\SeqVersion`, `\SeqVersionDate` | số phiên bản và ngày có trong tệp log của LaTeX |  |
| khóa | `backend` | gói tự chọn cách tính, không để người viết chọn |  |
| khóa | `type` | xét cả hai, đọc trường Progression.is-ap, Progression.is-gp |  |
| khóa | `method` | gói tự nhận dạng, đọc trường Formula.limit-form |  |
| khóa | `currency` | đơn vị tiền viết trong câu văn hoặc ở `axis-labels` |  |
| khóa | `max-n` | giới hạn do gói đặt, quá giới hạn thì báo lỗi rõ |  |
| khóa | `layout`, `mode`, `unit-scale` | đề thi thuộc kiểu sách |  |
| khóa | `show-levels` | thuộc đề thi của kiểu sách |  |
| khóa | `prefix` | điểm trong TCFigure mang đúng `id` đã đặt |  |
| khóa | `style` | cách trình bày lời giải thuộc kiểu sách |  |
| khóa | `page-breaks` | bảng dài do kiểu sách lo |  |
| giá trị | `exponential`, `radical-conjugate`, `rational`, `recurrence-weierstrass`, `squeeze`, `telescoping-sum` | gói tự nhận dạng, đọc trường Formula.limit-form |  |
| giá trị | `exact`, `fp` | gói tự chọn cách tính |  |
| trường | `first`, `from`, `max-order`, `max-periods`, `method`, `principal`, `second`, `shift-by`, `start-index`, `timing`, `to` | là khóa người viết đã nhập |  |
| trường | `use` | biến nội bộ |  |

### `fastset`

| Loại | Đề nghị bỏ | Lý do hoặc cách khác | Bạn quyết |
| :--- | :--- | :--- | :--- |
| lệnh | `\SetBuildTrueFalse`, `\SetFormatShortAnswer`, `\SetPrintTrueFalseItems` | đề thi thuộc kiểu sách (xem câu 4, mục 11 của bản chuẩn) |  |
| lệnh | `\SetVersion`, `\SetVersionDate` | số phiên bản và ngày có trong tệp log của LaTeX |  |
| khóa | `label` | tên hiện trên hình là `labels` |  |
| khóa | `sep` | dấu ngăn cách in theo `locale` |  |
| khóa | `type` | mọi quan hệ đọc ở trường Relation.is-subset, Relation.is-equal, Relation.is-disjoint |  |
| khóa | `label` | đặt tên bằng `id` |  |
| khóa | `mode` | có `premises` thì là suy luận, có `left`, `right` thì là so sánh |  |
| khóa | `backend` | gói tự chọn cách tính, không để người viết chọn |  |
| khóa | `prefix` | điểm trong TCFigure mang đúng `id` đã đặt |  |
| khóa | `sep`, `target`, `val`, `label`, `topic`, `layout`, `mode` | đề thi thuộc kiểu sách |  |
| khóa | `max-items` | danh sách dài tự rút gọn bằng dấu ba chấm |  |
| giá trị | `const`, `id` | phần nội bộ của bộ đọc biểu thức; tên tập và tập viết ngay vẫn dùng được trong `expr` |  |
| giá trị | `exact`, `fp` | gói tự chọn cách tính |  |
| giá trị | `comma`, `semicolon` | dấu ngăn cách in theo `locale` |  |
| trường | `var`, `var-count` | là khóa người viết đã nhập |  |

### `faststat`

| Loại | Đề nghị bỏ | Lý do hoặc cách khác | Bạn quyết |
| :--- | :--- | :--- | :--- |
| lệnh | `\StatAssertCompatibleF`, `\StatAssertCompatibleT`, `\StatAssertCompatibleTF` | hai bộ số liệu không ghép được thì lệnh ghép tự báo lỗi |  |
| lệnh | `\StatClone` | khai đối tượng mới bằng khóa dataset |  |
| lệnh | `\StatCopyMeta`, `\StatGetMeta`, `\StatRemoveMeta`, `\StatSetDefaultMeta`, `\StatSetMeta` | tên trục, đơn vị, tiêu đề là khóa axis-labels, title của TCFigure; cách tính là khóa quantile-method |  |
| lệnh | `\StatHasMetaF`, `\StatHasMetaT`, `\StatHasMetaTF` | không còn thông tin mô tả gắn vào dữ liệu |  |
| lệnh | `\StatIfExistF`, `\StatIfExistT`, `\StatIfExistTF`, `\StatIfTypeF`, `\StatIfTypeT`, `\StatIfTypeTF` | chưa khai hoặc sai loại thì lệnh tự báo lỗi |  |
| lệnh | `\StatInitEmpty` | khai thẳng với dữ liệu |  |
| lệnh | `\StatIsValidF`, `\StatIsValidT`, `\StatIsValidTF`, `\StatValidate` | dữ liệu được kiểm ngay khi khai |  |
| lệnh | `\StatRebuildCache` | trường tính khi được hỏi, không có bộ nhớ đệm cần dựng lại |  |
| lệnh | `\StatRename` | đặt đúng `id` ngay khi khai |  |
| lệnh | `\StatVersion`, `\StatVersionDate` | số phiên bản và ngày có trong tệp log của LaTeX |  |
| khóa | `start`, `start-angle` | hình quạt luôn bắt đầu từ phía trên |  |
| khóa | `target` | đổi tổng bằng cách nhân khi in trường `relative` |  |
| khóa | `type` | loại theo đối tượng được khai |  |
| khóa | `keys`, `src-id`, `target-id`, `force`, `old-id`, `ids`, `mode` | thao tác quản lí sổ, xem dòng của từng lệnh ở phần 1 |  |
| khóa | `prefix` | điểm trong TCFigure mang đúng `id` đã đặt |  |
| khóa | `overflow-mode` | phần còn lại luôn đọc ở trường Distribution.tail |  |
| khóa | `step` | phân phối đều dùng các số nguyên liên tiếp; bước khác thì biến đổi bằng `\ProbSolveRV{of, linear}` |  |
| khóa | `backend` | gói tự chọn cách tính, không để người viết chọn |  |
| khóa | `author`, `grade-level`, `notes`, `source`, `subtitle` | thông tin đề bài thuộc kiểu sách |  |
| khóa | `tolerance` | sai số do gói quản lí |  |
| giá trị | `exact`, `fp`, `l3fp` | gói tự chọn cách tính |  |

### `fasttrig`

| Loại | Đề nghị bỏ | Lý do hoặc cách khác | Bạn quyết |
| :--- | :--- | :--- | :--- |
| lệnh | `\TrigBuildTrueFalse`, `\TrigFormatShortAnswer`, `\TrigPrintTrueFalseItems` | đề thi thuộc kiểu sách (xem câu 4, mục 11 của bản chuẩn) |  |
| lệnh | `\TrigVersion`, `\TrigVersionDate` | số phiên bản và ngày có trong tệp log của LaTeX |  |
| khóa | `print` | muốn in thì gọi `\TrigPrint` |  |
| khóa | `var` | trong `expr` viết góc bằng x |  |
| khóa | `k-symbol` | số nguyên luôn viết k, nhiều họ thì k, l, m |  |
| khóa | `auto-domain` | điều kiện xác định luôn được xét, phần bị loại ở trường Equation.excluded |  |
| khóa | `type` | loại theo khóa đã nhập |  |
| khóa | `context` | trong TCFigure thì vẽ chung, ngoài thì ra hình riêng |  |
| khóa | `backend` | gói tự chọn cách tính, không để người viết chọn |  |
| khóa | `spiral` | cung quá một vòng tự vẽ thành đường xoắn |  |
| khóa | `prefix` | điểm trong TCFigure mang đúng `id` đã đặt |  |
| khóa | `domain`, `layout`, `mode` | đề thi thuộc kiểu sách |  |
| khóa | `show-levels` | thuộc đề thi của kiểu sách |  |
| khóa | `style` | cách trình bày lời giải thuộc kiểu sách |  |
| khóa | `sep` | dấu ngăn cách in theo `locale` |  |
| giá trị | `exact`, `fp` | gói tự chọn cách tính |  |
| trường | `var` | là khóa người viết đã nhập |  |
