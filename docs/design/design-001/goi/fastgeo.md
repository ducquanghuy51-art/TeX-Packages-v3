# `fastgeo`: gói cũ, gói hiện nay, chuẩn mới

Sinh bằng `python3 docs/design/design-001/kiem.py`; sửa ở `cach-viet-moi.txt` và `goi/*.map`, không sửa tay tệp này. Ghi `bỏ` hoặc ý kiến vào cột *Bạn quyết*; để trống là đồng ý.

| Phần | Số lượng |
| :--- | :--- |
| 1. Lệnh cũ | 155: 137 có cách viết mới, 6 đã có cách khác thay, 12 đề nghị không khôi phục |
| 2. Khóa cũ, đếm theo từng họ | 713 |
| 3. Giá trị lựa chọn cũ | 311 |
| 4. Trường kết quả cũ | 30 |
| 5. Gói hiện nay | 8 đối tượng, 24 lệnh, 16 khóa, 35 trường |
| 6. Chuẩn mới | 16 đối tượng |

## 1. Từng lệnh cũ

Dòng thứ hai trong ô đầu là một lời gọi thật ở tài liệu hoặc bài test cũ; không có thì là chữ ký.

### 1. Cấu hình, Phiên bản & Phạm vi

| Lệnh cũ | Công dụng | Gói hiện nay | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- | :--- | :--- |
| `\GeoClearWorkspace` | Quên toàn bộ đối tượng đã đăng ký trong workspace. | lệnh chung | `\GeoClear{}`: không ghi `id` thì xóa hết đối tượng của gói |  |
| `\GeoRequireVersion`<br>`` \GeoRequireVersion{2.3} `` | Gói giao diện gọi lệnh này ngay sau \RequirePackage{fastgeo}: một lỗi khi bản fastgeo đang nạp cũ hơn bản yêu cầu; im lặng nếu bằng hoặc mới hơn. | đã bỏ | đã thay: ngày tối thiểu viết ở `\usepackage{gói}[năm/tháng/ngày]` của LaTeX |  |
| `\GeoScopeBegin` | Ghi mốc đối tượng hiện tại để các đối tượng tạo sau mốc được quên khi kết thúc scope. | lệnh chung | `\begin{GeoScope}[…]` |  |
| `\GeoScopeEnd` | Đóng scope trong cùng và quên các đối tượng tạo sau mốc tương ứng; không khôi phục giá trị cũ của ID bị ghi đè. | lệnh chung | `\end{GeoScope}` |  |
| `\GeoSetSeed`<br>`` \GeoSetSeed{2026} `` | Đặt hạt giống số nguyên cho bộ sinh điểm ngẫu nhiên để tái lập cấu hình. | mất | khóa seed của `\GeoSolvePoint{random-on, seed}` |  |
| `\GeoSetup`<br>`` \GeoSetup{on-error=warning,overwrite=warn,tol=1e-9} `` | Thiết lập chính sách báo lỗi, ghi đè ID, dung sai và chế độ tương thích. | lệnh chung | giữ: `\GeoSetup{khóa=giá trị}` |  |
| `\GeoSetupPop` | Khôi phục bộ giá trị thiết lập đã lưu gần nhất bởi \GeoSetupPush. | lệnh chung | `\end{GeoScope}` |  |
| `\GeoSetupPush` | Lưu các giá trị thiết lập hiện hành của \GeoSetup vào ngăn xếp (on-error, overwrite, legacy-zero, tol, assert-legacy, snap-zero, surd-search, triangle-objects, compat). | lệnh chung | `\begin{GeoScope}[khóa=giá trị]`: thiết lập chỉ có tác dụng trong môi trường |  |
| `\GeoVersion`<br>`` \GeoVersion{} `` | Trả về phiên bản package dưới dạng văn bản có thể khai triển. | đã bỏ | không giữ: số phiên bản và ngày có trong tệp log của LaTeX |  |
| `\GeoVersionDate` | Trả về ngày phát hành theo dạng yyyy/mm/dd; có thể khai triển. | đã bỏ | không giữ: số phiên bản và ngày có trong tệp log của LaTeX |  |

### 2. Khởi tạo Đối tượng Cơ bản

| Lệnh cũ | Công dụng | Gói hiện nay | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- | :--- | :--- |
| `\GeoArc`<br>`` \GeoArc{id=Arc,center=A,radius=2,start-angle=0,end-angle=90} `` | Tạo cung tròn từ đường tròn hoặc tâm–bán kính và hai góc, hay từ các điểm/điều kiện dây cung. | mất | `\GeoSolveArc{circle, from-angle, to-angle}` |  |
| `\GeoCircle`<br>`` \GeoCircle{id=K,center=A,radius=2} `` | Tạo đường tròn 2D từ tâm, bán kính, đường kính, các điểm đi qua hoặc một phép dựng đường tròn chuyên biệt. | một phần: còn center, radius, points; mất đường kính theo điểm khác, tiếp xúc, đồng tâm, chùm | `\GeoDefineCircle{center, radius}`, và mọi kiểu nhập khác của Circle |  |
| `\GeoConic`<br>`` \GeoConic{id=E,type=ellipse,center=A,a=3,b=2} `` | Tạo conic dạng ellipse, hyperbola hoặc parabola, từ tham số hình học, phương trình hoặc năm điểm. | một phần: chỉ elip theo tâm và hai bán trục, trục song song hệ trục | `\GeoSolveConic{eq}` hoặc `\GeoSolveConic{points}` |  |
| `\GeoEllipse`<br>`` \GeoEllipse{id=E,center=A,a=3,b=2} `` | Gọi bộ dựng conic với type=ellipse; có thể đặt tâm và bán trục hoặc hai tiêu điểm và tổng khoảng cách. | một phần: chỉ elip theo tâm và hai bán trục, trục song song hệ trục | `\GeoSolveConic{kind=ellipse, semi-axes, center, angle}` |  |
| `\GeoHyperbola`<br>`` \GeoHyperbola{id=H,center=A,a=3,b=2} `` | Gọi bộ dựng conic với type=hyperbola; có thể dùng tâm và bán trục hoặc tiêu điểm và hiệu khoảng cách. | mất | `\GeoSolveConic{kind=hyperbola, semi-axes, center, angle}` |  |
| `\GeoLine`<br>`` \GeoLine{id=L,through={A,B}} `` | Tạo đường thẳng 2D/3D từ các điểm, phương trình, vector, điều kiện vuông góc/song song hoặc phép dựng chuyên biệt. | một phần: chỉ còn points và eq; mất song song, vuông góc, phân giác, trung trực, tiếp tuyến | `\GeoDefineLine{points}`, và mọi kiểu nhập khác của Line |  |
| `\GeoParabola`<br>`` \GeoParabola{id=Pa,center=A,p=2} `` | Gọi bộ dựng conic với type=parabola. | mất | `\GeoSolveConic{vertex, focal-parameter, angle}` hoặc `\GeoSolveConic{focus, directrix}` |  |
| `\GeoPlane`<br>`` \GeoPlane{id=Pi,point=A,normal={0,0,1}} `` | Tạo mặt phẳng 3D theo phương trình, điểm và pháp tuyến, ba điểm hoặc quan hệ với các đối tượng khác. | mất | `\GeoDefinePlane{points}`, và mọi kiểu nhập khác của Plane |  |
| `\GeoPoint`<br>`` \GeoPoint{id=A,pos={1,2}} `` | Tạo điểm 2D/3D từ tọa độ, phép dựng, phép biến hình hoặc bộ sinh ngẫu nhiên. | một phần: chỉ còn coords; bản cũ có hơn 60 khóa: trên đường, giao điểm, cực, tỉ số, ngẫu nhiên… | `\GeoDefinePoint{coords}`, và mọi kiểu nhập khác của Point |  |
| `\GeoRealize`<br>`` \GeoRealize{T_Ha} `` | Dựng ngay các đối tượng con chưa có của tam giác lean. | mất | đã thay: tâm và tam giác con là trường của Triangle, luôn có sẵn, không cần dựng riêng |  |
| `\GeoSector`<br>`` \GeoSector{id=Sec,center=A,radius=2,start-angle=0,end-angle=90} `` | Tạo miền quạt tròn, viên phân hoặc vành khăn theo type=sector, segment, annulus. | mất | `\GeoSolveArc{circle, from-angle, to-angle, shape=sector}` |  |
| `\GeoSphere`<br>`` \GeoSphere{id=S,center=O,radius=3} `` | Tạo mặt cầu 3D; dùng chung họ khóa fastgeo/hypersphere với đường tròn. | một phần: chỉ tâm và bán kính | `\GeoSolveSphere{center, radius}`, và mọi kiểu nhập khác của Sphere |  |
| `\GeoTriangle`<br>`` \GeoTriangle{id=T,points={A,B,C}} `` | Tạo tam giác từ ba điểm, tính các đại lượng và tạo các đối tượng con theo mức chi tiết. | một phần: còn 4 tâm; bản cũ có hơn 25 tâm đặc biệt, cạnh và góc cho trước | `\GeoSolveTriangle{points}` hoặc `\GeoSolveTriangle{sides, angles}` |  |
| `\GeoVector`<br>`` \GeoVector{id=V, from=A, to=C, unit=true} `` | Tạo vector bằng cách gọi bộ dựng điểm với type=vector. | mất | `\GeoDefineLine{points}`; vẽ bằng `\GeoDrawLine{extent=vector}` |  |

### 3. Dựng hình Cơ bản & Tam giác THPT

| Lệnh cũ | Công dụng | Gói hiện nay | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- | :--- | :--- |
| `\GeoAngleBisector`<br>`` \GeoAngleBisector{id=Bi, vertex=A, between={B,C}, foot=Fb} `` | Dựng đường phân giác trong tại điểm đầu tiên A của góc $BAC$. | mất | `\GeoSolveLine{bisects}`, ba điểm với đỉnh ở giữa; mặc định là phân giác trong |  |
| `\GeoAngleBisectorEx`<br>`` \GeoAngleBisectorEx{id=Be, vertex=A, between={B,C}, foot=Fe} `` | Dựng đường phân giác ngoài tại A. | mất | `\GeoSolveLine{bisects, side=external}` |  |
| `\GeoCircumcenterFromPoints`<br>`` \GeoCircumcenterFromPoints{id=O, of={A,B,C}, radius=R} `` | Dựng tâm ngoại tiếp từ ba điểm, tùy chọn lưu bán kính vào một scalar. | đủ: Triangle circumcenter, orthocenter | trường Triangle.circumcenter |  |
| `\GeoDivideSegment`<br>`` \GeoDivideSegment{id=S1,of={A,B},ratio=-3} `` | Dựng điểm P=(A-rB)/(1-r) theo tỉ số đại số r. | mất | `\GeoSolvePoint{divides, ratio}` |  |
| `\GeoIncenterAndContacts`<br>`` \GeoIncenterAndContacts{id=I, contacts={Ta,Tb,Tc}, radius=rIn, of={A,B,C}} `` | Dựng tâm nội tiếp và ba tiếp điểm trên các cạnh BC, CA, AB theo thứ tự. | một phần: có tâm nội tiếp, không có tiếp điểm | trường Triangle.incenter, Triangle.contacts, Triangle.inradius |  |
| `\GeoMidpoint`<br>`` \GeoMidpoint{id=M, points={A,C}} `` | Dựng trung điểm của hai điểm bằng dạng vị trí hoặc dạng key–value. | mất | `\GeoSolvePoint{midpoint-of}` |  |
| `\GeoOrthocenter`<br>`` \GeoOrthocenter{id=H, of={A,B,C}} `` | Dựng trực tâm của tam giác có ba đỉnh cho trước. | đủ: Triangle circumcenter, orthocenter | trường Triangle.orthocenter |  |
| `\GeoPerpendicularLineFromPoints`<br>`` \GeoPerpendicularLineFromPoints{id=Lp, through=P, perpendicular-to={A,B}} `` | Dựng đường thẳng phẳng qua P và vuông góc với đường AB. | mất | `\GeoSolveLine{through, perpendicular-to}` |  |
| `\GeoPointReflect`<br>`` \GeoPointReflect{id=Q, point=P, across=L} `` | Dạng vị trí của phép phản xạ: Q là ảnh của P qua đối tượng across, có thể là điểm, đường hoặc mặt phẳng. | một phần: chỉ biến một điểm; bản cũ biến cả đường, đường tròn, hình | `\GeoSolveTransform{kind=line-reflection, object, axis}` |  |

### 4. Hình học Tam giác & Olympiad

| Lệnh cũ | Công dụng | Gói hiện nay | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- | :--- | :--- |
| `\GeoDesarguesAxis`<br>`` \GeoDesarguesAxis{id=DA, through={T1,T2}} `` | Dựng trục Desargues của hai tam giác phối cảnh, chứa các giao điểm của những cặp cạnh tương ứng. | mất | `\GeoSolveTheorem{kind=desargues, objects}` |  |
| `\GeoDrozFarnyLine`<br>`` \GeoDrozFarnyLine{id=Df,in=T,angle=30} `` | Dựng đường Droz–Farny từ hai đường vuông góc qua trực tâm. Hướng đường đầu được chọn bằng angle hoặc line. | mất | `\GeoSolveLine{triangle, which=droz-farny, at}` |  |
| `\GeoExMixtilinearCircle`<br>`` \GeoExMixtilinearCircle{id=Ke,in=T} `` | Dựng đường tròn mixtilinear bàng tiếp tại đỉnh chọn của tam giác, tiếp xúc với hai đường cạnh và tiếp xúc ngoài đường tròn ngoại tiếp. | mất | `\GeoSolveCircle{triangle, which=ex-mixtilinear-a}` |  |
| `\GeoGergonnePoint`<br>`` \GeoGergonnePoint{id=Ge,in=T} `` | Dựng điểm Gergonne của tam giác: giao ba đường nối đỉnh với tiếp điểm nội tiếp trên cạnh đối diện. | mất | trường Triangle.gergonne |  |
| `\GeoHaggeCircle`<br>`` \GeoHaggeCircle{id=Kh,in=T,point=P} `` | Dựng đường tròn Hagge của điểm P đối với tam giác. | mất | `\GeoSolveCircle{triangle, which=hagge, at}` |  |
| `\GeoLemoineAxis`<br>`` \GeoLemoineAxis{id=Lm,in=T} `` | Dựng trục Lemoine bằng các giao điểm của tiếp tuyến tại đỉnh với đường cạnh đối diện. | mất | `\GeoSolveLine{triangle, which=lemoine}` |  |
| `\GeoMiquelPoint`<br>`` \GeoMiquelPoint{id=Mq,of={L1,L2,L3,L4}} `` | Dựng điểm Miquel của bốn đường thẳng ở vị trí tổng quát, là điểm chung của các đường tròn ngoại tiếp tam giác tạo bởi chúng. | mất | `\GeoSolveTheorem{kind=miquel, objects}` |  |
| `\GeoMongeLine`<br>`` \GeoMongeLine{id=Mo, circles={K1,K2,K3}} `` | Dựng đường Monge qua ba tâm vị tự ngoài của ba cặp đường tròn. | mất | `\GeoSolveTheorem{kind=monge, objects}` |  |
| `\GeoNagelPoint`<br>`` \GeoNagelPoint{id=Na,in=T} `` | Dựng điểm Nagel của tam giác, có tọa độ trọng tâm (s-a:s-b:s-c). | mất | trường Triangle.nagel |  |
| `\GeoNewtonLine`<br>`` \GeoNewtonLine{id=N, through={A,B,C,D}} `` | Dựng đường Newton–Gauss của tứ giác toàn phần qua trung điểm các đường chéo. | mất | `\GeoSolveTheorem{kind=newton, points}` |  |
| `\GeoOrthopole`<br>`` \GeoOrthopole{id=Op,in=T,line=L} `` | Dựng cực trực giao của một đường thẳng đối với tam giác bằng các hình chiếu của ba đỉnh và các đường vuông góc tương ứng. | mất | `\GeoSolvePoint{triangle, which=orthopole, line}` |  |
| `\GeoPappusLine`<br>`` \GeoPappusLine[id=L]{A1,A2,A3;B1,B2,B3} `` | Dựng đường Pappus của hai bộ ba điểm thẳng hàng. | mất | `\GeoSolveTheorem{kind=pappus, points}` |  |
| `\GeoPascalLine`<br>`` \GeoPascalLine{id=Pa, through={p1,p2,p3,p4,p5,p6}, intersections={X,Y,Z}} `` | Dựng đường Pascal của sáu điểm trên conic theo thứ tự lục giác. | mất | `\GeoSolveTheorem{kind=pascal, points}` |  |
| `\GeoPointBarycentric`<br>`` \GeoPointBarycentric{id=Pb,in={A,B,C},barycentric={1,2,3}} `` | Dựng điểm theo ba trọng số barycentric đối với ba đỉnh tam giác. | mất | `\GeoSolvePoint{weights, triangle, system=barycentric}` |  |
| `\GeoPointTrilinear`<br>`` \GeoPointTrilinear{id=Pt,in={A,B,C},trilinear={1,2,3}} `` | Dựng điểm theo tọa độ tam tuyến x:y:z, tương đương trọng số barycentric ax:by:cz. | mất | `\GeoSolvePoint{weights, triangle, system=trilinear}` |  |
| `\GeoSchifflerPoint`<br>`` \GeoSchifflerPoint{id=Sc,in=T} `` | Dựng điểm Schiffler của tam giác, nơi đồng quy các đường Euler của ABC, IBC, ICA, IAB với I là tâm nội tiếp. | mất | trường Triangle.schiffler |  |
| `\GeoSimsonLine`<br>`` \GeoSimsonLine{id=Sm,point=P,in=U} `` | Dựng đường qua các chân chiếu của P lên ba đường cạnh tam giác. | mất | `\GeoSolveLine{triangle, which=simson, at}` |  |
| `\GeoSteinerLine`<br>`` \GeoSteinerLine{id=St,point=P,in=U} `` | Dựng đường qua các ảnh phản xạ của P trên ba đường cạnh khi P thuộc đường tròn ngoại tiếp. | mất | `\GeoSolveLine{triangle, which=steiner, at}` |  |
| `\GeoTerquemCircle`<br>`` \GeoTerquemCircle{id=Kt,in=T,point=P} `` | Dựng đường tròn đi qua ba chân cevian của điểm P đối với tam giác. | mất | `\GeoSolveCircle{triangle, which=terquem, at}` |  |
| `\GeoTerquemPoint`<br>`` \GeoTerquemPoint{id=Qt,in=T,point=P} `` | Dựng điểm Terquem từ các giao điểm thứ hai của đường tròn cevian với ba đường cạnh. | mất | `\GeoSolvePoint{triangle, which=terquem, at}` |  |
| `\GeoTerquemPoints`<br>`` \GeoTerquemPoints{id=Qs,in=T,point=P} `` | Tên đồng nghĩa của GeoTerquemPoint; lệnh tạo một điểm, không phải một cặp điểm. | mất | trường Circle.center của `\GeoSolveCircle{triangle, which=terquem, at}`, rồi `\GeoSolvePoint{meet, index}` |  |
| `\GeoToBarycentric`<br>`` \GeoToBarycentric{point=Pb,triangle={A,B,C},out={u,v,w}} `` | Chuyển một điểm sang ba tọa độ trọng tâm chuẩn hóa có tổng bằng 1 và lưu vào ba scalar. | mất | trường Point.barycentric của `\GeoSolvePoint{coords, triangle}` |  |

### 5. Phép Biến hình & Xạ ảnh

| Lệnh cũ | Công dụng | Gói hiện nay | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- | :--- | :--- |
| `\GeoGlideReflection`<br>`` \GeoGlideReflection{id=Q, point=P, across=Ax, vector={2,0}} `` | Phản xạ đối tượng (point, line, circle, object) qua đường (across=/axis=) rồi tịnh tiến theo thành phần vector song song với đường đó. | mất | `\GeoSolveTransform{kind=glide-reflection, object, axis, vector}` |  |
| `\GeoHarmonicConjugate`<br>`` \GeoHarmonicConjugate{id=H1,of={A,B},point=X} `` | Dựng điểm D liên hợp điều hòa với C đối với A và B, thỏa tỉ số kép (A,B;C,D)=-1. | mất | `\GeoSolvePoint{harmonic-of}` |  |
| `\GeoHarmonicPoint`<br>`` \GeoHarmonicPoint{id=H2,of={A,B},point=X} `` | Tên đồng nghĩa của GeoHarmonicConjugate. | mất | `\GeoSolvePoint{harmonic-of}` |  |
| `\GeoHomotheticCenter`<br>`` \GeoHomotheticCenter{id=S,of={K1,K2},branch=internal} `` | Tên đồng nghĩa của GeoHomothetyCenter. | mất | `\GeoSolvePoint{similarity-of, side}` |  |
| `\GeoHomothety`<br>`` \GeoHomothety{id=Q, center=O, point=P, ratio=2.5} `` | Tạo ảnh P' = O + k(P-O) của điểm, đường thẳng phẳng hoặc đường tròn phẳng qua phép vị tự tâm O, tỉ số k. | một phần: chỉ biến một điểm; bản cũ biến cả đường, đường tròn, hình | `\GeoSolveTransform{kind=homothety, object, center, ratio}` |  |
| `\GeoHomothetyCenter`<br>`` \GeoHomothetyCenter{id=H, of={K1,K2}, branch=external} `` | Dựng tâm vị tự ngoài hoặc trong của hai đường tròn theo branch=external hoặc internal. | mất | `\GeoSolveTransform{kind=between, from-object, to-object}`, trường Transform.center |  |
| `\GeoInversion`<br>`` \GeoInversion{id=Q, point=P, circle=K} `` | Tạo ảnh nghịch đảo của điểm, đường thẳng phẳng hoặc đường tròn phẳng (object=) qua đường tròn (circle=) hoặc mặt cầu (điểm 3D). | mất | `\GeoSolveTransform{kind=inversion, object, circle}` |  |
| `\GeoPointReflection`<br>`` \GeoPointReflection{id=Q,point=P,across=L} `` | Tên đồng nghĩa 100% của \GeoPointReflection; hỗ trợ đối xứng trục/tâm/mặt phẳng (điểm) cho point, line, circle, object. | một phần: chỉ biến một điểm; bản cũ biến cả đường, đường tròn, hình | `\GeoSolveTransform{kind=point-reflection, object, center}` |  |
| `\GeoPolarLine`<br>`` \GeoPolarLine{id=Pl,circle=K,point=P} `` | Dựng đường đối cực của điểm đối với đường tròn. | mất | `\GeoSolveLine{polar-of, circle}` |  |
| `\GeoPolePoint`<br>`` \GeoPolePoint{id=Po,circle=K,line=M} `` | Dựng điểm cực của đường thẳng đối với đường tròn. | mất | `\GeoSolvePoint{pole-of, circle}` |  |
| `\GeoReflection`<br>`` \GeoReflection{id=K2,circle=K,across=M} `` | Tên đồng nghĩa 100% của \GeoPointReflection; hỗ trợ đối xứng trục/tâm/mặt phẳng (điểm) cho point, line, circle, object. | một phần: chỉ biến một điểm; bản cũ biến cả đường, đường tròn, hình | `\GeoSolveTransform{kind=point-reflection, object, center}` |  |
| `\GeoRotation`<br>`` \GeoRotation{id=P2,point=Q,center=O,angle=90} `` | Quay điểm (2D hoặc 3D quanh axis=), đường thẳng phẳng hoặc đường tròn phẳng một góc angle (độ, ngược chiều kim đồng hồ) quanh center. | một phần: chỉ biến một điểm; bản cũ biến cả đường, đường tròn, hình | `\GeoSolveTransform{kind=rotation, object, center, angle}` |  |
| `\GeoSimilarityCenter`<br>`` \GeoSimilarityCenter{id=S, segment1={A,B}, segment2={C,D}} `` | Tên đồng nghĩa của GeoSpiralCenter. | mất | `\GeoSolveTransform{kind=between, from-object, to-object}`, trường Transform.center |  |
| `\GeoSpiral`<br>`` \GeoSpiral{id=A2,point=A,center=O,angle=90,ratio=2} `` | Thực hiện phép vị tự quay (spiral similarity) tâm center, góc angle, tỉ số ratio cho point, line, circle, object trong mặt phẳng 2D. | mất | `\GeoSolveTransform{kind=spiral, object, center, angle, ratio}` |  |
| `\GeoSpiralCenter`<br>`` \GeoSpiralCenter{id=S, segment1={A,B}, segment2={C,D}} `` | Dựng tâm đồng dạng thuận ánh xạ đầu mút của đoạn thứ nhất sang đầu mút tương ứng của đoạn thứ hai. | mất | `\GeoSolveTransform{kind=between, from-object, to-object}`, trường Transform.center |  |
| `\GeoTranslation`<br>`` \GeoTranslation{id=Q, point=P, vector={3,-1}} `` | Tạo ảnh của điểm, đường thẳng phẳng hoặc đường tròn phẳng qua phép tịnh tiến theo vector cho trước. | một phần: chỉ biến một điểm; bản cũ biến cả đường, đường tròn, hình | `\GeoSolveTransform{kind=translation, object, vector}` |  |

### 6. Đo lường, Tối ưu & Quét Tham số

| Lệnh cũ | Công dụng | Gói hiện nay | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- | :--- | :--- |
| `\GeoDistanceVal`<br>`` \GeoDistanceVal{A}{B} `` | Expandable: trả về giá trị số học khoảng cách giữa hai điểm A, B (hoặc nan nếu chưa tồn tại) | một phần: chỉ từ một điểm tới gốc, hoặc độ dài đoạn của Line | `\GeoSolveMeasure{kind=distance, objects}` |  |
| `\GeoLocusPlot`<br>`` \GeoLocusPlot[red,thick]{var=u,from=0,to=6.2831853,steps=40,point=P,cycle=true,path-out=ell} {\GeoPoint{id=P,pos={3*cos(\u),2*sin(\u)}}} `` | Chạy thân mã qua các giá trị tham số và nối các vị trí của điểm thành quỹ tích TikZ. | mất | `\GeoDrawLocus{point, var, domain}` |  |
| `\GeoOptimize`<br>`` \GeoOptimize{var=\tv,from=0,to=3,steps=30,mode=max,target=M.y,opt-var-out=bestT,opt-val-out=bestY} {\GeoPoint{id=M,pos={\tv,3-(\tv-1)^2}}} `` | Lấy mẫu đại lượng target theo tham số rồi tinh chỉnh quanh mẫu tốt nhất bằng tìm kiếm tỉ lệ vàng. | mất | `\GeoSolveLocus{measure, var, domain, goal=max}` |  |
| `\GeoPolygonArea`<br>`` \GeoPolygonArea{id=S, points={A,B,C,D}} `` | Tính trị tuyệt đối diện tích đa giác phẳng theo công thức dây giày. | đủ: Polygon area, signed-area | trường Polygon.area |  |
| `\GeoPower`<br>`` \GeoPower{point=P,circle=K,out=pw} `` | Tính phương tích của điểm P đối với đường tròn (O,r): \ | một phần: chỉ phương tích của gốc tọa độ | `\GeoSolveMeasure{kind=power, objects}` |  |
| `\GeoSweep`<br>`` \GeoSweep{var=\t,from=0,to=3,step=1}{\xdef\total{\GeoCalc{\total+\t}}} `` | Lặp thân mã với các giá trị từ from đến to theo bước step. Điểm cuối được chạy khi rơi trên lưới bước quét. | mất | `\GeoSolveLocus{point, var, domain, steps}` |  |
| `\GeoTangentLength`<br>`` \GeoTangentLength{point=Q,circle=K,out=tl} `` | Tính độ dài tiếp tuyến từ điểm tới đường tròn. Điểm trong đường tròn cho kết quả nan theo mặc định. | mất | `\GeoSolveMeasure{kind=tangent-length, objects}` |  |

### 7. GeoSolve: Giao điểm 2D & 3D

| Lệnh cũ | Công dụng | Gói hiện nay | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- | :--- | :--- |
| `\GeoSolve`<br>`` \GeoSolve{type=project, point=P, onto=L, id=H} `` | Lệnh tổng hợp giải giao điểm, hình chiếu, đối xứng, tiếp tuyến, đo lường và bài toán tam giác theo khóa type=<tên-bộ-giải>. Xem các mục bên dưới cho từng type cụ thể. | một phần: bản cũ có hơn 50 loại bài toán (type=…), nay không có lệnh tương đương | mỗi giá trị `type` có một dòng ở bảng giá trị bên dưới |  |

### 13. Truy xuất Giá trị & Tính toán

| Lệnh cũ | Công dụng | Gói hiện nay | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- | :--- | :--- |
| `\GeoCalc`<br>`` \GeoCalc{\total+\t} `` | Đánh giá biểu thức l3fp và trả về số dạng văn bản có thể khai triển, tối đa khoảng 16 chữ số có nghĩa. | mất | tiện ích: tính số bằng `\fpeval` của LaTeX; tham chiếu id.trường viết thẳng được trong mọi khóa số |  |
| `\GeoGet`<br>`` \GeoGet{id=A.x,format=dec,precision=2,into=\result} `` | Lấy kết quả đã định dạng và gán vào macro chỉ định bởi into=\macro; lệnh không trực tiếp in kết quả. | lệnh chung | giữ: `\GeoGet{from=id.trường, into=\tên}` |  |
| `\GeoNum`<br>`` \GeoNum{sqrt(2)} `` | Đọc tham chiếu id.attr đã tồn tại hoặc đánh giá đối số như biểu thức l3fp. | mất | tiện ích: tính số bằng `\fpeval` của LaTeX; tham chiếu id.trường viết thẳng được trong mọi khóa số |  |
| `\GeoPrint`<br>`` \GeoPrint{A} `` | In tọa độ, phương trình hoặc trường dữ liệu của đối tượng ở dạng toán học, với định dạng surd, frac, dec, raw. | lệnh chung | giữ: `\GeoPrint{from=id.trường, form, decimals}` |  |
| `\GeoTypeOf`<br>`` \GeoTypeOf{O} `` | (Expandable) Trả về chuỗi kiểu nội bộ của đối tượng (point, line2d, circle, triangle, conic, arc, sector, ...) hoặc rỗng nếu chưa định nghĩa. | mất | đã thay: trường chung type; chưa khai hoặc sai loại thì lệnh tự báo lỗi |  |
| `\GeoVal`<br>`` \GeoVal{S} `` | Đọc giá trị số của id.attr hoặc scalar id dưới dạng văn bản có thể khai triển. | lệnh chung | giữ: `\GeoVal{id.trường}` |  |
| `\GeoValCheck`<br>`` \GeoValCheck{A.x} `` | Kiểm tra sự tồn tại của đối tượng và thuộc tính, không in kết quả. | mất | tiện ích: Val tự báo lỗi khi không có trường |  |
| `\GeoValP`<br>`` \GeoValP{A.x} `` | Đọc như \GeoVal, nhưng đặt kết quả trong ngoặc tròn để dùng an toàn trong biểu thức có lũy thừa hoặc dấu âm. | mất | tiện ích: thêm ngoặc quanh số âm khi ghép vào biểu thức; khóa số tự lo |  |
| `\GeoValStrict`<br>`` \GeoValStrict{A.y} `` | Kiểm tra như GeoValCheck rồi in giá trị số dạng văn bản; dữ liệu thiếu được báo và cho nan. | lệnh chung | đã thay: `\GeoVal`, luôn báo lỗi khi tên hoặc trường không có |  |

### 14. Điều kiện Logic & Kiểm chứng Định lý

| Lệnh cũ | Công dụng | Gói hiện nay | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- | :--- | :--- |
| `\GeoAssertBetween`<br>`` \GeoAssertBetween{A,M,B} `` | Kiểm một điểm có nằm giữa hai điểm kia hay không, in hoặc lưu PASS/FAIL | mất | `\GeoSolveRelation{kind=between, objects, assert}` |  |
| `\GeoAssertBisector`<br>`` \GeoAssertBisector{P,A,B,C} `` | Kiểm một điểm có nằm trên phân giác trong của góc hay không | mất | `\GeoSolveRelation{kind=bisector, objects, assert}` |  |
| `\GeoAssertCollinear`<br>`` \GeoAssertCollinear[print=true]{A,B,C} `` | Đo sai số thẳng hàng của ba điểm hoặc nhiều hơn (mỗi điểm sau hai điểm đầu được so với đường thẳng qua hai điểm đó; sai số báo cáo là lớn nhất) và in PASS/FAIL, hoặc lưu kết quả theo các khóa đầu ra. | mất | `\GeoSolveRelation{kind=collinear, objects, assert}` |  |
| `\GeoAssertConcurrent`<br>`` \GeoAssertConcurrent[print=true]{L1,L2,L3} `` | Đo sai số đồng quy của ba đường thẳng hoặc nhiều hơn (giao điểm của hai đường đầu, khoảng cách tới các đường còn lại). | mất | `\GeoSolveRelation{kind=concurrent, objects, assert}` |  |
| `\GeoAssertConcyclic`<br>`` \GeoAssertConcyclic[print=true]{A,B,C,D} `` | Kiểm các điểm có cùng thuộc một đường tròn hay không | mất | `\GeoSolveRelation{kind=concyclic, objects, assert}` |  |
| `\GeoAssertEqualDistances`<br>`` \GeoAssertEqualDistances{O,P,O,Q,O,R} `` | Kiểm các khoảng cách có bằng nhau hay không | mất | `\GeoSolveRelation{kind=equal-distances, objects, assert}` |  |
| `\GeoAssertEqualPower`<br>`` \GeoAssertEqualPower{P,K,Q,K} `` | Kiểm tra phương tích của $P$ đối với $K$ bằng phương tích của $Q$ đối với $L$ (đường tròn phẳng). | mất | `\GeoSolveRelation{kind=equal-power, objects, assert}` |  |
| `\GeoAssertInside`<br>`` \GeoAssertInside{P,A,B,C} `` | Kiểm tra $P$ nằm trong (hoặc trên biên) tam giác $ABC$: sai số là $\max(0,-\min\lambda_i)$ với $\lambda_i$ là các tọa độ trọng tâm của $P$. | mất | `\GeoSolveRelation{kind=inside, objects, assert}` |  |
| `\GeoAssertMidpoint`<br>`` \GeoAssertMidpoint{M,A,B} `` | Kiểm tra $M$ là trung điểm của $AB$. | mất | `\GeoSolveRelation{kind=midpoint, objects, assert}` |  |
| `\GeoAssertOrthogonal`<br>`` \GeoAssertOrthogonal[print=true]{Lx,Ly} `` | Đo sai số vuông góc của hai đường thẳng (hoặc hai mặt phẳng, hai vectơ). | mất | `\GeoSolveRelation{kind=perpendicular, objects, assert}` |  |
| `\GeoAssertParallel`<br>`` \GeoAssertParallel{L1,L2} `` | Kiểm hai đường có song song hay không | mất | `\GeoSolveRelation{kind=parallel, objects, assert}` |  |
| `\GeoAssertPower`<br>`` \GeoAssertPower{P,K,5} `` | Kiểm tra phương tích của $P$ đối với đường tròn phẳng $K$ bằng số value: sai số $\ | mất | `\GeoSolveRelation{kind=has-power, objects, value, assert}` |  |
| `\GeoAssertSupplementary`<br>`` \GeoAssertSupplementary{A,B,C,D,E,F} `` | Kiểm tra $\angle ABC+\angle DEF=180^\circ$ (đỉnh là điểm thứ hai và thứ năm). | mất | `\GeoSolveRelation{kind=supplementary, objects, assert}` |  |
| `\GeoAssertTangent`<br>`` \GeoAssertTangent[print=true]{Lt,C1} `` | Đo sai số tiếp xúc giữa đường thẳng và đường tròn, hoặc giữa hai đường tròn, rồi in hoặc lưu PASS/FAIL. | mất | `\GeoSolveRelation{kind=tangent, objects, assert}` |  |
| `\GeoIfClipActive`<br>`` \GeoIfClipActive{\draw[dashed] (\GeoClipVal{xmin},\GeoClipVal{ymin}) rectangle (\GeoClipVal{xmax},\GeoClipVal{ymax});}{} `` | Chạy nhánh then khi \GeoAutoClip đang hoạt động trong phạm vi hình hiện tại. | mất | tiện ích: khung đặt tay bằng khóa window của TCFigure nên không cần đọc lại |  |
| `\GeoIfCollinear`<br>`` \GeoIfCollinear{A,B,C}{collinear}{not collinear} `` | Chạy nhánh then khi ba điểm thẳng hàng trong dung sai; ngược lại chạy else. | mất | `\GeoSolveRelation{kind=collinear, objects}`, rồi `\TCIf` với trường Relation.holds |  |
| `\GeoIfConcurrent`<br>`` \GeoIfConcurrent{L1,L2,L3}{Yes}{No} `` | Chạy nhánh then khi ba đường đồng quy trong dung sai; hai đường trùng và đường thứ ba cũng được tính là đồng quy. | mất | `\GeoSolveRelation{kind=concurrent, objects}`, rồi `\TCIf` với trường Relation.holds |  |
| `\GeoIfConcyclic`<br>`` \GeoIfConcyclic{A,B,C,D}{Yes}{No} `` | Chạy nhánh then khi bốn điểm cùng thuộc một đường tròn trong dung sai. | mất | `\GeoSolveRelation{kind=concyclic, objects}`, rồi `\TCIf` với trường Relation.holds |  |
| `\GeoIfDefined`<br>`` \GeoIfDefined{A}{A defined}{A undefined} `` | Chạy nhánh then khi đối tượng tồn tại và các số xác định nó đều hữu hạn (không phải nan, không vô cực); với . , khi thuộc tính đó tồn tại và hữu hạn. | mất | đã thay: trường chung type; chưa khai hoặc sai loại thì lệnh tự báo lỗi |  |
| `\GeoIfInside`<br>`` \GeoIfInside{P}{A,B,C}{P inside}{P outside} `` | Chạy nhánh then khi điểm $P$ nằm trong tam giác $ABC$: các tọa độ trọng tâm của $P$ đều $\ge -\mathrm{tol}$ (biên được tính là trong; với strict=true đòi $>\mathrm{tol}$). | mất | `\GeoSolveRelation{kind=inside, objects, strict}`, rồi `\TCIf` với trường Relation.holds |  |
| `\GeoIfParallel`<br>`` \GeoIfParallel{L1,L2}{Yes}{No} `` | Chạy nhánh then khi hai đường song song hoặc trùng nhau trong dung sai. | mất | `\GeoSolveRelation{kind=parallel, objects}`, rồi `\TCIf` với trường Relation.holds |  |
| `\GeoIfPerpendicular`<br>`` \GeoIfPerpendicular{L1,L3}{Yes}{No} `` | Chạy nhánh then khi hai đường vuông góc trong dung sai. | mất | `\GeoSolveRelation{kind=perpendicular, objects}`, rồi `\TCIf` với trường Relation.holds |  |
| `\GeoIfTangent`<br>`` \GeoIfTangent{L,K}{Yes}{No} `` | Chạy nhánh then khi một đường thẳng tiếp xúc một đường tròn trong dung sai. | mất | `\GeoSolveRelation{kind=tangent, objects}`, rồi `\TCIf` với trường Relation.holds |  |
| `\GeoIfThemesOn`<br>`` \GeoIfThemesOn{Themes ON}{Themes OFF} `` | (Expandable) Chạy nhánh then khi \GeoSetup{themes=true} đang bật, ngược lại chạy else. | mất | tiện ích: theme luôn sẵn |  |
| `\GeoIfType`<br>`` \GeoIfType{K}{circle,sphere}{K là đường tròn/mặt cầu}{Khác} `` | Chạy nhánh then khi kiểu của khớp một trong các kiểu liệt kê trong (vd line2d,line3d). | mất | đã thay: trường chung type; chưa khai hoặc sai loại thì lệnh tự báo lỗi |  |

### 15. Vẽ Tổng hợp, Khung nhìn & Cắt hình

| Lệnh cũ | Công dụng | Gói hiện nay | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- | :--- | :--- |
| `\GeoActivateLayers` | Kích hoạt thứ tự lớp TikZ geo-fill, geo-grid, main, geo-main, geo-nodes và các style lớp tương ứng. | mất | tiện ích: TCFigure tự xếp lớp, tô trước, nét sau, nhãn sau cùng |  |
| `\GeoAutoClip`<br>`` \GeoAutoClip{A,B} `` | Tự tính khung nhìn vừa các đối tượng và cắt phần ra ngoài | mất | `\begin{TCFigure}[window]`, không ghi thì tự tính khung |  |
| `\GeoClipVal`<br>`` \GeoClipVal{xmin} `` | (Expandable) Đọc biên hộp cắt hiện hành của \GeoAutoClip theo khóa xmin, ymin, xmax, ymax. | mất | tiện ích: khung đặt tay bằng khóa window của TCFigure nên không cần đọc lại |  |
| `\GeoDraw`<br>`` \GeoDraw{L,P,H} `` | Lệnh vẽ đa hình một chạm: tự nhận diện \GeoTypeOf và điều phối cho 11 kiểu (point, line2d, circle, arc, triangle, ellipse, hyperbola, parabola, sector, segment, annulus). | mất | `\begin{TCFigure}` chứa các lệnh Draw |  |
| `\GeoExportCoords`<br>`` \GeoExportCoords{A,B,C,P} `` | Xuất tọa độ, macro và đường dẫn TikZ cho danh sách đối tượng; các điểm 3D được chiếu lên mặt phẳng theo cấu hình. | mất | `\GeoExport{format=tikz}` |  |
| `\GeoGrid`<br>`` \GeoGrid[grid=true, subgrid=true] `` | grid, subgrid, step, x-step, y-step, z-step, x-ticks, axes, axes-3d, x-label, y-label, z-label, origin-label, labels — Vẽ lưới & hệ trục Oxy/Oxyz | một phần: trục và lưới tự vẽ, không điều khiển được | `\begin{TCFigure}[grid, axes, ticks]` |  |
| `\GeoViewport`<br>`` \GeoViewport[padding=0.6, draw=true]{A,B,C} `` | padding, padding-x, padding-y, aspect, fit-width, fit-height, label-margin, draw, outlier-factor, outlier-arrows, outlier-style — Thiết lập khung nhìn 2D/3D tự động | mất | `\begin{TCFigure}[window]`, không ghi thì tự tính khung |  |

### 16. Vẽ Điểm, Đường thẳng & Đa giác 2D

| Lệnh cũ | Công dụng | Gói hiện nay | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- | :--- | :--- |
| `\GeoDrawLine`<br>`` \GeoDrawLine[accent]{Lm} `` | Vẽ đối tượng đường thẳng line2d (length= ) hoặc đoạn kéo dài qua 2 điểm (extend=/overshoot=, legacy). | một phần: vẽ được nhưng không có khóa nào ngoài theme, style; mỗi lệnh một hình riêng | `\GeoDrawLine{extent=line}` |  |
| `\GeoDrawPoint`<br>`` \GeoDrawPoint{A,B,C} `` | num>, mặc định 1.4pt, hỗ trợ role=, bỏ qua nan`). | một phần: vẽ được nhưng không có khóa nào ngoài theme, style; mỗi lệnh một hình riêng | `\GeoDrawPoint{labels}` |  |
| `\GeoDrawPolygon`<br>`` \GeoDrawPolygon{A,B,C} `` | Vẽ đa giác khép kín từ 3 điểm 2D/3D trở lên. | một phần: vẽ được nhưng không có khóa nào ngoài theme, style; mỗi lệnh một hình riêng | `\GeoDrawPolygon{fill, labels}` |  |
| `\GeoDrawRay`<br>`` \GeoDrawRay[length=4.5]{O,A} `` | Vẽ tia từ gốc A qua điểm hướng B với độ dài length= (mặc định 8, hỗ trợ 2D/3D). | mất | `\GeoDrawLine{extent=ray}` |  |
| `\GeoDrawSegment`<br>`` \GeoDrawSegment[auxiliary]{P,H} `` | Vẽ đoạn thẳng nối đúng 2 điểm 2D/3D (extend= , overshoot= , role=, hidden). | mất | `\GeoDrawLine{extent=segment}` |  |
| `\GeoDrawVector`<br>`` \GeoDrawVector{A,B} `` | Vẽ mũi tên vector (->) từ 1 vector {V} (gốc (0,0)) hoặc 2 điểm {A,B} (hỗ trợ 2D/3D). | mất | `\GeoDrawLine{extent=vector}` |  |

### 17. Vẽ Đường tròn, Cung, Conic & Quỹ tích

| Lệnh cũ | Công dụng | Gói hiện nay | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- | :--- | :--- |
| `\GeoDrawArc`<br>`` \GeoDrawArc{Arc1} `` | Vẽ một hoặc nhiều cung tròn phẳng (arc). | mất | `\GeoDrawArc{fill, labels}` |  |
| `\GeoDrawCircle`<br>`` \GeoDrawCircle[accent]{Ks} `` | Vẽ một hoặc nhiều đường tròn phẳng (role=, kiểm tra kiểu bằng \GeoIfType). | một phần: vẽ được nhưng không có khóa nào ngoài theme, style; mỗi lệnh một hình riêng | `\GeoDrawCircle{show, fill}` |  |
| `\GeoDrawConic`<br>`` \GeoDrawConic[show-foci=true, show-axes=true]{E1} `` | Vẽ trực tiếp ellipse, hyperbola (2 nhánh, domain=-1.8:1.8) hoặc parabola (domain=-4:4, samples=80). | một phần: vẽ được nhưng không có khóa nào ngoài theme, style; mỗi lệnh một hình riêng | `\GeoDrawConic{show}` |  |
| `\GeoDrawLocus`<br>`` \GeoDrawLocus[var=t, from=0, to=360, steps=48, point=P]{ \GeoPoint{id=P, pos={2*cosd(\t), 1.4*sind(\t)}} } `` | var, from, to, steps, point, cycle, smooth, jump-threshold, show-direction — Vẽ quỹ tích điểm theo biến quét | mất | `\GeoDrawLocus{point, var, domain}` |  |
| `\GeoDrawSector`<br>`` \GeoDrawSector{Sec1} `` | Vẽ trực tiếp miền hình quạt (sector), viên phân (segment) hoặc vành khăn (annulus, even odd rule) kèm tô màu fill. | mất | `\GeoDrawArc{fill, labels}` |  |

### 18. Vẽ Hình học Không gian 3D

| Lệnh cũ | Công dụng | Gói hiện nay | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- | :--- | :--- |
| `\GeoDrawPlane`<br>`` \GeoDrawPlane[through={A,B,C,D}, label=$(\alpha)$]{Pl} `` | size, center, through, label, label-corner, fill, fill-opacity — Vẽ mặt phẳng 3D kèm ký hiệu góc SGK | mất | `\GeoDrawPlane{fill, labels}` |  |
| `\GeoDrawSolid`<br>`` \GeoDrawSolid{faces={{A,B,C,D},{S,A,B},{S,B,C},{S,C,D},{S,D,A}}, highlight-face={A,B,C,D}} `` | shape, faces, highlight-face, fill-faces, center, top, apex, radius, show-axis — Vẽ khối đa diện/tròn xoay 3D tự tách nét đứt/liền | mất | `\GeoDrawSolid{show, highlight}` |  |
| `\GeoDrawSphere`<br>`` \GeoDrawSphere[equator=true, show-center=true, show-radius=true]{Sp} `` | equator, tilt, show-center, show-radius, radius-label, cut-by, shade — Vẽ mặt cầu 3D và giao tuyến mặt phẳng | một phần: vẽ được nhưng không có khóa nào ngoài theme, style; mỗi lệnh một hình riêng | `\GeoDrawSphere{show}` |  |

### 19. Nhãn & Ký hiệu Hình học

| Lệnh cũ | Công dụng | Gói hiện nay | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- | :--- | :--- |
| `\GeoAutoLabel`<br>`` \GeoAutoLabel{P,H} `` | Tự đặt nhãn điểm bằng lực đẩy (dịch chuyển screen-space bất biến theo scale=, hỗ trợ distance-mode=, labels={...}, trực tiếp). | mất | khóa labels của lệnh Draw; mặc định tự tránh nét vẽ |  |
| `\GeoDrawLabel`<br>`` \GeoDrawLabel{A,B,C} `` | Đặt nhãn điểm 2D/3D (pos= , text= , auto=true ủy quyền sang \GeoAutoLabel kèm auto-avoid=true mặc định). | mất | `\GeoDrawMark{kind=label, at, label}` |  |
| `\GeoMarkAngle`<br>`` \GeoMarkAngle[arcs=1]{B,A,C} `` | Vẽ một hoặc nhiều cung đánh dấu góc; điểm ở giữa danh sách là đỉnh (nhận trực tiếp). | mất | `\GeoDrawMark{kind=angle, points, label, count}` |  |
| `\GeoMarkEqual`<br>`` \GeoMarkEqual[mark=tick, ticks=2]{A,C; B,C} `` | circle, ticks, tilt, size, gap` — Đánh dấu các đoạn thẳng bằng nhau | mất | `\GeoDrawMark{kind=equal, segments, count}` |  |
| `\GeoMarkEqualSegments`<br>`` \GeoMarkEqualSegments[ticks=2]{A,C,B,C} `` | Vẽ các vạch bằng nhau ở giữa những đoạn lấy theo từng cặp điểm liên tiếp (nhận trực tiếp). | mất | `\GeoDrawMark{kind=equal, segments, count}` |  |
| `\GeoMarkLength`<br>`` \GeoMarkLength[style=dimension, label=auto]{A,B} `` | label, style, offset, side, sloped — Ghi nhãn độ dài/kích thước song song đoạn thẳng | mất | `\GeoDrawMark{kind=length, points, label}` |  |
| `\GeoMarkParallel`<br>`` \GeoMarkParallel[arrows=2]{A,B; D,C} `` | arrows, pos, size, gap — Đánh dấu mũi tên song song trên hai đường/đoạn | mất | `\GeoDrawMark{kind=parallel, segments, count}` |  |
| `\GeoMarkRightAngle`<br>`` \GeoMarkRightAngle{B,A,C} `` | Vẽ dấu vuông tại điểm giữa của danh sách ba điểm (nhận trực tiếp và size= hỗ trợ đơn vị pt). | mất | `\GeoDrawMark{kind=right-angle, points}` |  |

### 20. Chú giải & Trình bày Mã nguồn

| Lệnh cũ | Công dụng | Gói hiện nay | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- | :--- | :--- |
| `\GeoCodeRule`<br>`` \GeoCodeRule[red] `` | Vẽ đường kẻ ngang dày 0.6pt, mặc định màu gray!40 khi có hỗ trợ màu. | mất | tiện ích: trình bày mã nguồn, không thuộc hình học |  |
| `\GeoLegendBox`<br>`` \GeoLegendBox{A,B,C} `` | In bảng GeoPrintLegend với cấu hình cột mặc định dành phần lớn bề rộng cho dữ liệu. | mất | khóa legend của TCFigure |  |
| `\GeoPrintLegend`<br>`` \GeoPrintLegend[format=dec,precision=2]{A,B,C} `` | In bảng tên, loại và dữ liệu của danh sách đối tượng; có thể tùy chỉnh định dạng số và tiêu đề cột. | đã bỏ | bảng chú giải: `\GeoPrint` cho từng giá trị, hoặc khóa `legend` của TCFigure |  |
| `\GeoVerbatimSetup` | Đặt cấu hình fancyvrb với số dòng bên trái, khoảng cách số dòng 6pt và commandchars=none. | mất | tiện ích: trình bày mã nguồn, không thuộc hình học |  |

### 21. Hệ thống Theme

| Lệnh cũ | Công dụng | Gói hiện nay | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- | :--- | :--- |
| `\GeoDefineTheme`<br>`` \GeoDefineTheme{my-teal}[sgk-vietnam]{primary={draw=teal, line width=1.2pt}} `` | Định nghĩa theme mới (Theme Engine 3 tầng kế thừa primary, hỗ trợ inherits= trên 20 phần tử). | lệnh chung | `\TCDefineTheme`, chung cho mọi gói |  |
| `\GeoTheme`<br>`` \GeoTheme{sgk-vietnam} `` | Kích hoạt theme cho toàn tài liệu (default, exam, textbook, slide, hoặc theme tùy biến). | lệnh chung | `\TCTheme{name=…, for=…}`, chung cho mọi gói |  |
| `\GeoThemeStyle`<br>`` \GeoThemeStyle{primary} `` | (Expandable) Trả về chuỗi tùy chọn TikZ của một phần tử trong theme hiện hành (rơi về default khi themes=false). | lệnh chung | `\TCToken{…}` để lấy một màu hoặc nét của theme |  |

### Nhóm khác

| Lệnh cũ | Công dụng | Gói hiện nay | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- | :--- | :--- |
| `\GeoAngle`<br>`` \GeoAngle{ id = ang_B, of = {A, B, C} } `` | Tính số đo góc của ba điểm, hai tia hoặc hai đường thẳng | một phần: chỉ góc trong tam giác | `\GeoSolveMeasure{kind=angle, objects, directed}` |  |
| `\GeoBitangents`<br>`` \GeoBitangents{ circles = {C1, C2}, external = {L_ext1, L_ext2}, internal = {L_int1, L_int2} } `` | Dựng các tiếp tuyến chung trong, ngoài của hai đường tròn | mất | `\GeoSolveLine{tangent-to, side=external, index}` |  |
| `\GeoDistance`<br>`` \GeoDistance{id=AB,from=A,to=B} `` | Tính khoảng cách giữa hai đối tượng và lưu kết quả | một phần: chỉ từ một điểm tới gốc, hoặc độ dài đoạn của Line | `\GeoSolveMeasure{kind=distance, objects}` |  |
| `\GeoPolygonSignedArea`<br>`` \GeoPolygonSignedArea{ id = S_CCW, points = {A, B, C} } `` | Tính diện tích có dấu của đa giác theo chiều đi của các đỉnh | đủ: Polygon area, signed-area | trường Polygon.signed-area |  |
| `\GeoRadicalAxis`<br>`` \GeoRadicalAxis{L_rad12}{C1}{C2} `` | Dựng trục đẳng phương của hai đường tròn | mất | `\GeoSolveLine{radical-axis-of}` |  |
| `\GeoRadicalCenter`<br>`` \GeoRadicalCenter{P_rad_pos}{C1}{C2}{C3} `` | Dựng tâm đẳng phương của ba đường tròn | mất | `\GeoSolvePoint{meet}` với hai trục đẳng phương |  |

## 2. Từng khóa cũ

Một họ khóa là một bảng khóa trong mã gói cũ; nhiều lệnh có thể dùng chung một họ. Khóa có gạch dưới và gạch ngang là một.

### Họ khóa `solve`

Dùng ở: `\GeoAngle`, `\GeoAssertConcurrent`, `\GeoDistance`, `\GeoLine`, `\GeoPolygonArea`, `\GeoPower`, `\GeoRadicalCenter`, `\GeoSolve`, `\GeoTangentLength`, `\GeoToBarycentric`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `across` | `axis`, `center`, `plane` của Transform |  |
| `angle` | `angle` |  |
| `angle-out`, `cos-out`, `sin-out` | trường Measure.value, Measure.cos, Measure.sin |  |
| `angle-range` | `domain` |  |
| `axis-out` | trường Theorem.line |  |
| `between`, `vertex` | `objects` của Measure; với phân giác là `bisects` |  |
| `branch` | `side` |  |
| `center` | `center` |  |
| `center-out` | trường Circle.center, Theorem.point, Transform.center, tùy phép dựng |  |
| `chord-length` | `chord-length` |  |
| `chords` | `lines` của `\GeoSolveTheorem{kind=butterfly, circle, midpoint, lines}` |  |
| `circle`, `circle1`, `circle2`, `circle3`, `circles` | `meet`, `tangent-to`, `radical-axis-of`, `circle`, tùy phép dựng |  |
| `circle-out`, `circles-out`, `line-out`, `lines-out`, `out`, `point-out`, `points-out`, `result`, `triangle-out` | `id` của đối tượng được dựng |  |
| `conic`, `line`, `line1`, `line2`, `lines`, `plane`, `plane1`, `plane2`, `segment`, `segment1`, `segment2`, `sphere` | `meet`, `on`, `onto`, `through`: nhận mọi loại đối tượng |  |
| `contact`, `contacts`, `mode` | `contact` |  |
| `convention` | không giữ: `ratio` luôn là khoảng cách tới điểm đầu chia cho khoảng cách tới điểm sau |  |
| `coords-out` | trường Point.barycentric |  |
| `count` | `count` |  |
| `dist-out`, `power-out`, `tangent-length`, `tangent-length-out` | trường Measure.value |  |
| `domain` | `within`: đường, tia hay đoạn |  |
| `exclude`, `other-than` | `other-than` |  |
| `filter` | `nearest-to`, `farthest-from`, `within` |  |
| `foot1-out`, `foot2-out` | `\GeoSolvePoint{meet}` của `common-perp-of` với từng đường |  |
| `from` | điểm: `foot-of`, `through`; đo: `objects` |  |
| `id` | `id` |  |
| `in`, `tri`, `triangle` | `triangle` |  |
| `intersections` | `points` của Theorem |  |
| `into` | `\GeoGet` với `into` |  |
| `length` | `length` |  |
| `mid`, `midpoint` | `midpoint` của Theorem; trung điểm là `midpoint-of` |  |
| `mid-out` | trường Line.midpoint |  |
| `of` | đối tượng nguồn, tùy phép dựng |  |
| `on` | `on` |  |
| `onto` | `onto` |  |
| `orthogonal-circle` | `\GeoSolveCircle{orthogonal-to}` |  |
| `param` | `position` |  |
| `perp-line-out` | `\GeoSolveLine{common-perp-of}` |  |
| `point`, `points` | `points`, `through`, `foot-of`, tùy phép dựng |  |
| `power`, `radius` | `radius` |  |
| `prefix` | không giữ: điểm trong TCFigure mang đúng `id` đã đặt |  |
| `radius-out` | trường Circle.radius |  |
| `range`, `range-x`, `range-y`, `range-z` | `random-box` |  |
| `ratio` | `ratio` |  |
| `ratio-out` | trường Transform.ratio |  |
| `ref-point` | `avoids-point` |  |
| `seed` | `seed` |  |
| `signed` | trường Polygon.signed-area |  |
| `solution`, `which` | `index` |  |
| `to` | `objects` |  |
| `touch-out` | trường Circle.contacts |  |
| `tri1`, `tri2` | `objects` của `\GeoSolveTheorem{kind=desargues, objects}` |  |
| `type` | kiểu nhập của từng đối tượng; xem bảng giá trị `type` |  |
| `vertices` | `points` |  |
| `wrt` | `circle` |  |

### Họ khóa `cons`

Dùng ở: `\GeoAngleBisector`, `\GeoAngleBisectorEx`, `\GeoCircumcenterFromPoints`, `\GeoIncenterAndContacts`, `\GeoOrthocenter`, `\GeoPerpendicularLineFromPoints`, `\GeoPointReflect`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `across` | `axis` của `\GeoSolveTransform{kind=line-reflection, object, axis}` |  |
| `between`, `vertex` | `bisects`: ba điểm, đỉnh ở giữa |  |
| `contacts` | trường Triangle.contacts |  |
| `foot` | trường Triangle.bisector-feet, hoặc `\GeoSolvePoint{meet}` |  |
| `id` | `id` |  |
| `of` | đỉnh của tam giác: `points` của `\GeoSolveTriangle{points}` |  |
| `perpendicular-to` | `perpendicular-to` |  |
| `point` | `object` |  |
| `radius` | trường Triangle.circumradius, Triangle.inradius |  |
| `through` | `through` |  |

### Họ khóa `bitangents`

Dùng ở: `\GeoBitangents`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `circle1`, `circle2`, `circles` | `tangent-to` |  |
| `contacts-external`, `contacts-internal` | trường Line.contacts |  |
| `external`, `outer` | `side=external` |  |
| `inner`, `internal` | `side=internal` |  |
| `line1`, `line2` | `index`: 1 hoặc 2 |  |
| `type` | `side` |  |

### Họ khóa `metric/distance`

Dùng ở: `\GeoDistance`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `between`, `from`, `of`, `point1`, `point2`, `points`, `to` | `objects`: hai đối tượng |  |
| `id` | `id` |  |
| `into` | `\GeoGet` với `into` |  |
| `out` | trường Measure.value |  |
| `register` | không giữ: kết quả luôn được lưu dưới `id` |  |

### Họ khóa `metric/angle`

Dùng ở: `\GeoAngle`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `between`, `line1`, `line2`, `lines`, `of`, `points`, `ray1`, `ray2`, `vertex` | `objects`: ba điểm, hoặc hai đường |  |
| `directed` | `directed` |  |
| `id` | `id` |  |
| `into` | `\GeoGet` với `into` |  |
| `out` | trường Measure.value |  |
| `register` | không giữ: kết quả luôn được lưu dưới `id` |  |
| `unit` | `unit` |  |

### Họ khóa `metric/area`

Dùng ở: `\GeoPolygonArea`, `\GeoPolygonSignedArea`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `id` | `id` |  |
| `into` | `\GeoGet` với `into` |  |
| `of`, `points`, `vertices` | `points` của `\GeoSolvePolygon{points}` |  |
| `out` | trường Polygon.area |  |
| `register` | không giữ: kết quả luôn được lưu dưới `id` |  |

### Họ khóa `assert`

Dùng ở: `\GeoAssertBetween`, `\GeoAssertBisector`, `\GeoAssertCollinear`, `\GeoAssertConcurrent`, `\GeoAssertConcyclic`, `\GeoAssertEqualDistances`, `\GeoAssertEqualPower`, `\GeoAssertInside`, `\GeoAssertMidpoint`, `\GeoAssertOrthogonal`, `\GeoAssertParallel`, `\GeoAssertPower`, `\GeoAssertSupplementary`, `\GeoAssertTangent`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `circle`, `circle1`, `circle2`, `circles`, `line`, `line1`, `line2`, `line3`, `lines`, `objects`, `point1`, `point2`, `point3`, `point4`, `points` | `objects`: một danh sách, đúng thứ tự như trong tên quan hệ |  |
| `err-out`, `error-out`, `status-out` | không giữ: đọc trường `holds`, `error` bằng `\TCIf` hoặc `\GeoVal` |  |
| `print` | không giữ: muốn in thì gọi `\GeoPrint` |  |
| `tol`, `tolerance` | `tolerance` ở Relation; các phép dựng dùng dung sai chung của gói |  |

### Họ khóa `optimize`

Dùng ở: `\GeoOptimize`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `from`, `to` | `domain` |  |
| `max-iter` | không giữ: số vòng tinh chỉnh tự tính theo dung sai của gói |  |
| `mode` | `goal` |  |
| `opt-val-out` | trường Locus.value |  |
| `opt-var-out` | trường Locus.at |  |
| `step`, `steps` | `steps` |  |
| `target` | `measure` |  |
| `tol`, `tolerance` | không giữ: dùng dung sai chung của gói |  |
| `var`, `variable` | `var` |  |

### Họ khóa `locus`

Dùng ở: `\GeoLocusPlot`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `cycle` | `is-cycle` |  |
| `draw` | gọi `\GeoDrawLocus{point, var, domain}` |  |
| `from`, `to` | `domain` |  |
| `path-out` | trường Locus.points |  |
| `point` | `point` |  |
| `step`, `steps` | `steps` |  |
| `style` | `style` |  |
| `var`, `variable` | `var` |  |

### Họ khóa `predinside`

Dùng ở: `\GeoIfInside`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `strict` | không giữ: mọi lệnh luôn kiểm chặt; cách báo chọn bằng `on-error` |  |
| `tol` | `tolerance` ở Relation; các phép dựng dùng dung sai chung của gói |  |

### Họ khóa `xf`

Dùng ở: `\GeoGlideReflection`, `\GeoHomothety`, `\GeoInversion`, `\GeoPointReflection`, `\GeoReflection`, `\GeoRotation`, `\GeoSpiral`, `\GeoTranslation`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `circle`, `line`, `object`, `point` | `object`: một khóa cho mọi loại |  |
| `id` | `id` |  |
| `ratio` | `ratio` |  |

### Họ khóa `xfinv`

Dùng ở: `\GeoInversion`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `circle`, `line`, `object`, `point` | `object`: một khóa cho mọi loại |  |
| `id` | `id` |  |

### Họ khóa `markrightangle`

Dùng ở: `\GeoMarkRightAngle`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `fill` | `fill` |  |
| `size` | `radius` |  |
| `style` | `style` |  |

### Họ khóa `markequalsegments`

Dùng ở: `\GeoMarkEqualSegments`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `gap`, `size` | không giữ thành khóa riêng: cỡ, độ nghiêng, loại dấu là `style` |  |
| `style` | `style` |  |
| `ticks` | `count` |  |

### Họ khóa `markangle`

Dùng ở: `\GeoMarkAngle`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `arcs` | `count` |  |
| `eccentricity`, `gap` | không giữ: chỗ đặt nhãn và khoảng cách cung tự tính |  |
| `label` | `label` |  |
| `label-style`, `style` | `style` |  |
| `radius` | `radius` |  |

### Họ khóa `drawline`

Dùng ở: `\GeoDraw`, `\GeoDrawLine`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `extend`, `length`, `overshoot` | `extent`; kéo dài bằng `style` |  |
| `style` | `style` |  |

### Họ khóa `autoclip`

Dùng ở: `\GeoAutoClip`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `draw` | `axes`, `grid`; khung bao bằng `style` |  |
| `fit-height` | `figure-height` |  |
| `fit-width` | `figure-width` |  |
| `focus` | `focus` |  |
| `label-margin` | không giữ: khung tự tính luôn chừa chỗ cho nhãn |  |
| `outlier-arrows`, `outlier-factor`, `outlier-style` | không giữ: chọn phần cần thấy bằng `focus`; đường ra ngoài khung bị cắt đúng mép |  |
| `padding`, `padding-x`, `padding-y` | `padding` |  |
| `style` | `style` |  |

### Họ khóa `autolabel`

Dùng ở: `\GeoAutoLabel`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `avoid`, `avoid-circles`, `avoid-lines` | không giữ: nhãn luôn tự tránh mọi nét của hình |  |
| `distance`, `distance-mode` | `label-position` |  |
| `labels`, `points` | `labels` |  |
| `leader`, `leader-style` | không giữ: kéo nhãn ra xa bằng `label-position` |  |
| `node-style`, `style` | `style` |  |

### Họ khóa `legend`

Dùng ở: `\GeoLegendBox`, `\GeoPrintLegend`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `align`, `header`, `label-obj`, `label-type`, `label-val`, `label-value`, `lang` | không giữ: bảng chú giải viết bằng bảng LaTeX với `\GeoPrint` |  |
| `decimals`, `precision` | `decimals` |  |
| `format` | `form` |  |

### Họ khóa `line`

Dùng ở: `\GeoArc`, `\GeoBitangents`, `\GeoDesarguesAxis`, `\GeoDrozFarnyLine`, `\GeoLemoineAxis`, `\GeoLine`, `\GeoMongeLine`, `\GeoNewtonLine`, `\GeoPappusLine`, `\GeoPascalLine`, `\GeoPolarLine`, `\GeoRadicalAxis`, `\GeoSimsonLine`, `\GeoSteinerLine`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `angle` | `angle` |  |
| `angle-bisector` | `bisects` |  |
| `at`, `vertex` | `at` |  |
| `bisector`, `lines` | `bisects`: hai đường thẳng |  |
| `bisector-sign`, `which` | `index` |  |
| `branch` | `side` |  |
| `center`, `ratio` | `\GeoSolveTransform{kind=homothety, object, center, ratio}` |  |
| `center-out`, `contacts`, `touch-points` | trường Line.contacts |  |
| `chord-length` | `chord-length` |  |
| `chords` | `lines` của `\GeoSolveTheorem{kind=butterfly, circle, midpoint, lines}` |  |
| `circle`, `circle1`, `circle2`, `circles`, `tangent-circle` | `tangent-to`; với trục đẳng phương là `radical-axis-of`; với đường đối cực là `circle` |  |
| `coeffs` | `eq` |  |
| `dim` | không giữ: số tọa độ cho biết phẳng hay không gian |  |
| `dir` | `direction` |  |
| `endpoints`, `points` | `points` |  |
| `from`, `through`, `to` | `points`, hoặc `through` khi đi với một điều kiện khác |  |
| `horizontal`, `vertical` | `\GeoSolveLine{through, direction}`, hướng (1, 0) hoặc (0, 1) |  |
| `id` | `id` |  |
| `in`, `triangle` | `triangle` |  |
| `intercept`, `intercepts` | `eq`: {x/a + y/b = 1}, hoặc `points` |  |
| `intersection-of` | `meet`: hai mặt phẳng |  |
| `intersections` | trường Theorem.points |  |
| `length` | `length` |  |
| `line`, `line1`, `line2` | `parallel-to`, `perpendicular-to`, `bisects`, tùy điều kiện |  |
| `midpoint` | `midpoint` của `\GeoSolveTheorem{kind=butterfly, circle, midpoint, lines}` |  |
| `normal`, `onto`, `perp-to` | `perpendicular-to` |  |
| `of` | đối tượng nguồn: `triangle`, `bisects`, `midperp-of`, tùy kiểu nhập |  |
| `parallel-to` | `parallel-to` |  |
| `param` | `position` của điểm trên đường: `\GeoSolvePoint{on, position}` |  |
| `perp-bisector` | `midperp-of` |  |
| `point` | `through`, hoặc `at` với đường của tam giác |  |
| `power`, `project` | không giữ: đặt tên kết quả bằng `id` ở `\GeoSolveMeasure{kind=power, objects}`, `\GeoSolvePoint{foot-of, onto}` |  |
| `quad`, `vertices` | `points` của `\GeoSolveTheorem{kind=newton, points}` |  |
| `radical-axis` | `radical-axis-of` |  |
| `radius`, `wrt` | `circle` |  |
| `slope` | `slope` |  |
| `triangles` | `objects` của `\GeoSolveTheorem{kind=desargues, objects}` |  |
| `type` | `which`, hoặc kiểu nhập khác; xem bảng giá trị `type` |  |

### Họ khóa `hypersphere`

Dùng ở: `\GeoCircle`, `\GeoExMixtilinearCircle`, `\GeoHaggeCircle`, `\GeoSphere`, `\GeoTerquemCircle`, `\GeoTerquemPoints`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `angle`, `power`, `wrt` | phép quay, nghịch đảo: `\GeoSolveTransform{kind=rotation, object, center, angle}`, `\GeoSolveTransform{kind=inversion, object, circle}` |  |
| `center`, `center-on`, `center-pt` | `center` |  |
| `cevian-point` | `at` |  |
| `circle`, `circles`, `line`, `lines`, `tangent-to` | `tangent-to` |  |
| `coeffs` | `eq` |  |
| `concentric-to` | `center`: viết tâm của đường tròn kia, ví dụ {K.center} |  |
| `contact` | `contact` |  |
| `convention` | không giữ: `ratio` luôn là khoảng cách tới điểm đầu chia cho khoảng cách tới điểm sau |  |
| `diameter` | `diameter` |  |
| `id` | `id` |  |
| `in`, `triangle` | `triangle` |  |
| `lambda` | `position` trong chùm `coaxial-with` |  |
| `pass`, `point`, `through` | `through` |  |
| `points` | `points` |  |
| `r`, `radius` | `radius` |  |
| `ratio` | `ratio` |  |
| `solution` | `index` |  |
| `to` | `divides` |  |
| `touch-out` | trường Circle.contacts |  |
| `type` | `which`, hoặc kiểu nhập khác; xem bảng giá trị `type` |  |
| `vertex` | đuôi của `which`: `mixtilinear-a`, `mixtilinear-b`, `mixtilinear-c` |  |

### Họ khóa `conic`

Dùng ở: `\GeoConic`, `\GeoEllipse`, `\GeoHyperbola`, `\GeoParabola`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `a`, `b` | `semi-axes` |  |
| `center` | `center` |  |
| `diff`, `sum` | `semi-major`: bằng nửa tổng hoặc nửa hiệu |  |
| `directrix` | `directrix` |  |
| `e` | `eccentricity` |  |
| `equation` | `eq` |  |
| `five-points` | `points` |  |
| `foci` | `foci` |  |
| `focus` | `focus` |  |
| `id` | `id` |  |
| `p` | `focal-parameter` |  |
| `theta` | `angle` |  |
| `type` | `kind` |  |

### Họ khóa `arc`

Dùng ở: `\GeoArc`, `\GeoDrawArc`, `\GeoDrawArc`, `\GeoDrawSector`, `\GeoDrawSector`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `center`, `circle`, `r`, `radius` | `circle`: tên một đường tròn, hoặc viết thẳng {tâm, bán kính} |  |
| `chord` | `chord` |  |
| `end-angle` | `to-angle` |  |
| `id` | `id` |  |
| `inscribed-angle` | `inscribed-angle` |  |
| `points` | `points` |  |
| `side` | `side` |  |
| `start-angle` | `from-angle` |  |

### Họ khóa `sector`

Dùng ở: `\GeoSector`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `center`, `circle`, `r`, `radius` | `circle` |  |
| `end-angle` | `to-angle` |  |
| `id` | `id` |  |
| `inner-radius`, `r-inner` | `inner-radius` |  |
| `points` | `points` |  |
| `start-angle` | `from-angle` |  |
| `type` | `shape` |  |

### Họ khóa `sweep`

Dùng ở: `\GeoSweep`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `from`, `to` | `domain` |  |
| `step`, `steps` | `steps` |  |
| `var` | `var` |  |

### Họ khóa `pred`

Dùng ở: `\GeoIfCollinear`, `\GeoIfConcurrent`, `\GeoIfConcyclic`, `\GeoIfParallel`, `\GeoIfPerpendicular`, `\GeoIfTangent`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `tol` | `tolerance` ở Relation; các phép dựng dùng dung sai chung của gói |  |

### Họ khóa `setup`

Dùng ở: `\GeoSetup`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `assert-legacy`, `compat`, `legacy-zero` | không giữ: chỉ để chạy tài liệu của các bản trước nữa |  |
| `locale` | `locale` |  |
| `on-error` | `on-error` |  |
| `overwrite` | không giữ: khai lại một `id` thì thay hẳn đối tượng cũ |  |
| `preamble-commands` | không giữ: lệnh luôn dùng được ở phần đầu tài liệu |  |
| `prefix` | không giữ: điểm trong TCFigure mang đúng `id` đã đặt |  |
| `seed` | `seed` |  |
| `snap-zero`, `surd-search` | không giữ: số học chính xác nên không cần làm tròn về 0 hay dò căn |  |
| `themes` | không giữ: `\TCTheme` luôn sẵn |  |
| `tol` | `tolerance` ở Relation; các phép dựng dùng dung sai chung của gói |  |
| `triangle-objects` | không giữ: mọi tâm là trường của Triangle |  |

### Họ khóa `point`

Dùng ở: `\GeoDivideSegment`, `\GeoDrawCircle`, `\GeoDrawLabel`, `\GeoDrawPlane`, `\GeoDrawPoint`, `\GeoDrawPoint`, `\GeoDrawPoint`, `\GeoDrawSphere`, `\GeoGergonnePoint`, `\GeoGrid`, `\GeoHarmonicConjugate`, `\GeoHarmonicPoint`, `\GeoHomotheticCenter`, `\GeoHomothetyCenter`, `\GeoMidpoint`, `\GeoMiquelPoint`, `\GeoNagelPoint`, `\GeoOrthopole`, `\GeoPoint`, `\GeoPointBarycentric`, `\GeoPointTrilinear`, `\GeoPolePoint`, `\GeoSchifflerPoint`, `\GeoSimilarityCenter`, `\GeoSpiralCenter`, `\GeoTerquemPoint`, `\GeoTerquemPoints`, `\GeoVector`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `across` | `\GeoSolveTransform{kind=line-reflection, object, axis}`, `\GeoSolveTransform{kind=point-reflection, object, center}` |  |
| `angle`, `radius` | `angle`, `radius`; khi quay điểm thì là `\GeoSolveTransform{kind=rotation, object, center, angle}` |  |
| `angle-range` | `domain`: khoảng của góc khi lấy điểm trên cung |  |
| `arc`, `circle`, `circles`, `conic`, `ellipse`, `segment`, `sphere` | `on`, `meet`, `random-on`: nhận mọi loại đối tượng, không cần khóa theo loại |  |
| `axis` | `axis` của `\GeoSolveTransform{kind=axis-rotation, object, axis, angle}` |  |
| `barycentric` | `weights` với `system=barycentric` |  |
| `base`, `center` | `center` |  |
| `branch` | `side` |  |
| `coord`, `coords`, `pos`, `x`, `y`, `z` | `coords` |  |
| `cylindrical` | `cylindrical` |  |
| `dim` | không giữ: số tọa độ cho biết phẳng hay không gian |  |
| `exclude`, `other-than` | `other-than` |  |
| `from`, `to` | hai mút: `divides`, `midpoint-of` |  |
| `id` | `id` |  |
| `in`, `triangle` | `triangle` |  |
| `line`, `lines` | `line`, `meet`, tùy phép dựng |  |
| `of`, `of-point`, `points` | `midpoint-of`, `centroid-of`, `divides`, `harmonic-of`, tùy phép dựng |  |
| `on` | `on` |  |
| `onto` | `onto` |  |
| `param` | `position` |  |
| `point` | `foot-of`, `conjugate-of`, `harmonic-of`, tùy phép dựng |  |
| `polar` | `radius`, `angle` |  |
| `power`, `wrt` | nghịch đảo: `\GeoSolveTransform{kind=inversion, object, circle}` |  |
| `quad` | `objects` của `\GeoSolveTheorem{kind=miquel, objects}` |  |
| `random-in` | `random-in` |  |
| `random-on` | `random-on` |  |
| `range`, `range-x`, `range-y`, `range-z` | `random-box` |  |
| `ratio` | `ratio` |  |
| `seed` | `seed` |  |
| `segment1`, `segment2` | `from-object`, `to-object` của `\GeoSolveTransform{kind=between, from-object, to-object}` |  |
| `skew` | `foot-of` trên `common-perp-of`: `\GeoSolveLine{common-perp-of}`, trường Line.midpoint |  |
| `spherical` | `spherical` |  |
| `trilinear` | `weights` với `system=trilinear` |  |
| `type` | `which`, hoặc kiểu nhập khác; xem bảng giá trị `type` |  |
| `unit` | `unit-length` |  |
| `vector` | `vector` của `\GeoSolveTransform{kind=translation, object, vector}` |  |
| `vertices` | `parallelogram-of`, `centroid-of` |  |
| `weights` | `weights` |  |
| `which` | `index` |  |

### Họ khóa `triangle`

Dùng ở: `\GeoDrawPolygon`, `\GeoTriangle`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `all-derived`, `centers`, `circles`, `derived`, `level`, `objects` | không giữ: mọi tâm, tam giác dẫn xuất có sẵn dưới dạng trường hoặc `which`, tính khi được hỏi |  |
| `angle`, `center`, `ratio` | `\GeoSolveTransform{kind=spiral, object, center, angle, ratio}` |  |
| `circle`, `wrt` | `circle` |  |
| `id` | `id` |  |
| `lines` | `\GeoSolveLine{triangle, which=altitude, at}` |  |
| `of`, `points`, `vertices` | `points` |  |
| `point` | `at` |  |
| `type` | `which` |  |

### Họ khóa `triangle/centers`

Dùng ở: `\GeoTriangle`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `brocard1` | trường Triangle.brocard-1 |  |
| `brocard2` | trường Triangle.brocard-2 |  |
| `centroid` | trường Triangle.centroid |  |
| `circumcenter` | trường Triangle.circumcenter |  |
| `excenter-a`, `excenterA` | trường Triangle.excenter-a |  |
| `excenter-b`, `excenterB` | trường Triangle.excenter-b |  |
| `excenter-c`, `excenterC` | trường Triangle.excenter-c |  |
| `fermat1` | trường Triangle.fermat-1 |  |
| `fermat2` | trường Triangle.fermat-2 |  |
| `feuerbach-a`, `feuerbach-b`, `feuerbach-c`, `feuerbachA`, `feuerbachB`, `feuerbachC` | trường Triangle.feuerbach-points |  |
| `gergonne` | trường Triangle.gergonne |  |
| `incenter` | trường Triangle.incenter |  |
| `isodynamic1` | trường Triangle.isodynamic-1 |  |
| `isodynamic2` | trường Triangle.isodynamic-2 |  |
| `johnson` | trường Triangle.johnson |  |
| `kosnita` | trường Triangle.kosnita |  |
| `mittenpunkt` | trường Triangle.mittenpunkt |  |
| `musselman` | trường Triangle.musselman |  |
| `nagel` | trường Triangle.nagel |  |
| `ninepoint` | trường Triangle.nine-point |  |
| `orthocenter` | trường Triangle.orthocenter |  |
| `schiffler` | trường Triangle.schiffler |  |
| `spieker` | trường Triangle.spieker |  |
| `symmedian` | trường Triangle.symmedian |  |
| `taylor` | trường Triangle.taylor |  |

### Họ khóa `print`

Dùng ở: `\GeoPrint`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `decimals`, `precision` | `decimals` |  |
| `field` | viết liền trong `from`: id.trường |  |
| `format` | `form` |  |

### Họ khóa `get`

Dùng ở: `\GeoGet`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `decimals`, `precision` | `decimals` |  |
| `field` | viết liền trong `from`: id.trường |  |
| `format` | `form` |  |
| `id` | `id` |  |
| `into` | `\GeoGet` với `into` |  |

### Họ khóa `tikz`

Dùng ở: `\GeoDrawPlane`, `\GeoDrawSphere`, `\GeoExportCoords`, `\GeoGrid`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `angle`, `distance`, `foreshorten`, `projection`, `scale`, `target`, `view` | `camera` |  |
| `axes` | `axes` |  |

### Họ khóa `plane`

Dùng ở: `\GeoPlane`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `at` | `eq`, ví dụ z = 3 |  |
| `bisector` | `bisects`: hai mặt phẳng |  |
| `bisector-sign` | `index` |  |
| `coeffs` | `eq` |  |
| `dir1`, `dir2` | `directions` |  |
| `id` | `id` |  |
| `intercepts` | `eq`, hoặc `points` |  |
| `line`, `lines`, `parallel-lines` | `lines`: hai đường cắt nhau hoặc song song |  |
| `normal` | `normal` |  |
| `parallel-to` | `parallel-to` |  |
| `perp-bisector` | `midperp-of` |  |
| `perp-to` | `perpendicular-to` |  |
| `point` | `through` |  |
| `radical-plane` | `radical-axis-of`: hai mặt cầu |  |
| `special`, `xy`, `yz`, `zx` | `eq`: z = 0, x = 0, y = 0 |  |
| `tangent-to` | `tangent-to` |  |
| `through` | `points`, hoặc `through` khi đi với một điều kiện khác |  |

### Họ khóa `vẽ/common`

Dùng ở: `\GeoDraw`, `\GeoDrawArc`, `\GeoDrawCircle`, `\GeoDrawConic`, `\GeoDrawLabel`, `\GeoDrawLine`, `\GeoDrawLocus`, `\GeoDrawPlane`, `\GeoDrawPoint`, `\GeoDrawPolygon`, `\GeoDrawRay`, `\GeoDrawSector`, `\GeoDrawSegment`, `\GeoDrawSolid`, `\GeoDrawSphere`, `\GeoDrawVector`, `\GeoMarkAngle`, `\GeoMarkEqual`, `\GeoMarkLength`, `\GeoMarkParallel`, `\GeoMarkRightAngle`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `accent`, `auxiliary`, `hidden`, `locus`, `primary`, `secondary` | vai trò vẽ: `style` và `\TCStyle` |  |
| `role` | vai trò vẽ: `style` |  |

### Họ khóa `vẽ/figure`

Dùng ở: môi trường `geofigure`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `axes` | `axes` |  |
| `baseline` | không giữ: đặt hình bằng LaTeX |  |
| `canvas` | màu nền lấy từ `theme` |  |
| `canvas-padding` | `padding` |  |
| `fit-height` | `figure-height` |  |
| `fit-width` | `figure-width` |  |
| `layers` | không giữ: thứ tự lớp cố định, tô trước nét sau |  |
| `projection`, `view` | `camera` |  |
| `theme` | `theme` |  |

### Họ khóa `vẽ/plane`

Dùng ở: `\GeoDrawPlane`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `center`, `size`, `through` | không giữ: miền vẽ mặt phẳng tự tính từ các điểm trong hình |  |
| `fill` | `fill` |  |
| `fill-opacity` | `style` |  |
| `label` | `labels` |  |
| `label-corner` | `label-position` |  |

### Họ khóa `vẽ/sphere`

Dùng ở: `\GeoDrawSphere`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `cut-by` | đường tròn giao: `\GeoDrawCircle{meet}` |  |
| `equator` | `show`: giá trị `equator` |  |
| `radius-label` | `labels` |  |
| `shade` | `fill` |  |
| `show-center` | `show`: giá trị `center` |  |
| `show-radius` | `show`: giá trị `radius` |  |
| `tilt` | `camera` |  |

### Họ khóa `vẽ/solid`

Dùng ở: `\GeoDrawSolid`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `apex` | `apex` |  |
| `center` | `center` |  |
| `faces` | `faces` |  |
| `fill-faces` | `fill` |  |
| `highlight-face` | `highlight` |  |
| `radius` | `radius` |  |
| `shape` | `kind` |  |
| `show-axis` | `show`: giá trị `axis` |  |
| `top` | `height` |  |

### Họ khóa `vẽ/mark-right`

Dùng ở: `\GeoMarkRightAngle`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `fill` | `fill` |  |
| `mark` | không giữ: góc vuông luôn dùng dấu vuông, theo sách giáo khoa |  |
| `size` | `radius` |  |

### Họ khóa `vẽ/mark-angle`

Dùng ở: `\GeoMarkAngle`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `arcs`, `ticks` | `count` |  |
| `directed` | `directed` |  |
| `eccentricity`, `gap` | không giữ: chỗ đặt nhãn và khoảng cách cung tự tính |  |
| `fill` | `fill` |  |
| `label` | `label` |  |
| `label-style` | `style` |  |
| `radius` | `radius` |  |
| `reflex` | `reflex` |  |

### Họ khóa `vẽ/mark-equal`

Dùng ở: `\GeoMarkEqual`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `gap`, `mark`, `size`, `tilt` | không giữ thành khóa riêng: cỡ, độ nghiêng, loại dấu là `style` |  |
| `ticks` | `count` |  |

### Họ khóa `vẽ/mark-parallel`

Dùng ở: `\GeoMarkParallel`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `arrows` | `count` |  |
| `gap`, `pos`, `size` | không giữ thành khóa riêng: cỡ, độ nghiêng, loại dấu là `style` |  |

### Họ khóa `vẽ/mark-length`

Dùng ở: `\GeoMarkLength`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `label` | `label` |  |
| `offset` | `offset` |  |
| `side` | `side` |  |
| `sloped` | `label-position` |  |
| `style` | `style` |  |

### Họ khóa `vẽ/label`

Dùng ở: `\GeoDrawLabel`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `auto-avoid`, `avoid`, `distance`, `leader`, `mode`, `pos` | `label-position`; không ghi thì tự tránh nét vẽ |  |
| `halo` | `style` |  |
| `labels`, `text` | `label` |  |

### Họ khóa `vẽ/point`

Dùng ở: `\GeoDrawPoint`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `label`, `labels` | `labels` |  |
| `shape`, `size` | `style` |  |

### Họ khóa `vẽ/segment`

Dùng ở: `\GeoDrawSegment`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `extend`, `extend-end`, `extend-start` | `extent`; kéo dài một đoạn cụ thể thì khai hai mút bằng `points` |  |
| `label` | `labels` |  |
| `label-pos`, `sloped` | `label-position` |  |

### Họ khóa `vẽ/ray`

Dùng ở: `\GeoDrawRay`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `label` | `labels` |  |
| `label-pos` | `label-position` |  |
| `length` | `extent`; kéo dài một đoạn cụ thể thì khai hai mút bằng `points` |  |

### Họ khóa `vẽ/line`

Dùng ở: `\GeoDrawLine`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `label` | `labels` |  |
| `label-pos` | `label-position` |  |
| `length` | `extent`; kéo dài một đoạn cụ thể thì khai hai mút bằng `points` |  |

### Họ khóa `vẽ/vector`

Dùng ở: `\GeoDrawVector`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `label` | `labels` |  |
| `label-pos` | `label-position` |  |

### Họ khóa `vẽ/circle`

Dùng ở: `\GeoDrawCircle`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `pattern` | `style` |  |
| `radius-label` | `labels` |  |
| `show-center` | `show`: giá trị `center` |  |
| `show-radius` | `show`: giá trị `radius` |  |

### Họ khóa `vẽ/arc`

Dùng ở: `\GeoDrawArc`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `label` | `labels` |  |

### Họ khóa `vẽ/sector`

Dùng ở: `\GeoDrawSector`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `fill` | `fill` |  |
| `fill-opacity`, `pattern` | `style` |  |

### Họ khóa `vẽ/polygon`

Dùng ở: `\GeoDrawPolygon`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `pattern` | `style` |  |
| `show-vertices` | `show`: giá trị `vertices` |  |

### Họ khóa `vẽ/conic`

Dùng ở: `\GeoDrawConic`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `domain` | `window` cắt phần cần vẽ |  |
| `samples` | không giữ: đường cong vẽ bằng công thức, không lấy mẫu |  |
| `show-asymptotes` | `show`: giá trị `asymptotes` |  |
| `show-axes` | `show`: giá trị `axes` |  |
| `show-directrix` | `show`: giá trị `directrices` |  |
| `show-foci` | `show`: giá trị `foci` |  |

### Họ khóa `vẽ/locus`

Dùng ở: `\GeoDrawLocus`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `cycle` | `is-cycle` |  |
| `from`, `to` | `domain` |  |
| `jump-threshold` | không giữ: chỗ nhảy tự nhận ra và ngắt nét |  |
| `point` | `point` |  |
| `show-direction` | `show`: giá trị `direction` |  |
| `smooth` | `style` |  |
| `steps` | `steps` |  |
| `var` | `var` |  |

### Họ khóa `vẽ/viewport`

Dùng ở: `\GeoViewport`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `aspect` | không giữ: hai trục luôn cùng tỉ lệ trong hình học |  |
| `draw` | `axes`, `grid`; khung bao bằng `style` |  |
| `fit-height` | `figure-height` |  |
| `fit-width` | `figure-width` |  |
| `label-margin` | không giữ: khung tự tính luôn chừa chỗ cho nhãn |  |
| `outlier-arrows`, `outlier-factor`, `outlier-style` | không giữ: chọn phần cần thấy bằng `focus`; đường ra ngoài khung bị cắt đúng mép |  |
| `padding`, `padding-x`, `padding-y` | `padding` |  |

### Họ khóa `vẽ/grid`

Dùng ở: `\GeoGrid`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `axes`, `axes-3d` | `axes` |  |
| `grid`, `step`, `subgrid` | `grid`: tắt, bật, hoặc bước lưới chính và phụ |  |
| `labels`, `origin-label`, `x-step`, `x-ticks`, `y-step`, `z-step` | `ticks` |  |
| `x-label`, `y-label`, `z-label` | `axis-labels` |  |

### Họ khóa `vẽ/theme`

Dùng ở: `\GeoDefineTheme`.

| Khóa cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `inherits` | tham số theme cha của `\TCDefineTheme` |  |

## 3. Giá trị lựa chọn cũ

### `type` của `\GeoPoint`

| Giá trị cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `barycenter` | `\GeoSolvePoint{centroid-of, weights}` |  |
| `barycentric` | `\GeoSolvePoint{weights, triangle, system=barycentric}` |  |
| `centroid` | `\GeoSolvePoint{centroid-of}` |  |
| `cyclocevian` | `\GeoSolvePoint{conjugate-of, triangle, conjugate=cyclocevian}` |  |
| `cylindrical` | `\GeoSolvePoint{cylindrical}` |  |
| `divide-segment` | `\GeoSolvePoint{divides, ratio}` |  |
| `fermat`, `fermat1` | trường Triangle.fermat-1 |  |
| `fermat2` | trường Triangle.fermat-2 |  |
| `feuerbach` | trường Triangle.feuerbach |  |
| `feuerbachA`, `feuerbachB`, `feuerbachC` | trường Triangle.feuerbach-points |  |
| `gergonne` | trường Triangle.gergonne |  |
| `glide-reflection` | `\GeoSolveTransform{kind=glide-reflection, object, axis, vector}` |  |
| `harmonic`, `harmonic-conjugate` | `\GeoSolvePoint{harmonic-of}` |  |
| `homothetic-center`, `homothety-center` | `\GeoSolvePoint{similarity-of, side}` |  |
| `homothety` | `\GeoSolveTransform{kind=homothety, object, center, ratio}` |  |
| `intersection` | `\GeoSolvePoint{meet, index}` |  |
| `inversion` | `\GeoSolveTransform{kind=inversion, object, circle}` |  |
| `isodynamic1` | trường Triangle.isodynamic-1 |  |
| `isodynamic2` | trường Triangle.isodynamic-2 |  |
| `isogonal` | `\GeoSolvePoint{conjugate-of, triangle, conjugate=isogonal}` |  |
| `isotomic` | `\GeoSolvePoint{conjugate-of, triangle, conjugate=isotomic}` |  |
| `johnson` | trường Triangle.johnson |  |
| `kosnita` | trường Triangle.kosnita |  |
| `linepoint` | `\GeoSolvePoint{on, position}` |  |
| `midpoint` | `\GeoSolvePoint{midpoint-of}` |  |
| `miquel` | `\GeoSolveTheorem{kind=miquel, objects}` |  |
| `musselman` | trường Triangle.musselman |  |
| `nagel` | trường Triangle.nagel |  |
| `orthopole` | `\GeoSolvePoint{triangle, which=orthopole, line}` |  |
| `parallelogram` | `\GeoSolvePoint{parallelogram-of}` |  |
| `polar` | `\GeoSolvePoint{radius, angle, center}` |  |
| `pole` | `\GeoSolvePoint{pole-of, circle}` |  |
| `poncelet` | `\GeoSolveTheorem{kind=poncelet, points}` |  |
| `pos` | `\GeoSolvePoint{coords}` |  |
| `projection` | `\GeoSolvePoint{foot-of, onto}` |  |
| `radical-center` | `\GeoSolvePoint{meet}` của hai trục đẳng phương |  |
| `random-arc`, `random-circle`, `random-line`, `random-on-arc`, `random-on-circle`, `random-on-conic`, `random-on-line`, `random-on-segment`, `random-on-sphere`, `random-on-triangle`, `random-segment`, `random-sphere` | `\GeoSolvePoint{random-on, seed}` |  |
| `random-ball`, `random-disk`, `random-in-circle`, `random-in-conic`, `random-in-sphere`, `random-in-triangle`, `random-triangle` | `\GeoSolvePoint{random-in, seed}` |  |
| `random-box`, `random-in-box` | `\GeoSolvePoint{random-box, seed}` |  |
| `reflection` | `\GeoSolveTransform{kind=line-reflection, object, axis}`, `\GeoSolveTransform{kind=plane-reflection, object, plane}`, `\GeoSolveTransform{kind=point-reflection, object, center}` |  |
| `rotation` | `\GeoSolveTransform{kind=rotation, object, center, angle}` |  |
| `schiffler` | trường Triangle.schiffler |  |
| `similarity-center`, `spiral-center` | `\GeoSolveTransform{kind=between, from-object, to-object}`, trường Transform.center |  |
| `spherical` | `\GeoSolvePoint{spherical}` |  |
| `spiral` | `\GeoSolveTransform{kind=spiral, object, center, angle, ratio}` |  |
| `tangent-contact` | trường Line.contacts của `\GeoSolveLine{tangent-to, through, index}` |  |
| `taylor` | trường Triangle.taylor |  |
| `terquem`, `terquem-point` | `\GeoSolvePoint{triangle, which=terquem, at}` |  |
| `translation`, `vector` | `\GeoSolveTransform{kind=translation, object, vector}` |  |
| `trilinear` | `\GeoSolvePoint{weights, triangle, system=trilinear}` |  |

### `type` của `\GeoLine`

| Giá trị cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `altitude` | `\GeoSolveLine{triangle, which=altitude, at}` |  |
| `bisector`, `internal-bisector` | `\GeoSolveLine{triangle, which=internal-bisector, at}` |  |
| `butterfly-chord` | `\GeoSolveTheorem{kind=butterfly, circle, midpoint, lines}` |  |
| `chord-of-contact`, `polar` | `\GeoSolveLine{polar-of, circle}` |  |
| `chord-of-length` | `\GeoSolveLine{circle, chord-length, through, index}` |  |
| `cleaver` | `\GeoSolveLine{triangle, which=cleaver, at}` |  |
| `common-tangent` | `\GeoSolveLine{tangent-to, side=external, index}` |  |
| `desargues-axis` | `\GeoSolveTheorem{kind=desargues, objects}` |  |
| `droz-farny` | `\GeoSolveLine{triangle, which=droz-farny, at}` |  |
| `euler` | `\GeoSolveLine{triangle, which=euler}` |  |
| `external-bisector` | `\GeoSolveLine{triangle, which=external-bisector, at}` |  |
| `external-bisector-axis` | `\GeoSolveLine{triangle, which=external-bisector-axis}` |  |
| `inversion` | `\GeoSolveTransform{kind=inversion, object, circle}` |  |
| `lemoine`, `lemoine-axis` | `\GeoSolveLine{triangle, which=lemoine}` |  |
| `median` | `\GeoSolveLine{triangle, which=median, at}` |  |
| `monge`, `monge-line` | `\GeoSolveTheorem{kind=monge, objects}` |  |
| `newton`, `newton-gauss` | `\GeoSolveTheorem{kind=newton, points}` |  |
| `orthic-axis` | `\GeoSolveLine{triangle, which=orthic}` |  |
| `pappus` | `\GeoSolveTheorem{kind=pappus, points}` |  |
| `pascal` | `\GeoSolveTheorem{kind=pascal, points}` |  |
| `secant` | `\GeoSolveLine{through, angle}`, hoặc `\GeoSolveLine{circle, chord-length, through}` |  |
| `simson` | `\GeoSolveLine{triangle, which=simson, at}` |  |
| `spiral` | `\GeoSolveTransform{kind=spiral, object, center, angle, ratio}` |  |
| `splitter` | `\GeoSolveLine{triangle, which=splitter, at}` |  |
| `steiner` | `\GeoSolveLine{triangle, which=steiner, at}` |  |
| `symmedian` | `\GeoSolveLine{triangle, which=symmedian, at}` |  |
| `trilinear-polar` | `\GeoSolveLine{triangle, which=trilinear-polar, at}` |  |

### `type` của `\GeoTriangle`

| Giá trị cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `anticomplementary` | `\GeoSolveTriangle{triangle, which=anticomplementary}` |  |
| `antipedal` | `\GeoSolveTriangle{triangle, which=antipedal, at}` |  |
| `billiard` | `\GeoSolveTriangle{triangle, which=orthic}`: quỹ đạo bi-a chính là tam giác chân đường cao |  |
| `cevian` | `\GeoSolveTriangle{triangle, which=cevian, at}` |  |
| `cevian-nest` | `\GeoSolveTriangle{triangle, which=cevian-nest, at}` |  |
| `contact`, `intouch` | `\GeoSolveTriangle{triangle, which=intouch}` |  |
| `euler` | `\GeoSolveTriangle{triangle, which=euler}` |  |
| `excentral` | `\GeoSolveTriangle{triangle, which=excentral}` |  |
| `extouch` | `\GeoSolveTriangle{triangle, which=extouch}` |  |
| `johnson` | `\GeoSolveTriangle{triangle, which=johnson}` |  |
| `macbeath` | `\GeoSolveTriangle{triangle, which=macbeath}` |  |
| `medial` | `\GeoSolveTriangle{triangle, which=medial}` |  |
| `morley` | `\GeoSolveTriangle{triangle, which=morley}` |  |
| `napoleon`, `napoleon-outer` | `\GeoSolveTriangle{triangle, which=napoleon-outer}` |  |
| `napoleon-inner` | `\GeoSolveTriangle{triangle, which=napoleon-inner}` |  |
| `orthic` | `\GeoSolveTriangle{triangle, which=orthic}` |  |
| `pedal` | `\GeoSolveTriangle{triangle, which=pedal, at}` |  |
| `polar` | `\GeoSolveTriangle{triangle, which=polar, circle}` |  |
| `spiral` | `\GeoSolveTransform{kind=spiral, object, center, angle, ratio}` |  |
| `symmedian` | `\GeoSolveTriangle{triangle, which=symmedian}` |  |
| `tangential` | `\GeoSolveTriangle{triangle, which=tangential}` |  |

### `type` của `\GeoCircle` và `\GeoSphere`

| Giá trị cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `apollonius` | `\GeoSolveCircle{divides, ratio}`, hoặc `\GeoSolveCircle{triangle, which=apollonius-a}` |  |
| `brocard` | `\GeoSolveCircle{triangle, which=brocard}` |  |
| `ccc` | `\GeoSolveCircle{tangent-to, contact, index}` |  |
| `coaxial` | `\GeoSolveCircle{coaxial-with, position}` |  |
| `ex-mixtilinear`, `mixtilinear-ex` | `\GeoSolveCircle{triangle, which=ex-mixtilinear-a}` |  |
| `hagge` | `\GeoSolveCircle{triangle, which=hagge, at}` |  |
| `inversion` | `\GeoSolveTransform{kind=inversion, object, circle}` |  |
| `llr`, `pll`, `ppc`, `ppl` | `\GeoSolveCircle{tangent-to, through, index}`; bán kính cho trước là `\GeoSolveCircle{tangent-to, radius, index}` |  |
| `mixtilinear` | `\GeoSolveCircle{triangle, which=mixtilinear-a}` |  |
| `orthogonal` | `\GeoSolveCircle{orthogonal-to, through}` |  |
| `spieker` | `\GeoSolveCircle{triangle, which=spieker}` |  |
| `spiral` | `\GeoSolveTransform{kind=spiral, object, center, angle, ratio}` |  |
| `taylor` | `\GeoSolveCircle{triangle, which=taylor}` |  |
| `terquem`, `terquem-circle` | `\GeoSolveCircle{triangle, which=terquem, at}` |  |

### `type` của `\GeoSolve`

| Giá trị cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `angle` | `\GeoSolveMeasure{kind=angle, objects, directed}` |  |
| `angle-copy` | `\GeoSolveMeasure{kind=angle, objects, directed}`, rồi `\GeoSolveTransform{kind=rotation, object, center, angle}` |  |
| `apollonius-circle` | `\GeoSolveCircle{divides, ratio}` |  |
| `arc-midpoint` | `\GeoSolvePoint{arc-midpoint-of, circle, avoids-point}` |  |
| `area`, `polygon-area`, `triangle-area` | trường Triangle.area, Polygon.area, Circle.area, Conic.area, Sphere.surface-area |  |
| `barycentric`, `barycentric-coords` | trường Point.barycentric của `\GeoSolvePoint{coords, triangle}` |  |
| `butterfly-chord` | `\GeoSolveTheorem{kind=butterfly, circle, midpoint, lines}` |  |
| `chord-of-contact`, `polar-line` | `\GeoSolveLine{polar-of, circle}` |  |
| `chord-of-length` | `\GeoSolveLine{circle, chord-length, through, index}` |  |
| `circle-circle-intersect`, `line-circle-intersect`, `line-conic-intersect`, `line-line-intersect`, `line-plane-intersect` | `\GeoSolvePoint{meet, index}` |  |
| `circle-circle-other-intersect`, `line-circle-other-intersect` | `\GeoSolvePoint{meet, other-than}` |  |
| `circle-tangent-ccc` | `\GeoSolveCircle{tangent-to, contact, index}` |  |
| `circle-tangent-llr` | `\GeoSolveCircle{tangent-to, radius, index}` |  |
| `circle-tangent-pll`, `circle-tangent-ppc`, `circle-tangent-ppl` | `\GeoSolveCircle{tangent-to, through, index}` |  |
| `common-tangent` | `\GeoSolveLine{tangent-to, side=external, index}` |  |
| `cyclocevian-conjugate` | `\GeoSolvePoint{conjugate-of, triangle, conjugate=cyclocevian}` |  |
| `distance` | `\GeoSolveMeasure{kind=distance, objects}` |  |
| `inversion` | `\GeoSolveTransform{kind=inversion, object, circle}` |  |
| `isodynamic1` | trường Triangle.isodynamic-1 |  |
| `isodynamic2` | trường Triangle.isodynamic-2 |  |
| `isogonal-conjugate` | `\GeoSolvePoint{conjugate-of, triangle, conjugate=isogonal}` |  |
| `isogonal-line` | `\GeoSolveLine{isogonal-of, points}` |  |
| `isotomic-conjugate` | `\GeoSolvePoint{conjugate-of, triangle, conjugate=isotomic}` |  |
| `line-bisector` | `\GeoSolveLine{bisects, index}` |  |
| `mixtilinear-circle` | `\GeoSolveCircle{triangle, which=mixtilinear-a}` |  |
| `orthic-axis` | `\GeoSolveLine{triangle, which=orthic}` |  |
| `parallel-tangents` | `\GeoSolveLine{tangent-to, parallel-to, index}` |  |
| `perimeter` | trường Triangle.perimeter, Polygon.perimeter, Circle.circumference, Conic.arc-length |  |
| `perspective-triangles` | `\GeoSolveTheorem{kind=desargues, objects}`, trường Theorem.point, Theorem.line |  |
| `plane-plane-intersect` | `\GeoSolveLine{meet}` |  |
| `plane-sphere-intersect` | `\GeoSolveCircle{meet}` |  |
| `polar-triangle` | `\GeoSolveTriangle{triangle, which=polar, circle}` |  |
| `pole-point` | `\GeoSolvePoint{pole-of, circle}` |  |
| `power` | `\GeoSolveMeasure{kind=power, objects}` |  |
| `project` | `\GeoSolvePoint{foot-of, onto}` |  |
| `radical-center` | `\GeoSolvePoint{meet}` của hai trục đẳng phương; đường tròn trực giao là `\GeoSolveCircle{orthogonal-to}` |  |
| `random-points` | `\GeoSolvePoint{random-on, seed, count}`: các điểm mang tên id-1, id-2… |  |
| `reflect` | `\GeoSolveTransform{kind=line-reflection, object, axis}`, và các phép đối xứng khác |  |
| `secant` | `\GeoSolveLine{through, angle}`, hoặc `\GeoSolveLine{circle, chord-length, through}` |  |
| `segment-circle-intersect`, `segment-segment-intersect` | `\GeoSolvePoint{meet, within=segment}` |  |
| `simson-line` | `\GeoSolveLine{triangle, which=simson, at}` |  |
| `skew-lines` | `\GeoSolveLine{common-perp-of}`; khoảng cách là trường Line.length |  |
| `spiral` | `\GeoSolveTransform{kind=spiral, object, center, angle, ratio}` |  |
| `spiral-center` | `\GeoSolveTransform{kind=between, from-object, to-object}`, trường Transform.center, Transform.angle, Transform.ratio |  |
| `steiner-line` | `\GeoSolveLine{triangle, which=steiner, at}` |  |
| `tangent-length` | `\GeoSolveMeasure{kind=tangent-length, objects}` |  |
| `tangent-points` | `\GeoSolveLine{tangent-to, through, index}`, trường Line.contacts |  |
| `tetrahedron-volume` | `\GeoSolveSolid{kind=tetrahedron, points}`, trường Solid.volume |  |
| `trilinear-polar` | `\GeoSolveLine{triangle, which=trilinear-polar, at}` |  |

### `type` của `\GeoConic`

| Giá trị cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `hyperbola` | `\GeoSolveConic{kind=hyperbola, semi-axes, center}` |  |
| `parabola` | `\GeoSolveConic{vertex, focal-parameter}` |  |

### `type` của `\GeoSector`

| Giá trị cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `annulus` | `\GeoSolveArc{circle, from-angle, to-angle, shape=annulus, inner-radius}` |  |
| `segment` | `\GeoSolveArc{circle, from-angle, to-angle, shape=segment}` |  |

### `contact` và `mode` của đường tròn tiếp xúc

| Giá trị cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `inner` | `\GeoSolveCircle{tangent-to, contact=internal}` |  |
| `outer` | `\GeoSolveCircle{tangent-to, contact=external}` |  |
| `soddy-inner` | `\GeoSolveCircle{tangent-to, contact=soddy-inner}` |  |
| `soddy-outer` | `\GeoSolveCircle{tangent-to, contact=soddy-outer}` |  |

### `filter` khi chọn giao điểm

| Giá trị cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `far-point` | `\GeoSolvePoint{meet, farthest-from}` |  |
| `near-point` | `\GeoSolvePoint{meet, nearest-to}` |  |
| `on-segment` | `\GeoSolvePoint{meet, within=segment}` |  |

### `projection` khi vẽ hình không gian

| Giá trị cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `cabinet`, `cavalier`, `isometric`, `perspective` | cùng tên, trong `camera` |  |

### `shape` của điểm và khối

| Giá trị cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `cone` | `\GeoDrawSolid{kind=cone, center, radius, height}` |  |
| `cross`, `diamond`, `hollow` | `style` |  |
| `cylinder` | `\GeoDrawSolid{kind=cylinder, center, radius, height}` |  |
| `polyhedron` | `\GeoDrawSolid{kind=polyhedron, faces}` |  |

### `mark` của `\GeoMarkEqual`

| Giá trị cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `circle`, `cross` | `style` |  |

### Tên tâm và điểm đặc biệt của tam giác

| Giá trị cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `A`, `B`, `C` | trường Triangle.vertices, hoặc tên điểm đã khai |  |
| `apollocenterA`, `apollocenterB`, `apollocenterC` | trường Triangle.apollonius-centers |  |
| `bevan` | trường Triangle.bevan |  |
| `bisectA`, `bisectB`, `bisectC` | trường Triangle.bisector-feet |  |
| `brocard1` | trường Triangle.brocard-1 |  |
| `brocard2` | trường Triangle.brocard-2 |  |
| `brocardcenter` | trường Triangle.brocard-center |  |
| `brocardmid` | trường Triangle.brocard-midpoint |  |
| `centroid` | trường Triangle.centroid |  |
| `circumcenter` | trường Triangle.circumcenter |  |
| `delongchamps` | trường Triangle.de-longchamps |  |
| `eulerA`, `eulerB`, `eulerC` | trường Triangle.euler-points |  |
| `excenterA`, `excenterB`, `excenterC` | trường Triangle.excenter-a, Triangle.excenter-b, Triangle.excenter-c |  |
| `fermat`, `fermat1`, `torricelli` | trường Triangle.fermat-1 |  |
| `fermat2` | trường Triangle.fermat-2 |  |
| `feuerbach` | trường Triangle.feuerbach |  |
| `feuerbachA`, `feuerbachB`, `feuerbachC` | trường Triangle.feuerbach-points |  |
| `footA`, `footB`, `footC` | trường Triangle.altitude-feet |  |
| `gergonne` | trường Triangle.gergonne |  |
| `incenter` | trường Triangle.incenter |  |
| `johnson` | trường Triangle.johnson |  |
| `kosnita` | trường Triangle.kosnita |  |
| `midA`, `midB`, `midC` | trường Triangle.midpoints |  |
| `mittenpunkt` | trường Triangle.mittenpunkt |  |
| `musselman` | trường Triangle.musselman |  |
| `nagel` | trường Triangle.nagel |  |
| `ninepoint` | trường Triangle.nine-point |  |
| `orthocenter` | trường Triangle.orthocenter |  |
| `schiffler` | trường Triangle.schiffler |  |
| `soddyin` | trường Triangle.soddy-inner |  |
| `soddyout` | trường Triangle.soddy-outer |  |
| `spieker` | trường Triangle.spieker |  |
| `symfootA`, `symfootB`, `symfootC` | trường Triangle.symmedian-feet |  |
| `symmedian` | trường Triangle.symmedian |  |
| `taylor` | trường Triangle.taylor |  |
| `touchA`, `touchB`, `touchC` | trường Triangle.contacts |  |

### khóa `convention`

| Giá trị cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `pa-pb`, `pb-pa` | không giữ: một quy ước duy nhất cho `ratio` |  |

### khóa `on-error`

| Giá trị cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `error` | `on-error=error` |  |
| `silent` | `on-error=silent` |  |
| `warning` | `on-error=warning` |  |

### khóa `overwrite`

| Giá trị cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `allow`, `error`, `warn` | không giữ: khai lại thì thay hẳn |  |

### khóa `locale`

| Giá trị cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `en` | `locale=en` |  |
| `vi` | `locale=vi` |  |

### khóa `compat`

| Giá trị cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |

### khóa `preamble-commands`

| Giá trị cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `false`, `true` | không giữ |  |

### khóa `triangle-objects`

| Giá trị cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `all`, `lean` | không giữ: mọi tâm là trường |  |

### khóa `skew`

| Giá trị cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `midpoint` | trường Line.midpoint của `\GeoSolveLine{common-perp-of}` |  |
| `undefined` | không giữ: hai đường chéo nhau mà lấy giao điểm thì báo lỗi |  |

### khóa `objects`

| Giá trị cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `all`, `core`, `lean` | không giữ: mọi tâm là trường |  |

## 4. Trường kết quả cũ

Các trường được đọc trong bài test và tài liệu của gói cũ. `N` là một số bất kỳ.

| Trường cũ | Chuẩn mới | Bạn quyết |
| :--- | :--- | :--- |
| `R` | trường Triangle.circumradius |  |
| `a`, `b`, `c`, `d` | đường và mặt phẳng: Line.a, Plane.a; tam giác: Triangle.sides; conic: Conic.eq |  |
| `area` | trường Triangle.area, Polygon.area, Circle.area |  |
| `center` | trường Circle.center, Conic.center |  |
| `chord` | trường Arc.chord |  |
| `conic-type` | trường Conic.kind |  |
| `coord` | trường Point.coords |  |
| `cx`, `x` | trường Point.x; với đường tròn là {K.center.x} |  |
| `cy`, `y` | trường Point.y; với đường tròn là {K.center.y} |  |
| `cz`, `z` | trường Point.z; với mặt cầu là {S.center.z} |  |
| `diam`, `diameter` | hai lần Circle.radius |  |
| `distO` | `\GeoSolveMeasure{kind=distance, objects}` |  |
| `e` | trường Conic.eccentricity |  |
| `eq` | trường Circle.eq, Conic.eq |  |
| `eq-canonical` | trường Conic.canonical-eq |  |
| `length` | trường Line.length, Arc.length |  |
| `perimeter` | trường Triangle.perimeter, Polygon.perimeter, Circle.circumference |  |
| `r` | trường Circle.radius, Triangle.inradius |  |
| `sector-type` | `shape` của Arc |  |
| `type` | trường chung `type` |  |
| `u`, `v`, `w` | trường Point.barycentric; vectơ chỉ phương là Line.direction |  |

## 5. Gói hiện nay

### `Point`: `\GeoDefinePoint`, `\GeoSolvePoint`, `\GeoDrawPoint`

| Loại | Hiện nay | Chuẩn mới |
| :--- | :--- | :--- |
| nhập | `coords` | giữ |
| trường | `x`, `y` | giữ |
| trường | `distance` | `\GeoSolveMeasure{kind=distance, objects}` |
| trường | `midpoint` | `\GeoSolvePoint{midpoint-of}` |

### `Line`: `\GeoDefineLine`, `\GeoSolveLine`, `\GeoDrawLine`

| Loại | Hiện nay | Chuẩn mới |
| :--- | :--- | :--- |
| nhập | `points`, `eq` | giữ |
| trường | `a`, `b`, `c`, `slope`, `length`, `angle` | giữ |

### `Circle`: `\GeoDefineCircle`, `\GeoSolveCircle`, `\GeoDrawCircle`

| Loại | Hiện nay | Chuẩn mới |
| :--- | :--- | :--- |
| nhập | `center`, `radius`, `points` | giữ |
| trường | `center`, `radius`, `area`, `circumference` | giữ |
| trường | `power` | `\GeoSolveMeasure{kind=power, objects}` |

### `Triangle`: `\GeoDefineTriangle`, `\GeoSolveTriangle`, `\GeoDrawTriangle`

| Loại | Hiện nay | Chuẩn mới |
| :--- | :--- | :--- |
| nhập | `points` | giữ |
| trường | `area`, `perimeter`, `sides`, `angles`, `circumcenter`, `incenter`, `orthocenter`, `centroid` | giữ |

### `Polygon`: `\GeoDefinePolygon`, `\GeoSolvePolygon`, `\GeoDrawPolygon`

| Loại | Hiện nay | Chuẩn mới |
| :--- | :--- | :--- |
| nhập | `points` | giữ |
| trường | `area`, `signed-area`, `perimeter`, `is-convex` | giữ |

### `Conic`: `\GeoDefineConic`, `\GeoSolveConic`, `\GeoDrawConic`

| Loại | Hiện nay | Chuẩn mới |
| :--- | :--- | :--- |
| nhập | `center` | giữ |
| nhập | `geo-params` | `semi-axes`, `angle`, thêm `kind` |
| trường | `eccentricity`, `foci`, `area`, `arc-length` | giữ |

### `Transform`: `\GeoDefineTransform`, `\GeoSolveTransform`, `\GeoDrawTransform`

| Loại | Hiện nay | Chuẩn mới |
| :--- | :--- | :--- |
| nhập | `target-obj` | `object` |
| nhập | `kind`, `center` | giữ |
| nhập | `geo-params` | `vector`, `angle`, `ratio`, `axis`: mỗi phép một khóa riêng |
| trường | `image`, `matrix` | giữ |

### `Solid`: `\GeoDefineSolid`, `\GeoSolveSolid`, `\GeoDrawSolid`

Mặt cầu chuyển thành đối tượng riêng `\GeoSolveSphere{center, radius}`; Solid dành cho các khối khác

| Loại | Hiện nay | Chuẩn mới |
| :--- | :--- | :--- |
| nhập | `center-3d` | `center` của Sphere |
| nhập | `radius` | `radius` của Sphere |
| trường | `volume` | trường Sphere.volume |
| trường | `surface-area` | trường Sphere.surface-area |

## 6. Lệnh của chuẩn mới

Kiểu nhập, khóa, trường của từng đối tượng: [phụ lục B](../phu-luc-b_doi-tuong.md#fastgeo). Ngoài ra mọi gói có `\GeoSetup`, `GeoScope`, `\GeoVal`, `\GeoGet`, `\GeoPrint`, `\GeoClear`, `\GeoShow`, `\GeoExport`.

| Lệnh | Nghĩa | Kiểu nhập | Khóa | Trường | Gói hiện nay |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `\GeoDefinePoint`, `\GeoSolvePoint`, `\GeoDrawPoint` | Điểm trong mặt phẳng hoặc không gian | 21 | 42 | 6 | có, sẽ mở rộng |
| `\GeoDefineLine`, `\GeoSolveLine`, `\GeoDrawLine` | Đường thẳng, đoạn, tia, vectơ | 17 | 25 | 9 | có, sẽ mở rộng |
| `\GeoDefineCircle`, `\GeoSolveCircle`, `\GeoDrawCircle` | Đường tròn, trong mặt phẳng hoặc trong không gian | 11 | 18 | 6 | có, sẽ mở rộng |
| `\GeoDefineSphere`, `\GeoSolveSphere`, `\GeoDrawSphere` | Mặt cầu | 6 | 7 | 5 | **mới** |
| `\GeoDefineArc`, `\GeoSolveArc`, `\GeoDrawArc` | Cung tròn, hình quạt, hình viên phân, hình vành khăn | 4 | 9 | 4 | **mới** |
| `\GeoDefineTriangle`, `\GeoSolveTriangle`, `\GeoDrawTriangle` | Tam giác, các tâm của nó, và tam giác dẫn xuất | 3 | 7 | 48 | có, sẽ mở rộng |
| `\GeoDefinePolygon`, `\GeoSolvePolygon`, `\GeoDrawPolygon` | Đa giác | 2 | 4 | 6 | có, sẽ mở rộng |
| `\GeoDefineConic`, `\GeoSolveConic`, `\GeoDrawConic` | Elip, hyperbol, parabol | 6 | 13 | 11 | có, sẽ mở rộng |
| `\GeoDefinePlane`, `\GeoSolvePlane`, `\GeoDrawPlane` | Mặt phẳng trong không gian | 11 | 13 | 5 | **mới** |
| `\GeoDefineSolid`, `\GeoSolveSolid`, `\GeoDrawSolid` | Khối trong không gian | 7 | 10 | 5 | có, sẽ mở rộng |
| `\GeoDefineTransform`, `\GeoSolveTransform`, `\GeoDrawTransform` | Phép biến hình của điểm, đường, đường tròn, mặt cầu, đa giác, conic | 11 | 11 | 5 | có, sẽ mở rộng |
| `\GeoDefineMeasure`, `\GeoSolveMeasure`, `\GeoDrawMeasure` | Đại lượng giữa các đối tượng | 4 | 4 | 3 | **mới** |
| `\GeoDefineRelation`, `\GeoSolveRelation`, `\GeoDrawRelation` | Kiểm tra một quan hệ hình học là đúng hay sai | 14 | 6 | 2 | **mới** |
| `\GeoDefineTheorem`, `\GeoSolveTheorem`, `\GeoDrawTheorem` | Đường, điểm, đường tròn của một cấu hình nhiều điểm | 8 | 6 | 4 | **mới** |
| `\GeoDefineMark`, `\GeoSolveMark`, `\GeoDrawMark` | Dấu trên hình: góc, góc vuông, đoạn bằng nhau, song song, độ dài, nhãn | 6 | 11 | 0 | **mới** |
| `\GeoDefineLocus`, `\GeoSolveLocus`, `\GeoDrawLocus` | Điểm phụ thuộc tham số: quỹ tích, quét, giá trị lớn nhất hoặc nhỏ nhất | 2 | 7 | 3 | **mới** |
