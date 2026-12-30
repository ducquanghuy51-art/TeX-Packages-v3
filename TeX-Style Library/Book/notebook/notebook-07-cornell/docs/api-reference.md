# Tra cứu lệnh của `notebook-07-cornell`

Trang này chỉ ghi phần **riêng** của gói. Bìa, mục lục, chương, câu hỏi gợi nhớ (`BookCue`), tóm tắt cuối trang (`BookSummary`), đề kiểm tra… viết bằng lệnh chung `Book*`: xem [hợp đồng `Book*`](../../../../core/docs/contract.md). Vị trí từng tên trong mã: [`api-map.json`](api-map.json).

Mẫu dùng đủ mọi tên dưới đây: [`examples/showcase.tex`](../examples/showcase.tex).

## Tùy chọn

Đặt bằng `\cnsetup{...}`, đổi được giữa văn bản. Tùy chọn chung (`mode`, `theme`, `output`, `paper`, `locale`) đặt ở lớp `tsbook`.

| Tùy chọn | Giá trị | Ý nghĩa |
| :--- | :--- | :--- |
| `grid` | `dot`, `squared`, `ruled`, `none` | nền giấy |
| `grid-snap` | `true`, `false` | khoảng cách quanh hộp theo bước lưới 5 mm; mặc định `false` |
| `header`, `summary` | `true`, `false` | hiện đầu trang, vùng tóm tắt; mặc định `true` |
| `tabs` | `true`, `false` | nhãn chương ở mép trang; mặc định `true` |
| `cue-orphan-guard` | `true`, `false` | giữ thẻ ở cột gợi nhớ đi cùng dòng của nó; mặc định `true` |
| `index-formulas` | `true`, `false` | ghi mỗi `cnformulacard` vào bảng tra cứu; mặc định `false` |
| `export-anki` | `true`, `false` | xuất thẻ ghi nhớ ra `<tên tệp>-anki.csv`; mặc định `false` |

## Cột gợi nhớ

| Tên | Ý nghĩa |
| :--- | :--- |
| `\cncuetag{từ khóa}` | nhãn từ khóa, ghi vào bảng từ khóa |
| `\cncueflashcard[tag=..., id=...]{mặt trước}{mặt sau}` | thẻ ghi nhớ nhỏ, gom lại để in hoặc xuất Anki |

## Cột ghi chép

| Tên | Ý nghĩa |
| :--- | :--- |
| `\begin{cnformulacard}[mã]{tên}` | thẻ công thức có mã ở góc |
| `\cnformulasplit{công thức}{điều kiện}` | công thức bên trái, điều kiện bên phải |
| `\begin{cnformulacompare}[sidebyside]{tên}{nhãn trái}{nhãn phải}` | so sánh hai công thức, tách bằng `\tcblower`; `stack-on-narrow` thì xếp chồng khi cột hẹp |
| `\cnfillblank[rộng]{đáp án}` | chỗ điền; `mode=teacher` thì hiện đáp án |
| `\cnhandwritingspace[cao][nền]` | khung viết tay; mặc định `4cm`, `dot` |

## Khung vẽ và bảng biến thiên

| Tên | Ý nghĩa |
| :--- | :--- |
| `\cngraphsketchpad[width, height, axis, label]` | khung trống có lưới và trục để phác thảo |
| `\cngeopad[width, height, grid, label, setup, teacher-overlay, student-overlay]{TikZ}` | khung vẽ hình, gốc tọa độ ở giữa; hai khóa `overlay` thêm nét riêng cho từng bản |
| `\cngeosplit[...]{TikZ}{chữ}` | khung vẽ bên trái, chữ bên phải; nhận khóa của `\cngeopad` |
| `\cnvariationcard[title, x, signs, values, student-blank]` | bảng biến thiên: `x` là các mốc, `signs` là dấu trên từng khoảng, `values` là giá trị tại từng mốc; độ cao và mũi tên suy từ `signs`; bản học sinh để trống dấu, giá trị và mũi tên |

## Tờ tra cứu nhanh

| Tên | Ý nghĩa |
| :--- | :--- |
| `\begin{cncheatsheet}[cols, title, chapter-tag, rule, priority, card, scan, qr-url]` | trang riêng, 2 hoặc 3 cột |
| `\begin{cncsblock}[màu]{số}{tên}` | một khối trong tờ |
| `\cncsitem{nhãn}{công thức}` | một dòng nhãn và công thức |
| `\cncstable{cột}{nội dung}` | bảng nhỏ |
| `\cncsalert{chữ}` | dải cảnh báo |
| `\cncsbadge{core}`, `{vdc}`, `{trap}`, `{fast}` | thẻ: cốt lõi, vận dụng cao, hay sai, giải nhanh |
| `\cncspriority{1..3}` | số sao ưu tiên |
| `\cncskey{phím}`, `\cncskeyseq{phím, phím}` | phím máy tính, chuỗi phím |
| `\cncsdecisiontree{gốc}{điều kiện}{kết luận}{điều kiện}{kết luận}` | cây hai nhánh |
| `\cncsvisualpair{hình}{chữ}` | hình nhỏ cạnh chữ |
| `\cncsmicrograph{TikZ}` | khung đồ thị 1,8 × 1,2 cm có trục |
| `\cncscubiccurve{dấu a}{dấu Δ}` | dáng đồ thị bậc ba |
| `\cncsquarticcurve{dấu a}{dấu ab}` | dáng đồ thị trùng phương |
| `\cncsrationalcurve{dấu}` | dáng đồ thị bậc nhất trên bậc nhất: `+` đồng biến, `-` nghịch biến |
| `\cncsquadlinearcurve{dấu a}{dấu Δ}` | dáng đồ thị bậc hai trên bậc nhất |

## Cuối sách

| Tên | Ý nghĩa |
| :--- | :--- |
| `\begin{cnindextable}` | khung bảng tra cứu có ô theo dõi ba lần ôn, sang trang mới khi kết thúc |
| `\cnprintautoindex[filter=formula]` | các dòng đã ghi tự động; đặt trong `cnindextable` |
| `\cnprinttagindex` | bảng từ khóa của `\cncuetag` |
| `\cnprintflashcards[layout=duplex, chapter=all]` | in thẻ ghi nhớ để cắt; `layout=foldable` để gấp đôi, `chapter=current` chỉ lấy chương đang mở |
| `\cnbackcover{brand, tagline, price, isbn, website, qr-url}` | bìa sau |
