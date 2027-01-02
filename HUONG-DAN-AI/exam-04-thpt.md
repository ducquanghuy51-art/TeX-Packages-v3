# exam-04-thpt: Sách luyện thi THPT

Tệp này đủ để soạn tài liệu bằng kiểu sách `exam-04-thpt`. Không cần đọc tệp nào khác trong kho.

**Người dùng:** đưa tệp này cho một AI kèm câu: *"Đọc tệp hướng dẫn này rồi soạn tài liệu LaTeX cho nội dung sau, chỉ trả về mã: …"*. Tự viết tay thì chép một mẫu bên dưới rồi thay chữ.

**AI:** chỉ dùng lệnh và khóa có trong tệp này, không tự đặt thêm, không tự vẽ khung, tự đánh số hay tự đổi màu. Trả về một tài liệu biên dịch được ngay. Việc kiểu sách không có thì nói thẳng là không có.

## 1. Khung tài liệu

```latex
\documentclass[style=exam-04-thpt, mode=student]{tsbook}
\BookSetup{title={Tên sách}, author={Tên tác giả}, year=2026}
\begin{document}
% nội dung đặt ở đây
\end{document}
```

Biên dịch bằng `latexmk -lualatex tên-tệp.tex`, hoặc chạy `lualatex` ba lần; chạy ít hơn thì mục lục, số tham chiếu và khung trang trí chưa đúng chỗ. Tải https://ducquanghuy51-art.github.io/TeX-Packages-v3/tai-ve/exam-04-thpt.zip, giải nén cạnh tài liệu; tệp nén có sẵn các gói tính toán. Không nạp gói nào khác bằng `\usepackage` để đổi phông, lề hay màu.

Tùy chọn viết trong ngoặc vuông của `\documentclass`:

- `mode`: bản cho học sinh, bản giáo viên, bản chỉ kèm đáp án; nhận `student`, `teacher`, `keyonly`, bỏ trống là `student`.
- `solutions`: lời giải của câu hỏi; auto: theo mode; nhận `auto`, `inline`, `end`, `hide`, bỏ trống là `auto`.
- `answers`: đáp án ngắn; auto: theo mode; nhận `auto`, `inline`, `end`, `hide`, bỏ trống là `auto`.
- `locale`: ngôn ngữ của các nhãn; nhận `vi`, `en`, bỏ trống là `vi`.
- `theme`: bảng màu của gói; nhận `ocean`, `crimson`, `forest`, `monochrome`, bỏ trống là `ocean`.
- `output`: đọc trên màn hình hay in; nhận `screen`, `print`, bỏ trống là `screen`.
- `paper`: khổ giấy: auto (theo gói), a4, a5, b5, letter hoặc khổ riêng của gói; nhận `19x27`, `a4`, bỏ trống là `19x27`.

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
\documentclass[style=exam-04-thpt, mode=student]{tsbook}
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
\documentclass[style=exam-04-thpt, mode=teacher]{tsbook}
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

Chỉ `exam-04-thpt` có các lệnh dưới đây; đổi `style` thì phải bỏ chúng. Dùng xen với lệnh chung.

### Đề thi

- `\vnthptprintanswersheet[đề]`: Phiếu trả lời của một đề; bản giáo viên tô sẵn đáp án.
  - `[đề]`: số thứ tự của đề trong sách; bỏ trống là đề hiện tại

Phiếu cho ba dạng câu.

```latex
\begin{BookExam}[title={Đề luyện tập}, code=101, time={15 phút}, marks=10]
  \begin{BookExercise}[title={Nhiều lựa chọn}]
    \begin{BookQuestion}[type=mcq, level=recall]
      Nghiệm của phương trình $\log_2x=3$ là
      \BookChoice{$2$} \BookChoice{$4$} \BookChoice[correct]{$8$} \BookChoice{$16$}
    \end{BookQuestion}
  \end{BookExercise}
  \begin{BookExercise}[title={Đúng / Sai}]
    \begin{BookQuestion}[type=tf, level=understand]
      Cho $f(x)=x^2-2x+3$.
      \BookChoice[correct]{$f'(x)=2x-2$.} \BookChoice{$f$ đồng biến trên $(-\infty;1)$.}
      \BookChoice[correct]{Giá trị nhỏ nhất là $2$.} \BookChoice{$f(x)=0$ có hai nghiệm.}
    \end{BookQuestion}
  \end{BookExercise}
  \begin{BookExercise}[title={Trả lời ngắn}]
    \begin{BookQuestion}[type=short, level=apply]
      Tính trung bình cộng của $1,2,3,4$.
      \BookAnswer{$2{,}5$}
    \end{BookQuestion}
  \end{BookExercise}
  \vnthptprintanswersheet
\end{BookExam}
```

- `\vnthptprintmatrix[đề]`: Bảng số câu theo mức độ, đếm từ khóa level của các câu.
  - `[đề]`: số thứ tự của đề trong sách; bỏ trống là đề hiện tại

Ba câu, ba mức độ.

```latex
\begin{BookExam}[title={Đề luyện tập}, time={15 phút}]
  \begin{BookQuestion}[type=short, level=recall] Tính $\log_2 8$. \BookAnswer{$3$} \end{BookQuestion}
  \begin{BookQuestion}[type=short, level=apply] Tính $1+2+\dots+10$. \BookAnswer{$55$} \end{BookQuestion}
  \begin{BookQuestion}[type=short, level=advanced] Tìm số dư của $2^{10}$ khi chia cho $7$. \BookAnswer{$2$} \end{BookQuestion}
  \vnthptprintmatrix
\end{BookExam}
```

- `\vnthptprintscorecard`: Phiếu tự chấm và tự đánh giá.

Chỉ phần tự chấm.

```latex
\begin{BookExam}[title={Đề luyện tập}, time={15 phút}]
  \begin{BookQuestion}[type=short, level=recall] Tính $\log_2 8$. \BookAnswer{$3$} \end{BookQuestion}
  \vnthptsetup{scorecard-notes=false}
  \vnthptprintscorecard
\end{BookExam}
```

Cả trang, có phần nhật ký.

```latex
\begin{BookExam}[title={Đề luyện tập}, time={15 phút}]
  \begin{BookQuestion}[type=short, level=recall] Tính $\log_2 8$. \BookAnswer{$3$} \end{BookQuestion}
\end{BookExam}
\clearpage
\vnthptprintscorecard
```

- `\vnthptdrawsaqbox{đáp số}`: Bốn ô ghi đáp số của câu trả lời ngắn.
  - `{đáp số}`: tối đa bốn ký tự

Trong lời dặn.

```latex
Mỗi ô ghi một ký tự, như \vnthptdrawsaqbox{-1,5}.
```

### Lời giải

- `\begin{vnthpttfsol}`: Giải thích từng ý của câu Đúng/Sai.
- `\vnthpttfitem{ý}{đúng sai}{giải thích}`: Một ý trong vnthpttfsol.
  - `{ý}`: a, b, c, d
  - `{đúng sai}`: true: đúng; false: sai; nhận `true`, `false`
  - `{giải thích}`: lý do

Bốn ý.

```latex
\begin{BookQuestion}[type=tf]
  Cho $f(x)=x^2-2x+3$.
  \BookChoice[correct]{$f'(x)=2x-2$.}
  \BookChoice{$f$ đồng biến trên $(-\infty;1)$.}
  \BookChoice[correct]{Giá trị nhỏ nhất của $f$ là $2$.}
  \BookChoice{$f(x)=0$ có hai nghiệm thực.}
  \begin{BookSolution}[show=inline]
    \begin{vnthpttfsol}
      \vnthpttfitem{a}{true}{Đạo hàm của đa thức là $f'(x)=2x-2$.}
      \vnthpttfitem{b}{false}{Với $x<1$ thì $f'(x)<0$ nên $f$ nghịch biến.}
      \vnthpttfitem{c}{true}{$f(x)=(x-1)^2+2\ge2$, dấu bằng khi $x=1$.}
      \vnthpttfitem{d}{false}{$f(x)\ge2>0$ nên phương trình vô nghiệm.}
    \end{vnthpttfsol}
  \end{BookSolution}
\end{BookQuestion}
```

- `\vnthptscoring{điểm}`: Điểm thành phần ở cuối dòng.
  - `{điểm}`: viết cả chữ “điểm”

Hai bước, hai mốc điểm.

```latex
Cộng hai phương trình được $x=2$.\vnthptscoring{0,5 điểm}\par
Thay vào phương trình đầu được $y=1$.\vnthptscoring{0,5 điểm}
```

- `\begin{vnthptargumentblock}`: Khối lập luận ngắn không ngắt trang.
- `\vnthptconclusion{câu kết}`: Dòng kết luận, không tách khỏi bước trước.
  - `{câu kết}`: câu trả lời

Lập luận và kết luận.

```latex
\begin{vnthptargumentblock}
  $S=\displaystyle\int_0^2x^2\,dx=\left.\frac{x^3}{3}\right|_0^2=\frac83$.
  \vnthptconclusion{Vậy diện tích của miền bằng $\dfrac83$.}
\end{vnthptargumentblock}
```

- `\vnthptcasio{mẹo}`: Mẹo máy tính cầm tay.
  - `{mẹo}`: nội dung

Kiểm tra tích phân.

```latex
\vnthptcasio{Nhập tích phân cùng hai cận để kiểm tra kết quả. Khi trình bày vẫn phải ghi nguyên hàm và bước thay cận.}
```

### Toán và hình

- `\vnthptheva{các dòng}`: Hệ phương trình: mọi dòng cùng đúng.
  - `{các dòng}`: ngăn bằng \\
- `\vnthpthoac{các dòng}`: Tuyển: ít nhất một dòng đúng.
  - `{các dòng}`: ngăn bằng \\

Hệ và tuyển.

```latex
\[\vnthptheva{x+y=3\\x-y=1}\qquad\vnthpthoac{x=1\\x=-3}\]
```

- `\vnthptgraphic{mô tả}{hình}`: Hình kèm mô tả cho trình đọc màn hình.
  - `{mô tả}`: lời mô tả, không in ra
  - `{hình}`: mã TikZ hoặc ảnh

Đồ thị kèm mô tả, đặt cạnh đề bài.

```latex
\BookSideFigure{Miền phẳng được giới hạn bởi $y=x^2$, trục hoành và đường thẳng $x=2$. Tính diện tích của miền.}{%
  \vnthptgraphic{Đồ thị y bằng x bình phương, phần dưới đồ thị tới x bằng 2 được tô nhạt.}{%
    \begin{tikzpicture}[scale=.72]
      \fill[vnthptbglight] (0,0)--plot[domain=0:2,samples=40](\x,{\x*\x})--(2,0)--cycle;
      \draw[-{Stealth}] (-.3,0)--(2.6,0) node[right]{$x$};
      \draw[-{Stealth}] (0,-.3)--(0,4.6) node[above]{$y$};
      \draw[vnthptmaincolor,thick,domain=0:2.1,samples=40] plot(\x,{\x*\x});
      \draw[dashed] (2,0) node[below]{$2$}--(2,4);
    \end{tikzpicture}}}
```

- `\vnthptmathtext{cách đọc}{công thức}`: Công thức kèm cách đọc cho trình đọc màn hình.
  - `{cách đọc}`: lời đọc, không in ra
  - `{công thức}`: không cần dấu đô la

Trong câu.

```latex
Đồ thị của hàm số \vnthptmathtext{y bằng x bình phương}{y=x^2} là một parabol.
```

- `\vnthptdecorative{nội dung}`: Phần trang trí, trình đọc màn hình bỏ qua.
  - `{nội dung}`: nét hoặc hình trang trí

Nét ngắn ngăn hai phần.

```latex
\vnthptdecorative{\par\noindent\hfil{\color{vnthptaccentcolor}\rule{12mm}{1.5pt}}\hfil\par}
```

### Bìa và thông tin xuất bản

- `\vnthptsetbookcovertitle[cỡ]{tên}`: Tên trên bìa.
  - `[cỡ]`: cỡ chữ; bỏ trống là 64
  - `{tên}`: tự ngắt dòng bằng \\
- `\vnthptsetbookseries{tủ sách}`: Tên tủ sách ở dòng đầu bìa.
  - `{tủ sách}`: tên tủ sách
- `\vnthptsetbookedition{ấn bản}`: Ấn bản ở chân bìa.
  - `{ấn bản}`: ví dụ Ấn bản 2026
- `\vnthptsetbookvolume{tập}{tổng số tập}{tên tập}`: Số tập.
  - `{tập}`: số của tập
  - `{tổng số tập}`: để trống được
  - `{tên tập}`: để trống được

Bìa trước. Các lệnh \vnthptset... viết trước \begin{document}. Tác giả, tên phụ, năm lấy từ \BookSetup.

```latex
\vnthptsetbookcovertitle[60]{LUYỆN THI\\THPT\\MÔN TOÁN}
\vnthptsetbookseries{TỦ SÁCH ÔN THI}
\vnthptsetbookedition{Ấn bản 2026}
\vnthptsetbookvolume{I}{II}{Giải tích}
\BookCover
```

- `\vnthptmakebooktitlepage`: Dựng trang tên sách.

Trang tên sách.

```latex
\vnthptmakebooktitlepage
```

- `\vnthptmakebookpublicationpage`: Dựng trang xuất bản.
- `\vnthptsetbookpublication{khóa}`: Thông tin ở trang xuất bản.
  - `{khóa}`: các khóa publisher, editor, design, isbn, rights, print-info, notice
  - `publisher=`: đơn vị xuất bản; chữ, bỏ trống là `trống`
  - `editor=`: người biên tập; chữ, bỏ trống là `trống`
  - `design=`: thiết kế và dàn trang; chữ, bỏ trống là `trống`
  - `isbn=`: mã số sách; chữ, bỏ trống là `trống`
  - `rights=`: dòng bản quyền; chữ, bỏ trống là `trống`
  - `print-info=`: thông tin in; chữ, bỏ trống là `trống`
  - `notice=`: lời ghi cuối trang; chữ, bỏ trống là `trống`

Đủ bảy mục.

```latex
\vnthptsetbookpublication{publisher={Tài liệu nội bộ}, editor={Tổ Toán}, design={Nhóm Biên soạn},
  isbn={(chưa cấp)}, rights={Giữ bản quyền theo quy định của trường.},
  print-info={Khổ 19 × 27 cm}, notice={Bản minh họa, không phát hành.}}
\vnthptmakebookpublicationpage
```

- `\vnthptmakebookbackcover`: Dựng bìa sau.
- `\vnthptsetbookbackcover{đầu đề}{lời giới thiệu}{các ý}`: Chữ ở bìa sau.
  - `{đầu đề}`: ngắt dòng bằng \par
  - `{lời giới thiệu}`: một đoạn
  - `{các ý}`: ngăn bằng \par

Bìa sau.

```latex
\vnthptsetbookbackcover{Làm đề\par có phương pháp.}{Mỗi đề có phiếu trả lời, lời giải và phiếu tự đánh giá.}%
  {01\quad Làm bài\par\medskip02\quad Đối chiếu\par\medskip03\quad Sửa lỗi}
\vnthptmakebookbackcover
```

- `\vnthptmakebookjacket`: Bìa trước, gáy, bìa sau trên một trang rộng.
- `\vnthptbookjacketlayout{khóa}`: Khổ của bìa áo; đặt trước \begin{document}.
  - `{khóa}`: các khóa spine, bleed
  - `spine=`: bề rộng gáy; từ 7mm trở xuống thì gáy không có chữ; độ dài, bỏ trống là `12mm`
  - `bleed=`: phần tràn lề để xén; độ dài, bỏ trống là `3mm`
- `\vnthptsetbookspinetitle{tên}`: Chữ ở gáy.
  - `{tên}`: bỏ lệnh này thì gáy ghi tên sách

Cả tệp bìa áo.

```latex
\documentclass[style=exam-04-thpt]{tsbook}
\BookSetup{title={Luyện thi THPT môn Toán}, author={Nhóm Biên soạn}, year=2026}
\vnthptsetbookcovertitle[60]{LUYỆN THI\\THPT\\MÔN TOÁN}
\vnthptsetbookspinetitle{LUYỆN THI THPT MÔN TOÁN}
\vnthptbookjacketlayout{spine=12mm, bleed=3mm}
\begin{document}
\vnthptmakebookjacket
\end{document}
```

### Chỉnh cách trình bày

- `\vnthptsetup{khóa}`: Đổi cách trình bày từ chỗ viết trở đi; đặt trong ngoặc nhọn thì chỉ đổi trong ngoặc.
  - `{khóa}`: các khóa bên dưới
  - `density=`: độ thưa của câu hỏi; nhận `balanced`, `compact`, `relaxed`, bỏ trống là `balanced`
  - `choice-columns=`: số cột của các phương án; auto là tự chọn theo độ dài; nhận `auto`, `1`, `2`, `4`, bỏ trống là `auto`
  - `tf-label-style=`: nhãn ý trong vnthpttfsol; nhận `plain`, `softbadge`, bỏ trống là `plain`
  - `scorecard-notes=`: phiếu tự đánh giá cả trang hay chỉ phần tự chấm; nhận `true`, `false`, bỏ trống là `true`
  - `unit=`: đơn vị của mọi khoảng cách; độ dài, bỏ trống là `4pt`
  - `hairline=`: nét mảnh; độ dài, bỏ trống là `0.3pt`
  - `rule=`: nét thường; độ dài, bỏ trống là `0.45pt`
  - `emphasis=`: nét nhấn; độ dài, bỏ trống là `2pt`
  - `column-gap=`: khoảng giữa hai cột lời giải; độ dài, bỏ trống là `2.2em`
  - `omr-cell-size=`: ô ghi trên phiếu trả lời; độ dài, bỏ trống là `6mm`
  - `omr-mark-size=`: vòng tô trên phiếu trả lời; độ dài, bỏ trống là `11pt`
  - `title-size=`: cỡ tên chương; số từ 8, bỏ trống là `24`
  - `title-leading=`: bước dòng của tên chương; số, bỏ trống là `29`
  - `section-size=`: cỡ tên mục; số từ 8, bỏ trống là `13`
  - `section-leading=`: bước dòng của tên mục; số, bỏ trống là `17`
  - `label-size=`: cỡ nhãn; số từ 8, bỏ trống là `11`
  - `label-leading=`: bước dòng của nhãn; số, bỏ trống là `14`
  - `meta-size=`: cỡ dòng thông tin; số từ 8, bỏ trống là `9`
  - `meta-leading=`: bước dòng của dòng thông tin; số, bỏ trống là `12`
  - `navigation-size=`: cỡ chữ đầu trang, chân trang; số từ 8, bỏ trống là `9`
  - `navigation-leading=`: bước dòng của đầu trang, chân trang; số, bỏ trống là `12`

Câu hỏi xếp khít.

```latex
{\vnthptsetup{density=compact}
\begin{BookQuestion}[type=mcq]
  Đạo hàm của $f(x)=x^3-3x+2$ là
  \BookChoice[correct]{$3x^2-3$} \BookChoice{$3x^2+3$} \BookChoice{$x^2-3$} \BookChoice{$3x-3$}
\end{BookQuestion}
\begin{BookQuestion}[type=short] Tính $f'(1)$. \end{BookQuestion}}
```

Câu hỏi xếp thưa.

```latex
{\vnthptsetup{density=relaxed}
\begin{BookQuestion}[type=mcq]
  Đạo hàm của $f(x)=x^3-3x+2$ là
  \BookChoice[correct]{$3x^2-3$} \BookChoice{$3x^2+3$} \BookChoice{$x^2-3$} \BookChoice{$3x-3$}
\end{BookQuestion}
\begin{BookQuestion}[type=short] Tính $f'(1)$. \end{BookQuestion}}
```

Phương án một cột, hai cột, bốn cột.

```latex
{\vnthptsetup{choice-columns=1}
\begin{BookQuestion}[type=mcq] Tính $1+1$.
  \BookChoice{$1$} \BookChoice[correct]{$2$} \BookChoice{$3$} \BookChoice{$4$} \end{BookQuestion}
\vnthptsetup{choice-columns=2}
\begin{BookQuestion}[type=mcq] Tính $1+2$.
  \BookChoice{$1$} \BookChoice{$2$} \BookChoice[correct]{$3$} \BookChoice{$4$} \end{BookQuestion}
\vnthptsetup{choice-columns=4}
\begin{BookQuestion}[type=mcq] Tính $1+3$.
  \BookChoice{$1$} \BookChoice{$2$} \BookChoice{$3$} \BookChoice[correct]{$4$} \end{BookQuestion}}
```

Nhãn ý có nền.

```latex
{\vnthptsetup{tf-label-style=softbadge}
\begin{vnthpttfsol}
  \vnthpttfitem{a}{true}{Đạo hàm của đa thức là $f'(x)=2x-2$.}
  \vnthpttfitem{b}{false}{Với $x<1$ thì $f'(x)<0$ nên $f$ nghịch biến.}
\end{vnthpttfsol}}
```

Phiếu tự chấm thu gọn. Xem thêm \vnthptprintscorecard để so với phiếu cả trang.

```latex
\begin{BookExam}[title={Đề luyện tập}, time={15 phút}]
  \begin{BookQuestion}[type=short, level=recall] Tính $\log_2 8$. \BookAnswer{$3$} \end{BookQuestion}
  \vnthptsetup{scorecard-notes=false}
  \vnthptprintscorecard
\end{BookExam}
```

Khoảng cách, nét, ô phiếu và cỡ nhãn.

```latex
{\vnthptsetup{unit=6pt, hairline=0.8pt, rule=1pt, emphasis=4pt, column-gap=3em,
  omr-cell-size=8mm, omr-mark-size=14pt, label-size=14, label-leading=18, meta-size=11, meta-leading=14}
\begin{BookExam}[title={Đề luyện tập}, time={15 phút}]
  \begin{BookQuestion}[type=mcq, level=recall] Tính $1+1$.
    \BookChoice{$1$} \BookChoice[correct]{$2$} \BookChoice{$3$} \BookChoice{$4$} \end{BookQuestion}
  \begin{BookQuestion}[type=short, level=recall] Tính $\log_2 8$. \BookAnswer{$3$} \end{BookQuestion}
  \vnthptprintanswersheet
\end{BookExam}}
```

Cỡ tên chương, tên mục, đầu trang.

```latex
{\vnthptsetup{title-size=36, title-leading=42, section-size=18, section-leading=23,
  navigation-size=11, navigation-leading=14}
\BookChapter{Hàm số và phương trình}
\BookSection{Kiến thức cần nhớ}
Ôn nhanh kiến thức rồi làm một đề theo cấu trúc mới.\par\clearpage}
```
