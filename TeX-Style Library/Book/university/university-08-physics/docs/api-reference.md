# Tra cứu lệnh của `university-08-physics`

Trang này chỉ ghi phần **riêng** của gói. Bìa, mục lục, chương, định nghĩa, ví dụ, hộp cảnh báo, hộp chiến lược, bài tập, tóm tắt… viết bằng lệnh chung `Book*`: xem [hợp đồng `Book*`](../../../../core/docs/contract.md). Vị trí từng tên trong mã: [`api-map.json`](api-map.json).

Mẫu dùng đủ mọi tên dưới đây: [`examples/showcase.tex`](../examples/showcase.tex).

## Tùy chọn khi nạp

Gói có một bảng màu và một khổ sách, nên các tùy chọn chung `theme`, `paper`, `output`, `fonts`, `draft` không đổi gì. `mode`, `locale` do `tsbook` xử lý. Bốn cờ sau chỉ dùng khi nạp gói thẳng bằng `\usepackage`:

| Cờ | Ý nghĩa |
| :--- | :--- |
| `nobodydefaults` | giữ phông, cỡ và màu chữ thân của lớp tài liệu |
| `nopagestyle` | giữ kiểu đầu trang, chân trang của lớp tài liệu |
| `nomathsizes` | không khai cỡ chỉ số cho nhãn hình 8,5pt |
| `allowpdftex` | cho chạy bằng pdfLaTeX với phông thay thế; chỉ dùng cho văn bản không dấu |

## Lời giải và ký hiệu

| Tên | Ý nghĩa |
| :--- | :--- |
| `\ptstep{nhãn}{nội dung}` | một bước có nhãn đỏ in hoa; dùng trong `BookConcept` và lời giải |
| `\ptcancelunit{đơn vị}` | gạch chéo đơn vị đã giản ước; dùng được trong công thức |
| `\ptsigfig{số}` | tô hồng chữ số có nghĩa |

## Bảng và cột lề

| Tên | Ý nghĩa |
| :--- | :--- |
| `\begin{ptacademiczebratable}[tên][số]{cột 1}{cột 2}` | bảng hai cột 32% và 68%, hàng tô xen kẽ, ngắt trang được; có `tên` mà bỏ `số` thì tự đánh số, đặt `\label` ngay sau bảng |
| `\ptzebrarow{ô 1}{ô 2}` | một hàng của bảng |
| `\ptzebratablenote{chữ}` | ghi chú dưới bảng |
| `\ptfrontierssidebar{chủ đề}{tên}{đơn vị}{ảnh}{nội dung}` | khung giới thiệu nhà nghiên cứu ở cột lề; ảnh ghi `none` thì để khối xám 3:4 |

## Tóm tắt và bài tập

| Tên | Ý nghĩa |
| :--- | :--- |
| `\ptsummaryrow{lý thuyết}{công thức hoặc hình}` | một hàng hai nửa trong `BookSummary`; đặt sau các đoạn chữ |
| `\ptequation{công thức}{số}` | công thức có số ở mép phải, dùng trong `\ptsummaryrow` |
| `\ptkeytermsblock{thuật ngữ}{nội dung bên phải}` | hộp thuật ngữ hai cột kèm phần trả lời; cách nhau bằng `\par`; không ngắt trang |
| `\ptopeninganswer{tên}{nội dung}` | câu trả lời có dấu hỏi đỏ, dùng ở phần bên phải của `\ptkeytermsblock` |
| `\ptproblemsection{tên}` | tên nhóm bài trong `BookExercise` |

## Hình vectơ

`\ptfigin{tệp}` nhập một tệp hình TikZ, tự thu nhỏ nếu rộng hơn dòng.

| Kiểu TikZ | Dùng cho |
| :--- | :--- |
| `vbase`, `vaux`, `vorange`, `vred` | vectơ nâu, xanh, cam, hồng |
| `vres`, `vsum` | vectơ kết quả: đỏ, xanh nhạt |
| `vforce` | vectơ lực, nét mảnh hơn |
| `axis`, `leader`, `refdash`, `angarc`, `dotcallout` | trục, đường dẫn, nét đứt, cung góc, mũi tên chấm |
| `labelsans`, `labelserif` | nhãn chữ, nhãn công thức cỡ 8,5pt |

Màu dùng được trong hình: `ptNavy`, `ptSlateBlue`, `ptVermilion`, `ptMagenta`, `ptInk`, `ptInkMuted`, `ptIceCyan`, `ptSummaryCream`, `ptVecBase`, `ptVecAux`, `ptVecOrange`, `ptVecResult`, `ptVecSummary`.
