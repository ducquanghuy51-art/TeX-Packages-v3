# Phụ lục C. Kiểu sách: lệnh chung và lệnh riêng

## Lệnh chung `Book*`

27 lệnh, mỗi lệnh một mẫu. Khóa có trong mẫu: 25 / 64. Giá trị có trong mẫu: 7 / 29.

| Lệnh | Khóa | Giá trị | Minh họa |
| :--- | :--- | :--- | :--- |
| `BookCover` | `title` |  | có |
| `BookCover` | `subtitle` |  | có |
| `BookCover` | `author` |  | có |
| `BookCover` | `publisher` |  | **chưa** |
| `BookCover` | `year` |  | có |
| `BookToc` | `title` |  | **chưa** |
| `BookChapter` | `short` |  | có |
| `BookChapter` | `number` |  | **chưa** |
| `BookChapter` | `label` |  | **chưa** |
| `BookChapter` | `intro` |  | có |
| `BookChapter` | `image` |  | **chưa** |
| `BookSection` | `short` |  | **chưa** |
| `BookSection` | `number` |  | **chưa** |
| `BookSection` | `label` |  | **chưa** |
| `BookSection` | `intro` |  | có |
| `BookSubsection` | `short` |  | **chưa** |
| `BookSubsection` | `number` |  | **chưa** |
| `BookSubsection` | `label` |  | **chưa** |
| `BookRef` | `form` | `full` (chưa), `number`, `page` | có |
| `BookObjectives` | `title` |  | **chưa** |
| `BookSummary` | `title` |  | **chưa** |
| `BookDefinition` | `title` |  | có |
| `BookDefinition` | `number` |  | **chưa** |
| `BookDefinition` | `label` |  | **chưa** |
| `BookTheorem` | `kind` | `theorem` (chưa), `lemma` (chưa), `proposition` (chưa), `corollary`, `property` (chưa), `rule` (chưa) | có |
| `BookTheorem` | `title` |  | có |
| `BookTheorem` | `number` |  | **chưa** |
| `BookTheorem` | `label` |  | **chưa** |
| `BookProof` | `title` |  | **chưa** |
| `BookConcept` | `title` |  | có |
| `BookExample` | `title` |  | có |
| `BookExample` | `number` |  | **chưa** |
| `BookExample` | `label` |  | **chưa** |
| `BookNote` | `kind` | `note` (chưa), `tip`, `warning` | có |
| `BookNote` | `title` |  | **chưa** |
| `BookFigure` | `caption` |  | có |
| `BookFigure` | `place` | `text` (chưa), `margin` (chưa), `wide` (chưa) | **chưa** |
| `BookFigure` | `number` |  | **chưa** |
| `BookFigure` | `label` |  | **chưa** |
| `BookExercise` | `title` |  | có |
| `BookExercise` | `lead` |  | có |
| `BookExercise` | `resume` |  | **chưa** |
| `BookExercise` | `number` |  | **chưa** |
| `BookExercise` | `label` |  | **chưa** |
| `BookQuestion` | `type` | `open` (chưa), `mcq` (chưa), `tf` (chưa), `short` (chưa), `essay` (chưa) | **chưa** |
| `BookQuestion` | `title` |  | có |
| `BookQuestion` | `marks` |  | có |
| `BookQuestion` | `level` | `none` (chưa), `recall` (chưa), `understand` (chưa), `apply`, `advanced` (chưa) | có |
| `BookQuestion` | `number` |  | **chưa** |
| `BookQuestion` | `label` |  | **chưa** |
| `BookParts` | không có khóa |  | có |
| `BookSolution` | `title` |  | **chưa** |
| `BookSolution` | `show` | `auto` (chưa), `inline`, `end` (chưa), `hide` (chưa) | có |
| `BookHint` | `title` |  | **chưa** |
| `BookAnswer` | không có khóa |  | có |
| `BookPrintSolutions` | `title` |  | **chưa** |
| `BookExam` | `title` |  | có |
| `BookExam` | `code` |  | có |
| `BookExam` | `time` |  | có |
| `BookExam` | `marks` |  | có |
| `BookExam` | `number` |  | **chưa** |
| `BookExam` | `label` |  | **chưa** |
| `BookChoice` | `correct` |  | **chưa** |
| `BookPrintAnswers` | `title` |  | **chưa** |
| `BookCue` | `title` |  | **chưa** |
| `BookRecall` | `title` |  | **chưa** |

## Lệnh riêng của từng kiểu

Web chỉ có bảng chữ cho phần này, chưa có hình của lệnh nào.

| Kiểu | Lệnh riêng có tài liệu | Có trong showcase PDF | Tên ngoài tài liệu |
| :--- | :--- | :--- | :--- |
| university-01-stewart | 36 | 36 | 22 |
| school-02-pearson-pure | 18 | 18 | 11 |
| solution-03-thpt | 43 | 43 | 18 |
| exam-04-thpt | 28 | 25 | 19 |
| exam-05-olympiad | 29 | 29 | 20 |
| topic-06-olympiad | 48 | 48 | 29 |
| notebook-07-cornell | 32 | 32 | 13 |
| university-08-physics | 12 | 12 | 17 |
| university-09-calculus | 30 | 30 | 23 |
| school-10-alevel-pure | 25 | 25 | 16 |
| school-11-ib-physics | 44 | 44 | 17 |
| school-12-igcse-math | 35 | 31 | 11 |
| school-13-secondary-math | 32 | 31 | 6 |
| school-14-igcse-topics | 41 | 41 | 19 |
| Cộng | 453 | 445 | 241 |

### `university-01-stewart`

| Lệnh | Cách viết | Ý nghĩa | Có trong showcase PDF |
| :--- | :--- | :--- | :--- |
| `stdiscovery` | `\begin{stdiscovery}{tên}` | hộp khám phá; không ngắt trang | có |
| `\stformula` | `\stformula[nhãn]{số hoặc auto}{công thức}` | công thức đóng khung, có số; `auto` là tự đánh số | có |
| `\stbiobox` | `\stbiobox{tên}{năm}{đóng góp}` | hộp tiểu sử ở cột lề; đặt trong đoạn văn, không đặt trong hộp khác | có |
| `\stsolstep` | `\stsolstep{tên bước}` | tên bước, luôn đi cùng dòng sau | có |
| `\stexplain` | `\stexplain[khóa]{công thức}{lý do}` | một dòng biến đổi, lý do ở cột phải | có |
| `\sttwocolsol` | `\sttwocolsol[tên cột phải][khóa]{bài làm}{phân tích}` | hai cột: bài làm và phân tích | có |
| `\stconclusion` | `\stconclusion{chữ}` | dòng "Kết luận", không tách khỏi dòng trước | có |
| `\stresult` | `\stresult{tính toán}{kết luận}` | bước tính cuối và kết luận trong một khối không ngắt trang | có |
| `\stpractice` | `\stpractice{đề}{đáp số}` | bài luyện tương tự, đặt cuối `BookExample`; đáp số in ở mọi chế độ | có |
| `ststrategy` | `\begin{ststrategy}{tên}` | phương pháp từng bước; mỗi bước là `\ststep{số}{tên bước}{nội dung}` | có |
| `stpitfall` | `\begin{stpitfall}{tên}` | sai lầm thường gặp | có |
| `\stcompare` | `\stcompare{sai}{đúng}` | một cặp trong `stpitfall`, lặp lại được | có |
| `\stwhy` | `\stwhy{chữ}` | giải thích trong `stpitfall` | có |
| `sttip` | `\begin{sttip}{tên}` | mẹo giải nhanh | có |
| `\sttipitem` | `\sttipitem{điều kiện}{công thức}` | một dòng trong `sttip` | có |
| `\sttipcasio` | `\sttipcasio{phím}{ghi chú}` | cách bấm máy trong `sttip` | có |
| `\stkey` | `\stkey{chữ}` | một phím máy tính | có |
| `stmodeling` | `\begin{stmodeling}[linhvuc=...]{tên}` | bài mô hình hóa; lĩnh vực `Kinh tế` (mặc định), `Vật lý`, `Sinh học`, `Kỹ thuật` quyết định màu và nhãn | có |
| `\stmodelphase` | `\stmodelphase{số}{tên}` | một giai đoạn trong `stmodeling` | có |
| `stproject` | `\begin{stproject}[nhãn]{tên}` | dự án, có dòng trong mục lục | có |
| `\stprojfig` | `\stprojfig[cao]{mã TikZ}{chú thích}` | hình của dự án, gốc tọa độ ở tâm khung; cao mặc định `4.6cm` | có |
| `stprojq` | `\begin{stprojq}` | danh sách câu hỏi của dự án, mỗi câu là một `\item` | có |
| `\stbbt` | `\stbbt[khóa]{mốc x}{dấu}{giá trị}` | bảng tổng quát: $n$ mốc, $n-1$ dấu, $n$ giá trị, ngăn bằng dấu phẩy | có |
| `\stbbtquad` | `\stbbtquad[khóa]{x0}{y0}` | hàm bậc hai | có |
| `\stbbtcubic` | `\stbbtcubic[khóa]{x1}{x2}{y1}{y2}` | hàm bậc ba có hai cực trị | có |
| `\stbbtquartic` | `\stbbtquartic[khóa]{x1}{x2}{x3}{y1}{y2}{y3}` | hàm bậc bốn có ba cực trị | có |
| `stgraph` | `\begin{stgraph}[xmin=, xmax=, ymin=, ymax=, unit=, ticks=]` | hệ trục có lưới; bên trong là mã TikZ | có |
| `\stimmini` | `\stimmini[ratio=, align=, gap=]{chữ}{hình}` | chữ bên trái, hình bên phải; `align` nhận `auto`, `t`, `c`, `b` | có |
| `\stexpart` | `\stexpart{nhãn}{tên}{lời dẫn}` | thanh chia phần trong `BookExercise` | có |
| `\sticon` | `\sticon[tỉ lệ]{tên}` | biểu tượng loại bài: `graph`, `cas`, `real` | có |
| `\sticonlegend` | `\sticonlegend` | dòng chú giải ba biểu tượng | có |
| `stchapterreview` | `\begin{stchapterreview}[lời dẫn]` | trang tự kiểm tra cuối chương, sang trang mới | có |
| `\stconcept` | `\stconcept{câu hỏi}{trả lời}` | một khái niệm | có |
| `\stcformula` | `\stcformula{tên}{công thức}` | một công thức | có |
| `\stmindmap` | `\stmindmap{tâm}{tên 1}{ý 1}…{tên 4}{ý 4}` | sơ đồ bốn nhánh, đặt cuối `stchapterreview` | có |
| `\stmmitem` | `\stmmitem{chữ}` | một ý trong nhánh | có |

Tên có trong `api-map.json` nhưng không có dòng riêng trong tài liệu (phần lớn là lệnh LaTeX được định nghĩa lại): `addcontentsline`, `baselinestretch`, `footrule`, `footrulewidth`, `headrule`, `headrulewidth`, `label`, `numberline`, `tableofcontents`, `theHequation`, `theHstex`, `theHstformula`, `theHstq`, `theHstthm`, `theequation`, `thestchapterid`, `thestex`, `thestformula`, `thestq`, `thestsectionid`, `thestthm`, `write`.

### `school-02-pearson-pure`

| Lệnh | Cách viết | Ý nghĩa | Có trong showcase PDF |
| :--- | :--- | :--- | :--- |
| `\cpprior` | `\cpprior{nội dung}` | thẻ kiểm tra kiến thức cũ ở trang mở chương; đặt **trước** `\BookChapter`, chỉ dùng cho chương đó | có |
| `\cplink` | `\cplink{nơi đến}` | mũi tên phải sát lề, cuối dòng: chỉ tới mục học | có |
| `\cpback` | `\cpback{nơi học}` | mũi tên trái trên dòng riêng sát lề: chỉ về kiến thức cũ | có |
| `cplinks` | `\begin{cplinks}[vị trí][rộng]` | liên hệ với kiến thức khác | có |
| `cpnotation` | `\begin{cpnotation}[vị trí][rộng]` | giải thích ký hiệu | có |
| `cpproblemsolving` | `\begin{cpproblemsolving}[vị trí][rộng]` | cách nghĩ khi giải toán | có |
| `cpcallout` | `\begin{cpcallout}[vị trí]{nhãn}[rộng]` | khung có nhãn tự đặt | có |
| `\cpsidebyside` | `\cpsidebyside[rộng trái]{chữ}{nhãn}{nội dung khung}` | chữ bên trái, khung nhắc bên phải | có |
| `cpchallenge` | `\begin{cpchallenge}[nhãn]` | hộp thử thách màu tím | có |
| `\cpexstep` | `\cpexstep{công thức}{chú thích}` | một dòng tính, nối bằng nét có chấm tới khung chú thích; chú thích trống thì dòng rộng hết khung | có |
| `\cpexstepcont` | `\cpexstepcont{công thức}{chú thích}` | như trên, sát dòng trước | có |
| `\cpextextstep` | `\cpextextstep{chữ}{chú thích}` | dòng chữ thường | có |
| `cpexmethodblock` | `\begin{cpexmethodblock}{tên}` | một cách giải, có thanh tên | có |
| `cpexmethodpair` | `\begin{cpexmethodpair}` | hai cách giải đặt cạnh nhau | có |
| `\cpexmethodnext` | `\cpexmethodnext` | ngăn hai cách trong `cpexmethodpair` | có |
| `\cptag` | `\cptag{chữ}` | huy hiệu ở lề, ngang số câu: `P` (giải quyết vấn đề), `E` (dạng đề thi), `E/P`; đặt **trước** `BookQuestion` | có |
| `\cpnocalc` | `\cpnocalc` | biển không dùng máy tính | có |
| `\cptasks` | `\cptasks[cột]{\task … \task …}` | ý nhỏ a, b, c xếp nhiều cột, mặc định 3 | có |

Tên có trong `api-map.json` nhưng không có dòng riêng trong tài liệu (phần lớn là lệnh LaTeX được định nghĩa lại): `chaptermark`, `familydefault`, `footrulewidth`, `headrulewidth`, `makelabel`, `sectionmark`, `tcthemenext`, `thechapter`, `thecpexample`, `thecpexercise`, `thesection`.

### `solution-03-thpt`

| Lệnh | Cách viết | Ý nghĩa | Có trong showcase PDF |
| :--- | :--- | :--- | :--- |
| `\smstep` | `\smstep{số}{tên}{nội dung}` | một bước trên trục mốc | có |
| `\smexplain` | `\smexplain{công thức}{lý do}` | công thức bên trái, lý do bên phải | có |
| `\smexplainwide` | `\smexplainwide{công thức}{lý do}` | công thức dài hoặc nhiều dòng, lý do ở dưới | có |
| `\smconc` | `\smconc{ý}{Đ hoặc S}{lý do}` | dòng kết luận một ý đúng sai | có |
| `smtwoways` | `\begin{smtwoways}{cách 1}{cách 2}` | hai cách giải cạnh nhau | có |
| `\smwaybreak` | `\smwaybreak` | ngăn hai cách trong `smtwoways` | có |
| `\smimmini` | `\smimmini[rộng]{lời giải}{hình}` | lời giải bên trái, hình bên phải; rộng là tỉ lệ của hình, hoặc `small`, `medium`, `wide` | có |
| `smtfsolution` | `\begin{smtfsolution}` | đủ bốn ý; tự in dải tổng kết và quy tắc tính điểm | có |
| `\smtfitem` | `\smtfitem{a)}{mệnh đề}{Đ hoặc S}{chứng minh}` | một ý | có |
| `\smtfstep` | `\smtfstep{số}{tên}` | bước nhỏ trong chứng minh | có |
| `\smtfwhy` | `\smtfwhy{chữ}` | lý do đúng hoặc chỗ sai, tự chọn theo ý | có |
| `\smphase` | `\smphase{1, 2 hoặc 3}{tên}{nội dung}` | một giai đoạn, mỗi giai đoạn một màu | có |
| `\smcheck` | `\smcheck{nội dung}` | hộp kiểm tra độ hợp lý | có |
| `\smplaus` | `\smplaus{đại lượng}{giá trị}{cách ước lượng}{ok hoặc no}` | một dòng trong `\smcheck` | có |
| `\smscore` | `\smscore{điểm}` | huy hiệu điểm; số âm là điểm trừ | có |
| `\smtotalscore` | `\smtotalscore{điểm}` | tổng điểm | có |
| `smrubric` | `\begin{smrubric}[tên]{tổng}` | bảng barem, tự kiểm tổng các mốc | có |
| `\smrubrichead` | `\smrubrichead{tên nhóm}` | đầu nhóm | có |
| `\smrubricitem` | `\smrubricitem{điểm}{tiêu chí}` | một mốc điểm | có |
| `\smrubricdeduct` | `\smrubricdeduct{điểm}{lý do}` | một mức trừ | có |
| `smfasttip` | `\begin{smfasttip}[time=...]{tên}` | hộp mẹo giải nhanh | có |
| `\smformula` | `\smformula{công thức}` | công thức nổi bật trong dòng | có |
| `\smopt` | `\smopt{chữ cái}{lý do}{ok hoặc no}` | thử một phương án | có |
| `smcasio` | `\begin{smcasio}{tên}` | quy trình bấm máy | có |
| `\smcstep` | `\smcstep{số}{nội dung}` | một bước bấm | có |
| `\smkey` | `\smkey{chữ}`, `\smshift{chữ}`, `\smalpha{chữ}` | phím thường, phím màu SHIFT, phím màu ALPHA | có |
| `\smshift` | `\smkey{chữ}`, `\smshift{chữ}`, `\smalpha{chữ}` | phím thường, phím màu SHIFT, phím màu ALPHA | có |
| `\smalpha` | `\smkey{chữ}`, `\smshift{chữ}`, `\smalpha{chữ}` | phím thường, phím màu SHIFT, phím màu ALPHA | có |
| `\smthen` | `\smthen` | mũi tên nối hai thao tác | có |
| `\smscreen` | `\smscreen{nhập}{kết quả}` | màn hình máy tính | có |
| `smtrap` | `\begin{smtrap}{tên}` | hộp bẫy mất điểm | có |
| `\smwrong` | `\smwrong[điểm trừ]{chữ}`, `\smright{chữ}` | cách làm sai, cách làm chuẩn | có |
| `\smright` | `\smwrong[điểm trừ]{chữ}`, `\smright{chữ}` | cách làm sai, cách làm chuẩn | có |
| `smextend` | `\begin{smextend}{tên}` | hộp mở rộng | có |
| `\smgeneral` | `\smgeneral[nhãn]{công thức}` | công thức tổng quát | có |
| `\smsimilar` | `\smsimilar{đề}{đáp số}` | bài tự luyện | có |
| `\smaxes` | `\smaxes{xmin}{xmax}{ymin}{ymax}` | hệ trục, trong `tikzpicture` | có |
| `\smplot` | `\smplot[màu]{từ}{đến}{biểu thức theo \x}` | một nhánh đồ thị | có |
| `\smhl` | `\smhl{(điểm)}` | chấm nổi bật | có |
| `\smnote` | `\smnote[rộng]{(đích)}{(chỗ đặt)}{chữ}` | chú thích có mũi tên | có |
| `\smbbt` | `\smbbt[tên hàm, asym={…}, zero={…}]{mốc x}{dấu}{giá trị}` | bảng biến thiên; `asym` là số thứ tự mốc có tiệm cận, mỗi tiệm cận cần hai giá trị | có |
| `smexamreport` | `\begin{smexamreport}[nb=, th=, vd=, vdc=, time=]` | số câu theo mức độ và thời gian (phút); tự chia thời gian | có |
| `\smstrategy` | `\smstrategy{điểm}{lời khuyên}` | thẻ chiến lược, tối đa ba thẻ | có |

Tên có trong `api-map.json` nhưng không có dòng riêng trong tài liệu (phần lớn là lệnh LaTeX được định nghĩa lại): `Needspace`, `csname`, `footnotesize`, `footrule`, `footrulewidth`, `headrule`, `headrulewidth`, `normalsize`, `rmdefault`, `scriptsize`, `sfdefault`, `small`, `theHequation`, `theHsection`, `theequation`, `thesection`, `tiny`, `ttdefault`.

### `exam-04-thpt`

| Lệnh | Cách viết | Ý nghĩa | Có trong showcase PDF |
| :--- | :--- | :--- | :--- |
| `\vnthptprintanswersheet` | `\vnthptprintanswersheet[đề]` | phiếu trả lời; bản giáo viên tô sẵn đáp án | có |
| `\vnthptprintmatrix` | `\vnthptprintmatrix[đề]` | bảng số câu theo mức độ | có |
| `\vnthptprintscorecard` | `\vnthptprintscorecard` | phiếu tự chấm và tự đánh giá | có |
| `\vnthptdrawsaqbox` | `\vnthptdrawsaqbox{đáp số}` | bốn ô ghi đáp số | có |
| `vnthpttfsol` | `\begin{vnthpttfsol}` | giải thích từng ý của câu Đúng/Sai | có |
| `\vnthpttfitem` | `\vnthpttfitem{ý}{D hoặc S}{giải thích}` | một ý trong `vnthpttfsol` | có |
| `\vnthptscoring` | `\vnthptscoring{0,5 điểm}` | điểm thành phần ở cuối dòng | có |
| `\vnthptconclusion` | `\vnthptconclusion{câu kết}` | dòng kết luận, không tách khỏi bước trước | có |
| `vnthptargumentblock` | `\begin{vnthptargumentblock}` | khối lập luận ngắn không ngắt trang | có |
| `\vnthptcasio` | `\vnthptcasio{mẹo}` | mẹo máy tính cầm tay | có |
| `\vnthptheva` | `\vnthptheva{x=1\\y=2}`, `\vnthpthoac{x=1\\x=2}` | hệ, tuyển | có |
| `\vnthpthoac` | `\vnthptheva{x=1\\y=2}`, `\vnthpthoac{x=1\\x=2}` | hệ, tuyển | có |
| `\vnthptimmini` | `\vnthptimmini[tỉ lệ]{chữ}{hình}` | chữ bên trái, hình bên phải | có |
| `\vnthptgraphic` | `\vnthptgraphic{mô tả}{hình}` | hình kèm mô tả cho trình đọc màn hình | có |
| `\vnthptmathtext` | `\vnthptmathtext{cách đọc}{công thức}` | công thức kèm cách đọc | có |
| `\vnthptdecorative` | `\vnthptdecorative{nội dung}` | phần trang trí, trình đọc màn hình bỏ qua | có |
| `\vnthptsetbookcovertitle` | `\vnthptsetbookcovertitle[cỡ]{tên}` | tên trên bìa, tự ngắt dòng bằng `\\` | có |
| `\vnthptsetbookseries` | `\vnthptsetbookseries{tủ sách}`, `\vnthptsetbookedition{ấn bản}` | dòng đầu và chân bìa | có |
| `\vnthptsetbookedition` | `\vnthptsetbookseries{tủ sách}`, `\vnthptsetbookedition{ấn bản}` | dòng đầu và chân bìa | có |
| `\vnthptsetbookvolume` | `\vnthptsetbookvolume{tập}{tổng số tập}{tên tập}` | số tập | có |
| `\vnthptsetbookbackcover` | `\vnthptsetbookbackcover{đầu đề}{lời giới thiệu}{các ý}` | chữ ở bìa sau | có |
| `\vnthptsetbookpublication` | `\vnthptsetbookpublication{publisher, editor, design, isbn, rights, print-info, notice}` | thông tin ở trang xuất bản | có |
| `\vnthptmakebooktitlepage` | `\vnthptmakebooktitlepage`, `\vnthptmakebookpublicationpage`, `\vnthptmakebookbackcover` | dựng trang tên sách, trang xuất bản, bìa sau | có |
| `\vnthptmakebookpublicationpage` | `\vnthptmakebooktitlepage`, `\vnthptmakebookpublicationpage`, `\vnthptmakebookbackcover` | dựng trang tên sách, trang xuất bản, bìa sau | có |
| `\vnthptmakebookbackcover` | `\vnthptmakebooktitlepage`, `\vnthptmakebookpublicationpage`, `\vnthptmakebookbackcover` | dựng trang tên sách, trang xuất bản, bìa sau | có |
| `\vnthptbookjacketlayout` | `\vnthptbookjacketlayout{spine=12mm, bleed=3mm}` | khổ bìa áo; đặt ở phần khai báo của một tệp riêng | **chưa** |
| `\vnthptsetbookspinetitle` | `\vnthptsetbookspinetitle{tên}` | chữ ở gáy | **chưa** |
| `\vnthptmakebookjacket` | `\vnthptmakebookjacket` | bìa trước, gáy, bìa sau trên một trang | **chưa** |

Tên có trong `api-map.json` nhưng không có dòng riêng trong tài liệu (phần lớn là lệnh LaTeX được định nghĩa lại): `arraystretch`, `cleardoublepage`, `contentsname`, `footrulewidth`, `headrule`, `headrulewidth`, `partmark`, `partname`, `tableofcontents`, `theHchapter`, `theHsection`, `theHvnthptexamcount`, `theHvnthptpartinexam`, `theHvnthptquestion`, `thechapter`, `thepart`, `thesection`, `vec`, `vnthptsetup`.

### `exam-05-olympiad`

| Lệnh | Cách viết | Ý nghĩa | Có trong showcase PDF |
| :--- | :--- | :--- | :--- |
| `obclaim` | `\begin{obclaim}[tên]` | khẳng định, đánh số lại ở mỗi lời giải | có |
| `obproofofclaim` | `\begin{obproofofclaim}[tên]` | chứng minh khẳng định, kết thúc bằng hình thoi | có |
| `\obscore` | `\obscore{điểm}` | mốc điểm ở lề ngoài; tổng các mốc được so với `marks` của câu | có |
| `obmarkscheme` | `\begin{obmarkscheme}` | thang điểm, tự cộng tổng | có |
| `\obmarkitem` | `\obmarkitem{điểm}{ý chấm}` | một dòng của thang điểm | có |
| `obremark` | `\begin{obremark}` | nhận xét | có |
| `obextension` | `\begin{obextension}` | mở rộng | có |
| `obcommentary` | `\begin{obcommentary}` | bình luận | có |
| `obgeneralization` | `\begin{obgeneralization}` | bài toán tổng quát | có |
| `obsimilarprob` | `\begin{obsimilarprob}[tieude=..., dapso=...]` | bài toán tương tự, có đáp số ngắn | có |
| `obprobfigure` | `\begin{obprobfigure}[tỉ lệ]{hình}` | chữ bên trái, hình bên phải; tỉ lệ bề rộng của hình, mặc định `0.38` | có |
| `\obtopics` | `\obtopics{A, B}` | chuyên đề của câu; đặt ngay trước `BookQuestion` | có |
| `\obsettopicorder` | `\obsettopicorder{A, B, C}` | thứ tự chuyên đề trong bảng tra cứu | có |
| `\obprintexamstats` | `\obprintexamstats` | bảng số câu, tổng điểm, độ khó trung bình của từng đề | có |
| `\obprinttopicindex` | `\obprinttopicindex` | bảng tra cứu câu theo chuyên đề | có |
| `\obsumcyc` | `\obsumcyc`, `\obprodcyc`, `\obsumsym` | tổng hoán vị, tích hoán vị, tổng đối xứng | có |
| `\obprodcyc` | `\obsumcyc`, `\obprodcyc`, `\obsumsym` | tổng hoán vị, tích hoán vị, tổng đối xứng | có |
| `\obsumsym` | `\obsumcyc`, `\obprodcyc`, `\obsumsym` | tổng hoán vị, tích hoán vị, tổng đối xứng | có |
| `\obdivides` | `\obdivides`, `\obndivides` | chia hết, không chia hết | có |
| `\obndivides` | `\obdivides`, `\obndivides` | chia hết, không chia hết | có |
| `\obequivmod` | `\obequivmod{a}{b}{m}`, `\obnequivmod{a}{b}{m}` | đồng dư, không đồng dư | có |
| `\obnequivmod` | `\obequivmod{a}{b}{m}`, `\obnequivmod{a}{b}{m}` | đồng dư, không đồng dư | có |
| `\oblcm` | `\oblcm`, `\obord` | bội chung nhỏ nhất, cấp | có |
| `\obord` | `\oblcm`, `\obord` | bội chung nhỏ nhất, cấp | có |
| `\obfloor` | `\obfloor{x}`, `\obceil{x}` | phần nguyên dưới, phần nguyên trên | có |
| `\obceil` | `\obfloor{x}`, `\obceil{x}` | phần nguyên dưới, phần nguyên trên | có |
| `\obabs` | `\obabs{x}`, `\obnorm{x}` | giá trị tuyệt đối, chuẩn; bản có `*` tự giãn theo nội dung | có |
| `\obnorm` | `\obabs{x}`, `\obnorm{x}` | giá trị tuyệt đối, chuẩn; bản có `*` tự giãn theo nội dung | có |
| `\obang` | `\obang{60}` | số đo góc theo độ | có |

Tên có trong `api-map.json` nhưng không có dòng riêng trong tài liệu (phần lớn là lệnh LaTeX được định nghĩa lại): `chaptermark`, `do`, `footrulewidth`, `headrule`, `headrulewidth`, `part`, `proofname`, `qedsymbol`, `sectionmark`, `tableofcontents`, `theHchapter`, `theHobans`, `theHobansexam`, `theHobexam`, `theHobproblem`, `theHsection`, `thechapter`, `theobclaim`, `thepart`, `thesection`.

### `topic-06-olympiad`

| Lệnh | Cách viết | Ý nghĩa | Có trong showcase PDF |
| :--- | :--- | :--- | :--- |
| `\olcoverfigure` | `\olcoverfigure{hình}` | hình giữa bìa; đặt trước `\BookCover` | có |
| `\ollistoftheorems` | `\ollistoftheorems` | danh mục mọi `BookTheorem` có số | có |
| `olnotationtable` | `\begin{olnotationtable}` | bảng quy ước ký hiệu | có |
| `\olnotationgroup` | `\olnotationgroup{nhóm}`, `\olnotation{ký hiệu}{nghĩa}` | tên nhóm và một dòng của bảng | có |
| `\olnotation` | `\olnotationgroup{nhóm}`, `\olnotation{ký hiệu}{nghĩa}` | tên nhóm và một dòng của bảng | có |
| `\olrating` | `\olrating{mohs=30, stars=3, tag={...}}` | độ khó MOHS hoặc số sao, và phân môn; đặt ngay trước `BookExample` hoặc `BookQuestion`, dùng cho một bài | có |
| `olmotivation` | `\begin{olmotivation}[tên]` | phân tích cách nghĩ | có |
| `\olwalkstep` | `\olwalkstep{số}{tên bước}` | một bước trong `olmotivation` | có |
| `olpostmortem` | `\begin{olpostmortem}[tên]` | bình luận sau lời giải | có |
| `olclaim` | `\begin{olclaim}[tên]` | khẳng định trung gian, đếm lại ở mỗi `BookProof` và `BookSolution` | có |
| `olsubproof` | `\begin{olsubproof}[tên]` | chứng minh của khẳng định | có |
| `olfeqlist` | `\begin{olfeqlist}[P(x,y)]` | bảng các phép thế của phương trình hàm | có |
| `\olfeqsub` | `\olfeqsub[nhãn]{phép thế}{hệ quả}` | một dòng của bảng; nhãn dùng với `\ref` | có |
| `olconstruction` | `\begin{olconstruction}{mục tiêu}` | bài cực trị tổ hợp gồm chặn và cấu hình | có |
| `\olconbound` | `\olconbound[tên]{chặn}`, `\olconattain[tên]{giá trị}`, `\olconconclude{kết luận}` | ba phần trong `olconstruction` | có |
| `\olconattain` | `\olconbound[tên]{chặn}`, `\olconattain[tên]{giá trị}`, `\olconconclude{kết luận}` | ba phần trong `olconstruction` | có |
| `\olconconclude` | `\olconbound[tên]{chặn}`, `\olconattain[tên]{giá trị}`, `\olconconclude{kết luận}` | ba phần trong `olconstruction` | có |
| `oltechniqueatlas` | `\begin{oltechniqueatlas}{tên}` | bảng tổng kết phương pháp | có |
| `\olatlasrow` | `\olatlasrow{dấu hiệu}{định lý}{kỹ thuật}` | một dòng của bảng | có |
| `\olpoint` | `\olpoint{điểm}{nhãn}{hướng}` | chấm và ghi tên điểm | có |
| `\olright` | `\olright[cạnh]{P}{Q}{R}` | góc vuông tại `Q` | có |
| `\olangle` | `\olangle[số cung]{P}{Q}{R}{bán kính}` | góc tại `Q`, ngược chiều kim đồng hồ từ `QP` tới `QR` | có |
| `\olcircumcenter` | `\olcircumcenter{O}{A}{B}{C}`, `\olorthocenter{H}{A}{B}{C}` | tâm ngoại tiếp, trực tâm | có |
| `\olorthocenter` | `\olcircumcenter{O}{A}{B}{C}`, `\olorthocenter{H}{A}{B}{C}` | tâm ngoại tiếp, trực tâm | có |
| `\olfoot` | `\olfoot{D}{A}{B}{C}` | chân đường vuông góc từ `A` xuống `BC` | có |
| `\olcircumcircle` | `\olcircumcircle[kiểu]{A}{B}{C}` | vẽ đường tròn ngoại tiếp | có |
| `\olimmini` | `\olimmini[tỉ lệ]{chữ}{hình}` | chữ bên trái, hình bên phải | có |
| `olplot` | `\begin{olplot}[tùy chọn pgfplots]` | hệ trục của gói; nét `olympcurve`, `olympidentity` | có |
| `\oltangent` | `\oltangent[kiểu]{f}{df}{x0}{a}{b}` | tiếp tuyến tại `x0`, vẽ trên đoạn từ `a` tới `b` | có |
| `\olcobweb` | `\olcobweb[kiểu]{f}{x0}{số bước}` | đường mạng nhện của dãy lặp | có |
| `\olgrid` | `\olgrid[cell, chess, swap, dark, light, font]{hàng}{cột}{r/c/màu/chữ, ...}` | lưới ô vuông | có |
| `\olgridmod` | `\olgridmod[...]{hàng}{cột}{k}` | tô màu theo `(r+c) mod k`, `k` tối đa 4 | có |
| `\olbrick` | `\olbrick[kiểu]{r1}{c1}{r2}{c2}` | viên gạch phủ các ô | có |
| `\olngon` | `\olngon[kiểu]{n}{R}{tên}`, `\olngonat[kiểu]{góc}{n}{R}{tên}` | `n` đỉnh đều trên đường tròn | có |
| `\olngonat` | `\olngon[kiểu]{n}{R}{tên}`, `\olngonat[kiểu]{góc}{n}{R}{tên}` | `n` đỉnh đều trên đường tròn | có |
| `\olngonlabel` | `\olngonlabel{số}` | nhãn đỉnh, đổi bằng `\renewcommand` | có |
| `\olord` | `\olord`, `\ollcm`, `\olvp[p]`, `\ollegendre{a}{p}` | cấp, bội chung nhỏ nhất, số mũ của `p`, ký hiệu Legendre | có |
| `\ollcm` | `\olord`, `\ollcm`, `\olvp[p]`, `\ollegendre{a}{p}` | cấp, bội chung nhỏ nhất, số mũ của `p`, ký hiệu Legendre | có |
| `\olvp` | `\olord`, `\ollcm`, `\olvp[p]`, `\ollegendre{a}{p}` | cấp, bội chung nhỏ nhất, số mũ của `p`, ký hiệu Legendre | có |
| `\ollegendre` | `\olord`, `\ollcm`, `\olvp[p]`, `\ollegendre{a}{p}` | cấp, bội chung nhỏ nhất, số mũ của `p`, ký hiệu Legendre | có |
| `\olpow` | `\olpow`, `\olradaxis`, `\olcrossratio{A}{B}{C}{D}`, `\oldirectedangle` | phương tích, trục đẳng phương, tỉ số kép, góc định hướng | có |
| `\olradaxis` | `\olpow`, `\olradaxis`, `\olcrossratio{A}{B}{C}{D}`, `\oldirectedangle` | phương tích, trục đẳng phương, tỉ số kép, góc định hướng | có |
| `\olcrossratio` | `\olpow`, `\olradaxis`, `\olcrossratio{A}{B}{C}{D}`, `\oldirectedangle` | phương tích, trục đẳng phương, tỉ số kép, góc định hướng | có |
| `\oldirectedangle` | `\olpow`, `\olradaxis`, `\olcrossratio{A}{B}{C}{D}`, `\oldirectedangle` | phương tích, trục đẳng phương, tỉ số kép, góc định hướng | có |
| `\olcyc` | `\olcyc`, `\olsym` | tổng hoán vị vòng quanh, tổng đối xứng | có |
| `\olsym` | `\olcyc`, `\olsym` | tổng hoán vị vòng quanh, tổng đối xứng | có |
| `olbib` | `\begin{olbib}` | danh sách tài liệu | có |
| `\olbibitem` | `\olbibitem{khóa}{tác giả}{tên}{nơi in, năm}` | một mục; trích dẫn bằng `\cite{khóa}` | có |

Tên có trong `api-map.json` nhưng không có dòng riêng trong tài liệu (phần lớn là lệnh LaTeX được định nghĩa lại): `arraystretch`, `bibname`, `blacksquare`, `bm`, `chapter`, `contentsname`, `figurename`, `footrule`, `headrule`, `headrulewidth`, `lozenge`, `proof`, `proofname`, `qedsymbol`, `refname`, `section`, `square`, `tablename`, `theHequation`, `theHolclaim`, `theHolfeq`, `theHsection`, `theequation`, `theolclaim`, `theolex`, `theolfeq`, `theolthm`, `thesection`, `thesubsection`.

### `notebook-07-cornell`

| Lệnh | Cách viết | Ý nghĩa | Có trong showcase PDF |
| :--- | :--- | :--- | :--- |
| `\cncuetag` | `\cncuetag{từ khóa}` | nhãn từ khóa, ghi vào bảng từ khóa | có |
| `\cncueflashcard` | `\cncueflashcard[tag=..., id=...]{mặt trước}{mặt sau}` | thẻ ghi nhớ nhỏ, gom lại để in hoặc xuất Anki | có |
| `cnformulacard` | `\begin{cnformulacard}[mã]{tên}` | thẻ công thức có mã ở góc | có |
| `\cnformulasplit` | `\cnformulasplit{công thức}{điều kiện}` | công thức bên trái, điều kiện bên phải | có |
| `cnformulacompare` | `\begin{cnformulacompare}[sidebyside]{tên}{nhãn trái}{nhãn phải}` | so sánh hai công thức, tách bằng `\tcblower`; `stack-on-narrow` thì xếp chồng khi cột hẹp | có |
| `\cnfillblank` | `\cnfillblank[rộng]{đáp án}` | chỗ điền; `mode=teacher` thì hiện đáp án | có |
| `\cnhandwritingspace` | `\cnhandwritingspace[cao][nền]` | khung viết tay; mặc định `4cm`, `dot` | có |
| `\cngraphsketchpad` | `\cngraphsketchpad[width, height, axis, label]` | khung trống có lưới và trục để phác thảo | có |
| `\cngeopad` | `\cngeopad[width, height, grid, label, setup, teacher-overlay, student-overlay]{TikZ}` | khung vẽ hình, gốc tọa độ ở giữa; hai khóa `overlay` thêm nét riêng cho từng bản | có |
| `\cngeosplit` | `\cngeosplit[...]{TikZ}{chữ}` | khung vẽ bên trái, chữ bên phải; nhận khóa của `\cngeopad` | có |
| `\cnvariationcard` | `\cnvariationcard[title, x, signs, values, student-blank]` | bảng biến thiên: `x` là các mốc, `signs` là dấu trên từng khoảng, `values` là giá trị tại từng mốc; bản học sinh để trống dấu và giá trị | có |
| `cncheatsheet` | `\begin{cncheatsheet}[cols, title, chapter-tag, rule, priority, card, scan, qr-url]` | trang riêng, 2 hoặc 3 cột | có |
| `cncsblock` | `\begin{cncsblock}[màu]{số}{tên}` | một khối trong tờ | có |
| `\cncsitem` | `\cncsitem{nhãn}{công thức}` | một dòng nhãn và công thức | có |
| `\cncstable` | `\cncstable{cột}{nội dung}` | bảng nhỏ | có |
| `\cncsalert` | `\cncsalert{chữ}` | dải cảnh báo | có |
| `\cncsbadge` | `\cncsbadge{core}`, `{vdc}`, `{trap}`, `{fast}` | thẻ: cốt lõi, vận dụng cao, hay sai, giải nhanh | có |
| `\cncspriority` | `\cncspriority{1..3}` | số sao ưu tiên | có |
| `\cncskey` | `\cncskey{phím}`, `\cncskeyseq{phím, phím}` | phím máy tính, chuỗi phím | có |
| `\cncskeyseq` | `\cncskey{phím}`, `\cncskeyseq{phím, phím}` | phím máy tính, chuỗi phím | có |
| `\cncsdecisiontree` | `\cncsdecisiontree{gốc}{điều kiện}{kết luận}{điều kiện}{kết luận}` | cây hai nhánh | có |
| `\cncsvisualpair` | `\cncsvisualpair{hình}{chữ}` | hình nhỏ cạnh chữ | có |
| `\cncsmicrograph` | `\cncsmicrograph{TikZ}` | khung đồ thị 1,8 × 1,2 cm có trục | có |
| `\cncscubiccurve` | `\cncscubiccurve{dấu a}{dấu Δ}` | dáng đồ thị bậc ba | có |
| `\cncsquarticcurve` | `\cncsquarticcurve{dấu a}{dấu b}` | dáng đồ thị trùng phương | có |
| `\cncsrationalcurve` | `\cncsrationalcurve{dấu}` | dáng đồ thị bậc nhất trên bậc nhất: `+` đồng biến, `-` nghịch biến | có |
| `\cncsquadlinearcurve` | `\cncsquadlinearcurve{dấu a}{dấu Δ}` | dáng đồ thị bậc hai trên bậc nhất | có |
| `cnindextable` | `\begin{cnindextable}` | khung bảng tra cứu có ô theo dõi ba lần ôn, sang trang mới khi kết thúc | có |
| `\cnprintautoindex` | `\cnprintautoindex[filter=formula]` | các dòng đã ghi tự động; đặt trong `cnindextable` | có |
| `\cnprinttagindex` | `\cnprinttagindex` | bảng từ khóa của `\cncuetag` | có |
| `\cnprintflashcards` | `\cnprintflashcards[layout=duplex, chapter=all]` | in thẻ ghi nhớ để cắt; `layout=foldable` để gấp đôi, `chapter=current` chỉ lấy chương đang mở | có |
| `\cnbackcover` | `\cnbackcover{brand, tagline, price, isbn, website, qr-url}` | bìa sau | có |

Tên có trong `api-map.json` nhưng không có dòng riêng trong tài liệu (phần lớn là lệnh LaTeX được định nghĩa lại): `arraystretch`, `cnsetup`, `contentsline`, `ifconvertcolorsD`, `ifconvertcolorsU`, `label`, `normalsize`, `string`, `texorpdfstring`, `theHequation`, `theHsection`, `theequation`, `thesection`.

### `university-08-physics`

| Lệnh | Cách viết | Ý nghĩa | Có trong showcase PDF |
| :--- | :--- | :--- | :--- |
| `\ptstep` | `\ptstep{nhãn}{nội dung}` | một bước có nhãn đỏ in hoa; dùng trong `BookConcept` và lời giải | có |
| `\ptcancelunit` | `\ptcancelunit{đơn vị}` | gạch chéo đơn vị đã giản ước; dùng được trong công thức | có |
| `\ptsigfig` | `\ptsigfig{số}` | tô hồng chữ số có nghĩa | có |
| `ptacademiczebratable` | `\begin{ptacademiczebratable}[tên][số]{cột 1}{cột 2}` | bảng hai cột 32% và 68%, hàng tô xen kẽ, ngắt trang được; có `tên` mà bỏ `số` thì tự đánh số, đặt `\label` ngay sau bảng | có |
| `\ptzebrarow` | `\ptzebrarow{ô 1}{ô 2}` | một hàng của bảng | có |
| `\ptzebratablenote` | `\ptzebratablenote{chữ}` | ghi chú dưới bảng | có |
| `\ptfrontierssidebar` | `\ptfrontierssidebar{chủ đề}{tên}{đơn vị}{ảnh}{nội dung}` | khung giới thiệu nhà nghiên cứu ở cột lề; ảnh ghi `none` thì để khối xám 3:4 | có |
| `\ptsummaryrow` | `\ptsummaryrow{lý thuyết}{công thức hoặc hình}` | một hàng hai nửa trong `BookSummary`; đặt sau các đoạn chữ | có |
| `\ptequation` | `\ptequation{công thức}{số}` | công thức có số ở mép phải, dùng trong `\ptsummaryrow` | có |
| `\ptkeytermsblock` | `\ptkeytermsblock{thuật ngữ}{nội dung bên phải}` | hộp thuật ngữ hai cột kèm phần trả lời; cách nhau bằng `\par`; không ngắt trang | có |
| `\ptopeninganswer` | `\ptopeninganswer{tên}{nội dung}` | câu trả lời có dấu hỏi đỏ, dùng ở phần bên phải của `\ptkeytermsblock` | có |
| `\ptproblemsection` | `\ptproblemsection{tên}` | tên nhóm bài trong `BookExercise` | có |

Tên có trong `api-map.json` nhưng không có dòng riêng trong tài liệu (phần lớn là lệnh LaTeX được định nghĩa lại): `DefaultLoversize`, `LettrineFontHook`, `LettrineTextFont`, `arraystretch`, `columnseprulecolor`, `footrulewidth`, `headrule`, `headrulewidth`, `leftmark`, `markboth`, `markright`, `phantomsection`, `ptfigin`, `rightmark`, `tcthemenext`, `thechapter`, `thesection`.

### `university-09-calculus`

| Lệnh | Cách viết | Ý nghĩa | Có trong showcase PDF |
| :--- | :--- | :--- | :--- |
| `calcetreviewers` | `\begin{calcetreviewers}` | danh sách người đọc phản biện, ba cột | có |
| `\calcetreviewer` | `\calcetreviewer{tên}[cơ quan]` | một người trong danh sách | có |
| `calcetwidepar` | `\begin{calcetwidepar}` | đoạn rộng hết khối chữ | có |
| `\calcetchapternote` | `\calcetchapternote{chữ}` | lời ghi ở trang mở chương, viết trước `\BookChapter` | có |
| `\calcetrunin` | `\calcetrunin{tiêu đề}` | tiêu đề nhỏ nằm ngay đầu đoạn | có |
| `\calcetterm` | `\calcetterm{chữ}` | thuật ngữ đậm nghiêng | có |
| `\calcetann` | `\calcetann{biểu thức}{lời}` | lời chú dưới một phần của công thức | có |
| `\calcetexampledisplayend` | `\calcetexampledisplayend` | đặt sau công thức riêng dòng khi ví dụ kết thúc bằng công thức đó, để dấu kết nằm đúng chỗ | có |
| `calcetbiography` | `\begin{calcetbiography}` | khung tiểu sử hai cột | có |
| `\calcetbiographyimage` | `\calcetbiographyimage{tệp}` | chân dung, viết trước khung | có |
| `\calcetbiographycredit` | `\calcetbiographycredit{chữ}` | nguồn ảnh, viết trước khung | có |
| `\calcetbioname` | `\calcetbioname{tên}` | tên nhân vật trong khung | có |
| `\calcetbioyears` | `\calcetbioyears{năm}` | năm sinh, năm mất trong khung | có |
| `calcettable` | `\begin{calcettable}[khóa]{cột}` | bảng có khung, tự đánh số; khóa `align` (`left`, `center`, `right`, `block`), `width`, `size`, `caption` | có |
| `calcetopentable` | `\begin{calcetopentable}[khóa]{cột}` | bảng chỉ có nét ngang, dùng `\toprule`, `\midrule`, `\bottomrule` | có |
| `\calcetvdots` | `\calcetvdots` | ba chấm dọc trong ô | có |
| `calcetgraphpanel` | `\begin{calcetgraphpanel}[khóa]` | nền lưới có hai trục, vẽ tiếp bằng TikZ, đơn vị bp; khóa `width`, `height`, `step`, `ox`, `oy`, `frame` | có |
| `\calcetsubfig` | `\calcetsubfig{(a)}{hình}` | hình con có nhãn, đặt trong `BookFigure` | có |
| `\calcetmarginphoto` | `\calcetmarginphoto[lệch]{nguồn}{chú thích}` | ảnh ở lề | có |
| `\calcetmarginphotoimage` | `\calcetmarginphotoimage{tệp}` | tệp của ảnh lề kế tiếp; không khai thì in khung xám | có |
| `\calcettechmastery` | `\calcettechmastery[lệch]{chữ}` | hộp lề về công cụ tính | có |
| `calcetquickcheck` | `\begin{calcetquickcheck}[title=, accent=]` | kiểm tra nhanh cuối mục | có |
| `calcetquickcheckanswers` | `\begin{calcetquickcheckanswers}` | dòng đáp án của khối trên; chỉ in khi `mode=teacher` | có |
| `\calcetqcanswer` | `\calcetqcanswer{số}{đáp án}` | một đáp án trong dòng đó | có |
| `calcetmakingconnections` | `\begin{calcetmakingconnections}[title=, accent=]` | trang bài liên hệ, có dải nền | có |
| `calcetfocusonconcepts` | `\begin{calcetfocusonconcepts}` | khung câu hỏi khái niệm, đặt trong `BookExercise` | có |
| `\calcetexgroup` | `\calcetexgroup[biểu tượng]{1--4}{đề chung}` | dòng dẫn cho một nhóm câu trong `BookExercise` | có |
| `\calcetexblank` | `\calcetexblank` | chỗ trống để điền | có |
| `\calcetexwriting` | `\calcetexwriting` | nhãn "Viết" ở đầu câu tự luận | có |
| `\calcettechicon` | `\calcettechicon{loại}` | biểu tượng `graph` (vẽ đồ thị) hoặc `cas` (đại số ký hiệu) | có |

Tên có trong `api-map.json` nhưng không có dòng riêng trong tài liệu (phần lớn là lệnh LaTeX được định nghĩa lại): `arraystretch`, `chaptermark`, `crefpairconjunction`, `crefpairgroupconjunction`, `crefrangeconjunction`, `dfrac`, `frac`, `section`, `sectionmark`, `subsection`, `tableofcontents`, `tcthemenext`, `tfrac`, `theHcalcetexfig`, `theHcalcetexnum`, `theHcalcetextab`, `thecalcetdefn`, `thecalcetexample`, `thecalcetexfig`, `thecalcetextab`, `thechapter`, `thefigure`, `thesection`.

### `school-10-alevel-pure`

| Lệnh | Cách viết | Ý nghĩa | Có trong showcase PDF |
| :--- | :--- | :--- | :--- |
| `apmprereq` | `\begin{apmprereq}` | bảng ba cột "Kiến thức cần có", đặt sau `BookObjectives` | có |
| `\apmprereqrow` | `\apmprereqrow{ở đâu}{cần làm được gì}{câu kiểm tra}` | một hàng của bảng | có |
| `\apmcellq` | `\apmcellq{số}{câu hỏi}` | câu hỏi trong cột thứ ba | có |
| `\apmcellpart` | `\apmcellpart[thêm]{chữ}{nội dung}` | một ý của câu hỏi; `[thêm]` là khoảng cộng phía trên khi ý có phân số | có |
| `apmexplore` | `\begin{apmexplore}[wide]` | hộp khám phá, tự đánh số theo chương; `wide` cho hộp rộng | có |
| `\apmpills` | `\apmpills{hàng thẻ}` | hàng thẻ ở đầu hộp khám phá, ngăn bằng `\hfill`; dạng `*` là thẻ lớn | có |
| `\apmpill` | `\apmpill[màu]{nội dung}` | một thẻ bo tròn; dạng `*` là thẻ lớn | có |
| `\apmhandrow` | `\apmhandrow{lời}{vế trái}{vế phải}` | một dòng "viết tay", dấu bằng thẳng cột | có |
| `\apmsolrow` | `\apmsolrow[ý]{toán}{lời bình}` | một hàng biến đổi, chấm dẫn sang ô lời bình; căn theo `&=`; lời bình tối đa 3 dòng | có |
| `\apmsolline` | `\apmsolline[ý]{toán}` | như trên, không có lời bình | có |
| `\apmmarker` | `\apmmarker{loại}` | dấu tròn ở lề câu hỏi, đặt đầu `BookQuestion`; `ps` là giải quyết vấn đề, `past` là đề thi cũ | có |
| `\apmcite` | `\apmcite{nguồn}` | dòng ghi nguồn đề, sát mép phải | có |
| `apmcrosstopic` | `\begin{apmcrosstopic}[số]` | khối ôn tập liên chủ đề trên trang riêng, tự vào mục lục; mỗi câu một `\item` | có |
| `\apmmark` | `\apmmark{điểm}` | điểm của câu trong `apmcrosstopic` | có |
| `\apmckgroup` | `\apmckgroup{tên}` | tiêu đề nhóm | có |
| `\apmckitem` | `\apmckitem{nội dung}` | một mục có chấm tròn | có |
| `\apmckpara` | `\apmckpara{nội dung}` | đoạn không có chấm | có |
| `\apmckvar` | `\apmckvar{ax + b}` | biểu thức đậm nghiêng trong tiêu đề nhóm | có |
| `\apmchecktable` | `\apmchecktable{cột 1}{cột 2}{cột 3}{các hàng}` | bảng ba cột cuối trang | có |
| `\apmckrow` | `\apmckrow{…}{…}{…}` | một hàng của bảng | có |
| `\apmterm` | `\apmterm{chữ}` | thuật ngữ đậm, có màu | có |
| `\apmfrac` | `\apmfrac{a}{b}` | phân số cỡ lớn; dạng `*` không đẩy dòng, dùng giữa dòng chữ | có |
| `\apmarrows` | `\apmarrows` | hai mũi tên chéo, từ một tích tách ra hai trường hợp | có |
| `apmfigure` | `\begin{apmfigure}[khóa TikZ]` | `tikzpicture` theo nét và cỡ chữ của gói; đặt trong `BookFigure` để có chú thích | có |
| `\apmrightangle` | `\apmrightangle[góc quay]{(x,y)}` | ký hiệu góc vuông | có |

Tên có trong `api-map.json` nhưng không có dòng riêng trong tài liệu (phần lớn là lệnh LaTeX được định nghĩa lại): `addcontentsline`, `backmatter`, `chapter`, `csname`, `equation`, `frontmatter`, `mainmatter`, `normalsize`, `string`, `tableofcontents`, `tcthemenext`, `theapmexplore`, `theapmkeypoint`, `theapmworked`, `thechapter`, `thesection`.

### `school-11-ib-physics`

| Lệnh | Cách viết | Ý nghĩa | Có trong showcase PDF |
| :--- | :--- | :--- | :--- |
| `\ibhthree` | `\ibhthree{tên}`, `\ibhfour{tên}` | tiêu đề nhỏ dưới `\BookSubsection`, bậc ba và bậc bốn | có |
| `\ibhfour` | `\ibhthree{tên}`, `\ibhfour{tên}` | tiêu đề nhỏ dưới `\BookSubsection`, bậc ba và bậc bốn | có |
| `\ibkey` | `\ibkey{chữ}` | thuật ngữ đậm | có |
| `ibbullets` | `\begin{ibbullets}` | danh sách đầu dòng ô vuông màu chương | có |
| `\ibvec` | `\ibvec{F}` | ký hiệu vectơ, dùng trong công thức | có |
| `\ibeq` | `\ibeq[thụt]{công thức}` | công thức riêng dòng thụt theo đoạn | có |
| `\ibboxeq` | `\ibboxeq[thụt]{công thức}` | như trên, dùng trong lời giải và trong hộp | có |
| `ibbandbox` | `\begin{ibbandbox}[eq hoặc def]` | dải nền cho công thức hoặc định nghĩa quan trọng | có |
| `\ibbandeq` | `\ibbandeq{công thức}` | một công thức trong dải | có |
| `ibnos` | `\begin{ibnos}[nhãn][rộng]{chủ đề}` | mục "Bản chất khoa học": nhãn và thanh dọc ở lề | có |
| `ibtok` | `\begin{ibtok}[wide]{chủ đề}` | hộp "Liên hệ ToK"; `wide` cho hộp rộng hết khối | có |
| `\ibtoklead` | `\ibtoklead{câu hỏi}` | câu hỏi dẫn, chữ nghiêng, đứng đầu hộp | có |
| `ibpanel` | `\begin{ibpanel}{nhãn}{tiêu đề}` | hộp chuyên đề rộng hết khối; nhãn hai dòng ngắt bằng `\\` | có |
| `ibpanelq` | `\begin{ibpanelq}` | câu hỏi trong hộp chuyên đề, đánh số riêng từng hộp | có |
| `ibpanelparts` | `\begin{ibpanelparts}` | các ý a, b của một câu trong hộp | có |
| `ibtable` | `\begin{ibtable}[khóa]{cột}{tiêu đề & …}` | bảng dữ liệu; mọi hàng kết thúc bằng `\\`, kể cả hàng cuối | có |
| `\ibtablefloat` | `\ibtablefloat[khóa]{chú thích}{bảng}` | bảng có số, chú thích ở lề | có |
| `\ibtablepair` | `\ibtablepair[khóa]{chú thích}{bảng}{chú thích}{bảng}` | hai bảng cạnh nhau | có |
| `\ibfigurepair` | `\ibfigurepair[khóa]{chú thích}{hình}{chú thích}{hình}` | hai hình cạnh nhau, chú thích thẳng hàng | có |
| `ibfigureside` | `\begin{ibfigureside}[khóa]{chú thích}{hình}` | hình đứng cạnh đoạn chữ; không ngắt trang | có |
| `\ibpart` | `\ibpart[màu]{a}{hình}` | nhãn a, b ở góc trên trái của hình ghép | có |
| `\iberrorpoint` | `\iberrorpoint{x}{y}{dx}{dy}` | điểm đo có ô sai số, dùng trong `axis` | có |
| `\iberrorcross` | `\iberrorcross{x}{y}{dx}{dy}` | điểm đo đen trắng cho đồ thị đề thi | có |
| `\ibexampaper` | `\ibexampaper{tên}` | tên phần đề trong `BookExam` | có |
| `\ibcredit` | `\ibcredit{nguồn}` | ghi nguồn, canh phải, đặt sau câu hỏi | có |
| `\ibtocgroup` | `\ibtocgroup[khoảng]{tên}` | tên nhóm chương trong mục lục; viết trước `\BookChapter` | có |
| `\ibtocoption` | `\ibtocoption{A}` | thẻ "Lựa chọn A" ở lề mục lục, cho chương tự chọn | có |
| `\ibtocnote` | `\ibtocnote{chữ}` | dòng ghi chú trong mục lục | có |
| `\iburl` | `\iburl{địa chỉ}` | địa chỉ mạng | có |
| `\ibbackmattertitle` | `\ibbackmattertitle[khóa]{tên}` | mở một phần cuối sách; tự ghi mục lục và đầu trang. Tên có `\\` thì ghi thêm `toc={tên một dòng}`. Phần không xếp cột, như `ibcredits`, thì ghi `origin=text` | có |
| `ibbackcolumns` | `\begin{ibbackcolumns}{2 hoặc 3}` | thân phần cuối sách, xếp 2 hoặc 3 cột | có |
| `\ibglletter` | `\ibglletter{A}`, `\ibgl{từ}{nghĩa}`, `\ibglsub{chữ}` | chữ cái, mục từ, dòng thêm của bảng thuật ngữ | có |
| `\ibgl` | `\ibglletter{A}`, `\ibgl{từ}{nghĩa}`, `\ibglsub{chữ}` | chữ cái, mục từ, dòng thêm của bảng thuật ngữ | có |
| `\ibglsub` | `\ibglletter{A}`, `\ibgl{từ}{nghĩa}`, `\ibglsub{chữ}` | chữ cái, mục từ, dòng thêm của bảng thuật ngữ | có |
| `\ibglnote` | `\ibglnote{chữ}`, `\ibgllevel{chữ}` | lời ghi đầu bảng, tên bậc học | có |
| `\ibgllevel` | `\ibglnote{chữ}`, `\ibgllevel{chữ}` | lời ghi đầu bảng, tên bậc học | có |
| `\ibindexstyle` | `\ibindexstyle` | cỡ chữ chỉ mục, viết đầu `ibbackcolumns` | có |
| `\ibixletter` | `\ibixletter{A}`, `\ibix{từ}{trang}`, `\ibixsub{từ}{trang}`, `\ibixsee{từ}{từ khác}` | chữ cái, mục, mục con, mục "xem" của chỉ mục | có |
| `\ibix` | `\ibixletter{A}`, `\ibix{từ}{trang}`, `\ibixsub{từ}{trang}`, `\ibixsee{từ}{từ khác}` | chữ cái, mục, mục con, mục "xem" của chỉ mục | có |
| `\ibixsub` | `\ibixletter{A}`, `\ibix{từ}{trang}`, `\ibixsub{từ}{trang}`, `\ibixsee{từ}{từ khác}` | chữ cái, mục, mục con, mục "xem" của chỉ mục | có |
| `\ibixsee` | `\ibixletter{A}`, `\ibix{từ}{trang}`, `\ibixsub{từ}{trang}`, `\ibixsee{từ}{từ khác}` | chữ cái, mục, mục con, mục "xem" của chỉ mục | có |
| `ibcredits` | `\begin{ibcredits}` | đoạn ghi nguồn chạy liền | có |
| `\ibcreditentry` | `\ibcreditentry{trang}{vị trí}{nguồn}`, `\ibcreditalso{vị trí}{nguồn}` | một nguồn; nguồn khác ở cùng trang | có |
| `\ibcreditalso` | `\ibcreditentry{trang}{vị trí}{nguồn}`, `\ibcreditalso{vị trí}{nguồn}` | một nguồn; nguồn khác ở cùng trang | có |

Tên có trong `api-map.json` nhưng không có dòng riêng trong tài liệu (phần lớn là lệnh LaTeX được định nghĩa lại): `arraystretch`, `chapter`, `chaptermark`, `familydefault`, `figurename`, `normalsize`, `sectionmark`, `string`, `tablename`, `tableofcontents`, `tcthemenext`, `textsuperscript`, `thechapter`, `thefigure`, `theibexample`, `theibq`, `thesection`.

### `school-12-igcse-math`

| Lệnh | Cách viết | Ý nghĩa | Có trong showcase PDF |
| :--- | :--- | :--- | :--- |
| `\igcfontpath` | `\igcfontpath` | thư mục phông, kết thúc bằng `/` | **chưa** |
| `\igcfontmapoverrides` | `\igcfontmapoverrides` | các dòng `\igcfontmap` khi tệp phông của bạn có tên khác | **chưa** |
| `\igcfontmap` | `\igcfontmap{tên gói cần}{tên tệp}` | nối một tên phông với một tệp | **chưa** |
| `\igcunit` | `\igcunit{số}{tên}` | mở phần mới (1 đến 6), viết trước `\BookChapter`; hiện ở mục lục và chân trang | có |
| `\igckeywords` | `\igckeywords{\item … \item …}` | hộp từ khóa ở cột lề, viết ngay sau `\BookChapter` và trước `BookObjectives`; mục nâng cao viết `\igcextendeditem` thay cho `\item` | có |
| `\item` | `\igckeywords{\item … \item …}` | hộp từ khóa ở cột lề, viết ngay sau `\BookChapter` và trước `BookObjectives`; mục nâng cao viết `\igcextendeditem` thay cho `\item` | có |
| `\igcbr` | `\igcbr` | ép xuống dòng trong một mục từ khóa | **chưa** |
| `\igckeyword` | `\igckeyword{chữ}` | thuật ngữ đậm | có |
| `\igcrunin` | `\igcrunin{chữ}` | chữ đậm đầu đoạn, kèm dấu hai chấm | có |
| `\igclivingmaths` | `\igclivingmaths` | tiêu đề nhỏ "Toán trong đời sống" | có |
| `\igcfastforward` | `\igcfastforward{chữ}` | ghi chú lề báo phần sẽ gặp ở sau; chiều ngược lại là `BookRecall` | có |
| `\igcdefinitiontable` | `\igcdefinitiontable{đầu 1}{đầu 2}{đầu 3}{các hàng}` | bảng định nghĩa ba cột | có |
| `\igcdefrow` | `\igcdefrow{ô 1}{ô 2}{ô 3}` | một hàng của bảng | có |
| `\igcblank` | `\igcblank` | ô trống để điền | có |
| `\igccalckey` | `\igccalckey{=}` | phím máy tính cầm tay | có |
| `\igcwecell` | `\igcwecell[nhãn]{bài làm}{giải thích}` | hai ô trắng cạnh nhau trong `BookExample` | có |
| `\igcnumberbox` | `\igcnumberbox{2,9,15}` | khung số cho sẵn, đặt đầu `BookExercise` | có |
| `\igcsummarycolumn` | `\igcsummarycolumn{tên cột}{\item …}` | một cột của `BookSummary`; dùng hai lần cho hai cột | có |
| `\igcexamsection` | `\igcexamsection{tên}` | tên nhóm câu trong `BookExam` | có |
| `\igcexamsource` | `\igcexamsource{nguồn}` | nguồn của câu hỏi, chữ nghiêng canh phải | có |
| `\igcsieve` | `\igcsieve[khóa]{số khoanh}{số gạch}` | bảng số 1 đến 100; khóa `cellw`, `cellh`, `size` | có |
| `\igcnumberline` | `\igcnumberline{từ}{đến}{khoảng cách}` | trục số, mỗi số nguyên một vạch | có |
| `\igcbodmasline` | `\igcbodmasline{…}` | một dòng của khối chữ BODMAS | có |
| `\igcbodmasword` | `\igcbodmasword[màu]{B}{rackets}` | một từ, chữ đầu to và có màu: `igcBodmasB`, `igcBodmasO`, `igcBodmasDM`, `igcBodmasAS` | có |
| `igcgraph` | `\begin{igcgraph}[khóa]` | đồ thị đường; khóa `w`, `h`, `xmax`, `ymin`, `ymax`, `xfine`, `yfine` | có |
| `\igcgridlines` | `\igcgridlines` | lưới và hai trục | có |
| `\igcxtick` | `\igcxtick{x}{nhãn}`, `\igcytick{y}{nhãn}` | nhãn trên trục | có |
| `\igcytick` | `\igcxtick{x}{nhãn}`, `\igcytick{y}{nhãn}` | nhãn trên trục | có |
| `\igcpolyline` | `\igcpolyline{x/y, x/y}` | đường gấp khúc | có |
| `\igcdots` | `\igcdots[màu]{x/y, x/y}` | các điểm | có |
| `igcacknowledgements` | `\begin{igcacknowledgements}` | trang lời cảm ơn | có |
| `\igcacklead` | `\igcacklead{câu}`, `\igcacknote{đoạn}` | câu mở đầu in đậm, đoạn thường | có |
| `\igcacknote` | `\igcacklead{câu}`, `\igcacknote{đoạn}` | câu mở đầu in đậm, đoạn thường | có |
| `igccredits` | `\begin{igccredits}`, `\igccredit{nhãn}{nguồn}` | danh sách nguồn viết liền, cách nhau bằng dấu chấm phẩy | có |
| `\igccredit` | `\begin{igccredits}`, `\igccredit{nhãn}{nguồn}` | danh sách nguồn viết liền, cách nhau bằng dấu chấm phẩy | có |

Tên có trong `api-map.json` nhưng không có dòng riêng trong tài liệu (phần lớn là lệnh LaTeX được định nghĩa lại): `chapter`, `normalsize`, `phantomsection`, `section`, `subsection`, `subsubsection`, `tcthemenext`, `thechapter`, `theigcExercise`, `theigcWE`, `thesection`.

### `school-13-secondary-math`

| Lệnh | Cách viết | Ý nghĩa | Có trong showcase PDF |
| :--- | :--- | :--- | :--- |
| `\mcstheme` | `\mcstheme{tên}` | sang trang và đổi bộ màu: `front`, `ch1`, `ch2`, `ch3`, `back`; `\BookChapter` tự xoay vòng `ch1` đến `ch3` | có |
| `\mcssetmetric` | `\mcssetmetric{khóa}{số U}` | đổi một số đo trong `src/def/mcs-metrics.def` | **chưa** |
| `\mcshero` | `\mcshero[outline]{chữ}` | sang trang và vẽ tiêu đề lớn đầu trang; `outline` nền trắng, `filled` nền đặc; không chiếm chỗ trong dòng chữ | có |
| `mcscallout` | `\begin{mcscallout}[column]{loại}` | hộp có tab: `tech`, `invest`, `activity`; bề rộng `column` hoặc `full`; không ngắt trang | có |
| `\mcsboxhead` | `\mcsboxhead{chữ}` | tiêu đề nhỏ trong hộp | có |
| `\mcsboxpart` | `\mcsboxpart{nhãn}{chữ}` | ý có nhãn trong hộp | có |
| `\mcsurl` | `\mcsurl{địa chỉ}` | địa chỉ web, in màu | có |
| `mcsclipping` | `\begin{mcsclipping}` | mẩu báo, mép dưới như giấy xé | có |
| `mcsdual` | `\begin{mcsdual}[khóa]` | panel đôi hai bên đánh số song song, đặt theo tọa độ trang | có |
| `\mcspair` | `\mcspair[cao][baseline]{trái}{phải}` | một hàng của `mcsdual`; `\mcspair*` không đánh số | có |
| `mcsdatatable` | `\begin{mcsdatatable}[kiểu chữ]{cột}{cao hàng}` | bảng số liệu tô xen kẽ cột; cột viết theo `tabularray`, cao hàng tính bằng U | có |
| `mcsgridtable` | `\begin{mcsgridtable}{cột}{cao hàng}` | bảng lưới, hàng đầu và cột đầu in đậm | có |
| `\mcsneg` | `\mcsneg` | dấu âm viết cao, đứng trước số: `$\mcsneg 3$` | có |
| `\mcsblank` | `\mcsblank` | ô trống cần điền | có |
| `\mcskey` | `\mcskey{chữ}` | phím máy tính | có |
| `\mcsqbox` | `\mcsqbox{số}` | số câu đóng khung; `\mcsqbox*` là khung nền đặc | có |
| `\mcsdotleader` | `\mcsdotleader` | đường chấm hết bề rộng | có |
| `\mcsnote` | `\mcsnote[mũi tên]{chữ}` | chú thích nền xanh có mũi tên lên trên | có |
| `\mcscellgrid` | `\mcscellgrid{cột}{hàng}{cạnh}{màu}` | lưới ô vuông | có |
| `\mcsnumberline` | `\mcsnumberline{khoảng}{nhãn}{bước nhảy}` | trục số | có |
| `\mcsjump` | `\mcsjump{từ}{đến}{cao}{nhãn}` | bước nhảy trên trục số; cao âm thì vẽ phía dưới | có |
| `\mcsaxistable` | `\mcsaxistable{tên cột}{tên hàng}{cột/hàng/trị}` | bảng hai trục | có |
| `\mcsdial` | `\mcsdial{rx}{ry}{góc đầu}{góc giữa nhãn}{vạch nhỏ}{nhãn}{góc kim}{dài kim}` | mặt đồng hồ đo | có |
| `\mcsruler` | `\mcsruler{khoảng}{vạch nhỏ}{nhãn}{vị trí kim}{đuôi x}{đuôi y}` | thước có kim chỉ | có |
| `\mcsthermometer` | `\mcsthermometer{rộng}{cao một độ}{vạch nhỏ}{nhãn}{mức}` | nhiệt kế | có |
| `\mcsbubble` | `\mcsbubble[kiểu chữ][baseline]{x0}{y0}{x1}{y1}{đuôi x}{đuôi y}{chữ}` | bóng thoại | có |
| `\mcspinnedphoto` | `\mcspinnedphoto{x}{y}{rộng}{cao}{góc}` | khung ảnh ghim, hiện là hình giữ chỗ | có |
| `\mcsindexpage` | `\mcsindexpage[top=, bottom=]{cột 1}{cột 2}{cột 3}{cột 4}` | trang chỉ mục bốn cột; `bottom` khác `0` thì các cột giãn cho bằng đáy | có |
| `\mcsentry` | `\mcsentry[cấp]{chữ}` | một mục, cấp `0`, `1`, `2` | có |
| `\mcsseealso` | `\mcsseealso[cấp]{chữ}` | dòng "xem thêm" | có |
| `\mcsindexgap` | `\mcsindexgap` | khoảng ngăn hai nhóm chữ cái | có |
| `\mcsindexragged` | `\mcsindexragged` | cột này không giãn cho bằng đáy | có |

Tên có trong `api-map.json` nhưng không có dòng riêng trong tài liệu (phần lớn là lệnh LaTeX được định nghĩa lại): `item`, `normalsize`, `phantomsection`, `tcthemenext`, `thechapter`, `thesection`.

### `school-14-igcse-topics`

| Lệnh | Cách viết | Ý nghĩa | Có trong showcase PDF |
| :--- | :--- | :--- | :--- |
| `igmtopicopener` | `\begin{igmtopicopener}[khóa]{tên}` | trang đôi mở chủ đề, luôn bắt đầu ở trang chẵn; khóa `photo`, `photo-y`, `width`, `height`, `rule-right` | có |
| `\igmpanelchapter` | `\igmpanelchapter[tên]{mã yêu cầu}` | một dòng chương trên bảng nội dung của trang mở | có |
| `igmsyllabus` | `\begin{igmsyllabus}[open=, chamfer-y=]` | bảng yêu cầu; `open=bottom` là mảnh ở chân trang trái, `open=top` là mảnh nối ở trang phải | có |
| `\igmsylentry` | `\igmsylentry{mã}{nội dung}` | một yêu cầu | có |
| `\igmsylcolumnbreak` | `\igmsylcolumnbreak` | sang cột của bảng yêu cầu | có |
| `igmhistorycard` | `\begin{igmhistorycard}[khóa]{tiêu đề}` | thẻ lịch sử toán học; khóa `top`, `bottom`, `narrow`, `pad` | có |
| `\igmportrait` | `\igmportrait[khóa]{tệp}{chú thích}` | chân dung trong thẻ, viết đầu tiên; khóa `width`, `height`, `right`, `top` | có |
| `\igmhistvar` | `\igmhistvar{x}` | biến trong thẻ lịch sử | có |
| `\igmhistop` | `\igmhistop{=}` | dấu phép tính trong thẻ lịch sử | có |
| `\igmtopic` | `\igmtopic{tên}` | mở chủ đề không có trang đôi; tối đa 9 chủ đề, mỗi chủ đề một màu | có |
| `igmcore` | `\begin{igmcore}` | phần chung: đường lề xanh | có |
| `igmextended` | `\begin{igmextended}` | phần mở rộng: đường lề tím | có |
| `\igminvestigation` | `\igminvestigation` | trang khám phá cuối chủ đề; cần có chủ đề trước đó | có |
| `\igminvestigationstep` | `\igminvestigationstep{số}{tên bước}` | tiêu đề một bước | có |
| `igminvquestions` | `\begin{igminvquestions}[spaced]` | câu hỏi đánh số, mỗi câu một `\item`; lồng được hai cấp | có |
| `\igmcalloutanchor` | `\igmcalloutanchor{tên}` | đặt mốc trên dòng chữ | có |
| `\igmcallout` | `\igmcallout[khóa]{lời}` | lời ghi tay ở lề, có mũi tên tới mốc; khóa `to` (bắt buộc), `shift`, `bend`, `width`, `at`, `tail`, `tip` | có |
| `\igmmarginfig` | `\igmmarginfig[khóa]{tệp}` | hình ở cột lề, viết ngay trước đoạn liên quan; khóa `width`, `height`, `x`, `shift` | có |
| `igmquestionfigure` | `\begin{igmquestionfigure}[khóa]` | lưới hình của một câu hỏi, mỗi hình một `\figitem[width=,height=]{tệp}{chú thích}`; khóa `columns`, `labels` | có |
| `\igmimage` | `\igmimage{tệp}{rộng}{cao}` | ảnh theo cỡ định sẵn; thiếu tệp thì vẽ khung giữ chỗ | có |
| `igmfullwidth` | `\begin{igmfullwidth}` | nội dung rộng hết khối chữ thay vì cột thân | có |
| `igmdottedtable` | `\begin{igmdottedtable}[khóa]` | bảng kẻ chấm; dạng sẵn `xy`, `bank`, `ladder`, hoặc `widths={{52bp},{44bp}}`; khóa khác `align`, `x`, `rowheight`, `headheight`, `headrow`, `headcol`; không ngắt trang | có |
| `igmfactorladder` | `\begin{igmfactorladder}` | bậc thang phân tích thừa số | có |
| `\igmtblvar` | `\igmtblvar{x}` | biến ở ô tiêu đề của bảng | có |
| `igmeqrow` | `\begin{igmeqrow}` | một hàng nhiều phương trình | có |
| `\igmeqsep` | `\igmeqsep` | khoảng ngăn trong `igmeqrow` | có |
| `\igmbookfrac` | `\igmbookfrac[thin, nolead]{a}{b}` | phân số đậm kiểu của sách, dùng cả ngoài toán | có |
| `\igmrecur` | `\igmrecur{3}` | dấu chấm trên chữ số tuần hoàn | có |
| `\igmnset` | `\igmnset` | tập số tự nhiên; tương tự với ba lệnh dưới | có |
| `\igmzset` | `\igmzset` | tập số nguyên | có |
| `\igmqset` | `\igmqset` | tập số hữu tỉ | có |
| `\igmrset` | `\igmrset` | tập số thực | có |
| `\igmminus` | `\igmminus` | dấu trừ trong dòng chữ | có |
| `\igmdegreesc` | `\igmdegreesc` | độ C, viết sau số | có |
| `\igmkeyterm` | `\igmkeyterm{chữ}` | thuật ngữ in đậm | có |
| `\igmleadin` | `\igmleadin{chữ}` | câu dẫn vào danh sách | có |
| `\igmdim` | `\igmdim{tên}` | số đo của gói, ví dụ `\igmdim{col/body-w}` là bề rộng cột thân | có |
| `\igmidx` | `\igmidx[sort=, range=]{mục!mục con}` | ghi một mục; tiếng Việt phải có `sort=` viết không dấu; `range=begin` và `range=end` cho dải trang | có |
| `\igmidxsee` | `\igmidxsee{mục}{đích}` | dòng "xem thêm" | có |
| `\igmprintbookindex` | `\igmprintbookindex` | in trang chỉ mục | có |
| `\igmtocback` | `\igmtocback{tên}{trang}` | thêm dòng cuối sách vào mục lục; trang để trống là trang hiện tại | có |

Tên có trong `api-map.json` nhưng không có dòng riêng trong tài liệu (phần lớn là lệnh LaTeX được định nghĩa lại): `chapter`, `chaptermark`, `cleardoublepage`, `contentsline`, `normalsize`, `section`, `sectionmark`, `string`, `tableofcontents`, `tcthemenext`, `textsuperscript`, `theHigmexercise`, `theHigmquestion`, `thechapter`, `theigmassessment`, `theigmexercise`, `theigmpart`, `theigmquestion`, `theigmwexample`.
