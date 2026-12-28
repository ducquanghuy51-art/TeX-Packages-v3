"""Kiểm sổ đối tượng và bảng chuyển đổi, rồi sinh hai phụ lục: python3 docs/design/design-001/kiem.py"""
import collections
import csv
import itertools
import re
import sys
import tomllib
from pathlib import Path

import ghep

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
GOI = {"Geo": "fastgeo", "Calc": "fastfunc", "Graph": "fastgraph", "LP": "fastlinalg", "Prob": "fastprob",
       "Seq": "fastseq", "Set": "fastset", "Stat": "faststat", "Trig": "fasttrig"}
loi = []


def tsv(path):
    return list(csv.DictReader(path.open(encoding="utf-8"), delimiter="\t", quoting=csv.QUOTE_NONE))


def cat(text):
    return [k.strip() for k in text.split(",") if k.strip()]


KHOA = {r["khoa"]: r for r in tsv(HERE / "khoa.tsv")}
VE = {r["khoa"]: r for r in tsv(HERE / "khoa-ve.tsv")}
VE_CHUNG = {"labels", "show", "highlight", "fill", "show-values", "draw-step"}
KHUNG = {k for k, r in VE.items() if r["cho"] == "khung"}
SO = tomllib.loads((HERE / "doi-tuong.toml").read_text(encoding="utf-8"))

DT = {}
for tien_to, nhom in SO.items():
    for ten, d in nhom.items():
        kieu = {}
        for k, v in d["kieu"].items():
            bat_buoc, _, them = v.partition(";")
            kieu[k] = (set(cat(bat_buoc)), set(cat(them)) | set(cat(d.get("tuy_chon", ""))))
        DT[tien_to, ten] = dict(nghia=d["nghia"], co_ve=d.get("co_ve", True), kieu=kieu, theo=d.get("theo"), chon={k: v.split() for k, v in d.get("chon", {}).items()},
                                ket_qua=d.get("ket_qua", "").split(), ve=set(cat(d.get("ve", ""))))

dung = set()
for (p, ten), d in DT.items():
    noi = f"{p}.{ten}"
    if d["theo"]:
        d["chon"][d["theo"]] = list(d["kieu"])
        d["kieu"] = {k: (a | {d["theo"]}, b) for k, (a, b) in d["kieu"].items()}
    nhap = set().union(*(a | b for a, b in d["kieu"].values()))
    d["nhap"] = nhap
    dung |= nhap
    loi += [f"{noi}: khóa nhập chưa khai `{k}`" for k in nhap - set(KHOA)]
    loi += [f"{noi}: khóa vẽ chưa khai `{k}`" for k in d["ve"] - set(VE)]
    loi += [f"{noi}: `{k}` kiểu choice mà thiếu danh sách giá trị" for k in nhap if k in KHOA and KHOA[k]["kieu"] == "choice" and k not in d["chon"]]
    loi += [f"{noi}: có danh sách cho `{k}` nhưng không dùng khóa này" for k in set(d["chon"]) - nhap - d["ve"]]
    if not d["theo"]:
        for (x, (a, b)), (y, (c, e)) in itertools.combinations(d["kieu"].items(), 2):
            if a <= c | e and c <= a | b:
                loi.append(f"{noi}: không phân biệt được kiểu `{x}` với `{y}`")
loi += [f"khoa.tsv: `{k}` không đối tượng nào dùng" for k in set(KHOA) - dung]
loi += [f"khoa-ve.tsv: `{k}` không đối tượng nào dùng" for k in set(VE) - KHUNG - VE_CHUNG - set().union(*(d["ve"] for d in DT.values()))]

def kiem_lenh(noi, van):
    """Mọi lệnh, khóa, giá trị, trường viết trong `van` phải có trong sổ."""
    for p, dong_tu, ten, than in re.findall(r"\\([A-Z][a-z]+|LP)(Define|Solve|Draw)([A-Z]\w*)\{([^}]*)\}", van):
        d = DT.get((p, ten))
        if not d:
            loi.append(f"{noi}: không có đối tượng {p}.{ten}")
            continue
        cap = [c.partition("=")[::2] for c in cat(than)]
        co = {k for k, _ in cap}
        for k, v in cap:
            hop = d["nhap"] | (d["ve"] | VE_CHUNG if dong_tu == "Draw" else set())
            if k not in hop:
                loi.append(f"{noi}: {p}.{ten} không có khóa `{k}`")
            elif v and v not in d["chon"].get(k, []):
                loi.append(f"{noi}: {p}.{ten} không có giá trị `{k}={v}`")
        if dong_tu != "Draw" or co & d["nhap"] - d["ve"] - VE_CHUNG:
            nhap = co & d["nhap"] - (d["ve"] if dong_tu == "Draw" else set())
            chon = dict(cap).get(d["theo"]) if d["theo"] else None
            hop = [k for k, (a, b) in d["kieu"].items() if (a - d["ve"] <= co if dong_tu == "Draw" else a <= nhap)
                   and nhap <= a | b and (not d["theo"] or k == chon)]
            if len(hop) != 1:
                loi.append(f"{noi}: \\{p}{dong_tu}{ten} khớp {len(hop)} kiểu nhập")
    for than in re.findall(r"\\begin\{TCFigure\}\[([^\]]*)\]", van):
        loi.extend(f"{noi}: TCFigure không có khóa `{k}`" for k in cat(than) if k not in KHUNG)
    for ten, truong in re.findall(r"\b([A-Z]\w+)\.([a-z][\w-]*)", van):
        if not any(t == ten and truong in d["ket_qua"] for (_, t), d in DT.items()):
            loi.append(f"{noi}: không có trường {ten}.{truong}")


moi = {}
for dong in (HERE / "cach-viet-moi.txt").read_text(encoding="utf-8").splitlines():
    if "=>" not in dong or dong.startswith("#"):
        continue
    trai, phai = (x.strip() for x in dong.split("=>", 1))
    for lenh in trai.split():
        if lenh in moi:
            loi.append(f"{lenh}: có hai dòng")
        moi[lenh] = phai
    kiem_lenh(trai, phai)

# Ví dụ trong bản chuẩn: từng lệnh có khóa hợp lệ và khớp đúng một kiểu nhập.
for khoi in re.findall(r"```tex\n(.*?)```", (HERE.parent / "design-001_command-standard.md").read_text(encoding="utf-8"), re.S):
    for m in re.finditer(r"\\([A-Z][a-z]+|LP)(Define|Solve|Draw)([A-Z]\w*)\{((?:[^{}]|\{[^{}]*\})*)\}", khoi):
        d = DT[m[1], m[3]]
        cap = dict(c.partition("=")[::2] for c in cat(re.sub(r"\{[^{}]*\}", "…", m[4])))
        co = set(cap) - {"id"}
        nhap = co & d["nhap"]
        sai = co - d["nhap"] - (d["ve"] | VE_CHUNG if m[2] == "Draw" else set())
        hop = [k for k, (a, b) in d["kieu"].items() if a <= nhap <= a | b and (not d["theo"] or k == cap.get(d["theo"]))]
        if sai or (nhap or m[2] != "Draw") and len(hop) != 1:
            loi.append(f"ví dụ trong bản chuẩn: {m[0]}: khóa sai {sai}, khớp {len(hop)} kiểu")

cu = tsv(ROOT / "docs/reviews/review-019/lenh-cu.tsv")
can = {r["lenh"] for r in cu if r["ket_luan"] not in ("chung", "bo")}
loi += [f"thiếu cách viết mới: {x}" for x in sorted(can - set(moi))] + [f"không phải lệnh cũ cần chuyển: {x}" for x in sorted(set(moi) - can)]


def bang(dau, hang):
    o = lambda x: str(x).replace("|", "\\|")
    return ["| " + " | ".join(dau) + " |", "|" + " :--- |" * len(dau), *("| " + " | ".join(map(o, h)) + " |" for h in hang), ""]


NHAN = {"du": "đủ", "phan": "một phần", "mat": "mất"}
a = ["# Phụ lục A. Lệnh cũ và cách viết mới", "", "Sinh từ `cach-viet-moi.txt` bằng `kiem.py`. Trong ngoặc là các khóa cần viết; `id` và giá trị lược đi cho gọn. "
     "*Hiện nay* lấy từ review-019. Cột *Bạn quyết* để trống: ghi `bỏ` nếu không cần.", ""]
dem = collections.Counter()
for p, goi in GOI.items():
    hang = [r for r in cu if r["goi"] == goi and r["lenh"] in can]
    ti = [r for r in hang if moi.get(r["lenh"], "").startswith(("tiện ích", "đã thay"))]
    dem[goi] = (len(hang) - len(ti), len(ti))
    a += [f"## `{goi}`", ""] + bang(["Lệnh cũ", "Hiện nay", "Cách viết mới", "Bạn quyết"],
                                   [[f"`\\{r['lenh']}`", NHAN[r["ket_luan"]], re.sub(r"(\\begin\{\w+\}(?:\[[^\]]*\])?|\\\w+(?:\{[^}]*\})?)", r"`\1`", moi.get(r["lenh"], "?")), ""] for r in hang if r not in ti])
    if ti:
        a += ["Không khôi phục riêng (tiện ích lập trình, hoặc đã có lệnh chung thay): " + ", ".join(f"`\\{r['lenh']}`" for r in ti) + ".", ""]
tong = [sum(v[i] for v in dem.values()) for i in (0, 1)]
a[4:4] = bang(["Gói", "Lệnh cũ có cách viết mới", "Không khôi phục riêng"], [[f"`{g}`", *v] for g, v in dem.items()] + [["Cộng", *tong]])

b = ["# Phụ lục B. Đối tượng, kiểu nhập, trường, khóa", "", "Sinh từ `doi-tuong.toml`, `khoa.tsv`, `khoa-ve.tsv` bằng `kiem.py`.", "",
     f"{len(DT)} đối tượng, {sum(len(d['kieu']) for d in DT.values())} kiểu nhập, {len(KHOA)} khóa nhập, {len(VE)} khóa vẽ, {sum(len(d['ket_qua']) for d in DT.values())} trường.", ""]
for p, goi in GOI.items():
    b += [f"## `{goi}`", ""]
    for (q, ten), d in DT.items():
        if q != p:
            continue
        b += [f"### `{ten}`", "", d["nghia"] + "." + (f" Khóa `{d['theo']}` chọn kiểu nhập." if d["theo"] else ""), ""]
        b += bang(["Kiểu nhập", "Phải có", "Có thể thêm"], [[k, ", ".join(f"`{x}`" for x in sorted(x for x in m if x != d["theo"])), ", ".join(f"`{x}`" for x in sorted(t))] for k, (m, t) in d["kieu"].items()])
        chon = {k: v for k, v in d["chon"].items() if k != d["theo"]}
        b += [f"- `{k}`: {', '.join(f'`{x}`' for x in v)}" for k, v in chon.items()]
        if d["ve"]:
            b.append("- Khóa vẽ riêng: " + ", ".join(f"`{x}`" for x in sorted(d["ve"])))
        b += (["- Trường: " + ", ".join(f"`{x}`" for x in d["ket_qua"])] if d["ket_qua"] else []) + [""]
b += ["## Khóa nhập", ""] + bang(["Khóa", "Kiểu", "Nghĩa"], [[f"`{k}`", r["kieu"], r["nghia"]] for k, r in KHOA.items()])
b += ["## Khóa vẽ", ""] + bang(["Khóa", "Dùng cho", "Nghĩa"], [[f"`{k}`", r["cho"], r["nghia"]] for k, r in VE.items()])

for ten, dong in (("phu-luc-a_chuyen-doi.md", a), ("phu-luc-b_doi-tuong.md", b)):
    (HERE / ten).write_text("\n".join(dong).rstrip() + "\n", encoding="utf-8")
ghep.chay(DT, KHOA, VE, cu, moi, loi, kiem_lenh)
print("\n".join(loi))
print(f"{len(loi)} lỗi; {b[4]} {tong[0]} lệnh cũ có cách viết mới, {tong[1]} không khôi phục riêng.")
sys.exit(bool(loi))
