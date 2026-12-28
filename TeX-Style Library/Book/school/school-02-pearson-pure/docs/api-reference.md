# Tra cứu lệnh của `school-02-pearson-pure`

Trang này chỉ ghi phần **riêng** của gói. Bìa, mục lục, chương, định lý, ví dụ, bài tập, lời giải… viết bằng lệnh chung `Book*`: xem [hợp đồng `Book*`](../../../../core/docs/contract.md). Vị trí từng tên trong mã: [`api-map.json`](api-map.json).

Mẫu dùng đủ mọi tên dưới đây: [`examples/showcase.tex`](../examples/showcase.tex).

## Tùy chọn khi nạp

| Tùy chọn | Giá trị | Ý nghĩa |
| :--- | :--- | :--- |
| paper | `auto`, `a4` | `auto` là khổ sách 195 × 265 mm |
| draft | `true`, `false` | bỏ ảnh nền trang mở chương |

Các nhãn in sẵn theo `locale` của `tsbook`. Màu của gói, để vẽ hình: `cpStructure`, `cpText`, `cpTextMuted`, `cpKnowledgeFill`, `cpExplanationFill`, `cpExplanationText`, `cpPurple`.

## Trang mở chương và chỉ dẫn

| Tên | Ý nghĩa |
| :--- | :--- |
| `\cpprior{nội dung}` | thẻ kiểm tra kiến thức cũ ở trang mở chương; đặt **trước** `\BookChapter`, chỉ dùng cho chương đó |
| `\cplink{nơi đến}` | mũi tên phải sát lề, cuối dòng: chỉ tới mục học |
| `\cpback{nơi học}` | mũi tên trái trên dòng riêng sát lề: chỉ về kiến thức cũ |

## Khung nhắc

| Tên | Ý nghĩa |
| :--- | :--- |
| `\begin{cplinks}[vị trí][rộng]` | liên hệ với kiến thức khác |
| `\begin{cpnotation}[vị trí][rộng]` | giải thích ký hiệu |
| `\begin{cpproblemsolving}[vị trí][rộng]` | cách nghĩ khi giải toán |
| `\begin{cpcallout}[vị trí]{nhãn}[rộng]` | khung có nhãn tự đặt |
| `\cpsidebyside[rộng trái]{chữ}{nhãn}{nội dung khung}` | chữ bên trái, khung nhắc bên phải |
| `\begin{cpchallenge}[nhãn]` | hộp thử thách màu tím |

Vị trí: `i` (mặc định) đứng riêng sát lề phải; `f` để chữ chạy vòng quanh, đặt ngay trước đoạn văn dài, không đặt trong danh sách hay hộp. Bề rộng mặc định là 0,42 dòng.

Ở `cpcallout` và `\cpsidebyside`, nhãn `Links`, `Notation`, `Watch out`, `Hint`, `Problem-solving` cho kiểu khung tương ứng và in theo `locale`; nhãn khác in nguyên trong viên nhãn. Ghi chú, mẹo, cảnh báo rộng bằng dòng thì dùng `\BookNote`.

## Lời giải có chú thích

Dùng trong `BookSolution` của `BookExample`.

| Tên | Ý nghĩa |
| :--- | :--- |
| `\cpexstep{công thức}{chú thích}` | một dòng tính, nối bằng nét có chấm tới khung chú thích; chú thích trống thì dòng rộng hết khung |
| `\cpexstepcont{công thức}{chú thích}` | như trên, sát dòng trước |
| `\cpextextstep{chữ}{chú thích}` | dòng chữ thường |
| `\begin{cpexmethodblock}{tên}` | một cách giải, có thanh tên |
| `\begin{cpexmethodpair}` | hai cách giải đặt cạnh nhau |
| `\cpexmethodnext` | ngăn hai cách trong `cpexmethodpair` |

## Bài tập

| Tên | Ý nghĩa |
| :--- | :--- |
| `\cptag{chữ}` | huy hiệu ở lề, ngang số câu: `P` (giải quyết vấn đề), `E` (dạng đề thi), `E/P`; đặt **trước** `BookQuestion` |
| `\cpnocalc` | biển không dùng máy tính |
| `\cptasks[cột]{\task … \task …}` | ý nhỏ a, b, c xếp nhiều cột, mặc định 3 |

## Lỗi thường gặp

| Hiện tượng | Cách sửa |
| :--- | :--- |
| Nét nối chú thích lệch chỗ | biên dịch thêm một lượt |
| Khung `f` đè lên phần sau | đoạn văn đi kèm quá ngắn: dùng `i` hoặc `\cpsidebyside` |
