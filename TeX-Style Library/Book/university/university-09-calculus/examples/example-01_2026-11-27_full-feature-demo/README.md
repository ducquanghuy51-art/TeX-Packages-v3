# Demo 01 — toàn bộ tính năng của lớp `university-09-calculus` (2026-11-27)

Nội dung do bản demo tự viết, không chép từ sách gốc. Tên người phản biện, tài liệu bổ trợ và các dòng mục lục
"sample entry" là **hư cấu**. Ảnh do `figures/make_figures.py` sinh ra; ảnh chân dung chỉ là bóng người trung tính.

## Tệp

| Tệp | Nội dung |
|---|---|
| `main.pdf` (23 trang) | Sách thu nhỏ bằng tiếng Anh: phần đầu sách, 2 chương, phụ lục |
| `main.tex`, `parts/` | Mã nguồn |

## Biên dịch

```powershell
latexmk main.tex
```

## Bản đồ tính năng (số trang PDF của `main.pdf`)

| Trang | Nên kiểm |
|---|---|
| 1 | Mở phần đầu sách, `\calcetrunin`, `\calcetsubhead`, `calcetreviewers` 3 cột, `calcetwidepar` |
| 3 | `calcetsupplements`, địa chỉ web tự ngắt, `\calcetisbnline` |
| 5 | Mục lục tự động và dòng nhập tay (`\calcettocitem`, `\calcettocappendix`, `\calcettocweb`) |
| 7 | Mở chương: ảnh, ghi chú lề, hộp tóm tắt, `\calcetsectionintro`, `\subsection`, `\calcetmarginbox` |
| 8 | `calcetgraphpanel`, `\calcetmarginfigure`, `calcetdefinition`, `calcetexample`, `calcettable` |
| 9 | `calcetopentable`, `\calcetvdots`, `calcetwarning`, `calcetremark`, `\calcetexampledisplayend`, `\calcetbulletrow` |
| 10 | Quick Check và đáp án, `calcettheorem`, `calcetproof`, `\calcettechmastery`, chú thích chân trang, `align`, `\calcetsolution[...]` |
| 11 | `\calcetsubheading`, `calcetproof*`, `\calcetann`, `itemize`, `calcetnote` |
| 12 | `\calcetmarginphoto`, `\calcetsubfig`, bảng đặt `width=`, hình `dir=l` |
| 13 | Hình `dir=r`, `\calcetwidefigure`, `calcetbiography`, bắt đầu bộ bài tập |
| 14 | `\calcetexgroup`, biểu tượng graph/CAS, `calcetexparts`, `\calcetexroman`, `\calcetexfigure`, bảng bài tập, Focus on Concepts, ôn chương |
| 15 | Making Connections với dải nền |
| 17 | Chương 2: đoạn văn đứng trước mục đầu |
| 18–20 | `align*`, màu nhấn riêng cho một hộp (`accent=orange`), bảng tràn khối, `\calcetann` |
| 21 | Bộ bài tập đổi tên (`title=`), `\calcetexercise*` được cắt giữa hai cột |
| 23 | Phụ lục (`\appendix`) |

**Chưa có trong demo:** `\calcetoverlay`, `\calcetrule`, `\calcetsetup`, `\calcetsetlabel`, `\calcetmeasure`, các lệnh
vẽ cấp thấp (`\calcetsquare`, `\calcettri`, `\calcetlayer`), tùy chọn `draft`, `grid=on`, `oneside`,
`exset=newpage`, `fonts=licensed`, `math=stix`. Vì vậy demo phủ các lệnh viết sách, **không phải mọi lệnh công khai**.

## Lỗi của gói mà demo làm lộ ra (ĐÃ SỬA, 2026-11-27)

Lần dựng đầu làm lộ 5 lỗi mà bộ hồi quy khi đó không bắt được. Cả 5 đã sửa trong gói, mỗi lỗi có check hồi quy
(`LEAD-02` đến `LEAD-05`; chi tiết ở mục S của `docs/adr/ADR-register-addendum.md`). Demo không còn dùng cách né nào.

| # | Lỗi | Xem lại ở |
|---|---|---|
| 1 | `\label` đặt sau bảng trỏ sai mà không cảnh báo | Mọi tham chiếu tới bảng, ví dụ "Table 1.1.1" ở trang 8 |
| 2 | Nhãn `\calcetsubfig` nằm ở mép trái | Trang 12 |
| 3 | `\calcetbulletrow` dính hai cột; dấu ◀ rơi vào ô | Trang 9 |
| 4 | Tiêu đề "Quick Check Answers" nằm lẻ cuối trang | Trang 21 |
| 5 | Tiêu đề (mọi cấp, kể cả `\section`) có thể nằm lẻ cuối trang | Bản `mode=student`, "Limits involving radicals" |

## Nhận xét dàn trang (không tính là lỗi mã)

- Ở trang 10–11, khoảng trống giữa các hộp bị kéo giãn không đều để đáy các trang bằng nhau.
- Sau mỗi phần đầu sách và trước mỗi chương có trang trắng mang tiêu đề chạy (chương luôn mở ở trang lẻ).
- Bộ đếm ví dụ bắt đầu lại ở mỗi mục (ADR-11), nên "Example 1" xuất hiện nhiều lần trong một chương.

## Nên soát bằng mắt

Demo chỉ cho thấy gói chạy ra sao trên nội dung này. Nó **không** chứng minh PDF khớp sách gốc: việc đó cần chồng
trang mẫu và so màu, chưa làm.
