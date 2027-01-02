# university-09-calculus: Giáo trình Giải tích

Tệp này đủ để soạn tài liệu bằng kiểu sách `university-09-calculus`. Không cần đọc tệp nào khác trong kho.

**Người dùng:** đưa tệp này cho một AI kèm câu: *"Đọc tệp hướng dẫn này rồi soạn tài liệu LaTeX cho nội dung sau, chỉ trả về mã: …"*. Tự viết tay thì chép một mẫu bên dưới rồi thay chữ.

**AI:** chỉ dùng lệnh và khóa có trong tệp này, không tự đặt thêm, không tự vẽ khung, tự đánh số hay tự đổi màu. Trả về một tài liệu biên dịch được ngay. Việc kiểu sách không có thì nói thẳng là không có.

## 1. Khung tài liệu

```latex
\documentclass[style=university-09-calculus, mode=student]{tsbook}
\BookSetup{title={Tên sách}, author={Tên tác giả}, year=2026}
\begin{document}
% nội dung đặt ở đây
\end{document}
```

Biên dịch bằng `latexmk -lualatex tên-tệp.tex`, hoặc chạy `lualatex` ba lần; chạy ít hơn thì mục lục, số tham chiếu và khung trang trí chưa đúng chỗ. Tải https://ducquanghuy51-art.github.io/TeX-Packages-v3/tai-ve/university-09-calculus.zip, giải nén cạnh tài liệu; tệp nén có sẵn các gói tính toán. Không nạp gói nào khác bằng `\usepackage` để đổi phông, lề hay màu.

Tùy chọn viết trong ngoặc vuông của `\documentclass`:

- `mode`: bản cho học sinh, bản giáo viên, bản chỉ kèm đáp án; nhận `student`, `teacher`, `keyonly`, bỏ trống là `student`.
- `solutions`: lời giải của câu hỏi; auto: theo mode; nhận `auto`, `inline`, `end`, `hide`, bỏ trống là `auto`.
- `answers`: đáp án ngắn; auto: theo mode; nhận `auto`, `inline`, `end`, `hide`, bỏ trống là `auto`.
- `locale`: ngôn ngữ của các nhãn; nhận `vi`, `en`, bỏ trống là `vi`.
- `output`: đọc trên màn hình hay in; nhận `print`, `screen`, bỏ trống là `print`.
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
\documentclass[style=university-09-calculus, mode=student]{tsbook}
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
\documentclass[style=university-09-calculus, mode=teacher]{tsbook}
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

Chỉ `university-09-calculus` có các lệnh dưới đây; đổi `style` thì phải bỏ chúng. Dùng xen với lệnh chung.

### Đầu sách và mở chương

- `\begin{calcetreviewers}`: Danh sách người đọc phản biện, ba cột.
- `\calcetreviewer{tên}[cơ quan]`: Một người trong danh sách.
  - `{tên}`: họ tên
  - `[cơ quan]`: viết sau tên, bỏ được

Ba người.

```latex
\begin{calcetreviewers}
  \calcetreviewer{Người đọc A}[Trường Đại học Minh họa]
  \calcetreviewer{Người đọc B}[Viện Toán học Thử nghiệm]
  \calcetreviewer{Người đọc C}
\end{calcetreviewers}
```

- `\begin{calcetwidepar}`: Đoạn rộng hết khối chữ, từ mép trái phần lề tới mép phải cột chữ.

Lời cảm ơn.

```latex
\begin{calcetwidepar}
  Chúng tôi cảm ơn mọi bạn đọc đã góp ý. Đoạn này rộng hết khối chữ, từ mép trái của phần lề tới mép
  phải của cột chữ.
\end{calcetwidepar}
```

- `\calcetchapternote{chữ}`: Lời ghi ở trang mở chương, viết trước \BookChapter.
  - `{chữ}`: một câu ngắn

Trang mở chương.

```latex
\calcetchapternote{Giới hạn là nền tảng của phép tính vi phân và tích phân.}
\BookChapter[intro={Chương này trình bày giới hạn của hàm số và tính liên tục.},
  image={chapter-limits.png}]{Giới hạn và liên tục}
```

### Trong cột chữ

- `\calcetrunin{tiêu đề}`: Tiêu đề nhỏ nằm ngay đầu đoạn.
  - `{tiêu đề}`: chữ in đậm đầu đoạn

Tiêu đề đầu đoạn.

```latex
\calcetrunin{Cách đọc phần lề.}Cột hẹp bên cạnh cột chữ dành cho ghi chú, hình nhỏ và lời nhắc về công
cụ tính. Lần đọc đầu có thể bỏ qua phần này.
```

- `\calcetann{biểu thức}{lời}`: Lời chú dưới một phần của công thức.
  - `{biểu thức}`: phần được chú
  - `{lời}`: chữ nhỏ phía dưới

Hai lời chú.

```latex
\[ \frac{1 - \cos x}{x} = \calcetann{\frac{\sin x}{x}}{tiến tới 1}
   \cdot \calcetann{\frac{\sin x}{1 + \cos x}}{tiến tới 0} \]
```

- `\calcetexampledisplayend`: Đặt sau công thức riêng dòng khi ví dụ kết thúc bằng công thức đó, để dấu kết nằm đúng chỗ.

Ví dụ kết thúc bằng công thức.

```latex
\begin{BookExample}
  Tính đạo hàm của $f(x) = x^2$ theo định nghĩa.
  \begin{BookSolution}
    \[ f'(x) = \lim_{h \to 0} \frac{(x + h)^2 - x^2}{h} = \lim_{h \to 0} (2x + h) = 2x. \]
    \calcetexampledisplayend
  \end{BookSolution}
\end{BookExample}
Đạo hàm tại một điểm là hệ số góc của tiếp tuyến tại điểm đó.
```

- `\begin{calcetbiography}`: Khung tiểu sử hai cột.
- `\calcetbiographyimage{tệp}`: Chân dung, viết trước khung.
  - `{tệp}`: tên tệp ảnh
- `\calcetbiographycredit{chữ}`: Nguồn ảnh, viết trước khung.
  - `{chữ}`: nguồn
- `\calcetbioname{tên}`: Tên nhân vật trong khung.
  - `{tên}`: họ tên
- `\calcetbioyears{năm}`: Năm sinh, năm mất trong khung.
  - `{năm}`: viết cả ngoặc

Tiểu sử có chân dung.

```latex
\calcetbiographyimage{portrait.png}
\calcetbiographycredit{Hình minh họa}
\begin{calcetbiography}
  \calcetbioname{Augustin-Louis Cauchy} \calcetbioyears{(1789--1857)} Nhà toán học Pháp, sinh ở Paris
  đúng năm cách mạng nổ ra. Giáo trình giải tích năm 1821 của ông lấy khái niệm giới hạn làm điểm xuất
  phát cho tính liên tục và sự hội tụ của chuỗi.

  Công trình của Cauchy trải từ giải tích phức, phương trình vi phân tới lý thuyết đàn hồi, quang học
  và lý thuyết hoán vị.
\end{calcetbiography}
```

### Bảng, đồ thị, ảnh lề

- `\begin{calcettable}[khóa]{cột}`: Bảng có khung, tự đánh số.
  - `[khóa]`: các khóa align, width, size, caption, first
  - `{cột}`: như của tabular
  - `align=`: chỗ đặt bảng; block là sát mép trái khối chữ; nhận `left`, `center`, `right`, `block`, bỏ trống là `right`
  - `width=`: bề rộng bảng, tự giãn cột; độ dài, bỏ trống là `tự tính`
  - `size=`: cỡ chữ; số, bỏ trống là `9`
  - `caption=`: có dòng số bảng hay không; nhận `true`, `false`, bỏ trống là `true`
  - `first=`: bề rộng cột đầu, chỉ có tác dụng với bảng trong khối bài; độ dài hoặc auto, bỏ trống là `auto`

Mặc định, sát bên phải.

```latex
\begin{calcettable}{|c|c|c|c|}
  \hline
  $x$ & $1$ & $0.1$ & $0.01$ \\ \hline
  $\sin x / x$ & $0.8415$ & $0.9983$ & $1.0000$ \\ \hline
\end{calcettable}
```

Đặt giữa, giãn bề rộng, chữ lớn.

```latex
\begin{calcettable}[align=center, width=280bp, size=11]{|c|c|c|c|}
  \hline
  $x$ & $1$ & $0.1$ & $0.01$ \\ \hline
  $\sin x / x$ & $0.8415$ & $0.9983$ & $1.0000$ \\ \hline
\end{calcettable}
```

Sát trái, không có dòng số bảng.

```latex
\begin{calcettable}[align=left, caption=false]{|c|c|c|c|}
  \hline
  $x$ & $1$ & $0.1$ & $0.01$ \\ \hline
  $\sin x / x$ & $0.8415$ & $0.9983$ & $1.0000$ \\ \hline
\end{calcettable}
```

Sát mép khối chữ.

```latex
\begin{calcettable}[align=block]{|c|c|c|c|}
  \hline
  $x$ & $1$ & $0.1$ & $0.01$ \\ \hline
  $\sin x / x$ & $0.8415$ & $0.9983$ & $1.0000$ \\ \hline
\end{calcettable}
```

Trong khối bài, đặt bề rộng cột đầu.

```latex
\begin{BookExercise}
  \begin{BookQuestion}
    Dùng bảng để dự đoán $\lim_{x \to 2} f(x)$.
    \begin{calcettable}[first=50bp]{|c|c|c|}
      \hline
      $x$ & $1.9$ & $2.1$ \\ \hline
      $f(x)$ & $3.9$ & $4.1$ \\ \hline
    \end{calcettable}
  \end{BookQuestion}
\end{BookExercise}
```

- `\begin{calcetopentable}[khóa]{cột}`: Bảng chỉ có nét ngang.
  - `[khóa]`: các khóa của calcettable
  - `{cột}`: như của tabular
  - `align=`: chỗ đặt bảng; block là sát mép trái khối chữ; nhận `left`, `center`, `right`, `block`, bỏ trống là `right`
  - `width=`: bề rộng bảng, tự giãn cột; độ dài, bỏ trống là `tự tính`
  - `size=`: cỡ chữ; số, bỏ trống là `9`
  - `caption=`: có dòng số bảng hay không; nhận `true`, `false`, bỏ trống là `true`
  - `first=`: bề rộng cột đầu, chỉ có tác dụng với bảng trong khối bài; độ dài hoặc auto, bỏ trống là `auto`
- `\calcetvdots`: Ba chấm dọc trong ô.

Dãy giá trị kéo dài.

```latex
\begin{calcetopentable}[align=center]{cc}
  \toprule
  $n$ & $1/n$ \\
  \midrule
  $1$ & $1$ \\
  $10$ & $0.1$ \\
  \calcetvdots & \calcetvdots \\
  \bottomrule
\end{calcetopentable}
```

- `\begin{calcetgraphpanel}[khóa]`: Nền lưới có hai trục, vẽ tiếp bằng TikZ. Đơn vị là bp.
  - `[khóa]`: các khóa width, height, step, ox, oy, frame
  - `width=`: bề rộng nền; số (bp), bỏ trống là `120`
  - `height=`: chiều cao nền; số (bp), bỏ trống là `90`
  - `step=`: cạnh ô lưới; số (bp), bỏ trống là `theo gói`
  - `ox=`: gốc tọa độ cách mép trái; số (bp), bỏ trống là `giữa nền`
  - `oy=`: gốc tọa độ cách mép dưới; số (bp), bỏ trống là `giữa nền`
  - `frame=`: có giá trị thì vẽ viền; chữ bất kỳ, bỏ trống là `trống`

Mặc định.

```latex
\begin{calcetgraphpanel}
  \draw[calcet curve] (12,20) .. controls (50,20) and (70,70) .. (108,70);
  \node[calcet dot] at (60,45) {};
\end{calcetgraphpanel}
```

Đổi cỡ, gốc tọa độ, có viền.

```latex
\begin{calcetgraphpanel}[width=180, height=108, step=12, ox=24, oy=24, frame=true]
  \fill[calcet area] (48,24) -- (48,48) -- (120,84) -- (120,24) -- cycle;
  \draw[calcet curve] (36,42) -- (156,102);
  \node[calcet open dot] at (120,84) {};
  \draw[calcet arrow] (150,54) -- (124,80);
  \node[calcet figtext, fill=white] at (152,48) {điểm bị thiếu};
\end{calcetgraphpanel}
```

- `\calcetsubfig{nhãn}{hình}`: Hình con có nhãn, đặt trong BookFigure.
  - `{nhãn}`: ví dụ (a)
  - `{hình}`: nội dung hình

Hai hình con.

```latex
\begin{BookFigure}[caption={Hai kiểu gián đoạn: (a) bỏ được, (b) bước nhảy.}]
  \calcetsubfig{(a)}{\begin{calcetgraphpanel}[width=120, height=84, step=6, ox=18, oy=18]
    \draw[calcet curve] (24,30) -- (108,72);
    \node[calcet open dot] at (66,51) {};
  \end{calcetgraphpanel}}\quad
  \calcetsubfig{(b)}{\begin{calcetgraphpanel}[width=120, height=84, step=6, ox=18, oy=18]
    \draw[calcet curve] (24,30) -- (66,36) (66,60) -- (108,66);
    \node[calcet open dot] at (66,36) {}; \node[calcet dot] at (66,60) {};
  \end{calcetgraphpanel}}
\end{BookFigure}
```

- `\calcetmarginphoto[lệch]{nguồn}{chú thích}`: Ảnh ở lề.
  - `[lệch]`: số bp dời xuống; bỏ trống là 0
  - `{nguồn}`: nguồn ảnh
  - `{chú thích}`: chữ dưới ảnh
- `\calcetmarginphotoimage{tệp}`: Tệp của ảnh lề kế tiếp; không khai thì in khung xám.
  - `{tệp}`: tên tệp ảnh

Có ảnh.

```latex
\calcetmarginphotoimage{margin-bridge.png}
\calcetmarginphoto{Hình vẽ minh họa}{Độ cao của mặt cầu thay đổi liên tục, không có bước nhảy.}
Hàm số liên tục tại $a$ nếu giới hạn tại $a$ bằng đúng giá trị tại $a$. Có hai kiểu gián đoạn thường
gặp: gián đoạn bỏ được và gián đoạn bước nhảy.
```

Chưa có ảnh, dời xuống.

```latex
\calcetmarginphoto[24]{Nguồn ảnh}{Khung xám giữ chỗ cho ảnh.}
Hàm số liên tục tại $a$ nếu giới hạn tại $a$ bằng đúng giá trị tại $a$.
```

- `\calcettechmastery[lệch]{chữ}`: Hộp lề về công cụ tính.
  - `[lệch]`: số bp dời xuống; bỏ trống là 0
  - `{chữ}`: việc cần làm

Vẽ bằng máy.

```latex
\calcettechmastery{Vẽ đồ thị $\frac{x^2-1}{x-1}$ bằng máy rồi phóng to quanh $x = 1$. Máy có cho thấy
  điểm bị thiếu không?}
Hàm số $\frac{x^2-1}{x-1}$ bằng $x+1$ với mọi $x$ khác $1$.
```

### Khối bài riêng

- `\begin{calcetquickcheck}[khóa]`: Kiểm tra nhanh cuối mục; câu đếm lại từ 1.
  - `[khóa]`: các khóa title, accent
  - `title=`: tên khối; chữ, bỏ trống là `nhãn có sẵn`
  - `accent=`: màu của khối; nhận `red`, `blue`, `teal`, `orange`, bỏ trống là `blue`
- `\begin{calcetquickcheckanswers}`: Dòng đáp án của khối kiểm tra nhanh; chỉ in ở bản giáo viên.
- `\calcetqcanswer{số}{đáp án}`: Một đáp án trong dòng đó.
  - `{số}`: số câu
  - `{đáp án}`: đáp án

Hai câu và dòng đáp án.

```latex
\begin{calcetquickcheck}
  \begin{BookQuestion} Hàm số $f$ liên tục tại $c$ nếu $\lim_{x \to c} f(x) =$ \BookBlank{$f(c)$}. \end{BookQuestion}
  \begin{BookQuestion} Hàm số $\frac{1}{x - 5}$ gián đoạn tại $x =$ \BookBlank{5}. \end{BookQuestion}
\end{calcetquickcheck}
\begin{calcetquickcheckanswers}
  \calcetqcanswer{1}{$f(c)$} \calcetqcanswer{2}{$5$}
\end{calcetquickcheckanswers}
```

Đổi tên, màu đỏ.

```latex
\begin{calcetquickcheck}[title={Thử sức}, accent=red]
  \begin{BookQuestion} Tính $\lim_{x \to 1} (x + 2)$. \end{BookQuestion}
  \begin{BookQuestion} Tính $\lim_{x \to 0} \cos x$. \end{BookQuestion}
\end{calcetquickcheck}
```

Màu xanh ngọc.

```latex
\begin{calcetquickcheck}[accent=teal]
  \begin{BookQuestion} Tính $\lim_{x \to 1} (x + 2)$. \end{BookQuestion}
  \begin{BookQuestion} Tính $\lim_{x \to 0} \cos x$. \end{BookQuestion}
\end{calcetquickcheck}
```

Màu cam.

```latex
\begin{calcetquickcheck}[accent=orange]
  \begin{BookQuestion} Tính $\lim_{x \to 1} (x + 2)$. \end{BookQuestion}
  \begin{BookQuestion} Tính $\lim_{x \to 0} \cos x$. \end{BookQuestion}
\end{calcetquickcheck}
```

- `\begin{calcetmakingconnections}[khóa]`: Trang bài liên hệ, có dải nền; luôn nằm trên trang riêng.
  - `[khóa]`: các khóa title, accent
  - `title=`: tên khối; chữ, bỏ trống là `nhãn có sẵn`
  - `accent=`: màu của khối; nhận `red`, `blue`, `teal`, `orange`, bỏ trống là `orange`

Trang liên hệ.

```latex
\begin{calcetmakingconnections}
  \begin{BookQuestion}
    Một thanh kim loại dài $1$ m có nhiệt độ hai đầu là $20$ và $80$ độ. Chứng minh có điểm trên thanh
    đúng $50$ độ.
  \end{BookQuestion}
  \begin{BookQuestion}
    Dùng máy tính tìm nghiệm của $x^3 + x - 1 = 0$ chính xác tới bốn chữ số.
  \end{BookQuestion}
\end{calcetmakingconnections}
```

- `\begin{calcetfocusonconcepts}`: Khung câu hỏi khái niệm, đặt trong BookExercise.
- `\calcetexwriting`: Nhãn “Viết” ở đầu câu tự luận.

Hai câu khái niệm.

```latex
\begin{BookExercise}
  \begin{BookQuestion} Tính $\lim_{x \to 2} (3x^2 - 5x + 4)$. \end{BookQuestion}
  \begin{calcetfocusonconcepts}
    \begin{BookQuestion}
      Cho ví dụ một hàm số có giới hạn tại $0$ nhưng không liên tục tại $0$.
    \end{BookQuestion}
    \begin{BookQuestion}
      \calcetexwriting Giải thích vì sao một bảng giá trị không chứng minh được giới hạn.
    \end{BookQuestion}
  \end{calcetfocusonconcepts}
\end{BookExercise}
```

- `\calcetexgroup[biểu tượng]{các câu}{đề chung}`: Dòng dẫn cho một nhóm câu trong BookExercise.
  - `[biểu tượng]`: graph hoặc cas
  - `{các câu}`: ví dụ 1--2
  - `{đề chung}`: lời dẫn cho cả nhóm

Hai nhóm câu.

```latex
\begin{BookExercise}
  \calcetexgroup{1--2}{Tính giới hạn.}
  \begin{BookQuestion} $\lim_{x \to 2} (3x^2 - 5x + 4)$ \end{BookQuestion}
  \begin{BookQuestion} $\lim_{x \to -1} \frac{x^2 - 1}{x + 1}$ \end{BookQuestion}
  \calcetexgroup[graph]{3--4}{Dùng công cụ vẽ đồ thị để dự đoán.}
  \begin{BookQuestion} $\lim_{x \to 0} \frac{\sin 3x}{x}$ \end{BookQuestion}
  \begin{BookQuestion} $\lim_{x \to 0} \frac{x}{|x|}$ \end{BookQuestion}
\end{BookExercise}
```

- `\calcettechicon{loại}`: Biểu tượng công cụ, đặt trong dòng chữ.
  - `{loại}`: graph: cần vẽ đồ thị; cas: cần đại số ký hiệu; nhận `graph`, `cas`

Hai biểu tượng.

```latex
Câu có dấu \calcettechicon{graph} cần công cụ vẽ đồ thị; câu có dấu \calcettechicon{cas} cần máy tính
có đại số ký hiệu.
```
