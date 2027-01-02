# school-14-igcse-topics: Giáo khoa Toán IGCSE theo chủ đề

Tệp này đủ để soạn tài liệu bằng kiểu sách `school-14-igcse-topics`. Không cần đọc tệp nào khác trong kho.

**Người dùng:** đưa tệp này cho một AI kèm câu: *"Đọc tệp hướng dẫn này rồi soạn tài liệu LaTeX cho nội dung sau, chỉ trả về mã: …"*. Tự viết tay thì chép một mẫu bên dưới rồi thay chữ.

**AI:** chỉ dùng lệnh và khóa có trong tệp này, không tự đặt thêm, không tự vẽ khung, tự đánh số hay tự đổi màu. Trả về một tài liệu biên dịch được ngay. Việc kiểu sách không có thì nói thẳng là không có.

## 1. Khung tài liệu

```latex
\documentclass[style=school-14-igcse-topics, mode=student]{tsbook}
\BookSetup{title={Tên sách}, author={Tên tác giả}, year=2026}
\begin{document}
% nội dung đặt ở đây
\end{document}
```

Biên dịch bằng `latexmk -lualatex tên-tệp.tex`, hoặc chạy `lualatex` ba lần; chạy ít hơn thì mục lục, số tham chiếu và khung trang trí chưa đúng chỗ. Tải https://ducquanghuy51-art.github.io/TeX-Packages-v3/tai-ve/school-14-igcse-topics.zip, giải nén cạnh tài liệu; tệp nén có sẵn các gói tính toán. Không nạp gói nào khác bằng `\usepackage` để đổi phông, lề hay màu.

Tùy chọn viết trong ngoặc vuông của `\documentclass`:

- `mode`: bản cho học sinh, bản giáo viên, bản chỉ kèm đáp án; nhận `student`, `teacher`, `keyonly`, bỏ trống là `student`.
- `solutions`: lời giải của câu hỏi; auto: theo mode; nhận `auto`, `inline`, `end`, `hide`, bỏ trống là `auto`.
- `answers`: đáp án ngắn; auto: theo mode; nhận `auto`, `inline`, `end`, `hide`, bỏ trống là `auto`.
- `locale`: ngôn ngữ của các nhãn; nhận `vi`, `en`, bỏ trống là `vi`.
- `output`: đọc trên màn hình hay in; nhận `screen`, `print`, bỏ trống là `screen`.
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
\documentclass[style=school-14-igcse-topics, mode=student]{tsbook}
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
\documentclass[style=school-14-igcse-topics, mode=teacher]{tsbook}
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
- `\BookSubsection[khóa]{tên}`: Một tiểu mục trong mục. Khóa `short`, `number`, `label`. Kiểu sách này không dùng `short`.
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

Chỉ `school-14-igcse-topics` có các lệnh dưới đây; đổi `style` thì phải bỏ chúng. Dùng xen với lệnh chung.

### Chủ đề

- `\begin{igmtopicopener}[khóa]{tên}`: Trang đôi mở chủ đề, luôn bắt đầu ở trang chẵn.
  - `[khóa]`: các khóa bên dưới
  - `{tên}`: tên chủ đề
  - `photo=`: ảnh nền trải hai trang; tệp, bỏ trống là `trống`
  - `photo-y=`: mép trên của ảnh; độ dài, bỏ trống là `-8.5bp`
  - `width=`: bề rộng bảng nội dung; độ dài, bỏ trống là `tự tính`
  - `height=`: chiều cao bảng nội dung; độ dài, bỏ trống là `tự tính`
  - `rule-right=`: đầu phải nét chấm cách mép phải của bảng; độ dài, bỏ trống là `10bp`
- `\igmpanelchapter[tên]{mã yêu cầu}`: Một dòng chương trong bảng nội dung của trang mở.
  - `[tên]`: bỏ trống thì lấy tên của \BookChapter ở lần dựng sau
  - `{mã yêu cầu}`: in trong ngoặc sau tên
- `\begin{igmsyllabus}[khóa]`: Bảng yêu cầu của chương trình.
  - `[khóa]`: các khóa open, chamfer-y
  - `open=`: bottom: mảnh ở chân trang trái; top: mảnh nối ở đầu trang phải; none: cả bảng ở đầu trang phải; nhận `none`, `bottom`, `top`, bỏ trống là `none`
  - `chamfer-y=`: độ vát góc theo chiều đứng; độ dài, bỏ trống là `12bp`
- `\igmsylentry{mã}{nội dung}`: Một yêu cầu.
  - `{mã}`: ví dụ C1.1
  - `{nội dung}`: lời của yêu cầu
- `\igmsylcolumnbreak`: Sang cột bên phải của bảng yêu cầu.
- `\begin{igmhistorycard}[khóa]{tiêu đề}`: Thẻ lịch sử toán học ở trang phải.
  - `[khóa]`: các khóa top, bottom, narrow, pad
  - `{tiêu đề}`: tên nhân vật hoặc câu chuyện
  - `top=`: mép trên của thẻ; có khóa này thì bỏ bottom; độ dài, bỏ trống là `tự tính`
  - `bottom=`: mép dưới của thẻ; độ dài, bỏ trống là `645bp`
  - `narrow=`: số dòng chữ thu hẹp cạnh chân dung; số, bỏ trống là `tự tính`
  - `pad=`: khoảng trống dưới dòng cuối; độ dài, bỏ trống là `6.77bp`
- `\igmportrait[khóa]{tệp}{chú thích}`: Chân dung trong thẻ, viết trước chữ.
  - `[khóa]`: các khóa width, height, right, top
  - `{tệp}`: tệp ảnh
  - `{chú thích}`: ngắt dòng bằng \\
  - `width=`: bề rộng; độ dài, bỏ trống là `90.14bp`
  - `height=`: chiều cao; độ dài, bỏ trống là `135.7bp`
  - `right=`: cách mép phải của thẻ; độ dài, bỏ trống là `13.86bp`
  - `top=`: cách mép trên của thẻ; độ dài, bỏ trống là `8.29bp`
- `\igmhistvar{biến}`: Biến trong thẻ lịch sử.
  - `{biến}`: in nghiêng
- `\igmhistop{dấu}`: Dấu phép tính trong thẻ lịch sử.
  - `{dấu}`: ví dụ dấu bằng

Trang đôi có ảnh, bảng yêu cầu chia hai mảnh và thẻ lịch sử.

```latex
\begin{igmtopicopener}[photo=sx-spread-primes.png]{Số và số nguyên tố}
  \igmpanelchapter[Số nguyên tố]{C1.1, E1.2}
  \igmpanelchapter[Số thập phân]{C1.3}
  \begin{igmsyllabus}[open=bottom]
    \igmsylentry{C1.1}{Nhận biết số nguyên tố, ước và bội của số tự nhiên.}
    \igmsylcolumnbreak
    \igmsylentry{E1.2}{Phân tích một số ra thừa số nguyên tố.}
  \end{igmsyllabus}
  \begin{igmsyllabus}[open=top]
    \igmsylentry{C1.3}{Đổi phân số ra số thập phân, kể cả số thập phân tuần hoàn.}
  \end{igmsyllabus}
  \begin{igmhistorycard}[bottom=637bp]{Eratosthenes xứ Cyrene}
    \igmportrait{sx-emblem-sieve.png}{Sàng các số\\đến 40}
    Eratosthenes sinh khoảng năm 276 trước Công nguyên ở Bắc Phi và là người đứng đầu thư viện
    lớn ở Alexandria.

    Phép sàng của ông tìm số nguyên tố rất đơn giản: giữ số 2, gạch mọi bội khác của 2; giữ số
    kế tiếp còn lại \igmhistvar{p}, gạch mọi bội khác của nó. Mỗi số bị gạch có dạng
    \igmhistvar{n} \igmhistop{=} \igmhistvar{kp}.
  \end{igmhistorycard}
\end{igmtopicopener}
```

Tự đặt kích thước và vị trí của mọi phần.

```latex
\begin{igmtopicopener}[photo=sx-spread-peaks.png, photo-y=0bp, width=320bp, height=330bp, rule-right=40bp]{Hình học}
  \igmpanelchapter[Tam giác vuông]{C2.1}
  \begin{igmsyllabus}[chamfer-y=24bp]
    \igmsylentry{C2.1}{Dùng định lý Pythagoras tính cạnh của tam giác vuông.}
  \end{igmsyllabus}
  \begin{igmhistorycard}[top=300bp, narrow=9, pad=20bp]{Đo chiều cao núi}
    \igmportrait[width=70bp, height=100bp, right=24bp, top=20bp]{sx-emblem-horizon.png}{Đường chân trời}
    Từ đỉnh một ngọn núi đã biết chiều cao, người ta đo góc hạ tới đường chân trời rồi dùng tam giác
    vuông để tính bán kính Trái Đất.
  \end{igmhistorycard}
\end{igmtopicopener}
```

- `\igmtopic{tên}`: Mở chủ đề không có trang đôi; tối đa 9 chủ đề, mỗi chủ đề một màu.
  - `{tên}`: tên chủ đề

Chương đầu của chủ đề mới.

```latex
\igmtopic{Đại số}
\BookChapter{Phương trình bậc nhất}
\BookSection{Khai triển và giải}
Màu của chương và của ô số trang theo chủ đề.
```

- `\begin{igmcore}`: Phần chung cho mọi học sinh: đường lề xanh.
- `\begin{igmextended}`: Phần mở rộng: đường lề tím.

Hai phần nối nhau.

```latex
\begin{igmcore}
  Số nguyên tố chỉ có hai ước là $1$ và chính nó. Số $2$ là số nguyên tố chẵn duy nhất, vì mọi số chẵn khác
  đều chia hết cho $2$ nên có ít nhất ba ước.
\end{igmcore}
\begin{igmextended}
  Mỗi số tự nhiên lớn hơn $1$ phân tích được ra thừa số nguyên tố theo đúng một cách, nếu không kể thứ tự
  các thừa số.
\end{igmextended}
```

### Trang khám phá

- `\igminvestigation`: Trang khám phá cuối chủ đề; cần có chủ đề trước đó.
- `\igminvestigationstep{số}{tên bước}`: Tiêu đề một bước.
  - `{số}`: viết cả dấu chấm
  - `{tên bước}`: tên
- `\begin{igminvquestions}`: Câu hỏi đánh số, mỗi câu một \item; lồng được hai cấp.

Hai bước.

```latex
\igmtopic{Dãy số}
\igminvestigation
Cộng vài số lẻ đầu tiên rồi quan sát kết quả.
\igminvestigationstep{1.}{Thử trường hợp nhỏ}
\begin{igminvquestions}
  \item Tính $1 + 3$, rồi $1 + 3 + 5$, rồi $1 + 3 + 5 + 7$.
  \item Các kết quả có điểm gì chung?
\end{igminvquestions}
\igminvestigationstep{2.}{Nêu quy tắc}
\begin{igminvquestions}[spaced]
  \item Viết quy tắc tính tổng $n$ số lẻ đầu tiên.
  \item Dùng quy tắc để tính tổng $50$ số lẻ đầu tiên.
\end{igminvquestions}
```

### Lời ghi lề và hình

- `\igmcalloutanchor{tên}`: Đặt mốc trên dòng chữ, để lời ghi lề chỉ vào.
  - `{tên}`: tên mốc

Lời ghi ngang dòng có mốc.

```latex
\par\noindent
\igmcalloutanchor{mot}Số $1$ không là số nguyên tố, cũng không là hợp số.\igmcallout[to=mot]{chỉ có một ước}
Số tự nhiên lớn hơn $1$ không phải số nguyên tố gọi là hợp số.\par\bigskip
```

- `\igmcallout[khóa]{lời}`: Lời ghi tay ở lề, có mũi tên tới mốc; phải cùng trang với mốc.
  - `[khóa]`: các khóa bên dưới
  - `{lời}`: chữ ghi
  - `to=`: bắt buộc; tên mốc
  - `shift=`: dời chữ xuống; số âm là lên; độ dài, bỏ trống là `0pt`
  - `bend=`: độ cong của mũi tên; số dương là cong xuống; độ dài, bỏ trống là `0pt`
  - `width=`: bề rộng của chữ; độ dài, bỏ trống là `96bp`
  - `at=`: chỗ đặt chữ, tính từ lề trái khối chữ và mép trên trang; cặp độ dài, bỏ trống là `tự đặt`
  - `tail=`: đuôi mũi tên; cặp độ dài, bỏ trống là `tự đặt`
  - `tip=`: đầu mũi tên; cặp độ dài, bỏ trống là `tự đặt`

Dời xuống, uốn cong và thu hẹp.

```latex
\par\noindent
\igmcalloutanchor{hai}Số $2$ là số nguyên tố chẵn duy nhất.\igmcallout[to=hai, shift=14bp, bend=8bp, width=70bp]{vì nó chỉ có đúng hai ước}
Mọi số chẵn lớn hơn $2$ đều có ít nhất ba ước, nên là hợp số.\par\bigskip\bigskip
```

Đặt theo tọa độ trang.

```latex
\clearpage\noindent
\igmcalloutanchor{ba}Phân tích $60$ ra thừa số nguyên tố.\igmcallout[to=ba, at={0bp, 150bp}, tail={60bp, 136bp}, tip={125bp, 86bp}]{chia lần lượt cho 2, 3, 5}
```

- `\igmmarginfig[khóa]{tệp}`: Hình ở cột lề, viết ngay trước đoạn liên quan.
  - `[khóa]`: các khóa width, height, x, shift
  - `{tệp}`: tệp ảnh
  - `width=`: bề rộng; độ dài, bỏ trống là `96bp`
  - `height=`: chiều cao; độ dài, bỏ trống là `theo tỉ lệ ảnh`
  - `x=`: cách lề trái khối chữ; độ dài, bỏ trống là `sát mép phải cột lề`
  - `shift=`: dời xuống; độ dài, bỏ trống là `0pt`

Hình rộng bằng cột lề.

```latex
\igmmarginfig{sx-sieve.pdf}
Phép sàng giữ số $2$ rồi gạch mọi bội khác của $2$; giữ số kế tiếp còn lại rồi gạch mọi bội khác của nó, và cứ
tiếp tục như vậy. Các số không bị gạch là số nguyên tố.\par\vspace{90bp}
```

Tự đặt cỡ và vị trí.

```latex
\igmmarginfig[width=60bp, height=60bp, x=0bp, shift=12bp]{sx-sieve.pdf}
Hình nhỏ hơn, nằm sát lề trái và thấp hơn dòng đầu của đoạn. Đoạn văn không đổi chỗ vì hình nằm riêng ở cột
lề.\par\vspace{50bp}
```

- `\begin{igmquestionfigure}[khóa]`: Lưới hình của một câu hỏi; mỗi hình viết bằng \figitem[width=, height=]{tệp}{chú thích}.
  - `[khóa]`: các khóa columns, labels
  - `columns=`: số cột; số, bỏ trống là `2`
  - `labels=`: ghi chữ cái trước mỗi hình; nhận `true`, `false`, bỏ trống là `true`

Hai hình có chữ cái.

```latex
\begin{BookQuestion}
  Với mỗi hình, hãy cho biết cạnh cần tìm.
  \begin{igmquestionfigure}
    \figitem[width=100bp, height=76bp]{sx-right-a.pdf}{Biết hai cạnh góc vuông.}
    \figitem[width=100bp, height=76bp]{sx-right-b.pdf}{Biết cạnh huyền.}
  \end{igmquestionfigure}
\end{BookQuestion}
```

Ba cột, không có chữ cái.

```latex
\begin{BookQuestion}
  Hình nào là tam giác vuông?
  \begin{igmquestionfigure}[columns=3, labels=false]
    \figitem[width=70bp, height=53bp]{sx-right-a.pdf}{Hình 1}
    \figitem[width=70bp, height=53bp]{sx-right-c.pdf}{Hình 2}
    \figitem[width=70bp, height=53bp]{sx-right-d.pdf}{Hình 3}
  \end{igmquestionfigure}
\end{BookQuestion}
```

- `\igmimage{tệp}{rộng}{cao}`: Ảnh theo cỡ định sẵn; thiếu tệp thì vẽ khung giữ chỗ.
  - `{tệp}`: tệp ảnh
  - `{rộng}`: bề rộng
  - `{cao}`: chiều cao
- `\begin{igmfullwidth}`: Nội dung rộng hết khối chữ thay vì cột thân.

Sơ đồ đặt trong khối rộng.

```latex
\begin{igmfullwidth}
  \noindent\igmimage{sx-venn.pdf}{200bp}{104bp}\par
  \noindent Dòng này bắt đầu từ lề trái của khối chữ, nên dài hơn dòng của cột thân bên dưới nó.
\end{igmfullwidth}
Dòng của cột thân.
```

### Bảng và ký hiệu

- `\begin{igmdottedtable}[khóa]`: Bảng kẻ chấm, không ngắt trang.
  - `[khóa]`: một dạng sẵn hoặc các khóa bên dưới
  - `xy=`: dạng sẵn: bảng giá trị x, y; cột đầu là cột tiêu đề; không cần giá trị
  - `bank=`: dạng sẵn: bốn cột, hàng đầu là hàng tiêu đề; không cần giá trị
  - `widths=`: bề rộng từng cột; không dùng dạng sẵn thì phải khai đủ; danh sách độ dài, bỏ trống là `trống`
  - `align=`: canh chữ từng cột; danh sách l c r, bỏ trống là `c`
  - `x=`: mép trái của bảng, tính từ lề trái khối chữ; độ dài, bỏ trống là `120bp`
  - `rowheight=`: cao mỗi hàng; độ dài, bỏ trống là `14.44bp`
  - `headheight=`: cao hàng tiêu đề; độ dài, bỏ trống là `14.44bp`
  - `headrow=`: hàng đầu là hàng tiêu đề; nhận `true`, `false`, bỏ trống là `false`
  - `headcol=`: cột đầu là cột tiêu đề; nhận `true`, `false`, bỏ trống là `false`
- `\igmtblvar{biến}`: Biến ở ô tiêu đề của bảng.
  - `{biến}`: in nghiêng

Bảng giá trị.

```latex
\begin{igmdottedtable}[xy]
  \igmtblvar{x} & 1 & 2 & 3 & 4 \\
  \igmtblvar{y} & 2 & 4 & 6 & 8
\end{igmdottedtable}
```

Bảng bốn cột có hàng tiêu đề.

```latex
\begin{igmdottedtable}[bank]
  Loại & Số lượng & Đơn giá & Tổng \\
  Bút & 3 & 5 & 15 \\
  Vở & 2 & 12 & 24
\end{igmdottedtable}
```

Tự khai cột, vị trí và chiều cao.

```latex
\begin{igmdottedtable}[widths={{70bp}, {60bp}, {60bp}}, align={l, c, r}, x=130bp, rowheight=20bp, headheight=26bp, headrow=true, headcol=true]
  Lớp & Nam & Nữ \\
  6A & 18 & 17 \\
  6B & 16 & 19
\end{igmdottedtable}
```

- `\begin{igmfactorladder}[khóa]`: Bậc thang phân tích thừa số.
  - `[khóa]`: nhận các khóa của igmdottedtable

Phân tích 60.

```latex
\begin{igmfactorladder}
  & 60 \\ 2 & 30 \\ 2 & 15 \\ 3 & 5 \\ 5 & 1
\end{igmfactorladder}
```

- `\begin{igmeqrow}`: Một hàng nhiều phương trình.
- `\igmeqsep`: Khoảng ngăn trong igmeqrow.
- `\igmrecur{chữ số}`: Dấu chấm trên chữ số tuần hoàn.
  - `{chữ số}`: một chữ số

Phân số ra số thập phân.

```latex
\begin{igmeqrow}
  $\igmbookfrac{1}{3} = 0.\igmrecur{3}$ \igmeqsep $\igmbookfrac{5}{11} = 0.\igmrecur{4}\igmrecur{5}$
\end{igmeqrow}
```

- `\igmbookfrac[khóa]{tử}{mẫu}`: Phân số đậm kiểu của sách, dùng cả ngoài toán.
  - `[khóa]`: các khóa thin, nolead
  - `{tử}`: tử số
  - `{mẫu}`: mẫu số
  - `thin=`: vạch mảnh; không cần giá trị, bỏ trống là `tắt`
  - `nolead=`: bỏ khoảng trống thêm trên và dưới phân số; không cần giá trị, bỏ trống là `tắt`

Vạch mảnh, và phân số giữa dòng chữ.

```latex
Vạch thường \igmbookfrac{3}{4}, vạch mảnh \igmbookfrac[thin]{3}{4}, không giãn dòng \igmbookfrac[nolead]{3}{4}.
```

- `\igmnset`: Tập số tự nhiên.
- `\igmzset`: Tập số nguyên.
- `\igmqset`: Tập số hữu tỉ.
- `\igmrset`: Tập số thực.
- `\igmminus`: Dấu trừ trong dòng chữ.
- `\igmdegreesc`: Độ C, viết sau số.

Các ký hiệu trong dòng.

```latex
$\igmnset \subset \igmzset \subset \igmqset \subset \igmrset$. Nhiệt độ ban đêm là \igmminus$3$\,\igmdegreesc.
```

- `\igmleadin{chữ}`: Câu dẫn vào danh sách.
  - `{chữ}`: câu dẫn

Thuật ngữ và câu dẫn.

```latex
Số tự nhiên lớn hơn $1$ không phải số nguyên tố gọi là \BookTerm{hợp số}.

\igmleadin{Để thử một số có là số nguyên tố:}
\begin{itemize}
  \item chia lần lượt cho $2$, $3$, $5$, $7$…
  \item dừng khi bình phương của số chia lớn hơn số đang thử.
\end{itemize}
```

- `\igmdim{tên}`: Số đo của gói, dùng ở chỗ cần độ dài.
  - `{tên}`: tên số đo trong tệp src/modules/igm-tokens.sty của gói

Đoạn thẳng rộng bằng cột thân.

```latex
\noindent\rule{\igmdim{col/body-w}}{1bp}
```

### Chỉ mục

- `\igmidx[khóa]{mục}`: Ghi một mục vào chỉ mục, không in ra tại chỗ.
  - `[khóa]`: các khóa sort, range
  - `{mục}`: mục con viết sau dấu chấm than
  - `sort=`: chữ dùng để sắp thứ tự; tiếng Việt phải khai; chữ không dấu, bỏ trống là `theo mục`
  - `range=`: đầu và cuối của một dải trang; nhận `begin`, `end`, bỏ trống là `trống`
- `\igmidxsee{mục}{đích}`: Dòng “xem thêm” dưới một mục.
  - `{mục}`: mục từ
  - `{đích}`: mục cần xem
- `\igmprintbookindex`: In trang chỉ mục.
- `\igmtocback{tên}{trang}`: Thêm dòng cuối sách vào mục lục, không in ra tại chỗ.
  - `{tên}`: tên dòng
  - `{trang}`: để trống là trang hiện tại

Ghi mục rồi in chỉ mục.

```latex
\clearpage
Số nguyên tố\igmidx[sort=so nguyen to, range=begin]{số nguyên tố} và hợp số\igmidx[sort=hop so]{hợp số}.
Số thập phân tuần hoàn\igmidx[sort=so thap phan]{số thập phân!tuần hoàn}.
\clearpage
Phép sàng\igmidx[sort=phep sang]{phép sàng}\igmidx[sort=so nguyen to, range=end]{số nguyên tố}.
\igmidxsee{phép sàng}{số nguyên tố}
\igmtocback{Chỉ mục}{}
\igmprintbookindex
```
