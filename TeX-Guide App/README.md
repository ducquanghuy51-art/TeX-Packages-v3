# TeX Guide

App trình bày hai thư viện của kho: cách dùng cho người viết, cách chạy bên trong cho người sửa mã. Kế hoạch: [plan-018](../docs/plans/plan-018_tex-guide-app.md).

## Xem

- Online: GitHub Pages, dựng lại mỗi khi `main` đổi.
- Bản của nhánh đang làm: nhánh `ci-report`, thư mục `previews/<nhánh>/guide/`. Tải về rồi mở `index.html`, không cần máy chủ.

## Thư mục

| Nơi | Nội dung |
| :--- | :--- |
| `content/guide.toml` | gói tính toán, demo, bài viết đã đưa vào app |
| `content/compute/<gói>.tex` | lời giới thiệu và ví dụ của từng đối tượng |
| `content/compute/notes.toml` | nghĩa của các trường kết quả |
| `content/book/commands.tex` | ví dụ của từng lệnh `Book*`, dựng với mọi kiểu sách |
| `content/book/styles/<kiểu>.tex` | lệnh riêng của một kiểu sách: nghĩa, đối số, khóa, ví dụ |
| `content/book/compare.toml` | bảng đối chiếu lệnh riêng của mọi kiểu sách, xếp theo nhu cầu |
| `content/themes.toml` | 8 hình mẫu, phân loại theme dùng chung, câu tả theme của từng sách |
| `content/demos/`, `content/pages/` | tài liệu mẫu, bài viết |
| `site/` | HTML, CSS, JavaScript của app |
| `content/ai/` | phần viết tay và dòng mẫu của các tệp trong `HUONG-DAN-AI/` |
| `tools/` | đọc mã nguồn, biên dịch ví dụ, ghép app, tự kiểm |

## Thêm nội dung

Ví dụ trong `content/compute/<gói>.tex` viết như sau; ví dụ đầu tiên của mỗi đối tượng cũng là nguồn của bảng giá trị:

```latex
%# Tree | Lời giới thiệu đối tượng.
%! Tree: Tên ví dụ
%> Ghi chú ngắn, có thể bỏ.
\ProbSolveTree{id=b, ...}
\ProbDrawTree{id=b}
%=
\ProbSolveTree{id=b, ...}
```

Phần sau dòng `%=` là cách viết thứ hai: phía trên gọi đối tượng theo tên (`points={A, B}`), phía dưới viết thẳng giá trị (`points={(-2, -1), (4, 3)}`). Khóa nhận đối tượng thì ví dụ có đủ hai cách; `fastgeo` đã theo, các gói khác theo khi làm lại lệnh. App hiện hai khung, CI chạy cả hai và báo lỗi nếu có trường khác nhau.

Kiểu sách không phải khai: app tự lấy mọi gói trong `TeX-Style Library/`, danh sách lệnh `Book*` lấy từ `contract.toml`. Ví dụ ở `content/book/commands.tex`, một lệnh có thể có nhiều ví dụ; mỗi khóa và mỗi giá trị khác mặc định phải có hình, thiếu là phép kiểm báo lỗi. Ảnh mà ví dụ gọi tên đặt ở `content/book/hinh/`. Ảnh từng lệnh do `tools/render.py` tự cắt khi CI chạy.

Lệnh riêng của một kiểu sách viết ở `content/book/styles/<kiểu>.tex`; kiểu chưa có tệp thì trang của nó hiện bảng tra `api-reference.md`:

```latex
%@ Tên nhóm
%# stgraph | Nghĩa của lệnh.
%- {chữ} | nghĩa đối số
%- align= | auto, t, c, b | auto | giá trị, mặc định, nghĩa của khóa
%- = tên_lệnh_khác            (chép các khóa của lệnh khác; thêm ` | khóa=giá trị` nếu mặc định khác)
%- ~ khóa | lý do             (khóa có trong mã nhưng cố ý không ghi)
%! stgraph: Tên ví dụ
%* cả trang                   (chỉ khi lệnh tự mở trang: ảnh lấy cả trang; thêm `| 2` để lấy trang có nội dung thứ hai; phần không dựng chung được thì ghi `%* chỉ mã | lý do`)
mã TeX
```

Tên không có ví dụ riêng là lệnh con của tên đứng trước, như `ststep` trong `ststrategy`. Phép kiểm đối chiếu tệp với `src/`: thiếu một tên, sai số đối số, thiếu khóa, hay có giá trị chưa có hình đều là lỗi. CI dựng mọi ví dụ ở bản giáo viên rồi cắt ảnh.

Mỗi lệnh riêng thuộc một nhu cầu trong `content/book/compare.toml`; trang `#/kieu-sach/lenh-rieng` lấy bảng đối chiếu từ đó. Thêm lệnh có ví dụ riêng thì ghi tên vào `commands` của nhu cầu phù hợp, hoặc thêm một `[[topic]]`; lệnh con tự đi theo lệnh đứng trước. Lệnh chưa xếp, ghi hai lần hay không còn trong mã đều là lỗi của `guide.py check`. Khóa `book` ghi lệnh chung gần nghĩa nhất.

Demo có hai loại. Dùng kiểu sách thì viết `\documentclass[style=none,mode=student]{tsbook}`, app tự dựng với mọi kiểu. Chỉ dùng gói tính toán thì viết lớp thường; thêm dòng `\newif\ifteacher \teacherfalse` nếu có bản giáo viên. Tên demo và bài viết ghi vào `content/guide.toml`.

Mỗi gói tính toán có một tệp hướng dẫn ngắn trong [`HUONG-DAN-AI/`](../HUONG-DAN-AI/README.md) cho AI và người mới. Tệp do `tools/ai_guide.py` sinh từ `package.toml`, `keys.toml`, ví dụ của web và `content/ai/`; khai báo đổi thì chạy lại lệnh đó. `content/ai/<gói>.txt` ghi mỗi kiểu nhập ít nhất một dòng mẫu, thiếu là phép kiểm báo lỗi, và CI biên dịch từng dòng.

Mỗi kiểu sách cũng có một tệp: phần chung ở `content/ai/sach.md`, hai tài liệu mẫu ở `content/ai/mau/`, lệnh chung lấy từ `contract.toml`, lệnh riêng từ `content/book/styles/`. CI đóng gói từng kiểu thành `tai-ve/<kiểu>.zip`, rồi biên dịch hai mẫu ngay trong thư mục giải nén, không đặt đường dẫn nào.

Theme hình (`#/tinh-toan/theme-hinh`) và tệp [design-002](../docs/design/design-002_draw-themes.md) cùng sinh từ các `\TCDefineTheme` trong kho và `content/themes.toml`. Thêm theme ngoài sách thì thêm một mục `[[shared]]`; thêm kiểu sách thì thêm một câu ở `[book]`; thiếu là phép kiểm báo lỗi. Sửa theme xong:

1. chạy `python "TeX-Guide App/tools/theme_page.py"`, đẩy nhánh;
2. CI vẽ lại hình, số đo khác bản đang lưu thì báo lỗi ở bước cuối;
3. chạy lại lệnh với `--take <nhánh>` để lấy hình và số đo mới, xem ảnh, đẩy lần nữa.

Danh sách hàm, bảng khóa, hợp đồng `Book*` và bản đồ mã nguồn ở phần Nhà phát triển do `tools/reference.py` đọc thẳng từ mã, không phải viết tay.

Trong bài viết, `<src path="..." find="...">` tạo liên kết tới đúng dòng mã, `<code-from path from to>` chép đoạn mã nguyên văn, `<example ref="gói/ĐốiTượng">` nhúng ví dụ. Đường dẫn hay dòng không còn thì phép kiểm báo lỗi.

## Kiểm

```bash
pip install pillow markdown
python "TeX-Guide App/tools/guide.py" check
```

Phần biên dịch TeX và mở thử mọi trang bằng trình duyệt chạy trên GitHub Actions (`tg-app.yml`). Muốn sửa giao diện ở máy thì dựng khung không cần TeX:

```bash
python "TeX-Guide App/tools/guide.py" build --draft --out dist
```
