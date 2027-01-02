# notebook-07-cornell: Sổ ghi chép Cornell

Tệp này đủ để soạn tài liệu bằng kiểu sách `notebook-07-cornell`. Không cần đọc tệp nào khác trong kho.

**Người dùng:** đưa tệp này cho một AI kèm câu: *"Đọc tệp hướng dẫn này rồi soạn tài liệu LaTeX cho nội dung sau, chỉ trả về mã: …"*. Tự viết tay thì chép một mẫu bên dưới rồi thay chữ.

**AI:** chỉ dùng lệnh và khóa có trong tệp này, không tự đặt thêm, không tự vẽ khung, tự đánh số hay tự đổi màu. Trả về một tài liệu biên dịch được ngay. Việc kiểu sách không có thì nói thẳng là không có.

## 1. Khung tài liệu

```latex
\documentclass[style=notebook-07-cornell, mode=student]{tsbook}
\BookSetup{title={Tên sách}, author={Tên tác giả}, year=2026}
\begin{document}
% nội dung đặt ở đây
\end{document}
```

Biên dịch bằng `latexmk -lualatex tên-tệp.tex`, hoặc chạy `lualatex` ba lần; chạy ít hơn thì mục lục, số tham chiếu và khung trang trí chưa đúng chỗ. Tải https://ducquanghuy51-art.github.io/TeX-Packages-v3/tai-ve/notebook-07-cornell.zip, giải nén cạnh tài liệu; tệp nén có sẵn các gói tính toán. Không nạp gói nào khác bằng `\usepackage` để đổi phông, lề hay màu.

Tùy chọn viết trong ngoặc vuông của `\documentclass`:

- `mode`: bản cho học sinh, bản giáo viên, bản chỉ kèm đáp án; nhận `student`, `teacher`, `keyonly`, bỏ trống là `student`.
- `solutions`: lời giải của câu hỏi; auto: theo mode; nhận `auto`, `inline`, `end`, `hide`, bỏ trống là `auto`.
- `answers`: đáp án ngắn; auto: theo mode; nhận `auto`, `inline`, `end`, `hide`, bỏ trống là `auto`.
- `locale`: ngôn ngữ của các nhãn; nhận `vi`, `en`, bỏ trống là `vi`.
- `theme`: bảng màu của gói; nhận `obsidian`, `classicbw`, bỏ trống là `obsidian`.
- `output`: đọc trên màn hình hay in; nhận `screen`, `print`, bỏ trống là `screen`.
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
\documentclass[style=notebook-07-cornell, mode=student]{tsbook}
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
\documentclass[style=notebook-07-cornell, mode=teacher]{tsbook}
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
- `\begin{BookFigure}[khóa] ... \end{BookFigure}`: Hình có chú thích và số. Bên trong là hình bất kỳ, kể cả hình do gói tính toán vẽ. Khóa `number`, `label`.
  - `caption`: chú thích.
  - `place`: trong khối chữ, ở lề, hay tràn rộng; nhận `text`, `margin`, `wide`, bỏ trống là `text`.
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

Chỉ `notebook-07-cornell` có các lệnh dưới đây; đổi `style` thì phải bỏ chúng. Dùng xen với lệnh chung.

### Cột gợi nhớ

- `\cncuetag{từ khóa}`: Nhãn từ khóa ở cột gợi nhớ; ghi luôn vào bảng từ khóa.
  - `{từ khóa}`: chữ trên nhãn
- `\cncueflashcard[khóa]{mặt trước}{mặt sau}`: Thẻ ghi nhớ nhỏ ở cột gợi nhớ, gom lại để in bằng cnprintflashcards.
  - `[khóa]`: các khóa tag, id
  - `{mặt trước}`: câu hỏi
  - `{mặt sau}`: câu trả lời
  - `tag=`: chủ đề, in trên thẻ khi in để cắt; chữ, bỏ trống là `trống`
  - `id=`: mã thẻ, dùng khi xuất Anki; chữ, bỏ trống là `trống`

Nhãn và thẻ cạnh nội dung.

```latex
\cncuetag{Cực trị}%
Hàm số có đạo hàm đổi dấu tại $x_0$ thì đạt cực trị tại $x_0$.
\cncueflashcard[tag={cực trị}, id=GT-01]{Điều kiện đủ để $x_0$ là cực tiểu?}{$f'(x_0)=0$ và $f''(x_0)>0$.}
Điều kiện $f'(x_0)=0$ chưa đủ để có cực trị, ví dụ $y=x^3$ tại $x=0$.\par\vspace{2.5cm}
```

### Cột ghi chép

- `\begin{cnformulacard}[mã]{tên}`: Thẻ công thức có mã ở góc.
  - `[mã]`: bỏ trống là CT
  - `{tên}`: tên công thức
- `\cnformulasplit{công thức}{điều kiện}`: Công thức bên trái, điều kiện bên phải.
  - `{công thức}`: viết cả dấu đô la
  - `{điều kiện}`: lời ghi

Đạo hàm của thương.

```latex
\begin{cnformulacard}[GT-01]{Đạo hàm của thương}
  \cnformulasplit
    {$\displaystyle\Bigl(\frac{u}{v}\Bigr)'=\frac{u'v-uv'}{v^{2}}$}
    {$u,v$ khả vi và $v(x)\neq 0$.}
\end{cnformulacard}
```

- `\begin{cnformulacompare}[cách xếp]{tên}{nhãn trái}{nhãn phải}`: So sánh hai công thức, tách bằng \tcblower.
  - `[cách xếp]`: sidebyside: cạnh nhau; stack-on-narrow: cạnh nhau, tự xếp chồng khi cột hẹp hơn 10 cm; bỏ trống là xếp chồng; nhận `sidebyside`, `stack-on-narrow`
  - `{tên}`: tên khung
  - `{nhãn trái}`: nhãn phần đầu
  - `{nhãn phải}`: nhãn phần sau

Cạnh nhau.

```latex
\begin{cnformulacompare}[sidebyside]{Dễ nhầm lẫn}{Từng phần}{Đổi biến số}
  $\displaystyle\int u\,dv=uv-\int v\,du$
  \tcblower
  $\displaystyle\int f(u)\,u'\,dx=\int f(u)\,du$
\end{cnformulacompare}
```

Đặt trong khung hẹp 8 cm.

```latex
\begin{minipage}{8cm}
\begin{cnformulacompare}[stack-on-narrow]{Dễ nhầm lẫn}{Từng phần}{Đổi biến số}
  $\displaystyle\int u\,dv=uv-\int v\,du$
  \tcblower
  $\displaystyle\int f(u)\,u'\,dx=\int f(u)\,du$
\end{cnformulacompare}
\end{minipage}
```

- `\cnhandwritingspace[cao][nền]`: Khung viết tay.
  - `[cao]`: bỏ trống là 4cm
  - `[nền]`: chấm, ô vuông, dòng kẻ; nhận `dot`, `squared`, `ruled`, bỏ trống là `dot`

Ba loại nền.

```latex
\cnhandwritingspace[2cm]
\cnhandwritingspace[2cm][squared]
\cnhandwritingspace[2cm][ruled]
```

### Khung vẽ

- `\cngraphsketchpad[khóa]`: Khung trống có lưới và trục để phác thảo.
  - `[khóa]`: các khóa bên dưới
  - `width=`: bề rộng; độ dài, bỏ trống là `6cm`
  - `height=`: chiều cao; độ dài, bỏ trống là `5cm`
  - `axis=`: vẽ hai trục; nhận `true`, `false`, bỏ trống là `true`
  - `label=`: nhãn ở góc; chữ, bỏ trống là `trống`

Có trục và không trục.

```latex
\noindent\cngraphsketchpad[width=5cm, height=4cm, label={Phác thảo hai đồ thị}]\hfill
\cngraphsketchpad[width=5cm, height=4cm, axis=false]
```

- `\cngeopad[khóa]{hình}`: Khung vẽ hình, gốc tọa độ ở giữa.
  - `[khóa]`: các khóa bên dưới
  - `{hình}`: mã TikZ
  - `width=`: bề rộng; độ dài, bỏ trống là `5.5cm`
  - `height=`: chiều cao; độ dài, bỏ trống là `5cm`
  - `grid=`: nền; nhận `dot`, `none`, bỏ trống là `dot`
  - `label=`: nhãn ở góc; chữ, bỏ trống là `trống`
  - `setup=`: chạy trước khi vẽ, ví dụ đặt kiểu nét; mã TeX, bỏ trống là `trống`
  - `teacher-overlay=`: nét chỉ có ở bản giáo viên; mã TikZ, bỏ trống là `trống`
  - `student-overlay=`: nét chỉ có ở bản học sinh; mã TikZ, bỏ trống là `trống`

Nét riêng của bản giáo viên.

```latex
\noindent\cngeopad[width=5cm, height=4cm, label={Thiết diện}, setup={\tikzset{net/.style={cnPrimary, line width=1pt}}},
  teacher-overlay={\draw[cnWarn, dashed] (0,0) -- node[right] {$d$} (0,-0.8);}]{
  \draw[net] (0,0) circle (1.4);
  \draw[net] (-2.2,-0.8) -- (2.2,-0.8);
}
```

Nền trắng, nét riêng của bản học sinh.

```latex
\cnsetup{mode=student}%
\noindent\cngeopad[width=5cm, height=4cm, grid=none,
  student-overlay={\node[cnMuted] at (0,-1.6) {Vẽ tiếp đường cao};}]{
  \draw[cnPrimary] (-1.5,-1) -- (1.5,-1) -- (0.4,1.3) -- cycle;
}%
\cnsetup{mode=teacher}
```

- `\cngeosplit[khóa]{hình}{chữ}`: Khung vẽ bên trái, chữ bên phải.
  - `[khóa]`: nhận các khóa của cngeopad
  - `{hình}`: mã TikZ
  - `{chữ}`: phần bên phải

Mặt phẳng cắt mặt cầu.

```latex
\cngeosplit[height=4cm]{
  \draw[cnPrimary, line width=0.8pt] (0,0) circle (1.4);
  \draw[cnPrimary] (-2.2,-0.8) -- (2.2,-0.8);
  \fill[cnAccent] (0,0) circle (2pt) node[above, text=black] {$I$};
}{
  Mặt phẳng cách tâm một khoảng $d<R$ cắt mặt cầu theo đường tròn bán kính $r=\sqrt{R^{2}-d^{2}}$.
}
```

### Tờ tra cứu nhanh

- `\begin{cncheatsheet}[khóa]`: Trang riêng nhiều cột để tra cứu nhanh.
  - `[khóa]`: các khóa bên dưới
  - `cols=`: số cột; nhận `2`, `3`, bỏ trống là `2`
  - `title=`: tên tờ; chữ, bỏ trống là `Bảng tra cứu nhanh`
  - `chapter-tag=`: nhãn chương; chữ, bỏ trống là `chương đang mở`
  - `rule=`: vạch ngăn cột; nhận `true`, `false`, bỏ trống là `true`
  - `priority=`: số sao ưu tiên; nhận `1`, `2`, `3`, bỏ trống là `3`
  - `card=`: số của tờ; chữ, bỏ trống là `số chương`
  - `scan=`: thời gian đọc lướt; viết theo phút thì thước ở đầu tờ chia theo; chữ, bỏ trống là `3 phút`
  - `qr-url=`: mã QR ở góc; địa chỉ, bỏ trống là `trống`
- `\begin{cncsblock}[màu]{số}{tên}`: Một khối trong tờ.
  - `[màu]`: bỏ trống là cnAccent
  - `{số}`: số thứ tự
  - `{tên}`: tên khối
- `\cncsitem{nhãn}{công thức}`: Một dòng nhãn và công thức.
  - `{nhãn}`: tên
  - `{công thức}`: không cần dấu đô la
- `\cncstable{cột}{nội dung}`: Bảng nhỏ.
  - `{cột}`: viết theo tabular
  - `{nội dung}`: các hàng
- `\cncsalert{chữ}`: Dải cảnh báo.
  - `{chữ}`: lời cảnh báo

Hai cột.

```latex
\begin{cncheatsheet}[title={Tra cứu nhanh: đạo hàm}, scan={5 phút}]
  \begin{cncsblock}{01}{Bảng đạo hàm}
    \cncstable{@{}c|c|c|c@{}}{
      $f$ & $f'$ & $f$ & $f'$\\\hline
      $x^{n}$ & $nx^{n-1}$ & $\sin x$ & $\cos x$\\
      $e^{x}$ & $e^{x}$ & $\cos x$ & $-\sin x$\\
      $\ln x$ & $\frac{1}{x}$ & $\tan x$ & $\frac{1}{\cos^{2}x}$}
  \end{cncsblock}
  \cncsalert{Đạo hàm của thương chỉ xác định khi $v\neq 0$.}
  \columnbreak
  \begin{cncsblock}[cnPrimary]{02}{Quy tắc}
    \cncsitem{Tích}{(uv)'=u'v+uv'}
    \cncsitem{Hàm hợp}{[f(u)]'=f'(u)\,u'}
  \end{cncsblock}
\end{cncheatsheet}
```

Ba cột, không vạch ngăn, hai sao, có mã QR.

```latex
\begin{cncheatsheet}[cols=3, title={Quy tắc tính}, chapter-tag={ÔN TẬP}, rule=false, priority=2, card=12, qr-url={https://example.org}]
  \begin{cncsblock}{01}{Đạo hàm} \cncsitem{Tổng}{(u+v)'=u'+v'} \end{cncsblock}
  \columnbreak
  \begin{cncsblock}{02}{Lũy thừa} \cncsitem{Tích}{a^m a^n=a^{m+n}} \end{cncsblock}
  \columnbreak
  \begin{cncsblock}{03}{Lôgarit} \cncsitem{Tích}{\log(ab)=\log a+\log b} \end{cncsblock}
\end{cncheatsheet}
```

Một sao ưu tiên.

```latex
\begin{cncheatsheet}[priority=1]
  \begin{cncsblock}{01}{Lượng giác} \cncsitem{Cơ bản}{\sin^2x+\cos^2x=1} \end{cncsblock}
\end{cncheatsheet}
```

- `\cncsbadge{loại}`: Thẻ đánh dấu.
  - `{loại}`: cốt lõi, vận dụng cao, hay sai, giải nhanh; nhận `core`, `vdc`, `trap`, `fast`

Bốn thẻ.

```latex
\cncsbadge{core}\quad\cncsbadge{vdc}\quad\cncsbadge{trap}\quad\cncsbadge{fast}
```

- `\cncspriority{số sao}`: Số sao ưu tiên.
  - `{số sao}`: số sao tô đặc; nhận `1`, `2`, `3`

Ba mức.

```latex
\cncspriority{1}\qquad\cncspriority{2}\qquad\cncspriority{3}
```

- `\cncskeyseq{các phím}`: Chuỗi phím nối bằng mũi tên.
  - `{các phím}`: cách nhau bằng dấu phẩy

Bấm đạo hàm tại một điểm.

```latex
\cncskeyseq{SHIFT, d/dx, CALC} rồi \BookKey{=}
```

- `\cncsdecisiontree{gốc}{điều kiện 1}{kết luận 1}{điều kiện 2}{kết luận 2}`: Cây hai nhánh, rộng hết cột.
  - `{gốc}`: câu hỏi
  - `{điều kiện 1}`: nhánh trái
  - `{kết luận 1}`: nhánh trái
  - `{điều kiện 2}`: nhánh phải
  - `{kết luận 2}`: nhánh phải

Tam thức không âm.

```latex
\cncsdecisiontree{$y'=ax^{2}+bx+c\ge0\ \forall x\in\mathbb R$}
  {$a\neq0$}{$a>0$ và $\Delta\le0$}
  {$a=0$}{$b=0$ và $c\ge0$}
```

- `\cncsvisualpair{hình}{chữ}`: Hình nhỏ cạnh chữ.
  - `{hình}`: một trong các hình dưới đây
  - `{chữ}`: lời ghi
- `\cncsmicrograph{hình}`: Khung đồ thị 1,8 × 1,2 cm có trục.
  - `{hình}`: mã TikZ

Hình có sẵn và hình tự vẽ.

```latex
\cncsvisualpair{\cncscubiccurve{+}{+}}{\textbf{Bậc ba}, $a>0$, hai cực trị}
\cncsvisualpair{\cncsmicrograph{\draw[cnAccent, line width=0.8pt] plot[domain=-0.7:0.7, samples=30] (\x, {0.9*\x*\x-0.3});}}
  {\textbf{Bậc hai}, tự vẽ trong khung nhỏ}
```

- `\cncscubiccurve{dấu a}{dấu Δ}`: Dáng đồ thị bậc ba.
  - `{dấu a}`: dấu của hệ số a; nhận `+`, `-`
  - `{dấu Δ}`: +: hai cực trị; -: không có cực trị; nhận `+`, `-`

Bốn dáng.

```latex
\cncscubiccurve{+}{+}\enspace\cncscubiccurve{+}{-}\enspace\cncscubiccurve{-}{+}\enspace\cncscubiccurve{-}{-}
```

- `\cncsquarticcurve{dấu a}{dấu ab}`: Dáng đồ thị trùng phương.
  - `{dấu a}`: dấu của hệ số a; nhận `+`, `-`
  - `{dấu ab}`: +: a, b cùng dấu, một cực trị; -: a, b trái dấu, ba cực trị; nhận `+`, `-`

Bốn dáng.

```latex
\cncsquarticcurve{+}{+}\enspace\cncsquarticcurve{+}{-}\enspace\cncsquarticcurve{-}{+}\enspace\cncsquarticcurve{-}{-}
```

- `\cncsrationalcurve{dấu}`: Dáng đồ thị bậc nhất trên bậc nhất.
  - `{dấu}`: +: đồng biến; -: nghịch biến; nhận `+`, `-`

Hai dáng.

```latex
\cncsrationalcurve{+}\enspace\cncsrationalcurve{-}
```

- `\cncsquadlinearcurve{dấu a}{dấu Δ}`: Dáng đồ thị bậc hai trên bậc nhất.
  - `{dấu a}`: dấu của hệ số góc tiệm cận xiên; nhận `+`, `-`
  - `{dấu Δ}`: +: hai cực trị; -: không có cực trị; nhận `+`, `-`

Bốn dáng.

```latex
\cncsquadlinearcurve{+}{+}\enspace\cncsquadlinearcurve{+}{-}\enspace\cncsquadlinearcurve{-}{+}\enspace\cncsquadlinearcurve{-}{-}
```

### Cách trình bày trang

- `\cnsetup{khóa}`: Đổi cách trình bày của cả cuốn từ chỗ viết trở đi.
  - `{khóa}`: các khóa bên dưới
  - `grid=`: nền giấy; nhận `dot`, `squared`, `ruled`, `none`, bỏ trống là `dot`
  - `header=`: đầu trang; nhận `true`, `false`, bỏ trống là `true`
  - `summary=`: vùng tóm tắt cuối trang; nhận `true`, `false`, bỏ trống là `true`
  - `tabs=`: nhãn chương ở mép trang; nhận `true`, `false`, bỏ trống là `true`
  - `grid-snap=`: khoảng cách quanh hộp theo bước lưới 5 mm; nhận `true`, `false`, bỏ trống là `false`
  - `kicker=`: dòng nhỏ ở đầu trang; chữ, bỏ trống là `tên sách`
  - `datelabel=`: nhãn ngày; chữ, bỏ trống là `Ngày ghi chép:`
  - `pagelabel=`: nhãn số trang; chữ, bỏ trống là `Trang`
  - `level1=`: ô đánh dấu thứ nhất; chữ, bỏ trống là `Cần ôn lại`
  - `level2=`: ô đánh dấu thứ hai; chữ, bỏ trống là `Đã hiểu`
  - `level3=`: ô đánh dấu thứ ba; chữ, bỏ trống là `Thành thạo`
  - `summarytitle=`: tên vùng tóm tắt; chữ, bỏ trống là `có sẵn`
  - `handwritinglabel=`: nhãn của cnhandwritingspace; chữ, bỏ trống là `có sẵn`
  - `flashlabel=`: nhãn của cncueflashcard; chữ, bỏ trống là `THẺ NHỚ`

Nền ô vuông, bỏ đầu trang và vùng tóm tắt.

```latex
\clearpage\cnsetup{grid=squared, header=false, summary=false, tabs=false}
Trang này chỉ còn cột gợi nhớ và cột ghi chép.
\clearpage\cnsetup{grid=dot, header=true, summary=true, tabs=true}
```

Nền dòng kẻ và mọi nhãn tự đặt.

```latex
\clearpage\cnsetup{grid=ruled, kicker={SỔ TAY LỚP 12A}, datelabel={Hôm nay:}, pagelabel={Tờ}, level1={Chưa vững},
  level2={Tạm ổn}, level3={Chắc chắn}, summarytitle={GHI NHỚ}, handwritinglabel={VIẾT Ở ĐÂY}, flashlabel={HỎI NHANH}}
Các nhãn ở đầu trang và cuối trang đã đổi.
\cncueflashcard{Câu hỏi?}{Trả lời.}
\cnhandwritingspace[3cm]
\clearpage\cnsetup{grid=dot, kicker={\BookOption{title}}, datelabel={Ngày ghi chép:}, pagelabel={Trang}, level1={Cần ôn lại},
  level2={Đã hiểu}, level3={Thành thạo}, summarytitle={TÓM TẮT CỐT LÕI \& GHI NHỚ (SUMMARY)},
  handwritinglabel={KHÔNG GIAN VIẾT TAY}, flashlabel={THẺ NHỚ}}
```

Không nền, khoảng cách hộp theo bước 5 mm.

```latex
\clearpage\cnsetup{grid=none, grid-snap=true}
Dòng chữ trước thẻ.
\begin{cnformulacard}[GT-02]{Đạo hàm của tích} $(uv)'=u'v+uv'$ \end{cnformulacard}
Dòng chữ sau thẻ.
\clearpage\cnsetup{grid=dot, grid-snap=false}
```

### Cuối sách

- `\begin{cnindextable}`: Khung bảng tra cứu có ô theo dõi ba lần ôn; sang trang mới khi kết thúc.
- `\cnprintautoindex[khóa]`: Các dòng đã ghi tự động; đặt trong cnindextable.
  - `[khóa]`: khóa filter
  - `filter=`: all: mọi dòng; formula: chỉ các thẻ công thức; nhận `all`, `formula`, bỏ trống là `all`

Bảng công thức. Bật \cnsetup{index-formulas=true} trước các thẻ công thức cần ghi.

```latex
\clearpage\cnsetup{index-formulas=true}
\begin{cnformulacard}[OX-01]{Khoảng cách từ điểm đến mặt phẳng}
  $d(M,(P))=\dfrac{|Ax_0+By_0+Cz_0+D|}{\sqrt{A^{2}+B^{2}+C^{2}}}$
\end{cnformulacard}
\begin{cnformulacard}[OX-02]{Khoảng cách giữa hai điểm}
  $AB=\sqrt{(x_B-x_A)^2+(y_B-y_A)^2+(z_B-z_A)^2}$
\end{cnformulacard}
\cnsetup{index-formulas=false}\clearpage
\begin{cnindextable}
  \cnprintautoindex[filter=formula]
\end{cnindextable}
```

- `\cnprinttagindex`: Bảng từ khóa của cncuetag.

Các từ khóa đã ghi.

```latex
\clearpage
\cncuetag{Khoảng cách}Từ khóa của trang này cũng có trong bảng.\par\vspace{2cm}
\cnprinttagindex
```

- `\cnprintflashcards[khóa]`: In mọi thẻ ghi nhớ để cắt.
  - `[khóa]`: các khóa layout, chapter
  - `layout=`: duplex: trang mặt trước rồi trang mặt sau; foldable: hai mặt cạnh nhau để gấp đôi; nhận `duplex`, `foldable`, bỏ trống là `duplex`
  - `chapter=`: mọi chương hay chỉ chương đang mở; nhận `all`, `current`, bỏ trống là `all`

Hai mặt giấy.

```latex
\cnprintflashcards
```

Gấp đôi, chỉ chương đang mở.

```latex
\cnprintflashcards[layout=foldable, chapter=current]
```

- `\cnbackcover{khóa}`: Bìa sau.
  - `{khóa}`: các khóa bên dưới
  - `brand=`: tên sách; chữ, bỏ trống là `trống`
  - `tagline=`: câu giới thiệu; chữ, bỏ trống là `trống`
  - `price=`: giá; chữ, bỏ trống là `trống`
  - `isbn=`: mã số sách, vẽ kèm mã vạch; số và dấu gạch, bỏ trống là `trống`
  - `website=`: trang web; chữ, bỏ trống là `trống`
  - `qr-url=`: mã QR; địa chỉ, bỏ trống là `trống`

Đủ sáu mục.

```latex
\cnbackcover{
  brand={Sổ tay công thức Toán 12},
  tagline={Ghi chép có hệ thống, câu hỏi gợi nhớ và phần tóm tắt cuối trang.},
  price={129.000 đ},
  isbn={978-604-0000-00-0},
  website={example.org},
  qr-url={https://example.org}
}
```
