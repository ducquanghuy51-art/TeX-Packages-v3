"""Bảng đã có / chưa có của các đối tượng đang làm theo chuẩn mới: so doi-tuong.toml với package.toml.

    python docs/design/design-001/tien_do.py     # ghi lại tien-do.md
"""
import tomllib
from pathlib import Path

HERE = Path(__file__).resolve().parent
GOI = {"Geo": ("GeoCompute", ["Point", "Line", "Circle", "Triangle", "Arc", "Polygon", "Conic", "Transform", "Plane", "Sphere", "Solid", "Measure", "Relation", "Theorem", "Locus", "Mark"])}


def ten(ds):
    return ds.split() if isinstance(ds, str) else list(ds)


def o(ds):
    return ", ".join(f"`{x}`" for x in ds) or "không"


def main():
    chuan = tomllib.loads((HERE / "doi-tuong.toml").read_text(encoding="utf-8"))
    ra = ["# Tiến độ theo chuẩn lệnh mới", "",
          "Sinh bằng `tien_do.py` từ [`doi-tuong.toml`](doi-tuong.toml) (chuẩn) và `package.toml` (gói thật). Đừng sửa tay.",
          "Chỉ gồm đối tượng đã bắt đầu làm; đối tượng khác chưa đổi gì.", ""]
    for tien_to, (goi, cac) in GOI.items():
        that = tomllib.loads((HERE.parents[2] / "TeX-Compute Library" / goi / "package.toml").read_text(encoding="utf-8"))["objects"]
        for doi_tuong in cac:
            c, t = chuan[tien_to][doi_tuong], that[doi_tuong]
            nhom = {"Kiểu nhập": (list(c.get("kieu", {})), t.get("forms", {})), "Trường kết quả": (ten(c.get("ket_qua", "")), t.get("solve", {}).get("fields", {}))}
            for khoa, gia_tri in c.get("chon", {}).items():
                co = t.get("choices", {}).get(khoa) or (["line", "segment", "ray", "vector"] if khoa == "extent" and khoa in t.get("draw", {}).get("keys", []) else [])
                nhom[f"Giá trị của `{khoa}`"] = (ten(gia_tri), co)
            nhom["Khóa vẽ"] = (ten(c.get("ve", "").replace(",", " ")), t.get("draw", {}).get("keys", []))
            ra += [f"## `{tien_to}…{doi_tuong}`", "", "| Nhóm | Đã có | Chưa có |", "| :--- | :--- | :--- |"]
            for nhan, (can, co) in nhom.items():
                xong = [x for x in can if x in co]
                if can:
                    ra.append(f"| {nhan} ({len(xong)}/{len(can)}) | {o(xong)} | {o([x for x in can if x not in co])} |")
            ra.append("")
    (HERE / "tien-do.md").write_text("\n".join(ra), encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
