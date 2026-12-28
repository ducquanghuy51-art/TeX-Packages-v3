# Tra cứu lệnh của `exam-04-thpt`

Trang này chỉ ghi phần **riêng** của gói. Bìa, mục lục, chương, định lý, ví dụ, đề thi, câu hỏi, lời giải, bảng đáp án… viết bằng lệnh chung `Book*`: xem [hợp đồng `Book*`](../../../../core/docs/contract.md). Vị trí từng tên trong mã: [`api-map.json`](api-map.json).

Mẫu: [`examples/showcase.tex`](../examples/showcase.tex); riêng bìa áo ở [`tests/cases/jacket-long.tex`](../tests/cases/jacket-long.tex).

## Tùy chọn khi nạp

| Tùy chọn | Giá trị | Ý nghĩa |
| :--- | :--- | :--- |
| `theme` | `ocean`, `crimson`, `forest`, `monochrome` | bảng màu |
| `paper` | `19x27`, `a4` | khổ giấy |
| `output` | `screen`, `print` | bản in: bìa trắng, hai mặt, chừa gáy 8 mm, mở đề ở trang phải |
| `sides`, `openings` | `auto`, `one`/`two`; `auto`, `recto`/`any` | số mặt in; trang mở đề |
| `bindingoffset` | `auto` hoặc độ dài | phần chừa gáy |
| `accessibility` | `standard`, `enhanced` | `enhanced`: phương án xếp một cột, hình đặt dưới chữ |

## Đề thi

Đặt trong `BookExam`. Số liệu lấy từ `type`, `level` và đáp án của các `BookQuestion`.

| Tên | Ý nghĩa |
| :--- | :--- |
| `\vnthptprintanswersheet[đề]` | phiếu trả lời; bản giáo viên tô sẵn đáp án |
| `\vnthptprintmatrix[đề]` | bảng số câu theo mức độ |
| `\vnthptprintscorecard` | phiếu tự chấm và tự đánh giá |
| `\vnthptdrawsaqbox{đáp số}` | bốn ô ghi đáp số |

`[đề]` là số thứ tự của đề trong sách; bỏ trống là đề hiện tại. Phiếu đặt đầu đề cần dựng ít nhất hai lượt.

## Lời giải

| Tên | Ý nghĩa |
| :--- | :--- |
| `\begin{vnthpttfsol}` | giải thích từng ý của câu Đúng/Sai |
| `\vnthpttfitem{ý}{D hoặc S}{giải thích}` | một ý trong `vnthpttfsol` |
| `\vnthptscoring{0,5 điểm}` | điểm thành phần ở cuối dòng |
| `\vnthptconclusion{câu kết}` | dòng kết luận, không tách khỏi bước trước |
| `\begin{vnthptargumentblock}` | khối lập luận ngắn không ngắt trang |
| `\vnthptcasio{mẹo}` | mẹo máy tính cầm tay |

## Toán và hình

| Tên | Ý nghĩa |
| :--- | :--- |
| `\vnthptheva{x=1\\y=2}`, `\vnthpthoac{x=1\\x=2}` | hệ, tuyển |
| `\vnthptimmini[tỉ lệ]{chữ}{hình}` | chữ bên trái, hình bên phải |
| `\vnthptgraphic{mô tả}{hình}` | hình kèm mô tả cho trình đọc màn hình |
| `\vnthptmathtext{cách đọc}{công thức}` | công thức kèm cách đọc |
| `\vnthptdecorative{nội dung}` | phần trang trí, trình đọc màn hình bỏ qua |

## Bìa và thông tin xuất bản

Tên sách, tên phụ, tác giả, nơi phát hành và năm lấy từ `\BookSetup`.

| Tên | Ý nghĩa |
| :--- | :--- |
| `\vnthptsetbookcovertitle[cỡ]{tên}` | tên trên bìa, tự ngắt dòng bằng `\\` |
| `\vnthptsetbookseries{tủ sách}`, `\vnthptsetbookedition{ấn bản}` | dòng đầu và chân bìa |
| `\vnthptsetbookvolume{tập}{tổng số tập}{tên tập}` | số tập |
| `\vnthptsetbookbackcover{đầu đề}{lời giới thiệu}{các ý}` | chữ ở bìa sau |
| `\vnthptsetbookpublication{publisher, editor, design, isbn, rights, print-info, notice}` | thông tin ở trang xuất bản |
| `\vnthptmakebooktitlepage`, `\vnthptmakebookpublicationpage`, `\vnthptmakebookbackcover` | dựng trang tên sách, trang xuất bản, bìa sau |
| `\vnthptbookjacketlayout{spine=12mm, bleed=3mm}` | khổ bìa áo; đặt ở phần khai báo của một tệp riêng |
| `\vnthptsetbookspinetitle{tên}` | chữ ở gáy |
| `\vnthptmakebookjacket` | bìa trước, gáy, bìa sau trên một trang |

## `\vnthptsetup{...}`

| Khóa | Giá trị | Ý nghĩa |
| :--- | :--- | :--- |
| `density` | `balanced`, `compact`, `relaxed` | độ thưa của câu hỏi |
| `unit`, `hairline`, `rule`, `emphasis`, `column-gap` | độ dài | đơn vị khoảng cách, độ dày nét, khoảng giữa cột |
| `scorecard-notes` | `true`, `false` | phiếu tự đánh giá cả trang hay chỉ phần tự chấm |
| `tf-label-style` | `plain`, `softbadge` | nhãn ý trong `vnthpttfsol` |
| `omr-cell-size`, `omr-mark-size` | độ dài | ô ghi và vòng tô trên phiếu |
| `title-size`, `section-size`, `label-size`, `meta-size`, `navigation-size` | số, từ 8 | cỡ chữ; mỗi khóa có `...-leading` đi kèm |
| `accessibility` | `standard`, `enhanced` | như tùy chọn khi nạp; chỉ đặt ở phần khai báo |
