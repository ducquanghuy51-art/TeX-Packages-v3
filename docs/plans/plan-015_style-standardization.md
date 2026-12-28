# Plan 015 · Chuẩn hóa `TeX-Style Library`

> **Ngày:** 2026-12-26 · **Phạm vi:** 14 gói/lớp trong `TeX-Style Library/Book/` (khoảng 44.000 dòng mã trong `src/`).
> **Trạng thái:** xong giai đoạn A–D (đủ 14/14 gói nối với lõi) và S-E1, S-E2; S-F1: hoàn tất trong kho này. Đồng bộ `TeX-Docs-v2` hoãn theo quyết định của người dùng, làm sau.
> **Kế thừa:** [`UNIFIED-API-SPEC.md`](../../TeX-Style%20Library/Book/UNIFIED-API-SPEC.md) (v1.0) và [`API-UNIFICATION-MATRIX.md`](../../TeX-Style%20Library/Book/API-UNIFICATION-MATRIX.md). Kế hoạch này nâng đặc tả lên v2, không làm lại từ đầu.

## 1. Đích đến

Đổi **một từ** là đổi cả cuốn sách, còn nội dung, số thứ tự và tham chiếu giữ nguyên:

```latex
\documentclass[style=calcet, theme=default, mode=teacher]{tsbook}
\usepackage{fastfunc}   % hình của gói compute tự mang màu của calcet
\begin{document}
\BookChapter[label=ch:gioihan]{Giới hạn}
\begin{BookExample}[title={Dạng 0/0}, label=ex:1] ... \end{BookExample}
\end{document}
```

| Yêu cầu của bạn | Đo bằng gì |
| :--- | :--- |
| Môi trường cùng tên | 14/14 gói chạy đúng bộ lệnh `Book*` ở mục 4 |
| Chuyển style nhanh | chỉ đổi `style=...`, thân văn bản không sửa ký tự nào |
| Văn bản chuẩn đổi được giao diện | "chữ ký ngữ nghĩa" (mục 6) của 14 bản giống hệt nhau |
| Thư mục thống nhất | `check.py` đạt 14/14, chạy trong CI |
| Cú pháp giống nhau, biên dịch nhanh | cùng một lõi, cùng engine, có ngưỡng tốc độ (mục 7) |
| Có theme cho gói compute | mỗi gói có một `tctheme-<id>`, có hình Atlas để duyệt |

### Nguyên tắc bắt buộc: giữ nguyên thiết kế riêng của từng gói
Chuẩn hóa phần bên dưới, **không đồng hóa giao diện**. Nguyên tắc này đứng trên mọi mục khác trong kế hoạch.

| Thống nhất | Giữ nguyên của từng gói |
| :--- | :--- |
| tên lệnh, môi trường, khóa | bố cục trang, lề, khổ giấy |
| giá trị số thứ tự, nhãn tham chiếu | cách hiển thị số và chữ nhãn ("TOPIC 1", "Chương 1") |
| cấu trúc thư mục, kiểm thử | phông, bảng màu, khung, biểu tượng, họa tiết |
| cầu nối theme sang gói compute | vị trí ghi chú, kiểu mở chương, thành phần đặc thù |

1. Tài liệu viết bằng API gốc phải cho ra hình **không đổi** trước và sau khi chuẩn hóa. CI so ảnh từng trang; lệch ngoài sai số khử răng cưa là đỏ.
2. Muốn đổi thiết kế gốc thì phải là thẻ riêng, có ảnh trước/sau và được bạn duyệt.
3. Adapter dùng thành phần gốc của gói. Không thay bằng khung chung của lõi khi gói đã có thành phần tương ứng.
4. Thành phần gói chưa có thì thiết kế bản riêng theo phong cách gói đó. Bản dự phòng của lõi chỉ dùng tạm và được liệt kê để bạn thấy.

## 2. Hiện trạng

### 2.1 Phần đã có
- 14 gói đã có khung thư mục gần giống nhau, có `docs/api-reference.md` và có bảng ánh xạ tên lệnh.
- 3 gói thí điểm (`stewartvn`, `calcet`, `igcsebook`) đã chạy chung bộ lệnh `Book*`. Thân của ba tệp `unified-demo.tex` giống nhau từng byte.

### 2.2 Cùng tên lệnh nhưng chưa cùng nghĩa
Kết quả đọc từ ba tệp `unified-demo.pdf` đang có trong repo:

| Cùng một nguồn | `stewartvn` | `calcet` | `igcsebook` |
| :--- | :--- | :--- | :--- |
| `\BookChapter[number=1]` | Chương **1** | Chương **0** | TOPIC **1** |
| `\BookChapter[number=2]` | Chương **2** | Chương **1** | TOPIC **3** |
| Bài tập của hai chương | 1.1 và 2.1 | 0.1 và 1.1 | 0.1 và 0.2 |
| `BookSummary` | mục "Tổng kết chương" | thành "Bài tập ôn chương" | chữ thường, không khung |
| Nhãn ví dụ | Ví dụ, kèm "★★★ Vận dụng" không ai yêu cầu | Ví dụ | *Worked example* (tiếng Anh) |
| Mục lục | có | có | không có |

Ghi chú nằm ở lề hay trong bài, khung hay không khung là nét riêng của gói, không phải lỗi. Lỗi là sai số, sai loại thành phần, sai ngôn ngữ hoặc mất nội dung.

Nguyên nhân: mỗi adapter tự đếm số, tự chọn nhãn và bỏ qua khóa mà không báo.
- `calcet` không đọc `number`; `calcet-hierarchy.sty:8` cố ý bắt đầu từ chương 0.
- `theme` trong `\BookSetup` là khóa rỗng ở cả ba gói, nên chưa đổi được giao diện.
- Khóa lạ gây lỗi, trong khi đặc tả v1.0 viết là bỏ qua an toàn.
- Mỗi adapter dài 180 đến 230 dòng, phần lớn là chép lại phần đọc khóa. Nhân lên 14 gói sẽ rất khó giữ đồng bộ.

**Kết luận:** đặt lại tên lệnh là chưa đủ. Giá trị số thứ tự, tham chiếu, ngôn ngữ và lời giải phải do **một lõi chung** giữ; gói style chỉ lo phần trình bày.

### 2.3 Các vấn đề khác

| Vấn đề | Bằng chứng |
| :--- | :--- |
| Bộ kiểm cấu trúc không kiểm gì | `check_structure.py` chỉ tìm `book-*` ngay dưới `Book/`, nhưng gói đã chuyển vào thư mục nhóm. Kết quả: "0/0 đạt" và vẫn trả mã thành công |
| Chưa gói nào đạt chuẩn cấu trúc cũ | gọi thẳng bộ kiểm trên 14 gói: cả 14 thiếu `build/`, `raw/` (bị `.gitignore` loại); `book-11` có khoảng trắng trong tên; `book-03` thừa `LICENSE` |
| Chưa có CI | hai workflow hiện tại chỉ dành cho compute, nên chưa biết gói nào còn biên dịch được |
| Lẫn lớp và gói | 7 gói chỉ có `.sty`, 6 gói chỉ có `.cls`, `book-02` có cả hai |
| Lẫn engine | `stewartvn` cố định cho pdfLaTeX (`inputenc`, `T5`, `mathptmx`), nhưng `.latexmkrc` của cả 14 gói đều đặt LuaLaTeX |
| Bốn cách đọc khóa | `l3keys`, `kvoptions`, `pgfkeys`, `\DeclareOption` thủ công; `mode`, `style`, `solutions`, `answers` cùng chỉ một ý |
| Cầu nối compute đã gãy | `vnolympiad-geo.sty` và `cornellnote.sty` gọi `\GeoDefineTheme`, `\GeoIfDefined`... Thư viện compute hiện tại không còn các lệnh này |
| Tệp thừa | khoảng 560 tệp `.vndata`, `.vnsol` sinh khi biên dịch và 68 tệp ảnh chụp giao diện cũ; gói lớn nhất nặng hơn 70 MB |

## 3. Kiến trúc

```text
Văn bản của bạn          chỉ dùng Book*
      │
tsbook (lõi)             đọc khóa · đếm số · nhãn/tham chiếu · kho lời giải · ngôn ngữ · dự phòng
      │
adapter của gói          chỉ khai báo "vẽ thành phần X như thế nào"
      │
gói style gốc            calcet, stewartvn, cornellnote...  (API cũ vẫn chạy)
      │
tctheme-<id>             màu, nét, chữ cho mọi gói compute
```

**Quy tắc phân vai**
1. Lõi quyết định *nội dung*: số, tiêu đề, loại, nhãn, có in lời giải hay không.
2. Gói quyết định *hình thức*: khung, màu, vị trí, phông, chữ nhãn và cách hiển thị số.
3. Thành phần gói chưa có thì lõi vẽ tạm bằng màu và phông của gói đó để không mất nội dung, cho tới khi có thiết kế riêng.
4. Gói dùng bộ đếm riêng thì adapter đặt bộ đếm đó theo số của lõi trước khi vẽ.

Adapter khi đó chỉ còn các khai báo ngắn (cú pháp minh họa):

```latex
\BookDeclareRenderer{example}
  {\begin{stexample}{\BookValue{title}}}
  {\end{stexample}}
```

**Đổi style** qua lớp `tsbook`: lớp này đọc `tsstyle-<id>.def` để biết lớp nền, gói cần nạp và khóa mặc định. Nhờ vậy `.cls` và `.sty` dùng giống nhau.

Điểm phải xử lý: nhiều gói tự đọc tùy chọn chung của tài liệu, và `vnsolmanual` có sẵn khóa tên `style` với nghĩa khác. `tsbook` phải gỡ khóa của mình khỏi danh sách tùy chọn chung trước khi nạp gói.

## 4. Hợp đồng lệnh `Book*` v2

**Quy tắc đặt tên**
- Tiền tố `Book`, tiếng Anh, viết hoa đầu từ. Môi trường cho khối nhiều đoạn, lệnh cho nội dung ngắn.
- Mọi tham số phụ nằm trong `[khóa=giá trị]`. Khóa dùng chung ở mọi nơi: `title`, `label`, `number`, `short`.
- Khóa mà gói không dùng thì ghi vào log. Khóa viết sai thì báo lỗi kèm danh sách khóa đúng.
- Gói mới không đặt thêm môi trường nội dung ngoài hợp đồng. Thành phần đặc thù được giữ đầy đủ, dùng tiền tố riêng của gói và được đánh dấu "không chuyển được".

| Nhóm | Lệnh / môi trường | Mức |
| :--- | :--- | :---: |
| Tài liệu | `\BookSetup`, `\BookCover`, `\BookToc` | Lõi |
| Phân mục | `\BookChapter`, `\BookSection`, `\BookSubsection` | Lõi |
| Mở và kết chương | `BookObjectives`, `BookSummary` | Lõi |
| Kiến thức | `BookDefinition`, `BookTheorem`, `BookProof`, `BookConcept` | Lõi |
| Ví dụ, ghi chú | `BookExample`, `\BookNote[kind=note\|tip\|warning]` | Lõi |
| Bài tập | `BookExercise` (tập bài), `BookQuestion` (một câu), `BookParts` (ý a, b, c) | Lõi |
| Lời giải | `BookSolution`, `BookHint`, `\BookAnswer`, `\BookPrintSolutions` | Lõi |
| Hình | `BookFigure[caption, label, place=text\|margin\|wide]` | Lõi |
| Đề thi | `BookExam`, `BookQuestion[type=mcq\|tf\|short\|essay, marks, level]`, `\BookChoice[correct]`, `\BookPrintAnswers` | Đề thi |
| Sổ ghi chép | `BookCue`, `BookRecall` | Ghi chép |

- **Mức Lõi:** cả 14 gói phải đạt. **Đề thi** và **Ghi chép:** gói khai báo có hỗ trợ đẹp hay dùng bản dự phòng.
- **Tùy chọn chung:** `mode=student|teacher|keyonly`, `output=screen|print`, `theme`, `locale=vi|en`, `paper`, `fonts=free|licensed`, `draft`.
- **Thay đổi so với v1.0:** `\BookQuestion{...}` thành môi trường, vì mỗi câu cần mang lời giải, điểm và loại câu. LaTeX không cho một tên vừa là lệnh vừa là môi trường. `\BookTitlePage` tách thành `\BookCover` và `\BookToc`. Ba tệp `unified-demo.tex` sẽ được cập nhật theo.

## 5. Cấu trúc thư mục

Giữ khung 9 thư mục hiện có, chỉ sửa chỗ chưa thực tế và quy định rõ bên trong `src/`.

```text
TeX-Style Library/
├── core/                    tsbook.cls và các mô-đun lõi
├── contract.toml            hợp đồng ở mục 4, dạng máy đọc được
├── conformance/             văn bản kiểm định dùng chung cho mọi gói
├── tools/                   check.py · new_style.py · build_styles.py
└── Book/<nhóm>/book-XX-<ngày>-<slug>/
    ├── package.toml         id, tên gói, engine, lớp nền, theme, mức hỗ trợ
    ├── src/
    │   ├── <pkg>.cls|.sty   điểm vào: đọc tùy chọn, nạp mô-đun
    │   ├── modules/         <pkg>-<vai trò>.sty
    │   ├── def/             tsstyle-<id>.def · tctheme-<id>.code.tex
    │   ├── lua/  assets/    chỉ tạo khi cần
    ├── docs/  design/  plans/  reviews/
    ├── examples/            showcase.tex (API riêng của gói)
    └── tests/               cases · fixtures · expected · scripts
```

| Mô-đun trong `src/modules/` | Vai trò duy nhất |
| :--- | :--- |
| `tokens` | màu, cỡ chữ, khoảng cách; nơi **duy nhất** được viết mã màu |
| `fonts` | phông, luôn có bộ phông tự do |
| `layout` | khổ giấy, lề, đầu và chân trang |
| `headings` | mở chương, mục, mục lục |
| `boxes` | định nghĩa, ví dụ, ghi chú, tóm tắt |
| `exercises` | bài tập, câu hỏi, lời giải |
| `adapter` | khai báo cách vẽ cho `Book*` |

- `package.toml` theo cùng cách làm của `TeX-Compute Library`, để công cụ hai bên hiểu nhau.
- Bỏ yêu cầu `build/`, `raw/` phải có trong Git. Thư mục rỗng không bắt buộc.
- Không ép viết lại gói một tệp như `cornellnote.sty` (4.611 dòng) ngay. Việc tách mô-đun để ở giai đoạn E, khi đã có bài kiểm tự động bảo vệ.

## 6. Bảo đảm đồng bộ

**Chữ ký ngữ nghĩa.** Khi biên dịch, lõi ghi ra danh sách: loại thành phần, số, tiêu đề, nhãn. Cùng một văn bản thì 14 danh sách phải giống hệt nhau. Cách này bắt được ngay lỗi "TOPIC 3" ở mục 2.2 mà không cần so ảnh.

| Cổng CI | Kiểm |
| :--- | :--- |
| Cấu trúc | thư mục, `package.toml`, tên mô-đun; **tìm thấy 0 gói là lỗi** |
| Hợp đồng | đủ lệnh mức Lõi, đúng khóa, mã mới theo mục 7 |
| Ngữ nghĩa | chữ ký của 14 gói trùng nhau |
| Giữ thiết kế | `showcase.tex` dùng API gốc: ảnh từng trang trùng với ảnh chuẩn chụp ở S-A2 |
| Theme | hình compute mẫu trên từng gói |
| Tốc độ | ngưỡng ở mục 7.3 |

CI chạy trên GitHub Actions và đưa **bảng duyệt PDF** (cùng một trang trên 14 gói) lên nhánh `ci-report`, giống Atlas của compute. Máy không chấm thẩm mỹ; phần đó bạn duyệt.

## 7. Quy chuẩn ngôn ngữ, cú pháp khóa và tốc độ

### 7.1 Một ngôn ngữ cho mã mới

| Việc | Dùng | Không dùng trong mã mới |
| :--- | :--- | :--- |
| Lập trình | `expl3` | `\def` lồng `\expandafter`, `xstring` |
| Khai báo lệnh, môi trường | `\NewDocumentCommand`, `\NewDocumentEnvironment` | `\newcommand` nhiều tham số vị trí, `environ` |
| Đọc khóa, kể cả tùy chọn nạp gói | `l3keys`, `\ProcessKeyOptions` | `kvoptions`, `pgfkeys`, `keyval`, `\DeclareOption` |
| Khung | `tcolorbox`, chỉ nạp thư viện cần | `[most]` khi không dùng hết |
| Xử lý nặng (sắp ghi chú lề, chỉ mục) | Lua trong `src/lua/` | vòng lặp TeX dài |

Áp dụng ngay cho lõi, adapter và gói mới. Mã cũ chỉ chuyển ở giai đoạn E, từng mô-đun một, và ảnh từng trang phải không đổi. Các khóa `pgfkeys` của chính TikZ và `tcolorbox` không bị cấm.

### 7.2 Cú pháp khóa=giá trị

```latex
\BookSetup{theme=default, mode=teacher, locale=vi}       % chỉ có khóa: { }
\begin{BookExample}[title={Dạng 0/0}, label=ex:1]        % có nội dung: khóa trong [ ]
\BookNote[kind=warning, title={Lưu ý}]{Nội dung}
```

1. Nội dung là tham số bắt buộc duy nhất; mọi thứ khác là khóa. Không có tham số vị trí thứ hai.
2. Tên khóa: chữ thường, tiếng Anh, nối bằng gạch ngang (`on-error`).
3. Giá trị có dấu phẩy, dấu bằng hoặc `]` thì bọc `{ }`.
4. Đúng/sai viết `khóa=true|false`; viết trơn `khóa` nghĩa là `true`. Lựa chọn dùng danh sách đóng.
5. Cùng nghĩa thì cùng tên với compute: `theme`, `locale`, `on-error`, `preset`.
6. Thứ tự ưu tiên: khóa tại chỗ, rồi `\BookSetup`, rồi tùy chọn lớp, rồi mặc định của gói.
7. Khóa đặt tại chỗ chỉ có tác dụng tại chỗ, không rò sang khối sau.
8. Mọi khóa khai báo **một lần** trong `contract.toml` (tên, kiểu, mặc định, ý nghĩa). Bảng khóa trong tài liệu và bộ kiểm sinh từ tệp này.

### 7.3 Quy tắc tốc độ

- Đọc khóa ở lõi một lần, adapter chỉ lấy giá trị; không đọc lại.
- Không gom thân môi trường vào tham số (`+b`), trừ khi phải ghi lại lời giải. Nhờ đó mã nguyên văn trong khối cũng chạy được.
- Hình trang trí lặp lại (nền chương, biểu tượng) dựng một lần rồi dùng lại bằng hộp.
- Không nạp gói compute hoặc thư viện TikZ khi văn bản không dùng tới; không gọi chương trình ngoài.
- `draft` tắt trang trí nặng.

| Phép đo trên CI | Ngưỡng đỏ |
| :--- | :--- |
| Thời gian nạp lõi `tsbook` và adapter, chưa tính gói gốc | trên 10% thời gian nạp của chính gói gốc |
| `showcase.tex` so với mốc S-A2 | chậm hơn 10% |
| Văn bản kiểm định 100 trang | chỉ báo cáo; đặt ngưỡng sau thí điểm |

Lấy trung vị nhiều lần đo để giảm nhiễu. Các ngưỡng là đề xuất, chốt lại khi có số đo S-A2. LuaLaTeX thường nạp phông chậm hơn pdfLaTeX, nên mục tiêu là không chậm hơn mốc của chính gói đó.

## 8. Theme cho gói compute

`tccore` có 9 màu ngữ nghĩa và tự tìm tệp `tctheme-<tên>.code.tex`. Mỗi gói style chỉ cần cung cấp tệp này; `tsbook` tự chọn khi có gói compute được nạp.

| Màu của `tccore` | Ý nghĩa trong gói style |
| :--- | :--- |
| `canvas`, `ink`, `muted` | nền trang, chữ chính, chữ phụ |
| `primary`, `secondary`, `accent` | màu nhận diện, màu đối, màu nhấn |
| `highlight` | nền khung ghi nhớ |
| `axis`, `grid` | trục và lưới |

| Gói | Nguồn màu chính | Kiểu |
| :--- | :--- | :--- |
| `stewartvn` | `stCrimson`, `stBlue`, `stGold` | theo `theme` (4) |
| `pearson-cp1` | `cpStructure`, `cpOrange`, `cpPurple` | cố định |
| `vnsolmanual` | `smPrimary`, `smAnswer`, `smHack` | theo `theme` |
| `vnthptbook` | `maincolor`, `accentcolor` | theo `theme` |
| `olympiadbook` | `ob@main`, `ob@accent` | theo `theme` (4) |
| `vnolympiad` | `olNavy`, `olCrimson`, `olTeal` | theo `theme` (4) |
| `cornellnote` | `cnPrimary`, `cnAccent`, `cnWarn` | theo `theme` (2) |
| `pearson_physics` | `PTNavy`, `PTVermilion`, `PTMagenta` | cố định |
| `calcet` | `calcet-red`, `calcet-blue`, `calcet-teal` | cố định |
| `alevelpm1` | `apm-teal`, `apm-navy`, `apm-purple` | cố định |
| `ib-physics` | `ibChapter` | **đổi theo chương** |
| `igcsemath` | `\igc@chapcol` | **đổi theo chương** |
| `mcs` | `mcsBase`, `mcsAccent` | **đổi theo chương** |
| `igcsebook` | `igmTopic` | **đổi theo chương** |

- **Gói đổi màu theo chương:** dùng chế độ `color.source = class` có sẵn của `tccore`; lõi cập nhật màu chính mỗi khi mở chương.
- **In đen trắng:** `tccore` chỉ tự đổi sang xám với màu khai báo dạng `HTML`. Bốn gói trên cần thêm một bảng màu tĩnh cho chế độ này.
- **Cỡ hình:** `layout.figure` đặt theo bề rộng cột của từng gói, không để 7cm cho tất cả.
- **Sửa cầu nối gãy:** chuyển theme hình của `vnolympiad` và `cornellnote` sang `\TCDefineTheme`. Các lệnh hình học cũ không còn bản tương ứng thì tạm giữ bản TikZ.

## 9. Kiểm định tiết kiệm, chất lượng giữ nguyên

**Nguyên tắc:** tiết kiệm bằng cách *không làm lại việc đã có kết quả* và *báo cáo gọn*. Không tiết kiệm bằng cách bớt phép kiểm, nới sai số hay bỏ gói. Lúc đang sửa thì kiểm phần bị ảnh hưởng; lúc chốt thẻ thì đủ 14 gói phải có kết quả hợp lệ.

### 9.1 Ba tầng, hỏng tầng dưới thì không chạy tầng trên

| Tầng | Khi nào | Kiểm gì |
| :--- | :--- | :--- |
| **T0 tĩnh** | mọi lần đẩy, chạy được tại máy | cấu trúc, hợp đồng, khóa, quy tắc mã của 14 gói; không cần TeX |
| **T1 ảnh hưởng** | mọi lần đẩy, khi T0 xanh | gói bị đổi. Đổi lõi: chạy 3 gói đại diện trước, xanh mới chạy 11 gói còn lại |
| **T2 chốt** | cuối thẻ, trước khi gộp vào `main` | đủ mọi cổng ở mục 6 cho 14 gói |

- Ba gói đại diện: `stewartvn` (gói `.sty`), `calcet` (lớp, màu cố định), `igcsebook` (lớp, màu đổi theo chương). `vnthptbook` thay một gói khi sửa phần Đề thi, `cornellnote` khi sửa phần Ghi chép.
- Không xác định được tệp thay đổi ảnh hưởng tới đâu thì chạy đủ 14 gói.

### 9.2 Không làm lại việc cũ
1. **Nhớ kết quả theo nội dung.** Khóa nhớ là mã băm của: `src/` gói, lõi, phần compute được nạp, văn bản kiểm, ảnh chuẩn, công cụ kiểm, phiên bản TeX Live và phông. Khóa trùng thì dùng lại kết quả **xanh**; kết quả đỏ không bao giờ được dùng lại.
2. **Biên dịch một lần, chấm nhiều cổng.** Một lượt cho ra cả chữ ký ngữ nghĩa, PDF, log và danh sách tệp đã nạp.
3. **So rẻ trước, đắt sau.** Chữ ký, rồi mã băm ảnh trang, rồi mới so điểm ảnh ở những trang khác mã băm.
4. **Ghim môi trường.** Cố định bản TeX Live và phông, đặt ngày giờ PDF cố định. Nếu để `latest`, ảnh có thể đổi dù mã không đổi. Bản mới kiểm riêng theo lịch.
5. **Lưu sẵn TeX Live** trong bộ nhớ đệm của Actions, và hủy lượt chạy cũ khi có lần đẩy mới.
6. **Đo tốc độ riêng**, chỉ ở S-A2 và lúc chốt thẻ, vì cần lặp nhiều lần và không dùng kết quả nhớ.

### 9.3 Tiết kiệm token

| Chỗ tốn | Cách làm |
| :--- | :--- |
| Đọc 44.000 dòng mã | công cụ sinh `api-map.json` cho từng gói (lệnh, môi trường, bộ đếm, màu, vị trí `tệp:dòng`); chỉ đọc đúng đoạn cần |
| Viết 14 adapter giống nhau | sinh khung từ `contract.toml`; người làm chỉ điền phần riêng của gói |
| Đọc log CI | mỗi lượt một `summary.json` và một bản tóm tắt tối đa 40 dòng: gói, cổng, **lỗi đầu tiên**, `tệp:dòng`. Log đầy đủ vẫn lưu, chỉ mở khi cần |
| Lỗi giống nhau ở nhiều gói | gộp theo nguyên nhân: "1 lỗi, 9 gói" |
| Xem ảnh | một tấm ghép chỉ gồm trang **thay đổi**, xếp trước/sau. Không đổi thì không xem |
| Chờ CI | không hỏi liên tục; đẩy một lần cho cả nhóm sửa, đọc một báo cáo |
| Tài liệu cũ quá dài | không đọc `BAO_CAO_VET_CAN_CAU_TRUC_DU_AN.md` (hơn 500 KB); kế hoạch này là nguồn chính |
| Sang phiên làm việc mới | mỗi thẻ kết thúc bằng tối đa 10 dòng: đã xong, còn lại, lệnh chạy tiếp |

### 9.4 Chốt chặn chất lượng
- **Ảnh chuẩn phải phủ đủ thành phần.** Showcase hiện có của `calcet` chỉ 5 trang, `pearson-cp1` 4 trang, `igcsemath` chưa có PDF. S-A2 phải đối chiếu với `api-map.json` và bổ sung trang mẫu, để mọi môi trường công khai đều có mặt trong ảnh chuẩn. So ảnh chỉ bảo vệ được những gì có trong ảnh.
- **Thử lỗi cố ý.** Bộ kiểm phải bắt được các lỗi gài sẵn: sai số chương, đổi màu, lệch khung, mất lời giải. Không bắt được thì chưa dùng.
- **Đối chứng bộ nhớ.** Hằng tuần chạy lại đủ 14 gói, bỏ qua kết quả nhớ. Khác kết quả cũ thì xóa bộ nhớ và sửa cách tính khóa.
- **Tầng nhanh để lọt lỗi** mà T2 bắt được thì phải bổ sung vào bảng ảnh hưởng của T1.
- **Ảnh chuẩn chỉ được thay khi bạn duyệt.** Người sửa mã hay CI không tự thay.

## 10. Lộ trình

Mỗi thẻ xong khi tầng T2 (mục 9) xanh **và** bạn duyệt PDF tương ứng.

| Thẻ | Nội dung | Xong khi |
| :--- | :--- | :--- |
| **S-A1** | Sửa bộ kiểm cấu trúc, thêm `package.toml` cho 14 gói, đổi tên `book-11` | tầng T0 kiểm đủ 14 gói, có `api-map.json` |
| **S-A2** | CI biên dịch 14 `showcase.tex` nguyên trạng, bổ sung trang mẫu còn thiếu, chụp ảnh chuẩn, đo thời gian; dựng T1, T2, bộ nhớ kết quả và báo cáo gọn | có `review-015`: gói nào chạy, gói nào hỏng, mốc tốc độ; bộ kiểm bắt đủ lỗi gài sẵn |
| **S-B1** | `contract.toml`, lõi `tsbook`, chữ ký ngữ nghĩa, bộ kiểm | lõi chạy được với bản dự phòng, chưa cần gói nào |
| **S-B2** | Viết lại 3 adapter thí điểm trên lõi | chữ ký của `stewartvn`, `calcet`, `igcsebook` trùng nhau |
| **S-C1** | `tctheme` cho 3 gói thí điểm, gồm một gói đổi màu theo chương | hình compute đúng màu, bạn duyệt |
| **S-D1** | Giáo trình: `pearson-cp1`, `alevelpm1`, `ib-physics`, `igcsemath`, `mcs`, `pearson_physics` | mức Lõi và theme |
| **S-D2** | Đề thi, lời giải: `vnthptbook`, `vnsolmanual`, `olympiadbook`, `vnolympiad` | mức Lõi, mức Đề thi và theme |
| **S-D3** | `cornellnote` | mức Lõi, mức Ghi chép và theme |
| **S-E1** | Gom tùy chọn về bộ chung, tên cũ vẫn dùng được | tài liệu cũ vẫn biên dịch, ảnh không đổi |
| **S-E2** | Tách gói một tệp thành mô-đun chuẩn, dọn tệp thừa | chữ ký và ảnh từng trang không đổi |
| **S-F1** | `new_style.py` tạo gói mới, tài liệu hướng dẫn, đồng bộ `TeX-Docs-v2` | gói mới từ khung mẫu qua mọi cổng CI |

Thứ tự này đặt CI trước khi sửa mã, và chỉ nhân ra 11 gói sau khi 3 gói thí điểm chứng minh được hợp đồng.

### Kết quả S-A1

- **Xong:** `package.toml` và `docs/api-map.json` cho 14 gói; bộ kiểm T0 `tools/check.py` thay `check_structure.py`; workflow `ts-style.yml`; `book-11` hết khoảng trắng trong tên.
- **Không đụng** tệp `.sty`, `.cls` nào. Riêng `.latexmkrc` của `stewartvn` chuyển sang pdfLaTeX, vì gói cố định cho engine này.
- **Nợ cũ (lúc lập S-A1):** 36 mục trong `tools/debt.toml` (9 README còn là khung mẫu, tệp thử lẫn trong `src/` của `book-08`, thư mục kiểm lạ, tệp sinh của `book-04`). Trả ở S-E2 và S-F1; lỗi mới thì CI đỏ.
- **Giới hạn của `api-map.json`:** đọc tĩnh nên không thấy tên dựng lúc chạy. Các tên có trong tài liệu mà không thấy nằm ở mục `unresolved`, nhiều nhất là `cornellnote` (37). S-A2 phải đối chiếu các tên này khi phủ ảnh chuẩn.
- **Khai báo engine** lấy từ tài liệu và PDF đã có, chưa thử biên dịch. S-A2 xác nhận.
- **Chạy tiếp S-A2:** `igcsemath` chưa từng có PDF vì thiếu phông bản quyền, nên cần đường phông tự do trước khi chụp ảnh chuẩn.

### Kết quả S-A2

- **Xong:** 14/14 gói dựng được trên CI với TeX Live 2025, 67 bản chuẩn, so ảnh từng trang, nhớ kết quả, mốc tốc độ. Chi tiết: [`review-015`](../reviews/review-015_style-baseline.md).
- **Lệnh:** `build.py coverage` (không cần TeX); thẻ trong lời commit: `[fresh]` bỏ kết quả nhớ, `[engines]` thử engine khác, `[bench]` đo tốc độ.
- **Ảnh đổi thì CI đỏ.** Xem tấm ghép ở `previews/<nhánh>/style/` trên `ci-report`; chỉ chạy `build.py bless` khi người dùng đã duyệt.
- **Chữ Việt:** `book-13`, `book-14` đã có phông phụ bù chữ thiếu (`tools/viet_font.py`); từ nay mất ký tự thì CI đỏ.

### Kết quả S-B1

- **Hợp đồng:** `contract.toml` khai mọi lệnh, khóa và mặc định; bảng khóa cho TeX và `core/docs/contract.md` sinh từ tệp này. Khi viết đã thêm so với mục 4: `BookRef`, `\BookNote` có `kind`, khóa `solutions` và `answers` (in tại chỗ, cuối tài liệu hoặc ẩn).
- **Lõi:** `core/tsbook.cls` và 6 mô-đun; chạy với `style=none` trên LuaLaTeX và pdfLaTeX. Khóa của `tsbook` được gỡ khỏi danh sách tùy chọn chung trước khi nạp gói.
- **Chữ ký:** 3 văn bản trong `conformance/`, chữ ký chuẩn viết tay từ hợp đồng; bản học sinh, giáo viên và đáp án phải cho cùng chữ ký. Mỗi bản còn được kiểm chữ in ra, để lời giải không lộ trong bản học sinh.
- **Bộ kiểm:** `tools/conform.py` trên CI; `tools/contract.py` trong tầng T0 (hợp đồng, tệp sinh, nhãn hai ngôn ngữ, mã cũ trong lõi).
- **Tốc độ:** nạp lõi thêm khoảng 0,04 giây so với `book` kèm `xcolor`.
- **Dao động của LuaTeX:** `book-11` có lượt lệch 0,33pt ở chỉ số dưới dù mã không đổi. Khi ảnh khác, bộ kiểm dựng lại tối đa 2 lần và ghi "DAO ĐỘNG" nếu có lần trùng.

### Kết quả S-B2

- **Ba gói đã nối:** `stewart`, `calcet`, `igcse-book`, mỗi gói một `src/def/tsstyle-<id>.def` và một `src/modules/*-tsbook.sty`. Adapter v1 đã gỡ. Cùng văn bản, ba gói cho cùng chữ ký với bản dự phòng ở mọi `mode`; tài liệu gốc của 14 gói giữ nguyên ảnh chuẩn.
- **Bản mẫu:** `conformance/demo.tex` là nguồn chung; `examples/unified-demo.tex` của mỗi gói phải trùng nó, trừ khóa `style` và `mode`. PDF dựng trên CI: nhánh `ci-report`, thư mục `previews/<nhánh>/style/conform/<style>/`.
- **Thêm vào lõi:** `\BookWithValue`, `\BookValue{owner}`, `\BookPlaceChoice` (xếp phương án 4, 2, 1 cột), khóa `foreign`.
- **Bộ kiểm:** cách viết nhãn chỉ đòi ở `style=none`; nội dung và việc không lộ đáp án đòi ở mọi gói.
- **Phần tự thiết kế thêm vì gói gốc không có:** `igcse-book`: bìa, nhãn định nghĩa và định lý ở cột lề (theo nhãn "Exercise"), số mục ở lề; `calcet`: bìa, khung tóm tắt.
- **Giới hạn:** ở `stewart`, nhiều ghi chú lề dồn cuối trang có thể nằm đè lên đường kẻ của khối ví dụ, vì đường kẻ này vắt qua cột lề. Ở `igcse-book`, đề bài của ví dụ không ngắt trang (chỉ ngắt được từ lời giải). Chương không số của `igcse-book` có vạch lề chạy hết trang, như `\chapter*` của gói. Số phương trình theo cách đếm riêng của từng gói.

### Kết quả S-C1

- **Ba theme:** `tctheme-stewart`, `tctheme-calcet`, `tctheme-igcse-book`; `tsbook` tự chọn theo `style`, `\TCTheme` của người viết vẫn được ưu tiên.
- **Khác mục 8:** không dùng `color.source = class` và không cần bảng màu tĩnh. `tccore` nay đọc được token `{named}{<màu>}`, nên hình tự theo `theme` của gói và màu chương, và `mode=bw` đổi các màu đó sang xám.
- **Màu của `calcet`:** lấy theo màu đường cong, cát tuyến, đường dóng mà gói vẫn dùng cho hình, thay cho `calcet-red`, `calcet-blue`, `calcet-teal`.
- **`igcse-book`:** hai màu đi kèm đổi ở chương có màu gần trùng (chủ đề 7, 8, 9).
- **Kiểm:** `conformance/compute.tex` dựng 10 hình bằng 5 gói compute, soát mã màu trong log ở từng gói, từng theme và khi in xám.
- **Đã sửa kèm:** chú thích hình của `stewart` và `igcse-book` có thể rơi sang trang sau.

### Kết quả S-D1

- **Sáu gói nối với lõi:** `pearson-cp1`, `alevel-pm1`, `ib-physics`, `igcse-math`, `mcs`, `university-physics`, mỗi gói một adapter `*-tsbook.sty`, một theme cho hình compute và `examples/unified-demo`. Tổng cộng 9 trên 14 gói đã nối.
- **Gói dàn trang tay:** `mcs` và `university-physics` vốn đặt khối theo tọa độ hoặc theo cột cố định. Adapter cho chữ tự chảy trên đúng lưới của gói, khối vẫn vẽ như gốc.
- **Phông của `igcse-math`:** để `\igcFontPath` rỗng thì gói tìm phông theo tên tệp, nên `fonts=free` dùng được phông có sẵn trong TeX Live.
- **Lỗi của gói gốc đã sửa:** `alevel-pm1` in trắng chữ thân ở trang sau trang mở chương. Ảnh chuẩn của `book-10/showcase` đã thay sau khi được duyệt.
- **Ghi chú lề:** ba gói có cột lề (`alevel-pm1`, `igcse-math`, `university-physics`) tự tránh đè nhau và tự sang trang khi cột lề hết chỗ.
- **Còn lại:** khối của `alevel-pm1` và trang tóm tắt của nó không ngắt trang được, như gói gốc.

### Kết quả S-D2

- **Bốn gói nối với lõi:** `vnolympiad` (`style=olympiad`), `olympiadbook` (`contest`), `vnthptbook` (`thpt`), `vnsolmanual` (`solution-manual`), mỗi gói một adapter `*-tsbook.sty`, một theme cho hình compute và `examples/unified-demo`. Tổng cộng 13 trên 14 gói đã nối.
- **Đề thi:** mỗi gói dùng đúng khung đầu đề và bảng đáp án của mình; `vnthptbook` có ô Đ/S và ô điền đáp số, `vnsolmanual` có tab lề mã đề và ma trận đáp án.
- **Phần gói gốc không có:** `vnsolmanual` không có bìa và chương, `vnolympiad` và `vnsolmanual` dùng lớp `article`. Adapter dựng các trang ấy từ dải tên, nhãn và khung sẵn có của gói.
- **Đầu đề không nằm trơ cuối trang:** ngay dưới đầu đề, bốn adapter không mở chỗ ngắt trang.
- **Kiểm lõi chạy song song:** `conform.py run --shard i/n`, CI chia năm phần; cả lượt CI còn khoảng 3 phút thay vì 8.
- **Còn lại:** `contest` và `thpt` chỉ có khổ của gói gốc, xin khổ khác thì cảnh báo và dùng khổ mặc định.

### Kết quả S-D3

- **`cornellnote` nối với lõi (`style=cornell`):** adapter `cn-tsbook.sty`, theme `cornell` cho hình compute (cả bản `classicbw`) và `examples/unified-demo`. Đủ 14/14 gói.
- **Mức Ghi chép dùng đúng vùng của trang:** `BookCue`, mức độ câu hỏi và hình lề nằm ở cột gợi nhớ; `BookSummary` đầu tiên của chương nằm trong vùng tóm tắt chân trang, dài quá thì thành khung rộng cả trang.
- **Trang ngăn chương:** lộ trình tự lấy từ các mục, bảng tự đánh giá lấy từ `BookObjectives` đứng ngay sau tên chương.
- **Đề thi:** là trang kiểm tra nhanh của gói; có phiếu trả lời khi đề không quá 10 câu chọn, 2 câu đúng sai và 4 câu ngắn.
- **Sửa ở gói gốc, ảnh chuẩn không đổi:** chỗ thay nhãn `\cn@tx`, khổ `paper=a5`, lỗi chia cho 0 khi trang ngăn chỉ có một mục.
- **Còn lại:** đáp số ngắn dài quá bốn ô không được điền vào phiếu trả lời của bản giáo viên.

### Kết quả S-E1

- **Tên chung ở gói gốc:** cả 14 gói nhận `mode`, `output`, `theme`, `locale`, `paper`, `fonts`, `draft` khi nạp. Tên cũ vẫn chạy; ảnh chuẩn của 14 gói không đổi.
- **Khai một nơi:** `[options]` trong `package.toml` xếp loại đủ 17 giá trị chung (có sẵn, đổi sang tên gốc, không có). `check.py options` sinh `src/modules/<gói>-options.sty`, tệp này sửa danh sách tùy chọn trước khi gói đọc. Bộ đọc cũ (`kvoptions`, `pgfkeys`, `\DeclareOption`) giữ nguyên, chưa viết lại bằng `l3keys`.
- **Không có thì nói rõ:** giá trị gói không hỗ trợ được cảnh báo rồi bỏ qua, cùng một câu ở mọi gói.
- **Adapter gọn hơn:** `tsstyle` chỉ liệt kê `forward={...}`; bỏ các đoạn đổi tên và cảnh báo khổ giấy riêng của từng adapter.
- **Thêm ở gói gốc:** `vnolympiad` có `paper=a4|a5|b5|letter`, `igcsemath` có `fonts=free`; trước đây chỉ dùng được qua lõi.
- **Kiểm:** CI nạp từng gói với từng giá trị chung (238 lần), so cảnh báo với bảng và đo khổ giấy của PDF. Lỗi mã `O1`, `O2` ở T0 bắt bảng thiếu hoặc tệp sinh cũ.
- **Đổi hành vi qua lõi:** `style=cornell, output=print` nay ra bản đen trắng, đúng nghĩa khóa `print` của gói.
- **Còn lại:** lệnh cài đặt trong văn bản (`\smsetup`, `\olympsetup`, `\CornellSetup`) vẫn chỉ nhận tên của gói. `fonts=licensed` chỉ kiểm được tới bước báo thiếu phông.

### Kết quả S-E2

- **Tách mô-đun:** `stewartvn` (13), `vnsolmanual` (12), `olympiadbook` (10), `vnolympiad` (10), `cornellnote` (13); `pearson-cp1` nạp 8 mô-đun `cp-*` đã có thay vì giữ bản chép. Tệp vào chỉ còn đọc tùy chọn và danh sách nạp.
- **Cắt nguyên văn:** không sửa dòng mã nào; ghép các mô-đun lại trùng từng ký tự với bản cũ. Ảnh 14 gói (69 tài liệu, 769 trang), tên lệnh và chữ ký qua lõi không đổi.
- **Thư mục kiểm:** `tests/visual`, `neg`, `edge`, `testfiles` vào `tests/cases/`; `golden`, `ui-*` vào `tests/expected/`; `common` vào `tests/fixtures/`. Hình của `book-08` từ `src/figures/` sang `examples/figures/`. Nợ còn 9 mục, đều là README khung mẫu (S-F1).
- **Đã xóa 58 tệp:** 10 PDF thử trong `src/` của `book-08`, `tests/out/trial-chapter.pdf` của `book-12`, 45 tệp `.vndata`/`.vnsol` ngoài `reviews/` của `book-04` (515 tệp trong `reviews/` giữ làm bằng chứng, T0 bỏ qua), hai kịch bản đã hết việc (`build-sty.ps1`, `reorganize_source.py`).
- **Có từ trước, chưa sửa:** nhiều kịch bản kiểm cục bộ của `book-02`, `03`, `05`, `06`, `08` vẫn tìm tệp theo cách xếp thư mục cũ nên không chạy được. CI không dùng chúng.

### Kết quả S-F1

- **Khung mẫu chạy được:** `_template-book-project` nay là một gói nhỏ hoàn chỉnh: tùy chọn chung, hai theme, bốn khổ giấy, khối nội dung, adapter, theme compute, tài liệu mẫu.
- **`tools/new_style.py`:** chép khung, điền tên, chọn số thứ tự, từ chối tên trùng hoặc sai, thêm dòng vào bảng gói. Gói tạo ra đạt ngay T0.
- **Khung được kiểm ở mỗi lượt CI:** `conform.py` tạo một gói từ khung rồi cho qua đủ văn bản, 17 tùy chọn chung và tài liệu mẫu của nó. Gói mới còn cần chốt ảnh chuẩn (`build.py bless`) sau khi người xem duyệt hình.
- **Tài liệu:** thêm `TeX-Style Library/README.md` (bảng gói, tra cứu, cách tạo gói mới); viết 9 README còn là khung; sửa liên kết hỏng ở README của `vnsolmanual`.
- **Nợ cũ:** hết, `tools/debt.toml` trống.
- **Hoãn:** đồng bộ `TeX-Docs-v2`, vì kho này còn phát triển độc lập tiếp. Khung chỉ tạo gói `.sty` trên lớp `book`, chưa có mẫu cho `.cls`.

## 11. Rủi ro

| Rủi ro | Cách xử lý |
| :--- | :--- |
| Bố cục quá khác nhau (Cornell hai cột, đề thi) | cam kết giữ nội dung, số và tham chiếu; không cam kết số trang hay vị trí ngắt trang |
| Văn bản dùng lệnh riêng của gói | công cụ liệt kê đúng dòng không chuyển được |
| Gói tự giữ bộ đếm sâu bên trong | adapter đồng bộ bộ đếm, chữ ký ngữ nghĩa phát hiện sai |
| Phông thương mại không có trên CI | bản kiểm định luôn dùng `fonts=free` |
| Hỏng tài liệu cũ hoặc phai nét thiết kế | API gốc giữ nguyên, so ảnh từng trang với ảnh chuẩn |

## 12. Điều cần bạn quyết

1. **Engine chuẩn.** Đề xuất: **LuaLaTeX** cho toàn bộ. `stewartvn` là gói duy nhất cố định cho pdfLaTeX, sẽ thêm nhánh LuaLaTeX và giữ nhánh cũ; phông hai nhánh có thể khác nhẹ nên bạn duyệt ảnh trước. Gói compute hỗ trợ cả hai nên không ảnh hưởng.
2. **Vị trí thư mục.** Đề xuất: **giữ `Book/<nhóm>/book-XX-...`**, định danh ngắn nằm trong `package.toml`. Đổi sang `styles/<id>/` gọn hơn nhưng làm khó việc hợp nhất về `TeX-Docs-v2`.

Nếu không có ý kiến khác, giai đoạn A làm theo hai đề xuất trên. Giai đoạn A không đụng tới giao diện của gói nào.
