# Bảng từ tiếng Việt cho lệnh `Print` (đã duyệt)

Trạng thái: **đã duyệt**, bốn chỗ C1–C4 theo đề nghị. Bảng thật nằm ở `[words]` và `[words-inside]` trong `package.toml` của mỗi gói; mã ở `core/src/tccore-words.dtx`.

## Cách làm

- Chỉ lệnh `Print` đổi, và chỉ khi `locale=vi` (mặc định). `locale=en` in như cũ.
- `Val` và `\TCIf` giữ từ gốc, nên tài liệu đang so sánh với từ gốc không hỏng.
- Một từ có thể có nhiều nghĩa, nên dịch **theo từng trường**, không dịch theo từ.
- Từ do bạn đặt (tên biến cố, tên nhánh, nhãn cột...) không bị đụng tới.
- Giá trị nhập cho khóa (`trend=increasing`, `op=union`...) không đổi.

## 0. Bốn chỗ cần bạn chọn

| Mã | Chỗ | Đề nghị | Cách khác |
| :-- | :-- | :-- | :-- |
| C1 | `concave-up`, `concave-down` | bề lõm quay lên, bề lõm quay xuống | lõm, lồi (dễ nhầm: sách phổ thông cũ và sách đại học gọi ngược nhau) |
| C2 | `empty` (tập rỗng) | ký hiệu ∅ | chữ "rỗng" |
| C3 | `P(A and X)` trong bước giải của cây xác suất | P(A ∩ X) | P(AX) |
| C4 | `exists x in R: ...`, `forall x in R: ...` | ký hiệu ∃x ∈ ℝ, ∀x ∈ ℝ | chữ "tồn tại x thuộc R", "với mọi x thuộc R" |

## 1. Từ dùng ở nhiều gói

| Từ gốc | Nơi xuất hiện | In ra |
| :-- | :-- | :-- |
| `undefined` | mọi trường không có giá trị | không xác định |
| `empty` | tập nghiệm, tập hợp, khoảng, họ nghiệm | ∅ (xem C2) |
| `all` | điều kiện của tham số, tập nghiệm | mọi giá trị |
| `none` | điều kiện của tham số | không có giá trị nào |
| `none` | nghiệm tổng quát, `status` của phương trình, hệ | vô nghiệm |
| `none` | danh sách (tiệm cận, điểm, cặp, phản ví dụ, bước giải...) | không có |
| `none` | tính chẵn lẻ, xu hướng | xem từng gói |
| `infinity` khi đứng một mình | giới hạn, số kì | ∞ (đang có sẵn) |

## 2. fastfunc

| Trường | Từ gốc | In ra |
| :-- | :-- | :-- |
| `symmetry` | even / odd / none | chẵn / lẻ / không chẵn không lẻ |
| `root-count`, `turning-count` | infinite | vô số |
| `continuity` | continuous | liên tục |
| `continuity` | discontinuous: x = 1 | gián đoạn tại x = 1 |
| `differentiability` | differentiable | có đạo hàm |
| `differentiability` | not differentiable: x = 1 | không có đạo hàm tại x = 1 |
| `monotonic` | increasing: ... / decreasing: ... | đồng biến: ... / nghịch biến: ... |
| `concavity` | concave-up: ... / concave-down: ... | bề lõm quay lên: ... / bề lõm quay xuống: ... (xem C1) |
| `signs` | positive: ... / negative: ... | dương: ... / âm: ... |
| `func-class` | constant | hàm hằng |
| | linear | hàm bậc nhất |
| | quadratic | hàm bậc hai |
| | cubic | hàm bậc ba |
| | biquadratic | hàm trùng phương |
| | quartic | hàm bậc bốn |
| | polynomial | hàm đa thức |
| | linear-fractional | hàm phân thức bậc nhất trên bậc nhất |
| | quadratic-fractional | hàm phân thức bậc hai trên bậc nhất |
| | rational | hàm phân thức hữu tỉ |
| | power / irrational | hàm lũy thừa / hàm chứa căn |
| | exponential / logarithmic | hàm mũ / hàm lôgarit |
| | trigonometric | hàm lượng giác |
| | absolute-value | hàm chứa giá trị tuyệt đối |
| | piecewise / mixed | hàm cho bởi nhiều công thức / hàm hỗn hợp |
| `relation` | parallel / coincident | song song / trùng nhau |
| | intersecting / perpendicular | cắt nhau / vuông góc |
| `speeding-up`, `slowing-down` | none, empty | không có |
| `conic-type` | circle / ellipse / hyperbola / parabola | đường tròn / elip / hypebol / parabol |
| `cases` | all : 2 | mọi giá trị: 2 |
| `condition` | all / none | mọi giá trị / không có giá trị nào |
| `status` của ODE | ok / stopped | xong / dừng sớm |

## 3. fastgeo

| Trường | Từ gốc | In ra |
| :-- | :-- | :-- |
| `kind` của Conic | circle / ellipse / hyperbola / parabola | đường tròn / elip / hypebol / parabol |

Các trường khác của fastgeo là số, điểm và phương trình, không có từ nào.

## 4. fastgraph

| Trường | Từ gốc | In ra |
| :-- | :-- | :-- |
| `steps` của Tree | take A-B:4 / skip A-B:4 | lấy A-B:4 / bỏ A-B:4 |
| `steps` của Coloring | swap 1-2 from A | đổi màu 1-2 từ A |
| `invariant` | area | số ô |
| | chessboard | tô màu bàn cờ |
| | complex-roots | căn phức của đơn vị |
| | none | không có |
| `reason` | search | đã thử hết các cách |

## 5. fastlinalg

| Trường | Từ gốc | In ra |
| :-- | :-- | :-- |
| `status`, `generic-status`, `cases` của System | unique | nghiệm duy nhất |
| | none | vô nghiệm |
| | infinite | vô số nghiệm |
| | parametric | phụ thuộc tham số |
| `status` của Region | bounded / unbounded / empty | bị chặn / không bị chặn / miền rỗng |
| `max-status`, `min-status` | attained | đạt được |
| | unattained | không đạt được |
| | unbounded | không bị chặn |
| | infeasible | miền nghiệm rỗng |
| `status` của Reaction | balanced | cân bằng được |
| | none | không cân bằng được |
| | ambiguous | có nhiều cách cân bằng |

`true`, `false` trong bước thử điểm đã in là đúng, sai.

## 6. fastprob

| Trường | Từ gốc | In ra |
| :-- | :-- | :-- |
| `steps` của Tree | P(A and X) | P(A ∩ X) (xem C3) |
| `steps` của Tree | P(P or B) | P(P ∪ B) |

Tên biến cố, tên nhánh là của bạn đặt nên giữ nguyên.

## 7. fastseq

| Trường | Từ gốc | In ra |
| :-- | :-- | :-- |
| `trend` | increasing / decreasing | dãy tăng / dãy giảm |
| | non-decreasing / non-increasing | dãy không giảm / dãy không tăng |
| | constant | dãy không đổi |
| | none | không tăng không giảm |
| `limit-status` | finite | giới hạn hữu hạn |
| | infinite | giới hạn vô cực |
| | none | không có giới hạn |
| | unknown | chưa kết luận được |
| `limit` | none | không có |
| `limit-form` | constant / rational / radical | hằng / phân thức / căn thức |
| | exponential / power | mũ / lũy thừa |
| | logarithm / trig | lôgarit / lượng giác |
| | recurrence | truy hồi |
| `sum-kind` | polynomial | đa thức |
| | geometric | cấp số nhân |
| | telescoping | sai phân (các số hạng triệt tiêu) |
| | other | loại khác |
| `steps` | lim u_n | ký hiệu lim đứng, lim uₙ |

## 8. fastset

| Trường | Từ gốc | In ra |
| :-- | :-- | :-- |
| `kind` của RealSet | closed / open | đoạn / khoảng |
| | half-open | nửa khoảng |
| | ray | khoảng vô hạn một phía |
| | line | cả trục số |
| | singleton / finite | tập một phần tử / tập hữu hạn |
| | union | hợp của nhiều khoảng |
| | empty | tập rỗng |
| `result` của Logic | tautology | hằng đúng |
| | contradiction | hằng sai |
| | contingent | có khi đúng có khi sai |
| | equivalent / not-equivalent | tương đương / không tương đương |
| | valid / invalid | suy luận đúng / suy luận sai |
| `result`, `condition-kind` | necessary | điều kiện cần |
| | sufficient | điều kiện đủ |
| | necessary-and-sufficient | điều kiện cần và đủ |
| | neither | không cần cũng không đủ |
| `negation` và các dạng viết lại | !, &, \|, xor | ¬, ∧, ∨, ⊕ |
| | and / or giữa hai điều kiện | và / hoặc |
| | exists / forall ... in R | ∃ / ∀ ... ∈ ℝ (xem C4) |
| | -> / <-> / != | ⇒ / ⇔ / ≠ |
| `smallest` | N, Z, Q, R | ℕ, ℤ, ℚ, ℝ |
| `steps` của Relation | reflexive / symmetric | phản xạ / đối xứng |
| | antisymmetric / transitive | phản đối xứng / bắc cầu |
| | antisymmetric: has (1, 2), (2, 1) | phản đối xứng: sai, vì có (1, 2), (2, 1) |
| `steps` có kết luận chung | all: no | tất cả: sai |
| `steps` của Venn | union = ... / neither = ... | số phần tử của hợp = ... / không thuộc tập nào = ... |

## 9. faststat

| Trường | Từ gốc | In ra |
| :-- | :-- | :-- |
| `steps` | mean = ... | x̄ = ... |
| | variance = ... / sd = ... | s² = ... / s = ... |
| | median = ... | Mₑ = ... |
| | chi-square = ... | χ² = ... |
| | slope = ... / intercept = ... | hệ số góc = ... / tung độ gốc = ... |

Nhãn của dữ liệu là của bạn đặt nên giữ nguyên.

## 10. fasttrig

| Trường | Từ gốc | In ra |
| :-- | :-- | :-- |
| `status` của Equation, Inequality | solvable / none | có nghiệm / vô nghiệm |
| | all | nghiệm đúng với mọi giá trị |
| `general` | none | vô nghiệm |
| | all | mọi giá trị |
| `parity` | even / odd | chẵn / lẻ |
| | neither | không chẵn không lẻ |
| `status` của Triangle | unique | một tam giác |
| | ambiguous | hai tam giác |
| | none | không có tam giác nào |
| `steps` của Angle | quadrant 2 | góc phần tư thứ hai |
| `steps` của Wave | range = [-2, 4] | tập giá trị [-2, 4] |
| `steps` của Transform | left = ... / right = ... | vế trái = ... / vế phải = ... |
| `asymptotes`, `max-at`, `min-at`, `roots`, `excluded` | none | không có |

## 11. fastsample

Gói mẫu, không có từ nào.
