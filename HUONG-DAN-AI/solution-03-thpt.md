# solution-03-thpt: Sách lời giải đề thi THPT

Tệp này đủ để soạn tài liệu bằng kiểu sách `solution-03-thpt`. Không cần đọc tệp nào khác trong kho.

**Người dùng:** đưa tệp này cho một AI kèm câu: *"Đọc tệp hướng dẫn này rồi soạn tài liệu LaTeX cho nội dung sau, chỉ trả về mã: …"*. Tự viết tay thì chép một mẫu bên dưới rồi thay chữ.

**AI:** chỉ dùng lệnh và khóa có trong tệp này, không tự đặt thêm, không tự vẽ khung, tự đánh số hay tự đổi màu. Trả về một tài liệu biên dịch được ngay. Việc kiểu sách không có thì nói thẳng là không có.

## 1. Khung tài liệu

```latex
\documentclass[style=solution-03-thpt, mode=student]{tsbook}
\BookSetup{title={Tên sách}, author={Tên tác giả}, year=2026}
\begin{document}
% nội dung đặt ở đây
\end{document}
```

Biên dịch bằng `latexmk -lualatex tên-tệp.tex`, hoặc chạy `lualatex` ba lần; chạy ít hơn thì mục lục, số tham chiếu và khung trang trí chưa đúng chỗ. Tải https://ducquanghuy51-art.github.io/TeX-Packages-v3/tai-ve/solution-03-thpt.zip, giải nén cạnh tài liệu; tệp nén có sẵn các gói tính toán. Không nạp gói nào khác bằng `\usepackage` để đổi phông, lề hay màu.

Tùy chọn viết trong ngoặc vuông của `\documentclass`:

- `mode`: bản cho học sinh, bản giáo viên, bản chỉ kèm đáp án; nhận `student`, `teacher`, `keyonly`, bỏ trống là `student`.
- `solutions`: lời giải của câu hỏi; auto: theo mode; nhận `auto`, `inline`, `end`, `hide`, bỏ trống là `auto`.
- `answers`: đáp án ngắn; auto: theo mode; nhận `auto`, `inline`, `end`, `hide`, bỏ trống là `auto`.
- `locale`: ngôn ngữ của các nhãn; nhận `vi`, `en`, bỏ trống là `vi`.
- `theme`: bảng màu của gói; nhận `aops`, `zkai`, `cambridge`, `monochrome`, bỏ trống là `aops`.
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
\documentclass[style=solution-03-thpt, mode=student]{tsbook}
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
\documentclass[style=solution-03-thpt, mode=teacher]{tsbook}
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

Chỉ `solution-03-thpt` có các lệnh dưới đây; đổi `style` thì phải bỏ chúng. Dùng xen với lệnh chung.

### Lời giải từng bước

- `\smstep{số}{tên}{nội dung}`: Một bước trên trục mốc.
  - `{số}`: số thứ tự
  - `{tên}`: tên bước
  - `{nội dung}`: lời giải của bước

Ba bước có điểm từng bước.

```latex
\begin{BookSolution}[show=inline]
  \smstep{1}{Tính đạo hàm}{\BookExplain{y'=3x^2-6x+m}{Tham số $m$ giữ nguyên.} \smscore{0.25}}
  \smstep{2}{Đặt điều kiện}{\BookExplain{\Delta'=9-3m>0\iff m<3}{Hai nghiệm phân biệt.} \smscore{0.25}}
  \smstep{3}{Kết luận}{\BookExplain{x^3-3x^2+mx-1 \text{ có hai điểm cực trị}\iff\Delta'=9-3m>0\iff m<3}{Dòng dài thì đặt lời giải thích bên dưới.}}
\end{BookSolution}
```

- `\smconc{ý}{đúng sai}{lý do}`: Dòng kết luận một ý đúng sai.
  - `{ý}`: ví dụ a)
  - `{đúng sai}`: true: đúng; false: sai; nhận `true`, `false`
  - `{lý do}`: lý do

Hai ý.

```latex
\smconc{a)}{true}{Khớp với kết quả đã tính.}
\smconc{b)}{false}{Tại $x=1$ hàm số đạt cực tiểu.}
```

- `\begin{smtwoways}{cách 1}{cách 2}`: Hai cách giải cạnh nhau.
  - `{cách 1}`: tên cách bên trái
  - `{cách 2}`: tên cách bên phải
- `\smwaybreak`: Ngăn hai cách trong smtwoways.

Khảo sát và thử giá trị.

```latex
\begin{smtwoways}{Cách 1: khảo sát hàm số}{Cách 2: thử giá trị}
  Hàm $f(x)=x^3-3x$ có cực đại $f(-1)=2$, cực tiểu $f(1)=-2$. Vậy $-2<m<2$.
  \smwaybreak
  Với $m=2$: $(x+1)^2(x-2)=0$ có nghiệm kép, loại dấu bằng. Với $m=0$: có ba nghiệm $0$, $\pm\sqrt3$.
\end{smtwoways}
```

### Câu đúng sai xét từng ý

- `\begin{smtfsolution}`: Đủ bốn ý; tự in dải tổng kết và quy tắc tính điểm.
- `\smtfitem{ý}{mệnh đề}{đúng sai}{chứng minh}`: Một ý.
  - `{ý}`: a), b), c), d)
  - `{mệnh đề}`: mệnh đề của ý
  - `{đúng sai}`: true: đúng; false: sai; nhận `true`, `false`
  - `{chứng minh}`: dùng được smtfstep và smtfwhy
- `\smtfstep{số}{tên}`: Bước nhỏ trong chứng minh.
  - `{số}`: số thứ tự
  - `{tên}`: tên bước
- `\smtfwhy{chữ}`: Lý do đúng hoặc chỗ sai, tự chọn theo ý.
  - `{chữ}`: lý do

Bốn ý.

```latex
\begin{BookSolution}[show=inline]
  \begin{smtfsolution}
    \smtfitem{a)}{$f'(x)=3x^2-3$.}{true}{\smtfstep{1}{Đạo hàm từng hạng tử}\smtfwhy{Đúng công thức đạo hàm.}}
    \smtfitem{b)}{Hàm số nghịch biến trên $(-1;1)$.}{true}{\smtfwhy{$f'(x)<0$ trên $(-1;1)$.}}
    \smtfitem{c)}{Hàm số đạt cực đại tại $x=1$.}{false}{\smtfwhy{$f'$ đổi dấu từ $-$ sang $+$ nên $x=1$ là điểm cực tiểu.}}
    \smtfitem{d)}{Giá trị cực tiểu bằng $0$.}{true}{\smtfwhy{$f(1)=0$.}}
  \end{smtfsolution}
\end{BookSolution}
```

### Bài toán thực tế

- `\smphase{số}{tên}{nội dung}`: Một giai đoạn của bài toán thực tế, mỗi giai đoạn một màu.
  - `{số}`: số thứ tự; nhận `1`, `2`, `3`
  - `{tên}`: tên giai đoạn
  - `{nội dung}`: lời giải

Ba giai đoạn.

```latex
\smphase{1}{Mô hình hóa}{Thể tích là $V(x)=x(10-2x)^2$ với $0<x<5$.}
\smphase{2}{Giải tích}{$V'(x)=(10-2x)(10-6x)$, có nghiệm $x=\frac53$ trong khoảng $(0;5)$.}
\smphase{3}{Đối chiếu}{Thể tích lớn nhất khoảng $74{,}1$ lít.}
```

- `\smcheck{nội dung}`: Hộp kiểm tra độ hợp lý.
  - `{nội dung}`: các dòng smplaus
- `\smplaus{đại lượng}{giá trị}{cách ước lượng}{kết quả}`: Một dòng trong smcheck.
  - `{đại lượng}`: tên đại lượng
  - `{giá trị}`: giá trị tính được
  - `{cách ước lượng}`: in trong ngoặc
  - `{kết quả}`: ok: hợp lý; no: vô lý; nhận `ok`, `no`

Một dòng hợp lý, một dòng vô lý.

```latex
\smcheck{%
  \smplaus{Chiều cao hộp}{$x\approx 1{,}67$ dm}{nằm trong khoảng $(0;5)$}{ok}
  \smplaus{Nếu đổi sai đơn vị}{$74\,100$ lít}{quá lớn so với tấm tôn}{no}}
```

### Barem

- `\smscore{điểm}`: Huy hiệu điểm ở cuối dòng.
  - `{điểm}`: số âm là điểm trừ
- `\smtotalscore{điểm}`: Tổng điểm. Ngay sau smrubric cùng số điểm thì không in lại.
  - `{điểm}`: tổng số điểm

Cộng, trừ và tổng.

```latex
Tính đúng đạo hàm. \smscore{0.50}\par
Lấy cả dấu bằng. \smscore{-0.25}\par
Cả câu. \smtotalscore{1.0}
```

- `\begin{smrubric}[tên]{tổng}`: Bảng barem, tự kiểm tổng các mốc.
  - `[tên]`: tên bảng; bỏ trống là tên có sẵn
  - `{tổng}`: tổng điểm
- `\smrubrichead{tên nhóm}`: Đầu nhóm.
  - `{tên nhóm}`: tên
- `\smrubricitem{điểm}{tiêu chí}`: Một mốc điểm.
  - `{điểm}`: số điểm
  - `{tiêu chí}`: tiêu chí
- `\smrubricdeduct{điểm}{lý do}`: Một mức trừ.
  - `{điểm}`: số điểm trừ, viết số dương
  - `{lý do}`: lý do

Hai mốc và một mức trừ.

```latex
\begin{smrubric}{1.0}
  \smrubrichead{Các mốc chấm điểm}
  \smrubricitem{0.50}{Tính đúng hai giá trị cực trị.}
  \smrubricitem{0.50}{Kết luận đúng khoảng của $m$.}
  \smrubricdeduct{0.25}{Lấy cả dấu bằng.}
\end{smrubric}
```

Đặt tên bảng.

```latex
\begin{smrubric}[Thang điểm câu 3]{0.5}
  \smrubricitem{0.50}{Vẽ đúng đồ thị.}
\end{smrubric}
```

### Mẹo và máy tính

- `\begin{smtip}[khóa]{tên}`: Hộp mẹo giải nhanh.
  - `[khóa]`: khóa time
  - `{tên}`: tên mẹo
  - `time=`: thời gian làm, in cạnh nhãn; chữ, bỏ trống là `trống`
- `\smformula{công thức}`: Công thức nổi bật trong dòng.
  - `{công thức}`: không cần dấu đô la
- `\smopt{chữ cái}{lý do}{kết quả}`: Thử một phương án.
  - `{chữ cái}`: A, B, C, D
  - `{lý do}`: kết quả thử
  - `{kết quả}`: ok: nhận; no: loại; nhận `ok`, `no`

Có thời gian và thử phương án.

```latex
\begin{smtip}[time=15 giây]{Hàm bậc ba có hai cực trị khi $b^2-3ac>0$}
  Hàm $y=ax^3+bx^2+cx+d$ có hai điểm cực trị khi và chỉ khi \smformula{b^2-3ac>0}. Thử ngược đáp án:\par\smallskip
  \smopt{A}{$m=3$: $y'=3(x-1)^2\ge 0$, không có cực trị}{no}\quad
  \smopt{C}{$m=0$: $y'=3x(x-2)$ có hai nghiệm}{ok}
\end{smtip}
```

- `\begin{smcasio}{tên}`: Quy trình bấm máy.
  - `{tên}`: tên quy trình
- `\smcstep{số}{nội dung}`: Một bước bấm.
  - `{số}`: số thứ tự
  - `{nội dung}`: nội dung
- `\smshift{chữ}`: Phím SHIFT rồi phím chức năng.
  - `{chữ}`: chữ của chức năng
- `\smalpha{chữ}`: Phím ALPHA rồi phím chữ.
  - `{chữ}`: chữ cái
- `\smthen`: Mũi tên nối hai thao tác.
- `\smscreen{nhập}{kết quả}`: Màn hình máy tính, viết sau các bước.
  - `{nhập}`: dòng nhập, ký tự thường
  - `{kết quả}`: dòng kết quả, ký tự thường

Hai bước và màn hình.

```latex
\begin{smcasio}{Kiểm tra dấu của $y'$ khi $m=4$}
  \smcstep{1}{Nhập \BookKey{3}\smalpha{X}\BookKey{x²}\BookKey{-}\BookKey{6}\smalpha{X}\BookKey{+}\BookKey{4}}
  \smcstep{2}{Bấm \BookKey{CALC}\smthen nhập $1$\smthen\BookKey{=}; tìm nghiệm thì bấm \smshift{SOLVE}.}
  \smscreen{3X^2-6X+4}{1}
\end{smcasio}
```

### Bẫy và mở rộng

- `\begin{smtrap}{tên}`: Hộp bẫy mất điểm.
  - `{tên}`: tên bẫy
- `\smwrong[điểm trừ]{chữ}`: Cách làm sai.
  - `[điểm trừ]`: bỏ trống thì không ghi
  - `{chữ}`: cách làm sai
- `\smright{chữ}`: Cách làm chuẩn.
  - `{chữ}`: cách làm đúng

Sai và đúng.

```latex
\begin{smtrap}{Lấy dấu bằng khi biện luận}
  \smwrong[0.25]{Kết luận $-1\le m\le 3$.}
  \smright{Khi $m=3$ đường thẳng tiếp xúc đồ thị, phương trình chỉ có hai nghiệm phân biệt.}
\end{smtrap}
```

- `\begin{smextend}{tên}`: Hộp mở rộng.
  - `{tên}`: tên phần mở rộng
- `\smgeneral[nhãn]{công thức}`: Công thức tổng quát.
  - `[nhãn]`: bỏ trống là nhãn có sẵn
  - `{công thức}`: không cần dấu đô la
- `\smsimilar{đề}{đáp số}`: Bài tự luyện.
  - `{đề}`: đề bài
  - `{đáp số}`: đáp số

Công thức và bài tương tự.

```latex
\begin{smextend}{Từ một bài toán đến công thức}
  Parabol $y=a(x-x_1)(x-x_2)$ và trục hoành giới hạn một hình phẳng có diện tích
  \smgeneral{S=\dfrac{|a|\,(x_2-x_1)^3}{6}}
  \smsimilar{Tính diện tích hình phẳng giới hạn bởi $y=x^2-2x$ và $y=x$.}{$S=\dfrac{9}{2}$}
\end{smextend}
```

### Đồ thị

- `\smhl{điểm}`: Chấm nổi bật, đặt trong TCFigure hoặc tikzpicture.
  - `{điểm}`: viết cả ngoặc tròn
- `\smnote[rộng]{đích}{chỗ đặt}{chữ}`: Chú thích có mũi tên.
  - `[rộng]`: bề rộng chữ; bỏ trống là 2.4cm
  - `{đích}`: điểm mũi tên chỉ vào
  - `{chỗ đặt}`: điểm đặt chữ
  - `{chữ}`: lời chú thích

Đồ thị bậc ba tô theo chiều biến thiên. Trục và đường cong do TeX-Compute vẽ: nạp thêm gói fastfunc với tùy chọn draw.

```latex
\begin{TCFigure}[figure-width=5.8cm, aspect=0.75, axes, ticks=false, axis-labels={$x$, $y$}]
  \CalcDrawFunction{expr=-x^3+3x^2-1, domain={[-0.9, 2.9]}, show=monotonicity}
  \node[below left, font=\scriptsize, inner sep=2pt] at (0,0) {$O$};
  \smhl{(0,-1)}\smhl{(2,3)}
  \smnote[1.75cm]{(2,3)}{(3.05,3.55)}{Điểm cực đại $(2;3)$}
\end{TCFigure}
```

### Phân tích đề

- `\begin{smexamreport}[khóa]`: Số câu theo mức độ; tự chia thời gian.
  - `[khóa]`: các khóa bên dưới
  - `nb=`: số câu nhận biết; số, bỏ trống là `0`
  - `th=`: số câu thông hiểu; số, bỏ trống là `0`
  - `vd=`: số câu vận dụng; số, bỏ trống là `0`
  - `vdc=`: số câu vận dụng cao; số, bỏ trống là `0`
  - `time=`: thời gian làm bài; số phút, bỏ trống là `90`
- `\smstrategy{điểm}{lời khuyên}`: Thẻ chiến lược, tối đa ba thẻ.
  - `{điểm}`: mục tiêu điểm
  - `{lời khuyên}`: nội dung

Đề 22 câu và ba thẻ chiến lược.

```latex
\begin{smexamreport}[nb=6, th=6, vd=6, vdc=4, time=60]
  \smstrategy{7.0+}{Làm chắc các câu nhận biết và thông hiểu trước.}
  \smstrategy{8.5+}{Dành phần lớn thời gian còn lại cho các câu vận dụng.}
  \smstrategy{9.5+}{Để $5$ phút cuối rà điều kiện xác định và dấu bằng.}
\end{smexamreport}
```
