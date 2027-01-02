# Design 002. Theme của hình vẽ

> Tệp do máy sinh, đừng sửa tay: chạy `python "TeX-Guide App/tools/theme_page.py"`. Lời giới thiệu sửa ở `TeX-Guide App/content/themes.toml`. Hình và số đo do GitHub Actions dựng từ mã thật.
> Bản xem trên web, đổi được hình và lọc theo màu: mục *Theme của hình* trong phần *Tính toán* của TeX Guide.

## 1. Nhìn nhanh

Gói tính toán chỉ nói *vẽ trục*, *vẽ đường cong*. **Theme** quyết định trục và đường cong màu gì, dày bao nhiêu. Dùng kiểu sách thì `tsbook` tự chọn theme trùng tên; gọi `\TCTheme{name=...}` thì chọn theme khác.

| Nhóm | Số theme | Ai dùng | Nằm ở |
| :--- | :--- | :--- | :--- |
| **Theo sách** | 14 theme, 30 bản màu | `tsbook` tự chọn theo `style=` | `src/def/tctheme-<style>.code.tex` của từng gói |
| **Dùng chung, nền trắng** | `default`, `sgk-vietnam` | Tài liệu in thường, không dùng kiểu sách nào. | `TeX-Compute Library/core/src/` |
| **Dùng chung, giấy màu** | `cornell-pastel`, `handwriting-sketch` | Sổ tay, phiếu học tập. Hình có nền kem riêng, nên hợp với trang cùng màu nền. | `TeX-Compute Library/core/src/` |
| **Dùng chung, nền tối** | `chalkboard-edu` | Trình chiếu. Không dùng để in: hình là một ô tối trên giấy trắng. | `TeX-Compute Library/core/src/` |
| **Dùng chung, không có màu riêng** | `class-sync`, `bw` | Lấy màu từ nơi khác hoặc đổi màu của theme đang dùng. | `TeX-Compute Library/core/src/` |
| **Chỉ để kiểm thử** | `audit-academic`, `audit-blueprint`, `audit-chalkboard`, `audit-child`, `probe` | Dùng trong bộ chấm hình Atlas và ảnh chuẩn. Người viết tài liệu không gọi được vì gói tải về không kèm. | `TeX-Compute Library/tools/templates/`, `docs/compute-audit/` |
| **Khuôn cho gói mới** | `@id@` | Không phải theme chạy được; công cụ tạo gói chép thành theme của sách mới. | `TeX-Style Library/Book/_template-book-project/src/def/` |

Mỗi tấm hình dưới đây vẽ cùng 8 hình, theo thứ tự: Đồ thị và tiếp tuyến; Miền diện tích; Bảng biến thiên; Tam giác và đường tròn ngoại tiếp; Sơ đồ cây xác suất; Biểu đồ cột; Biểu đồ Ven; Đường đi ngắn nhất. Dải màu trên cùng theo thứ tự: màu chính, màu phụ, màu thứ ba, màu tô, màu chữ, màu trục, nét phụ, lưới, nền.

## 2. Theme của từng kiểu sách

### 01 Stewart

Đường cong đỏ sậm, đường phụ xanh dương. Bảng biến thiên có nét riêng: tiêu đề nền xám, cực trị viền xanh, mũi tên đỏ.

`style=university-01-stewart` · đổi màu theo khóa theme= · có nét riêng cho từng loại hình · [tệp theme](../../TeX-Style%20Library/Book/university/university-01-stewart/src/def/tctheme-university-01-stewart.code.tex)

*Chưa có hình: đẩy nhánh, chờ CI rồi chạy `theme_page.py --take <nhánh>`.*

4 bản màu, từ trái sang phải: stewart, cambridge, oxford, monochrome.

*Chưa có hình: đẩy nhánh, chờ CI rồi chạy `theme_page.py --take <nhánh>`.*

### 02 Pearson Pure

Xanh ngọc đậm, cam và tím của sách Pearson; độ dày nét lấy từ số đo đường kẻ của sách.

`style=school-02-pearson-pure` · một bảng màu · màu và nét cơ bản · [tệp theme](../../TeX-Style%20Library/Book/school/school-02-pearson-pure/src/def/tctheme-school-02-pearson-pure.code.tex)

*Chưa có hình: đẩy nhánh, chờ CI rồi chạy `theme_page.py --take <nhánh>`.*

### 03 Lời giải THPT

Khai nhiều nét riêng nhất: nhánh tăng và nhánh giảm khác màu, bảng biến thiên bo góc, cực trị khoanh tròn.

`style=solution-03-thpt` · đổi màu theo khóa theme= · có nét riêng cho từng loại hình · [tệp theme](../../TeX-Style%20Library/Book/solution/solution-03-thpt/src/def/tctheme-solution-03-thpt.code.tex)

*Chưa có hình: đẩy nhánh, chờ CI rồi chạy `theme_page.py --take <nhánh>`.*

4 bản màu, từ trái sang phải: aops, zkai, cambridge, monochrome.

*Chưa có hình: đẩy nhánh, chờ CI rồi chạy `theme_page.py --take <nhánh>`.*

### 04 Luyện thi THPT

Xanh mực và vàng đồng; hai màu đầu cùng họ xanh nên hình nhã, ít tương phản.

`style=exam-04-thpt` · đổi màu theo khóa theme= · màu và nét cơ bản · [tệp theme](../../TeX-Style%20Library/Book/exam/exam-04-thpt/src/def/tctheme-exam-04-thpt.code.tex)

*Chưa có hình: đẩy nhánh, chờ CI rồi chạy `theme_page.py --take <nhánh>`.*

4 bản màu, từ trái sang phải: ocean, crimson, forest, monochrome.

*Chưa có hình: đẩy nhánh, chờ CI rồi chạy `theme_page.py --take <nhánh>`.*

### 05 Đề Olympic

Sách chỉ có hai màu, nên màu thứ ba pha từ hai màu ấy.

`style=exam-05-olympiad` · đổi màu theo khóa theme= · màu và nét cơ bản · [tệp theme](../../TeX-Style%20Library/Book/exam/exam-05-olympiad/src/def/tctheme-exam-05-olympiad.code.tex)

*Chưa có hình: đẩy nhánh, chờ CI rồi chạy `theme_page.py --take <nhánh>`.*

4 bản màu, từ trái sang phải: navy, crimson, emerald, monochrome.

*Chưa có hình: đẩy nhánh, chờ CI rồi chạy `theme_page.py --take <nhánh>`.*

### 06 Chuyên đề Olympic

Bộ nét hình học riêng: đường tròn đỏ mảnh, dấu góc mảnh, chấm điểm nhỏ viền trắng, chữ trên hình màu đen.

`style=topic-06-olympiad` · đổi màu theo khóa theme= · có nét riêng cho từng loại hình · [tệp theme](../../TeX-Style%20Library/Book/topic/topic-06-olympiad/src/def/tctheme-topic-06-olympiad.code.tex)

*Chưa có hình: đẩy nhánh, chờ CI rồi chạy `theme_page.py --take <nhánh>`.*

4 bản màu, từ trái sang phải: egmo, springer, aops, classicbw.

*Chưa có hình: đẩy nhánh, chờ CI rồi chạy `theme_page.py --take <nhánh>`.*

### 07 Cornell

Đường cong chàm trên nét than, nét đậm chỉ hơn nét thường một chút. Bảng biến thiên kẻ mảnh, dấu màu chàm.

`style=notebook-07-cornell` · đổi màu theo khóa theme= · có nét riêng cho từng loại hình · [tệp theme](../../TeX-Style%20Library/Book/notebook/notebook-07-cornell/src/def/tctheme-notebook-07-cornell.code.tex)

*Chưa có hình: đẩy nhánh, chờ CI rồi chạy `theme_page.py --take <nhánh>`.*

2 bản màu, từ trái sang phải: obsidian, classicbw.

*Chưa có hình: đẩy nhánh, chờ CI rồi chạy `theme_page.py --take <nhánh>`.*

### 08 Vật lý đại học

Theo bộ véctơ của sách Vật lý: độ dày nét và đầu mũi tên lấy từ số đo véctơ.

`style=university-08-physics` · một bảng màu · màu và nét cơ bản · [tệp theme](../../TeX-Style%20Library/Book/university/university-08-physics/src/def/tctheme-university-08-physics.code.tex)

*Chưa có hình: đẩy nhánh, chờ CI rồi chạy `theme_page.py --take <nhánh>`.*

### 09 Giải tích

Đường cong xanh da trời sáng, chữ không chân nhỏ, hình rộng 7 cm.

`style=university-09-calculus` · một bảng màu · màu và nét cơ bản · [tệp theme](../../TeX-Style%20Library/Book/university/university-09-calculus/src/def/tctheme-university-09-calculus.code.tex)

*Chưa có hình: đẩy nhánh, chờ CI rồi chạy `theme_page.py --take <nhánh>`.*

### 10 A Level

Xanh ngọc nhạt, góc nhọn không bo; mọi nét dày bằng nhau, hình rộng 9 cm.

`style=school-10-alevel-pure` · một bảng màu · màu và nét cơ bản · [tệp theme](../../TeX-Style%20Library/Book/school/school-10-alevel-pure/src/def/tctheme-school-10-alevel-pure.code.tex)

*Chưa có hình: đẩy nhánh, chờ CI rồi chạy `theme_page.py --take <nhánh>`.*

### 11 IB Physics

Giống đồ thị trên giấy kẻ của sách: đường số liệu đỏ, đường khớp xanh.

`style=school-11-ib-physics` · đổi màu theo chương · màu và nét cơ bản · [tệp theme](../../TeX-Style%20Library/Book/school/school-11-ib-physics/src/def/tctheme-school-11-ib-physics.code.tex)

*Chưa có hình: đẩy nhánh, chờ CI rồi chạy `theme_page.py --take <nhánh>`.*

### 12 IGCSE

Màu chính là màu của chương đang mở; lưới và chấm điểm theo đồ thị của sách.

`style=school-12-igcse-math` · đổi màu theo chương · màu và nét cơ bản · [tệp theme](../../TeX-Style%20Library/Book/school/school-12-igcse-math/src/def/tctheme-school-12-igcse-math.code.tex)

*Chưa có hình: đẩy nhánh, chờ CI rồi chạy `theme_page.py --take <nhánh>`.*

### 13 Secondary

Màu chính là màu nhấn của chương đang mở, các màu khác giữ nguyên.

`style=school-13-secondary-math` · đổi màu theo chương · màu và nét cơ bản · [tệp theme](../../TeX-Style%20Library/Book/school/school-13-secondary-math/src/def/tctheme-school-13-secondary-math.code.tex)

*Chưa có hình: đẩy nhánh, chờ CI rồi chạy `theme_page.py --take <nhánh>`.*

### 14 IGCSE Topics

Màu chính là màu của chủ đề đang mở, đổi qua chín màu.

`style=school-14-igcse-topics` · đổi màu theo chương · màu và nét cơ bản · [tệp theme](../../TeX-Style%20Library/Book/school/school-14-igcse-topics/src/def/tctheme-school-14-igcse-topics.code.tex)

*Chưa có hình: đẩy nhánh, chờ CI rồi chạy `theme_page.py --take <nhánh>`.*

### Bảng màu

Mã HTML đo từ bản mặc định; sách đổi màu theo chương thì đo ở chương 1.

| Theme | Chính | Phụ | Thứ ba | Tô | Chữ | Trục | Nét phụ | Lưới | Nền |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| 01 Stewart | chưa đo | chưa đo | chưa đo | chưa đo | chưa đo | chưa đo | chưa đo | chưa đo | chưa đo |
| 02 Pearson Pure | chưa đo | chưa đo | chưa đo | chưa đo | chưa đo | chưa đo | chưa đo | chưa đo | chưa đo |
| 03 Lời giải THPT | chưa đo | chưa đo | chưa đo | chưa đo | chưa đo | chưa đo | chưa đo | chưa đo | chưa đo |
| 04 Luyện thi THPT | chưa đo | chưa đo | chưa đo | chưa đo | chưa đo | chưa đo | chưa đo | chưa đo | chưa đo |
| 05 Đề Olympic | chưa đo | chưa đo | chưa đo | chưa đo | chưa đo | chưa đo | chưa đo | chưa đo | chưa đo |
| 06 Chuyên đề Olympic | chưa đo | chưa đo | chưa đo | chưa đo | chưa đo | chưa đo | chưa đo | chưa đo | chưa đo |
| 07 Cornell | chưa đo | chưa đo | chưa đo | chưa đo | chưa đo | chưa đo | chưa đo | chưa đo | chưa đo |
| 08 Vật lý đại học | chưa đo | chưa đo | chưa đo | chưa đo | chưa đo | chưa đo | chưa đo | chưa đo | chưa đo |
| 09 Giải tích | chưa đo | chưa đo | chưa đo | chưa đo | chưa đo | chưa đo | chưa đo | chưa đo | chưa đo |
| 10 A Level | chưa đo | chưa đo | chưa đo | chưa đo | chưa đo | chưa đo | chưa đo | chưa đo | chưa đo |
| 11 IB Physics | chưa đo | chưa đo | chưa đo | chưa đo | chưa đo | chưa đo | chưa đo | chưa đo | chưa đo |
| 12 IGCSE | chưa đo | chưa đo | chưa đo | chưa đo | chưa đo | chưa đo | chưa đo | chưa đo | chưa đo |
| 13 Secondary | chưa đo | chưa đo | chưa đo | chưa đo | chưa đo | chưa đo | chưa đo | chưa đo | chưa đo |
| 14 IGCSE Topics | chưa đo | chưa đo | chưa đo | chưa đo | chưa đo | chưa đo | chưa đo | chưa đo | chưa đo |

### Nét và chữ

Độ dày nét và bán kính chấm điểm tính bằng pt.

## 3. Theme ngoài sách

### Dùng chung, nền trắng

Tài liệu in thường, không dùng kiểu sách nào.

**`default`** ([mã nguồn](../../TeX-Compute%20Library/core/src/tctheme-default.dtx)). Theme gốc: khai đủ mọi token và vai trò. Theme nào không khai một mục thì lấy mục đó ở đây.

*Chưa có hình: đẩy nhánh, chờ CI rồi chạy `theme_page.py --take <nhánh>`.*

**`sgk-vietnam`** ([mã nguồn](../../TeX-Compute%20Library/core/src/tctheme-sgk-vietnam.dtx)). Kiểu sách giáo khoa: xanh và đỏ tươi hơn theme gốc, đường cong đậm hơn một chút.

*Chưa có hình: đẩy nhánh, chờ CI rồi chạy `theme_page.py --take <nhánh>`.*

### Dùng chung, giấy màu

Sổ tay, phiếu học tập. Hình có nền kem riêng, nên hợp với trang cùng màu nền.

**`cornell-pastel`** ([mã nguồn](../../TeX-Compute%20Library/core/src/tctheme-cornell-pastel.dtx)). Màu dịu trên giấy kem. Khác với theme của sổ Cornell số 07: hai theme không dùng chung màu nào.

*Chưa có hình: đẩy nhánh, chờ CI rồi chạy `theme_page.py --take <nhánh>`.*

**`handwriting-sketch`** ([mã nguồn](../../TeX-Compute%20Library/core/src/tctheme-handwriting-sketch.dtx)). Bút mực trên giấy kem: nét dày, đầu nét tròn.

*Chưa có hình: đẩy nhánh, chờ CI rồi chạy `theme_page.py --take <nhánh>`.*

### Dùng chung, nền tối

Trình chiếu. Không dùng để in: hình là một ô tối trên giấy trắng.

**`chalkboard-edu`** ([mã nguồn](../../TeX-Compute%20Library/core/src/tctheme-chalkboard-edu.dtx)). Phấn sáng trên bảng xanh đậm.

*Chưa có hình: đẩy nhánh, chờ CI rồi chạy `theme_page.py --take <nhánh>`.*

### Dùng chung, không có màu riêng

Lấy màu từ nơi khác hoặc đổi màu của theme đang dùng.

**`class-sync`** ([mã nguồn](../../TeX-Compute%20Library/core/src/tctheme-class-sync.dtx)). Không có bảng màu: dùng các màu tcPrimary, tcSecondary... do tài liệu đặt; màu nào chưa đặt thì lấy của theme gốc. Hình minh họa đặt ba màu tím, cam, lục.

*Chưa có hình: đẩy nhánh, chờ CI rồi chạy `theme_page.py --take <nhánh>`.*

**`bw`** ([mã nguồn](../../TeX-Compute%20Library/core/src/tccore-theme.dtx)). Là chế độ mode=bw, không phải theme: đổi mọi màu của theme đang chọn sang xám và thêm nét đứt ở chỗ dễ lẫn. Hình minh họa đổi từ theme gốc.

*Chưa có hình: đẩy nhánh, chờ CI rồi chạy `theme_page.py --take <nhánh>`.*

### Chỉ để kiểm thử

Dùng trong bộ chấm hình Atlas và ảnh chuẩn. Người viết tài liệu không gọi được vì gói tải về không kèm.

**`audit-academic`** ([mã nguồn](../compute-audit/audit-themes.tex)). Nền trắng, kiểu bài báo.

*Chưa có hình: đẩy nhánh, chờ CI rồi chạy `theme_page.py --take <nhánh>`.*

**`audit-blueprint`** ([mã nguồn](../compute-audit/audit-themes.tex)). Nền xanh rất nhạt, kiểu bản vẽ kỹ thuật.

*Chưa có hình: đẩy nhánh, chờ CI rồi chạy `theme_page.py --take <nhánh>`.*

**`audit-chalkboard`** ([mã nguồn](../compute-audit/audit-themes.tex)). Nền tối, để bắt lỗi chữ đen trên nền tối.

*Chưa có hình: đẩy nhánh, chờ CI rồi chạy `theme_page.py --take <nhánh>`.*

**`audit-child`** ([mã nguồn](../compute-audit/00-core-and-themes.tex)). Theme con của audit-academic, chỉ để thử thừa kế.

**`probe`** ([mã nguồn](../../TeX-Compute%20Library/tools/templates/tctheme-probe.code.tex)). Màu chói, nét rất dày: lộ ra chỗ nào trong mã vẽ không đi qua theme.

### Khuôn cho gói mới

Không phải theme chạy được; công cụ tạo gói chép thành theme của sách mới.

**`@id@`** ([mã nguồn](../../TeX-Style%20Library/Book/_template-book-project/src/def/tctheme-%40id%40.code.tex)). Khuôn mà tools/new_style.py dùng: chỉ nối màu chính, màu tô và bề rộng hình.

### Bảng màu

| Theme | Chính | Phụ | Thứ ba | Tô | Chữ | Trục | Nét phụ | Lưới | Nền |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `default` | chưa đo | chưa đo | chưa đo | chưa đo | chưa đo | chưa đo | chưa đo | chưa đo | chưa đo |
| `sgk-vietnam` | chưa đo | chưa đo | chưa đo | chưa đo | chưa đo | chưa đo | chưa đo | chưa đo | chưa đo |
| `cornell-pastel` | chưa đo | chưa đo | chưa đo | chưa đo | chưa đo | chưa đo | chưa đo | chưa đo | chưa đo |
| `handwriting-sketch` | chưa đo | chưa đo | chưa đo | chưa đo | chưa đo | chưa đo | chưa đo | chưa đo | chưa đo |
| `chalkboard-edu` | chưa đo | chưa đo | chưa đo | chưa đo | chưa đo | chưa đo | chưa đo | chưa đo | chưa đo |
| `class-sync` | chưa đo | chưa đo | chưa đo | chưa đo | chưa đo | chưa đo | chưa đo | chưa đo | chưa đo |
| `bw` | chưa đo | chưa đo | chưa đo | chưa đo | chưa đo | chưa đo | chưa đo | chưa đo | chưa đo |
| `audit-academic` | chưa đo | chưa đo | chưa đo | chưa đo | chưa đo | chưa đo | chưa đo | chưa đo | chưa đo |
| `audit-blueprint` | chưa đo | chưa đo | chưa đo | chưa đo | chưa đo | chưa đo | chưa đo | chưa đo | chưa đo |
| `audit-chalkboard` | chưa đo | chưa đo | chưa đo | chưa đo | chưa đo | chưa đo | chưa đo | chưa đo | chưa đo |

### Nét và chữ

## 4. Phân loại theme của sách

### Theo cách đổi màu

| Cách đổi | Kiểu sách | Nghĩa là |
| :--- | :--- | :--- |
| Theo khóa theme= | 01 Stewart, 03 Lời giải THPT, 04 Luyện thi THPT, 05 Đề Olympic, 06 Chuyên đề Olympic, 07 Cornell | người viết chọn bảng màu, hình đổi theo |
| Theo chương | 11 IB Physics, 12 IGCSE, 13 Secondary, 14 IGCSE Topics | màu chính của sách đổi khi sang chương |
| Một bảng màu | 02 Pearson Pure, 08 Vật lý đại học, 09 Giải tích, 10 A Level | hình luôn một bảng màu |

### Theo mức can thiệp vào nét

| Mức | Kiểu sách |
| :--- | :--- |
| Có nét riêng cho từng loại hình | 01 Stewart, 03 Lời giải THPT, 06 Chuyên đề Olympic, 07 Cornell |
| Màu và nét cơ bản | 02 Pearson Pure, 04 Luyện thi THPT, 05 Đề Olympic, 08 Vật lý đại học, 09 Giải tích, 10 A Level, 11 IB Physics, 12 IGCSE, 13 Secondary, 14 IGCSE Topics |

## 5. Bảng đồng bộ

Mỗi ô là số vai trò theme tự khai trong nhóm; ô trống là dùng nét của theme gốc. Cột nào trống gần hết thì các sách đang giống nhau ở loại hình đó.

| Theme | Màu | Nét chung | Trục, lưới | Đường cong | Miền tô | Chữ, nhãn | Điểm, véctơ | Nền | Hình học | Bảng | Cây | Biểu đồ | Ven, Karnaugh | Đỉnh, cạnh |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| 01 Stewart | 8/9 | 1 | 1 |  | 1 |  |  |  |  | 7 |  |  |  |  |
| 02 Pearson Pure | 9/9 |  | 1 | 1 | 1 |  |  |  |  |  |  |  |  |  |
| 03 Lời giải THPT | 8/9 | 1 | 1 | 3 | 1 |  |  |  |  | 12 |  |  |  |  |
| 04 Luyện thi THPT | 8/9 | 1 | 1 |  | 1 |  |  |  |  |  |  |  |  |  |
| 05 Đề Olympic | 8/9 | 1 | 1 |  | 1 |  |  |  |  |  |  |  |  |  |
| 06 Chuyên đề Olympic | 8/9 | 1 | 1 | 3 | 1 | 1 |  |  | 3 |  |  |  |  |  |
| 07 Cornell | 8/9 | 1 | 1 |  | 1 |  |  |  |  | 5 |  |  |  |  |
| 08 Vật lý đại học | 9/9 |  | 1 |  | 1 |  |  |  |  |  |  |  |  |  |
| 09 Giải tích | 9/9 |  | 2 | 1 | 1 |  |  |  |  |  |  |  |  |  |
| 10 A Level | 9/9 | 1 | 1 |  | 1 |  |  |  |  |  |  |  |  |  |
| 11 IB Physics | 9/9 |  | 1 |  | 1 |  |  |  |  |  |  |  |  |  |
| 12 IGCSE | 9/9 |  | 1 |  | 1 |  |  |  |  |  |  |  |  |  |
| 13 Secondary | 9/9 |  | 1 |  | 1 |  |  |  |  |  |  |  |  |  |
| 14 IGCSE Topics | 7/9 |  | 2 |  | 1 |  |  |  |  |  |  |  |  |  |
| `default` | 9/9 | 1 | 4 | 9 | 4 | 3 | 4 | 1 |  | 2 | 2 | 8 | 4 | 18 |
| `sgk-vietnam` | 9/9 |  | 1 |  |  |  |  |  |  |  |  |  |  |  |
| `cornell-pastel` | 9/9 | 1 |  |  | 1 |  |  |  |  |  |  |  |  |  |
| `handwriting-sketch` | 9/9 | 1 |  |  |  |  |  |  |  |  |  |  |  |  |
| `chalkboard-edu` | 9/9 | 1 |  |  |  |  |  |  |  |  |  |  |  |  |

Mỗi nhóm vai trò do gói nào vẽ:

| Nhóm | Vai trò | Gói dùng |
| :--- | :--- | :--- |
| Nét chung | `line`, `edge` | `fastfunc`, `fastgeo`, `fastgraph`, `fastlinalg`, `fastprob`, `fastseq`, `fastset`, `faststat`, `fasttrig` |
| Trục, lưới | `axis`, `axis.tick`, `axis.label`, `grid`, `grid.minor` | `fastfunc`, `fastgeo`, `fastgraph`, `fastlinalg`, `fastseq`, `fastset`, `fasttrig` |
| Đường cong | `curve`, `curve.primary`, `curve.secondary`, `curve.strict`, `curve.up`, `curve.down`, `plot.function`, `plot.tangent`, `plot.asymptote`, `plot.identity`, `plot.cobweb` | `fastfunc`, `fastgeo`, `fastgraph`, `fastlinalg`, `fastprob`, `fastseq`, `fastset`, `faststat`, `fasttrig` |
| Miền tô | `area`, `fill`, `bar`, `region`, `region.highlight`, `plot.region` | `fastfunc`, `fastgeo`, `fastgraph`, `fastlinalg`, `fastprob`, `fastseq`, `fastset`, `faststat`, `fasttrig` |
| Chữ, nhãn | `text`, `label`, `title`, `legend` | `fastfunc`, `fastgeo`, `fastgraph`, `fastlinalg`, `fastprob`, `fastset`, `fasttrig` |
| Điểm, véctơ | `vector`, `point`, `vertex`, `point.test`, `node` | `fastfunc`, `fastgeo`, `fastgraph`, `fastlinalg`, `fastprob`, `fastsample`, `fastseq`, `fastset`, `faststat`, `fasttrig` |
| Nền | `background` | `fastfunc`, `faststat` |
| Hình học | `geo.circle`, `geo.point`, `geo.mark` | `fastgeo` |
| Bảng | `table.frame`, `table.rule`, `table.guide`, `table.head`, `table.label`, `table.value`, `table.extremum`, `table.sign`, `table.sign.plus`, `table.sign.minus`, `table.sign.zero`, `table.arrow`, `table.arrow.up`, `table.arrow.down` | `fastfunc` |
| Cây | `tree.node`, `tree.edge`, `tree.label` | `fastprob` |
| Biểu đồ | `chart.bar`, `chart.line`, `chart.axis`, `chart.series.1`, `chart.series.2`, `chart.series.3`, `chart.series.4`, `chart.series.5`, `chart.series.6` | `fastprob`, `fastseq`, `faststat` |
| Ven, Karnaugh | `venn.set`, `venn.universe`, `karnaugh.cell`, `karnaugh.group` | `fastset` |
| Đỉnh, cạnh | `graph.node`, `graph.edge`, `graph.arc`, `graph.edge.highlight`, `graph.arc.highlight`, `graph.label`, `graph.node.highlight`, `graph.node.1`, `graph.node.2`, `graph.node.3`, `graph.node.4`, `graph.node.5`, `graph.node.6`, `graph.edge.1`, `graph.edge.2`, `graph.edge.3`, `graph.edge.4`, `graph.edge.5`, `graph.edge.6` | `fastgraph`, `fastprob`, `fastseq`, `fastset` |

## 6. Chỗ chưa đồng bộ

Máy soát từ số đo ở trên. Đây là danh sách để bạn chọn, chưa sửa gì: đổi nét hay màu là đổi hình thức nên phải duyệt ảnh.

| Việc | Kiểu sách | Vì sao đáng xem |
| :--- | :--- | :--- |
| **Màu chưa nối với sách** (1) | 14 IGCSE Topics: lưới | Phần này đang lấy màu cố định của theme gốc, không đổi theo sách. |
| **Bảng biến thiên còn nét mặc định** (11) | 02 Pearson Pure; 04 Luyện thi THPT; 05 Đề Olympic; 06 Chuyên đề Olympic; 08 Vật lý đại học; 09 Giải tích; 10 A Level; 11 IB Physics; 12 IGCSE; 13 Secondary; 14 IGCSE Topics | Chưa khai vai trò table.* nào: bảng chỉ đổi màu, khung và mũi tên giống nhau ở mọi sách. |
| **Hình học còn nét mặc định** (13) | 01 Stewart; 02 Pearson Pure; 03 Lời giải THPT; 04 Luyện thi THPT; 05 Đề Olympic; 07 Cornell; 08 Vật lý đại học; 09 Giải tích; 10 A Level; 11 IB Physics; 12 IGCSE; 13 Secondary; 14 IGCSE Topics | Chưa khai vai trò geo.* nào: đường tròn vẽ như đồ thị, dấu góc vẽ như cạnh. |

## 7. Sửa và thêm theme

**Sửa màu hay nét cho một sách:** sửa `tctheme-<style>.code.tex` của gói. Màu trỏ tới tên màu của sách bằng `{named}{...}`, không chép mã màu; như vậy đổi `theme=` hay đổi chương thì hình tự đổi.

**Thêm một nét riêng:** tìm nhóm vai trò ở mục 5, khai đúng vai trò nhỏ nhất cần đổi. `table.arrow.up` thừa kế `table.arrow`, rồi `vector`, rồi `line`; chỉ khai phần khác.

**Thêm theme dùng chung:** tạo `tctheme-<tên>.dtx` trong `TeX-Compute Library/core/src/`, ghi tên vào `themes` của `core/package.toml` và vào `core/src/tccore.dtx`, thêm một mục `[[shared]]` trong `themes.toml`.

**Sau mỗi lần sửa:**

1. `python "TeX-Guide App/tools/theme_page.py"`, rồi đẩy nhánh.
2. CI dựng lại hình. Nếu số đo khác bản trong kho, job `TeX Guide` báo đỏ và nhắc bước sau.
3. `python "TeX-Guide App/tools/theme_page.py" --take <nhánh>` để chép hình và số đo mới, xem ảnh, đẩy lần nữa.

**Ý nghĩa các token:**

| Token | Dùng cho |
| :--- | :--- |
| `color.canvas` | nền hình |
| `color.ink` | chữ, nét đen |
| `color.primary` | màu chính: đường cong, cột, tập hợp |
| `color.secondary` | màu phụ: nhánh giảm, véctơ, phần được chọn |
| `color.accent` | màu thứ ba: tiếp tuyến, dãy số thứ ba |
| `color.highlight` | màu tô miền, tô đỉnh |
| `color.muted` | nét phụ: tiệm cận, khung |
| `color.axis` | trục tọa độ |
| `color.grid` | lưới |
| `color.source` | nơi lấy màu: theme hay lớp tài liệu |
| `line.thin` | nét mảnh: lưới, vạch chia |
| `line.normal` | nét thường: trục, cạnh, khung |
| `line.thick` | nét đậm: đường cong, véctơ |
| `font.label` | chữ trên hình |
| `font.title` | tên hình |
| `mark.size` | cỡ dấu chấm của dữ liệu |
| `mark.radius` | bán kính chấm điểm |
| `layout.label-sep` | khoảng cách nhãn tới nét |
| `layout.sep` | khoảng cách giữa các phần |
| `layout.figure` | bề rộng hình |
