# Plan 024 · Lệnh dùng chung mới rút từ lệnh riêng

> **Ngày:** 2027-01-02 · **Trạng thái:** chủ dự án duyệt làm song song; C-0 đến C-4 đã viết, chờ CI và duyệt ảnh; C-5 chưa làm.
> **Yêu cầu:** chuẩn hóa 22 mục ở bảng "Có thể thành lệnh dùng chung" của trang `#/kieu-sach/lenh-rieng`.
> **Liên quan:** `review-023` (khuôn đã làm với 5 lệnh trước), `docs/standards/style.md` mục 6.

## 1. Kết luận

22 mục đó là **nhu cầu**, không phải 22 lệnh: máy chỉ đếm số kiểu có lệnh cho cùng nhu cầu. Đọc mã và xem hình từng lệnh thì:

| Kết quả | Số mục | Việc |
| :--- | ---: | :--- |
| Cùng nghĩa ở từ ba kiểu | 9 | thành 10 lệnh `Book*` mới, bỏ 45 lệnh riêng |
| Chỉ hai kiểu cùng nghĩa | 5 | giữ riêng, thống nhất cách viết (mức 2 của review-023) |
| Khác nghĩa, hoặc việc của nơi khác | 8 | giữ nguyên |

Sau kế hoạch: 32 → 42 lệnh chung, 419 → 374 lệnh riêng. Gộp cả 22 mục là sai: ví dụ "lưới ô vuông" gồm bàn cờ, sàng số nguyên tố và lưới trang trí, một lệnh chung sẽ phải mang mọi khóa của cả ba.

## 2. Phân loại đủ 22 mục

### Thành lệnh chung (9)

| Mục | Lệnh chung | Lệnh riêng bỏ đi |
| :--- | :--- | :--- |
| Nguồn của câu hỏi | `\BookSource` | `\apmcite`, `\ibcredit`, `\igcexamsource` |
| Điểm thành phần | `\BookScore` | `\smscore`, `\vnthptscoring`, `\obscore` |
| Bài luyện tương tự | `BookSimilar` | `\stpractice`, `\smsimilar`, `obsimilarprob` |
| Mở rộng, thử thách | `BookExtend` | `cpchallenge`, `smextend`, `obextension` |
| Phương pháp, cách nghĩ | `\BookStep` | `\stsolstep`, `\ststep`, `\smstep`, `\ptstep`, `\olwalkstep`, `\igminvestigationstep` |
| Khám phá | `BookExplore` | `stdiscovery`, `apmexplore`; giá trị `invest` của `mcscallout` |
| Tiểu sử | `BookBiography` | `\stbiobox`, `\ptfrontierssidebar`, `calcetbiography` và 4 lệnh con |
| Bảng số liệu | `BookTable` | `\ibtablefloat`, `ptacademiczebratable` và 2 lệnh con, `calcettable` |
| Chỉ mục | `\BookIndex`, `\BookPrintIndex` | `\igmidx`, `\igmidxsee`, `\igmprintbookindex`; `\ibix`, `\ibixsub`, `\ibixsee`, `\ibixletter`, `\ibindexstyle`; `\mcsindexpage`, `\mcsentry`, `\mcsseealso`, `\mcsindexgap`, `\mcsindexragged` |

Ở mục "Phương pháp", thứ thật sự chung là **bước có tên**, có ở 5 kiểu. Các khung bao ngoài (`ststrategy`, `olmotivation`, `cpproblemsolving`) khác nghĩa nên vẫn riêng, và nhận `\BookStep` bên trong.

### Chỉ hai kiểu cùng nghĩa (5)

| Mục | Cặp cùng nghĩa | Lệnh khác nghĩa bị đếm chung |
| :--- | :--- | :--- |
| Dòng kết luận | `\stconclusion`, `\vnthptconclusion` | `\smconc` là kết luận một ý đúng sai |
| Hai cách giải | `smtwoways`, `cpexmethodpair`; và `\sttwocolsol`, `\igcwecell` (bài làm cạnh giải thích) | |
| Đoạn rộng | `calcetwidepar`, `igmfullwidth` | danh sách, câu dẫn, đường chấm |
| Thống kê đề | `\vnthptprintmatrix`, `smexamreport` (số câu theo mức độ) | `\obprintexamstats` là bảng tổng của nhiều đề |
| Lời cảm ơn, nguồn tư liệu | `ibcredits`, `igccredits` | danh sách người phản biện |

Khi một kiểu thứ ba cần thì nâng lên lệnh chung, không làm trước.

### Giữ nguyên (8)

| Mục | Vì sao |
| :--- | :--- |
| Tài liệu tham khảo, địa chỉ mạng | chỉ một kiểu có danh mục; `\cite`, `\url` của LaTeX đã đủ |
| Lời ghi có mũi tên | bốn cơ chế khác nhau: trong hình, dưới công thức, trong bài, ở lề |
| Hệ trục, khung đồ thị | vẽ hình là việc của TeX-Compute (`style.md` mục 8); nếu chuẩn hóa thì làm một đối tượng hệ trục trống ở FuncCompute, kế hoạch riêng |
| Lưới ô vuông, bàn cờ | như trên |
| Góc, vectơ, phương tích | ký hiệu toán của từng môn, không có gì để kiểu sách vẽ khác |
| Phân số, số âm, chữ số, đơn vị | gần như mỗi lệnh một việc; chỉ phân số có ở hai kiểu |
| Hệ phương trình, minh họa phép tính | mỗi lệnh một việc |
| Đổi cách trình bày, số đo của gói | riêng của gói theo định nghĩa |

## 3. Thiết kế 10 lệnh

Nguyên tắc: người viết khai **nghĩa**, gói quyết định màu, khung, vị trí. Khóa chỉ có khi ít nhất một gói vẽ khác theo nó. Nhãn lấy từ `locale`. Không đánh số tay: lõi đếm.

### 3.1 Hợp đồng

```toml
[component.source]
command = "BookSource"
form = "content"
level = "core"
about = "nguồn của câu hỏi hay tư liệu; đặt cuối nội dung"

[component.score]
command = "BookScore"
form = "inline"
level = "core"
about = "điểm của một bước, chỉ ghi số; số âm là mức trừ"

[component.similar]
command = "BookSimilar"
form = "environment"
level = "core"
about = "bài luyện tương tự, đặt sau ví dụ hoặc lời giải"
[component.similar.keys]
title  = { type = "text" }
answer = { type = "text", about = "đáp số để tự kiểm tra; in ở mọi bản" }

[component.extend]
command = "BookExtend"
form = "environment"
level = "core"
about = "phần mở rộng, không bắt buộc với mọi người học"
[component.extend.keys]
kind  = { type = "choice", values = ["extension", "challenge"], default = "extension" }
title = { type = "text" }

[component.step]
command = "BookStep"
form = "content"
level = "core"
about = "một bước của lời giải hay phương pháp; lõi tự đếm lại ở mỗi khối chứa nó"
[component.step.keys]
title = { type = "text" }

[component.explore]
command = "BookExplore"
form = "environment"
level = "core"
counter = "explore"
scope = "chapter"
about = "hoạt động khám phá trước khi vào kiến thức"
[component.explore.keys]
title  = { type = "text" }
number = { type = "number", default = "auto" }
label  = { type = "label" }

[component.biography]
command = "BookBiography"
form = "environment"
level = "core"
about = "tiểu sử một nhân vật; nội dung là lời giới thiệu"
[component.biography.keys]
title  = { type = "text", about = "dòng chữ trên cùng; bỏ trống thì theo ngôn ngữ" }
name   = { type = "text", about = "tên nhân vật" }
years  = { type = "text", about = "năm sinh, năm mất" }
role   = { type = "text", about = "nghề hoặc nơi công tác" }
image  = { type = "text", about = "tệp chân dung" }
credit = { type = "text", about = "nguồn của ảnh" }

[component.table]
command = "BookTable"
form = "body"
level = "core"
counter = "table"
scope = "chapter"
about = "bảng có số; nội dung là các hàng, ô ngăn bằng &, hàng ngăn bằng \\\\"
[component.table.keys]
caption = { type = "text" }
columns = { type = "text", about = "canh cột: l, c, r, X (tự xuống dòng); ví dụ l c X" }
head    = { type = "text", about = "hàng đầu, ô ngăn bằng &" }
note    = { type = "text", about = "ghi chú dưới bảng" }
number  = { type = "number", default = "auto" }
label   = { type = "label" }

[component.index]
command = "BookIndex"
form = "mark"
level = "core"
about = "ghi một mục vào chỉ mục, không in tại chỗ; mục con viết sau dấu chấm than"
[component.index.keys]
see   = { type = "text", about = "mục cần xem, thay cho số trang" }
sort  = { type = "text", about = "chữ dùng để xếp thứ tự; bỏ trống thì theo mục" }
range = { type = "choice", values = ["none", "begin", "end"], default = "none", about = "mục kéo dài nhiều trang" }

[component.printindex]
command = "BookPrintIndex"
form = "command"
level = "core"
about = "in chỉ mục"
[component.printindex.keys]
title = { type = "text" }
```

### 3.2 Cách viết

```latex
\begin{BookQuestion}[marks=1]
  Giải hệ phương trình ...
  \BookSource{Đề tham khảo 2026, câu 5}
  \begin{BookSolution}
    \BookStep[title={Cộng hai phương trình}]{Ta được $x = 2$. \BookScore{0,5}}
    \BookStep[title={Thay lại}]{Ta được $y = 1$. \BookScore{0,5}}
  \end{BookSolution}
\end{BookQuestion}

\begin{BookTable}[caption={Đơn vị dẫn xuất}, columns={l c X}, head={Đại lượng & Đơn vị & Ý nghĩa}, label=b:dv]
  Lực & N & làm vật đổi vận tốc \\
  Công suất & W & công trong một giây \\
\end{BookTable}

\begin{BookBiography}[name={Pierre de Fermat}, years={1607--1665}] ... \end{BookBiography}
Đạo hàm\BookIndex{đạo hàm!của tổng} của một tổng ...
```

### 3.3 Lõi làm gì, gói làm gì

| Lệnh | Lõi | Nét riêng phải giữ |
| :--- | :--- | :--- |
| `\BookSource` | bỏ dòng khi trống | `ib`: dấu ©; `apm`, `igc`: chữ nghiêng, sát phải |
| `\BookScore` | đọc số có phẩy hoặc chấm; cộng các mốc dương trong lời giải, lệch `marks` của câu thì cảnh báo (nay chỉ `exam-05` có) | `sm`: viên thuốc, mốc trừ màu đỏ; `vnthpt`: ô vàng, chữ "điểm"; `ob`: ở lề |
| `BookSimilar` | nhãn, đáp số | `st`: nền kem, đáp số góc phải; `sm`: đánh số trong khung mở rộng; `ob`: biểu tượng bia |
| `BookExtend` | nhãn theo `kind` | `cp`: viền tím; `sm`: thanh tiêu đề; `ob`: biểu tượng bút |
| `\BookStep` | đếm lại ở mỗi `BookSolution`, `BookExample`, `BookProof`; khung riêng của gói gọi `\BookOpenSteps` để đếm lại | `sm`: trục mốc; `st`: số và mũi tên trong `ststrategy`, chữ đậm trong lời giải; `pt`: nhãn đỏ, không số; `ol`: số trong hình tròn; `igm`: tiêu đề bước |
| `BookExplore` | số theo chương | `st`: thanh tiêu đề có biểu tượng; `apm`: nhãn có số; `mcs`: hộp có tab |
| `BookBiography` | bỏ dòng của khóa trống | `st`, `pt`: ở lề; `calcet`: khung rộng hai cột có chân dung |
| `BookTable` | số, nhãn, tham chiếu; kiểm số ô mỗi hàng khớp `columns` | `calcet`: khung kín; `ib`: nét ngang, chú thích ở lề; `pt`: hàng đầu nền xanh, hàng xen kẽ |
| `\BookIndex`, `\BookPrintIndex` | ghi mục và số trang, gộp trang liền nhau, xếp thứ tự bằng Lua ngay trong LuaLaTeX | `igm`, `mcs`, `ib`: số cột, chữ cái đầu nhóm, thụt dòng |

**Các kiểu chưa có lệnh tương ứng.** Cả 14 gói đều đã vẽ `BookConcept` và `BookNote`. Bản dự phòng của `BookExtend`, `BookExplore`, `BookSimilar`, `BookBiography` mượn khối `concept` của gói với nhãn mới, nên ra đúng nét của sách mà không phải viết 11 cách vẽ. `BookTable` dự phòng dùng nét ngang đơn giản. Kiểu nào trông chưa ổn khi duyệt ảnh thì mới viết riêng.

### 3.4 Giới hạn biết trước

- `BookTable` v1 không ngắt trang. `ptacademiczebratable` đang ngắt trang được: chỉ bỏ lệnh này khi `BookTable` ở gói đó cũng ngắt được.
- Bảng trong `university-09` nay đánh số theo mục (`1.1.1`), lệnh chung đánh theo chương như hình. Số trên trang mẫu sẽ đổi.
- Các bảng đặc thù giữ riêng: `calcetopentable`, `\ibtablepair`, `ibtable`, `igcdefinitiontable`, `mcsdatatable`, `mcsgridtable`, `\mcsaxistable`, `igmdottedtable`.
- `\igminvestigation` mở cả trang và cần chủ đề, `igmhistorycard` chỉ sống ở trang mở chủ đề: cả hai vẫn riêng.
- `\ibix…`, `\mcsentry` cho gõ số trang bằng tay. Bỏ đi thì sách phải đặt `\BookIndex` trong bài; đổi lại số trang không bao giờ sai.
- Công cụ xếp chỉ mục của `igm` ghi rõ là chưa xếp được chữ Việt. Bản ở lõi phải xếp đúng a, ă, â, b, c, d, đ, e, ê…, dấu thanh xét sau, và không cần chương trình ngoài.

## 4. Các bước

| Bước | Nội dung | Cỡ | Xong khi |
| :--- | :--- | :--- | :--- |
| C-0 | Sửa phân loại trên web (`mcscallout` vào "Khám phá", `\smconc` vào "Đúng sai") và ghi kết luận của mục 2, để bảng không còn gợi ý nhầm. Thêm văn bản chung thứ tư `conformance/enrich.tex` | nhỏ | bảng web chỉ còn 9 mục của kế hoạch này |
| C-1 | `\BookSource`, `\BookScore`, `BookSimilar`, `BookExtend` | vừa | 12 lệnh cũ không còn trong kho; ảnh được duyệt |
| C-2 | `\BookStep`, `BookExplore`, `BookBiography` | vừa | 15 lệnh cũ không còn; ảnh được duyệt |
| C-3 | `BookTable` | lớn | 5 lệnh cũ không còn; tham chiếu bảng chạy ở 14 kiểu |
| C-4 | `\BookIndex`, `\BookPrintIndex` | lớn | 13 lệnh cũ không còn; bài thử xếp chữ Việt đạt |
| C-5 | Thống nhất cách viết của các cặp ở mục 2 | nhỏ | bảng tên cũ, tên mới được duyệt trước khi sửa |

### C-5: bảng tên đề xuất (chờ duyệt, chưa sửa mã)

| Mục | Tên đang có | Đề xuất |
| :--- | :--- | :--- |
| Dòng kết luận | `\stconclusion{…}`, `\vnthptconclusion{…}` | không đổi: đã cùng đuôi, cùng chữ ký |
| Hai cách giải | `smtwoways`, `\smwaybreak`; `cpexmethodpair`, `\cpexmethodnext` | `cpexmethodpair` → `cptwoways`; `\cpexmethodnext` → `\cpwaybreak` |
| Bài làm cạnh giải thích | `\sttwocolsol`, `\igcwecell` | `\igcwecell` → `\igctwocolsol`; thứ tự đối số đã giống nhau |
| Đoạn rộng | `igmfullwidth`, `calcetwidepar` | `calcetwidepar` → `calcetfullwidth` |
| Thống kê đề | `\vnthptprintmatrix`, môi trường `smexamreport` | giữ cả hai: bản `exam-04` tự đếm, bản `solution-03` nhận số gõ tay và chia thời gian |
| Nguồn tư liệu | `ibcredits` + `\ibcreditentry`; `igccredits` + `\igccredit` | `\igccredit` → `\igccreditentry` |

Năm tên đổi, chỉ đổi tên, ảnh không đổi.

Thứ tự đi từ dễ tới khó; C-3 và C-4 độc lập nhau. Mỗi bước là một lần đẩy, một lần duyệt ảnh, một lần hỏi gộp `main`.

**Văn bản chung thứ tư.** Năm lệnh trước thêm vào `textbook.tex` nên mỗi đợt phải duyệt lại cả 14 ảnh của văn bản cũ. Lệnh mới đặt ở `enrich.tex` thì ảnh đang có không đổi, người duyệt chỉ xem phần mới. Đổi lại CI dựng thêm một tài liệu cho mỗi kiểu.

### Việc trong mỗi bước C-1 đến C-4

1. Khai `contract.toml`, `check.py contract`. C-4 thêm dạng `mark` (ghi mục, không in, không đổi khoảng cách chữ) vào `tools/contract.py` và `tsbook-components.sty`, kèm cập nhật `style.md` mục 6 và `core/README.md`.
2. Nhãn ở `tslocale-vi.def`, `tslocale-en.def`; cách vẽ dự phòng ở `tsbook-fallback.sty`.
3. Đổi lệnh cũ thành tên nội bộ `\<tiền tố>@…`, nối trong adapter; xóa tên cũ, không bí danh.
4. Sửa mọi chỗ dùng: trang mẫu, bài thử, `api-reference.md`, `CHANGELOG.md`, ví dụ web, `compare.toml`, `HUONG-DAN-AI` (máy sinh).
5. Bài thử lõi: số, nhãn, tham chiếu, chữ ký; cảnh báo của `\BookScore` có ca đúng và ca lệch; `\BookIndex` có ca chữ Việt, mục con, khoảng trang.
6. Cục bộ: `check.py fast`, unit test của hai thư mục `tools`, `guide.py check`. TeX chạy trên CI.
7. Gửi ảnh cũ và mới của gói nguồn, và 14 ảnh `book--enrich`.

Ba gói nguồn của mỗi lệnh phải giữ nguyên ảnh trang mẫu, trừ chỗ kế hoạch nói sẽ đổi. Ảnh khác ngoài ý muốn thì sửa mã, không thay bản chuẩn.

## 5. Chia việc song song

Phần lõi (hợp đồng, nhãn, dự phòng, bài thử) do một người làm trước, đẩy trong một commit. Sau đó mỗi gói nguồn là một việc độc lập vì chỉ chạm thư mục của gói đó:

| Bước | Gói nguồn |
| :--- | :--- |
| C-1 | `school-10`, `school-11`, `school-12`, `solution-03`, `exam-04`, `exam-05`, `university-01`, `school-02` |
| C-2 | `university-01`, `university-08`, `university-09`, `solution-03`, `topic-06`, `school-10`, `school-13`, `school-14` |
| C-3 | `university-08`, `university-09`, `school-11` |
| C-4 | `school-11`, `school-13`, `school-14` |

Tệp chung (`contract.toml`, `compare.toml`, ví dụ web của lệnh chung, `HUONG-DAN-AI`) chỉ người ghép sửa.

## 6. Rủi ro

| Rủi ro | Cách chặn |
| :--- | :--- |
| Sách cũ dùng lệnh riêng đã bỏ sẽ không dịch được | `CHANGELOG.md` của gói ghi bảng tên cũ, cách viết mới |
| Khối mượn `concept` trông lạc ở một số kiểu | 14 ảnh `book--enrich` được xem trước khi chốt; kiểu xấu thì viết riêng |
| `BookTable` ở dạng `body` không nhận mã nguyên văn trong ô | ghi trong tài liệu, như `BookSolution` |
| Khung `ststrategy` gom bước theo cách riêng, dễ vỡ khi đổi sang `\BookStep` | làm gói này đầu tiên trong C-2 |
| Chỉ mục cần dịch hai lần | `tsbook` cảnh báo khi dữ liệu cũ, như nhãn tham chiếu |

## 7. Điều cần chủ dự án quyết

Kế hoạch đã viết theo cột "Đề xuất".

| Câu hỏi | Đề xuất | Lựa chọn khác |
| :--- | :--- | :--- |
| Đáp số của `BookSimilar` ở bản học sinh | in ở mọi bản, đúng như cả ba gói đang làm: đây là bài tự kiểm tra | theo tùy chọn `answers`, bản học sinh giấu |
| `BookTable` nhận gì | các hàng dữ liệu, để mỗi kiểu tự kẻ | chỉ là khung số và chú thích, người viết tự đưa `tabular`: đổi kiểu sách thì nét bảng không đổi |
| Chỉ mục gõ số trang bằng tay | bỏ, chỉ còn chỉ mục tự động | giữ lệnh tay của `ib`, `mcs` |
