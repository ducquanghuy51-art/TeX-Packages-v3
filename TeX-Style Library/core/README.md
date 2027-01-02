# Lõi `tsbook`

Một văn bản viết bằng `Book*`, đổi gói style bằng một khóa. Danh sách lệnh và khóa: [`docs/contract.md`](docs/contract.md), sinh từ [`../contract.toml`](../contract.toml).

```latex
\documentclass[style=none, mode=teacher]{tsbook}
\BookSetup{title={Giải tích}, author={Nhóm biên soạn}}
\begin{document}
\BookChapter[label=ch:gh]{Giới hạn}
\begin{BookExample}[title={Dạng 0/0}, label=ex:1] ... \end{BookExample}
Xem \BookRef{ex:1}.
\end{document}
```

`style=none` là bản vẽ dự phòng của lõi. 14 gói đã nối; tên có dạng `<loại>-<số>-<đặc điểm>`, liệt kê ở [bảng gói](../README.md#các-gói).

| Tệp | Vai trò |
| :--- | :--- |
| `tsbook.cls` | tách tùy chọn, đọc `tsstyle-<id>.def`, nạp lớp nền, gói và adapter |
| `modules/tsengine.sty` | dừng nếu không chạy bằng LuaLaTeX; chỗ kiểm duy nhất |
| `modules/tsfonts.sty`, `def/tutsmath*.fd` | `\ts@setmainfont`… khai phông chữ; bộ phông cho `\mathrm`, `\mathsf`, `\mathtt` chỉ nạp khi công thức dùng |
| `modules/tsoptions.sty` | bảy tùy chọn chung cho mọi gói; nạp `tsengine` |
| `modules/tsbook-keys.sty` | đọc và kiểm khóa |
| `modules/tsbook-locale.sty`, `def/tslocale-*.def` | nhãn theo ngôn ngữ |
| `modules/tsbook-semantics.sty` | số, nhãn, tham chiếu, chữ ký `.sig` |
| `modules/tsbook-exercises.sty` | câu hỏi, phương án, kho lời giải và đáp án |
| `modules/tsbook-enrich.sty`, `modules/tsbook-index.lua` | nguồn, điểm, bước, bảng; chỉ mục xếp theo chữ Việt |
| `modules/tsbook-components.sty` | sinh lệnh `Book*`, nối với cách vẽ |
| `modules/tsbook-fallback.sty` | bản vẽ dự phòng |

## Viết adapter

`src/def/tsstyle-<id>.def` của gói:

```latex
\BookDeclareStyle{demo}{class=book, class-options={\BookPaper}, package=demo,
  package-options={shortnames=false}, forward={theme,output,paper,fonts,draft}, adapter=demo-adapter, defaults={theme=blue}}
```

`src/modules/demo-adapter.sty` khai cách vẽ:

```latex
\BookSyncCounter{example}{demoexample}   % gói tự cộng bộ đếm; [exact] nếu gói không tự cộng
\BookDeclareRenderer{example}{\begin{demoexample}{\BookValue{title}}}{\end{demoexample}}
\BookDeclareRenderer[ignores={title}]{note}{\demonote{#1}}
\BookDeclareText{vi}{example}{VÍ DỤ}
```

Cách vẽ của lệnh dạng `inline` (`term`, `key`) nhận chữ ở `#1` và phải tự đóng nhóm khi đổi phông, màu; `\BookValue` lúc đó là của khối bao ngoài.

Cách vẽ của dạng `pair` nhận hai nội dung ở `#1`, `#2`: `sidefigure` là chữ và hình, mỗi thứ chỉ được dùng một lần; `explain` là công thức chưa có dấu đô la và lý do, lý do trống thì công thức chiếm cả dòng, công thức không vừa cột thì lý do xuống dưới. Mã chạy trong nhóm: thiết lập cần cho đoạn văn kế tiếp thì đặt sau `\aftergroup`. `width` trống nghĩa là theo mặc định của gói.

Cách vẽ của dạng `field` (`blank`) nhận đáp án ở `#1`, chạy trong một hộp ngang ở chế độ chữ, kể cả khi lệnh đứng trong công thức. Gọi `\BookSetBlank` trước, rồi vẽ ô hay nét rộng `\BookBlankWidth` và đặt `\usebox\BookBlankBox` vào; đừng in thẳng `#1`, vì bản học sinh không được thấy.

Cách vẽ của `score` nhận số không dấu ở `#1`; `\BookIfDeductionTF` cho biết đó là mức trừ. `step` nhận nội dung ở `#1`, số thứ tự ở `\BookValue{number}`; khung riêng của gói chứa `\BookStep` thì gọi `\BookOpenSteps` ngay sau khi mở nhóm: bên trong đếm từ 1, đóng khung thì bên ngoài đếm tiếp. `table` nhận các hàng ở `#1`, hàng cuối luôn có `\\`:

```latex
\BookDeclareRenderer{table}{\BookStyleTableHead{\textbf{##1}}% mã bọc mỗi ô của hàng đầu
  \BookTabular{@{}}{@{}}{\toprule \BookIfValueTF{head}{\BookTableHead\\\midrule}{} #1\bottomrule}}
```

`printindex` gọi `\BookMapIndex{mã khi sang chữ cái, nhận chữ cái}{mã một mục}`; mã một mục nhận cấp, mục, các trang, mục cần xem. Kiểu không vẽ `extend`, `explore`, `similar`, `biography` thì lõi mượn khung `concept`, tên khối đi vào `\BookValue{title}`.

| Lệnh | Việc |
| :--- | :--- |
| `\BookValue{khóa}` | giá trị đã đọc; thêm `number` (số đầy đủ), `index` (số thứ tự), `state` (phương án: `true`, `false`, trống khi không được lộ) |
| `\BookIfValueTF`, `\BookIfTrueTF`, `\BookCase` | rẽ nhánh theo giá trị |
| `\BookName`, `\BookTitleOrName`, `\BookText{khóa}` | nhãn theo ngôn ngữ |
| `\BookOption{khóa}`, `\BookOnOption{khóa}{mã}` | đọc tùy chọn chung; chạy mã khi tùy chọn đổi |
| `\BookWithValue{khóa}{mã}` | chạy `mã{<giá trị>}`, cho lệnh của gói cất hay đo tham số trước khi in |
| `\BookIfFitsTF{bề rộng}{nội dung}{vừa}{không vừa}` | nội dung viết trên một dòng có vừa không; nội dung được dựng thử nên không chứa nhãn hay bộ đếm |
| `\BookSetBlank{bề rộng mặc định}{lề}{đáp án}` | đặt `\BookBlankWidth` (theo `width`, nới khi đáp án cộng lề dài hơn) và hộp `\BookBlankBox`; không được lộ đáp án thì hộp rỗng nhưng giữ kích thước |
| `\BookValue{owner}` | trong cách vẽ `solution`: `example` hoặc `question` |
| `\BookPlaceChoice[<thụt trái>]{<số cột tối đa>}{<nhãn>}{<nội dung>}` | gom phương án rồi xếp 4, 2 hay 1 cột theo phương án dài nhất |
| `\BookAwaitObjectives{mã}`, `\BookIfAwaitingTF` | gọi trong cách vẽ `chapter` khi trang mở chương có khung mục tiêu: `mã` (vẽ trang) chạy sau `BookObjectives` đứng ngay sau tên chương, hoặc chạy ngay nếu không có; cách vẽ `objectives` hỏi `\BookIfAwaitingTF` để biết có đang chờ |
| `\BookOpenSet{tên}` | mở khối bài riêng của gói (ngoài `BookExercise`): `BookQuestion` bên trong đếm lại từ 1, lời giải gom dưới tên này |
| `\BookMapSolutions`, `\BookMapAnswers` | duyệt kho lời giải, đáp án |

**Hình của TeX-Compute:** gói đặt `src/def/tctheme-<id>.code.tex` cùng tên với style; `tsbook` tự chọn theme này khi có gói compute được nạp, và `\TCTheme` trong văn bản vẫn được ưu tiên. Màu khai dạng `{named}{<màu của gói>}` thì hình theo đúng bảng màu và màu chương đang dùng. Độ dày nét phải là số đo đã khai triển (xem `tctheme-calcet`).

Trong `tsstyle`: `foreign=drop` khi lớp của gói báo lỗi với tùy chọn lạ; `forward` liệt kê tùy chọn chung chuyển nguyên tên cho gói. `mode` và `locale` chỉ chuyển khi chính gói phải xử lý, còn lại adapter lo qua lõi.

## Tùy chọn chung ở gói gốc

Dùng thẳng gói gốc cũng nhận bảy tên chung: `mode`, `output`, `theme`, `locale`, `paper`, `fonts`, `draft`.

```latex
\documentclass[output=print, locale=vi]{university-09-calculus}
\usepackage[mode=teacher, paper=b5]{exam-05-olympiad}
```

Tệp điểm vào của gói khai giá trị mình có, giá trị đầu là mặc định, rồi đọc ra dùng:

```latex
\RequirePackage{tsoptions}
\BookPackageOptions{mode={student,teacher}, output={screen}, theme={navy,crimson},
  locale={vi}, paper={a4,b5}, fonts={free}, draft={false}}
\edef\my@theme{\BookPackageOption{theme}}
\BookIfPackageOptionTF{mode}{teacher}{\my@solutionstrue}{}
```

- Đặt trước khi đọc tùy chọn riêng của gói: bảy tên chung được lấy khỏi danh sách, bộ đọc riêng không thấy chúng.
- Giá trị không khai thì gói cảnh báo rồi giữ mặc định. `theme=default` và `paper=auto` luôn chỉ giá trị đầu.
- Gói được thêm giá trị riêng cho `mode` và `paper` (`inline`, `19x27`), và `output=auto` khi mặc định không trùng hẳn `screen` hay `print`. `theme` phải khớp `[theme] names` trong `package.toml`.
- `tools/check.py fast` kiểm phần khai này; CI thử đủ mọi cặp với từng gói.

Thành phần không khai thì dùng bản dự phòng, và log liệt kê các thành phần đó.

## Giới hạn

- `BookSolution` gom thân môi trường, nên không chứa được mã nguyên văn.
- Hình, định lý có đánh số đặt trong lời giải bị ẩn thì không được đếm: số phía sau có thể khác giữa bản học sinh và bản giáo viên.
- Số phương trình vẫn do lớp nền đếm.
