# school-10-alevel-pure: Giáo khoa A Level Pure Mathematics 1

Tệp này đủ để soạn tài liệu bằng kiểu sách `school-10-alevel-pure`. Không cần đọc tệp nào khác trong kho.

**Người dùng:** đưa tệp này cho một AI kèm câu: *"Đọc tệp hướng dẫn này rồi soạn tài liệu LaTeX cho nội dung sau, chỉ trả về mã: …"*. Tự viết tay thì chép một mẫu bên dưới rồi thay chữ.

**AI:** chỉ dùng lệnh và khóa có trong tệp này, không tự đặt thêm, không tự vẽ khung, tự đánh số hay tự đổi màu. Trả về một tài liệu biên dịch được ngay. Việc kiểu sách không có thì nói thẳng là không có.

## 1. Khung tài liệu

```latex
\documentclass[style=school-10-alevel-pure, mode=student]{tsbook}
\BookSetup{title={Tên sách}, author={Tên tác giả}, year=2026}
\begin{document}
% nội dung đặt ở đây
\end{document}
```

Biên dịch bằng `latexmk -lualatex tên-tệp.tex`, hoặc chạy `lualatex` ba lần; chạy ít hơn thì mục lục, số tham chiếu và khung trang trí chưa đúng chỗ. Tải https://ducquanghuy51-art.github.io/TeX-Packages-v3/tai-ve/school-10-alevel-pure.zip, giải nén cạnh tài liệu; tệp nén có sẵn các gói tính toán. Không nạp gói nào khác bằng `\usepackage` để đổi phông, lề hay màu.

Tùy chọn viết trong ngoặc vuông của `\documentclass`:

- `mode`: bản cho học sinh, bản giáo viên, bản chỉ kèm đáp án; nhận `student`, `teacher`, `keyonly`, bỏ trống là `student`.
- `solutions`: lời giải của câu hỏi; auto: theo mode; nhận `auto`, `inline`, `end`, `hide`, bỏ trống là `auto`.
- `answers`: đáp án ngắn; auto: theo mode; nhận `auto`, `inline`, `end`, `hide`, bỏ trống là `auto`.
- `locale`: ngôn ngữ của các nhãn; nhận `vi`, `en`, bỏ trống là `vi`.
- `output`: đọc trên màn hình hay in; nhận `auto`, `screen`, `print`, bỏ trống là `auto`.
- `fonts`: phông tự do hay phông bản quyền; nhận `free`, `licensed`, bỏ trống là `free`.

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
\documentclass[style=school-10-alevel-pure, mode=student]{tsbook}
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
\documentclass[style=school-10-alevel-pure, mode=teacher]{tsbook}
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
- `\BookSubsection[khóa]{tên}`: Một tiểu mục trong mục. Khóa `short`, `number`, `label`. Kiểu sách này không dùng `number`.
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
- `\begin{BookFigure}[khóa] ... \end{BookFigure}`: Hình có chú thích và số. Bên trong là hình bất kỳ, kể cả hình do gói tính toán vẽ. Khóa `number`, `label`.
  - `caption`: chú thích.
  - `place`: trong khối chữ, ở lề, hay tràn rộng; nhận `text`, `margin`, `wide`, bỏ trống là `text`.
- `\BookSideFigure[khóa]{chữ}{hình}`: Chữ bên trái, hình bên phải, cho đề bài hay lời giải ngắn. Khối không ngắt trang và hình không có số; hình cần số, chú thích thì dùng BookFigure.
  - `width`: phần bề ngang dòng dành cho hình; bỏ trống thì theo kiểu sách.
- `\BookExplain{công thức}{lý do}`: Một dòng biến đổi kèm lý do. Công thức không cần dấu đô la; dài quá thì lý do tự xuống dưới, lý do để trống thì công thức chiếm cả dòng.
- `\begin{BookExercise}[khóa] ... \end{BookExercise}`: Một tập bài; các câu hỏi bên trong đếm lại từ 1. Khóa `title`, `number`, `label`.
  - `lead`: lời dẫn chung cho các câu.
  - `resume`: đếm câu tiếp theo tập bài trước; nhận `true`, `false`, bỏ trống là `false`.
- `\begin{BookQuestion}[khóa] ... \end{BookQuestion}`: Một câu hỏi: tự luận, trắc nghiệm, đúng sai, trả lời ngắn. Có thể ghi điểm và mức độ. Khóa `title`, `number`, `label`. Kiểu sách này không dùng `level`.
  - `type`: tự luận, trắc nghiệm, đúng sai, trả lời ngắn, viết dài; nhận `open`, `mcq`, `tf`, `short`, `essay`, bỏ trống là `open`.
  - `marks`: điểm.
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

Chỉ `school-10-alevel-pure` có các lệnh dưới đây; đổi `style` thì phải bỏ chúng. Dùng xen với lệnh chung.

### Kiến thức cần có và khám phá

- `\begin{apmprereq}`: Bảng ba cột “Kiến thức cần có”, đặt sau mục tiêu của chương.
- `\apmprereqrow{ở đâu}{cần làm được gì}{câu kiểm tra}`: Một hàng của bảng.
  - `{ở đâu}`: kiến thức học ở phần nào
  - `{cần làm được gì}`: việc phải làm được
  - `{câu kiểm tra}`: viết bằng \apmcellq và \apmcellpart
- `\apmcellq{số}{câu hỏi}`: Câu hỏi trong cột thứ ba.
  - `{số}`: số câu
  - `{câu hỏi}`: đề
- `\apmcellpart[thêm]{chữ}{nội dung}`: Một ý của câu hỏi.
  - `[thêm]`: khoảng cộng phía trên, dùng khi ý có phân số
  - `{chữ}`: a, b, c
  - `{nội dung}`: nội dung ý

Hai hàng.

```latex
\begin{apmprereq}
  \apmprereqrow{Hằng đẳng thức}
    {Khai triển và phân tích biểu thức bậc hai.}
    {\apmcellq{1}{Khai triển:}\apmcellpart{a}{$(x+3)^2$}\apmcellpart{b}{$(2x-1)(x+3)$}}
  \apmprereqrow{Phương trình bậc nhất}
    {Giải phương trình có phân số.}
    {\apmcellq{2}{Giải:}\apmcellpart{a}{$3x - 7 = 5$}\apmcellpart[2.8bp]{b}{$\apmfrac{x}{2} = 6$}}
\end{apmprereq}
```

- `\begin{apmexplore}[khóa]`: Hộp khám phá, tự đánh số theo chương.
  - `[khóa]`: ghi wide cho hộp rộng, lấn sang cột ghi chú
- `\apmpills*{hàng thẻ}`: Hàng thẻ ở đầu hộp khám phá.
  - `*`: thẻ lớn
  - `{hàng thẻ}`: các \apmpill, ngăn bằng \hfill
- `\apmpill[màu]*{nội dung}`: Một thẻ bo tròn.
  - `[màu]`: màu viền
  - `*`: thẻ lớn
  - `{nội dung}`: chữ trong thẻ
- `\apmhandrow{lời}{vế trái}{vế phải}`: Một dòng “viết tay”, dấu bằng thẳng cột.
  - `{lời}`: lời bên trái
  - `{vế trái}`: không cần dấu đô la
  - `{vế phải}`: bắt đầu bằng dấu bằng

Thẻ và dòng viết tay.

```latex
\begin{apmexplore}
  \apmpills{\apmpill{$x^2 + 4x$}\hfill\apmpill{$x^2 - 6x$}\hfill\apmpill{$x^2 + 10x$}}
  Cần cộng thêm số nào vào mỗi biểu thức để được một bình phương đúng?
  \apmhandrow{Cộng $4$}{x^2 + 4x + 4}{= (x+2)^2}
  \apmhandrow{Cộng $9$}{x^2 - 6x + 9}{= (x-3)^2}
\end{apmexplore}
```

Hộp rộng, một thẻ lớn.

```latex
\begin{apmexplore}[wide]
  \apmpills*{\apmpill*{$ax^2 + bx + c = 0$}}
  Phương trình có mấy nghiệm khi $b^2 - 4ac$ bằng $0$?
\end{apmexplore}
```

### Lời giải có lời bình

- `\apmsolrow[ý]{toán}{lời bình}`: Một hàng biến đổi, chấm dẫn sang ô lời bình.
  - `[ý]`: chữ của ý: a, b, c
  - `{toán}`: căn cột theo &=
  - `{lời bình}`: tối đa ba dòng
- `\apmsolline[ý]{toán}`: Như apmsolrow, không có lời bình.
  - `[ý]`: chữ của ý: a, b, c
  - `{toán}`: căn cột theo &=

Lời giải một câu.

```latex
\begin{BookExample}[title={Tìm giá trị nhỏ nhất}]
  Viết $f(x) = 2x^2 - 8x + 11$ dưới dạng $a(x - h)^2 + k$.
  \begin{BookSolution}
    \apmsolrow{f(x) &= 2(x^2 - 4x) + 11}{Đặt nhân tử chung cho hai hạng tử đầu.}
    \apmsolrow{&= 2(x - 2)^2 - 8 + 11}{Thêm rồi bớt $4$ trong ngoặc.}
    \apmsolline{&= 2(x - 2)^2 + 3}
  \end{BookSolution}
\end{BookExample}
```

Lời giải nhiều ý.

```latex
\begin{BookExample}[title={Giải phương trình}]
  Giải: \textbf{a} $x^2 = 9$; \textbf{b} $2x - 1 = 5$.
  \begin{BookSolution}
    \apmsolrow[a]{x &= \pm 3}{Lấy căn hai vế, nhớ cả hai dấu.}
    \apmsolline[b]{x &= 3}
  \end{BookSolution}
\end{BookExample}
```

### Câu hỏi

- `\apmmarker{loại}`: Dấu tròn ở lề câu hỏi, đặt đầu BookQuestion.
  - `{loại}`: ps: giải quyết vấn đề; past: đề thi cũ; nhận `ps`, `past`
- `\apmcite{nguồn}`: Dòng ghi nguồn đề, sát mép phải.
  - `{nguồn}`: tên đề, số câu

Hai loại dấu và dòng nguồn.

```latex
\begin{BookExercise}
  \begin{BookQuestion}[marks=4]
    \apmmarker{ps}Một mảnh vườn hình chữ nhật có chu vi $40$ m. Tìm diện tích lớn nhất.
  \end{BookQuestion}
  \begin{BookQuestion}[marks=5]
    \apmmarker{past}Tìm $k$ để phương trình $x^2 + kx + 9 = 0$ có nghiệm kép.
    \apmcite{Đề tự soạn, câu 5}
  \end{BookQuestion}
\end{BookExercise}
```

- `\begin{apmcrosstopic}[số]`: Khối ôn tập liên chủ đề trên trang riêng, tự vào mục lục.
  - `[số]`: số của khối; bỏ trống thì tự đếm
- `\apmmark{điểm}`: Điểm của câu trong apmcrosstopic.
  - `{điểm}`: số điểm

Mỗi câu một \item.

```latex
\begin{apmcrosstopic}
  \item Tìm tọa độ đỉnh của đồ thị $y = x^2 - 4x + 1$ bằng hai cách. \apmmark{6}
  \item Tiếp tuyến của $y = x^2$ tại $x = 3$ cắt trục hoành ở đâu? \apmmark{4}
\end{apmcrosstopic}
```

Tự đặt số.

```latex
\begin{apmcrosstopic}[7]
  \item Giải hệ $x + y = 5$, $xy = 6$. \apmmark{4}
\end{apmcrosstopic}
```

### Bảng kiểm cuối chương

- `\apmckgroup{tên}`: Tiêu đề nhóm trong bảng kiểm (BookSummary).
  - `{tên}`: tên nhóm
- `\apmckitem{nội dung}`: Một mục có chấm tròn.
  - `{nội dung}`: điều đã làm được
- `\apmckpara{nội dung}`: Một đoạn không có chấm.
  - `{nội dung}`: đoạn văn
- `\apmckvar{biểu thức}`: Biểu thức đậm nghiêng trong tiêu đề nhóm.
  - `{biểu thức}`: viết như chữ, không dùng dấu đô la
- `\apmchecktable{cột 1}{cột 2}{cột 3}{các hàng}`: Bảng ba cột cuối trang.
  - `{cột 1}`: tên cột
  - `{cột 2}`: tên cột
  - `{cột 3}`: tên cột
  - `{các hàng}`: các \apmckrow
- `\apmckrow{ô 1}{ô 2}{ô 3}`: Một hàng của bảng ba cột.
  - `{ô 1}`: cột 1
  - `{ô 2}`: cột 2
  - `{ô 3}`: cột 3

Trang bảng kiểm.

```latex
\begin{BookSummary}[title={Bảng kiểm kiến thức}]
  \apmckgroup{Tách bình phương đủ}
  \apmckitem{Biến đổi được $ax^2 + bx + c$ về dạng $a(x-h)^2 + k$.}
  \apmckitem{Đọc được đỉnh $(h, k)$ và trục đối xứng $x = h$.}
  \apmckgroup{Phương trình \apmckvar{ax\textsuperscript{2} + bx + c = 0}}
  \apmckpara{Dấu của biệt thức $\Delta = b^2 - 4ac$ cho biết số nghiệm:}
  \apmchecktable{$\Delta$}{Số nghiệm thực}{Đồ thị và trục hoành}{%
    \apmckrow{$>0$}{hai nghiệm phân biệt}{cắt tại hai điểm}
    \apmckrow{$=0$}{nghiệm kép}{tiếp xúc}
    \apmckrow{$<0$}{không có nghiệm}{không cắt}}
\end{BookSummary}
```

### Toán và hình

- `\apmfrac*{tử}{mẫu}`: Phân số cỡ lớn.
  - `*`: không đẩy dòng, dùng giữa dòng chữ
  - `{tử}`: tử số
  - `{mẫu}`: mẫu số

Hai dạng.

```latex
Dạng thường: $\apmfrac{x+1}{2} = 6$.

Dạng có dấu sao, giữa dòng chữ: đỉnh có hoành độ $h = -\apmfrac*{b}{2a}$.
```

- `\apmarrows`: Hai mũi tên chéo: từ một tích tách ra hai trường hợp.

Phương trình tích.

```latex
\noindent\hspace*{40bp}$(x-1)(x-5) = 0$\par\nobreak
\noindent\hspace*{52bp}\apmarrows\par\nobreak
\noindent\hspace*{28bp}$x = 1$\qquad$x = 5$
```

- `\begin{apmfigure}[khóa TikZ]`: Hình TikZ theo nét và cỡ chữ của gói.
  - `[khóa TikZ]`: như của tikzpicture
- `\apmrightangle[góc quay]{đỉnh}`: Ký hiệu góc vuông.
  - `[góc quay]`: độ; bỏ trống là 0
  - `{đỉnh}`: tọa độ, có ngoặc tròn

Góc vuông và góc vuông xoay.

```latex
\begin{BookFigure}[caption={Hình vuông và tam giác vuông.}]
  \begin{apmfigure}[x=1bp, y=1bp]
    \draw (0,0) rectangle (70,70);
    \node at (35,35) {$x^2$};
    \apmrightangle{(0,0)}
    \draw (120,0) -- (210,0) -- (210,70) -- cycle;
    \apmrightangle[90]{(210,0)}
  \end{apmfigure}
\end{BookFigure}
```
