# exam-05-olympiad: Tuyển tập đề thi Olympic

Tệp này đủ để soạn tài liệu bằng kiểu sách `exam-05-olympiad`. Không cần đọc tệp nào khác trong kho.

**Người dùng:** đưa tệp này cho một AI kèm câu: *"Đọc tệp hướng dẫn này rồi soạn tài liệu LaTeX cho nội dung sau, chỉ trả về mã: …"*. Tự viết tay thì chép một mẫu bên dưới rồi thay chữ.

**AI:** chỉ dùng lệnh và khóa có trong tệp này, không tự đặt thêm, không tự vẽ khung, tự đánh số hay tự đổi màu. Trả về một tài liệu biên dịch được ngay. Việc kiểu sách không có thì nói thẳng là không có.

## 1. Khung tài liệu

```latex
\documentclass[style=exam-05-olympiad, mode=student]{tsbook}
\BookSetup{title={Tên sách}, author={Tên tác giả}, year=2026}
\begin{document}
% nội dung đặt ở đây
\end{document}
```

Biên dịch bằng `latexmk -lualatex tên-tệp.tex`, hoặc chạy `lualatex` ba lần; chạy ít hơn thì mục lục, số tham chiếu và khung trang trí chưa đúng chỗ. Tải https://ducquanghuy51-art.github.io/TeX-Packages-v3/tai-ve/exam-05-olympiad.zip, giải nén cạnh tài liệu; tệp nén có sẵn các gói tính toán. Không nạp gói nào khác bằng `\usepackage` để đổi phông, lề hay màu.

Tùy chọn viết trong ngoặc vuông của `\documentclass`:

- `mode`: bản cho học sinh, bản giáo viên, bản chỉ kèm đáp án; nhận `student`, `teacher`, `keyonly`, bỏ trống là `student`.
- `solutions`: lời giải của câu hỏi; auto: theo mode; nhận `auto`, `inline`, `end`, `hide`, bỏ trống là `auto`.
- `answers`: đáp án ngắn; auto: theo mode; nhận `auto`, `inline`, `end`, `hide`, bỏ trống là `auto`.
- `locale`: ngôn ngữ của các nhãn; nhận `vi`, `en`, bỏ trống là `vi`.
- `theme`: bảng màu của gói; nhận `navy`, `crimson`, `emerald`, `monochrome`, bỏ trống là `navy`.
- `output`: đọc trên màn hình hay in; nhận `auto`, `screen`, `print`, bỏ trống là `auto`.
- `paper`: khổ giấy: auto (theo gói), a4, a5, b5, letter hoặc khổ riêng của gói; nhận `17x24`, `b5`, `a4`, bỏ trống là `17x24`.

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
\documentclass[style=exam-05-olympiad, mode=student]{tsbook}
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
\documentclass[style=exam-05-olympiad, mode=teacher]{tsbook}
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

Chỉ `exam-05-olympiad` có các lệnh dưới đây; đổi `style` thì phải bỏ chúng. Dùng xen với lệnh chung.

### Lời giải

- `\begin{obclaim}[tên]`: Khẳng định trong lời giải, đánh số lại ở mỗi lời giải.
  - `[tên]`: tên khẳng định, in trong ngoặc
- `\begin{obclaimproof}[tên]`: Chứng minh khẳng định, kết thúc bằng hình thoi.
  - `[tên]`: nhãn thay cho nhãn có sẵn
- `\obscore{điểm}`: Mốc điểm ở lề ngoài. Tổng các mốc được so với điểm của câu; lệch thì có cảnh báo khi dựng.
  - `{điểm}`: số điểm của bước

Khẳng định, chứng minh và mốc điểm. Câu có marks=7 nên các mốc cộng lại phải bằng 7.

```latex
\begin{BookQuestion}[type=essay, marks=7, title={Bất đẳng thức Nesbitt}]
  Cho $a,b,c$ là các số thực dương. Chứng minh rằng $\obsumcyc \frac{a}{b+c}\ge\frac32$.
  \begin{BookSolution}[show=inline]
    \begin{obclaim}
      Với mọi $a,b,c>0$ ta có $(a+b+c)^2\ge 3(ab+bc+ca)$.
    \end{obclaim}
    \begin{obclaimproof}
      Bất đẳng thức tương đương với $\frac12\obsumcyc(a-b)^2\ge 0$.\obscore{2}
    \end{obclaimproof}
    Theo Cauchy--Schwarz,
    \[ \obsumcyc \frac{a}{b+c}\ge\frac{(a+b+c)^2}{2(ab+bc+ca)}.\obscore{3} \]
    Kết hợp với khẳng định trên ta được điều phải chứng minh.\obscore{2}
  \end{BookSolution}
\end{BookQuestion}
```

Đặt tên cho khẳng định và chứng minh.

```latex
\begin{BookQuestion}[type=essay, title={Số chính phương}]
  Chứng minh rằng $n^2+n+1$ không là số chính phương với mọi $n\ge 1$.
  \begin{BookSolution}[show=inline]
    \begin{obclaim}[Kẹp giữa hai số]
      $n^2<n^2+n+1<(n+1)^2$.
    \end{obclaim}
    \begin{obclaimproof}[Kiểm tra]
      Hiệu hai vế lần lượt là $n+1>0$ và $n>0$.
    \end{obclaimproof}
    Giữa hai số chính phương liên tiếp không có số chính phương nào.
  \end{BookSolution}
\end{BookQuestion}
```

- `\begin{obrubric}`: Thang điểm, tự cộng tổng.
- `\obrubricitem{điểm}{ý chấm}`: Một dòng của thang điểm.
  - `{điểm}`: số điểm
  - `{ý chấm}`: việc phải làm được

Ba ý chấm.

```latex
\begin{obrubric}
  \obrubricitem{3}{Đưa về đồng dư theo môđun $3$.}
  \obrubricitem{3}{Xét hai trường hợp chẵn, lẻ.}
  \obrubricitem{1}{Kết luận.}
\end{obrubric}
```

### Ghi chú sau câu hỏi

- `\begin{obremark}[tên]`: Nhận xét.
  - `[tên]`: nhãn thay cho nhãn có sẵn

Nhãn có sẵn.

```latex
\begin{obremark}
  Dấu bằng xảy ra khi và chỉ khi $a=b=c$.
\end{obremark}
```

Đổi nhãn.

```latex
\begin{obremark}[Khi nào có dấu bằng]
  Khi và chỉ khi $a=b=c$.
\end{obremark}
```

- `\begin{obextension}[tên]`: Mở rộng.
  - `[tên]`: nhãn thay cho nhãn có sẵn

Nhãn có sẵn.

```latex
\begin{obextension}
  Thay số $3$ bằng số nguyên tố lẻ $p$ bất kỳ thì kết quả đổi thế nào?
\end{obextension}
```

- `\begin{obcommentary}[tên]`: Bình luận.
  - `[tên]`: nhãn thay cho nhãn có sẵn

Nhãn có sẵn.

```latex
\begin{obcommentary}
  Ý chính là viết $\frac{a}{b+c}=\frac{a^2}{a(b+c)}$ để dùng được Cauchy--Schwarz.
\end{obcommentary}
```

- `\begin{obgeneralization}[tên]`: Bài toán tổng quát.
  - `[tên]`: nhãn thay cho nhãn có sẵn

Nhãn có sẵn.

```latex
\begin{obgeneralization}
  Với $x_1,\dots,x_n>0$ có tổng $s$ thì $\sum_{i=1}^n \frac{x_i}{s-x_i}\ge\frac{n}{n-1}$.
\end{obgeneralization}
```

- `\begin{obsimilarprob}[khóa]`: Bài toán tương tự, có đáp số ngắn.
  - `[khóa]`: các khóa title, answer
  - `title=`: nhãn của khung; chữ, bỏ trống là `nhãn có sẵn`
  - `answer=`: đáp số in ở góc dưới; chữ, bỏ trống là `trống`

Có đáp số.

```latex
\begin{obsimilarprob}[answer={$2$}]
  Tìm giá trị nhỏ nhất của $\frac{a}{b}+\frac{b}{a}$ với $a,b>0$.
\end{obsimilarprob}
```

Đổi nhãn.

```latex
\begin{obsimilarprob}[title={Tự luyện}]
  Chứng minh rằng $a^2+b^2+c^2\ge ab+bc+ca$ với mọi số thực $a,b,c$.
\end{obsimilarprob}
```

### Hình cạnh đề

- `\begin{obprobfigure}[tỉ lệ]{hình}`: Chữ bên trái, hình bên phải, không tách trang.
  - `[tỉ lệ]`: phần bề ngang dành cho hình; bỏ trống là 0.38
  - `{hình}`: mã TikZ

Hình cạnh đề.

```latex
\begin{BookQuestion}[type=essay, title={Tam giác đều}]
  \begin{obprobfigure}{%
    \begin{tikzpicture}[scale=0.8]
      \draw (0,0) -- (3.4,0) -- (60:3.4) -- cycle;
      \draw[dashed] (60:3.4) -- (1.7,0);
      \node[above] at (60:3.4) {$A$}; \node[left] at (0,0) {$B$};
      \node[right] at (3.4,0) {$C$}; \node[below] at (1.7,0) {$M$};
    \end{tikzpicture}}
    Cho tam giác $ABC$ có $AB=AC$, góc $\widehat{BAC}=\obang{60}$ và $M$ là trung điểm $BC$. Chứng minh
    rằng tam giác $ABC$ đều và $AM=\frac{\sqrt3}{2}BC$.
  \end{obprobfigure}
\end{BookQuestion}
```

Hình hẹp hơn.

```latex
\begin{BookQuestion}[type=essay, title={Hình vuông}]
  \begin{obprobfigure}[0.2]{%
    \begin{tikzpicture}[scale=0.8]
      \draw (0,0) rectangle (2,2); \draw (0,0) -- (2,2);
    \end{tikzpicture}}
    Hình vuông có đường chéo bằng $4$. Tính diện tích hình vuông.
  \end{obprobfigure}
\end{BookQuestion}
```

### Chuyên đề và thống kê

- `\obtopics{các chuyên đề}`: Chuyên đề của câu, đặt ngay trước BookQuestion. Không in ra tại chỗ, chỉ dùng cho bảng tra cứu.
  - `{các chuyên đề}`: cách nhau bằng dấu phẩy

Hai câu trong một đề.

```latex
\begin{BookExam}[title={Đề luyện tập}, time={90 phút}]
  \obtopics{Số học}
  \begin{BookQuestion}[type=essay, level=apply, marks=7, title={Bội của 3}]
    Tìm tất cả số nguyên dương $n$ sao cho $3\obdivides 2^n+1$.
  \end{BookQuestion}
  \obtopics{Đại số, Tổ hợp}
  \begin{BookQuestion}[type=essay, level=advanced, marks=7, title={Phần nguyên}]
    Đếm số nguyên dương $n\le 100$ sao cho $\obceil{\frac n2}$ là số chẵn.
  \end{BookQuestion}
\end{BookExam}
```

- `\obprintexamstats`: Bảng số câu, tổng điểm, độ khó trung bình của từng đề trong sách.

Thống kê các đề đã có trong sách.

```latex
\obprintexamstats
```

- `\obprinttopicindex`: Bảng tra cứu câu theo chuyên đề.
- `\obsettopicorder{các chuyên đề}`: Thứ tự chuyên đề trong bảng tra cứu; nên đặt trước \begin{document}.
  - `{các chuyên đề}`: cách nhau bằng dấu phẩy

Tra cứu theo thứ tự đã đặt.

```latex
\obsettopicorder{Đại số, Số học, Tổ hợp}
\obprinttopicindex
```

### Ký hiệu toán

- `\obsumcyc`: Tổng hoán vị.
- `\obprodcyc`: Tích hoán vị.
- `\obsumsym`: Tổng đối xứng.

Ba ký hiệu.

```latex
\[ \obsumcyc a^2b=a^2b+b^2c+c^2a, \qquad \obprodcyc(a+b)=(a+b)(b+c)(c+a), \qquad \obsumsym a^2b \]
```

- `\obdivides`: Chia hết.
- `\obndivides`: Không chia hết.
- `\obequivmod{a}{b}{m}`: Đồng dư.
  - `{a}`: vế trái
  - `{b}`: vế phải
  - `{m}`: môđun
- `\obnequivmod{a}{b}{m}`: Không đồng dư.
  - `{a}`: vế trái
  - `{b}`: vế phải
  - `{m}`: môđun
- `\oblcm`: Bội chung nhỏ nhất.
- `\obord`: Cấp của một số theo môđun.

Ký hiệu số học.

```latex
$3\obdivides 9$, \quad $3\obndivides 10$, \quad $\obequivmod{2^4}{1}{15}$, \quad $\obnequivmod{2^3}{1}{15}$,
\quad $\oblcm(2,4)=4$, \quad $\obord_3(2)=2$.
```

- `\obfloor*[cỡ]{x}`: Phần nguyên dưới.
  - `*`: tự giãn theo nội dung
  - `[cỡ]`: \big, \Big, … khi muốn tự chọn cỡ ngoặc
  - `{x}`: biểu thức
- `\obceil*[cỡ]{x}`: Phần nguyên trên.
  - `*`: tự giãn theo nội dung
  - `[cỡ]`: \big, \Big, …
  - `{x}`: biểu thức
- `\obabs*[cỡ]{x}`: Giá trị tuyệt đối.
  - `*`: tự giãn theo nội dung
  - `[cỡ]`: \big, \Big, …
  - `{x}`: biểu thức
- `\obnorm*[cỡ]{x}`: Chuẩn của vectơ.
  - `*`: tự giãn theo nội dung
  - `[cỡ]`: \big, \Big, …
  - `{x}`: biểu thức

Dạng thường và dạng tự giãn.

```latex
Dạng thường: $\obfloor{x}$, $\obceil{x}$, $\obabs{x+y}$, $\obnorm{u+v}$.

Dạng có dấu sao: $\displaystyle \obfloor*{\frac n2},\ \obceil*{\frac n2},\ \obabs*{\frac{x}{y}},\ \obnorm*{\frac{u}{2}}$.
```

- `\obang{số}`: Số đo góc theo độ.
  - `{số}`: số đo

Trong công thức.

```latex
$\widehat{BAC}=\obang{60}$
```
