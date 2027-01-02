# school-11-ib-physics: Giáo khoa Vật lý IB Diploma

Tệp này đủ để soạn tài liệu bằng kiểu sách `school-11-ib-physics`. Không cần đọc tệp nào khác trong kho.

**Người dùng:** đưa tệp này cho một AI kèm câu: *"Đọc tệp hướng dẫn này rồi soạn tài liệu LaTeX cho nội dung sau, chỉ trả về mã: …"*. Tự viết tay thì chép một mẫu bên dưới rồi thay chữ.

**AI:** chỉ dùng lệnh và khóa có trong tệp này, không tự đặt thêm, không tự vẽ khung, tự đánh số hay tự đổi màu. Trả về một tài liệu biên dịch được ngay. Việc kiểu sách không có thì nói thẳng là không có.

## 1. Khung tài liệu

```latex
\documentclass[style=school-11-ib-physics, mode=student]{tsbook}
\BookSetup{title={Tên sách}, author={Tên tác giả}, year=2026}
\begin{document}
% nội dung đặt ở đây
\end{document}
```

Biên dịch bằng `latexmk -lualatex tên-tệp.tex`, hoặc chạy `lualatex` ba lần; chạy ít hơn thì mục lục, số tham chiếu và khung trang trí chưa đúng chỗ. Tải https://ducquanghuy51-art.github.io/TeX-Packages-v3/tai-ve/school-11-ib-physics.zip, giải nén cạnh tài liệu; tệp nén có sẵn các gói tính toán. Không nạp gói nào khác bằng `\usepackage` để đổi phông, lề hay màu.

Tùy chọn viết trong ngoặc vuông của `\documentclass`:

- `mode`: bản cho học sinh, bản giáo viên, bản chỉ kèm đáp án; nhận `student`, `teacher`, `keyonly`, bỏ trống là `student`.
- `solutions`: lời giải của câu hỏi; auto: theo mode; nhận `auto`, `inline`, `end`, `hide`, bỏ trống là `auto`.
- `answers`: đáp án ngắn; auto: theo mode; nhận `auto`, `inline`, `end`, `hide`, bỏ trống là `auto`.
- `locale`: ngôn ngữ của các nhãn; nhận `vi`, `en`, bỏ trống là `vi`.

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
\documentclass[style=school-11-ib-physics, mode=student]{tsbook}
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
\documentclass[style=school-11-ib-physics, mode=teacher]{tsbook}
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
- `\BookChapter[khóa]{tên}`: Mở một chương: đánh số, đưa vào mục lục và đầu trang. Khóa `short`, `number`, `label`. Kiểu sách này không dùng `image`.
  - `intro`: lời dẫn.
- `\BookSection[khóa]{tên}`: Một mục trong chương. Khóa `short`, `number`, `label`. Kiểu sách này không dùng `short`.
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

Chỉ `school-11-ib-physics` có các lệnh dưới đây; đổi `style` thì phải bỏ chúng. Dùng xen với lệnh chung.

### Trong cột chữ

- `\ibhthree{tên}`: Tiêu đề nhỏ bậc ba, dưới \BookSubsection.
  - `{tên}`: tên tiêu đề
- `\ibhfour{tên}`: Tiêu đề nhỏ bậc bốn.
  - `{tên}`: tên tiêu đề

Hai bậc tiêu đề.

```latex
\ibhthree{Bậc độ lớn}
Bậc độ lớn là lũy thừa của 10 gần nhất với giá trị.

\ibhfour{Ước lượng nhanh}
Làm tròn từng thừa số về một chữ số có nghĩa rồi mới nhân.
```

- `\begin{ibbullets}`: Danh sách có đầu dòng ô vuông theo màu chương.

Ba quy tắc.

```latex
\begin{ibbullets}
  \item \textbf{Chữ đứng:} ký hiệu đơn vị luôn in đứng.
  \item \textbf{Khoảng cách:} giữa số và đơn vị có một khoảng trắng.
  \item \textbf{Lũy thừa âm:} viết $\mathrm{m\,s^{-1}}$ thay cho nhiều dấu gạch chéo.
\end{ibbullets}
```

- `\ibeq[thụt]{công thức}`: Công thức riêng dòng, thụt theo đoạn.
  - `[thụt]`: độ dài; bỏ trống thì thụt như đầu đoạn
  - `{công thức}`: không cần dấu đô la
- `\ibvec{chữ}`: Ký hiệu vectơ, dùng trong công thức.
  - `{chữ}`: ví dụ F

Công thức có vectơ.

```latex
Đơn vị của lực suy ra từ định luật thứ hai của Newton:
\ibeq{\ibvec{F} = m\ibvec{a}}
Vì vậy một newton bằng $1~\mathrm{kg\,m\,s^{-2}}$.
```

Tự đặt khoảng thụt.

```latex
Vận tốc trung bình là
\ibeq[60pt]{v = \frac{s}{t}}
```

- `\ibboxeq[thụt]{công thức}`: Như ibeq, dùng trong lời giải và trong hộp.
  - `[thụt]`: độ dài; bỏ trống thì theo gói
  - `{công thức}`: không cần dấu đô la

Trong lời giải.

```latex
\begin{BookExample}[title={Vận tốc}]
  Một xe đi $2{,}00~\mathrm{m}$ trong $4{,}0~\mathrm{s}$. Tính vận tốc.
  \begin{BookSolution}
    Vận tốc trung bình của xe là
    \ibboxeq{v = \frac{s}{t} = \frac{2{,}00}{4{,}0} = 0{,}50~\mathrm{m\,s^{-1}}}
  \end{BookSolution}
\end{BookExample}
```

- `\begin{ibbandbox}[loại]`: Dải nền cho công thức hoặc định nghĩa quan trọng.
  - `[loại]`: eq: công thức; def: định nghĩa; nhận `eq`, `def`, bỏ trống là `eq`
- `\ibbandeq{công thức}`: Một công thức trong dải.
  - `{công thức}`: không cần dấu đô la

Công thức.

```latex
\begin{ibbandbox}
  \ibbandeq{y = \frac{ab}{c} \quad\Rightarrow\quad \frac{\Delta y}{y} = \frac{\Delta a}{a} + \frac{\Delta b}{b} + \frac{\Delta c}{c}}
\end{ibbandbox}
```

Định nghĩa.

```latex
\begin{ibbandbox}[def]
  \BookTerm{Sai số tương đối} là tỉ số giữa sai số tuyệt đối và giá trị đo được.
\end{ibbandbox}
```

### Hộp

- `\begin{ibnos}[nhãn][rộng]{chủ đề}`: Mục “Bản chất khoa học”: nhãn và thanh dọc ở lề.
  - `[nhãn]`: chữ thay cho nhãn có sẵn
  - `[rộng]`: bề rộng nhãn, tính bằng px
  - `{chủ đề}`: tiêu đề của mục

Nhãn có sẵn. Thanh dọc ở lề cần biên dịch hai lần mới đúng chỗ.

```latex
\begin{ibnos}{Đơn vị thay đổi theo hiểu biết}
  Mét từng được định nghĩa bằng một thanh kim loại, rồi bằng bước sóng ánh sáng, nay bằng tốc độ ánh
  sáng trong chân không. Từ năm 2019, mọi đơn vị cơ bản đều dựa trên các hằng số tự nhiên.
\end{ibnos}
```

- `\begin{ibtok}[loại]{chủ đề}`: Hộp “Liên hệ ToK”.
  - `[loại]`: ghi wide cho hộp rộng hết khối, chữ chia hai cột
  - `{chủ đề}`: tiêu đề
- `\ibtoklead{câu hỏi}`: Câu hỏi dẫn, chữ nghiêng, đứng đầu hộp.
  - `{câu hỏi}`: câu hỏi

Trong cột chữ.

```latex
\begin{ibtok}{Phép đo và sự thật}
  \ibtoklead{Có giá trị thật của một đại lượng hay không nếu không phép đo nào chạm tới được?}
  Người làm thí nghiệm chỉ nêu một khoảng giá trị và mức tin cậy.
\end{ibtok}
```

Hộp rộng.

```latex
\begin{ibtok}[wide]{Phép đo và sự thật}
  \ibtoklead{Có giá trị thật của một đại lượng hay không nếu không phép đo nào chạm tới được?}
  Người làm thí nghiệm chỉ nêu một khoảng giá trị và mức tin cậy. Hãy bàn xem điều đó làm kiến thức
  khoa học yếu đi hay mạnh lên.
\end{ibtok}
```

- `\begin{ibpanel}{nhãn}{tiêu đề}`: Hộp chuyên đề rộng hết khối.
  - `{nhãn}`: chữ ở góc; ngắt hai dòng bằng \\
  - `{tiêu đề}`: tên chuyên đề
- `\begin{ibpanelq}`: Câu hỏi trong hộp, đánh số riêng từng hộp.
- `\begin{ibpanelparts}`: Các ý a, b của một câu trong hộp.

Chuyên đề có câu hỏi.

```latex
\begin{ibpanel}{Góc nhìn\\mở rộng}{Đo thời gian}
  Đồng hồ quả lắc dựa trên dao động đều đặn của con lắc. Đồng hồ nguyên tử dựa trên bức xạ của
  nguyên tử xesi.
  \begin{ibpanelq}
    \item Nêu một nguyên nhân làm đồng hồ quả lắc chạy sai.
    \item So sánh đồng hồ quả lắc với đồng hồ thạch anh:
      \begin{ibpanelparts}
        \item về độ chính xác
        \item về giá thành.
      \end{ibpanelparts}
  \end{ibpanelq}
\end{ibpanel}
```

### Bảng

- `\begin{ibtable}[khóa]{cột}{tiêu đề}`: Bảng dữ liệu. Mọi hàng kết thúc bằng \\, kể cả hàng cuối.
  - `[khóa]`: các khóa dense, width
  - `{cột}`: theo nội dung: q trái, k giữa, v phải; rộng cố định theo px: L{..}, C{..}, R{..}
  - `{tiêu đề}`: các ô của hàng đầu, ngăn bằng &
  - `dense=`: độ thưa của hàng; nhận `compact`, `relaxed`, `exam`, bỏ trống là `relaxed`
  - `width=`: bề rộng bảng; ghi một số thì là px của sách mẫu; nhận `natural`, `column`, `full`, `pair`, bỏ trống là `natural`

Mặc định.

```latex
\begin{ibtable}{qk}{Đại lượng & Đơn vị}
  Lực & N \\
  Năng lượng & J \\
\end{ibtable}
```

Hàng khít.

```latex
\begin{ibtable}[dense=compact]{qk}{Đại lượng & Đơn vị}
  Lực & N \\
  Năng lượng & J \\
\end{ibtable}
```

Kiểu đề thi.

```latex
\begin{ibtable}[dense=exam]{qk}{Đại lượng & Đơn vị}
  Lực & N \\
  Năng lượng & J \\
\end{ibtable}
```

Rộng bằng cột chữ, cột cố định.

```latex
\begin{ibtable}[width=column]{L{340}C{273}R{400}}{Đại lượng & Đơn vị & Theo đơn vị cơ bản}
  Lực & N & $\mathrm{kg\,m\,s^{-2}}$ \\
  Năng lượng & J & $\mathrm{kg\,m^{2}\,s^{-2}}$ \\
\end{ibtable}
```

Rộng bằng một bảng trong cặp.

```latex
\begin{ibtable}[width=pair]{qkv}{Vật & $m$/kg & $P$/N}
  Sách & 0,5 & 5 \\
  Cặp & 3 & 30 \\
\end{ibtable}
```

Rộng hết khối chữ. Bảng rộng hơn cột chữ nên đặt trong \ibtablefloat với mode=M2.

```latex
\ibtablefloat[mode=M2]{Khối lượng và trọng lượng}{%
\begin{ibtable}[width=full]{qkkkk}{$m$/kg & 1 & 2 & 3 & 4}
  $P$/N & 10 & 20 & 30 & 40 \\
\end{ibtable}}
```

- `\ibtablefloat[khóa]{chú thích}{bảng}`: Bảng có số và chú thích.
  - `[khóa]`: các khóa mode, before, after, shift
  - `{chú thích}`: lời chú thích
  - `{bảng}`: một ibtable
  - `mode=`: M1: trong cột chữ, chú thích ở lề; M2: rộng hết khối, chú thích ở dưới; M3: trong cột lề; nhận `M1`, `M2`, `M3`, bỏ trống là `M1`
  - `before=`: khoảng trên; số (px), bỏ trống là `26`
  - `after=`: khoảng dưới; số (px), bỏ trống là `43`
  - `shift=`: dời ngang; số (px), bỏ trống là `0`

Trong cột chữ.

```latex
\ibtablefloat{Một số đơn vị dẫn xuất}{%
\begin{ibtable}[width=column]{L{340}L{273}L{400}}{Đại lượng & Đơn vị & Theo đơn vị cơ bản}
  Lực & N & $\mathrm{kg\,m\,s^{-2}}$ \\
  Công suất & W & $\mathrm{kg\,m^{2}\,s^{-3}}$ \\
\end{ibtable}}
```

Rộng hết khối.

```latex
\ibtablefloat[mode=M2]{Khối lượng và trọng lượng}{%
\begin{ibtable}[width=full]{qkkkk}{$m$/kg & 1 & 2 & 3 & 4}
  $P$/N & 10 & 20 & 30 & 40 \\
\end{ibtable}}
```

Trong cột lề.

```latex
\ibtablefloat[mode=M3]{Bội của đơn vị}{%
\begin{ibtable}[dense=compact]{qk}{Tiền tố & Bội}
  kilô & $10^{3}$ \\
  mili & $10^{-3}$ \\
\end{ibtable}}
Bảng ở lề không chiếm chỗ trong cột chữ. Đoạn văn chạy bên cạnh nó như bình thường. Người đọc tra bảng
mà không phải ngắt mạch đọc. Bảng ở lề nên có ít cột và ít hàng.
```

Đổi khoảng cách, dời ngang.

```latex
Dòng trước bảng.
\ibtablefloat[before=60, after=80, shift=100]{Bảng dời sang phải}{%
\begin{ibtable}{qk}{Đại lượng & Đơn vị}
  Lực & N \\
\end{ibtable}}
Dòng sau bảng.
```

- `\ibtablepair[khóa]{chú thích 1}{bảng 1}{chú thích 2}{bảng 2}`: Hai bảng cạnh nhau.
  - `[khóa]`: các khóa span, offset, before, after, shift
  - `{chú thích 1}`: của bảng trái
  - `{bảng 1}`: bảng trái
  - `{chú thích 2}`: của bảng phải
  - `{bảng 2}`: bảng phải
  - `span=`: hết khối hay trong cột chữ; nhận `full`, `column`, bỏ trống là `full`
  - `offset=`: khoảng giữa hai mép trái; số (px), bỏ trống là `636, trong cột là 542`

Hết khối.

```latex
\ibtablepair{Xe thứ nhất}{%
\begin{ibtable}[dense=compact]{kkkk}{$t$/s & 0 & 1 & 2}
  $s$/m & 0 & 1 & 4 \\
\end{ibtable}}{Xe thứ hai}{%
\begin{ibtable}[dense=compact]{kkkk}{$t$/s & 0 & 1 & 2}
  $s$/m & 0 & 2 & 4 \\
\end{ibtable}}
```

Trong cột chữ, gần nhau hơn.

```latex
\ibtablepair[span=column, offset=420]{Xe thứ nhất}{%
\begin{ibtable}[dense=compact]{kkkk}{$t$/s & 0 & 1 & 2}
  $s$/m & 0 & 1 & 4 \\
\end{ibtable}}{Xe thứ hai}{%
\begin{ibtable}[dense=compact]{kkkk}{$t$/s & 0 & 1 & 2}
  $s$/m & 0 & 2 & 4 \\
\end{ibtable}}
```

### Hình và đồ thị

- `\ibfigurepair[khóa]{chú thích 1}{hình 1}{chú thích 2}{hình 2}`: Hai hình cạnh nhau, chú thích thẳng hàng.
  - `[khóa]`: các khóa của ibtablepair
  - `{chú thích 1}`: của hình trái
  - `{hình 1}`: hình trái
  - `{chú thích 2}`: của hình phải
  - `{hình 2}`: hình phải
  - `span=`: hết khối hay trong cột chữ; nhận `full`, `column`, bỏ trống là `full`
  - `offset=`: khoảng giữa hai mép trái; số (px), bỏ trống là `636, trong cột là 542`
- `\ibpart[màu]{chữ}{hình}`: Nhãn a, b ở góc trên trái của hình.
  - `[màu]`: màu chữ của nhãn; bỏ trống là đen
  - `{chữ}`: a, b
  - `{hình}`: nội dung hình

Sai số hệ thống và sai số ngẫu nhiên.

```latex
\ibfigurepair{Kết quả chụm nhưng lệch: sai số hệ thống}{%
  \ibpart{a}{\begin{tikzpicture}[x=1bp,y=1bp]
    \fill[ibC2!12] (0,0) rectangle (190,110);
    \foreach \r in {15,30,45} \draw[ibC2, line width=0.8pt] (95,55) circle (\r);
    \foreach \x/\y in {118/78,122/74,116/72,121/80} \fill[ibC4] (\x,\y) circle (2.4);
  \end{tikzpicture}}}%
  {Kết quả tản quanh tâm: sai số ngẫu nhiên}{%
  \ibpart[ibC4]{b}{\begin{tikzpicture}[x=1bp,y=1bp]
    \fill[ibC2!12] (0,0) rectangle (190,110);
    \foreach \r in {15,30,45} \draw[ibC2, line width=0.8pt] (95,55) circle (\r);
    \foreach \x/\y in {70/70,112/38,118/76,82/28} \fill[ibC4] (\x,\y) circle (2.4);
  \end{tikzpicture}}}
```

- `\begin{ibfigureside}[khóa]{chú thích}{hình}`: Hình đứng cạnh đoạn chữ; không ngắt trang.
  - `[khóa]`: các khóa mode, split, gap, drop, shift
  - `{chú thích}`: để trống thì hình không có số
  - `{hình}`: nội dung hình
  - `mode=`: M4: hình bên trái; M5: hình bên phải; M6: hình bên phải, dùng trong hộp; nhận `M4`, `M5`, `M6`, bỏ trống là `M5`
  - `split=`: với M4, chữ cách mép trái cột chữ bao nhiêu; số (px), bỏ trống là `238`
  - `gap=`: với M5 và M6, khe giữa chữ và hình; số (px), bỏ trống là `25`
  - `drop=`: hạ hình xuống; số (px), bỏ trống là `0`

Hình bên phải.

```latex
\begin{ibfigureside}{Đồ thị vận tốc của chuyển động nhanh dần đều}{%
  \begin{tikzpicture}[x=1bp,y=1bp]
    \fill[ibC2!12] (0,0) rectangle (165,105);
    \draw[-latex] (25,20) -- (155,20) node[below left] {$t$};
    \draw[-latex] (25,20) -- (25,98) node[below right] {$v$};
    \draw[ibC4, line width=1.2pt] (25,20) -- (135,80);
  \end{tikzpicture}}
  Khi gia tốc không đổi, đồ thị vận tốc theo thời gian là một đường thẳng. Độ dốc của đường thẳng là
  gia tốc.

  Phần diện tích giữa đường thẳng và trục thời gian là độ dời.
\end{ibfigureside}
```

Hình bên trái.

```latex
\begin{ibfigureside}[mode=M4, split=300]{Đồ thị vận tốc}{%
  \begin{tikzpicture}[x=1bp,y=1bp]
    \fill[ibC2!12] (0,0) rectangle (165,105);
    \draw[-latex] (25,20) -- (155,20) node[below left] {$t$};
    \draw[-latex] (25,20) -- (25,98) node[below right] {$v$};
    \draw[ibC4, line width=1.2pt] (25,20) -- (135,80);
  \end{tikzpicture}}
  Khi gia tốc không đổi, đồ thị vận tốc theo thời gian là một đường thẳng. Độ dốc của đường thẳng là
  gia tốc.

  Phần diện tích giữa đường thẳng và trục thời gian là độ dời.
\end{ibfigureside}
```

Trong hộp, đổi khe và hạ hình.

```latex
\begin{ibtok}[]{Đồ thị nói gì}
  \begin{ibfigureside}[mode=M6, gap=40, drop=20]{Đồ thị vận tốc}{%
    \begin{tikzpicture}[x=1bp,y=1bp]
      \fill[white] (0,0) rectangle (120,80);
      \draw[-latex] (15,12) -- (112,12); \draw[-latex] (15,12) -- (15,74);
      \draw[ibC4, line width=1.2pt] (15,12) -- (100,62);
    \end{tikzpicture}}
    Cùng một đồ thị, người này đọc độ dốc, người kia đọc diện tích. Hai cách đọc cho hai đại lượng khác nhau.
  \end{ibfigureside}
\end{ibtok}
```

- `\iberrorpoint{x}{y}{dx}{dy}`: Điểm đo có ô sai số, dùng trong axis của pgfplots.
  - `{x}`: hoành độ
  - `{y}`: tung độ
  - `{dx}`: sai số theo trục ngang
  - `{dy}`: sai số theo trục đứng

Đồ thị thực nghiệm.

```latex
\begin{BookFigure}[caption={Vận tốc của xe theo thời gian. Ô tô màu là vùng sai số.}]
  \begin{tikzpicture}
    \begin{axis}[ibplot, ibsize={620}{400}, xmin=0, xmax=5, ymin=0, ymax=10,
      xtick={0,1,2,3,4,5}, ytick={0,2,4,6,8,10}, minor tick num=1,
      xlabel={$t$/s}, ylabel={$v$/m\,s$^{-1}$}]
      \iberrorpoint{1}{2}{0.12}{0.4}
      \iberrorpoint{2}{4.1}{0.12}{0.4}
      \iberrorpoint{3}{5.8}{0.12}{0.4}
      \iberrorpoint{4}{8.1}{0.12}{0.4}
      \addplot[ibfit, domain=0:4.8] {2*x};
    \end{axis}
  \end{tikzpicture}
\end{BookFigure}
```

- `\iberrorcross{x}{y}{dx}{dy}`: Điểm đo đen trắng cho đồ thị đề thi.
  - `{x}`: hoành độ
  - `{y}`: tung độ
  - `{dx}`: sai số theo trục ngang
  - `{dy}`: sai số theo trục đứng

Đồ thị kiểu đề thi.

```latex
\begin{BookFigure}[caption={Trọng lượng theo khối lượng.}]
  \begin{tikzpicture}
    \begin{axis}[ibplot exam, xmin=0, xmax=5, ymin=0, ymax=50,
      xtick={0,1,2,3,4,5}, ytick={0,10,...,50}, xlabel={$m$/kg}, ylabel={$P$/N}]
      \addplot[domain=0:4.6] {10*x};
      \iberrorcross{1}{10}{0.15}{2}
      \iberrorcross{2}{20}{0.15}{2}
      \iberrorcross{4}{40}{0.15}{2}
    \end{axis}
  \end{tikzpicture}
\end{BookFigure}
```

### Đề thi

- `\ibexampaper{tên}`: Tên phần đề trong BookExam.
  - `{tên}`: tên phần
- `\ibcredit{nguồn}`: Ghi nguồn, canh phải, đặt sau câu hỏi.
  - `{nguồn}`: tên nguồn

Một phần đề có nguồn.

```latex
\begin{BookExam}[title={Câu hỏi kiểu đề thi}]
  \ibexampaper{Đề 1}
  \begin{BookQuestion}[type=mcq]
    Một xe tăng tốc đều từ trạng thái nghỉ với gia tốc $2~\mathrm{m\,s^{-2}}$. Độ dời sau 3~s là
    \BookChoice{3 m}
    \BookChoice{6 m}
    \BookChoice[correct]{9 m}
    \BookChoice{18 m}
  \end{BookQuestion}
  \ibcredit{Nhóm Biên soạn}
\end{BookExam}
```

### Mục lục

- `\ibtocgroup[khoảng]{tên}`: Tên nhóm chương trong mục lục; viết trước \BookChapter.
  - `[khoảng]`: khoảng trống phía trên
  - `{tên}`: tên nhóm
- `\ibtocoption{chữ}`: Thẻ “Lựa chọn A” ở lề mục lục, cho chương tự chọn.
  - `{chữ}`: A, B, C
- `\ibtocnote{chữ}`: Dòng ghi chú trong mục lục.
  - `{chữ}`: nội dung
- `\iburl{địa chỉ}`: Địa chỉ mạng.
  - `{địa chỉ}`: viết nguyên, không cần thoát ký tự

Mục lục có nhóm, thẻ và ghi chú.

```latex
\BookToc
\ibtocgroup{Phần tự chọn}
\ibtocoption{A}
\BookChapter[short={Chuyển động}]{Chuyển động thẳng}
\ibtocnote{Dữ liệu thí nghiệm: \iburl{www.example.org/vat-ly}.}
```

### Cuối sách

- `\ibbackmattertitle[khóa]{tên}`: Mở một phần cuối sách; tự ghi mục lục và đầu trang.
  - `[khóa]`: các khóa origin, toc, level, scale
  - `{tên}`: tên phần; ngắt dòng bằng \\ được
  - `origin=`: block: phần xếp cột bằng ibbackcolumns; text: phần không xếp cột; nhận `block`, `text`, bỏ trống là `block`
  - `toc=`: tên một dòng ghi trong mục lục, cần khi tên có \\; chữ, bỏ trống là `lấy từ tên`
  - `level=`: tên bậc học dưới tiêu đề; chữ, bỏ trống là `trống`
  - `scale=`: hệ số cỡ chữ của tiêu đề; số, bỏ trống là `1`
- `\begin{ibbackcolumns}[khóa]{số cột}`: Thân phần cuối sách, xếp cột.
  - `[khóa]`: các khóa top, first
  - `{số cột}`: 2 hoặc 3
  - `top=`: chỗ bắt đầu của trang sau; số (px), bỏ trống là `theo gói`
  - `first=`: khoảng từ tiêu đề tới dòng đầu; số (px), bỏ trống là `theo gói`
- `\ibglnote{chữ}`: Lời ghi đầu bảng thuật ngữ.
  - `{chữ}`: nội dung
- `\ibglletter{chữ}`: Chữ cái của bảng thuật ngữ.
  - `{chữ}`: một chữ cái
- `\ibgl{từ}{nghĩa}`: Một mục từ.
  - `{từ}`: thuật ngữ
  - `{nghĩa}`: lời giải nghĩa
- `\ibglsub{chữ}`: Dòng thêm của mục từ.
  - `{chữ}`: nội dung
- `\ibgllevel{chữ}`: Tên bậc học trong bảng thuật ngữ; viết ở đầu cột.
  - `{chữ}`: tên bậc
- `\begin{ibcredits}`: Đoạn ghi nguồn chạy liền.
- `\ibcreditentry{trang}{vị trí}{nguồn}`: Một nguồn.
  - `{trang}`: số trang
  - `{vị trí}`: trái, phải; để trống được
  - `{nguồn}`: người giữ quyền
- `\ibcreditalso{vị trí}{nguồn}`: Nguồn khác ở cùng trang.
  - `{vị trí}`: trái, phải
  - `{nguồn}`: người giữ quyền

Bảng thuật ngữ hai cột. Tăng top thì tăng first bằng chừng ấy, nếu không cột chữ của trang đầu lấn lên tiêu đề.

```latex
\ibbackmattertitle[scale=1.2, toc={Bảng thuật ngữ}]{Thuật ngữ}
\begin{ibbackcolumns}[top=220, first=110]{2}
  \ibglnote{Từ in đậm trong bài được giải nghĩa ở đây}
  \ibglletter{G}
  \ibgl{Gia tốc}{Độ biến thiên vận tốc trong một đơn vị thời gian.}
  \ibglsub{Đơn vị: $\mathrm{m\,s^{-2}}$.}
  \columnbreak
  \ibgllevel{Phần nâng cao}
  \ibglletter{S}
  \ibgl{Sai số hệ thống}{Sai số lệch về một phía, không giảm khi đo nhiều lần.}
\end{ibbackcolumns}
```

Có tên bậc học.

```latex
\ibbackmattertitle[level={Bậc cơ bản}]{Từ khóa}
\begin{ibbackcolumns}{2}
  \ibglnote{Từ in đậm trong bài được giải nghĩa ở đây}
  \ibglletter{L}
  \ibgl{Lực}{Tác dụng làm vật đổi vận tốc.}
\end{ibbackcolumns}
```

Nguồn tư liệu, không xếp cột.

```latex
\ibbackmattertitle[origin=text]{Nguồn tư liệu}
\begin{ibcredits}
  \ibcreditentry{4}{trái}{Nhóm Biên soạn}
  \ibcreditalso{phải}{Phòng thí nghiệm của trường}
  \ibcreditentry{8}{}{Dữ liệu đo của học sinh}
\end{ibcredits}
```

- `\ibindexstyle`: Cỡ chữ chỉ mục, viết đầu ibbackcolumns.
- `\ibixletter{chữ}`: Chữ cái của chỉ mục.
  - `{chữ}`: một chữ cái
- `\ibix{từ}{trang}`: Một mục của chỉ mục.
  - `{từ}`: mục từ
  - `{trang}`: số trang
- `\ibixsub{từ}{trang}`: Mục con.
  - `{từ}`: mục từ
  - `{trang}`: số trang
- `\ibixsee{từ}{từ khác}`: Mục “xem”.
  - `{từ}`: mục từ
  - `{từ khác}`: mục cần xem

Chỉ mục ba cột.

```latex
\ibbackmattertitle{Chỉ mục}
\begin{ibbackcolumns}{3}
  \ibindexstyle
  \ibixletter{Đ}
  \ibix{đơn vị}{4}
  \ibixsub{cơ bản}{4}
  \ibixsub{dẫn xuất}{4, 5}
  \columnbreak
  \ibixletter{G}
  \ibix{gia tốc}{6, 8}
  \columnbreak
  \ibixletter{S}
  \ibix{sai số}{5--6}
  \ibixsee{sai lệch}{sai số}
\end{ibbackcolumns}
```
