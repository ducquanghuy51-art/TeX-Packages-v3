"""Ghép từng lệnh, khóa, giá trị, trường của gói cũ và gói hiện nay với chuẩn mới; sinh goi/<gói>.md. Gọi từ kiem.py.

Nguồn: cu/<gói>.json (trích máy từ mã gói cũ), goi/<gói>.map và goi/chung.map (viết tay), package.toml (gói hiện nay).
"""
import collections
import json
import re
import tomllib
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
THU_MUC = dict(fastgeo="Geo", fastfunc="Calc", fastgraph="Graph", fastlinalg="LP", fastprob="Prob",
               fastseq="Seq", fastset="Set", faststat="Stat", fasttrig="Trig")
LOI = {"id", "from", "into", "decimals", "form", "theme", "style", "file", "format", "on-error", "locale", "command", "role", "name", "holds", "type", "for", "mode", "error", "warning", "silent", "vi", "en"}
NHAN = {"du": "đủ", "phan": "một phần", "mat": "mất", "chung": "lệnh chung", "bo": "đã bỏ"}


class Dong(str):
    """Nội dung một dòng, nhớ số dòng trong tệp."""


def doc_map(path):
    """@lenh, @khoa <họ>, @gia-tri <tên>, @truong, @nay: mỗi dòng `cũ cũ => mới`; dấu ; bắt đầu dòng chú thích."""
    m, muc = collections.defaultdict(dict), None
    if path.exists():
        for so, dong in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
            dong = dong.strip()
            if not dong or dong.startswith(";"):
                continue
            if dong.startswith("@"):
                muc = [x.strip() for x in dong[1:].partition(" ")[::2]]
                muc = [(muc[0], x.strip()) for x in (muc[1].split(",") if muc[1] else [""])]
                continue
            trai, _, phai = dong.partition("=>")
            for x in trai.split():
                for mm in muc:
                    if x in m[mm]:
                        raise SystemExit(f"{path.name}:{so}: `{x}` lặp trong {mm}")
                    m[mm][x] = Dong(phai.strip())
                    m[mm][x].so = so
    return m


def dong(o):
    return "| " + " | ".join(str(x).replace("|", "\\|").replace("\n", " ") for x in o) + " |"


def bang(dau, hang):
    return [dong(dau), "|" + " :--- |" * len(dau), *map(dong, hang), ""]


def ma(x):
    """Bọc lệnh trong dấu mã, không đụng phần đã bọc."""
    return "".join(p if i % 2 else re.sub(r"(\\begin\{\w+\}(?:\[[^\]]*\])?|\\\w+(?:\{[^}]*\})?)", r"`\1`", p)
                   for i, p in enumerate(re.split(r"(`[^`]*`)", x)))


def chay(DT, KHOA, VE, cu_tsv, moi, loi, kiem_lenh):
    (HERE / "goi").mkdir(exist_ok=True)
    chung = doc_map(HERE / "goi/chung.map")
    ten_biet = set(KHOA) | set(VE) | LOI
    for d in DT.values():
        ten_biet |= set(d["ket_qua"]) | set(d["kieu"]) | {v for x in d["chon"].values() for v in x}
    tong, bo_di = [], []

    def kiem(noi, van, them=()):
        kiem_lenh(noi, van)
        van = re.sub(r"giá trị( `[\w-]+`,?)+", "", van)  # các giá trị của khóa `show`
        for t in van.split("`")[1::2]:
            if "\\" in t:
                continue
            for x in re.split(r"[=, ]+", t.strip("{}")):
                if re.fullmatch(r"[a-z][\w-]*", x) and x not in ten_biet and x not in them:
                    loi.append(f"{noi}: `{x}` không có trong chuẩn mới")

    for goi, p in THU_MUC.items():
        nguon = json.loads((HERE / f"cu/{goi}.json").read_text(encoding="utf-8"))
        m = doc_map(HERE / f"goi/{goi}.map")
        dung, bo_goi = set(), []

        def tra(loai, muc, x):
            for bo, ten in ((m, (loai, muc)), (m, (loai, "*")), (chung, (loai, muc)), (chung, (loai, "*"))):
                if x in bo.get(ten, {}):
                    v = bo[ten][x]
                    if bo is chung:
                        v = Dong(v.replace("<P>", p))
                    if bo is m:
                        dung.add((v.so, x))
                    kiem(f"{goi} {loai} {muc} {x}", v)
                    return v
            loi.append(f"{goi}: chưa có dòng cho {loai} {muc} `{x}`")
            return "?"

        for h, ks in nguon["ho"].items():  # `backend / lua` là giá trị của khóa `backend`, đã có ở bảng giá trị
            nguon["ho"][h] = sorted({re.split(" ?/ ?", k)[0] for k in ks})

        ket_luan = {r["lenh"]: r for r in cu_tsv if r["goi"] == goi}
        nhom, dem = collections.defaultdict(list), collections.Counter()
        dung_ho = collections.defaultdict(list)
        for l in nguon["lenh"]:
            ten, r = l["lenh"], ket_luan[l["lenh"]]
            if ten in moi:
                viet = moi[ten]
            elif ten in m["lenh", ""]:
                viet = m["lenh", ""][ten]
                kiem(f"{goi} {ten}", viet)
            else:
                duoi = re.sub(r"^(Geo|Calc|Graph|LP|Prob|Seq|Fin|Set|Logic|Stat|Trig)", "", ten)
                viet = chung["lenh", ""].get(duoi, "?").replace("<P>", p)
                if viet == "?":
                    loi.append(f"{goi}: chưa có dòng cho lệnh {ten}")
            if ten in m["lenh", ""] and ten in moi:
                loi.append(f"{goi}: {ten} có ở cả hai chỗ")
            bo_goi.append(("lệnh", ten, viet))
            ti = viet.startswith(("tiện ích", "không giữ"))
            dem["không khôi phục" if ti else "đã thay" if viet.startswith("đã thay") else "có cách viết mới"] += 1
            goi_cu = l["vi_du"] or f"\\{ten}" + l["chu_ky"].replace("O{}", "[…]").replace("{}", "")
            nay = NHAN[r["ket_luan"]] + (f": {r['ghi_chu']}" if r["ghi_chu"] and r["ket_luan"] in ("phan", "du") else "")
            viec = m["viec", ""].get(ten) or l["viec"]
            viec = re.sub(r"^[a-z][^—]*,[^—]* — ", "", viec)  # bỏ danh sách khóa đứng trước câu mô tả
            if not viec:
                loi.append(f"{goi}: thiếu công dụng của {ten}")
            nhom[l["nhom"] or "Nhóm khác"].append([f"`\\{ten}`<br>`` {goi_cu} ``" if goi_cu != f"\\{ten}" else f"`\\{ten}`", viec, nay, ma(viet), ""])
            for h in l["ho"]:
                dung_ho[h].append(ten)

        so_khoa = 0
        khoa = []
        for h, ks in nguon["ho"].items():
            if not ks:
                continue
            theo = {}
            for k in ks:
                so_khoa += 1
                theo.setdefault(tra("khoa", h, k), []).append(k)
                bo_goi.append(("khóa", k, tra("khoa", h, k)))
            ai = dung_ho.get(h) or [m["ho", ""].get(h, "khai trong mã, không lệnh nào gọi trực tiếp")]
            ai = ", ".join(f"`\\{x}`" if re.fullmatch(r"\w+", x) else x for x in ai)
            khoa += [f"### Họ khóa `{h}`", "", f"Dùng ở: {ai}.", ""] + bang(["Khóa cũ", "Chuẩn mới", "Bạn quyết"], [[", ".join(f"`{k}`" for k in v), ma(t), ""] for t, v in theo.items()])
        gia, so_gia = [], 0
        for ten, vs in nguon.get("gia_tri", {}).items():
            theo = {}
            for v in vs:
                so_gia += 1
                theo.setdefault(tra("gia-tri", ten, v), []).append(v)
                bo_goi.append(("giá trị", v, tra("gia-tri", ten, v)))
            gia += [f"### {ma(ten)}", ""] + bang(["Giá trị cũ", "Chuẩn mới", "Bạn quyết"], [[", ".join(f"`{x}`" for x in v), ma(t), ""] for t, v in theo.items()])
        theo = {}
        for t in nguon.get("truong", []):
            theo.setdefault(tra("truong", "", t), []).append(t)
            bo_goi.append(("trường", t, tra("truong", "", t)))
        truong = bang(["Trường cũ", "Chuẩn mới", "Bạn quyết"], [[", ".join(f"`{x}`" for x in v), ma(t), ""] for t, v in theo.items()])

        # Gói hiện nay: mọi đối tượng, khóa, trường.
        pt = [tomllib.loads(f.read_text(encoding="utf-8")) for f in (ROOT / "TeX-Compute Library").glob("*Compute/package.toml")]
        pt = next(x for x in pt if x["name"] == goi)
        nay, so_nay = [], [0, 0, 0]
        for ten, s in pt["objects"].items():
            d = DT.get((p, ten), dict(nhap=set(), ve=set(), ket_qua=[], chon={}))
            dt = ["Define", "Solve"] + (["Draw"] if "draw" in s else [])
            so_nay[0] += len(dt)
            hang = []
            for loai, ks in (("nhập", [k.rstrip("!") for k in s["input"]] + s["solve"]["keys"]), ("vẽ", s.get("draw", {}).get("keys", [])), ("trường", list(s["solve"]["fields"]))):
                for k in ks:
                    so_nay[2 if loai == "trường" else 1] += 1
                    co = d["ket_qua"] if loai == "trường" else d["nhap"] if loai == "nhập" else set(d["ve"]) | set(VE)
                    goc = f"{ten}.{k}" if loai != "vẽ" else f"{ten}.vẽ.{k}"
                    if goc in m["nay", ""]:
                        v = m["nay", ""][goc]
                        dung.add((v.so, goc))
                        kiem(f"{goi} nay {goc}", v)
                    elif k in co:
                        v = "giữ"
                    else:
                        v = "?"
                        loi.append(f"{goi}: chưa có dòng `@nay` cho {goc}")
                    hang.append((loai, k, v))
            gom = {}
            for loai, k, v in hang:
                gom.setdefault((loai, v), []).append(k)
            nay += [f"### `{ten}`: " + ", ".join(f"`\\{p}{x}{ten}`" for x in dt), ""] + ([ma(m["nay", ""][ten]), ""] if ten in m["nay", ""] else [])
            nay += bang(["Loại", "Hiện nay", "Chuẩn mới"], [[l, ", ".join(f"`{k}`" for k in ks), ma(v)] for (l, v), ks in gom.items()])
            if ten in m["nay", ""]:
                dung.add((m["nay", ""][ten].so, ten))
                kiem(f"{goi} nay {ten}", m["nay", ""][ten])
            elif (p, ten) not in DT:
                loi.append(f"{goi}: đối tượng {ten} không còn trong chuẩn mới, chưa nói chuyển đi đâu")

        for (loai, muc), v in m.items():
            for x in v:
                if loai in ("khoa", "gia-tri", "truong", "nay") and (v[x].so, x) not in dung:
                    loi.append(f"{goi}.map: dòng thừa {loai} {muc} `{x}`")
                if loai in ("lenh", "viec") and x not in ket_luan:
                    loi.append(f"{goi}.map: không có lệnh {x}")

        dm = []
        for (q, ten), d in DT.items():
            if q == p:
                co = ten in pt["objects"]
                dm.append([f"`\\{p}Define{ten}`, `\\{p}Solve{ten}`" + (f", `\\{p}Draw{ten}`" if d.get("co_ve", True) else ""), d["nghia"], len(d["kieu"]), len(d["nhap"]), len(d["ket_qua"]), "có, sẽ mở rộng" if co else "**mới**"])
        n_lenh = len(nguon["lenh"])
        tong.append([f"[`{goi}`]({goi}.md)", n_lenh, dem["có cách viết mới"], dem["đã thay"], dem["không khôi phục"], so_khoa, so_gia, len(nguon.get("truong", [])), f"{len(pt['objects'])} → {len(dm)}"])
        o = [f"# `{goi}`: gói cũ, gói hiện nay, chuẩn mới", "",
             "Sinh bằng `python3 docs/design/design-001/kiem.py`; sửa ở `cach-viet-moi.txt` và `goi/*.map`, không sửa tay tệp này. "
             "Ghi `bỏ` hoặc ý kiến vào cột *Bạn quyết*; để trống là đồng ý.", ""]
        o += bang(["Phần", "Số lượng"], [["1. Lệnh cũ", f"{n_lenh}: {dem['có cách viết mới']} có cách viết mới, {dem['đã thay']} đã có cách khác thay, {dem['không khôi phục']} đề nghị không khôi phục"],
                                        ["2. Khóa cũ, đếm theo từng họ", so_khoa], ["3. Giá trị lựa chọn cũ", so_gia], ["4. Trường kết quả cũ", len(nguon.get("truong", []))],
                                        ["5. Gói hiện nay", f"{len(pt['objects'])} đối tượng, {so_nay[0]} lệnh, {so_nay[1]} khóa, {so_nay[2]} trường"],
                                        ["6. Chuẩn mới", f"{len(dm)} đối tượng"]])
        o += ["## 1. Từng lệnh cũ", "", "Dòng thứ hai trong ô đầu là một lời gọi thật ở tài liệu hoặc bài test cũ; không có thì là chữ ký.", ""]
        gom = collections.defaultdict(list)
        for loai, x, v in bo_goi:
            if v.startswith(("tiện ích", "không giữ")):
                ten = f"`\\{x}`" if loai == "lệnh" else f"`{x}`"
                if ten not in gom[loai, v.partition(": ")[2] or v]:
                    gom[loai, v.partition(": ")[2] or v].append(ten)
        bo_di.extend([f"### `{goi}`", ""] + bang(["Loại", "Đề nghị bỏ", "Lý do hoặc cách khác", "Bạn quyết"], [[l, ", ".join(x), ma(v), ""] for (l, v), x in gom.items()]))
        khoa_nhom = lambda x: (int(re.match(r"\d+", x)[0]) if re.match(r"\d+", x) else 999, x)
        for n in sorted(nhom, key=khoa_nhom):
            o += [f"### {n}", ""] + bang(["Lệnh cũ", "Công dụng", "Gói hiện nay", "Chuẩn mới", "Bạn quyết"], nhom[n])
        o += ["## 2. Từng khóa cũ", "", "Một họ khóa là một bảng khóa trong mã gói cũ; nhiều lệnh có thể dùng chung một họ. Khóa có gạch dưới và gạch ngang là một.", ""] + khoa
        if gia:
            o += ["## 3. Giá trị lựa chọn cũ", ""] + gia
        if theo:
            o += ["## 4. Trường kết quả cũ", "", "Các trường được đọc trong bài test và tài liệu của gói cũ. `N` là một số bất kỳ.", ""] + truong
        o += ["## 5. Gói hiện nay", ""] + nay
        o += ["## 6. Lệnh của chuẩn mới", "", f"Kiểu nhập, khóa, trường của từng đối tượng: [phụ lục B](../phu-luc-b_doi-tuong.md#{goi}). Ngoài ra mọi gói có `\\{p}Setup`, `{p}Scope`, `\\{p}Val`, `\\{p}Get`, `\\{p}Print`, `\\{p}Clear`, `\\{p}Show`, `\\{p}Export`.", ""]
        o += bang(["Lệnh", "Nghĩa", "Kiểu nhập", "Khóa", "Trường", "Gói hiện nay"], dm)
        (HERE / f"goi/{goi}.md").write_text("\n".join(o).rstrip() + "\n", encoding="utf-8")
    cong = ["**Cộng**"] + [sum(h[i] for h in tong) for i in range(1, 8)] + [f"{sum(int(h[8].split()[0]) for h in tong)} → {sum(int(h[8].split()[2]) for h in tong)}"]
    (HERE / "goi/README.md").write_text("\n".join(
        ["# Từng gói: gói cũ và chuẩn mới", "", "Mỗi tệp liệt kê mọi lệnh, khóa, giá trị, trường của gói cũ và của gói hiện nay, kèm chỗ của nó trong chuẩn mới. Sinh bằng `kiem.py`.", ""]
        + bang(["Gói", "Lệnh cũ", "Có cách viết mới", "Đã có cách khác thay", "Đề nghị không khôi phục", "Khóa cũ", "Giá trị cũ", "Trường cũ", "Đối tượng: nay → mới"], tong + [cong])
        + ["## Mọi thứ đề nghị bỏ", "", "Gom từ chín tệp trên. Đây là phần cần bạn đọc kỹ nhất: ghi `giữ` vào cột *Bạn quyết* ở dòng nào thì dòng đó được khôi phục.", ""] + bo_di).rstrip() + "\n", encoding="utf-8")
