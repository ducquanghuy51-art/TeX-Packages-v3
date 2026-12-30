"""Bảng đã có / chưa có: so doi-tuong.toml (chuẩn) với package.toml (gói thật).

    python docs/design/design-001/tien_do.py     # ghi lại tien-do.md và trang Danh mục lệnh của web
"""
import html
import tomllib
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
LIB = ROOT / "TeX-Compute Library"
PAGE = ROOT / "TeX-Guide App" / "content" / "pages" / "danh-muc-lenh.html"
EXTENT = ["line", "segment", "ray", "vector"]   # driver tự kiểm khóa này

# Sửa tay mỗi khi một gói sang bước khác, rồi chạy lại tệp này.
BUOC = [
    ("fastgeo", "xong, đã duyệt và gộp vào main"),
    ("fastfunc", "xong, đã duyệt và gộp vào main"),
    ("faststat", "xong, đã duyệt và gộp vào main"),
    ("fastprob", "xong, đã duyệt và gộp vào main"),
    ("fastgraph", "xong 13 đối tượng, đã duyệt và gộp vào main"),
    ("fastlinalg", "xong, đã duyệt và gộp vào main"),
    ("fastseq", "xong, đã duyệt và gộp vào main"),
    ("fastset", "xong, đã duyệt và gộp vào main"),
    ("fasttrig", "xong, đã duyệt và gộp vào main"),
    ("Hướng dẫn dùng (HUONG-DAN-AI)", "đã viết lại cho 10 gói: mỗi cách khai một dòng mẫu; mọi dòng chạy được"),
    ("Print in từ bằng tiếng Việt", "bảng từ đã duyệt, đã viết mã cho 10 gói; đã duyệt và gộp vào main"),
    ("Gói style chỉ dùng LuaLaTeX", "xong cả 14 gói; ảnh Stewart đã duyệt, gộp vào main"),
    ("Tài liệu chuẩn thiết kế (docs/standards)", "đã viết, chờ chủ dự án đọc"),
    ("Lệnh riêng của kiểu sách trên web", "Stewart đã duyệt. Đợt 1 (university-08, university-09, school-02, school-10: 86 lệnh, 73 hình) đang kiểm, chờ duyệt; 9 kiểu còn lại chưa làm"),
    ("Stewart: stgraph, stpitfall, stconcept", "xong, đã duyệt"),
    ("Stewart: chữ Chứng minh trơ cuối trang", "xong, đã duyệt"),
]


def doc(path):
    return tomllib.loads(path.read_text(encoding="utf-8"))


def ten(ds):
    return ds.replace(",", " ").split() if isinstance(ds, str) else list(ds)


def so_sanh(chuan, that, khoa_chung):
    """[(nhóm, đã có, chưa có)] của một đối tượng."""
    if that is None:
        that = {}
    ve = that.get("draw", {}).get("keys", [])
    khoa = {*that.get("input", []), *that.get("solve", {}).get("keys", []), *ve}
    nhom = [("Kiểu nhập", list(chuan.get("kieu", {})), that.get("forms", {})),
            ("Trường kết quả", ten(chuan.get("ket_qua", "")), that.get("solve", {}).get("fields", {}))]
    for k, gia_tri in chuan.get("chon", {}).items():
        co = that.get("choices", {}).get(k) or (khoa_chung.get(k, {}).get("choices", []) if k in khoa else [])
        nhom.append((f"Giá trị của {k}", ten(gia_tri), co or (EXTENT if k == "extent" and k in khoa else [])))
    nhom.append(("Khóa vẽ", ten(chuan.get("ve", "")), ve))
    return [(n, [x for x in can if x in co], [x for x in can if x not in co]) for n, can, co in nhom if can]


def bang():
    """[(gói, đã chuyển sang chuẩn mới, [(lệnh, nghĩa, có đối tượng, so sánh)])]"""
    chuan, khoa_chung, ra = doc(HERE / "doi-tuong.toml"), doc(LIB / "keys.toml")["keys"], []
    for tep in sorted(LIB.glob("*/package.toml")):
        goi = doc(tep)
        if goi.get("prefix") not in chuan:
            continue
        that = goi["objects"]
        cac = [(f"{goi['prefix']}…{n}", c.get("nghia", ""), n in that, so_sanh(c, that.get(n), khoa_chung))
               for n, c in chuan[goi["prefix"]].items()]
        ra.append((goi["name"], any("forms" in o for o in that.values()), cac))
    return sorted(ra, key=lambda x: (not x[1], x[0]))


def markdown(du_lieu):
    o = lambda ds: ", ".join(f"`{x}`" for x in ds) or "không"
    ra = ["# Tiến độ theo chuẩn lệnh mới", "",
          "Sinh bằng `tien_do.py` từ [`doi-tuong.toml`](doi-tuong.toml) (chuẩn) và `package.toml` (gói thật). Đừng sửa tay.",
          "Chỉ gồm gói đã bắt đầu làm; gói khác xem trang Danh mục lệnh trên web.", "",
          "## Từng gói đang ở bước nào", "", "| Gói | Tình trạng |", "| :--- | :--- |", *(f"| {g} | {b} |" for g, b in BUOC), ""]
    for goi, lam, cac in du_lieu:
        for lenh, _, _, nhom in cac if lam else []:
            ra += [f"## `{lenh}`", "", "| Nhóm | Đã có | Chưa có |", "| :--- | :--- | :--- |"]
            ra += [f"| {n} ({len(co)}/{len(co) + len(thieu)}) | {o(co)} | {o(thieu)} |" for n, co, thieu in nhom] + [""]
    return "\n".join(ra)


def trang(du_lieu):
    o = lambda ds: ", ".join(f"<code>{html.escape(x)}</code>" for x in ds) or "không"
    dem = lambda nhom: (sum(len(c) for _, c, _ in nhom), sum(len(c) + len(t) for _, c, t in nhom))
    ra = ["<!-- title: Danh mục lệnh -->", "<!-- area: tinh-toan -->",
          "<!-- Sinh bằng docs/design/design-001/tien_do.py. Đừng sửa tay. -->",
          '<p class="lead">Đối chiếu bản chuẩn lệnh với những gì các gói khai báo trong mã. Cột cuối là phần chưa có.</p>',
          "<p>Mỗi mục là một kiểu nhập, một trường kết quả, một giá trị chọn hoặc một khóa vẽ. Gói chưa chuyển sang chuẩn mới vẫn dùng khóa cũ, nên số ở đó chỉ đếm những tên trùng với chuẩn.</p>",
          "<h2>Từng gói đang ở bước nào</h2>", "<table>", "<tr><th>Gói</th><th>Tình trạng</th></tr>",
          *(f"<tr><td>{html.escape(g)}</td><td>{html.escape(b)}</td></tr>" for g, b in BUOC), "</table>",
          "<table>", "<tr><th>Gói</th><th>Trạng thái</th><th>Đã có / cần có</th></tr>"]
    for goi, lam, cac in du_lieu:
        co, can = map(sum, zip(*(dem(n) for *_, n in cac)))
        ra.append(f"<tr><td><code>{goi}</code></td><td>{'đang theo chuẩn mới' if lam else 'chưa chuyển'}</td><td>{co} / {can}</td></tr>")
    ra.append("</table>")
    for goi, _, cac in du_lieu:
        ra.append(f"<h2>{goi}</h2>")
        for lenh, nghia, that, nhom in cac:
            co, can = dem(nhom)
            ra += ["<details>", f"<summary><code>{lenh}</code>: {co} / {can}{'' if that else ', chưa có đối tượng này'}</summary>", f"<p>{html.escape(nghia)}</p>",
                   "<table>", "<tr><th>Nhóm</th><th>Đã có</th><th>Chưa có</th></tr>"]
            ra += [f"<tr><td>{html.escape(n)}</td><td>{o(c)}</td><td>{o(t)}</td></tr>" for n, c, t in nhom] + ["</table>", "</details>"]
    return "\n".join(ra) + "\n"


def main():
    du_lieu = bang()
    (HERE / "tien-do.md").write_text(markdown(du_lieu), encoding="utf-8", newline="\n")
    PAGE.write_text(trang(du_lieu), encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
