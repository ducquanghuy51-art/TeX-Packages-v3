# school-02-pearson-pure: Giáo khoa A Level kiểu Pearson Core Pure

Tệp này đủ để soạn tài liệu bằng kiểu sách `school-02-pearson-pure`. Không cần đọc tệp nào khác trong kho.

**Người dùng:** đưa tệp này cho một AI kèm câu: *"Đọc tệp hướng dẫn này rồi soạn tài liệu LaTeX cho nội dung sau, chỉ trả về mã: …"*. Tự viết tay thì chép một mẫu bên dưới rồi thay chữ.

**AI:** chỉ dùng lệnh và khóa có trong tệp này, không tự đặt thêm, không tự vẽ khung, tự đánh số hay tự đổi màu. Trả về một tài liệu biên dịch được ngay. Việc kiểu sách không có thì nói thẳng là không có.

## 1. Khung tài liệu

```latex
\documentclass[style=school-02-pearson-pure, mode=student]{tsbook}
\BookSetup{title={Tên sách}, author={Tên tác giả}, year=2026}
\begin{document}
% nội dung đặt ở đây
\end{document}
```

Biên dịch bằng `latexmk -lualatex tên-tệp.tex`, hoặc chạy `lualatex` ba lần; chạy ít hơn thì mục lục, số tham chiếu và khung trang trí chưa đúng chỗ. Tải https://ducquanghuy51-art.github.io/TeX-Packages-v3/tai-ve/school-02-pearson-pure.zip, giải nén cạnh tài liệu; tệp nén có sẵn các gói tính toán. Không nạp gói nào khác bằng `\usepackage` để đổi phông, lề hay màu.

Tùy chọn viết trong ngoặc vuông của `\documentclass`:

- `mode`: bản cho học sinh, bản giáo viên, bản chỉ kèm đáp án; nhận `student`, `teacher`, `keyonly`, bỏ trống là `student`.
- `solutions`: lời giải của câu hỏi; auto: theo mode; nhận `auto`, `inline`, `end`, `hide`, bỏ trống là `auto`.
- `answers`: đáp án ngắn; auto: theo mode; nhận `auto`, `inline`, `end`, `hide`, bỏ trống là `auto`.
- `locale`: ngôn ngữ của các nhãn; nhận `vi`, `en`, bỏ trống là `vi`.
- `paper`: khổ giấy: auto (theo gói), a4, a5, b5, letter hoặc khổ riêng của gói; nhận `auto`, `a4`, bỏ trống là `auto`.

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
\documentclass[style=school-02-pearson-pure, mode=student]{tsbook}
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
\documentclass[style=school-02-pearson-pure, mode=teacher]{tsbook}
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
- `\BookSubsection[khóa]{tên}`: Một tiểu mục trong mục. Khóa `short`, `number`, `label`.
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

Chỉ `school-02-pearson-pure` có các lệnh dưới đây; đổi `style` thì phải bỏ chúng. Dùng xen với lệnh chung.

### Trang mở chương và chỉ dẫn

- `\cpprior{nội dung}`: Thẻ kiểm tra kiến thức cũ ở trang mở chương; đặt trước \BookChapter, chỉ dùng cho chương đó.
  - `{nội dung}`: thường là danh sách câu hỏi

Thẻ kiến thức cũ ở đầu chương.

```latex
\cpprior{%
  \begin{enumerate}
    \item Rút gọn $\sqrt{50}$, $\sqrt{108}$, $\sqrt{180}$. \cpback{Căn thức, lớp 9}
    \item Xác định số nghiệm thực của $3x^2 + 8x + 10 = 0$. \cpback{Đại số 10, Chương 2}
  \end{enumerate}}
\BookChapter[intro={Kỹ sư điện biểu diễn dòng xoay chiều bằng một số phức.}]{Số phức}
\begin{BookObjectives}
  \item Dùng đơn vị ảo để viết số phức. \cplink{Mục 1.1}
\end{BookObjectives}
```

- `\cplink{nơi đến}`: Mũi tên phải sát lề ở cuối dòng: chỉ tới mục học.
  - `{nơi đến}`: tên mục

Cuối một dòng.

```latex
Giải phương trình bậc hai có biệt thức âm. \cplink{Mục 1.2}
```

- `\cpback{nơi học}`: Mũi tên trái trên dòng riêng sát lề: chỉ về kiến thức cũ.
  - `{nơi học}`: tên chương, tên sách

Sau một câu hỏi.

```latex
Rút gọn $\sqrt{50}$, $\sqrt{108}$, $\sqrt{180}$. \cpback{Căn thức, lớp 9}
```

### Khung nhắc

- `\begin{cplinks}[vị trí][rộng]`: Liên hệ với kiến thức khác.
  - `[vị trí]`: i (mặc định): đứng riêng sát lề phải; f: để chữ chạy vòng quanh
  - `[rộng]`: độ dài; bỏ trống là 0,42 dòng

Đứng riêng.

```latex
\begin{cplinks}
  Tổng hai nghiệm vẫn bằng $-\dfrac{b}{a}$ và tích vẫn bằng $\dfrac{c}{a}$.
\end{cplinks}
```

Đổi bề rộng.

```latex
\begin{cplinks}[i][0.7\linewidth]
  Tổng hai nghiệm vẫn bằng $-\dfrac{b}{a}$ và tích vẫn bằng $\dfrac{c}{a}$.
\end{cplinks}
```

- `\begin{cpnotation}[vị trí][rộng]`: Giải thích ký hiệu.
  - `[vị trí]`: i: đứng riêng sát lề phải; f: để chữ chạy vòng quanh, đặt ngay trước đoạn văn dài; nhận `i`, `f`, bỏ trống là `i`
  - `[rộng]`: độ dài; bỏ trống là 0,42 dòng

Chữ chạy vòng quanh. Không đặt khung f trong danh sách hay trong hộp.

```latex
\begin{cpnotation}[f]
  $\operatorname{Re}(z)$ là phần thực, $\operatorname{Im}(z)$ là phần ảo của $z$.
\end{cpnotation}
Trong số phức $z = 5 + 2\mathrm{i}$, phần thực là $5$ và phần ảo là $2$. Phần ảo là một số thực, không
kèm theo đơn vị ảo. Hai số phức bằng nhau khi phần thực bằng nhau và phần ảo bằng nhau; nhờ vậy một
phương trình số phức cho hai phương trình số thực. Khung nhắc dùng được khi đoạn văn bên cạnh đủ dài.
```

Đứng riêng.

```latex
\begin{cpnotation}
  $\bar z$ là số phức liên hợp của $z$.
\end{cpnotation}
```

- `\begin{cpproblemsolving}[vị trí][rộng]`: Cách nghĩ khi giải toán.
  - `[vị trí]`: i (mặc định) hoặc f, như cplinks
  - `[rộng]`: độ dài; bỏ trống là 0,42 dòng

Một gợi ý cách nghĩ.

```latex
\begin{cpproblemsolving}
  Biết một nghiệm của phương trình hệ số thực thì biết ngay nghiệm liên hợp của nó.
\end{cpproblemsolving}
```

- `\begin{cpcallout}[vị trí]{nhãn}[rộng]`: Khung nhắc có nhãn tự chọn.
  - `[vị trí]`: i (mặc định) hoặc f, như cplinks
  - `{nhãn}`: năm nhãn này cho kiểu khung có sẵn và in theo ngôn ngữ của sách; nhãn khác in nguyên trong viên nhãn; nhận `Links`, `Notation`, `Watch out`, `Hint`, `Problem-solving`
  - `[rộng]`: độ dài; bỏ trống là 0,42 dòng

Năm nhãn có sẵn.

```latex
\begin{cpcallout}{Links}Liên hệ với tổng và tích hai nghiệm.\end{cpcallout}
\begin{cpcallout}{Notation}$|z|$ là môđun của $z$.\end{cpcallout}
\begin{cpcallout}{Watch out}$\sqrt{a}\sqrt{b}=\sqrt{ab}$ sai khi $a$, $b$ cùng âm.\end{cpcallout}
\begin{cpcallout}{Hint}Bình phương hai vế.\end{cpcallout}
\begin{cpcallout}{Problem-solving}Thử vẽ hình trước.\end{cpcallout}
```

Nhãn tự đặt.

```latex
\begin{cpcallout}{Lịch sử}
  Ký hiệu $\mathrm{i}$ do Euler đưa ra.
\end{cpcallout}
```

- `\cpsidebyside[rộng trái]{chữ}{nhãn}{nội dung khung}`: Chữ bên trái, khung nhắc bên phải, thẳng mép trên.
  - `[rộng trái]`: bề rộng phần chữ
  - `{chữ}`: phần bên trái
  - `{nhãn}`: như cpcallout
  - `{nội dung khung}`: phần bên phải

Công thức kèm cảnh báo.

```latex
\cpsidebyside{%
  Phương trình $az^2 + bz + c = 0$ có biệt thức âm thì có hai nghiệm phức liên hợp:
  \[ z = \frac{-b \pm \mathrm{i}\sqrt{4ac - b^2}}{2a}. \]}%
  {Watch out}{Dấu trừ trong căn đã được đổi: $4ac - b^2 > 0$.}
```

Thu hẹp phần chữ.

```latex
\cpsidebyside[0.4\linewidth]{Số $z=3+4\mathrm{i}$ có môđun bằng $5$.}%
  {Hint}{Dùng $|z|=\sqrt{a^2+b^2}$.}
```

- `\begin{cpchallenge}[nhãn]`: Hộp thử thách màu tím.
  - `[nhãn]`: bỏ trống thì dùng nhãn có sẵn

Nhãn có sẵn.

```latex
\begin{cpchallenge}
  Tìm mọi số phức $z$ thỏa mãn $z^2 = 3 + 4\mathrm{i}$.
\end{cpchallenge}
```

Đổi nhãn.

```latex
\begin{cpchallenge}[Câu hỏi mở]
  Có số phức nào bằng chính nghịch đảo của nó không?
\end{cpchallenge}
```

### Lời giải có chú thích

- `\cpexstepcont{công thức}{chú thích}`: Một dòng tính như BookExplain nhưng sát dòng trước.
  - `{công thức}`: không cần dấu đô la
  - `{chú thích}`: để trống được
- `\cpextextstep{chữ}{chú thích}`: Một dòng chữ thường, có thể kèm chú thích.
  - `{chữ}`: nội dung dòng
  - `{chú thích}`: để trống được

Lời giải có chú thích từng dòng. Nét nối cần biên dịch hai lần mới đúng chỗ.

```latex
\begin{BookExample}[title={Căn của số âm}]
  Viết $\sqrt{-36} + \sqrt{-28}$ theo $\mathrm{i}$.
  \begin{BookSolution}
    \BookExplain{\sqrt{-36} = \sqrt{36 \times (-1)} = 6\mathrm{i}}{Dùng $\sqrt{-1} = \mathrm{i}$.}
    \BookExplain{\sqrt{-28} = \sqrt{28}\,\mathrm{i} = 2\sqrt{7}\,\mathrm{i}}{Tách $28 = 4 \times 7$.}
    \cpexstepcont{\sqrt{-36} + \sqrt{-28} = (6 + 2\sqrt{7})\mathrm{i}}{}
    \cpextextstep{Kết quả là số thuần ảo.}{Phần thực bằng $0$.}
  \end{BookSolution}
\end{BookExample}
```

- `\begin{cpexmethodblock}{tên}`: Một cách giải, có thanh tên.
  - `{tên}`: tên cách giải
- `\begin{cpexmethodpair}`: Môi trường xếp hai cách giải cạnh nhau.
- `\cpexmethodnext`: Dấu ngăn hai cách trong cpexmethodpair.

Hai cách giải cạnh nhau.

```latex
\begin{BookExample}[title={Hai cách giải}]
  Giải phương trình $z^2 + 9 = 0$.
  \begin{BookSolution}
    \begin{cpexmethodpair}
      \begin{cpexmethodblock}{Cách 1}
        \BookExplain{z^2 = -9}{}
        \cpexstepcont{z = \pm 3\mathrm{i}}{}
      \end{cpexmethodblock}
      \cpexmethodnext
      \begin{cpexmethodblock}{Cách 2}
        \BookExplain{(z - 3\mathrm{i})(z + 3\mathrm{i}) = 0}{}
        \cpexstepcont{z = \pm 3\mathrm{i}}{}
      \end{cpexmethodblock}
    \end{cpexmethodpair}
  \end{BookSolution}
\end{BookExample}
```

### Bài tập

- `\cptag{chữ}`: Huy hiệu ở lề, ngang số câu; đặt trước BookQuestion.
  - `{chữ}`: P: giải quyết vấn đề; E: dạng đề thi; E/P: cả hai; nhận `P`, `E`, `E/P`

Ba huy hiệu.

```latex
\begin{BookExercise}
  \cptag{P}
  \begin{BookQuestion}
    Tìm các số thực $a$, $b$ biết $(a + b\mathrm{i}) + 3 = 7 - 2\mathrm{i}$.
  \end{BookQuestion}
  \cptag{E}
  \begin{BookQuestion}[marks=3]
    Giải phương trình $z^2 - 4z + 13 = 0$.
  \end{BookQuestion}
  \cptag{E/P}
  \begin{BookQuestion}[marks=5]
    Phương trình $z^2 + pz + 13 = 0$ có một nghiệm là $2 + 3\mathrm{i}$. Tìm $p$.
  \end{BookQuestion}
\end{BookExercise}
```

- `\cpnocalc`: Biển không dùng máy tính.

Đầu bài tập.

```latex
\begin{BookExercise}
  \cpnocalc\par
  \begin{BookQuestion}
    Viết $\sqrt{-49}$ theo $\mathrm{i}$.
  \end{BookQuestion}
\end{BookExercise}
```

- `\cptasks[cột]{các ý}`: Các ý nhỏ a, b, c xếp nhiều cột.
  - `[cột]`: số cột; bỏ trống là 3
  - `{các ý}`: mỗi ý mở đầu bằng \task

Ba cột.

```latex
\begin{BookExercise}
  \begin{BookQuestion}
    Viết các số sau theo $\mathrm{i}$:
    \cptasks{\task $\sqrt{-9}$ \task $\sqrt{-49}$ \task $\sqrt{-121}$ \task $\sqrt{-5}$ \task $\sqrt{-12}$ \task $\sqrt{-200}$}
  \end{BookQuestion}
\end{BookExercise}
```

Hai cột.

```latex
\begin{BookExercise}
  \begin{BookQuestion}
    Giải các phương trình:
    \cptasks[2]{\task $z^2 + 2z + 5 = 0$ \task $z^2 - 2z + 10 = 0$ \task $z^2 + 4z + 29 = 0$ \task $z^2 + 10z + 26 = 0$}
  \end{BookQuestion}
\end{BookExercise}
```
