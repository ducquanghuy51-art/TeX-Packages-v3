"""Lập bốn phụ lục của review-019 từ nguồn hiện tại của kho: python3 docs/reviews/review-019/lap_bang.py

A: lệnh của gói cũ so với gói mới (phán quyết ở lenh-cu.tsv, sửa tay).
B: mọi lệnh, khóa, giá trị, trường của gói tính toán, và chỗ web đã minh họa.
C: lệnh chung Book* và lệnh riêng của từng kiểu sách.
D: tùy chọn của lệnh cũ (tuy-chon-cu.tsv, rút từ mã cũ) và tên nào còn trong gói mới.
"""
import collections
import csv
import json
import re
import sys
import tomllib
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(ROOT / "TeX-Guide App/tools"))
import sources as S  # noqa: E402

KEYS = tomllib.loads((ROOT / "TeX-Compute Library/keys.toml").read_text(encoding="utf-8"))
MARK = {"du": "đủ", "phan": "một phần", "mat": "**mất**", "chung": "lệnh chung", "bo": "bỏ có chủ ý"}
COMMON = {"Define": "id, locale, on-error, preset", "Solve": "id, limit, locale, on-error, preset", "Draw": "id, theme, style, locale, on-error, preset"}
PREFIX = {"Setup": "decimals, number, locale, on-error", "Get": "from, into, on-error, locale", "Print": "from, decimals, locale, preset, on-error",
          "Clear": "id, all, on-error, locale", "Show": "id, command, on-error, locale", "Export": "id, on-error, locale", "Val": "{id.trường}", "Scope": "như Setup"}


def cell(text):
    return str(text).replace("|", "\\|").replace("\n", " ")


def table(head, rows):
    return ["| " + " | ".join(head) + " |", "|" + " :--- |" * len(head), *("| " + " | ".join(cell(c) for c in r) + " |" for r in rows), ""]


def yes(flag):
    return "có" if flag else "**chưa**"


def old_commands():
    rows = list(csv.DictReader((HERE / "lenh-cu.tsv").open(encoding="utf-8"), delimiter="\t", quoting=csv.QUOTE_NONE))
    count = collections.defaultdict(collections.Counter)
    for r in rows:
        count[r["goi"]][r["ket_luan"]] += 1
    order, out = list(MARK), ["# Phụ lục A. Lệnh cũ, từng lệnh một", "",
                              "Cột *Bạn quyết* để trống cho chủ dự án: ghi `làm lại`, `để sau` hoặc `bỏ`.", ""]
    out += table(["Gói", "Tổng", *(MARK[m].strip("*") for m in order)], [[g, sum(c.values()), *(c[m] for m in order)] for g, c in count.items()]
                 + [["Cộng", len(rows), *(sum(c[m] for c in count.values()) for m in order)]])
    for package in count:
        out += [f"## `{package}`", ""] + table(["Lệnh cũ", "Hiện nay", "Ghi chú", "Bạn quyết"], [
            [f"`\\{r['lenh']}`", MARK[r["ket_luan"]], r["ghi_chu"], ""] for r in sorted(rows, key=lambda r: (order.index(r["ket_luan"]) != 2, r["lenh"])) if r["goi"] == package])
    return out


def compute():
    out, total = ["# Phụ lục B. Gói tính toán hiện nay: mọi lệnh, khóa, giá trị, trường", "",
                  "*Minh họa*: web có ví dụ hoặc hình dùng tới nó. Trường tính là có khi ví dụ in nó ra bằng `Print` hoặc `Val`.", ""], collections.Counter()
    summary, body = [], []
    for package, (_, data) in S.packages().items():
        info, prefix, n = S.compute_package(package), data["prefix"], collections.Counter()
        every = "\n".join(x["code"] for o in info["objects"] for x in o["examples"])
        body += [f"## `{package}`", "", "Lệnh dùng chung của gói:", ""]
        rows = []
        for name, keys in PREFIX.items():
            used = bool(re.search(rf"\\(?:begin\{{)?{prefix}{name}\b", every))
            n["lệnh"] += 1
            n["lệnh+"] += used
            rows.append([f"`\\{prefix}{name}`" if name != "Scope" else f"`\\begin{{{prefix}Scope}}`", keys, yes(used)])
        body += table(["Lệnh", "Khóa", "Minh họa"], rows)
        for o in info["objects"]:
            codes = [x["code"] for x in o["examples"] + o["scenes"]]
            given = collections.defaultdict(set)
            for code in codes:
                for verb in ("Solve", "Draw"):
                    for part in re.split(rf"(?=\\{prefix}{verb}{o['name']}\{{)", code)[1:]:
                        for k, v in S.options(part, f"{prefix}{verb}{o['name']}").items():
                            given[k].add(v.strip("{}"))
            body += [f"### `{o['name']}`: {o['meaning']}", "", f"{len(o['examples'])} ví dụ có số liệu, {len(o['scenes'])} hình thêm.", ""]
            rows = []
            for verb in ("Define", "Solve", "Draw"):
                if verb == "Draw" and not o["draw"]:
                    continue
                used = any(f"\\{prefix}{verb}{o['name']}{{" in c for c in codes)
                n["lệnh"] += 1
                n["lệnh+"] += used
                rows.append([f"`\\{prefix}{verb}{o['name']}`", COMMON[verb], yes(used)])
            body += table(["Lệnh", "Khóa chung", "Minh họa"], rows)
            rows = []
            for k in o["keys"]:
                n["khóa"] += 1
                n["khóa+"] += k["key"] in given
                values = []
                for v in k["values"] or []:
                    n["giá trị"] += 1
                    n["giá trị+"] += v in given[k["key"]]
                    values.append(f"`{v}`" + ("" if v in given[k["key"]] else " (chưa)"))
                rows.append([f"`{k['key']}`" + (" bắt buộc" if k["need"] else ""), k["command"], k["about"], ", ".join(values) or k["type"], yes(k["key"] in given)])
            body += table(["Khóa", "Của lệnh", "Nghĩa", "Kiểu hoặc giá trị", "Minh họa"], rows)
            rows = []
            for f in o["fields"]:
                used = any(re.search(rf"[={{][\w-]+\.{re.escape(f['name'])}(?![\w-])", x["code"]) for x in o["examples"])
                n["trường"] += 1
                n["trường+"] += used
                rows.append([f"`{f['name']}`", f["about"], yes(used)])
            body += table(["Trường kết quả", "Nghĩa", "Minh họa"], rows)
        summary.append([package, *(f"{n[k + '+']} / {n[k]}" for k in ("lệnh", "khóa", "giá trị", "trường"))])
        total += n
    summary.append(["Cộng", *(f"{total[k + '+']} / {total[k]}" for k in ("lệnh", "khóa", "giá trị", "trường"))])
    return out + table(["Gói", "Lệnh", "Khóa", "Giá trị lựa chọn", "Trường"], summary) + body


def book():
    rows, n = [], collections.Counter()
    for r in S.book_commands():
        used = collections.defaultdict(set)
        for key, value in re.findall(r"[\[,]\s*([\w-]+)\s*=\s*\{?([^,\]}]*)", r["code"]):
            used[key].add(value.strip())
        n["lệnh"] += 1
        for k in r["keys"]:
            values = k["values"] or []
            n["khóa"] += 1
            n["khóa+"] += k["key"] in used
            n["giá trị"] += len(values)
            n["giá trị+"] += len(used.get(k["key"], set()) & set(values))
            rows.append([f"`{r['command']}`", f"`{k['key']}`", ", ".join(f"`{v}`" + ("" if v in used.get(k["key"], set()) else " (chưa)") for v in values), yes(k["key"] in used)])
        if not r["keys"]:
            rows.append([f"`{r['command']}`", "không có khóa", "", "có"])
    out = ["# Phụ lục C. Kiểu sách: lệnh chung và lệnh riêng", "", "## Lệnh chung `Book*`", "",
           f"{n['lệnh']} lệnh, mỗi lệnh một mẫu. Khóa có trong mẫu: {n['khóa+']} / {n['khóa']}. Giá trị có trong mẫu: {n['giá trị+']} / {n['giá trị']}.", ""]
    return out + table(["Lệnh", "Khóa", "Giá trị", "Minh họa"], rows)


def own():
    summary, body, total = [], [], collections.Counter()
    for style, (root, _) in S.styles().items():
        api = json.loads((root / "docs/api-map.json").read_text(encoding="utf-8"))
        names, show = set(api["commands"]) | set(api["environments"]), (root / "examples/showcase.tex").read_text(encoding="utf-8")
        rows, seen = [], set()
        for line in (root / "docs/api-reference.md").read_text(encoding="utf-8").splitlines():
            if not line.startswith("| `") and not line.startswith("| \\"):
                continue
            cells = [c.strip() for c in re.split(r"(?<!\\)\|", line)[1:-1]]
            found = [a or b for a, b in re.findall(r"\\(?:begin\{(\w+)\}|([A-Za-z]+))", cells[0])]
            for name in found:
                if name in names and name not in seen:
                    seen.add(name)
                    rows.append([f"`{name}`" if name in api["environments"] else f"`\\{name}`", cells[0], cells[-1],
                                 yes(re.search(rf"\\{name}(?![A-Za-z])|\{{{name}\}}", show))])
        extra = sorted(n for n in names - seen if f"\\{n}" not in "".join(r[1] for r in rows))
        summary.append([style, len(rows), sum(r[3] == "có" for r in rows), len(extra)])
        total += collections.Counter(rows=len(rows), show=summary[-1][2], extra=len(extra))
        body += [f"### `{style}`", ""] + table(["Lệnh", "Cách viết", "Ý nghĩa", "Có trong showcase PDF"], rows)
        body += ["Tên có trong `api-map.json` nhưng không có dòng riêng trong tài liệu (phần lớn là lệnh LaTeX được định nghĩa lại): " + (", ".join(f"`{x}`" for x in extra) or "không") + ".", ""]
    summary.append(["Cộng", total["rows"], total["show"], total["extra"]])
    return ["## Lệnh riêng của từng kiểu", "", "Web chỉ có bảng chữ cho phần này, chưa có hình của lệnh nào.", ""] + table(["Kiểu", "Lệnh riêng có tài liệu", "Có trong showcase PDF", "Tên ngoài tài liệu"], summary) + body


def old_options():
    rows = list(csv.DictReader((HERE / "tuy-chon-cu.tsv").open(encoding="utf-8"), delimiter="\t"))
    kinds = ("tính", "vẽ", "trình bày", "tiện ích")
    summary, body = [], []
    for package, (_, data) in S.packages().items():
        mine = [r for r in rows if r["goi"] == package]
        if not mine:
            continue
        objects = data["objects"].values()
        calc = {k.rstrip("!?") for o in objects for k in o["input"] + o["solve"]["keys"]}
        draw = {k.rstrip("!?") for o in objects for k in o.get("draw", {}).get("keys", [])}
        if any("draw" in o for o in objects):
            draw |= {"theme", "style"}
        old = {kind: set().union(*(r["tuy_chon"].split(",") for r in mine if r["loai"] == kind)) for kind in kinds}
        summary.append([package, len(old["tính"]), len(calc), len(old["vẽ"]), len(draw)])
        body += [f"## `{package}`", ""] + table(["Nhóm trong mã cũ", "Loại", "Tên còn trong gói mới", "Tên không còn", "Bạn quyết"], [
            [f"`{r['nhom']}`", r["loai"], *(", ".join(f"`{k}`" for k in r["tuy_chon"].split(",") if (k in calc | draw) == here) for here in (True, False)), ""]
            for r in sorted(mine, key=lambda r: (kinds.index(r["loai"]), r["nhom"]))])
    return ["# Phụ lục D. Tùy chọn của lệnh cũ", "",
            "Rút bằng máy từ mã cũ, chỉ so **tên**: tên còn thì chưa chắc còn đủ chức năng, tên không còn thì có khi chỉ đổi tên. "
            "Dùng để tra và quyết, không phải phán quyết. Tùy chọn quản lý (`id`, `into`…) và bí danh đã bỏ ra. "
            "Giá trị của tùy chọn (như 61 giá trị `type` của `\\GeoSolve`) chưa liệt kê.", "",
            *table(["Gói", "Tính, cũ", "Tính, nay", "Vẽ, cũ", "Vẽ, nay"], summary), *body]


for name, lines in (("phu-luc-a_lenh-cu.md", old_commands()), ("phu-luc-b_goi-tinh-toan.md", compute()), ("phu-luc-c_kieu-sach.md", book() + own()),
                    ("phu-luc-d_tuy-chon-cu.md", old_options())):
    (HERE / name).write_text("\n".join(lines).rstrip() + "\n", encoding="utf-8")
