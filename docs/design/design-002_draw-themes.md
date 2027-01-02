# Design 002. Theme của hình vẽ

> Tệp do máy sinh, đừng sửa tay: chạy `python "TeX-Guide App/tools/theme_page.py"`. Lời giới thiệu sửa ở `TeX-Guide App/content/themes.toml`. Hình và số đo do GitHub Actions dựng từ mã thật.
> Bản xem trên web, đổi được hình và lọc theo màu: mục *Theme của hình* trong phần *Tính toán* của TeX Guide.

## 1. Nhìn nhanh

Gói tính toán chỉ nói *vẽ trục*, *vẽ đường cong*. **Theme** quyết định trục và đường cong màu gì, dày bao nhiêu. Dùng kiểu sách thì `tsbook` tự chọn theme trùng tên; gọi `\TCTheme{name=...}` thì chọn theme khác.

| Nhóm | Số theme | Ai dùng | Nằm ở |
| :--- | :--- | :--- | :--- |
| **Theo sách** | 14 theme, 43 bản màu | `tsbook` tự chọn theo `style=` | `src/def/tctheme-<style>.code.tex` của từng gói |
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

![Hình mẫu của university-01-stewart](design-002/university-01-stewart.webp)

4 bản màu, từ trái sang phải: stewart, cambridge, oxford, monochrome.

![Các bản màu của university-01-stewart](design-002/university-01-stewart--ban-mau.webp)

### 02 Pearson Pure

Xanh ngọc đậm, cam và tím của sách Pearson; độ dày nét lấy từ số đo đường kẻ của sách.

`style=school-02-pearson-pure` · một bảng màu · màu và nét cơ bản · [tệp theme](../../TeX-Style%20Library/Book/school/school-02-pearson-pure/src/def/tctheme-school-02-pearson-pure.code.tex)

![Hình mẫu của school-02-pearson-pure](design-002/school-02-pearson-pure.webp)

### 03 Lời giải THPT

Khai nhiều nét riêng nhất: nhánh tăng và nhánh giảm khác màu, bảng biến thiên bo góc, cực trị khoanh tròn.

`style=solution-03-thpt` · đổi màu theo khóa theme= · có nét riêng cho từng loại hình · [tệp theme](../../TeX-Style%20Library/Book/solution/solution-03-thpt/src/def/tctheme-solution-03-thpt.code.tex)

![Hình mẫu của solution-03-thpt](design-002/solution-03-thpt.webp)

4 bản màu, từ trái sang phải: aops, zkai, cambridge, monochrome.

![Các bản màu của solution-03-thpt](design-002/solution-03-thpt--ban-mau.webp)

### 04 Luyện thi THPT

Xanh mực và vàng đồng; hai màu đầu cùng họ xanh nên hình nhã, ít tương phản.

`style=exam-04-thpt` · đổi màu theo khóa theme= · màu và nét cơ bản · [tệp theme](../../TeX-Style%20Library/Book/exam/exam-04-thpt/src/def/tctheme-exam-04-thpt.code.tex)

![Hình mẫu của exam-04-thpt](design-002/exam-04-thpt.webp)

4 bản màu, từ trái sang phải: ocean, crimson, forest, monochrome.

![Các bản màu của exam-04-thpt](design-002/exam-04-thpt--ban-mau.webp)

### 05 Đề Olympic

Xanh hải quân và vàng đồng. Sách chỉ có hai màu, nên màu thứ ba pha từ hai màu ấy.

`style=exam-05-olympiad` · đổi màu theo khóa theme= · màu và nét cơ bản · [tệp theme](../../TeX-Style%20Library/Book/exam/exam-05-olympiad/src/def/tctheme-exam-05-olympiad.code.tex)

![Hình mẫu của exam-05-olympiad](design-002/exam-05-olympiad.webp)

4 bản màu, từ trái sang phải: navy, crimson, emerald, monochrome.

![Các bản màu của exam-05-olympiad](design-002/exam-05-olympiad--ban-mau.webp)

### 06 Chuyên đề Olympic

Bộ nét hình học riêng: đường tròn đỏ mảnh, dấu góc mảnh, chấm điểm nhỏ viền trắng, chữ trên hình màu đen.

`style=topic-06-olympiad` · đổi màu theo khóa theme= · có nét riêng cho từng loại hình · [tệp theme](../../TeX-Style%20Library/Book/topic/topic-06-olympiad/src/def/tctheme-topic-06-olympiad.code.tex)

![Hình mẫu của topic-06-olympiad](design-002/topic-06-olympiad.webp)

4 bản màu, từ trái sang phải: egmo, springer, aops, classicbw.

![Các bản màu của topic-06-olympiad](design-002/topic-06-olympiad--ban-mau.webp)

### 07 Cornell

Đường cong chàm trên nét than, nét đậm chỉ hơn nét thường một chút. Bảng biến thiên kẻ mảnh, dấu cộng màu chàm.

`style=notebook-07-cornell` · đổi màu theo khóa theme= · có nét riêng cho từng loại hình · [tệp theme](../../TeX-Style%20Library/Book/notebook/notebook-07-cornell/src/def/tctheme-notebook-07-cornell.code.tex)

![Hình mẫu của notebook-07-cornell](design-002/notebook-07-cornell.webp)

2 bản màu, từ trái sang phải: obsidian, classicbw.

![Các bản màu của notebook-07-cornell](design-002/notebook-07-cornell--ban-mau.webp)

### 08 Vật lý đại học

Theo bộ véctơ của sách Vật lý: độ dày nét và đầu mũi tên lấy từ số đo véctơ.

`style=university-08-physics` · một bảng màu · màu và nét cơ bản · [tệp theme](../../TeX-Style%20Library/Book/university/university-08-physics/src/def/tctheme-university-08-physics.code.tex)

![Hình mẫu của university-08-physics](design-002/university-08-physics.webp)

### 09 Giải tích

Đường cong xanh da trời sáng, số trên trục là chữ không chân đậm, hình rộng 7 cm.

`style=university-09-calculus` · một bảng màu · màu và nét cơ bản · [tệp theme](../../TeX-Style%20Library/Book/university/university-09-calculus/src/def/tctheme-university-09-calculus.code.tex)

![Hình mẫu của university-09-calculus](design-002/university-09-calculus.webp)

### 10 A Level

Xanh ngọc, cam và tím; góc nhọn không bo. Nét thường dày bằng nét đậm, hình rộng 9 cm.

`style=school-10-alevel-pure` · một bảng màu · màu và nét cơ bản · [tệp theme](../../TeX-Style%20Library/Book/school/school-10-alevel-pure/src/def/tctheme-school-10-alevel-pure.code.tex)

![Hình mẫu của school-10-alevel-pure](design-002/school-10-alevel-pure.webp)

### 11 IB Physics

Giống đồ thị trên giấy kẻ của sách: đường số liệu đỏ, đường khớp xanh lục, lưới xanh da trời.

`style=school-11-ib-physics` · đổi màu theo chương · màu và nét cơ bản · [tệp theme](../../TeX-Style%20Library/Book/school/school-11-ib-physics/src/def/tctheme-school-11-ib-physics.code.tex)

![Hình mẫu của school-11-ib-physics](design-002/school-11-ib-physics.webp)

### 12 IGCSE

Màu chính là màu của chương đang mở; lưới và chấm điểm theo đồ thị của sách.

`style=school-12-igcse-math` · đổi màu theo chương · màu và nét cơ bản · [tệp theme](../../TeX-Style%20Library/Book/school/school-12-igcse-math/src/def/tctheme-school-12-igcse-math.code.tex)

![Hình mẫu của school-12-igcse-math](design-002/school-12-igcse-math.webp)

4 bản màu, từ trái sang phải: chương 1, chương 2, chương 3, chương 4.

![Các bản màu của school-12-igcse-math](design-002/school-12-igcse-math--ban-mau.webp)

### 13 Secondary

Màu chính là màu nhấn của chương đang mở, các màu khác giữ nguyên. Nét đậm nhất trong 14 sách.

`style=school-13-secondary-math` · đổi màu theo chương · màu và nét cơ bản · [tệp theme](../../TeX-Style%20Library/Book/school/school-13-secondary-math/src/def/tctheme-school-13-secondary-math.code.tex)

![Hình mẫu của school-13-secondary-math](design-002/school-13-secondary-math.webp)

3 bản màu, từ trái sang phải: chương 1, chương 2, chương 3.

![Các bản màu của school-13-secondary-math](design-002/school-13-secondary-math--ban-mau.webp)

### 14 IGCSE Topics

Màu chính là màu của chủ đề đang mở, đổi qua chín màu.

`style=school-14-igcse-topics` · đổi màu theo chương · màu và nét cơ bản · [tệp theme](../../TeX-Style%20Library/Book/school/school-14-igcse-topics/src/def/tctheme-school-14-igcse-topics.code.tex)

![Hình mẫu của school-14-igcse-topics](design-002/school-14-igcse-topics.webp)

9 bản màu, từ trái sang phải: chương 1, chương 2, chương 3, chương 4, chương 5, chương 6, chương 7, chương 8, chương 9.

![Các bản màu của school-14-igcse-topics](design-002/school-14-igcse-topics--ban-mau.webp)

### Bảng màu

Mã HTML đo từ bản mặc định; sách đổi màu theo chương thì đo ở chương 1.

| Theme | Chính | Phụ | Thứ ba | Tô | Chữ | Trục | Nét phụ | Lưới | Nền |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| 01 Stewart | `A51C30` | `0072B2` | `DA9B28` | `ECF5FB` | `2D3748` | `2D3748` | `2D3748` | `E2E3E5` | `FFFFFF` |
| 02 Pearson Pure | `006B80` | `F39200` | `7030A0` | `EDF5F7` | `1B2C32` | `1B2C32` | `34525C` | `D1E4E8` | `FFFFFF` |
| 03 Lời giải THPT | `14325F` | `C32332` | `D77D0A` | `ECEFF2` | `14325F` | `4F6587` | `4F6587` | `DEE2E9` | `FFFFFF` |
| 04 Luyện thi THPT | `183D50` | `456B79` | `AA793E` | `EAEEEF` | `000000` | `4D4D4D` | `456B79` | `DFE4E6` | `FFFFFF` |
| 05 Đề Olympic | `14274E` | `B5883E` | `5C5347` | `EFF0F3` | `14274E` | `5C6370` | `5C6370` | `D7DBE2` | `FFFFFF` |
| 06 Chuyên đề Olympic | `122A4E` | `9B1928` | `00696E` | `E7EAED` | `374151` | `374151` | `374151` | `E3E4E7` | `FFFFFF` |
| 07 Cornell | `4F46E5` | `18181B` | `B45309` | `EDECFC` | `18181B` | `18181B` | `52525B` | `E4E4E7` | `FFFFFF` |
| 08 Vật lý đại học | `0077B6` | `E03C1F` | `7F520F` | `EBF5F8` | `1A1A1A` | `1A1A1A` | `475569` | `CBD5E1` | `FFFFFF` |
| 09 Giải tích | `4DCCFF` | `FF3366` | `B24DFF` | `CFE8F2` | `231F20` | `231F20` | `808080` | `BDBCBC` | `FFFFFF` |
| 10 A Level | `187893` | `F15A29` | `743381` | `E3EDEF` | `231F20` | `231F20` | `6695AC` | `C9DAE2` | `FFFFFF` |
| 11 IB Physics | `E0001B` | `2B95D9` | `2EA32E` | `CDE6C8` | `000000` | `000000` | `6E6F73` | `8CCBEE` | `FFFFFF` |
| 12 IGCSE | `00AD3B` | `FF142C` | `0B0CFF` | `CCE0FF` | `000000` | `000000` | `CCCCCC` | `4DE5FF` | `FFFFFF` |
| 13 Secondary | `015584` | `BD2934` | `7A3775` | `B7DDC8` | `000000` | `000000` | `737373` | `C2DFED` | `FFFFFF` |
| 14 IGCSE Topics | `A6C700` | `E6007C` | `F7A200` | `DCF1FC` | `000000` | `000000` | `6F7070` | `CCCCCC` | `FFFFFF` |

### Nét và chữ

Độ dày nét và bán kính chấm điểm tính bằng pt. Chữ là phông khai ở `font.label`; số, công thức và tên đỉnh thường lấy phông toán hay phông chữ của trang nên có thể khác, như ở 01 Stewart.

| Theme | Mảnh | Thường | Đậm | Chấm điểm | Bề rộng | Chữ khai ở `font.label` | Đầu trục |
| :--- | :---: | :---: | :---: | :---: | :--- | :--- | :--- |
| 01 Stewart | 0.3 | 0.7 | 1.2 | 2 | 8 cm | 9 pt, TeX Gyre Heros | nhọn dài (Stealth) |
| 02 Pearson Pure | 0.5 | 0.8 | 1 | 2 | 8 cm | 8.8 pt, TeX Gyre Heros | nhọn (stealth) |
| 03 Lời giải THPT | 0.6 | 0.75 | 1.25 | 2 | 8 cm | 10 pt, TeX Gyre Termes | nhọn dài (Stealth) |
| 04 Luyện thi THPT | 0.45 | 0.8 | 1.15 | 2 | 8 cm | 10 pt, Latin Modern Roman | nhọn dài (Stealth) |
| 05 Đề Olympic | 0.5 | 0.8 | 1.2 | 2 | 8 cm | 10 pt, Latin Modern Roman | nhọn dài (Stealth) |
| 06 Chuyên đề Olympic | 0.55 | 0.8 | 1 | 1 | 8 cm | 10.95 pt, Latin Modern Roman | nhọn dài (Stealth) |
| 07 Cornell | 0.5 | 0.75 | 0.9 | 2 | 8 cm | 10 pt, Latin Modern Roman | nhọn dài (Stealth) |
| 08 Vật lý đại học | 0.5 | 1 | 1.6 | 2 | 8 cm | 8.5 pt, Source Sans Pro | nhọn dài (Stealth) |
| 09 Giải tích | 0.5 | 0.6 | 1.12 | 2 | 7 cm | 7.5 pt, Fira Sans Medium | nhọn dài (Stealth) |
| 10 A Level | 0.5 | 1 | 1 | 2 | 9 cm | 8.03 pt, TeX Gyre Termes | nhọn dài (Stealth) |
| 11 IB Physics | 0.51 | 0.7 | 0.94 | 2 | 8 cm | 8.43 pt, Source Sans Pro | nhọn (stealth) |
| 12 IGCSE | 0.25 | 0.5 | 1 | 2 | 8 cm | 8.03 pt, TeX Gyre Termes | nhọn (stealth) |
| 13 Secondary | 0.6 | 1.19 | 2.17 | 2 | 8 cm | 10.82 pt, TeX Gyre Termes | nhọn (stealth) |
| 14 IGCSE Topics | 0.5 | 0.57 | 1 | 2 | 8 cm | 9.03 pt, Fira Sans | nhọn (stealth) |

## 3. Theme ngoài sách

### Dùng chung, nền trắng

Tài liệu in thường, không dùng kiểu sách nào.

**`default`** ([mã nguồn](../../TeX-Compute%20Library/core/src/tctheme-default.dtx)). Theme gốc: khai đủ mọi token và vai trò. Theme nào không khai một mục thì lấy mục đó ở đây.

![Hình mẫu của default](design-002/default.webp)

**`sgk-vietnam`** ([mã nguồn](../../TeX-Compute%20Library/core/src/tctheme-sgk-vietnam.dtx)). Kiểu sách giáo khoa: xanh và đỏ tươi hơn theme gốc, đường cong đậm hơn một chút.

![Hình mẫu của sgk-vietnam](design-002/sgk-vietnam.webp)

### Dùng chung, giấy màu

Sổ tay, phiếu học tập. Hình có nền kem riêng, nên hợp với trang cùng màu nền.

**`cornell-pastel`** ([mã nguồn](../../TeX-Compute%20Library/core/src/tctheme-cornell-pastel.dtx)). Màu dịu trên giấy kem. Khác với theme của sổ Cornell số 07: hai theme không dùng chung màu nào.

![Hình mẫu của cornell-pastel](design-002/cornell-pastel.webp)

**`handwriting-sketch`** ([mã nguồn](../../TeX-Compute%20Library/core/src/tctheme-handwriting-sketch.dtx)). Bút mực trên giấy kem: nét dày, đầu nét tròn.

![Hình mẫu của handwriting-sketch](design-002/handwriting-sketch.webp)

### Dùng chung, nền tối

Trình chiếu. Không dùng để in: hình là một ô tối trên giấy trắng.

**`chalkboard-edu`** ([mã nguồn](../../TeX-Compute%20Library/core/src/tctheme-chalkboard-edu.dtx)). Phấn sáng trên bảng xanh đậm.

![Hình mẫu của chalkboard-edu](design-002/chalkboard-edu.webp)

### Dùng chung, không có màu riêng

Lấy màu từ nơi khác hoặc đổi màu của theme đang dùng.

**`class-sync`** ([mã nguồn](../../TeX-Compute%20Library/core/src/tctheme-class-sync.dtx)). Không có bảng màu: dùng các màu tcPrimary, tcSecondary... do tài liệu đặt; màu nào chưa đặt thì lấy của theme gốc. Hình minh họa đặt ba màu tím, cam, lục.

![Hình mẫu của class-sync](design-002/class-sync.webp)

**`bw`** ([mã nguồn](../../TeX-Compute%20Library/core/src/tccore-theme.dtx)). Là chế độ mode=bw, không phải theme: đổi mọi màu của theme đang chọn sang xám và thêm nét đứt ở chỗ dễ lẫn. Hình minh họa đổi từ theme gốc.

![Hình mẫu của bw](design-002/bw.webp)

### Chỉ để kiểm thử

Dùng trong bộ chấm hình Atlas và ảnh chuẩn. Người viết tài liệu không gọi được vì gói tải về không kèm.

**`audit-academic`** ([mã nguồn](../compute-audit/audit-themes.tex)). Nền trắng, kiểu bài báo.

![Hình mẫu của audit-academic](design-002/audit-academic.webp)

**`audit-blueprint`** ([mã nguồn](../compute-audit/audit-themes.tex)). Nền xanh rất nhạt, kiểu bản vẽ kỹ thuật.

![Hình mẫu của audit-blueprint](design-002/audit-blueprint.webp)

**`audit-chalkboard`** ([mã nguồn](../compute-audit/audit-themes.tex)). Nền tối, để bắt lỗi chữ đen trên nền tối.

![Hình mẫu của audit-chalkboard](design-002/audit-chalkboard.webp)

**`audit-child`** ([mã nguồn](../compute-audit/00-core-and-themes.tex)). Theme con của audit-academic, chỉ để thử thừa kế.

**`probe`** ([mã nguồn](../../TeX-Compute%20Library/tools/templates/tctheme-probe.code.tex)). Màu chói, nét rất dày: lộ ra chỗ nào trong mã vẽ không đi qua theme.

### Khuôn cho gói mới

Không phải theme chạy được; công cụ tạo gói chép thành theme của sách mới.

**`@id@`** ([mã nguồn](../../TeX-Style%20Library/Book/_template-book-project/src/def/tctheme-%40id%40.code.tex)). Khuôn mà tools/new_style.py dùng: chỉ nối màu chính, màu tô và bề rộng hình.

### Bảng màu

| Theme | Chính | Phụ | Thứ ba | Tô | Chữ | Trục | Nét phụ | Lưới | Nền |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `default` | `1F4E99` | `B03A2E` | `1E7B4F` | `FFE8A3` | `1A1A1A` | `333333` | `666666` | `CCCCCC` | `FFFFFF` |
| `sgk-vietnam` | `0057A8` | `C0392B` | `2E7D32` | `FFF2B3` | `111111` | `222222` | `5F5F5F` | `D6D6D6` | `FFFFFF` |
| `cornell-pastel` | `35648F` | `9B4F6E` | `3F7560` | `FCE9C6` | `2F3640` | `4A505A` | `636973` | `E3DDD0` | `FFFDF7` |
| `handwriting-sketch` | `2456A6` | `A33C39` | `356B35` | `FFF3A8` | `2B2B2B` | `2B2B2B` | `686868` | `D9D2C0` | `FAF6EC` |
| `chalkboard-edu` | `FFE08A` | `9FD3FF` | `FFB3B3` | `3D5C52` | `F2F2EA` | `E0E0D8` | `B8C4BE` | `3F5A52` | `1F3A33` |
| `class-sync` | `6D28D9` | `D97706` | `047857` | `FFE8A3` | `1A1A1A` | `333333` | `666666` | `CCCCCC` | `FFFFFF` |
| `bw` | `484848` | `5C5C5C` | `5A5A5A` | `E7E7E7` | `1A1A1A` | `333333` | `666666` | `CCCCCC` | `FFFFFF` |
| `audit-academic` | `0F4C81` | `B83227` | `1B7A4E` | `FDE68A` | `111827` | `1F2937` | `64748B` | `E2E8F0` | `FFFFFF` |
| `audit-blueprint` | `1D4ED8` | `C2410C` | `6D28D9` | `DBEAFE` | `0F172A` | `334155` | `64748B` | `CBD5E1` | `F4F7FA` |
| `audit-chalkboard` | `FBBF24` | `38BDF8` | `FB7185` | `475F7F` | `F1F5F9` | `E2E8F0` | `94A3B8` | `2C3A4B` | `18222D` |

### Nét và chữ

| Theme | Mảnh | Thường | Đậm | Chấm điểm | Bề rộng | Chữ khai ở `font.label` | Đầu trục |
| :--- | :---: | :---: | :---: | :---: | :--- | :--- | :--- |
| `default` | 0.3 | 0.6 | 1.1 | 2 | 7 cm | 10 pt, Latin Modern Roman | mặc định của TikZ |
| `sgk-vietnam` | 0.3 | 0.6 | 1.2 | 2 | 7 cm | 10 pt, Latin Modern Roman | nhọn (stealth) |
| `cornell-pastel` | 0.3 | 0.6 | 1.1 | 2 | 7 cm | 10 pt, Latin Modern Roman | mặc định của TikZ |
| `handwriting-sketch` | 0.3 | 0.8 | 1.4 | 2 | 7 cm | 10 pt, Latin Modern Roman | mặc định của TikZ |
| `chalkboard-edu` | 0.3 | 0.8 | 1.4 | 2 | 7 cm | 10 pt, Latin Modern Roman | mặc định của TikZ |
| `class-sync` | 0.3 | 0.6 | 1.1 | 2 | 7 cm | 10 pt, Latin Modern Roman | mặc định của TikZ |
| `bw` | 0.3 | 0.6 | 1.1 | 2 | 7 cm | 10 pt, Latin Modern Roman | mặc định của TikZ |
| `audit-academic` | 0.35 | 0.7 | 1.25 | 2 | 7 cm | 10 pt, Latin Modern Roman | nhọn (stealth) |
| `audit-blueprint` | 0.3 | 0.75 | 1.35 | 2 | 7 cm | 10 pt, Latin Modern Roman | mặc định của TikZ |
| `audit-chalkboard` | 0.35 | 0.8 | 1.4 | 2 | 7 cm | 10 pt, Latin Modern Roman | mặc định của TikZ |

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

### Theo họ của màu chính

| Họ màu | Bản màu |
| :--- | :--- |
| Xanh dương | 01 Stewart (oxford), 03 Lời giải THPT (aops), 03 Lời giải THPT (zkai), 04 Luyện thi THPT (ocean), 05 Đề Olympic (navy), 06 Chuyên đề Olympic (egmo), 06 Chuyên đề Olympic (springer), 06 Chuyên đề Olympic (aops), 07 Cornell (obsidian), 08 Vật lý đại học, 09 Giải tích, 13 Secondary (chương 1), 13 Secondary (chương 2), 14 IGCSE Topics (chương 4), 14 IGCSE Topics (chương 5) |
| Đỏ | 01 Stewart (stewart), 04 Luyện thi THPT (crimson), 05 Đề Olympic (crimson), 11 IB Physics (chương 1), 12 IGCSE (chương 4), 13 Secondary (chương 3), 14 IGCSE Topics (chương 8) |
| Xám, đen | 01 Stewart (monochrome), 03 Lời giải THPT (monochrome), 04 Luyện thi THPT (monochrome), 05 Đề Olympic (monochrome), 06 Chuyên đề Olympic (classicbw), 07 Cornell (classicbw) |
| Lục | 01 Stewart (cambridge), 04 Luyện thi THPT (forest), 12 IGCSE (chương 1), 14 IGCSE Topics (chương 1), 14 IGCSE Topics (chương 2) |
| Xanh ngọc | 02 Pearson Pure, 03 Lời giải THPT (cambridge), 05 Đề Olympic (emerald), 10 A Level, 14 IGCSE Topics (chương 3) |
| Tím | 12 IGCSE (chương 2), 14 IGCSE Topics (chương 6) |
| Cam | 12 IGCSE (chương 3), 14 IGCSE Topics (chương 9) |
| Hồng tím | 14 IGCSE Topics (chương 7) |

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

| Việc | Theme | Vì sao đáng xem |
| :--- | :--- | :--- |
| **Màu nhạt trên nền** (5) | 01 Stewart: màu thứ ba 2.4; 02 Pearson Pure: màu phụ 2.3; 09 Giải tích: màu chính 1.8; 12 IGCSE: màu chính 2.9; 14 IGCSE Topics: màu chính 1.9, màu thứ ba 2.0 | Độ tương phản dưới 3 lần: nét mảnh và chữ nhỏ cùng màu này khó đọc khi in. Số ghi là độ tương phản. |
| **Nét thường không mảnh hơn nét đậm** (1) | 10 A Level: cùng 1 pt | Đường cong không nổi hơn trục và cạnh. |
| **Sách đổi màu theo chương, hình thì không** (1) | 11 IB Physics: 9 chương đầu cùng một bảng màu hình | Có thể là chủ ý của thiết kế gốc; cần thì nối màu chính với màu chương. |
| **Màu chưa nối với sách** (1) | 14 IGCSE Topics: lưới | Phần này đang lấy màu cố định của theme gốc, không đổi theo sách. |
| **Bảng biến thiên còn nét mặc định** (11) | 02 Pearson Pure; 04 Luyện thi THPT; 05 Đề Olympic; 06 Chuyên đề Olympic; 08 Vật lý đại học; 09 Giải tích; 10 A Level; 11 IB Physics; 12 IGCSE; 13 Secondary; 14 IGCSE Topics | Chưa khai vai trò table.* nào: bảng chỉ đổi màu, khung và mũi tên giống nhau ở mọi sách. |
| **Hình học còn nét mặc định** (13) | 01 Stewart; 02 Pearson Pure; 03 Lời giải THPT; 04 Luyện thi THPT; 05 Đề Olympic; 07 Cornell; 08 Vật lý đại học; 09 Giải tích; 10 A Level; 11 IB Physics; 12 IGCSE; 13 Secondary; 14 IGCSE Topics | Chưa khai vai trò geo.* nào: đường tròn vẽ như đồ thị, dấu góc vẽ như cạnh. |
| **Cột biểu đồ chìm trên nền tối** (2) | `chalkboard-edu`: màu tô chỉ hơn nền 1.7 lần; `audit-chalkboard`: màu tô chỉ hơn nền 2.5 lần | Theme gốc không khai màu viền cho vai trò bar, nên viền lấy màu đen của chữ. Cách sửa: thêm draw=tcInk cho bar ở theme gốc, rồi chọn màu tô sáng hơn. |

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
