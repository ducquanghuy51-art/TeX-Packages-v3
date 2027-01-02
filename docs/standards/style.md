# Chuẩn gói kiểu sách

Áp dụng cho `TeX-Style Library/`. Mã trong ngoặc như (P1) là luật mà `tools/check.py` kiểm, xem [mục 10](#10-luật-và-chỗ-kiểm).

## 1. Máy biên dịch: chỉ LuaLaTeX

- Mọi gói dừng ngay với một thông báo nếu chạy bằng máy khác. Chỗ kiểm duy nhất là `core/modules/tsengine.sty`, do `tsoptions.sty` và `tsbook.cls` nạp.
- Trong `src/` không rẽ nhánh theo máy, không nạp `iftex`, `inputenc` (M3). `.latexmkrc` có `$pdf_mode = 4`.
- Phông khai bằng `fontspec`. Không dùng mã phông `T5`. Phông công thức kiểu cũ (`mathptmx` ở `university-01-stewart`) vẫn dùng được trên LuaLaTeX.
- Thứ tự khai phông: `fontspec` → phông chữ (`\setmainfont`, `\setsansfont`, `\setmonofont`, `\newfontfamily`) → `unicode-math` → `\setmathfont` (M4). Nạp `unicode-math` trước thì `fontspec` nạp thêm một bộ phông chữ cho toán, chậm vô ích.
- Gói có `\mathrm`, `\mathsf`, `\mathtt` theo phông chữ của mình thì khai bằng `\ts@setmainfont`, `\ts@setsansfont`, `\ts@setmonofont` (`core/modules/tsfonts.sty`): bộ phông cho công thức chỉ nạp khi có công thức dùng.
- Mỗi gói chỉ đặt phông toán toàn bộ (`\setmathfont` không có `range`) một lần cho mỗi `version`: mỗi lần đặt phải lập lại cả bảng ký hiệu. Đo bằng thẻ `[bench]` trong lời commit.
- Lý do không giữ ba máy: 13 trong 14 gói vốn đã khai LuaLaTeX là máy chính, và mỗi máy thêm một nhánh phông, một bộ ngắt dòng, một bộ ảnh phải duyệt.

Gói tính toán vẫn chạy trên cả ba máy, xem [compute.md](compute.md).

## 2. Ai quyết định gì

| Phần | Quyết định | Nơi |
| :--- | :--- | :--- |
| Người viết | nội dung | văn bản dùng `Book*` |
| Lõi `tsbook` | số, nhãn, tham chiếu, ngôn ngữ, lời giải nào được in | `core/` |
| Adapter | nối lệnh `Book*` với khối của gói | `src/modules/<tiền tố>-tsbook.sty` |
| Gói | khung, màu, phông, vị trí | `src/` |
| Theme hình | màu, nét cho hình của gói tính toán | `src/def/tctheme-<id>.code.tex` |

Cùng một văn bản thì mọi kiểu phải cho **cùng số, nhãn, tham chiếu**. Khung hay không khung, ở lề hay trong bài là nét riêng, không phải lỗi. Bản học sinh lộ đáp án là lỗi.

## 3. Thư mục một gói

```text
Book/<loại>/<loại>-<số>-<đặc điểm>/
├── package.toml  README.md  CHANGELOG.md  .latexmkrc  .gitignore  .gitattributes
├── src/
│   ├── <id>.cls hoặc <id>.sty      điểm vào, trùng tên gói
│   ├── modules/<tiền tố>-*.sty
│   ├── def/tsstyle-<id>.def        cách tsbook nạp gói
│   ├── def/tctheme-<id>.code.tex   theme cho hình
│   └── lua/  assets/               khi cần
├── docs/api-reference.md  api-map.json (máy sinh)
├── design/                         đặc tả, số đo; có thể không có
├── examples/showcase.tex           dùng đủ phần riêng của gói
└── tests/cases/  tests/expected/baseline/
```

- Loại: `university`, `school`, `exam`, `solution`, `topic`, `notebook`. Số không dùng lại. Không thêm mục khác (S1–S5).
- **Tiền tố** 2–6 chữ thường, khai ở `prefix`, không trùng gói khác. Mọi tệp, lệnh, môi trường, màu, bộ đếm bắt đầu bằng tiền tố (P1). Tên nội bộ: `\<tiền tố>@…`.

## 4. `package.toml`

`id`, `number`, `created`, `prefix`, `kind` (`class` hoặc `package`), `base`, `meaning`, `profiles`, `[theme]`, `[baseline]` (M1).

- `[theme] color`: `static` (một bảng màu), `theme` (nhiều theme, khai đủ ở `names`), `chapter` (màu đổi theo chương) (M4).
- `[baseline] docs`: tài liệu được so ảnh; phải có `examples/showcase.tex`. `exempt`: lệnh không vẽ gì, ghi kèm lý do (B1, B2). Ba văn bản chung có đủ mọi lệnh `Book*` luôn được so thêm, không phải khai; bản chuẩn của chúng là `book--*.pdf`.

## 5. Tùy chọn chung

Bảy tùy chọn mọi gói đều nhận: `mode`, `output`, `theme`, `locale`, `paper`, `fonts`, `draft`. Khai ở **một** chỗ, tệp điểm vào; giá trị đầu là mặc định:

```latex
\RequirePackage{tsoptions}
\BookPackageOptions{mode={student,teacher}, output={screen}, theme={navy,crimson},
  locale={vi}, paper={a4,b5}, fonts={free}, draft={false}}
\BookIfPackageOptionTF{mode}{teacher}{…}{…}
```

- Không đặt tên thứ hai cho cùng một ý. Cùng nghĩa thì dùng tên chung.
- Chỉ khai giá trị gói thật sự làm được: CI thử từng giá trị và đo khổ giấy.
- `fonts=free` phải luôn dựng được, không cần phông mua.

## 6. Lệnh

### Lệnh chung `Book*`

Khai ở `contract.toml`, là nguồn duy nhất cho tên, khóa, mặc định. `Book*` mới chỉ nên thêm khi nhiều loại sách cần; một thay đổi ở đây chạm cả 14 kiểu.

1. Khai trong `contract.toml`; `python tools/check.py contract`. Chữ trong câu (thuật ngữ, phím) dùng `form = "inline"`: không khóa, không chữ ký. Hai nội dung đặt cạnh nhau (chữ và hình, công thức và lý do) dùng `form = "pair"`: có khóa, không chữ ký. Chỗ điền trong câu dùng `form = "field"`: có khóa, nội dung là đáp án.
2. Viết bản dự phòng trong `core/modules/tsbook-fallback.sty`: lệnh chạy được ở mọi kiểu ngay.
3. Vẽ riêng trong adapter của kiểu cần khác.
4. Dùng lệnh trong `conformance/textbook.tex`, `exam.tex` hoặc `notebook.tex`: ba văn bản này được so ảnh ở mọi kiểu (`BOOK_DOCS` trong `tools/build.py`), thiếu lệnh nào thì unit test báo; thêm ví dụ vào `TeX-Guide App/content/book/commands.tex`.

### Lệnh riêng của gói

Chỉ công khai thứ `Book*` **không có**: trục số, thẻ hoạt động, khung chấm điểm… Trùng nghĩa với `Book*` thì để nội bộ. Mỗi tên công khai phải có đủ ba nơi, và nơi thứ tư khi kiểu đó đã có tệp ví dụ web:

| Nơi | Kiểm |
| :--- | :--- |
| `docs/api-reference.md` | P2 |
| một tài liệu trong `[baseline] docs`, thường là `examples/showcase.tex` | B2 |
| `docs/api-map.json` (máy sinh) | A1 |
| `TeX-Guide App/content/book/styles/<kiểu>.tex`: nghĩa, đối số, khóa, mỗi giá trị của khóa một hình | `guide.py check` |

Lệnh riêng phải đứng được giữa văn bản tự chảy: không dính khối bên cạnh, không để tên mục ở cuối trang, nhãn đổi theo `locale`.

## 7. Adapter

```latex
\BookSyncCounter{example}{demoexample}
\BookDeclareRenderer{example}{\begin{demoexample}{\BookValue{title}}}{\end{demoexample}}
\BookDeclareRenderer[ignores={title}]{note}{\demonote{#1}}
\BookDeclareText{vi}{example}{VÍ DỤ}
```

- Không tự đếm số: lấy `\BookValue{number}` của lõi.
- Không tự quyết in lời giải: lõi lo theo `mode`, `solutions`, `answers`.
- Bỏ qua khóa nào thì khai ở `ignores`, không lờ đi.
- Thành phần chưa khai dùng bản dự phòng; log liệt kê các thành phần đó.
- Mọi hàm của adapter: [`core/README.md`](../../TeX-Style%20Library/core/README.md).

## 8. Màu, số đo, hình

- Màu và số đo khai một chỗ trong gói (tệp `design`, `tokens`, `colors` hoặc `metrics` tùy gói); nơi khác gọi tên.
- Theme hình trỏ tới màu của sách bằng `{named}{<tên màu>}`, không chép mã màu. Nhờ vậy đổi `theme=` hay đổi chương thì hình đổi theo.
- Kiểu sách (`src/`) không gọi lệnh của gói tính toán; `tsbook` chỉ chọn theme theo tên.
- Hình mà gói tính toán vẽ được, như bảng biến thiên, thì không tạo lệnh riêng: văn bản gọi thẳng `\Calc…`, gói chỉ khai nét ở `tctheme-<id>`. Trang mẫu và bài thử được nạp gói tính toán; `build.py` tự đưa thư viện vào.
- Hình mẫu và phân loại mọi theme: [design-002](../design/design-002_draw-themes.md), do máy sinh. Sửa `tctheme-<id>` xong thì chạy `python "TeX-Guide App/tools/theme_page.py"`.

## 9. Quy trình

### Tạo gói mới

```bash
python tools/new_style.py notebook so-tay-ly --prefix stl --meaning "Sổ tay Vật lý"
```

Gói tạo ra chạy được ngay. Thứ tự làm: màu, khổ giấy, phông → khối nội dung → adapter → lệnh riêng → `showcase.tex` → duyệt ảnh. Web tự nhận gói mới.

### Sửa gói

1. Tra `docs/api-map.json` để tới đúng dòng.
2. Sửa `src/`, rồi `python tools/check.py api-map` và `python tools/check.py fast`.
3. Ghi `CHANGELOG.md`, mục `[Unreleased]`.
4. Đẩy lên nhánh, đọc CI. Không biên dịch ở máy.

### Ảnh khác bản chuẩn

Ngoài ý muốn thì sửa mã. Có chủ ý thì gửi chủ dự án ảnh cũ và mới; được duyệt mới chạy:

```bash
python tools/build.py bless <thư mục kết quả> --only book-01
```

Bản chuẩn hoàn toàn mới cũng phải xem ảnh từng trang trước khi chốt.

| Lời ghi trong commit | Việc |
| :--- | :--- |
| `[fresh]` | dựng lại hết, bỏ kết quả nhớ của lần trước |
| `[bench]` | đo thời gian nạp và dựng |

## 10. Luật và chỗ kiểm

| Mã | Luật |
| :--- | :--- |
| S1–S5 | tên và vị trí thư mục; tệp bắt buộc; không thừa mục; không có tệp sinh khi biên dịch |
| M1, M2, M4 | `package.toml` đủ, đúng; điểm vào trùng tên gói; mục theme đúng |
| M3 | chỉ LuaLaTeX |
| P1, P2 | tiền tố; tên công khai có tài liệu |
| B1, B2 | tài liệu chuẩn khai đúng; mọi lệnh có tài liệu đều được dựng |
| A1 | bản đồ lệnh không cũ |
| O1 | tùy chọn chung khai đúng và khớp theme |
| C1–C4 | hợp đồng `Book*` hợp lệ; tệp sinh không cũ; nhãn đủ mọi ngôn ngữ; mã lõi dùng expl3 |

| Phép kiểm trên CI (`ts-style.yml`) | Bắt được gì |
| :--- | :--- |
| `build.py run` | trang khác bản chuẩn, lỗi biên dịch |
| `conform.py run` | số, nhãn, tham chiếu khác nhau giữa các kiểu; lộ đáp án; tùy chọn không có tác dụng; máy khác không bị từ chối đúng cách; khung mẫu hỏng |

**Chỉ người kiểm được:** chữ đè nhau, khối vỡ xấu ở văn bản thật dài hơn trang mẫu, thẩm mỹ của trang mới.

## 11. Lỗi đã gặp

| Lỗi | Cách tránh |
| :--- | :--- |
| Mỗi gói tự đếm, cùng văn bản ra số khác nhau | lấy số của lõi |
| Khóa gói nhận nhưng không làm gì | khai `ignores` hoặc bỏ giá trị |
| Gói chạy máy này, hỏng máy kia | chỉ một máy, một chỗ kiểm |
| Tên lệnh trùng gói ngoài | tiền tố |
| Chép riêng gói sang nơi khác thì thiếu tệp | chép kèm `tsengine.sty`, `tsoptions.sty` trong `core/modules/`; dùng `Book*` thì cần cả `core/` |
