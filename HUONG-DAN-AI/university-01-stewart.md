# university-01-stewart: Giáo trình STEM kiểu Stewart, tiếng Việt

Tệp này đủ để soạn tài liệu bằng kiểu sách `university-01-stewart`. Không cần đọc tệp nào khác trong kho.

**Người dùng:** đưa tệp này cho một AI kèm câu: *"Đọc tệp hướng dẫn này rồi soạn tài liệu LaTeX cho nội dung sau, chỉ trả về mã: …"*. Tự viết tay thì chép một mẫu bên dưới rồi thay chữ.

**AI:** chỉ dùng lệnh và khóa có trong tệp này, không tự đặt thêm, không tự vẽ khung, tự đánh số hay tự đổi màu. Trả về một tài liệu biên dịch được ngay. Việc kiểu sách không có thì nói thẳng là không có.

## 1. Khung tài liệu

```latex
\documentclass[style=university-01-stewart, mode=student]{tsbook}
\BookSetup{title={Tên sách}, author={Tên tác giả}, year=2026}
\begin{document}
% nội dung đặt ở đây
\end{document}
```

Biên dịch bằng `latexmk -lualatex tên-tệp.tex`, hoặc chạy `lualatex` ba lần; chạy ít hơn thì mục lục, số tham chiếu và khung trang trí chưa đúng chỗ. Tải https://ducquanghuy51-art.github.io/TeX-Packages-v3/tai-ve/university-01-stewart.zip, giải nén cạnh tài liệu; tệp nén có sẵn các gói tính toán. Không nạp gói nào khác bằng `\usepackage` để đổi phông, lề hay màu.

Tùy chọn viết trong ngoặc vuông của `\documentclass`:

- `mode`: bản cho học sinh, bản giáo viên, bản chỉ kèm đáp án; nhận `student`, `teacher`, `keyonly`, bỏ trống là `student`.
- `solutions`: lời giải của câu hỏi; auto: theo mode; nhận `auto`, `inline`, `end`, `hide`, bỏ trống là `auto`.
- `answers`: đáp án ngắn; auto: theo mode; nhận `auto`, `inline`, `end`, `hide`, bỏ trống là `auto`.
- `locale`: ngôn ngữ của các nhãn; nhận `vi`, `en`, bỏ trống là `vi`.
- `theme`: bảng màu của gói; nhận `stewart`, `cambridge`, `oxford`, `monochrome`, bỏ trống là `stewart`.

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
\documentclass[style=university-01-stewart, mode=student]{tsbook}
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

Trong mẫu, `fastfunc` là gói tính toán: tự giải, in số và vẽ hình. Cần nó thì đưa thêm tệp `fastfunc.md` cho AI. Không dùng gói tính toán thì đặt hình TikZ hoặc `\includegraphics` vào `BookFigure`.

## 4. Mẫu một đề thi

```latex
\documentclass[style=university-01-stewart, mode=teacher]{tsbook}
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

Chỉ `university-01-stewart` có các lệnh dưới đây; đổi `style` thì phải bỏ chúng. Dùng xen với lệnh chung.

### Lý thuyết

- `\begin{stdiscovery}{tên}`: Hộp khám phá: đặt câu hỏi để người đọc tự thử trước khi vào định lý.
  - `{tên}`: tên hoạt động

Hộp khám phá. Hộp không ngắt trang: để nội dung ngắn hơn một trang.

```latex
\begin{stdiscovery}{Đỉnh của quỹ đạo}
  Một quả bóng có độ cao $h(t)=-5t^2+20t$ (mét).
  Hãy tính $h(1)$, $h(2)$, $h(3)$ và dự đoán lúc bóng lên cao nhất.
\end{stdiscovery}
```

- `\stformula[nhãn]{số}{công thức}`: Công thức đóng khung, có số ở mép phải.
  - `[nhãn]`: nhãn để gọi lại bằng \ref
  - `{số}`: số bạn tự đặt, hoặc auto để tự đánh số
  - `{công thức}`: viết như trong $...$, không cần dấu đô la

Tự đánh số và gọi lại.

```latex
\stformula[eq:tich]{auto}{(uv)' = u'v + uv'}
Theo công thức (\ref{eq:tich}), đạo hàm của $x\sin x$ bằng $\sin x+x\cos x$.
```

Tự đặt số.

```latex
\stformula{2.5}{\left(\frac{u}{v}\right)' = \frac{u'v-uv'}{v^2}}
```

- `\stbiobox{tên}{năm}{đóng góp}`: Hộp tiểu sử ở cột lề. Đặt ngay trong đoạn văn, không đặt trong hộp khác.
  - `{tên}`: tên nhân vật
  - `{năm}`: năm sinh, năm mất
  - `{đóng góp}`: một hai câu

Tiểu sử bên lề.

```latex
Tại điểm cao nhất, vận tốc của quả bóng bằng không. Nhận xét này dẫn tới một định lý
mang tên nhà toán học Pháp Pierre de Fermat.%
\stbiobox{Pierre de Fermat}{1607 -- 1665}{Tìm cực trị bằng cách
  xét tiếp tuyến nằm ngang, trước khi có phép tính vi phân.}
Định lý chỉ cho điều kiện cần: đạo hàm bằng không chưa chắc đã có cực trị.
```

### Lời giải có giải thích

- `\stsolstep{tên bước}`: Tên một bước trong lời giải; luôn đi cùng dòng sau, không nằm một mình ở cuối trang.
  - `{tên bước}`: chữ hiện ở đầu bước

Hai bước giải.

```latex
\begin{BookSolution}
  \stsolstep{Bước 1. Đạo hàm}
  $y'=3x^2-6x=3x(x-2)$.
  \stsolstep{Bước 2. Nghiệm}
  $y'=0$ khi $x=0$ hoặc $x=2$.
\end{BookSolution}
```

- `\stexplain[khóa]{công thức}{lý do}`: Một dòng biến đổi, kèm lý do ở cột phải.
  - `[khóa]`: các khóa layout, trial
  - `{công thức}`: dòng biến đổi, không cần dấu đô la
  - `{lý do}`: lời giải thích
  - `layout=`: cách xếp. auto: vừa thì xếp hai cột, dài thì xếp chồng; columns: luôn hai cột; stacked: luôn xếp chồng; nhận `auto`, `columns`, `stacked`, bỏ trống là `auto`
  - `trial=`: có dựng thử để đo hay không; false thì auto thành stacked; nhận `true`, `false`, bỏ trống là `true`

Tự chọn cách xếp.

```latex
\begin{BookSolution}
  \stexplain{y'=3x^2-6x=3x(x-2)}{Phân tích thành nhân tử để thấy ngay nghiệm và dấu.}
  \stexplain{y'=0\iff x=0 \text{ hoặc } x=2}{Đây là các điểm tới hạn.}
\end{BookSolution}
```

Ép xếp hai cột.

```latex
\begin{BookSolution}
  \stexplain[layout=columns]{x^2-4x+3=(x-1)(x-3)}{Tổng hai nghiệm bằng $4$, tích bằng $3$.}
\end{BookSolution}
```

Ép xếp chồng.

```latex
\begin{BookSolution}
  \stexplain[layout=stacked]{x^2-4x+3=(x-1)(x-3)}{Tổng hai nghiệm bằng $4$, tích bằng $3$.}
\end{BookSolution}
```

Tắt đo thử. Dùng khi lời giải thích có lệnh ghi ra tệp hoặc đổi giá trị toàn cục.

```latex
\begin{BookSolution}
  \stexplain[trial=false]{x^2-4x+3=(x-1)(x-3)}{Tổng hai nghiệm bằng $4$, tích bằng $3$.}
\end{BookSolution}
```

- `\sttwocolsol[tên cột phải][khóa]{bài làm}{phân tích}`: Hai cột trong lời giải: bài làm bên trái, phân tích bên phải.
  - `[tên cột phải]`: bỏ trống thì dùng nhãn có sẵn
  - `[khóa]`: các khóa layout, trial
  - `{bài làm}`: phần trình bày chính
  - `{phân tích}`: phần giải thích
  - `layout=`: cách xếp. auto: vừa thì xếp hai cột, dài thì xếp chồng; columns: luôn hai cột; stacked: luôn xếp chồng; nhận `auto`, `columns`, `stacked`, bỏ trống là `auto`
  - `trial=`: có dựng thử để đo hay không; false thì auto thành stacked; nhận `true`, `false`, bỏ trống là `true`

Bài làm và phân tích.

```latex
\begin{BookSolution}
  \sttwocolsol{%
    $y'=3x^2-6x$.

    $y'=0\iff x=0$ hoặc $x=2$.}
    {Đạo hàm bằng không cho các điểm có thể là cực trị.}
\end{BookSolution}
```

Đổi tên cột phải, ép hai cột.

```latex
\begin{BookSolution}
  \sttwocolsol[Cách đọc bảng][layout=columns]{\stbbtcubic{$0$}{$2$}{$1$}{$-3$}}
    {$y'$ đổi dấu từ $+$ sang $-$ tại $x=0$ nên đó là điểm cực đại.}
\end{BookSolution}
```

Ép xếp chồng.

```latex
\begin{BookSolution}
  \sttwocolsol[Vì sao][layout=stacked]{$y''=6x-6$, $y''(0)=-6<0$.}
    {Đạo hàm cấp hai âm thì đồ thị lõm xuống, $x=0$ là điểm cực đại.}
\end{BookSolution}
```

Tắt đo thử.

```latex
\begin{BookSolution}
  \sttwocolsol[Vì sao][trial=false]{$y''(2)=6>0$.}
    {Đạo hàm cấp hai dương thì $x=2$ là điểm cực tiểu.}
\end{BookSolution}
```

- `\stconclusion{kết luận}`: Dòng kết luận, không tách khỏi dòng trước.
  - `{kết luận}`: chữ

Kết luận của lời giải.

```latex
\begin{BookSolution}
  Ta có $y(0)=1$ và $y(2)=-3$.
  \stconclusion{hàm số đạt cực đại tại $x=0$ và cực tiểu tại $x=2$.}
\end{BookSolution}
```

- `\stresult{tính toán}{kết luận}`: Bước tính cuối và kết luận trong một khối không ngắt trang.
  - `{tính toán}`: bước tính cuối
  - `{kết luận}`: chữ

Tính rồi kết luận.

```latex
\begin{BookSolution}
  \stresult{Ta có $y(0)=1$ và $y(2)=-3$.}
    {hàm số đạt cực đại tại $x=0$ và cực tiểu tại $x=2$.}
\end{BookSolution}
```

- `\stpractice{đề}{đáp số}`: Bài luyện tương tự, đặt cuối một ví dụ. Đáp số in ở cả bản học sinh.
  - `{đề}`: bài tương tự
  - `{đáp số}`: in ở góc phải

Luyện tập ngay sau ví dụ.

```latex
\begin{BookExample}[title={Cực trị của hàm bậc ba}]
  Tìm các điểm cực trị của $y=x^3-3x^2+1$.
  \begin{BookSolution}
    $y'=3x(x-2)$ đổi dấu tại $x=0$ và $x=2$.
  \end{BookSolution}
  \stpractice{Tìm các điểm cực trị của hàm số $y=x^3-3x$.}{$x=-1$ và $x=1$}
\end{BookExample}
```

### Phương pháp

- `\begin{ststrategy}{tên}`: Phương pháp giải theo từng bước, có số và mũi tên nối.
  - `{tên}`: tên phương pháp hoặc dạng toán
- `\ststep{số}{tên bước}{nội dung}`: Một bước trong ststrategy.
  - `{số}`: số của bước
  - `{tên bước}`: chữ đậm
  - `{nội dung}`: việc cần làm

Phương pháp ba bước.

```latex
\begin{ststrategy}{Tìm giá trị lớn nhất trên một đoạn}
  Áp dụng cho hàm số liên tục trên đoạn $[a;b]$.
  \ststep{1}{Tìm điểm tới hạn}{Giải $f'(x)=0$ trên khoảng $(a;b)$.}
  \ststep{2}{Tính giá trị}{Tính $f$ tại các điểm tới hạn và tại hai đầu mút.}
  \ststep{3}{So sánh}{Số lớn nhất trong các giá trị đó là giá trị cần tìm.}
\end{ststrategy}
```

- `\begin{stpitfall}{tên}`: Sai lầm thường gặp: cột sai và cột đúng.
  - `{tên}`: tên sai lầm
- `\stcompare{sai}{đúng}`: Một cặp sai, đúng trong stpitfall; viết nhiều cặp được.
  - `{sai}`: cách hiểu sai
  - `{đúng}`: cách hiểu đúng
- `\stwhy{chữ}`: Lời giải thích ngắn trong stpitfall.
  - `{chữ}`: vì sao sai

Hai cặp sai, đúng và lời giải thích.

```latex
\begin{stpitfall}{Quên kiểm tra sự đổi dấu}
  \stcompare{$f'(x_0)=0$ nên $x_0$ là điểm cực trị.}
    {$f'(x_0)=0$ và $f'$ đổi dấu qua $x_0$ thì $x_0$ là điểm cực trị.}
  \stcompare{$f'(x_0)$ không tồn tại nên không có cực trị.}
    {$y=|x|$ không có đạo hàm tại $0$ nhưng đạt cực tiểu tại đó.}
  \stwhy{Hàm số $y=x^3$ có $y'(0)=0$ nhưng luôn đồng biến.}
\end{stpitfall}
```

- `\begin{sttip}{tên}`: Mẹo giải nhanh.
  - `{tên}`: tên mẹo
- `\sttipitem{điều kiện}{công thức}`: Một dòng điều kiện và công thức trong sttip.
  - `{điều kiện}`: chữ ở cột trái
  - `{công thức}`: không cần dấu đô la
- `\sttipcasio{phím}{ghi chú}`: Cách bấm máy trong sttip.
  - `{phím}`: dãy phím, mỗi phím viết bằng \BookKey
  - `{ghi chú}`: cần nhập gì, máy cho gì

Công thức nhanh và cách bấm máy.

```latex
\begin{sttip}{Cực trị của hàm bậc hai}
  \sttipitem{Hoành độ đỉnh}{x_0=-\dfrac{b}{2a}}
  \sttipitem{Tung độ đỉnh}{y_0=-\dfrac{\Delta}{4a}}
  \sttipcasio{\BookKey{MENU} \BookKey{9} \BookKey{2} \BookKey{2}}
    {Nhập $a$, $b$, $c$; máy cho nghiệm rồi tới tọa độ đỉnh.}
\end{sttip}
```

### Bài toán thực tế

- `\begin{stmodeling}[khóa]{tên}`: Bài mô hình hóa. Lĩnh vực quyết định màu và nhãn.
  - `[khóa]`: khóa linhvuc
  - `{tên}`: tên bài toán
  - `linhvuc=`: lĩnh vực của bài toán; nhận `Kinh tế`, `Vật lý`, `Sinh học`, `Kỹ thuật`, bỏ trống là `Kinh tế`
- `\stmodelphase{số}{tên}`: Một giai đoạn trong stmodeling.
  - `{số}`: số giai đoạn
  - `{tên}`: tên giai đoạn

Kinh tế (mặc định).

```latex
\begin{stmodeling}{Giá vé để doanh thu lớn nhất}
  \stmodelphase{1}{Thiết lập mô hình}
  Giá vé $x$ nghìn đồng thì có $1000-10x$ khách, doanh thu $R(x)=x(1000-10x)$.
  \stmodelphase{2}{Giải bài toán}
  $R'(x)=1000-20x=0\iff x=50$.
\end{stmodeling}
```

Vật lý.

```latex
\begin{stmodeling}[linhvuc=Vật lý]{Độ cao lớn nhất của quả bóng}
  \stmodelphase{1}{Thiết lập mô hình}
  Độ cao sau $t$ giây là $h(t)=-5t^2+20t$ (mét).
\end{stmodeling}
```

Sinh học.

```latex
\begin{stmodeling}[linhvuc=Sinh học]{Số vi khuẩn sau mỗi giờ}
  \stmodelphase{1}{Thiết lập mô hình}
  Số vi khuẩn gấp đôi sau mỗi giờ: $N(t)=500\cdot 2^t$.
\end{stmodeling}
```

Kỹ thuật, đủ ba giai đoạn.

```latex
\begin{stmodeling}[linhvuc=Kỹ thuật]{Làm hộp không nắp từ tấm tôn hình vuông}
  Từ tấm tôn hình vuông cạnh $12$ dm, cắt ở bốn góc bốn hình vuông cạnh $x$ dm
  rồi gập thành hộp không nắp. Tìm $x$ để thể tích hộp lớn nhất.
  \stmodelphase{1}{Thiết lập mô hình}
  Thể tích hộp là $V(x)=x(12-2x)^2$ với $0<x<6$.
  \stmodelphase{2}{Giải bài toán}
  $V'(x)=(12-2x)(12-6x)$ đổi dấu từ $+$ sang $-$ tại $x=2$.
  \stmodelphase{3}{Kết luận}
  \stconclusion{cắt các hình vuông cạnh $2$ dm thì thể tích lớn nhất, bằng $128$ dm$^3$.}
\end{stmodeling}
```

- `\begin{stproject}[nhãn]{tên}`: Dự án vận dụng; tự có một dòng trong mục lục.
  - `[nhãn]`: chữ ở trên tên, bỏ trống thì dùng nhãn có sẵn
  - `{tên}`: tên dự án
- `\stprojfig[cao]{mã TikZ}{chú thích}`: Hình của dự án: khung rộng bằng dòng, gốc tọa độ ở giữa khung.
  - `[cao]`: chiều cao khung; bỏ trống là 4.6cm
  - `{mã TikZ}`: lệnh vẽ
  - `{chú thích}`: chữ dưới hình
- `\begin{stprojq}`: Môi trường danh sách câu hỏi của dự án, mỗi câu là một \item.

Dự án có hình và câu hỏi.

```latex
\begin{stproject}{Thiết kế lon nước tiết kiệm vật liệu}
  Một lon hình trụ có thể tích $330$ ml. Bán kính đáy bao nhiêu thì tốn ít nhôm nhất?
  \stprojfig[3.4cm]{%
    \draw[stSlate,thick] (-0.8,-1.1) -- (-0.8,1.1) (0.8,-1.1) -- (0.8,1.1);
    \draw[stSlate,thick] (0,1.1) ellipse (0.8 and 0.22);
    \draw[stSlate,thick] (-0.8,-1.1) arc (180:360:0.8 and 0.22);
    \draw[stCrimson,thick] (0,1.1) -- (0.8,1.1) node[midway,above=3pt] {$r$};
    \draw[stBlue,thick,{Stealth}-{Stealth}] (1.2,-1.1) -- (1.2,1.1) node[midway,right] {$h$};}%
    {Lon hình trụ bán kính $r$, chiều cao $h$.}
  \begin{stprojq}
    \item Viết $h$ theo $r$, rồi viết diện tích toàn phần $S(r)$.
    \item Tìm $r$ để $S(r)$ nhỏ nhất.
  \end{stprojq}
\end{stproject}
```

Đổi nhãn.

```latex
\begin{stproject}[Hoạt động nhóm]{Đo chiều cao cột cờ}
  Mỗi nhóm dùng thước dây và giác kế, viết báo cáo một trang.
\end{stproject}
```

### Bảng biến thiên và đồ thị

- `\stbbt*[khóa]{mốc x}{dấu}{giá trị}`: Bảng biến thiên tổng quát: n mốc, n-1 dấu, n giá trị, ngăn nhau bằng dấu phẩy.
  - `*`: căn giữa cả bảng
  - `[khóa]`: các khóa colw, lw, xlabel, dlabel, flabel
  - `{mốc x}`: các mốc, mỗi mốc một $...$
  - `{dấu}`: + hoặc - giữa hai mốc
  - `{giá trị}`: giá trị của hàm số tại mỗi mốc
  - `colw=`: bề rộng một khoảng; số dương (cm), bỏ trống là `1.7`
  - `lw=`: bề rộng cột nhãn; số dương (cm), bỏ trống là `1.15`
  - `xlabel=`: nhãn hàng trên; chữ, bỏ trống là `$x$`
  - `dlabel=`: nhãn hàng dấu; chữ, bỏ trống là `$y'$`
  - `flabel=`: nhãn hàng giá trị; chữ, bỏ trống là `$y$`

Ba khoảng.

```latex
\stbbt{$-\infty$,$-2$,$1$,$+\infty$}{+,-,+}{$-\infty$,$21$,$-6$,$+\infty$}
```

Căn giữa, đổi nhãn và bề rộng.

```latex
\stbbt*[colw=2.4, lw=1.5, xlabel={$t$}, dlabel={$h'(t)$}, flabel={$h(t)$}]
  {$0$,$2$,$4$}{+,-}{$0$,$20$,$0$}
```

- `\stbbtquad*[khóa]{x0}{y0}`: Bảng biến thiên của hàm bậc hai: chỉ cần tọa độ đỉnh.
  - `*`: căn giữa cả bảng
  - `[khóa]`: khóa a và các khóa của stbbt
  - `{x0}`: hoành độ đỉnh
  - `{y0}`: tung độ đỉnh
  - `a=`: dấu của hệ số cao nhất; nhận `+`, `-`, bỏ trống là `+`
  - `colw=`: bề rộng một khoảng; số dương (cm), bỏ trống là `1.7`
  - `lw=`: bề rộng cột nhãn; số dương (cm), bỏ trống là `1.15`
  - `xlabel=`: nhãn hàng trên; chữ, bỏ trống là `$x$`
  - `dlabel=`: nhãn hàng dấu; chữ, bỏ trống là `$y'$`
  - `flabel=`: nhãn hàng giá trị; chữ, bỏ trống là `$y$`

Hệ số a dương.

```latex
\stbbtquad{$2$}{$-1$}
```

Hệ số a âm.

```latex
\stbbtquad[a=-]{$2$}{$20$}
```

- `\stbbtcubic*[khóa]{x1}{x2}{y1}{y2}`: Bảng biến thiên của hàm bậc ba có hai cực trị.
  - `*`: căn giữa cả bảng
  - `[khóa]`: khóa a và các khóa của stbbt
  - `{x1}`: điểm cực trị thứ nhất
  - `{x2}`: điểm cực trị thứ hai
  - `{y1}`: giá trị tại x1
  - `{y2}`: giá trị tại x2
  - `a=`: dấu của hệ số cao nhất; nhận `+`, `-`, bỏ trống là `+`
  - `colw=`: bề rộng một khoảng; số dương (cm), bỏ trống là `1.7`
  - `lw=`: bề rộng cột nhãn; số dương (cm), bỏ trống là `1.15`
  - `xlabel=`: nhãn hàng trên; chữ, bỏ trống là `$x$`
  - `dlabel=`: nhãn hàng dấu; chữ, bỏ trống là `$y'$`
  - `flabel=`: nhãn hàng giá trị; chữ, bỏ trống là `$y$`

Hệ số a dương.

```latex
\stbbtcubic{$0$}{$2$}{$1$}{$-3$}
```

Hệ số a âm.

```latex
\stbbtcubic[a=-]{$-1$}{$1$}{$-2$}{$2$}
```

- `\stbbtquartic*[khóa]{x1}{x2}{x3}{y1}{y2}{y3}`: Bảng biến thiên của hàm bậc bốn có ba cực trị.
  - `*`: căn giữa cả bảng
  - `[khóa]`: khóa a và các khóa của stbbt
  - `{x1}`: điểm cực trị thứ nhất
  - `{x2}`: điểm cực trị thứ hai
  - `{x3}`: điểm cực trị thứ ba
  - `{y1}`: giá trị tại x1
  - `{y2}`: giá trị tại x2
  - `{y3}`: giá trị tại x3
  - `a=`: dấu của hệ số cao nhất; nhận `+`, `-`, bỏ trống là `+`
  - `colw=`: bề rộng một khoảng; số dương (cm), bỏ trống là `1.7`
  - `lw=`: bề rộng cột nhãn; số dương (cm), bỏ trống là `1.15`
  - `xlabel=`: nhãn hàng trên; chữ, bỏ trống là `$x$`
  - `dlabel=`: nhãn hàng dấu; chữ, bỏ trống là `$y'$`
  - `flabel=`: nhãn hàng giá trị; chữ, bỏ trống là `$y$`

Hệ số a dương.

```latex
\stbbtquartic{$-1$}{$0$}{$1$}{$-3$}{$-2$}{$-3$}
```

Hệ số a âm.

```latex
\stbbtquartic[a=-]{$-1$}{$0$}{$1$}{$3$}{$2$}{$3$}
```

- `\begin{stgraph}[khóa]`: Hệ trục tọa độ có lưới và vạch chia; bên trong là lệnh vẽ TikZ.
  - `[khóa]`: các khóa xmin, xmax, ymin, ymax, unit, ticks
  - `xmin=`: đầu trái trục hoành; số, bỏ trống là `-3`
  - `xmax=`: đầu phải trục hoành; số, bỏ trống là `3`
  - `ymin=`: đầu dưới trục tung; số, bỏ trống là `-3`
  - `ymax=`: đầu trên trục tung; số, bỏ trống là `3`
  - `unit=`: độ dài một đơn vị; số dương (cm), bỏ trống là `0.6`
  - `ticks=`: có in số trên trục hay không; nhận `true`, `false`, bỏ trống là `true`

Đồ thị y = x² − 2.

```latex
\begin{stgraph}
  \draw[stBlue,very thick,domain=-2.2:2.2,samples=60,smooth,variable=\x]
    plot ({\x},{\x*\x-2});
  \fill[stCrimson] (0,-2) circle (2.4pt);
\end{stgraph}
```

Đổi phạm vi, đơn vị và ẩn số.

```latex
\begin{stgraph}[xmin=-1, xmax=5, ymin=-2, ymax=4, unit=0.8, ticks=false]
  \draw[stBlue,very thick,domain=-0.2:4.2,samples=60,smooth,variable=\x]
    plot ({\x},{\x*\x-4*\x+3});
  \fill[stCrimson] (2,-1) circle (2.4pt);
\end{stgraph}
```

- `\stimmini[khóa]{chữ}{hình}`: Chữ bên trái, hình bên phải; tự chừa chỗ theo bề rộng hình.
  - `[khóa]`: các khóa ratio, align, gap
  - `{chữ}`: đoạn văn
  - `{hình}`: tikzpicture, stgraph, bảng hoặc \includegraphics
  - `ratio=`: phần bề rộng dành cho hình; 0 là giữ cỡ thật; số từ 0 đến dưới 1, bỏ trống là `0`
  - `align=`: canh theo chiều cao: auto tự chọn, t trên, c giữa, b dưới; nhận `auto`, `t`, `c`, `b`, bỏ trống là `auto`
  - `gap=`: khoảng cách giữa chữ và hình; số từ 0 đến dưới 1, bỏ trống là `0.035`

Tự canh.

```latex
\stimmini{Đồ thị hàm số $y=x^2-2$ là parabol có đỉnh $(0;-2)$, bề lõm quay lên trên
  và nhận trục tung làm trục đối xứng.}
  {\begin{stgraph}[ymin=-3, ymax=3, unit=0.5]
    \draw[stBlue,very thick,domain=-2.2:2.2,smooth,variable=\x] plot ({\x},{\x*\x-2});
  \end{stgraph}}
```

Canh trên, đổi bề rộng và khoảng cách.

```latex
\stimmini[ratio=0.3, align=t, gap=0.08]{Chữ bắt đầu ngang mép trên của hình. Hình chiếm $30\%$ bề rộng dòng.}
  {\begin{stgraph}[ymin=-3, ymax=3, unit=0.5]
    \draw[stBlue,very thick,domain=-2.2:2.2,smooth,variable=\x] plot ({\x},{\x*\x-2});
  \end{stgraph}}
```

Canh giữa.

```latex
\stimmini[align=c]{Chữ nằm giữa chiều cao của hình.}
  {\begin{stgraph}[ymin=-3, ymax=3, unit=0.5]
    \draw[stBlue,very thick,domain=-2.2:2.2,smooth,variable=\x] plot ({\x},{\x*\x-2});
  \end{stgraph}}
```

Canh dưới.

```latex
\stimmini[align=b]{Dòng cuối của chữ ngang mép dưới của hình.}
  {\begin{stgraph}[ymin=-3, ymax=3, unit=0.5]
    \draw[stBlue,very thick,domain=-2.2:2.2,smooth,variable=\x] plot ({\x},{\x*\x-2});
  \end{stgraph}}
```

### Bài tập và tổng kết

- `\stexpart{nhãn}{tên}{lời dẫn}`: Thanh chia phần trong bài tập; số câu nối tiếp phần trước.
  - `{nhãn}`: chữ trong ô màu
  - `{tên}`: tên phần
  - `{lời dẫn}`: dòng hướng dẫn

Hai phần của bài tập.

```latex
\begin{BookExercise}
  \stexpart{Phần I}{Trắc nghiệm}{Mỗi câu chỉ chọn một phương án.}
  \begin{BookQuestion}[type=mcq]
    Hàm số $y=x^2-4x+3$ đạt cực tiểu tại
    \BookChoice{$x=1$}\BookChoice[correct]{$x=2$}\BookChoice{$x=3$}\BookChoice{$x=4$}
  \end{BookQuestion}
  \stexpart{Phần II}{Tự luận}{Trình bày đầy đủ các bước.}
  \begin{BookQuestion}
    Khảo sát hàm số $y=x^3-3x^2+1$.
  \end{BookQuestion}
\end{BookExercise}
```

- `\sticon[tỉ lệ]{tên}`: Biểu tượng loại bài, đặt trong dòng chữ.
  - `[tỉ lệ]`: số dương, bỏ trống là 0.55
  - `{tên}`: loại bài. graph: cần vẽ đồ thị; cas: cần máy tính; real: bài thực tế; nhận `graph`, `cas`, `real`

Ba biểu tượng và đổi cỡ.

```latex
\sticon{graph} Vẽ đồ thị hàm số $y=x^3-3x$.

\sticon{cas} Tính gần đúng nghiệm của $x^3+x=1$.

\sticon{real} Một hàng rào dài $40$ m quây mảnh đất hình chữ nhật.

Phóng to: \sticon[1]{graph} \sticon[1]{cas} \sticon[1]{real}
```

- `\sticonlegend`: Dòng chú giải ba biểu tượng, thường đặt đầu phần bài tập.

Chú giải.

```latex
\sticonlegend
```

- `\begin{stchapterreview}[lời dẫn]`: Trang tự kiểm tra cuối chương; luôn sang trang mới.
  - `[lời dẫn]`: bỏ trống thì dùng câu có sẵn
- `\stconcept{câu hỏi}{trả lời}`: Một khái niệm và câu trả lời.
  - `{câu hỏi}`: cột trái
  - `{trả lời}`: cột phải
- `\stcformula{tên}{công thức}`: Một công thức cần nhớ.
  - `{tên}`: cột trái
  - `{công thức}`: không cần dấu đô la
- `\stmindmap{tâm}{tên 1}{ý 1}{tên 2}{ý 2}{tên 3}{ý 3}{tên 4}{ý 4}`: Sơ đồ tư duy bốn nhánh, đặt cuối stchapterreview.
  - `{tâm}`: chữ ở giữa
  - `{tên 1}`: nhánh trên trái
  - `{ý 1}`: các \stmmitem
  - `{tên 2}`: nhánh trên phải
  - `{ý 2}`: các \stmmitem
  - `{tên 3}`: nhánh dưới trái
  - `{ý 3}`: các \stmmitem
  - `{tên 4}`: nhánh dưới phải
  - `{ý 4}`: các \stmmitem
- `\stmmitem{chữ}`: Một ý trong nhánh của sơ đồ.
  - `{chữ}`: nội dung ý

Khái niệm, công thức và sơ đồ.

```latex
\begin{stchapterreview}
  \stconcept{Điểm tới hạn là gì?}{Là điểm mà đạo hàm bằng không hoặc không xác định.}
  \stcformula{Đạo hàm của tích}{(uv)'=u'v+uv'}
  \stmindmap{Khảo sát hàm số}
    {Tập xác định}{\stmmitem{Mẫu khác không}\stmmitem{Biểu thức trong căn không âm}}
    {Đạo hàm}{\stmmitem{Điểm tới hạn}\stmmitem{Dấu của $y'$}}
    {Giới hạn}{\stmmitem{Tại vô cực}\stmmitem{Tiệm cận}}
    {Đồ thị}{\stmmitem{Giao với hai trục}\stmmitem{Tâm hoặc trục đối xứng}}
\end{stchapterreview}
```

Lời dẫn riêng.

```latex
\begin{stchapterreview}[Che cột phải, tự trả lời rồi mới mở ra so.]
  \stconcept{Khi nào $f'(x_0)=0$ mà $x_0$ không là cực trị?}{Khi $f'$ không đổi dấu qua $x_0$.}
\end{stchapterreview}
```
