# university-08-physics: Giáo trình Vật lý đại học

Tệp này đủ để soạn tài liệu bằng kiểu sách `university-08-physics`. Không cần đọc tệp nào khác trong kho.

**Người dùng:** đưa tệp này cho một AI kèm câu: *"Đọc tệp hướng dẫn này rồi soạn tài liệu LaTeX cho nội dung sau, chỉ trả về mã: …"*. Tự viết tay thì chép một mẫu bên dưới rồi thay chữ.

**AI:** chỉ dùng lệnh và khóa có trong tệp này, không tự đặt thêm, không tự vẽ khung, tự đánh số hay tự đổi màu. Trả về một tài liệu biên dịch được ngay. Việc kiểu sách không có thì nói thẳng là không có.

## 1. Khung tài liệu

```latex
\documentclass[style=university-08-physics, mode=student]{tsbook}
\BookSetup{title={Tên sách}, author={Tên tác giả}, year=2026}
\begin{document}
% nội dung đặt ở đây
\end{document}
```

Biên dịch bằng `latexmk -lualatex tên-tệp.tex`, hoặc chạy `lualatex` ba lần; chạy ít hơn thì mục lục, số tham chiếu và khung trang trí chưa đúng chỗ. Tải https://ducquanghuy51-art.github.io/TeX-Packages-v3/tai-ve/university-08-physics.zip, giải nén cạnh tài liệu; tệp nén có sẵn các gói tính toán. Không nạp gói nào khác bằng `\usepackage` để đổi phông, lề hay màu.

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
\documentclass[style=university-08-physics, mode=student]{tsbook}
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
\documentclass[style=university-08-physics, mode=teacher]{tsbook}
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

Chỉ `university-08-physics` có các lệnh dưới đây; đổi `style` thì phải bỏ chúng. Dùng xen với lệnh chung.

### Lời giải và ký hiệu

- `\ptstep{nhãn}{nội dung}`: Một bước có nhãn đỏ in hoa, dùng trong khung phương pháp và lời giải.
  - `{nhãn}`: tên bước, tự đổi thành chữ in hoa
  - `{nội dung}`: việc làm ở bước đó

Trong lời giải.

```latex
\begin{BookExample}[title={Đổi đơn vị vận tốc}]
  Hãy viết $90\,\mathrm{km/h}$ theo mét trên giây.
  \begin{BookSolution}
    \ptstep{Nhận diện}{Cần đổi kilômét sang mét và giờ sang giây.}
    \ptstep{Thực hiện}{$90:3{,}6=25$, vậy tốc độ là $25\,\mathrm{m/s}$.}
  \end{BookSolution}
\end{BookExample}
```

Trong khung phương pháp.

```latex
\begin{BookConcept}[title={Cộng vectơ theo thành phần}]
  \ptstep{Thiết lập}{Chọn hệ trục $Oxy$ và chiếu từng vectơ lên hai trục.}
  \ptstep{Thực hiện}{Tính $R_x=\sum A_x$, $R_y=\sum A_y$ và $R=\sqrt{R_x^2+R_y^2}$.}
  \ptstep{Đánh giá}{Kiểm tra đơn vị, dấu và góc phần tư.}
\end{BookConcept}
```

- `\ptcancelunit{đơn vị}`: Gạch chéo một đơn vị đã giản ước; dùng được trong công thức.
  - `{đơn vị}`: viết chữ thường, tự đứng thẳng

Đổi km/h sang m/s.

```latex
\[ 90\,\dfrac{\ptcancelunit{km}}{\ptcancelunit{h}}
   \cdot\dfrac{1000\,\mathrm{m}}{1\,\ptcancelunit{km}}
   \cdot\dfrac{1\,\ptcancelunit{h}}{3600\,\mathrm{s}}=25\,\mathrm{m/s} \]
```

- `\ptsigfig{số}`: Tô hồng các chữ số có nghĩa.
  - `{số}`: phần cần tô

Phép chia giữ ba chữ số có nghĩa.

```latex
$\dfrac{\ptsigfig{4{,}24}}{\ptsigfig{1{,}35}}=\ptsigfig{3{,}14}$ và $0{,}0\ptsigfig{450}$ có ba chữ số có nghĩa.
```

### Bảng và cột lề

- `\begin{ptacademiczebratable}[tên][số]{cột 1}{cột 2}`: Bảng hai cột, hàng tô xen kẽ, ngắt trang được.
  - `[tên]`: tên bảng; bỏ trống thì bảng không tên, không số
  - `[số]`: số bạn tự đặt; bỏ trống thì tự đánh số
  - `{cột 1}`: tên cột trái, rộng 32%
  - `{cột 2}`: tên cột phải, rộng 68%
- `\ptzebrarow{ô 1}{ô 2}`: Một hàng của bảng.
  - `{ô 1}`: nội dung cột trái
  - `{ô 2}`: nội dung cột phải
- `\ptzebratablenote{chữ}`: Ghi chú dưới bảng.
  - `{chữ}`: nội dung ghi chú

Tự đánh số, có ghi chú. Đặt \label ngay sau bảng để gọi lại bằng \ref.

```latex
\begin{ptacademiczebratable}[Quy tắc chữ số có nghĩa]{Phép tính}{Chữ số có nghĩa của kết quả}
  \ptzebrarow{Nhân, chia}{Bằng thừa số có ít chữ số có nghĩa nhất: $4{,}24/1{,}35=3{,}14$.}
  \ptzebrarow{Cộng, trừ}{Theo số hạng có ít chữ số thập phân nhất: $27{,}153+138{,}2=165{,}4$.}
  \ptzebratablenote{đáp số thường ghi với ba chữ số có nghĩa.}
\end{ptacademiczebratable}
```

Tự đặt số.

```latex
\begin{ptacademiczebratable}[Đơn vị cơ bản trong cơ học][1.9]{Đại lượng}{Đơn vị}
  \ptzebrarow{Chiều dài}{mét (m)}
  \ptzebrarow{Khối lượng}{kilôgam (kg)}
  \ptzebrarow{Thời gian}{giây (s)}
\end{ptacademiczebratable}
```

Không tên, không số.

```latex
\begin{ptacademiczebratable}{Tiền tố}{Nghĩa}
  \ptzebrarow{kilô}{$10^3$}
  \ptzebrarow{mili}{$10^{-3}$}
\end{ptacademiczebratable}
```

- `\ptfrontierssidebar{chủ đề}{tên}{đơn vị}{ảnh}{nội dung}`: Khung giới thiệu một nhà nghiên cứu.
  - `{chủ đề}`: dòng chữ trên cùng
  - `{tên}`: tên người
  - `{đơn vị}`: nơi công tác
  - `{ảnh}`: tên tệp ảnh; ghi none thì để khối xám tỉ lệ 3:4
  - `{nội dung}`: lời giới thiệu

Chưa có ảnh.

```latex
\ptfrontierssidebar{Góc nghiên cứu}{Tên nhà nghiên cứu}{Đơn vị công tác}{none}{%
  Chỗ dành cho một bài giới thiệu ngắn về nghiên cứu hiện đại. Khối xám là vị trí ảnh chân dung.}
Đo một đại lượng là so sánh nó với một chuẩn đã được thống nhất. Hệ đơn vị quốc tế SI chọn một số
đơn vị cơ bản, trong đó cơ học dùng ba đơn vị: mét, kilôgam và giây.
```

### Tóm tắt và bài tập

- `\ptsummaryrow{lý thuyết}{công thức hoặc hình}`: Một hàng hai nửa trong phần tóm tắt: lý thuyết và công thức hoặc hình.
  - `{lý thuyết}`: nửa trái
  - `{công thức hoặc hình}`: nửa phải
- `\ptequation{công thức}{số}`: Công thức có số ở mép phải, dùng trong ptsummaryrow.
  - `{công thức}`: không cần dấu đô la
  - `{số}`: số của công thức

Hai hàng tóm tắt.

```latex
\begin{BookSummary}
  \ptsummaryrow{\textbf{Định luật II Newton:} gia tốc tỉ lệ thuận với hợp lực.}%
    {\ptequation{\vec F=m\vec a}{1.1}}
  \ptsummaryrow{\textbf{Cộng vectơ:} nối đuôi các vectơ; thứ tự cộng không ảnh hưởng đến kết quả.}%
    {\ptfigin{figures/fig_sum_1_parallelogram.tikz}\par\ptequation{\vec R=\vec A+\vec B}{1.2}}
\end{BookSummary}
```

- `\ptkeytermsblock{thuật ngữ}{nội dung bên phải}`: Hộp thuật ngữ hai cột, kèm phần trả lời ở bên phải; không ngắt trang.
  - `{thuật ngữ}`: các thuật ngữ, cách nhau bằng \par
  - `{nội dung bên phải}`: thường là \ptopeninganswer
- `\ptopeninganswer{tên}{nội dung}`: Câu trả lời có dấu hỏi đỏ, dùng ở phần bên phải của ptkeytermsblock.
  - `{tên}`: tên câu trả lời
  - `{nội dung}`: lời trả lời

Thuật ngữ và câu trả lời mở đầu.

```latex
\ptkeytermsblock{%
  chữ số có nghĩa\par đại lượng vectơ\par đại lượng vô hướng\par đơn vị cơ bản\par hệ SI\par vectơ tổng}{%
  \ptopeninganswer{Trả lời câu hỏi mở đầu chương}{Hai đoạn đường $3\,\mathrm{km}$ và $4\,\mathrm{km}$
    vuông góc, nên người đi cách điểm xuất phát $5\,\mathrm{km}$, không phải $7\,\mathrm{km}$.}}
```

- `\ptproblemsection{tên}`: Tên một nhóm bài trong bài tập.
  - `{tên}`: tên nhóm

Hai nhóm bài.

```latex
\begin{BookExercise}[title={Đo lường và vectơ}]
  \ptproblemsection{Mục 1.1. Đơn vị}
  \begin{BookQuestion}
    Đổi $72\,\mathrm{km/h}$ sang mét trên giây.
  \end{BookQuestion}
  \ptproblemsection{Mục 1.2. Vectơ}
  \begin{BookQuestion}
    Vectơ có $A_x=-6{,}0$ và $A_y=8{,}0$. Tìm độ lớn của vectơ.
  \end{BookQuestion}
\end{BookExercise}
```

### Hình vectơ

- `\ptfigin{tệp}`: Nhập một tệp hình TikZ, tự thu nhỏ nếu rộng hơn dòng.
  - `{tệp}`: đường dẫn tới tệp .tikz của bạn

Hai hình cạnh nhau. Hai tệp hình ở thư mục examples/figures của gói.

```latex
\begin{BookFigure}[caption={Hai cặp vectơ hợp với nhau góc $53^\circ$ và $120^\circ$.}]
  \ptfigin{figures/fig_1_35.tikz}\hspace{40pt}\ptfigin{figures/fig_1_37.tikz}
\end{BookFigure}
```
