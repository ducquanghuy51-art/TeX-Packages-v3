# school-13-secondary-math: Giáo khoa Toán Cambridge Secondary

Tệp này đủ để soạn tài liệu bằng kiểu sách `school-13-secondary-math`. Không cần đọc tệp nào khác trong kho.

**Người dùng:** đưa tệp này cho một AI kèm câu: *"Đọc tệp hướng dẫn này rồi soạn tài liệu LaTeX cho nội dung sau, chỉ trả về mã: …"*. Tự viết tay thì chép một mẫu bên dưới rồi thay chữ.

**AI:** chỉ dùng lệnh và khóa có trong tệp này, không tự đặt thêm, không tự vẽ khung, tự đánh số hay tự đổi màu. Trả về một tài liệu biên dịch được ngay. Việc kiểu sách không có thì nói thẳng là không có.

## 1. Khung tài liệu

```latex
\documentclass[style=school-13-secondary-math, mode=student]{tsbook}
\BookSetup{title={Tên sách}, author={Tên tác giả}, year=2026}
\begin{document}
% nội dung đặt ở đây
\end{document}
```

Biên dịch bằng `latexmk -lualatex tên-tệp.tex`, hoặc chạy `lualatex` ba lần; chạy ít hơn thì mục lục, số tham chiếu và khung trang trí chưa đúng chỗ. Tải https://ducquanghuy51-art.github.io/TeX-Packages-v3/tai-ve/school-13-secondary-math.zip, giải nén cạnh tài liệu; tệp nén có sẵn các gói tính toán. Không nạp gói nào khác bằng `\usepackage` để đổi phông, lề hay màu.

Tùy chọn viết trong ngoặc vuông của `\documentclass`:

- `mode`: bản cho học sinh, bản giáo viên, bản chỉ kèm đáp án; nhận `student`, `teacher`, `keyonly`, bỏ trống là `student`.
- `solutions`: lời giải của câu hỏi; auto: theo mode; nhận `auto`, `inline`, `end`, `hide`, bỏ trống là `auto`.
- `answers`: đáp án ngắn; auto: theo mode; nhận `auto`, `inline`, `end`, `hide`, bỏ trống là `auto`.
- `locale`: ngôn ngữ của các nhãn; nhận `vi`, `en`, bỏ trống là `vi`.
- `paper`: khổ giấy: auto (theo gói), a4, a5, b5, letter hoặc khổ riêng của gói; nhận `210x275`, `195x255`, bỏ trống là `210x275`.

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
\documentclass[style=school-13-secondary-math, mode=student]{tsbook}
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
\documentclass[style=school-13-secondary-math, mode=teacher]{tsbook}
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

Chỉ `school-13-secondary-math` có các lệnh dưới đây; đổi `style` thì phải bỏ chúng. Dùng xen với lệnh chung.

### Đơn vị, màu, kiểu trang

- `\mcshero[kiểu]{chữ}`: Sang trang và vẽ tiêu đề lớn đầu trang; không chiếm chỗ trong dòng chữ.
  - `[kiểu]`: outline: nền trắng; filled: nền đặc; nhận `outline`, `filled`, bỏ trống là `outline`
  - `{chữ}`: tiêu đề
- `\mcstheme{tên}`: Sang trang và đổi bộ màu. \BookChapter tự xoay vòng ch1 đến ch3.
  - `{tên}`: tên bộ màu; nhận `front`, `ch1`, `ch2`, `ch3`, `back`

Nền trắng, bộ màu ch1.

```latex
\mcstheme{ch1}
\mcshero[outline]{Ôn tập}
\vspace*{200\mcsu}
\begin{mcscallout}{activity}
  Màu của tiêu đề và của khung trang theo bộ màu đang dùng.
\end{mcscallout}
```

Nền đặc, bộ màu ch2.

```latex
\mcstheme{ch2}
\mcshero[filled]{Ôn tập}
\vspace*{200\mcsu}
Bộ màu \texttt{ch2}.
```

Bộ màu ch3.

```latex
\mcstheme{ch3}
\mcshero[filled]{Ôn tập}
\vspace*{200\mcsu}
Bộ màu \texttt{ch3}.
```

Bộ màu front, dùng cho đầu sách.

```latex
\mcstheme{front}
\mcshero[filled]{Lời nói đầu}
\vspace*{200\mcsu}
Bộ màu \texttt{front}.
```

Bộ màu back, dùng cho cuối sách.

```latex
\mcstheme{back}
\mcshero[filled]{Thuật ngữ}
\vspace*{200\mcsu}
Bộ màu \texttt{back}.
```

- `\mcsu`: Đơn vị đo của gói: 1/1104 bề rộng trang. Viết 40\mcsu ở chỗ cần độ dài.

Hai đoạn dài 200 và 400 đơn vị.

```latex
\noindent\rule{200\mcsu}{4\mcsu}\par
\noindent\rule{400\mcsu}{4\mcsu}
```

- `\mcssetmetric{khóa}{số}`: Đổi một số đo của gói, tính bằng mcsu.
  - `{khóa}`: tên số đo trong tệp src/def/mcs-metrics.def của gói
  - `{số}`: giá trị mới

Phím máy tính rộng hơn.

```latex
\BookKey{6} \BookKey{$\times$} \BookKey{7}\par\bigskip
\mcssetmetric{key/width}{60}\BookKey{6} \BookKey{$\times$} \BookKey{7}\mcssetmetric{key/width}{24}
```

### Hộp hoạt động

- `\begin{mcscallout}[bề rộng]{loại}`: Hộp có tab; không ngắt trang.
  - `[bề rộng]`: rộng bằng cột chữ hay hết khối chữ; nhận `column`, `full`, bỏ trống là `column`
  - `{loại}`: tech: công nghệ; invest: khảo sát; activity: hoạt động; nhận `tech`, `invest`, `activity`
- `\mcsboxhead{chữ}`: Tiêu đề nhỏ trong hộp.
  - `{chữ}`: tiêu đề
- `\mcsboxpart{nhãn}{chữ}`: Ý có nhãn trong hộp.
  - `{nhãn}`: a, b, c
  - `{chữ}`: nội dung; ngắt dòng bằng \\
- `\mcsurl{địa chỉ}`: Địa chỉ web, in màu.
  - `{địa chỉ}`: địa chỉ

Công nghệ.

```latex
\begin{mcscallout}{tech}
  Thử trình tạo mảng trên màn hình.\par
  \mcsurl{www.example.org/arrays}
\end{mcscallout}
```

Khảo sát, có tiêu đề nhỏ và các ý.

```latex
\begin{mcscallout}{invest}
  \mcsboxhead{Dùng quân đếm}
  \mcsboxpart{a}{Tạo mọi mảng có thể\\với mười hai quân đếm.}
  \mcsboxpart{b}{Những số nào chỉ cho đúng hai mảng?}
\end{mcscallout}
```

Hoạt động, rộng hết khối chữ.

```latex
\begin{mcscallout}[full]{activity}
  Xếp ghế trong lớp thành các mảng khác nhau.
\end{mcscallout}
```

- `\begin{mcsclipping}`: Mẩu báo, mép dưới như giấy xé.

Một dòng tin.

```latex
\begin{mcsclipping}
  Cả lớp đếm được 360 viên gạch trên sàn hội trường
\end{mcsclipping}
```

- `\begin{mcsdual}[khóa]`: Khung đôi, hai bên đánh số song song; đặt theo tọa độ trang nên cần một trang riêng.
  - `[khóa]`: các khóa bên dưới; số đo tính bằng mcsu
  - `part=`: mảnh của khung khi chia qua nhiều trang; mảnh sau giữ nguyên width và split của mảnh trước; nhận `only`, `first`, `middle`, `last`, bỏ trống là `only`
  - `top=`: khung cách mép trên trang; số, bỏ trống là `121`
  - `left=`: khung cách mép trái trang; số, bỏ trống là `theo lề trang`
  - `width=`: bề rộng khung; số, bỏ trống là `923`
  - `split=`: vạch chia cách mép trái khung; số, bỏ trống là `637`
  - `bottom=`: cố định đáy khung; 0 là tự co; số, bỏ trống là `0`
  - `tab=`: chữ trên tab; chữ, bỏ trống là `trống`
  - `tabwidth=`: bề rộng tab; số, bỏ trống là `193`
  - `tabup=`: tab nhô lên bao nhiêu; số, bỏ trống là `21`
  - `tabshift=`: độ lệch ngang của tab; số, bỏ trống là `-1`
  - `lefthead=`: tiêu đề bên trái; chữ, bỏ trống là `trống`
  - `righthead=`: tiêu đề bên phải; chữ, bỏ trống là `trống`
  - `head=`: dòng tiêu đề cách đỉnh khung; hàng đầu dời theo; số, bỏ trống là `78`
  - `next=`: vị trí nút chuyển trang; số, bỏ trống là `27`
  - `righttext=`: chữ bên phải cách số thứ tự; số, bỏ trống là `29`
  - `rightnum=`: số thứ tự bên phải cách vạch chia; số, bỏ trống là `26`
  - `norules=`: bỏ nét ngăn giữa các hàng; không cần giá trị, bỏ trống là `tắt`
- `\mcspair*[cao][dòng đầu]{trái}{phải}`: Một hàng của mcsdual.
  - `*`: không đánh số
  - `[cao]`: chiều cao hàng; bỏ trống là tự tính
  - `[dòng đầu]`: dòng chữ đầu cách đỉnh hàng
  - `{trái}`: nội dung bên trái
  - `{phải}`: nội dung bên phải

Khung đôi có tab và tiêu đề.

```latex
\clearpage
\begin{mcsdual}[tab=Tóm tắt, lefthead=Kiến thức cần nhớ, righthead=Kiểm tra nhanh]
  \mcspair{Mỗi hàng trong mảng có số phần tử bằng nhau.}{Hãy vẽ một mảng gồm $15$ dấu chấm.}
  \mcspair{Xoay mảng không làm thay đổi tổng số phần tử.}{Viết hai phép nhân tương ứng cho mảng đó.}
  \mcspair*{Hàng này không đánh số.}{Dùng cho phần nối tiếp.}
\end{mcsdual}
```

Đổi vị trí, tỉ lệ và bỏ nét ngăn.

```latex
\clearpage
\begin{mcsdual}[top=300, left=120, width=800, split=400, bottom=700, tab=Ôn tập, tabwidth=260, tabup=30,
  tabshift=20, lefthead=Nhớ, righthead=Làm, head=90, righttext=40, rightnum=40, norules]
  \mcspair{Mỗi hàng có số phần tử bằng nhau.}{Vẽ mảng gồm $15$ chấm.}
  \mcspair{Xoay mảng thì tổng không đổi.}{Viết hai phép nhân.}
\end{mcsdual}
```

Mảnh đầu, có tab mà không có tiêu đề, có nút chuyển trang.

```latex
\clearpage
\begin{mcsdual}[part=first, next=42, tab=Tóm tắt]
  \mcspair{Mỗi hàng có số phần tử bằng nhau.}{Vẽ mảng gồm $15$ chấm.}
\end{mcsdual}
```

Mảnh giữa.

```latex
\clearpage
\begin{mcsdual}[part=middle]
  \mcspair{Xoay mảng thì tổng không đổi.}{Viết hai phép nhân.}
\end{mcsdual}
```

Mảnh cuối.

```latex
\clearpage
\begin{mcsdual}[part=last]
  \mcspair{Số nguyên tố chỉ có mảng một hàng.}{Kể ba số như vậy.}
\end{mcsdual}
```

### Bảng, ký hiệu và hình toán

- `\begin{mcsdatatable}[kiểu chữ]{cột}{cao hàng}`: Bảng số liệu tô màu xen kẽ các cột.
  - `[kiểu chữ]`: bỏ trống là kiểu chữ của bảng
  - `{cột}`: viết theo tabularray
  - `{cao hàng}`: tính bằng mcsu

Hai cột.

```latex
\begin{mcsdatatable}{Q[c,wd=150\mcsu]Q[c,wd=150\mcsu]}{29}
  Số hàng & Tổng \\ 2 & 14 \\ 3 & 21
\end{mcsdatatable}
```

- `\begin{mcsgridtable}{cột}{cao hàng}`: Bảng lưới, hàng đầu và cột đầu in đậm.
  - `{cột}`: viết theo tabularray
  - `{cao hàng}`: tính bằng mcsu

Bảng nhân.

```latex
\begin{mcsgridtable}{Q[c,wd=70\mcsu]Q[c,wd=70\mcsu]Q[c,wd=70\mcsu]}{26}
  $\times$ & 2 & 3 \\ 2 & 4 & 6 \\ 3 & 6 & 9
\end{mcsgridtable}
```

- `\mcsneg`: Dấu âm viết cao, đứng trước số.
- `\mcsqbox*{số}`: Số câu đóng khung.
  - `*`: khung nền đặc
  - `{số}`: số câu

Bốn ký hiệu trong dòng.

```latex
$\mcsneg 2 + 9 = 7$, \quad $7 + \BookBlank{5} = 12$, \quad \BookKey{6} \BookKey{$\times$} \BookKey{7} \BookKey{$=$}, \quad
câu \mcsqbox{2} và câu \mcsqbox*{3}
```

- `\mcsdotleader`: Đường chấm hết bề rộng.

Hết cột chữ.

```latex
\noindent\hbox to \linewidth{\mcsdotleader}
```

- `\mcsnote[mũi tên]{chữ}`: Chú thích nền xanh có mũi tên chỉ lên trên.
  - `[mũi tên]`: vị trí mũi tên; bỏ trống là 20
  - `{chữ}`: ngắt dòng bằng \\

Hai dòng.

```latex
\vspace*{20\mcsu}
\noindent\hspace*{30\mcsu}\mcsnote{Mỗi bước nhảy dịch chuyển\\dọc theo trục số}
```

- `\mcscellgrid{cột}{hàng}{cạnh}{màu}`: Lưới ô vuông.
  - `{cột}`: số cột
  - `{hàng}`: số hàng
  - `{cạnh}`: cạnh ô, tính bằng mcsu
  - `{màu}`: màu nền

Bốn cột, ba hàng.

```latex
\noindent\mcscellgrid{4}{3}{34}{mcs-col-13}
```

- `\mcsnumberline{khoảng}{nhãn}{bước nhảy}`: Trục số. Không chiếm chỗ: tự chừa khoảng bằng \vspace.
  - `{khoảng}`: khoảng cách hai vạch, tính bằng mcsu
  - `{nhãn}`: nhãn các vạch, cách nhau bằng dấu phẩy
  - `{bước nhảy}`: các \mcsjump, để trống được
- `\mcsjump{từ}{đến}{cao}{nhãn}`: Bước nhảy trên trục số.
  - `{từ}`: vạch đi
  - `{đến}`: vạch đến
  - `{cao}`: tính bằng mcsu; số âm thì vẽ phía dưới
  - `{nhãn}`: chữ trên mũi tên

Cộng 5 rồi trừ 3.

```latex
\vspace*{70\mcsu}
\noindent\hspace*{20\mcsu}\mcsnumberline{38}{0,1,2,3,4,5,6,7,8,9,10}%
  {\mcsjump{2}{7}{34}{$+5$}\mcsjump{7}{4}{-52}{$\mcsneg 3$}}\par
\vspace{90\mcsu}
```

- `\mcsaxistable{tên cột}{tên hàng}{các ô}`: Bảng hai trục. Không chiếm chỗ.
  - `{tên cột}`: hai dòng, ngắt bằng \\
  - `{tên hàng}`: hai dòng, ngắt bằng \\
  - `{các ô}`: cột/hàng/trị, đếm từ 0, cách nhau bằng dấu phẩy

Bốn ô.

```latex
\vspace*{100\mcsu}
\noindent\hspace*{70\mcsu}\mcsaxistable{Số\\thứ hai}{Số\\thứ nhất}{0/0/1,1/0/4,0/1/2,1/1/5}\par
\vspace{150\mcsu}
```

- `\mcsdial{rx}{ry}{góc đầu}{góc giữa nhãn}{vạch nhỏ}{nhãn}{góc kim}{dài kim}`: Mặt đồng hồ đo. Không chiếm chỗ.
  - `{rx}`: bán kính ngang
  - `{ry}`: bán kính đứng
  - `{góc đầu}`: góc của nhãn đầu, đo từ bên trái
  - `{góc giữa nhãn}`: độ giữa hai nhãn
  - `{vạch nhỏ}`: số khoảng nhỏ giữa hai nhãn
  - `{nhãn}`: cách nhau bằng dấu phẩy
  - `{góc kim}`: đo từ bên trái
  - `{dài kim}`: độ dài kim

Kim chỉ 15.

```latex
\vspace*{120\mcsu}
\noindent\hspace*{210\mcsu}\mcsdial{96}{92}{5}{50}{10}{0,10,20,30}{80}{74}\par
\vspace{30\mcsu}
```

- `\mcsruler{khoảng}{vạch nhỏ}{nhãn}{vị trí kim}{đuôi x}{đuôi y}`: Thước có kim chỉ. Không chiếm chỗ.
  - `{khoảng}`: khoảng cách hai nhãn, tính bằng mcsu
  - `{vạch nhỏ}`: số khoảng nhỏ giữa hai nhãn
  - `{nhãn}`: cách nhau bằng dấu phẩy
  - `{vị trí kim}`: tính theo khoảng, từ nhãn đầu
  - `{đuôi x}`: đuôi kim cách nhãn đầu theo chiều ngang
  - `{đuôi y}`: số âm là đi xuống

Kim chỉ 5,13.

```latex
\vspace*{60\mcsu}
\noindent\hspace*{110\mcsu}\mcsruler{96}{10}{5.0,5.1,5.2}{1.3}{96}{-80}\par
\vspace{110\mcsu}
```

- `\mcsthermometer{rộng}{cao một độ}{vạch nhỏ}{nhãn}{mức}`: Nhiệt kế. Không chiếm chỗ.
  - `{rộng}`: bề rộng thân
  - `{cao một độ}`: tính bằng mcsu
  - `{vạch nhỏ}`: số khoảng nhỏ mỗi độ
  - `{nhãn}`: từ trên xuống
  - `{mức}`: số độ trên nhãn cuối

Mức 21,6 độ.

```latex
\vspace*{30\mcsu}
\noindent\hspace*{180\mcsu}\mcsthermometer{72}{74}{10}{23,22,21,20}{1.6}\par
\vspace{250\mcsu}
```

### Đặt theo tọa độ trang

- `\mcsbubble[kiểu chữ][dòng đầu]{x0}{y0}{x1}{y1}{đuôi x}{đuôi y}{chữ}`: Bóng thoại. Gốc tọa độ ở góc trên bên trái trang; không chiếm chỗ.
  - `[kiểu chữ]`: bỏ trống là chữ viết tay
  - `[dòng đầu]`: dòng đầu cách mép trên bóng
  - `{x0}`: mép trái
  - `{y0}`: mép trên
  - `{x1}`: mép phải
  - `{y1}`: mép dưới
  - `{đuôi x}`: hoành độ mũi nhọn
  - `{đuôi y}`: tung độ mũi nhọn
  - `{chữ}`: ngắt dòng bằng \\
- `\mcspinnedphoto{x}{y}{rộng}{cao}{góc}`: Khung ảnh ghim, hiện là hình giữ chỗ.
  - `{x}`: tâm khung
  - `{y}`: tâm khung
  - `{rộng}`: bề rộng
  - `{cao}`: chiều cao
  - `{góc}`: góc nghiêng

Bóng thoại và khung ảnh.

```latex
\mcsbubble{200}{460}{410}{512}{160}{545}{Hãy đếm số bước nhảy,\\đừng đếm số vạch!}
\mcspinnedphoto{640}{520}{300}{190}{7}
Hai hình dưới đây đặt theo tọa độ trang.
```

### Trang chỉ mục

- `\mcsindexpage[khóa]{cột 1}{cột 2}{cột 3}{cột 4}`: Trang chỉ mục bốn cột.
  - `[khóa]`: các khóa top, bottom
  - `{cột 1}`: các mục
  - `{cột 2}`: các mục
  - `{cột 3}`: các mục
  - `{cột 4}`: các mục
  - `top=`: dòng đầu cách mép trên trang; số (mcsu), bỏ trống là `111`
  - `bottom=`: khác 0 thì các cột giãn cho bằng đáy ở đó; số (mcsu), bỏ trống là `0`
- `\mcsentry[cấp]{chữ}`: Một mục.
  - `[cấp]`: 0, 1 hoặc 2; bỏ trống là 0
  - `{chữ}`: mục từ và số trang
- `\mcsseealso[cấp]{chữ}`: Dòng “xem thêm”.
  - `[cấp]`: bỏ trống là 1
  - `{chữ}`: mục cần xem
- `\mcsindexgap`: Khoảng ngăn hai nhóm chữ cái.
- `\mcsindexragged`: Cột này không giãn cho bằng đáy.

Chỉ mục có bốn cột.

```latex
\mcstheme{back}\pagestyle{mcs-index}
\mcshero[filled]{Chỉ mục}
\mcsindexpage[top=207, bottom=407]
  {\mcsentry{bảng số liệu, 4}\mcsentry[1]{bảng lưới, 4}\mcsentry[2]{tiêu đề đậm, 4}
   \mcsentry{bước nhảy, 4}}
  {\mcsentry{lưới ô, 4}\mcsindexgap\mcsentry{mảng, 4}\mcsentry{máy tính, 4}\mcsseealso{phép nhân}}
  {\mcsentry{nhiệt kế, 5}\mcsindexgap\mcsentry{phép nhân, 4}}
  {\mcsindexragged\mcsentry{thước đo, 5}\mcsindexgap\mcsentry{trục số, 4}}
```
