# TeX-Style Library

Các gói style sách LaTeX dùng chung một bộ lệnh `Book*`. Viết văn bản một lần, đổi kiểu sách bằng một khóa; mỗi gói vẫn giữ thiết kế và lệnh riêng của nó.

```latex
\documentclass[style=university-01-stewart, mode=teacher]{tsbook}
\BookSetup{title={Giải tích}, author={Nhóm biên soạn}}
\begin{document}
\BookChapter{Giới hạn}
\begin{BookExample}[title={Dạng 0/0}]
  Tính $\lim_{x\to2}\frac{x^2-4}{x-2}$.
  \begin{BookSolution} Rút gọn được $x+2$, giới hạn bằng $4$. \end{BookSolution}
\end{BookExample}
\end{document}
```

Đổi `style=university-01-stewart` thành tên khác trong bảng là đổi kiểu sách. Cần LaTeX thấy `core/` và `src/` của gói đang dùng; `.latexmkrc` trong mỗi gói đã khai sẵn.

## Các gói

Tên style có dạng `<loại>-<số>-<đặc điểm>`, trùng tên thư mục `Book/<loại>/<tên style>/`:

- **Loại:** `university` giáo trình đại học, `school` giáo khoa phổ thông, `exam` đề thi và luyện thi, `solution` lời giải, `topic` chuyên đề, `notebook` sổ ghi chép.
- **Số:** thứ tự phát triển trong cả thư viện, không dùng lại. Báo cáo CI gọi tắt gói số 07 là `book-07`.
- **Đặc điểm:** nét riêng của gói.

Tên style cũng là tên gói LaTeX: dùng thẳng bằng `\documentclass{<style>}` (gói dạng lớp) hoặc `\usepackage{<style>}`. Mọi tệp mô-đun, lệnh, môi trường, bộ đếm, màu của gói bắt đầu bằng **tiền tố**; sau tiền tố lệnh viết chữ thường. `check.py fast` kiểm quy tắc này.

| Style | Tiền tố | Loại sách | Engine | Theme (đầu là mặc định) |
| :--- | :--- | :--- | :--- | :--- |
| [`university-01-stewart`](Book/university/university-01-stewart/) | `st` | Giáo trình STEM kiểu Stewart, tiếng Việt | pdfLaTeX | `stewart`, `cambridge`, `oxford`, `monochrome` |
| [`school-02-pearson-pure`](Book/school/school-02-pearson-pure/) | `cp` | Giáo khoa A Level kiểu Pearson Core Pure | LuaLaTeX | một bảng màu |
| [`solution-03-thpt`](Book/solution/solution-03-thpt/) | `sm` | Sách lời giải đề thi THPT | LuaLaTeX | `aops`, `zkai`, `cambridge`, `monochrome` |
| [`exam-04-thpt`](Book/exam/exam-04-thpt/) | `vnthpt` | Sách luyện thi THPT | LuaLaTeX | `ocean`, `crimson`, `forest`, `monochrome` |
| [`exam-05-olympiad`](Book/exam/exam-05-olympiad/) | `ob` | Tuyển tập đề thi Olympic | LuaLaTeX | `navy`, `crimson`, `emerald`, `monochrome` |
| [`topic-06-olympiad`](Book/topic/topic-06-olympiad/) | `ol` | Chuyên đề Olympic | LuaLaTeX | `egmo`, `springer`, `aops`, `classicbw` |
| [`notebook-07-cornell`](Book/notebook/notebook-07-cornell/) | `cn` | Sổ ghi chép Cornell | LuaLaTeX | `obsidian`, `classicbw` |
| [`university-08-physics`](Book/university/university-08-physics/) | `pt` | Giáo trình Vật lý đại học | LuaLaTeX | một bảng màu |
| [`university-09-calculus`](Book/university/university-09-calculus/) | `calcet` | Giáo trình Giải tích | LuaLaTeX | một bảng màu |
| [`school-10-alevel-pure`](Book/school/school-10-alevel-pure/) | `apm` | Giáo khoa A Level Pure Mathematics 1 | LuaLaTeX | một bảng màu |
| [`school-11-ib-physics`](Book/school/school-11-ib-physics/) | `ib` | Giáo khoa Vật lý IB Diploma | LuaLaTeX | một bảng màu |
| [`school-12-igcse-math`](Book/school/school-12-igcse-math/) | `igc` | Giáo khoa Toán Cambridge IGCSE | LuaLaTeX | một bảng màu |
| [`school-13-secondary-math`](Book/school/school-13-secondary-math/) | `mcs` | Giáo khoa Toán Cambridge Secondary | LuaLaTeX | một bảng màu |
| [`school-14-igcse-topics`](Book/school/school-14-igcse-topics/) | `igm` | Giáo khoa Toán IGCSE theo chủ đề | LuaLaTeX | một bảng màu |
<!-- hết bảng gói -->

## Tra cứu

| Cần | Xem |
| :--- | :--- |
| Lệnh `Book*` và khóa | [`core/docs/contract.md`](core/docs/contract.md) |
| Tùy chọn chung (`mode`, `theme`, `paper`...), cách viết adapter | [`core/README.md`](core/README.md) |
| Lệnh riêng của một gói | `docs/api-reference.md` trong gói; bản cho máy đọc: `docs/api-map.json` |
| Cùng một văn bản ở mọi gói | `examples/unified-demo.tex` và `.pdf` trong gói |

## Tạo gói mới

```bash
python tools/new_style.py notebook so-tay-ly --prefix stl --meaning "Sổ tay Vật lý"
```

Hai đối số đầu là loại và đặc điểm; số thứ tự được lấy tự động. Lệnh trên tạo một gói chạy được: tùy chọn chung, hai theme, một khung nền, adapter `tsbook`, theme cho TeX-Compute và tài liệu mẫu. Sau đó:

1. Sửa màu và khổ giấy ở `src/modules/<tiền tố>-design.sty`, khối ở `<tiền tố>-blocks.sty`.
2. Khai cách vẽ các lệnh `Book*` ở `<tiền tố>-tsbook.sty`. Lệnh chưa khai dùng bản dự phòng của lõi, nên làm dần được.
3. Chỉ để công khai thành phần mà `Book*` không có; còn lại đặt tên nội bộ `\<tiền tố>@…`. Thêm tên công khai nào thì cho nó vào `examples/showcase.tex` và `docs/api-reference.md`.
4. Đổi tùy chọn chung thì sửa `\BookPackageOptions` trong tệp điểm vào, rồi chạy các lệnh kiểm dưới đây và đẩy lên.
5. CI báo `CHƯA CÓ BẢN CHUẨN`: xem PDF trong kết quả CI, ưng thì chốt bằng `python tools/build.py bless <thư mục kết quả> --only book-XX`. Từ đó mọi thay đổi ảnh đều bị báo.
6. Mọi lệnh có tài liệu phải xuất hiện (trực tiếp hoặc qua lệnh khác) trong tài liệu khai ở `[baseline] docs`; lệnh không vẽ gì thì ghi `tên = "lý do"` trong `[baseline.exempt]`. T0 kiểm bằng `tools/coverage.py`.

## Kiểm

```bash
python tools/check.py api-map   # sinh lại bản đồ lệnh sau khi sửa src/
```

```bash
python tools/check.py fast      # kiểm tĩnh mọi gói, vài giây, không cần TeX
```

Phần cần TeX chạy trên GitHub Actions (`.github/workflows/ts-style.yml`): `build.py` so ảnh từng trang với bản chuẩn của mỗi gói; `conform.py` dựng cùng các văn bản `Book*` ở mọi gói, so số, nhãn, tham chiếu, và thử luôn một gói tạo từ khung mẫu.
