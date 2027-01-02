<!-- Sinh tự động từ contract.toml bằng tools/check.py contract; không sửa tay. -->
# Hợp đồng lệnh `Book*` 2.0

Giá trị có dấu phẩy, dấu bằng hoặc `]` thì bọc trong `{ }`. Viết trơn `khóa` nghĩa là `khóa=true`.

## Tùy chọn chung

Đặt ở `\documentclass[...]{tsbook}`; loại "mọi lúc" đặt được cả bằng `\BookSetup{...}`.

| Khóa | Giá trị | Mặc định | Đặt khi | Ý nghĩa |
| :--- | :--- | :--- | :--- | :--- |
| `style` | chữ | `none` | nạp lớp | định danh gói style; none là bản dự phòng của lõi |
| `theme` | chữ | `default` | mọi lúc | bảng màu của gói |
| `mode` | `student`, `teacher`, `keyonly` | `student` | mọi lúc | bản cho học sinh, bản giáo viên, bản chỉ kèm đáp án |
| `solutions` | `auto`, `inline`, `end`, `hide` | `auto` | mọi lúc | lời giải của câu hỏi; auto: theo mode |
| `answers` | `auto`, `inline`, `end`, `hide` | `auto` | mọi lúc | đáp án ngắn; auto: theo mode |
| `output` | `screen`, `print` | `screen` | nạp lớp | đọc trên màn hình hay in |
| `locale` | `vi`, `en` | `vi` | mọi lúc | ngôn ngữ của các nhãn |
| `paper` | chữ | `auto` | nạp lớp | khổ giấy: auto (theo gói), a4, a5, b5, letter hoặc khổ riêng của gói |
| `fonts` | `free`, `licensed` | `free` | nạp lớp | phông tự do hay phông bản quyền |
| `draft` | `true`, `false` | `false` | nạp lớp | tắt trang trí nặng |
| `title` | chữ | trống | mọi lúc | tên sách |
| `subtitle` | chữ | trống | mọi lúc | tên phụ |
| `author` | chữ | trống | mọi lúc | tác giả |
| `publisher` | chữ | trống | mọi lúc | nơi phát hành |
| `year` | chữ | trống | mọi lúc | năm |

## Mức Lõi

| Lệnh | Khóa | Ghi chú |
| :--- | :--- | :--- |
| `\BookCover[...]` | `title`: chữ<br>`subtitle`: chữ<br>`author`: chữ<br>`publisher`: chữ<br>`year`: chữ | bìa; khóa bỏ trống lấy từ \BookSetup |
| `\BookToc[...]` | `title`: chữ | mục lục |
| `\BookChapter[...]{...}` | `short`: chữ (tên ngắn cho đầu trang và mục lục)<br>`number`: `auto`, `none` hoặc số nguyên, mặc định `auto`<br>`label`: nhãn<br>`intro`: chữ (lời dẫn)<br>`image`: chữ (tệp ảnh mở chương) | mở chương; nội dung là tên chương |
| `\BookSection[...]{...}` | `short`: chữ<br>`number`: `auto`, `none` hoặc số nguyên, mặc định `auto`<br>`label`: nhãn<br>`intro`: chữ (lời dẫn) | mục |
| `\BookSubsection[...]{...}` | `short`: chữ<br>`number`: `auto`, `none` hoặc số nguyên, mặc định `auto`<br>`label`: nhãn | tiểu mục |
| `\BookRef[...]{...}` | `form`: `full`, `number`, `page`, mặc định `full` | tham chiếu theo nhãn, ví dụ: Ví dụ 1.2 |
| `\BookTerm{...}` | - | thuật ngữ trong câu |
| `\BookKey{...}` | - | một phím máy tính cầm tay |
| `\BookBlank[...]{...}` | `width`: độ dài (bỏ trống thì theo kiểu sách; đáp án dài hơn thì tự nới) | chỗ trống để điền, trong câu hay trong công thức; bản giáo viên và lời giải in đáp án tại chỗ. Trong BookQuestion, đáp án vào bảng đáp án cuối sách khi câu không có BookAnswer |
| `\begin{BookObjectives}[...]` | `title`: chữ | mục tiêu; mỗi mục tiêu là một \item |
| `\begin{BookSummary}[...]` | `title`: chữ | tóm tắt cuối chương |
| `\begin{BookDefinition}[...]` | `title`: chữ<br>`number`: `auto`, `none` hoặc số nguyên, mặc định `auto`<br>`label`: nhãn | định nghĩa; đếm chung với BookTheorem |
| `\begin{BookTheorem}[...]` | `kind`: `theorem`, `lemma`, `proposition`, `corollary`, `property`, `rule`, mặc định `theorem`<br>`title`: chữ<br>`number`: `auto`, `none` hoặc số nguyên, mặc định `auto`<br>`label`: nhãn | định lý và các mệnh đề cùng loại |
| `\begin{BookProof}[...]` | `title`: chữ | chứng minh |
| `\begin{BookConcept}[...]` | `title`: chữ | kiến thức trọng tâm, không đánh số |
| `\begin{BookExample}[...]` | `title`: chữ<br>`number`: `auto`, `none` hoặc số nguyên, mặc định `auto`<br>`label`: nhãn | ví dụ có lời giải |
| `\BookNote[...]{...}` | `kind`: `note`, `tip`, `warning`, mặc định `note`<br>`title`: chữ | ghi chú ngắn |
| `\begin{BookFigure}[...]` | `caption`: chữ<br>`place`: `text`, `margin`, `wide`, mặc định `text`<br>`number`: `auto`, `none` hoặc số nguyên, mặc định `auto`<br>`label`: nhãn | hình |
| `\BookSideFigure[...]{...}{...}` | `width`: số từ 0.1 đến dưới 1 (phần bề ngang dòng dành cho hình; bỏ trống thì theo kiểu sách) | chữ bên trái, hình bên phải; không đánh số, không ngắt trang |
| `\BookExplain{...}{...}` | - | một dòng biến đổi: công thức (không cần dấu đô la), rồi lý do; công thức dài thì lý do xuống dưới, lý do trống thì công thức chiếm cả dòng |
| `\begin{BookExercise}[...]` | `title`: chữ<br>`lead`: chữ (lời dẫn chung cho các câu)<br>`resume`: `true`, `false`, mặc định `false` (đếm câu tiếp theo tập bài trước)<br>`number`: `auto`, `none` hoặc số nguyên, mặc định `auto`<br>`label`: nhãn | tập bài; câu hỏi bên trong đếm lại từ 1 |
| `\begin{BookQuestion}[...]` | `type`: `open`, `mcq`, `tf`, `short`, `essay`, mặc định `open`<br>`title`: chữ<br>`marks`: chữ (điểm)<br>`level`: `none`, `recall`, `understand`, `apply`, `advanced`, mặc định `none` (mức độ)<br>`number`: `auto`, `none` hoặc số nguyên, mặc định `auto`<br>`label`: nhãn | một câu hỏi |
| `\begin{BookParts}` | - | các ý a, b, c; mỗi ý là một \item |
| `\begin{BookSolution}[...]` | `title`: chữ<br>`show`: `auto`, `inline`, `end`, `hide`, mặc định `auto` (auto: ví dụ luôn in tại chỗ, câu hỏi theo tùy chọn solutions) | lời giải của ví dụ hoặc câu hỏi chứa nó; không chứa được mã nguyên văn |
| `\begin{BookHint}[...]` | `title`: chữ | gợi ý |
| `\BookAnswer{...}` | - | đáp án ngắn của câu hỏi; đặt trong BookQuestion, ngoài BookSolution |
| `\BookPrintSolutions[...]` | `title`: chữ | in các lời giải đã gom, rồi xóa kho |
| `\BookSource{...}` | - | nguồn của câu hỏi hay tư liệu; đặt cuối nội dung |
| `\BookScore{...}` | - | điểm của một bước, chỉ ghi số; số âm là mức trừ |
| `\begin{BookSimilar}[...]` | `title`: chữ<br>`answer`: chữ (đáp số để tự kiểm tra; in ở mọi bản) | bài luyện tương tự, đặt sau ví dụ hoặc lời giải |
| `\begin{BookExtend}[...]` | `kind`: `extension`, `challenge`, mặc định `extension`<br>`title`: chữ | phần mở rộng, không bắt buộc với mọi người học |
| `\BookStep[...]{...}` | `title`: chữ | một bước của lời giải hay phương pháp; lõi tự đếm lại ở mỗi khối chứa nó |
| `\begin{BookExplore}[...]` | `title`: chữ<br>`number`: `auto`, `none` hoặc số nguyên, mặc định `auto`<br>`label`: nhãn | hoạt động khám phá trước khi vào kiến thức |
| `\begin{BookBiography}[...]` | `title`: chữ (dòng chữ trên cùng; bỏ trống thì theo ngôn ngữ)<br>`name`: chữ (tên nhân vật)<br>`years`: chữ (năm sinh, năm mất)<br>`role`: chữ (nghề hoặc nơi công tác)<br>`image`: chữ (tệp chân dung)<br>`credit`: chữ (nguồn của ảnh) | tiểu sử một nhân vật; nội dung là lời giới thiệu |
| `\begin{BookTable}[...]` | `caption`: chữ<br>`columns`: chữ (canh cột: l, c, r, X (tự xuống dòng); ví dụ l c X)<br>`head`: chữ (hàng đầu, ô ngăn bằng &)<br>`note`: chữ (ghi chú dưới bảng)<br>`number`: `auto`, `none` hoặc số nguyên, mặc định `auto`<br>`label`: nhãn | bảng có số; nội dung là các hàng, ô ngăn bằng &, hàng ngăn bằng \\ |
| `\BookIndex[...]{...}` | `see`: chữ (mục cần xem, thay cho số trang)<br>`sort`: chữ (chữ dùng để xếp thứ tự; bỏ trống thì theo mục)<br>`range`: `none`, `begin`, `end`, mặc định `none` (mục kéo dài nhiều trang) | ghi một mục vào chỉ mục, không in tại chỗ; mục con viết sau dấu chấm than |
| `\BookPrintIndex[...]` | `title`: chữ | in chỉ mục |

## Mức Đề thi

| Lệnh | Khóa | Ghi chú |
| :--- | :--- | :--- |
| `\begin{BookExam}[...]` | `title`: chữ<br>`code`: chữ (mã đề)<br>`time`: chữ (thời gian làm bài)<br>`marks`: chữ (tổng điểm)<br>`number`: `auto`, `none` hoặc số nguyên, mặc định `auto`<br>`label`: nhãn | một đề thi; câu hỏi bên trong đếm lại từ 1 |
| `\BookChoice[...]{...}` | `correct`: `true`, `false`, mặc định `false` | phương án A, B, C... hoặc ý đúng/sai |
| `\BookPrintAnswers[...]` | `title`: chữ | in bảng đáp án đã gom, rồi xóa kho |

## Mức Ghi chép

| Lệnh | Khóa | Ghi chú |
| :--- | :--- | :--- |
| `\begin{BookCue}[...]` | `title`: chữ | câu hỏi gợi nhớ ở cột lề |
| `\begin{BookRecall}[...]` | `title`: chữ | phần tự nhắc lại |
