# Tra cứu lệnh của `school-13-secondary-math`

Trang này chỉ ghi phần **riêng** của gói. Bìa, mục lục, chương, định lý, ví dụ, bài tập, lời giải… viết bằng lệnh chung `Book*`: xem [hợp đồng `Book*`](../../../../core/docs/contract.md). Vị trí từng tên trong mã: [`api-map.json`](api-map.json).

Mẫu dùng đủ mọi tên dưới đây: [`examples/showcase.tex`](../examples/showcase.tex).

## Tùy chọn khi nạp

| Tùy chọn | Giá trị | Ý nghĩa |
| :--- | :--- | :--- |
| paper | 210x275, 195x255 | khổ sách (mm); mọi kích thước co giãn theo khổ |

Các tùy chọn chung khác chỉ có một giá trị ở gói này. `mode`, `locale` do `tsbook` xử lý.

## Đơn vị, màu, kiểu trang

| Tên | Ý nghĩa |
| :--- | :--- |
| `\mcsu` | đơn vị đo của gói: 1/1104 bề rộng trang; viết `40\mcsu` |
| `\mcstheme{tên}` | sang trang và đổi bộ màu: `front`, `ch1`, `ch2`, `ch3`, `back`; `\BookChapter` tự xoay vòng `ch1` đến `ch3` |
| `\mcssetmetric{khóa}{số U}` | đổi một số đo trong `src/def/mcs-metrics.def` |
| `\mcshero[outline]{chữ}` | sang trang và vẽ tiêu đề lớn đầu trang; `outline` nền trắng, `filled` nền đặc; không chiếm chỗ trong dòng chữ |

Màu theo bộ màu đang dùng: `mcsBase`, `mcsAccent`, `mcsPanel`, `mcsCheck`, `mcsPattern`. Kiểu trang cho `\pagestyle`: `mcs-front`, `mcs-chapter`, `mcs-opener`, `mcs-index`, `mcs-blank`.

## Hộp hoạt động

| Tên | Ý nghĩa |
| :--- | :--- |
| `\begin{mcscallout}[column]{loại}` | hộp có tab: `tech`, `invest`, `activity`; bề rộng `column` hoặc `full`; không ngắt trang |
| `\mcsboxhead{chữ}` | tiêu đề nhỏ trong hộp |
| `\mcsboxpart{nhãn}{chữ}` | ý có nhãn trong hộp |
| `\mcsurl{địa chỉ}` | địa chỉ web, in màu |
| `\begin{mcsclipping}` | mẩu báo, mép dưới như giấy xé |
| `\begin{mcsdual}[khóa]` | panel đôi hai bên đánh số song song, đặt theo tọa độ trang |
| `\mcspair[cao][baseline]{trái}{phải}` | một hàng của `mcsdual`; `\mcspair*` không đánh số |

Khóa của `mcsdual` (số đo tính bằng U):

| Khóa | Mặc định | Ý nghĩa |
| :--- | :--- | :--- |
| part | `only` | mảnh: `only`, `first`, `middle`, `last`; mảnh sau kế thừa `width`, `split` |
| top, left, width | theo trang | vị trí và bề rộng khung |
| split | theo gói | vị trí vạch chia hai bên |
| bottom | `0` | cố định đáy khung; `0` là tự co |
| tab, tabwidth, tabup, tabshift | trống, theo gói | chữ trên tab, bề rộng, độ nhô, độ lệch |
| lefthead, righthead, head | trống, theo gói | tiêu đề hai bên và baseline của chúng |
| next, righttext, rightnum | theo gói | vị trí nút chuyển trang, chữ và số bên phải |
| norules | tắt | bỏ nét ngăn giữa các hàng |

## Bảng, ký hiệu và hình toán

| Tên | Ý nghĩa |
| :--- | :--- |
| `\begin{mcsdatatable}[kiểu chữ]{cột}{cao hàng}` | bảng số liệu tô xen kẽ cột; cột viết theo `tabularray`, cao hàng tính bằng U |
| `\begin{mcsgridtable}{cột}{cao hàng}` | bảng lưới, hàng đầu và cột đầu in đậm |
| `\mcsneg` | dấu âm viết cao, đứng trước số: `$\mcsneg 3$` |
| `\mcsblank` | ô trống cần điền |
| `\mcskey{chữ}` | phím máy tính |
| `\mcsqbox{số}` | số câu đóng khung; `\mcsqbox*` là khung nền đặc |
| `\mcsdotleader` | đường chấm hết bề rộng |
| `\mcsnote[mũi tên]{chữ}` | chú thích nền xanh có mũi tên lên trên |
| `\mcscellgrid{cột}{hàng}{cạnh}{màu}` | lưới ô vuông |
| `\mcsnumberline{khoảng}{nhãn}{bước nhảy}` | trục số |
| `\mcsjump{từ}{đến}{cao}{nhãn}` | bước nhảy trên trục số; cao âm thì vẽ phía dưới |
| `\mcsaxistable{tên cột}{tên hàng}{cột/hàng/trị}` | bảng hai trục |
| `\mcsdial{rx}{ry}{góc đầu}{góc giữa nhãn}{vạch nhỏ}{nhãn}{góc kim}{dài kim}` | mặt đồng hồ đo |
| `\mcsruler{khoảng}{vạch nhỏ}{nhãn}{vị trí kim}{đuôi x}{đuôi y}` | thước có kim chỉ |
| `\mcsthermometer{rộng}{cao một độ}{vạch nhỏ}{nhãn}{mức}` | nhiệt kế |

`\mcsnumberline`, `\mcsaxistable`, `\mcsdial`, `\mcsruler`, `\mcsthermometer` vẽ quanh chỗ gọi và **không chiếm chỗ**: tự chừa khoảng bằng `\vspace`.

## Đặt theo tọa độ trang

Gốc ở góc trên bên trái trang, đơn vị U. Các lệnh này không chiếm chỗ trong dòng chữ.

| Tên | Ý nghĩa |
| :--- | :--- |
| `\mcsbubble[kiểu chữ][baseline]{x0}{y0}{x1}{y1}{đuôi x}{đuôi y}{chữ}` | bóng thoại |
| `\mcspinnedphoto{x}{y}{rộng}{cao}{góc}` | khung ảnh ghim, hiện là hình giữ chỗ |

## Trang chỉ mục

| Tên | Ý nghĩa |
| :--- | :--- |
| `\mcsindexpage[top=, bottom=]{cột 1}{cột 2}{cột 3}{cột 4}` | trang chỉ mục bốn cột; `bottom` khác `0` thì các cột giãn cho bằng đáy |
| `\mcsentry[cấp]{chữ}` | một mục, cấp `0`, `1`, `2` |
| `\mcsseealso[cấp]{chữ}` | dòng "xem thêm" |
| `\mcsindexgap` | khoảng ngăn hai nhóm chữ cái |
| `\mcsindexragged` | cột này không giãn cho bằng đáy |

## Lỗi thường gặp

| Thông báo | Cách sửa |
| :--- | :--- |
| Panel đôi tràn quá vùng thân | chia hàng sang mảnh sau: `part=first` rồi `part=last` |
| Nội dung panel đôi cao quá đáy đã khai | bớt hàng hoặc tăng `bottom` |
| Cột chỉ mục tràn vùng thân, thấp hơn đáy đã khai | chuyển mục sang cột sau |
| Loại hộp không có, bộ màu không tồn tại | dùng một trong các tên ở bảng trên |
