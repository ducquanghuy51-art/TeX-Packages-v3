"""Bản hướng dẫn ngắn cho AI và người dùng cuối: mỗi gói một tệp trong HUONG-DAN-AI/, sinh từ khai báo của gói và các mẫu đã chạy.

    python tools/ai_guide.py            # ghi lại các tệp

Gói có content/ai/<gói>.txt thì mỗi kiểu nhập có một dòng mẫu, CI biên dịch từng dòng; gói khác dùng bảng khóa và ví dụ của web.
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import sources  # noqa: E402

AI, OUT = sources.CONTENT / "ai", sources.ROOT / "HUONG-DAN-AI"
LIMIT = 36000   # số ký tự tối đa của một tệp, để mô hình nhỏ đọc trọn trong một lượt


def outside(line):
    """Chỗ của dấu ' | ' đầu tiên nằm ngoài ngoặc nhọn."""
    depth = 0
    for i, ch in enumerate(line):
        depth += (ch == "{") - (ch == "}")
        if not depth and line.startswith(" | ", i):
            return i
    return None


def recipes(name):
    """[(mã chuẩn bị, [(nhãn, đối tượng, [(khóa, nghĩa)])])] của một gói, rỗng nếu gói chưa có tệp dòng mẫu."""
    path = AI / f"{name}.txt"
    blocks = []
    for number, line in enumerate(path.read_text(encoding="utf-8").splitlines() if path.is_file() else [], 1):
        if m := re.fullmatch(r"\[= (.+)\]", line):
            blocks.append(([], []))
        elif m := re.fullmatch(r"\[((\w+).*)\]", line):
            blocks[-1][1].append((m[1], m[2], []))
        elif line.startswith("\\"):
            blocks[-1][0].append(line)
        elif line.startswith("! "):
            blocks[-1][1][-1][2].append(("", line[2:]))
        elif not line.startswith("#") and (cut := outside(line)) is not None:
            blocks[-1][1][-1][2].append((line[:cut], line[cut + 3:]))
        elif line.strip() and not line.startswith("#"):
            raise sources.Problem(f"{path.name}:{number}: dòng không đúng dạng 'khóa | nghĩa'")
    return blocks


def form_of(spec, keys):
    """Tên kiểu nhập khớp với một dòng mẫu, theo luật K9 của design-001."""
    given, by = sources.options(f"\\X{{{keys}}}", "X") | {k.strip(): "true" for k in bare(keys)}, spec.get("by")
    extra = set(spec.get("draw", {}).get("keys", [])) if spec.get("only") == "draw" else set()
    if not spec.get("forms"):
        return "only"
    for form, text in spec["forms"].items():
        need, _, more = ([k.strip() for k in part.split(",") if k.strip()] if part != ";" else part for part in re.split(r"(;)", text + (";" if ";" not in text else "")))
        names = set(given) - ({by} if by else set())
        if set(need) <= names <= set(need) | set(more) | extra and (not by or given.get(by) == form):
            return form
    return None


def bare(keys):
    """Khóa viết không có dấu bằng, như is-cycle."""
    flat = re.sub(r"\{(?:[^{}]|\{(?:[^{}]|\{[^{}]*\})*\})*\}", "", keys)
    return [x for x in flat.split(",") if x.strip() and "=" not in x]


def check_recipes(name, objects, blocks):
    """Mọi dòng khớp một kiểu nhập; mọi kiểu nhập có dòng mẫu."""
    seen = {}
    for _, groups in blocks:
        for _, thing, rows in groups:
            for keys, _ in filter(lambda row: row[0], rows):
                if not (form := form_of(objects[thing], keys)):
                    raise sources.Problem(f"ai/{name}.txt: {thing}: '{keys}' không khớp kiểu nhập nào")
                seen.setdefault(thing, set()).add(form)
    if blocks and (lost := [f"{o}.{f}" for o, s in objects.items() for f in s.get("forms", {}) if f not in seen.get(o, ())]):
        raise sources.Problem(f"ai/{name}.txt thiếu dòng mẫu cho: {', '.join(lost)}")


def recipe_documents(name, prefix, objects):
    """Mỗi khối chuẩn bị là một tài liệu thử, chạy mọi dòng mẫu của khối và lệnh vẽ của nó."""
    found, count = [], 0
    for setup, groups in recipes(name):
        lines = ["\\documentclass{article}", "\\usepackage{amsmath,fontspec}", f"\\usepackage[draw]{{{name}}}", "\\begin{document}", *setup]
        for _, thing, rows in groups:
            for keys, about in filter(lambda row: row[0], rows):
                count += 1
                if objects[thing].get("only") != "draw":
                    lines.append(f"\\{prefix}Solve{thing}{{id=mau{count}, {keys}}}")
                if objects[thing].get("only") == "draw":
                    lines.append(f"\\{prefix}Draw{thing}{{{keys}}}\\par")
                elif "draw" in objects[thing] and "không có hình" not in about:
                    lines.append(f"\\{prefix}Draw{thing}{{id=mau{count}}}\\par")
        found.append("\n".join([*lines, "\\end{document}", ""]))
    guide = AI / f"{name}.md"
    shown = re.findall(r"(?s)```latex\n(.+?)```", guide.read_text(encoding="utf-8")) if guide.is_file() else []
    return found + [f"\\documentclass{{article}}\n\\usepackage{{amsmath,fontspec}}\n\\usepackage[draw]{{{name}}}\n\\begin{{document}}\n{x}\n\\end{{document}}\n" for x in shown]


def listing(values):
    return ", ".join(f"`{v}`" for v in values)


def field_line(thing, brief):
    rows = [f for f in thing["fields"] if not f["fixed"]]
    if brief and len(rows) > 12:
        return f"Kết quả: {listing(f['name'] for f in rows)}."
    return "Kết quả: " + "; ".join(f"`{f['name']}` {f['about']}" for f in rows) + "." if rows else ""


def draw_keys(thing, spec):
    """Khóa chỉ dùng khi vẽ, với gói không có phần viết tay về vẽ."""
    rows = [k for k in thing["keys"] if k["command"] == "Draw" and not k["idle"]] if thing["draw"] else []
    text = [f"- `{k['key']}`: {k['about']}" + (f" (một trong {listing(k['values'])})" if k["values"] else "") + f"; ví dụ `{k['key']}={k['example']}`" for k in rows]
    return ["Thêm vào lệnh vẽ:", "", *text, ""] if rows else []


def object_text(name, prefix, thing, spec, groups):
    """Một mục: lệnh, cách khai, giá trị lựa chọn, kết quả, ví dụ."""
    verbs = [f"`\\{prefix}{v}{thing['name']}`" for v, on in (("Solve", thing["solve"]), ("Draw", thing["draw"])) if on]
    special = (AI / f"{name}.md").is_file()
    lines = [f"### {thing['name']}: {thing['meaning']}", "", f"Lệnh: {', '.join(verbs)}." + ("" if thing["draw"] else " Không có lệnh vẽ."), ""]
    for label, rows in groups:
        lines += [f"{label.partition(': ')[2].capitalize() or 'Khai một trong các cách'}:" if len(groups) > 1 or ":" in label else "Khai một trong các cách:", ""]
        lines += [f"- `{keys}`: {about}" for keys, about in rows if keys] + [""]
        lines += [x for keys, about in rows if not keys for x in (about, "")]
    if not groups:
        for k in thing["keys"]:
            if k["idle"]:
                continue
            values = f" (một trong {listing(k['values'])})" if k["values"] else ""
            lines.append(f"- `{k['key']}`{' **bắt buộc**' if k['need'] else ''}: {k['about']}{values}; ví dụ `{k['key']}={k['example']}`")
        lines.append("")
    else:
        shown = " ".join(keys for _, rows in groups for keys, _ in rows)
        drawn = set() if special else {k["key"] for k in thing["keys"] if k["command"] == "Draw"}
        for key, values in spec.get("choices", {}).items():
            if key not in drawn and any(not re.search(rf"{key}={re.escape(v)}\b", shown) for v in values):
                lines += [f"`{key}` nhận: {listing(values)}.", ""]
        if not special:
            lines += draw_keys(thing, spec)
    if text := field_line(thing, special):
        lines += [text, ""]
    examples = thing["examples"][-1:] if groups and special else thing["examples"]
    for x in examples:
        lines += [f"Ví dụ: {x['title']}", "", "```latex", x["code"], "```", ""]
    return lines


def build(package, blocks, objects):
    name, prefix = package["name"], package["prefix"]
    check_recipes(name, objects, blocks)
    text = (AI / "chung.md").read_text(encoding="utf-8")
    for key in ("package", "prefix", "meaning"):
        text = text.replace(f"{{{key}}}", {"package": name, "prefix": prefix, "meaning": package["meaning"]}[key])
    special = AI / f"{name}.md"
    part = 3
    lines = [text]
    if special.is_file():
        lines.append(special.read_text(encoding="utf-8").rstrip() + "\n")
        part = 1 + max(int(n) for n in re.findall(r"(?m)^## (\d+)\.", lines[-1]))
    lines += [f"## {part}. Chọn đối tượng", ""] + [f"- **{t['name']}**: {t['intro']}" for t in package["objects"]] + ["", f"## {part + 1}. Từng đối tượng", ""]
    for thing in package["objects"]:
        groups = [(label, rows) for _, found in blocks for label, o, rows in found if o == thing["name"]]
        lines += object_text(name, prefix, thing, objects[thing["name"]], groups)
    done = re.sub(r"\n{3,}", "\n\n", "\n".join(lines)).rstrip() + "\n"
    if len(done) > LIMIT:
        raise sources.Problem(f"HUONG-DAN-AI/{name}.md dài {len(done)} ký tự, quá mức {LIMIT}")
    return done


def files():
    """{tên tệp: nội dung} của cả thư mục."""
    found = {}
    for name in sources.GUIDE["compute"]:
        found[f"{name}.md"] = build(sources.compute_package(name), recipes(name), sources.packages()[name][1]["objects"])
    rows = [f"| [`{p['name']}.md`]({p['name']}.md) | {p['meaning']} | {len(found[p['name'] + '.md'].encode()) / 1000:.0f} KB |"
            for p in sources.compute_index() if p["name"] + ".md" in found]
    found["README.md"] = "\n".join([
        "# Hướng dẫn ngắn cho AI và người dùng", "",
        "Mỗi gói một tệp, tự đủ: đọc một tệp là viết được mã, không phải đọc cả kho.", "",
        "1. Chọn tệp theo loại bài ở bảng dưới.",
        "2. Đưa tệp đó cho AI kèm câu: *\"Đọc tệp hướng dẫn này rồi viết mã LaTeX cho bài sau, chỉ trả về mã: …\"*",
        "3. Biên dịch mã nhận được bằng `lualatex`.", "",
        "| Tệp | Dùng cho | Cỡ |", "| :-- | :-- | --: |", *rows, "",
        "Các tệp do `TeX-Guide App/tools/ai_guide.py` sinh ra, đừng sửa tay. Mã mẫu trong tệp được chạy thử trên GitHub Actions.", ""])
    return found


def trials():
    """[(nhãn, mã, tên tệp)] của các tài liệu thử: mọi dòng mẫu và mã trong phần viết tay."""
    found = []
    for name in sources.GUIDE["compute"]:
        package, objects = sources.compute_package(name), sources.packages()[name][1]["objects"]
        for number, text in enumerate(recipe_documents(name, package["prefix"], objects), 1):
            found.append((f"HUONG-DAN-AI/{name}.md, tài liệu thử {number}", text, f"{name}-{number}"))
    return found


def stale():
    """Tên các tệp chưa khớp với khai báo hiện tại."""
    want = files()
    have = {p.name for p in OUT.glob("*.md")}
    return sorted([n for n, t in want.items() if n not in have or (OUT / n).read_text(encoding="utf-8") != t] + list(have - set(want)))


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    for file, content in files().items():
        (OUT / file).write_text(content, encoding="utf-8")
        print(f"{file}: {len(content)} ký tự")
