# TeX Guide

App trình bày hai thư viện của kho: cách dùng cho người viết, cách chạy bên trong cho người sửa mã. Kế hoạch: [plan-018](../docs/plans/plan-018_tex-guide-app.md).

## Xem

- Online: GitHub Pages, dựng lại mỗi khi `main` đổi.
- Bản của nhánh đang làm: nhánh `ci-report`, thư mục `previews/<nhánh>/guide/`. Tải về rồi mở `index.html`, không cần máy chủ.

## Thư mục

| Nơi | Nội dung |
| :--- | :--- |
| `content/guide.toml` | gói, kiểu sách, demo, bài viết đã đưa vào app |
| `content/compute/<gói>.tex` | lời giới thiệu và ví dụ của từng đối tượng |
| `content/compute/notes.toml` | nghĩa của các trường kết quả |
| `content/demos/`, `content/pages/` | tài liệu mẫu, bài viết |
| `site/` | HTML, CSS, JavaScript của app |
| `tools/` | đọc mã nguồn, biên dịch ví dụ, ghép app, tự kiểm |

## Thêm nội dung

Ví dụ trong `content/compute/<gói>.tex` viết như sau; ví dụ đầu tiên của mỗi đối tượng cũng là nguồn của bảng giá trị:

```latex
%# Tree | Lời giới thiệu đối tượng.
%! Tree: Tên ví dụ
%> Ghi chú ngắn, có thể bỏ.
\ProbSolveTree{id=b, ...}
\ProbDrawTree{id=b}
```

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
