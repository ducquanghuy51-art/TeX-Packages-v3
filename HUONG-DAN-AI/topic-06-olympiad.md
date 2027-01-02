# topic-06-olympiad: Chuyên đề Olympic

Tệp này đủ để soạn tài liệu bằng kiểu sách `topic-06-olympiad`. Không cần đọc tệp nào khác trong kho.

**Người dùng:** đưa tệp này cho một AI kèm câu: *"Đọc tệp hướng dẫn này rồi soạn tài liệu LaTeX cho nội dung sau, chỉ trả về mã: …"*. Tự viết tay thì chép một mẫu bên dưới rồi thay chữ.

**AI:** chỉ dùng lệnh và khóa có trong tệp này, không tự đặt thêm, không tự vẽ khung, tự đánh số hay tự đổi màu. Trả về một tài liệu biên dịch được ngay. Việc kiểu sách không có thì nói thẳng là không có.

## 1. Khung tài liệu

```latex
\documentclass[style=topic-06-olympiad, mode=student]{tsbook}
\BookSetup{title={Tên sách}, author={Tên tác giả}, year=2026}
\begin{document}
% nội dung đặt ở đây
\end{document}
```

Biên dịch bằng `latexmk -lualatex tên-tệp.tex`, hoặc chạy `lualatex` ba lần; chạy ít hơn thì mục lục, số tham chiếu và khung trang trí chưa đúng chỗ. Tải https://ducquanghuy51-art.github.io/TeX-Packages-v3/tai-ve/topic-06-olympiad.zip, giải nén cạnh tài liệu; tệp nén có sẵn các gói tính toán. Không nạp gói nào khác bằng `\usepackage` để đổi phông, lề hay màu.

Tùy chọn viết trong ngoặc vuông của `\documentclass`:

- `mode`: bản cho học sinh, bản giáo viên, bản chỉ kèm đáp án; nhận `student`, `teacher`, `keyonly`, bỏ trống là `student`.
- `solutions`: lời giải của câu hỏi; auto: theo mode; nhận `auto`, `inline`, `end`, `hide`, bỏ trống là `auto`.
- `answers`: đáp án ngắn; auto: theo mode; nhận `auto`, `inline`, `end`, `hide`, bỏ trống là `auto`.
- `locale`: ngôn ngữ của các nhãn; nhận `vi`, `en`, bỏ trống là `vi`.
- `theme`: bảng màu của gói; nhận `egmo`, `springer`, `aops`, `classicbw`, bỏ trống là `egmo`.
- `paper`: khổ giấy: auto (theo gói), a4, a5, b5, letter hoặc khổ riêng của gói; nhận `a4`, `a5`, `b5`, `letter`, bỏ trống là `a4`.

## 2. Quy tắc viết

- Lệnh có dạng `\BookX[khóa=giá trị]{nội dung}` hoặc `\begin{BookX}[khóa=giá trị] ... \end{BookX}`. Khóa nào cũng bỏ được.
- Giá trị có dấu phẩy, dấu `=` hoặc ngoặc vuông phải bọc ngoặc nhọn: `title={Hàm số, đồ thị}`.
- Công thức đặt trong `$...$` hoặc `\[...\]`. Số thập phân kiểu Việt Nam viết `7{,}5`.
- Đừng gõ tay số chương, số ví dụ, số câu, chữ "Ví dụ", "Lời giải" hay "Câu 1": lệnh tự in. Muốn nhắc lại thì đặt `label=tên` rồi gọi `\BookRef{tên}`; lệnh này in cả chữ lẫn số, như "Ví dụ 1.2".
- `BookQuestion` đặt trong `BookExercise` hoặc `BookExam`. `BookChoice`, `BookParts`, `BookHint`, `BookAnswer`, `BookSolution` đặt trong `BookQuestion`. `BookSolution` còn đặt được trong `BookExample`.
- Luôn ghi đáp án và lời giải ngay trong câu hỏi: `mode=student` tự giấu, `mode=teacher` in ra. Lời giải của `BookExample` luôn in tại chỗ.
- Tên tệp ảnh trong mã mẫu, như `mo-chuong.png`, là ảnh bạn tự đặt cạnh tài liệu; không có ảnh thì bỏ khóa đó.

## 3. Mẫu một chương sách

```latex
\documentclass[style=topic-06-olympiad, mode=student]{tsbook}
\usepackage[draw]{fastfunc}
\BookSetup{title={Hàm số và đồ thị}, author={Tổ Toán}, year=2026}
\CalcSolveFunction{id=f, expr={x^3 - 3*x^2 - x + 3}}
\begin{document}
\BookCover
\BookToc

\BookChapter[intro={Từ một công thức, ta tìm nghiệm rồi vẽ đồ thị.}]{Hàm số bậc ba}
\begin{BookObjectives}
  \item Tìm được giao điểm của đồ thị với trục hoành.
  \item Đọc được tính đồng biến từ đồ thị.
\end{BookObjectives}

\BookSection{Nghiệm và đồ thị}
\begin{BookDefinition}[title={Nghiệm của hàm số}, label=dn:nghiem]
  Số $x_0$ là nghiệm của $f$ nếu $f(x_0) = 0$.
\end{BookDefinition}
\begin{BookTheorem}[kind=property, title={Số nghiệm}]
  Hàm số bậc ba có ít nhất một nghiệm thực.
\end{BookTheorem}
\BookNote[kind=tip]{Thử các ước của hệ số tự do trước.}
\begin{BookExample}[title={Hàm bậc ba}, label=vd:bacba]
  Tìm giao điểm của đồ thị $y = x^3 - 3x^2 - x + 3$ với trục hoành.
  \begin{BookSolution}
    Phân tích $y = (x+1)(x-1)(x-3)$. Theo \BookRef{dn:nghiem},
    các hoành độ giao điểm là $\CalcPrint{from=f.roots}$.
  \end{BookSolution}
\end{BookExample}
\begin{BookFigure}[caption={Đồ thị $y = x^3 - 3x^2 - x + 3$}]
  \CalcDrawFunction{id=f}
\end{BookFigure}

\begin{BookExercise}[title={Luyện tập}, lead={Làm lần lượt từng câu.}]
  \begin{BookQuestion}[type=mcq, level=recall]
    Số nghiệm của $x^2 - 4 = 0$ là
    \BookChoice{$0$} \BookChoice{$1$}
    \BookChoice[correct]{$2$} \BookChoice{$3$}
  \end{BookQuestion}
  \begin{BookQuestion}[level=apply]
    Cho $g(x) = x^2 - 4x + 3$.
    \begin{BookParts}
      \item Tìm nghiệm của $g$.
      \item Tìm giá trị nhỏ nhất của $g$.
    \end{BookParts}
    \begin{BookHint} Làm như \BookRef{vd:bacba}. \end{BookHint}
    \BookAnswer{$1$ và $3$; $-1$}
    \begin{BookSolution}
      $g(x) = (x-1)(x-3) = (x-2)^2 - 1$.
    \end{BookSolution}
  \end{BookQuestion}
\end{BookExercise}

\begin{BookSummary}
  Nghiệm của $f$ là hoành độ giao điểm của đồ thị với trục hoành.
\end{BookSummary}
\end{document}
```

Trong mẫu, `fastfunc` là gói tính toán: tự giải, in số và vẽ hình. Cần nó thì đưa thêm tệp `fastfunc.md` cho AI. Bảng biến thiên luôn vẽ bằng gói này, hình tự theo nét của kiểu sách: `\CalcDrawVariation{at={-inf, 0, 2, +inf}, signs={-, +, -}, values={+inf, -1, 3, -inf}}`. Không dùng gói tính toán thì đặt hình TikZ hoặc `\includegraphics` vào `BookFigure`.

## 4. Mẫu một đề thi

```latex
\documentclass[style=topic-06-olympiad, mode=teacher]{tsbook}
\BookSetup{title={Đề kiểm tra}, author={Tổ Toán}, year=2026}
\begin{document}
\begin{BookExam}[title={Kiểm tra giữa kỳ}, code=101, time={45 phút}, marks=10]
  \begin{BookQuestion}[type=mcq, marks=2, level=recall]
    Đạo hàm của $y = x^3$ là
    \BookChoice{$x^2$} \BookChoice[correct]{$3x^2$}
    \BookChoice{$3x$} \BookChoice{$x^3$}
  \end{BookQuestion}
  \begin{BookQuestion}[type=tf, marks=2, level=understand]
    Cho hàm số $y = x^2$.
    \BookChoice[correct]{Đồ thị nhận trục tung làm trục đối xứng.}
    \BookChoice{Hàm số đồng biến trên $\mathbb R$.}
  \end{BookQuestion}
  \begin{BookQuestion}[type=short, marks=2, level=apply]
    Tính $\int_0^3 (x^2 + 1)\,dx$.
    \BookAnswer{$12$}
  \end{BookQuestion}
  \begin{BookQuestion}[type=essay, marks=4, level=advanced]
    Tìm $m$ để $y = x^3 - 3mx$ có hai cực trị.
    \begin{BookSolution}
      $y' = 3x^2 - 3m$ có hai nghiệm phân biệt khi $m > 0$.
    \end{BookSolution}
  \end{BookQuestion}
\end{BookExam}
\BookPrintAnswers
\BookPrintSolutions
\end{document}
```

## 5. Lệnh chung

Bốn khóa dùng ở nhiều lệnh: `title` là tên in ở đầu; `number` là số thứ tự, bỏ trống thì tự đếm, `none` là không đánh số; `label` là tên để gọi bằng `\BookRef`; `short` là tên ngắn cho mục lục và đầu trang.

### Sách

- `\BookCover[khóa]`: Trang bìa. Tên sách, tác giả và năm lấy từ \BookSetup; mỗi kiểu sách tự dàn trang. Khóa `title`, `subtitle`, `author`, `publisher`, `year`.
- `\BookToc[khóa]`: Mục lục, tự gom từ chương, mục và tiểu mục. Khóa `title`.
- `\BookChapter[khóa]{tên}`: Mở một chương: đánh số, đưa vào mục lục và đầu trang. Khóa `short`, `number`, `label`.
  - `intro`: lời dẫn.
  - `image`: tệp ảnh mở chương.
- `\BookSection[khóa]{tên}`: Một mục trong chương. Khóa `short`, `number`, `label`.
  - `intro`: lời dẫn.
- `\BookSubsection[khóa]{tên}`: Một tiểu mục trong mục. Khóa `short`, `number`, `label`. Kiểu sách này không dùng `number`, `short`.
- `\BookRef[khóa]{nhãn}`: Nhắc lại một định lý, ví dụ hay hình theo nhãn. Số luôn đúng, kể cả khi bạn thêm bớt nội dung.
  - `form`: in đủ chữ và số, chỉ số, hay số trang; nhận `full`, `number`, `page`, bỏ trống là `full`.
- `\BookTerm{thuật ngữ}`: Thuật ngữ trong câu, viết ở chỗ nêu tên lần đầu.
- `\BookKey{chữ trên phím}`: Một phím máy tính cầm tay; viết liền nhau thành dãy phím.
- `\BookBlank[khóa]{đáp án}`: Chỗ trống để điền. Bản học sinh để trống; bản giáo viên và lời giải in đáp án tại chỗ, trong ô hay trên nét gạch tùy kiểu sách. Đáp án là chữ thường: công thức thì viết trong dấu đô la. Trong BookQuestion, đáp án tự vào bảng đáp án cuối sách; câu có BookAnswer thì bảng chỉ lấy BookAnswer.
  - `width`: bỏ trống thì theo kiểu sách; đáp án dài hơn thì tự nới.
- `\begin{BookObjectives}[khóa] ... \end{BookObjectives}`: Danh sách mục tiêu, thường đặt đầu chương. Khóa `title`.
- `\begin{BookSummary}[khóa] ... \end{BookSummary}`: Phần tóm tắt cuối chương. Khóa `title`.
- `\begin{BookDefinition}[khóa] ... \end{BookDefinition}`: Định nghĩa có đánh số. Khóa `title`, `number`, `label`.
- `\begin{BookTheorem}[khóa] ... \end{BookTheorem}`: Định lý, bổ đề, mệnh đề, hệ quả, tính chất hoặc quy tắc: chọn bằng khóa kind. Khóa `title`, `number`, `label`.
  - `kind`: loại; nhận `theorem`, `lemma`, `proposition`, `corollary`, `property`, `rule`, bỏ trống là `theorem`.
- `\begin{BookProof}[khóa] ... \end{BookProof}`: Chứng minh, có dấu kết thúc theo kiểu sách. Khóa `title`.
- `\begin{BookConcept}[khóa] ... \end{BookConcept}`: Khung kiến thức trọng tâm, không đánh số. Khóa `title`.
- `\begin{BookExample}[khóa] ... \end{BookExample}`: Ví dụ có đánh số. Đặt BookSolution bên trong để viết lời giải. Khóa `title`, `number`, `label`.
- `\BookNote[khóa]{chữ}`: Ghi chú ngắn, mẹo hoặc cảnh báo: chọn bằng khóa kind. Khóa `title`.
  - `kind`: loại; nhận `note`, `tip`, `warning`, bỏ trống là `note`.
- `\begin{BookFigure}[khóa] ... \end{BookFigure}`: Hình có chú thích và số. Bên trong là hình bất kỳ, kể cả hình do gói tính toán vẽ. Khóa `number`, `label`. Kiểu sách này không dùng `place`.
  - `caption`: chú thích.
- `\BookSideFigure[khóa]{chữ}{hình}`: Chữ bên trái, hình bên phải, cho đề bài hay lời giải ngắn. Khối không ngắt trang và hình không có số; hình cần số, chú thích thì dùng BookFigure.
  - `width`: phần bề ngang dòng dành cho hình; bỏ trống thì theo kiểu sách.
- `\BookExplain{công thức}{lý do}`: Một dòng biến đổi kèm lý do. Công thức không cần dấu đô la; dài quá thì lý do tự xuống dưới, lý do để trống thì công thức chiếm cả dòng.
- `\begin{BookExercise}[khóa] ... \end{BookExercise}`: Một tập bài; các câu hỏi bên trong đếm lại từ 1. Khóa `title`, `number`, `label`.
  - `lead`: lời dẫn chung cho các câu.
  - `resume`: đếm câu tiếp theo tập bài trước; nhận `true`, `false`, bỏ trống là `false`.
- `\begin{BookQuestion}[khóa] ... \end{BookQuestion}`: Một câu hỏi: tự luận, trắc nghiệm, đúng sai, trả lời ngắn. Có thể ghi điểm và mức độ. Khóa `title`, `number`, `label`.
  - `type`: tự luận, trắc nghiệm, đúng sai, trả lời ngắn, viết dài; nhận `open`, `mcq`, `tf`, `short`, `essay`, bỏ trống là `open`.
  - `marks`: điểm.
  - `level`: mức độ; nhận `none`, `recall`, `understand`, `apply`, `advanced`, bỏ trống là `none`.
- `\begin{BookParts} ... \end{BookParts}`: Các ý a, b, c trong một câu hỏi.
- `\begin{BookSolution}[khóa] ... \end{BookSolution}`: Lời giải của ví dụ hoặc câu hỏi chứa nó. Lời giải của ví dụ luôn in tại chỗ; của câu hỏi thì tùy bản học sinh hay giáo viên. Khóa `title`.
  - `show`: auto: ví dụ luôn in tại chỗ, câu hỏi theo tùy chọn solutions; nhận `auto`, `inline`, `end`, `hide`, bỏ trống là `auto`.
- `\begin{BookHint}[khóa] ... \end{BookHint}`: Gợi ý cho một câu hỏi. Khóa `title`.
- `\BookAnswer{đáp án}`: Đáp án ngắn của câu hỏi. Bản học sinh giấu đi, bản giáo viên in ra.
- `\BookPrintSolutions[khóa]`: In mọi lời giải đã gom, thường đặt cuối chương hoặc cuối sách. Khóa `title`.
- `\BookSource{nguồn}`: Nguồn của câu hỏi hay tư liệu, đặt cuối nội dung. Mỗi kiểu sách tự chọn chỗ và cỡ chữ.
- `\BookScore{số}`: Điểm của một bước trong lời giải. Chỉ ghi số, phẩy hay chấm đều được; số âm là mức trừ. Khi câu hỏi có marks, lõi cộng các mốc dương và cảnh báo nếu tổng không khớp.
- `\begin{BookSimilar}[khóa] ... \end{BookSimilar}`: Bài luyện tương tự, đặt sau ví dụ hay lời giải. Khóa answer là đáp số để người học tự kiểm tra, in ở mọi bản. Khóa `title`.
  - `answer`: đáp số để tự kiểm tra; in ở mọi bản.
- `\begin{BookExtend}[khóa] ... \end{BookExtend}`: Phần mở rộng, không bắt buộc với mọi người học. Khóa `title`.
  - `kind`: loại; nhận `extension`, `challenge`, bỏ trống là `extension`.
- `\BookStep[khóa]{chữ}`: Một bước của lời giải hay phương pháp. Lõi tự đếm, và đếm lại từ 1 ở mỗi khối chứa nó; không gõ số. Khóa `title`.
- `\begin{BookExplore}[khóa] ... \end{BookExplore}`: Hoạt động khám phá trước khi vào kiến thức, có số theo chương. Khóa `title`, `number`, `label`.
- `\begin{BookBiography}[khóa] ... \end{BookBiography}`: Tiểu sử một nhân vật. Nội dung là lời giới thiệu; dòng nào bỏ trống khóa thì không in. Khóa `title`.
  - `name`: tên nhân vật.
  - `years`: năm sinh, năm mất.
  - `role`: nghề hoặc nơi công tác.
  - `image`: tệp chân dung.
  - `credit`: nguồn của ảnh.
- `\begin{BookTable}[khóa] ... \end{BookTable}`: Bảng có số và chú thích. Nội dung là các hàng, như trong tabular; mỗi kiểu sách tự kẻ nét và tô màu. Cột X tự xuống dòng và làm bảng rộng hết dòng. Khóa `number`, `label`.
  - `caption`: chú thích.
  - `columns`: canh cột: l, c, r, X (tự xuống dòng); ví dụ l c X.
  - `head`: hàng đầu, ô ngăn bằng &.
  - `note`: ghi chú dưới bảng.
- `\BookIndex[khóa]{mục}`: Ghi một mục vào chỉ mục, không in gì tại chỗ. Mục con viết sau dấu chấm than. Số trang luôn tự lấy.
  - `see`: mục cần xem, thay cho số trang.
  - `sort`: chữ dùng để xếp thứ tự; bỏ trống thì theo mục.
  - `range`: mục kéo dài nhiều trang; nhận `none`, `begin`, `end`, bỏ trống là `none`.
- `\BookPrintIndex[khóa]`: In chỉ mục, xếp theo thứ tự chữ Việt: a, ă, â, b, c, d, đ... Trang liền nhau được gộp. Cần biên dịch hai lần. Khóa `title`.

### Đề thi

- `\begin{BookExam}[khóa] ... \end{BookExam}`: Một đề thi: tên, mã đề, thời gian, tổng điểm. Khóa `title`, `number`, `label`.
  - `code`: mã đề.
  - `time`: thời gian làm bài.
  - `marks`: tổng điểm.
- `\BookChoice[khóa]{phương án}`: Phương án trắc nghiệm, hoặc các ý đúng sai khi câu hỏi có type=tf.
  - `correct`: đánh dấu phương án đúng; nhận `true`, `false`, bỏ trống là `false`.
- `\BookPrintAnswers[khóa]`: In bảng đáp án đã gom. Khóa `title`.

### Sổ ghi chép

- `\begin{BookCue}[khóa] ... \end{BookCue}`: Câu hỏi gợi nhớ, đặt ở cột lề của sổ ghi chép. Khóa `title`.
- `\begin{BookRecall}[khóa] ... \end{BookRecall}`: Phần tự nhắc lại sau khi học. Khóa `title`.

## 6. Lệnh riêng của kiểu sách này

Chỉ `topic-06-olympiad` có các lệnh dưới đây; đổi `style` thì phải bỏ chúng. Dùng xen với lệnh chung.

### Bìa và đầu sách

- `\olcoverfigure{hình}`: Hình giữa bìa; đặt trước \BookCover.
  - `{hình}`: mã TikZ hoặc ảnh

Bìa có hình. Hình học phẳng vẽ bằng gói tính toán: nạp thêm fastgeo với tùy chọn draw. Nét theo kiểu sách; điểm đã khai là tọa độ TikZ cùng tên.

```latex
\olcoverfigure{%
  \GeoSolveTriangle{id=T, points={A = (2.2, 5.2), B = (0, 0), C = (7, 0)}}
  \GeoSolvePoint{id=O, triangle=T, which=circumcenter}
  \begin{TCFigure}[figure-width=5.4cm, padding=0.5]
    \GeoDrawCircle{triangle=T, which=circumcircle}
    \GeoDrawTriangle{id=T, labels}
    \GeoDrawPoint{id=O, labels, label-position=right}
  \end{TCFigure}}
\BookCover
```

- `\ollistoftheorems`: Danh mục mọi BookTheorem có số.

Danh mục của các định lý trong tệp này.

```latex
\clearpage
\ollistoftheorems
\begin{BookTheorem}[title={Bất đẳng thức Cauchy--Schwarz}]
  $\bigl(\sum a_ib_i\bigr)^2\le\bigl(\sum a_i^2\bigr)\bigl(\sum b_i^2\bigr)$.
\end{BookTheorem}
\begin{BookTheorem}[title={Định lý Fermat nhỏ}]
  Nếu $p$ là số nguyên tố thì $p\mid a^p-a$ với mọi số nguyên $a$.
\end{BookTheorem}
```

- `\begin{olnotationtable}`: Bảng quy ước ký hiệu.
- `\olnotationgroup{nhóm}`: Tên nhóm trong bảng.
  - `{nhóm}`: tên
- `\olnotation{ký hiệu}{nghĩa}`: Một dòng của bảng.
  - `{ký hiệu}`: không cần dấu đô la
  - `{nghĩa}`: lời giải thích
- `\olord`: Cấp của một số theo môđun.
- `\olvp[số nguyên tố]`: Số mũ của số nguyên tố p.
  - `[số nguyên tố]`: bỏ trống là p
- `\ollegendre{a}{p}`: Ký hiệu Legendre.
  - `{a}`: số trên
  - `{p}`: số nguyên tố ở dưới
- `\ollcm`: Bội chung nhỏ nhất.
- `\olpow`: Phương tích.
- `\olradaxis`: Trục đẳng phương.
- `\olcrossratio{A}{B}{C}{D}`: Tỉ số kép.
  - `{A}`: điểm thứ nhất
  - `{B}`: điểm thứ hai
  - `{C}`: điểm thứ ba
  - `{D}`: điểm thứ tư
- `\oldirectedangle`: Góc định hướng.
- `\olsumcyc`: Tổng hoán vị vòng quanh.
- `\olsumsym`: Tổng đối xứng.

Mọi ký hiệu của gói.

```latex
\clearpage
\begin{olnotationtable}
  \olnotationgroup{Số học}
  \olnotation{\olord_p(a)}{cấp của $a$ theo môđun $p$}
  \olnotation{\olvp(n),\ \olvp[2](n)}{số mũ của $p$, của $2$ trong phân tích của $n$}
  \olnotation{\ollegendre{a}{p}}{ký hiệu Legendre}
  \olnotation{\ollcm(a,b)}{bội chung nhỏ nhất của $a$ và $b$}
  \olnotationgroup{Hình học}
  \olnotation{\olpow_{P/(O)}}{phương tích của điểm $P$ đối với đường tròn $(O)$}
  \olnotation{\olradaxis(O_1,O_2)}{trục đẳng phương của hai đường tròn}
  \olnotation{\olcrossratio{A}{B}{C}{D}}{tỉ số kép của bốn điểm thẳng hàng}
  \olnotation{\oldirectedangle(\ell_1,\ell_2)}{góc định hướng giữa hai đường thẳng}
  \olnotationgroup{Đại số}
  \olnotation{\olsumcyc f(a,b,c)}{tổng hoán vị vòng quanh}
  \olnotation{\olsumsym f(a,b,c)}{tổng trên mọi hoán vị của $(a,b,c)$}
\end{olnotationtable}
```

### Bài toán

- `\olrating{khóa}`: Độ khó và phân môn; đặt ngay trước BookExample hoặc BookQuestion, dùng cho một bài.
  - `{khóa}`: các khóa mohs, stars, tag
  - `mohs=`: độ khó theo thang MOHS; số, bỏ trống là `trống`
  - `stars=`: độ khó theo số sao; số, bỏ trống là `trống`
  - `tag=`: phân môn hoặc nguồn; chữ, bỏ trống là `trống`

Thang MOHS.

```latex
\olrating{mohs=30, tag={Bất đẳng thức}}
\begin{BookExample}[title={IMO 2001, Bài 2}]
  Cho $a,b,c>0$. Chứng minh rằng
  $\dfrac{a}{\sqrt{a^2+8bc}}+\dfrac{b}{\sqrt{b^2+8ca}}+\dfrac{c}{\sqrt{c^2+8ab}}\ge1$.
\end{BookExample}
```

Số sao.

```latex
\olrating{stars=3, tag={Phương trình hàm}}
\begin{BookExample}
  Tìm tất cả hàm liên tục $f:\mathbb R\to\mathbb R$ thỏa mãn $f\bigl(x+f(y)\bigr)=f(x)+y$ với mọi $x,y$.
\end{BookExample}
```

- `\begin{olmotivation}[tên]`: Phân tích cách nghĩ.
  - `[tên]`: bỏ trống là tên có sẵn
- `\olwalkstep{số}{tên bước}`: Một bước trong olmotivation.
  - `{số}`: số thứ tự
  - `{tên bước}`: tên

Hai bước.

```latex
\begin{olmotivation}
  \olwalkstep{1}{Nhận diện cấu trúc}
  Bất đẳng thức thuần nhất bậc $0$, dấu bằng tại $a=b=c$.
  \olwalkstep{2}{Tìm đánh giá từng số hạng}
  Tìm $r$ sao cho $\dfrac{a}{\sqrt{a^2+8bc}}\ge\dfrac{a^r}{a^r+b^r+c^r}$; thử được $r=\frac43$.
\end{olmotivation}
```

Đặt tên.

```latex
\begin{olmotivation}[Vì sao nghĩ tới Hölder?]
  Mẫu có căn bậc hai, nên lũy thừa ba của tổng sẽ khử được căn.
\end{olmotivation}
```

- `\begin{olpostmortem}[tên]`: Bình luận sau lời giải.
  - `[tên]`: bỏ trống là tên có sẵn

Tên có sẵn.

```latex
\begin{olpostmortem}
  Bài toán có nhiều lời giải: dùng Hölder, dùng đánh giá tiếp tuyến, hoặc phản chứng.
\end{olpostmortem}
```

- `\begin{olclaim}[tên]`: Khẳng định trung gian, đếm lại ở mỗi BookProof và BookSolution.
  - `[tên]`: in trong ngoặc sau số
- `\begin{olclaimproof}[tên]`: Chứng minh của khẳng định.
  - `[tên]`: bỏ trống là tên có sẵn

Hai khẳng định trong một chứng minh.

```latex
\begin{BookProof}
  Đặt $A=\sum a_i^2$, $B=\sum b_i^2$, $C=\sum a_ib_i$ và xét $A>0$.
  \begin{olclaim}
    Với mọi số thực $t$ ta có $(At-C)^2+(AB-C^2)\ge0$.
  \end{olclaim}
  \begin{olclaimproof}
    Nhân hai vế của $\sum(a_it-b_i)^2=At^2-2Ct+B\ge0$ với $A$.
  \end{olclaimproof}
  \begin{olclaim}[Chọn điểm rơi]
    Với $t=C/A$ ta được $AB\ge C^2$.
  \end{olclaim}
\end{BookProof}
```

- `\begin{olfeqlist}[tên]`: Bảng các phép thế của phương trình hàm.
  - `[tên]`: bỏ trống là P(x,y)
- `\olfeqsub[nhãn]{phép thế}{hệ quả}`: Một dòng của bảng.
  - `[nhãn]`: dùng với \ref
  - `{phép thế}`: không cần dấu đô la
  - `{hệ quả}`: không cần dấu đô la

Ba phép thế.

```latex
\begin{olfeqlist}[P(x,y)]
  \olfeqsub[f:inj]{x\gets0}{f\bigl(f(y)\bigr)=f(0)+y}
  \olfeqsub[f:zero]{y\gets0}{f\bigl(x+f(0)\bigr)=f(x)}
  \olfeqsub{y\gets f(y)}{f(x+y)=f(x)+f(y)}
\end{olfeqlist}
Từ (\ref{f:inj}) hàm $f$ đơn ánh, kết hợp (\ref{f:zero}) được $f(0)=0$.
```

- `\begin{olconstruction}{mục tiêu}`: Bài cực trị tổ hợp, gồm chặn và cấu hình.
  - `{mục tiêu}`: đại lượng cần tìm
- `\olconbound[tên]{chặn}`: Phần chứng minh chặn.
  - `[tên]`: bỏ trống là tên có sẵn
  - `{chặn}`: chặn cần chứng minh
- `\olconattain[tên]{giá trị}`: Phần cấu hình đạt dấu bằng.
  - `[tên]`: bỏ trống là tên có sẵn
  - `{giá trị}`: giá trị đạt được
- `\olconconclude{kết luận}`: Kết luận.
  - `{kết luận}`: câu kết

Đủ ba phần.

```latex
\begin{olconstruction}{Số quân xe tối đa trên bàn cờ $8\times8$}
  \olconbound{$\le8$}
  Mỗi hàng chứa nhiều nhất một quân xe.
  \olconattain{$=8$}
  Đặt các quân xe trên đường chéo chính.
  \olconconclude{Số quân xe lớn nhất đôi một không ăn nhau là $8$.}
\end{olconstruction}
```

- `\begin{oltechniqueatlas}{tên}`: Bảng tổng kết phương pháp.
  - `{tên}`: tên bảng
- `\olatlasrow{dấu hiệu}{định lý}{kỹ thuật}`: Một dòng của bảng.
  - `{dấu hiệu}`: dấu hiệu nhận biết
  - `{định lý}`: công cụ
  - `{kỹ thuật}`: cách dùng

Hai dòng.

```latex
\begin{oltechniqueatlas}{Bất đẳng thức và tổ hợp}
  \olatlasrow{Tổng dạng $\frac{a^2}{x}$}{Cauchy--Schwarz}{Đưa về $\frac{(\sum a)^2}{\sum x}$}
  \olatlasrow{Bàn cờ, lát gạch}{Tô màu, bất biến}{Đếm số ô mỗi màu}
\end{oltechniqueatlas}
```

### Đồ thị, bàn cờ, đồ thị tổ hợp

- `\begin{olplot}[tùy chọn]`: Hệ trục của gói.
  - `[tùy chọn]`: tùy chọn của axis trong pgfplots

Dãy lặp và đường thẳng y = x. Tiếp tuyến và đường mạng nhện vẽ bằng gói tính toán: \CalcDrawCalculus{op=tangent}, \SeqDrawFormula{view=cobweb}.

```latex
\begin{olplot}[xmin=0,xmax=1,ymin=0,ymax=0.8,
    declare function={f(\x)=2.8*\x*(1-\x);}]
  \addplot[olympcurve,domain=0:1,samples=80]{f(x)};
  \addplot[olympidentity,domain=0:1,samples=2]{x};
\end{olplot}
```

- `\olgrid[khóa]{hàng}{cột}{các ô}`: Lưới ô vuông; gốc ở góc trên bên trái.
  - `[khóa]`: các khóa bên dưới
  - `{hàng}`: số hàng
  - `{cột}`: số cột
  - `{các ô}`: hàng/cột/màu/chữ, cách nhau bằng dấu phẩy; không tô thì ghi dấu trừ
  - `cell=`: cạnh ô; độ dài, bỏ trống là `7mm`
  - `chess=`: tô kiểu bàn cờ; nhận `true`, `false`, bỏ trống là `false`
  - `swap=`: đổi chỗ ô đậm và ô nhạt; nhận `true`, `false`, bỏ trống là `false`
  - `dark=`: màu ô đậm; màu, bỏ trống là `olNavy!16`
  - `light=`: màu ô nhạt; màu, bỏ trống là `white`
  - `font=`: chữ trong ô; lệnh cỡ chữ, bỏ trống là `\small`
- `\olbrick[kiểu]{hàng 1}{cột 1}{hàng 2}{cột 2}`: Viên gạch phủ các ô, vẽ sau olgrid.
  - `[kiểu]`: kiểu TikZ
  - `{hàng 1}`: ô đầu
  - `{cột 1}`: ô đầu
  - `{hàng 2}`: ô cuối
  - `{cột 2}`: ô cuối

Bàn cờ bỏ hai góc với hai quân domino.

```latex
\begin{tikzpicture}
  \olgrid[chess=true, cell=6mm]{8}{8}{1/1/olCrimson!30/$\times$,8/8/olCrimson!30/$\times$}
  \olbrick{1}{2}{1}{3}
  \olbrick{2}{1}{3}{1}
\end{tikzpicture}
```

Đổi màu, đổi chỗ ô đậm nhạt và cỡ chữ.

```latex
\begin{tikzpicture}
  \olgrid[chess=true, swap=true, dark=olTeal!40, light=olTeal!8, font=\footnotesize]{4}{4}{1/1/-/a,2/3/-/b}
\end{tikzpicture}
```

- `\olgridmod[khóa]{hàng}{cột}{k}`: Tô màu và ghi số theo (hàng + cột) chia lấy dư.
  - `[khóa]`: nhận các khóa của olgrid
  - `{hàng}`: số hàng
  - `{cột}`: số cột
  - `{k}`: số chia, tối đa 4

Chia lấy dư cho 3.

```latex
\begin{tikzpicture} \olgridmod[cell=7mm]{5}{5}{3} \end{tikzpicture}
```

- `\olngon[kiểu]{n}{R}{tên}`: n đỉnh đều trên đường tròn, đỉnh đầu ở trên cùng.
  - `[kiểu]`: gvertex, gvertex A hoặc gvertex B; bỏ trống là gvertex
  - `{n}`: số đỉnh
  - `{R}`: bán kính
  - `{tên}`: tên chung của các đỉnh; đỉnh thứ nhất của v là v1

Lục giác có tam giác tô đậm.

```latex
\begin{tikzpicture}
  \olngon{6}{1.5}{v}
  \foreach \i/\j in {1/2,2/3,3/4,4/5,5/6,6/1}{\draw[gedge] (v\i)--(v\j);}
  \draw[gedge,ghighlight] (v1)--(v3) (v3)--(v5) (v5)--(v1);
\end{tikzpicture}
```

- `\olngonat[kiểu]{góc}{n}{R}{tên}`: Như olngon, tự chọn góc của đỉnh đầu.
  - `[kiểu]`: bỏ trống là gvertex
  - `{góc}`: góc của đỉnh đầu, tính bằng độ
  - `{n}`: số đỉnh
  - `{R}`: bán kính
  - `{tên}`: tên chung của các đỉnh
- `\olngonlabel{số}`: Nhãn đỉnh; đổi bằng \renewcommand.
  - `{số}`: số thứ tự của đỉnh

Tam giác bắt đầu từ góc 210 độ, đỉnh ghi chữ.

```latex
\begin{tikzpicture}
  \renewcommand\olngonlabel[1]{$u_#1$}
  \olngonat[gvertex B]{210}{3}{1.2}{w}
  \draw[gedge] (w1)--(w2)--(w3)--(w1);
\end{tikzpicture}
```

### Tài liệu tham khảo

- `\begin{olbib}`: Danh sách tài liệu.
- `\olbibitem{khóa}{tác giả}{tên}{nơi in}`: Một mục; trích dẫn bằng \cite.
  - `{khóa}`: tên dùng với \cite
  - `{tác giả}`: tác giả
  - `{tên}`: tên sách
  - `{nơi in}`: nhà xuất bản và năm

Hai cuốn sách và một chỗ trích dẫn.

```latex
\clearpage
Nhiều bài tập trong chương lấy từ \cite{engel}.
\begin{olbib}
  \olbibitem{hardy}{G. H. Hardy, E. M. Wright}{An Introduction to the Theory of Numbers}{Oxford University Press, 2008}
  \olbibitem{engel}{Arthur Engel}{Problem-Solving Strategies}{Springer, 1998}
\end{olbib}
```
