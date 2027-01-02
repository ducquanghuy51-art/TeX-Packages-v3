"""Viết docs/design/design-002_draw-themes.md từ dữ liệu của themes.py.

    python tools/theme_page.py                 # viết lại theo mã hiện tại, không cần TeX
    python tools/theme_page.py --take <nhánh>  # chép hình và số đo CI vừa dựng (nhánh ci-report) rồi viết lại
"""
import argparse
import io
import json
import os
import subprocess
import sys
import tarfile
from urllib.parse import quote

import sources
import themes
from sources import ROOT, Problem

PAGE = ROOT / "docs" / "design" / "design-002_draw-themes.md"
STORE = PAGE.parent / "design-002"          # hình và số đo đã chép về


def stored():
    """{theme: {bản: {"measure": số đo}}} đã chép về kho; chưa có thì trống."""
    path, found = STORE / "so-do.json", {}
    for key, measure in (json.loads(path.read_text(encoding="utf-8")) if path.is_file() else {}).items():
        theme, _, variant = key.rpartition("@")
        found.setdefault(theme, {})[variant] = {"measure": measure, "images": {}}
    return found


def table(head, rows, align=""):
    marks = [":---" if (align + "l" * len(head))[i] == "l" else ":---:" for i in range(len(head))]
    return ["| " + " | ".join(head) + " |", "| " + " | ".join(marks) + " |", *("| " + " | ".join(map(str, r)) + " |" for r in rows), ""]


def link(path, text):
    target = os.path.relpath(ROOT / path, PAGE.parent).replace(os.sep, "/")
    return f"[{text}]({quote(target)})"


def title(theme):
    return f"{theme['number']:02d} {theme['short']}" if theme["kind"] == "book" else f"`{theme['id']}`"


def picture(name, label):
    path = STORE / f"{name}.webp"
    return [f"![{label}](design-002/{quote(path.name)})", ""] if path.is_file() else ["*Chưa có hình: đẩy nhánh, chờ CI rồi chạy `theme_page.py --take <nhánh>`.*", ""]


def first_measure(theme, looks):
    mine = looks.get(theme["id"], {})
    return mine.get(theme["variants"][0], {}).get("measure")


def color_table(rows, looks):
    found = []
    for t in rows:
        m = first_measure(t, looks)
        found.append([title(t), *(f"`{m[c]}`" if m else "chưa đo" for c in themes.COLORS)])
    return table(["Theme", "Chính", "Phụ", "Thứ ba", "Tô", "Chữ", "Trục", "Nét phụ", "Lưới", "Nền"], found)


def line_table(rows, looks):
    found = []
    for t in rows:
        m = first_measure(t, looks)
        if m:
            found.append([title(t), m["line.thin"], m["line.normal"], m["line.thick"], m["mark.radius"], f"{float(m['layout.figure']) / 28.4528:.3g} cm", f"{m['size']} pt, {m['font']}", themes.arrow(t)])
    return table(["Theme", "Mảnh", "Thường", "Đậm", "Chấm điểm", "Bề rộng", "Chữ khai ở `font.label`", "Đầu trục"], found, "lcccclll") if found else []


def book_section(theme, looks):
    mine = looks.get(theme["id"], {})
    order = themes.variants(theme, mine) or theme["variants"]
    names = [themes.variant_name(theme, v) for v in order]
    lines = [f"### {title(theme)}", "", f"{theme['about']}", "",
             f"`style={theme['id']}` · đổi màu {themes.SOURCES[theme['source']]} · {theme['depth']} · {link(theme['path'], 'tệp theme')}" if theme["source"] != "static"
             else f"`style={theme['id']}` · {themes.SOURCES['static']} · {theme['depth']} · {link(theme['path'], 'tệp theme')}", "", *picture(theme["id"], f"Hình mẫu của {theme['id']}")]
    if len(names) > 1:
        lines += [f"{len(names)} bản màu, từ trái sang phải: {', '.join(names)}.", "", *picture(f"{theme['id']}--ban-mau", f"Các bản màu của {theme['id']}")]
    return lines


def write(data, looks):
    """Toàn văn tệp .md."""
    rows, t = data["themes"], data["table"]
    books = sorted((x for x in rows if x["kind"] == "book"), key=lambda x: x["number"])
    shared = [x for x in rows if x["kind"] == "shared"]
    used = [x for x in shared if x["group"] not in ("kiem-thu", "khuon")]
    many = {k: [x for x in books if x["source"] == k] for k in themes.SOURCES}
    count = sum(len(looks.get(x["id"], {})) or len(x["variants"]) for x in books)
    figures = "; ".join(f["title"] for f in t["figure"])
    lines = [
        "# Design 002. Theme của hình vẽ", "",
        "> Tệp do máy sinh, đừng sửa tay: chạy `python \"TeX-Guide App/tools/theme_page.py\"`. Lời giới thiệu sửa ở `TeX-Guide App/content/themes.toml`. Hình và số đo do GitHub Actions dựng từ mã thật.",
        "> Bản xem trên web, đổi được hình và lọc theo màu: mục *Theme của hình* trong phần *Tính toán* của TeX Guide.", "",
        "## 1. Nhìn nhanh", "",
        "Gói tính toán chỉ nói *vẽ trục*, *vẽ đường cong*. **Theme** quyết định trục và đường cong màu gì, dày bao nhiêu. Dùng kiểu sách thì `tsbook` tự chọn theme trùng tên; gọi `\\TCTheme{name=...}` thì chọn theme khác.", "",
        *table(["Nhóm", "Số theme", "Ai dùng", "Nằm ở"], [
            ["**Theo sách**", f"{len(books)} theme, {count} bản màu", "`tsbook` tự chọn theo `style=`", "`src/def/tctheme-<style>.code.tex` của từng gói"],
            *([f"**{g['title']}**", ", ".join(f"`{x['id']}`" for x in shared if x["group"] == g["id"]), g["about"], "`" + "`, `".join(sorted({x["path"].rsplit("/", 1)[0] + "/" for x in shared if x["group"] == g["id"]})) + "`"] for g in t["group"])]),
        f"Mỗi tấm hình dưới đây vẽ cùng {len(t['figure'])} hình, theo thứ tự: {figures}. Dải màu trên cùng theo thứ tự: {', '.join(themes.NAMES[c] for c in themes.COLORS)}.", "",
        "## 2. Theme của từng kiểu sách", ""]
    for x in books:
        lines += book_section(x, looks)
    lines += ["### Bảng màu", "", "Mã HTML đo từ bản mặc định; sách đổi màu theo chương thì đo ở chương 1.", "", *color_table(books, looks),
              "### Nét và chữ", "", "Độ dày nét và bán kính chấm điểm tính bằng pt. Chữ là phông khai ở `font.label`; số, công thức và tên đỉnh thường lấy phông toán hay phông chữ của trang nên có thể khác, như ở 01 Stewart.", "", *line_table(books, looks), "## 3. Theme ngoài sách", ""]
    for g in t["group"]:
        lines += [f"### {g['title']}", "", g["about"], ""]
        for x in (x for x in shared if x["group"] == g["id"]):
            lines += [f"**`{x['id']}`** ({link(x['path'], 'mã nguồn')}). {x['about']}", "", *([] if x["still"] else picture(x["id"], f"Hình mẫu của {x['id']}"))]
    drawn = [x for x in shared if not x["still"]]
    lines += ["### Bảng màu", "", *color_table(drawn, looks), "### Nét và chữ", "", *line_table(drawn, looks),
              "## 4. Phân loại theme của sách", "", "### Theo cách đổi màu", "",
              *table(["Cách đổi", "Kiểu sách", "Nghĩa là"], [[themes.SOURCES[k].capitalize(), ", ".join(title(x) for x in many[k]), why] for k, why in (
                  ("theme", "người viết chọn bảng màu, hình đổi theo"), ("chapter", "màu chính của sách đổi khi sang chương"), ("static", "hình luôn một bảng màu"))]),
              "### Theo mức can thiệp vào nét", "",
              *table(["Mức", "Kiểu sách"], [[d.capitalize(), ", ".join(title(x) for x in books if x["depth"] == d)] for d in dict.fromkeys(x["depth"] for x in books)])]
    if looks:
        tones = {}
        for x in books:
            for v in themes.variants(x, looks.get(x["id"], {})):
                name = themes.variant_name(x, v)
                tones.setdefault(themes.hue(looks[x["id"]][v]["measure"]["primary"]), []).append(title(x) + ("" if name == "một bảng màu" else f" ({name})"))
        lines += ["### Theo họ của màu chính", "", *table(["Họ màu", "Bản màu"], [[k.capitalize(), ", ".join(v)] for k, v in sorted(tones.items(), key=lambda r: -len(r[1]))])]
    families = [f["title"] for f in t["family"]]
    users = {f: sorted({p for r, ps in data["users"].items() if themes.family_of(t, r) == f for p in ps}) for f in families}
    lines += ["## 5. Bảng đồng bộ", "",
              "Mỗi ô là số vai trò theme tự khai trong nhóm; ô trống là dùng nét của theme gốc. Cột nào trống gần hết thì các sách đang giống nhau ở loại hình đó.", "",
              *table(["Theme", "Màu", *families], [[title(x), f"{sum(f'color.{c}' in x['tokens'] for c in themes.COLORS)}/9", *(len(x["families"][f]) or "" for f in families)] for x in [*books, *used] if x["id"] not in ("class-sync", "bw")], "l" + "c" * 20),
              "Mỗi nhóm vai trò do gói nào vẽ:", "",
              *table(["Nhóm", "Vai trò", "Gói dùng"], [[f, ", ".join(f"`{r}`" for r in data["parents"] if themes.family_of(t, r) == f), ", ".join(f"`{p}`" for p in users[f]) or "lớp vẽ của lõi"] for f in families]),
              "## 6. Chỗ chưa đồng bộ", "", "Máy soát từ số đo ở trên. Đây là danh sách để bạn chọn, chưa sửa gì: đổi nét hay màu là đổi hình thức nên phải duyệt ảnh.", ""]
    names = {x["id"]: title(x) for x in data["themes"]}
    lines += table(["Việc", "Theme", "Vì sao đáng xem"], [[f"**{g['title']}** ({len(g['rows'])})", "; ".join(names[i] + (f": {d}" if d else "") for i, d in g["rows"]), g["why"]] for g in themes.gaps(data, looks)])
    lines += [
        "## 7. Sửa và thêm theme", "",
        "**Sửa màu hay nét cho một sách:** sửa `tctheme-<style>.code.tex` của gói. Màu trỏ tới tên màu của sách bằng `{named}{...}`, không chép mã màu; như vậy đổi `theme=` hay đổi chương thì hình tự đổi.", "",
        "**Thêm một nét riêng:** tìm nhóm vai trò ở mục 5, khai đúng vai trò nhỏ nhất cần đổi. `table.arrow.up` thừa kế `table.arrow`, rồi `vector`, rồi `line`; chỉ khai phần khác.", "",
        "**Thêm theme dùng chung:** tạo `tctheme-<tên>.dtx` trong `TeX-Compute Library/core/src/`, ghi tên vào `themes` của `core/package.toml` và vào `core/src/tccore.dtx`, thêm một mục `[[shared]]` trong `themes.toml`.", "",
        "**Sau mỗi lần sửa:**", "",
        "1. `python \"TeX-Guide App/tools/theme_page.py\"`, rồi đẩy nhánh.",
        "2. CI dựng lại hình. Nếu số đo khác bản trong kho, job `TeX Guide` báo đỏ và nhắc bước sau.",
        "3. `python \"TeX-Guide App/tools/theme_page.py\" --take <nhánh>` để chép hình và số đo mới, xem ảnh, đẩy lần nữa.", "",
        "**Ý nghĩa các token:**", "", *table(["Token", "Dùng cho"], [[f"`{k}`", v] for k, v in t["tokens"].items()])]
    return "\n".join(lines).rstrip() + "\n"


def stale():
    return not PAGE.is_file() or PAGE.read_text(encoding="utf-8") != write(themes.catalogue(), stored())


def take(branch):
    """Chép hình và số đo CI vừa dựng cho một nhánh, thay hẳn bản cũ."""
    subprocess.run(["git", "fetch", "-q", "--depth", "1", "origin", "+ci-report:refs/remotes/origin/ci-report"], cwd=ROOT, check=True)
    folder = f"previews/{branch.replace('/', '_')}/guide-check/theme-hinh"
    done = subprocess.run(["git", "archive", "origin/ci-report", folder], cwd=ROOT, capture_output=True)
    if done.returncode:
        raise Problem(f"ci-report chưa có {folder}")
    STORE.mkdir(parents=True, exist_ok=True)
    for old in STORE.iterdir():
        old.unlink()
    with tarfile.open(fileobj=io.BytesIO(done.stdout)) as files:
        for item in files.getmembers():
            if item.isfile():
                (STORE / item.name.rsplit("/", 1)[1]).write_bytes(files.extractfile(item).read())


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--take", metavar="NHÁNH", help="chép hình và số đo từ ci-report trước khi viết")
    args = parser.parse_args()
    try:
        if args.take:
            take(args.take)
        text = write(themes.catalogue(), stored())
    except Problem as error:
        print(f"LỖI {error}")
        return 1
    PAGE.write_text(text, encoding="utf-8")
    print(f"{themes.rel(PAGE)}: {len(text)} ký tự, {len(list(STORE.glob('*.webp')))} hình")
    return 0


if __name__ == "__main__":
    sys.exit(main())
