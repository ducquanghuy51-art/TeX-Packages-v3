# school-12-igcse-math: Giáo khoa Toán Cambridge IGCSE

Tệp này đủ để soạn tài liệu bằng kiểu sách `school-12-igcse-math`. Không cần đọc tệp nào khác trong kho.

**Người dùng:** đưa tệp này cho một AI kèm câu: *"Đọc tệp hướng dẫn này rồi soạn tài liệu LaTeX cho nội dung sau, chỉ trả về mã: …"*. Tự viết tay thì chép một mẫu bên dưới rồi thay chữ.

**AI:** chỉ dùng lệnh và khóa có trong tệp này, không tự đặt thêm, không tự vẽ khung, tự đánh số hay tự đổi màu. Trả về một tài liệu biên dịch được ngay. Việc kiểu sách không có thì nói thẳng là không có.

## 1. Khung tài liệu

```latex
\documentclass[style=school-12-igcse-math, mode=student]{tsbook}
\BookSetup{title={Tên sách}, author={Tên tác giả}, year=2026}
\begin{document}
% nội dung đặt ở đây
\end{document}
```

Biên dịch bằng `latexmk -lualatex tên-tệp.tex`, hoặc chạy `lualatex` ba lần; chạy ít hơn thì mục lục, số tham chiếu và khung trang trí chưa đúng chỗ. Tải https://ducquanghuy51-art.github.io/TeX-Packages-v3/tai-ve/school-12-igcse-math.zip, giải nén cạnh tài liệu; tệp nén có sẵn các gói tính toán. Không nạp gói nào khác bằng `\usepackage` để đổi phông, lề hay màu.

Tùy chọn viết trong ngoặc vuông của `\documentclass`:

- `mode`: bản cho học sinh, bản giáo viên, bản chỉ kèm đáp án; nhận `student`, `teacher`, `keyonly`, bỏ trống là `student`.
- `solutions`: lời giải của câu hỏi; auto: theo mode; nhận `auto`, `inline`, `end`, `hide`, bỏ trống là `auto`.
- `answers`: đáp án ngắn; auto: theo mode; nhận `auto`, `inline`, `end`, `hide`, bỏ trống là `auto`.
- `locale`: ngôn ngữ của các nhãn; nhận `vi`, `en`, bỏ trống là `vi`.
- `output`: đọc trên màn hình hay in; nhận `print`, `screen`, bỏ trống là `print`.
- `fonts`: phông tự do hay phông bản quyền; nhận `licensed`, `free`, bỏ trống là `licensed`.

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
\documentclass[style=school-12-igcse-math, mode=student]{tsbook}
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
\documentclass[style=school-12-igcse-math, mode=teacher]{tsbook}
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

Chỉ `school-12-igcse-math` có các lệnh dưới đây; đổi `style` thì phải bỏ chúng. Dùng xen với lệnh chung.

### Mở chương

- `\igcunit{số}{tên}`: Mở phần mới, viết trước \BookChapter; hiện ở mục lục và chân trang.
  - `{số}`: từ 1 đến 6
  - `{tên}`: tên phần
- `\igckeywords{các mục}`: Hộp từ khóa ở cột lề, viết ngay sau \BookChapter và trước BookObjectives.
  - `{các mục}`: mỗi mục mở đầu bằng \item; mục nâng cao dùng \igcextendeditem
- `\igcextendeditem`: Mục từ khóa nâng cao, dùng thay \item trong igckeywords.
- `\igcbr`: Ép xuống dòng trong một mục từ khóa.

Phần, chương và từ khóa.

```latex
\igcunit{1}{Số học}
\BookChapter[intro={Đếm, đo và so sánh đều bắt đầu từ các tập số.}]{Số và phép tính}
\igckeywords{\item số nguyên tố \item ước số \item ước chung\igcbr lớn nhất \igcextendeditem số vô tỉ}
\begin{BookObjectives}
  \item nhận ra số nguyên tố
  \item tìm ước chung lớn nhất
\end{BookObjectives}
```

### Trong cột chữ

- `\igcrunin{chữ}`: Chữ đậm đầu đoạn, tự thêm dấu hai chấm.
  - `{chữ}`: chữ đầu đoạn

Đầu đoạn.

```latex
\igcrunin{Gợi ý}Khi có nhiều phép nhân và chia liền nhau, tính lần lượt từ trái sang phải.
```

- `\igclivingmaths`: Tiêu đề nhỏ “Toán trong đời sống”.

Mở một đoạn.

```latex
\igclivingmaths
Bảng giờ tàu, biểu đồ nhiệt độ và hóa đơn điện đều có thể vẽ thành đồ thị.
```

- `\igcfastforward{chữ}`: Ghi chú lề báo phần sẽ gặp ở sau. Chiều ngược lại dùng BookRecall.
  - `{chữ}`: nội dung ghi chú

Ghi chú ở lề.

```latex
\igcfastforward{Lũy thừa với số mũ âm có ở chương sau.}
Lũy thừa với số mũ tự nhiên là tích của nhiều thừa số bằng nhau. Trong chương này ta chỉ dùng số mũ
tự nhiên.
```

- `\igcdefinitiontable{đầu 1}{đầu 2}{đầu 3}{các hàng}`: Bảng định nghĩa ba cột.
  - `{đầu 1}`: tên cột 1
  - `{đầu 2}`: tên cột 2
  - `{đầu 3}`: tên cột 3
  - `{các hàng}`: các \igcdefrow
- `\igcdefrow[cao]{ô 1}{ô 2}{ô 3}`: Một hàng của bảng.
  - `[cao]`: chiều cao hàng; bỏ trống thì tự tính
  - `{ô 1}`: cột 1
  - `{ô 2}`: cột 2
  - `{ô 3}`: cột 3

Ba loại số.

```latex
\igcdefinitiontable{Loại số}{Ý nghĩa}{Ví dụ}{%
  \igcdefrow{Số tự nhiên}{Số dùng để đếm, kể cả 0}{0, 1, 2, 3}
  \igcdefrow{Số nguyên}{Số tự nhiên và các số đối của chúng}{$-3$, 0, 5}
  \igcdefrow{Số nguyên tố}{Số lớn hơn 1 chỉ có hai ước}{2, 3, 5, 7}}
```

### Ví dụ, bài tập, cuối chương

- `\igcwecell[nhãn]{bài làm}{giải thích}`: Hai ô trắng cạnh nhau trong BookExample.
  - `[nhãn]`: ví dụ (a)
  - `{bài làm}`: ô trái
  - `{giải thích}`: ô phải

Ba bước có nhãn.

```latex
\begin{BookExample}[title={Rút gọn tỉ số}]
  Rút gọn tỉ số $24 : 36$.
  \igcwecell[(a)]{$24 = 2^3 \times 3$ và $36 = 2^2 \times 3^2$}{Phân tích mỗi số ra thừa số nguyên tố.}
  \igcwecell[(b)]{ƯCLN là $2^2 \times 3 = 12$}{Lấy các thừa số chung với số mũ nhỏ nhất.}
  \igcwecell[(c)]{$24 : 36 = 2 : 3$}{Chia cả hai số cho 12.}
\end{BookExample}
```

Không có nhãn.

```latex
\begin{BookExample}[title={Tính nhẩm}]
  Tính $25 \times 12$.
  \igcwecell{$25 \times 4 \times 3 = 300$}{Tách $12 = 4 \times 3$.}
\end{BookExample}
```

- `\igcnumberbox{các số}`: Khung số cho sẵn, đặt đầu BookExercise.
  - `{các số}`: cách nhau bằng dấu phẩy

Mười số.

```latex
\begin{BookExercise}
  \igcnumberbox{2,9,15,23,37,51,64,77,81,97}
  \begin{BookQuestion}
    Tìm các số nguyên tố trong khung.
  \end{BookQuestion}
\end{BookExercise}
```

- `\igcsummarycolumn[hạ xuống]{tên cột}{các ý}`: Một cột của BookSummary; dùng hai lần cho hai cột.
  - `[hạ xuống]`: khoảng hạ riêng cột này; bỏ trống là 0
  - `{tên cột}`: câu dẫn
  - `{các ý}`: mỗi ý mở đầu bằng \item

Hai cột.

```latex
\begin{BookSummary}
  \igcsummarycolumn{Bạn đã biết những điều sau chưa?}{%
    \item Số nguyên tố chỉ có hai ước.
    \item Phép tính trong ngoặc làm trước.}
  \igcsummarycolumn{Bạn làm được những việc sau chưa?}{%
    \item Tìm ước chung lớn nhất của hai số.
    \item Đặt số âm trên trục số.}
\end{BookSummary}
```

- `\igcexamsection{tên}`: Tên nhóm câu trong BookExam.
  - `{tên}`: tên nhóm
- `\igcexamsource{nguồn}`: Nguồn của câu hỏi, chữ nghiêng canh phải.
  - `{nguồn}`: tên đề, số câu

Hai nhóm câu, có nguồn.

```latex
\begin{BookExam}[title={Luyện tập cuối phần}, time={30 phút}]
  \igcexamsection{Câu hỏi theo dạng đề}
  \begin{BookQuestion}[marks=2]
    Tính $18 - 2 \times (3 + 4)$.
  \end{BookQuestion}
  \igcexamsection{Câu hỏi tổng hợp}
  \begin{BookQuestion}[marks=3]
    Một người đi 45 km trong 2 giờ 30 phút. Tính vận tốc trung bình.
    \igcexamsource{Nhóm Biên soạn, đề số 1, câu 3}
  \end{BookQuestion}
\end{BookExam}
```

### Hình

- `\igcsieve[khóa]{số khoanh}{số gạch}`: Bảng số từ 1 đến 100, có số khoanh và số gạch.
  - `[khóa]`: các khóa cellw, cellh, size
  - `{số khoanh}`: danh sách như của \foreach
  - `{số gạch}`: danh sách như của \foreach
  - `cellw=`: bề rộng ô; độ dài, bỏ trống là `theo gói`
  - `cellh=`: chiều cao ô; độ dài, bỏ trống là `theo gói`
  - `size=`: cỡ chữ số; độ dài, bỏ trống là `theo gói`

Sàng sau bước đầu.

```latex
\begin{BookFigure}[caption={Khoanh số 2 và gạch các bội của nó.}]
  \igcsieve{2}{4,6,...,100}
\end{BookFigure}
```

Ô rộng, thấp, chữ nhỏ.

```latex
\begin{BookFigure}[caption={Đổi cỡ ô và cỡ chữ.}]
  \igcsieve[cellw=22bp, cellh=13bp, size=7bp]{3}{6,9,...,99}
\end{BookFigure}
```

- `\igcnumberline{từ}{đến}{khoảng cách}`: Trục số, mỗi số nguyên một vạch.
  - `{từ}`: số đầu
  - `{đến}`: số cuối
  - `{khoảng cách}`: khoảng cách hai vạch

Từ -4 đến 6.

```latex
\begin{BookFigure}[caption={Trục số từ $-4$ đến 6.}]
  \igcnumberline{-4}{6}{28bp}
\end{BookFigure}
```

- `\igcbodmasline{các từ}`: Một dòng của khối chữ BODMAS.
  - `{các từ}`: các \igcbodmasword
- `\igcbodmasword[màu]{chữ đầu}{phần còn lại}`: Một từ có chữ đầu to và có màu.
  - `[màu]`: màu chữ đầu; nhận `igcBodmasB`, `igcBodmasO`, `igcBodmasDM`, `igcBodmasAS`, bỏ trống là `igcBodmasB`
  - `{chữ đầu}`: một chữ
  - `{phần còn lại}`: các chữ sau

Bốn dòng, bốn màu.

```latex
\begin{BookFigure}[caption={Từ khóa nhớ thứ tự phép tính.}]
  \igcbodmasline{\igcbodmasword{B}{rackets}}
  \igcbodmasline{\igcbodmasword[igcBodmasO]{O}{f}}
  \igcbodmasline{\igcbodmasword[igcBodmasDM]{D}{ivide} \igcbodmasword[igcBodmasDM]{M}{ultiply}}
  \igcbodmasline{\igcbodmasword[igcBodmasAS]{A}{dd} \igcbodmasword[igcBodmasAS]{S}{ubtract}}
\end{BookFigure}
```

- `\begin{igcgraph}[khóa]`: Đồ thị đường; tọa độ bên trong là đơn vị của dữ liệu.
  - `[khóa]`: các khóa w, h, xmax, ymin, ymax, xfine, yfine
  - `w=`: bề rộng; độ dài, bỏ trống là `cột chữ`
  - `h=`: chiều cao; độ dài, bỏ trống là `theo gói`
  - `xmax=`: số lớn nhất trên trục ngang; trục ngang bắt đầu từ 0; số, bỏ trống là `10`
  - `ymin=`: số nhỏ nhất trên trục đứng; số, bỏ trống là `0`
  - `ymax=`: số lớn nhất trên trục đứng; số, bỏ trống là `10`
  - `xfine=`: bước lưới theo trục ngang; số, bỏ trống là `1`
  - `yfine=`: bước lưới theo trục đứng; số, bỏ trống là `1`
- `\igcgridlines`: Lưới và hai trục.
- `\igcxtick{x}{nhãn}`: Nhãn trên trục ngang.
  - `{x}`: vị trí
  - `{nhãn}`: chữ
- `\igcytick{y}{nhãn}`: Nhãn trên trục đứng.
  - `{y}`: vị trí
  - `{nhãn}`: chữ
- `\igcpolyline{các điểm}`: Đường gấp khúc.
  - `{các điểm}`: x/y, cách nhau bằng dấu phẩy
- `\igcdots[màu]{các điểm}`: Các điểm.
  - `[màu]`: màu chấm; bỏ trống là màu của gói
  - `{các điểm}`: x/y, cách nhau bằng dấu phẩy

Đồ thị quãng đường.

```latex
\begin{BookFigure}[caption={Quãng đường của một người đi xe đạp trong sáu giờ.}]
  \begin{igcgraph}[w=270bp, h=150bp, xmax=6, ymin=0, ymax=50, xfine=0.2, yfine=2]
    \igcgridlines
    \foreach \x in {0,1,...,6}{\igcxtick{\x}{\x}}
    \foreach \y in {0,10,...,50}{\igcytick{\y}{\y}}
    \igcpolyline{0/0,2/30,3/30,5/45,6/45}
    \igcdots{0/0,2/30,3/30,5/45,6/45}
  \end{igcgraph}
\end{BookFigure}
```

### Cuối sách

- `\begin{igcacknowledgements}`: Trang lời cảm ơn.
- `\igcacklead{câu}`: Câu mở đầu in đậm.
  - `{câu}`: câu mở đầu
- `\igcacknote{đoạn}`: Đoạn thường.
  - `{đoạn}`: nội dung
- `\begin{igccredits}`: Danh sách nguồn viết liền, cách nhau bằng dấu chấm phẩy.
- `\igccredit{nhãn}{nguồn}`: Một nguồn trong danh sách.
  - `{nhãn}`: trang hoặc tên hình
  - `{nguồn}`: người giữ quyền

Lời cảm ơn và nguồn.

```latex
\begin{igcacknowledgements}
  \igcacklead{Nhóm Biên soạn cảm ơn các thầy cô đã đọc và góp ý cho bản thảo.}
  \igcacknote{Hình vẽ và số liệu trong sách do nhóm tự làm.}
  \begin{igccredits}
    \igccredit{Bìa}{Nhóm Biên soạn}\igccredit{tr. 2}{Lớp Toán ứng dụng}
  \end{igccredits}
\end{igcacknowledgements}
```

### Phông có bản quyền

- `\igcfontpath`: Thư mục phông của bạn, kết thúc bằng dấu gạch chéo. Chỉ cần khi dùng fonts=licensed.
- `\igcfontmapoverrides`: Chứa các dòng \igcfontmap khi tệp phông của bạn có tên khác.
- `\igcfontmap{tên gói cần}{tên tệp}`: Nối một tên phông mà gói cần với một tệp.
  - `{tên gói cần}`: ví dụ Formata-Regular
  - `{tên tệp}`: tên tệp phông của bạn

Khai trước \documentclass.

```latex
\newcommand\igcfontpath{fonts/}
\newcommand\igcfontmapoverrides{%
  \igcfontmap{Formata-Regular}{FormataRegular.otf}}
\documentclass[style=school-12-igcse-math, fonts=licensed]{tsbook}
```
