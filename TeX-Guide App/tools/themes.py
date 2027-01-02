"""Theme của hình vẽ: đọc mọi chỗ gọi \\TCDefineTheme, dựng cùng một bộ hình với từng theme, soát chỗ lệch.
Trang web và docs/design/design-002_draw-themes.md (do theme_page.py viết) lấy chung dữ liệu ở đây."""
import colorsys
import json
import math
import re
import subprocess
from concurrent.futures import ThreadPoolExecutor

import render
import sources
from render import build, conform
from sources import COMPUTE, CONTENT, ROOT, Problem, load, source_url

CORE = COMPUTE / "core" / "src" / "tccore-theme.dtx"
COLORS = ("primary", "secondary", "accent", "highlight", "ink", "axis", "muted", "grid", "canvas")
CHAPTERS = 9                                # số chương dựng thử để lấy đủ bảng màu theo chương
DPI, FIGURE_WIDTH = 200, "12cm"
SOURCES = {"static": "một bảng màu", "theme": "theo khóa theme=", "chapter": "theo chương"}


# --- đọc mã nguồn ---------------------------------------------------------------------------------

def split_top(text, mark=","):
    """Cắt ở dấu `mark` nằm ngoài mọi ngoặc nhọn."""
    parts, depth = [""], 0
    for char in text:
        depth += (char == "{") - (char == "}")
        if char == mark and not depth:
            parts.append("")
        else:
            parts[-1] += char
    return [x.strip() for x in parts if x.strip()]


def pairs(text):
    """{khóa: giá trị} của một danh sách khóa; \\unexpanded{...} chỉ là lớp bọc nên được mở ra."""
    found = {}
    for part in split_top(text):
        if part.startswith("\\unexpanded"):
            found |= pairs(sources.balanced(part, part.index("{") + 1))
            continue
        key, _, value = part.partition("=")
        value = re.sub(r"\s+", " ", value.strip())
        if value.startswith("{") and sources.balanced(value, 1) == value[1:-1]:
            value = value[1:-1].strip()
        found[key.strip()] = value
    return found


def definitions(path):
    """[{name, parent, tokens, roles, line}] của mọi \\TCDefineTheme trong một tệp."""
    lines = path.read_text(encoding="utf-8").splitlines()
    text = "\n".join("" if x.startswith("%") else re.sub(r"(?<!\\)%.*", "", x) for x in lines)
    found = []
    for m in re.finditer(r"\\TCDefineTheme\s*\{", text):
        spec = pairs(sources.balanced(text, m.end()))
        found.append({"name": spec["name"], "parent": spec.get("parent", ""), "line": text.count("\n", 0, m.start()) + 1,
                      "tokens": pairs(spec.get("tokens", "")), "roles": pairs(spec.get("roles", ""))})
    return found


def vocabulary():
    """(mọi token, {vai trò: vai trò cha}) mà lõi cho phép."""
    text = CORE.read_text(encoding="utf-8")
    block = text[text.index("\\subsection{The names of the library}"):]
    tokens = [x.strip() for x in re.search(r"\\clist_map_inline:nn\s*\{([^}]*)\}", block)[1].split(",")]
    roles = {}
    for name, parent in re.findall(r"\\tc_theme_new_role:nn \{ ([\w.#-]+) \} \{ ?([\w.#-]*) ?\}", block):
        for n in range(1, 7) if "#1" in name else [0]:
            roles[name.replace("#1", str(n))] = parent.replace("#1", str(n))
    return tokens, roles


def family_of(table, role):
    """Nhóm của một vai trò; tiền tố bw: không tính."""
    role = role.removeprefix("bw:")
    for family in table["family"]:
        for name in family["roles"].split():
            if role == name or name.endswith(".*") and (role == name[:-2] or role.startswith(name[:-1])):
                return family["title"]
    return ""


def used_by(roles):
    """{vai trò: [gói vẽ bằng vai trò đó]}, đọc từ mã vẽ của mười gói."""
    found = {r: [] for r in roles}
    for package, (folder, _) in sources.packages().items():
        text = "\n".join(p.read_text(encoding="utf-8") for p in sorted((COMPUTE / folder / "drivers").glob("*.dtx")))
        for role in roles:
            stem = re.escape(re.sub(r"\d$", "", role))   # vai trò đánh số thì mã ghép số lúc vẽ
            if re.search(rf"\{{\s*{stem}" + ("" if role[-1].isdigit() else r"\s*\}"), text):
                found[role].append(package)
    return found


def rel(path):
    return path.relative_to(ROOT).as_posix()


def catalogue():
    """Mọi theme của kho. Theme chưa khai trong themes.toml, hay khai mà không còn, là lỗi."""
    table, (tokens, roles) = load(CONTENT / "themes.toml"), vocabulary()
    short = load(CONTENT / "book" / "compare.toml")["short"]
    problems = [f"[tokens] lệch với lõi: {x}" for x in sorted(set(table["tokens"]) ^ set(tokens))]
    problems += [f"vai trò {r} chưa thuộc nhóm nào" for r in roles if not family_of(table, r)]
    rows, groups = [], {g["id"] for g in table["group"]}

    def add(spec, path, **more):
        problems.extend(f"{spec['name']}: lõi không có {x}" for x in set(spec["tokens"]) - set(tokens) | {r for r in spec["roles"] if r.removeprefix("bw:") not in roles})
        families = {f["title"]: sorted(r for r in spec["roles"] if family_of(table, r) == f["title"]) for f in table["family"]}
        rows.append({**more, "path": rel(path), "url": source_url(rel(path)) + f"#L{spec['line']}", "parent": spec["parent"], "tokens": spec["tokens"],
                     "roles": spec["roles"], "families": families, "depth": depth(families)})

    known = set()
    for style, (root, manifest) in sources.styles().items():
        path = root / "src" / "def" / f"tctheme-{style}.code.tex"
        known.add(path)
        [spec] = definitions(path)
        if spec["name"] != style:
            problems.append(f"{rel(path)}: name={spec['name']}, phải là {style}")
        if not table["book"].get(style):
            problems.append(f"[book] chưa có câu giới thiệu {style}")
        color = manifest["theme"]["color"]
        add(spec, path, id=style, kind="book", number=manifest["number"], short=short.get(style, style), group=sources.KIND[style.split("-")[0]], about=table["book"].get(style, ""),
            source=color, variants=manifest["theme"]["names"] or ["default"])
    problems += [f"[book] không có kiểu {s}" for s in set(table["book"]) - set(sources.styles())]
    for item in table["shared"]:
        path = ROOT / item["path"]
        known.add(path)
        if item["group"] not in groups:
            problems.append(f"{item['id']}: không có nhóm {item['group']}")
        more = {"id": item["id"], "kind": "shared", "short": item["id"], "group": item["group"], "about": item["about"], "still": item.get("still", False),
                "mode": item.get("mode", False), "prelude": item.get("prelude", ""), "variants": ["default"]}
        if item.get("mode"):
            base = next(d for d in definitions(COMPUTE / "core" / "src" / "tctheme-default.dtx"))
            own = {"name": item["id"], "parent": "", "tokens": {}, "roles": {k: v for k, v in base["roles"].items() if k.startswith("bw:")}, "line": sources.line_of(item["path"], "\\cs_new_protected:Npn \\tc_theme_mode:n")}
            add(own, path, **more)
            continue
        spec = next((d for d in definitions(path) if d["name"] == item["id"]), None) if path.is_file() else None
        if spec is None:
            problems.append(f"{item['path']}: không có theme {item['id']}")
            continue
        add(spec, path, **more)
    listed = {x["id"] for x in table["shared"]}
    for path in [*sorted(COMPUTE.rglob("tctheme-*")), *sorted((ROOT / "docs" / "compute-audit").glob("*.tex")), *sorted((sources.STYLE / "Book").rglob("tctheme-*"))]:
        if "build" in path.parts or path in known and path.name.startswith("tctheme-"):
            continue
        problems += [f"{rel(path)}: theme {d['name']} chưa khai ở themes.toml" for d in definitions(path) if d["name"] not in listed]
    if problems:
        raise Problem("\n".join(f"themes.toml: {p}" for p in problems))
    return {"table": table, "tokens": tokens, "parents": roles, "themes": rows, "users": used_by(roles)}


def depth(families):
    """Mức can thiệp của một theme vào nét vẽ."""
    own = {f for f, names in families.items() if names}
    if own & {"Hình học", "Bảng", "Cây", "Biểu đồ", "Ven, Karnaugh", "Đỉnh, cạnh"}:
        return "có nét riêng cho từng loại hình"
    return "màu và nét cơ bản" if own else "chỉ bảng màu"


# --- dựng hình ------------------------------------------------------------------------------------

PROLOGUE = r"""\ExplSyntaxOn
\iow_new:N \g_guide_iow
\iow_open:Nn \g_guide_iow { \c_sys_jobname_str .hinh }
\box_new:N \l_guide_box
\int_new:N \g_guide_count_int
\tl_new:N \l_guide_model_tl
\tl_new:N \l_guide_spec_tl
\tl_new:N \l_guide_hex_tl
\cs_new_protected:Npn \GuideFigure #1#2#3
  {
    \group_begin:
    \dim_set:Nn \linewidth { @WIDTH@ }
    \dim_set_eq:NN \hsize \linewidth
    \hbox_set:Nn \l_guide_box {#3}
    \dim_set:Nn \pagewidth { \box_wd:N \l_guide_box + 6pt }
    \dim_set:Nn \pageheight { \box_ht:N \l_guide_box + \box_dp:N \l_guide_box + 6pt }
    \dim_set:Nn \hoffset { 3pt - 1in }
    \dim_set_eq:NN \voffset \hoffset
    \int_gincr:N \g_guide_count_int
    \tex_shipout:D \tex_box:D \l_guide_box
    \iow_now:Ne \g_guide_iow
      { page | #1 | #2 | \int_eval:n { \ReadonlyShipoutCounter + \g_guide_count_int } }
    \group_end:
  }
\cs_new_protected:Npn \__guide_take:nnn #1#2#3 { \definecolor {#1} {#2} {#3} }
\cs_new_protected:Npn \GuidePalette #1
  {
    \group_begin:
    \dim_set:Nn \linewidth { @WIDTH@ }
    \tc_theme_use:n { }
    \tc_theme_map_colors:N \__guide_take:nnn
    \clist_map_inline:nn { Canvas, Ink, Primary, Secondary, Accent, Highlight, Muted, Axis, Grid }
      {
        \extractcolorspecs { tc##1 } \l_guide_model_tl \l_guide_spec_tl
        \exp_args:NVV \convertcolorspec \l_guide_model_tl \l_guide_spec_tl { HTML } \l_guide_hex_tl
        \iow_now:Ne \g_guide_iow { do | #1 | ##1 | \l_guide_hex_tl }
      }
    \clist_map_inline:nn { line.thin, line.normal, line.thick, mark.radius, layout.figure }
      { \iow_now:Ne \g_guide_iow { do | #1 | ##1 | \dim_eval:n { \tc_theme_token:n {##1} } } }
    \normalfont \tc_theme_token:n { font.label } \selectfont
    \iow_now:Ne \g_guide_iow { do | #1 | font | \use:c { f@size } \c_space_tl \fontname \font }
    \group_end:
  }
\ExplSyntaxOff
""".replace("@WIDTH@", FIGURE_WIDTH)


def load_lines(table):
    return render.compute_packages([{"code": f["solve"] + f["draw"]} for f in table["figure"]])


def look(figures, key):
    return [f"\\GuidePalette{{{key}}}", *(f"\\GuideFigure{{{key}}}{{{f['id']}}}{{{f['draw']}}}" for f in figures)]


def book_document(table, theme):
    """Hình của một kiểu sách. Kiểu đổi màu theo chương thì dựng thêm hình đầu ở các chương sau."""
    figures, by_chapter = table["figure"], theme["source"] == "chapter"
    lines = ["\\documentclass[style=none,mode=student]{tsbook}", *load_lines(table), PROLOGUE, "\\begin{document}"]
    lines += ["\\BookChapter{Hình}"] if by_chapter else []
    lines += [*(f["solve"] for f in figures), *look(figures, "default")]
    for n in range(2, CHAPTERS + 1) if by_chapter else []:
        lines += ["\\BookChapter{Hình}", *look(figures[:1], f"chuong-{n}")]
    return "\n".join([*lines, "\\end{document}", ""])


def shared_document(table, themes):
    lines = ["\\documentclass[11pt]{article}", "\\usepackage{amsmath,amssymb,fontspec}", *load_lines(table), PROLOGUE, "\\begin{document}", "\\input{audit-themes.tex}", *(f["solve"] for f in table["figure"])]
    for theme in themes:
        pick = "name=default, mode=bw" if theme["mode"] else f"name={theme['id']}"
        lines += ["\\begingroup", theme["prelude"], f"\\TCTheme{{{pick}}}", *look(table["figure"], theme["id"]), "\\endgroup"]
    return "\n".join([*lines, "\\end{document}", ""])


def read_pages(text):
    """Tệp .hinh thành ({bản: số đo}, [(bản, hình, trang)])."""
    numbers, pages = {}, []
    for line in text.splitlines():
        kind, key, name, value = line.split("|", 3)
        if kind == "page":
            pages.append((key, name, int(value)))
            continue
        row = numbers.setdefault(key, {})
        if name == "font":
            size, _, font = value.partition(" ")
            row["size"], row["font"] = f"{round(float(size), 2):g}", font_name(font)
        elif re.match(r"[a-z]", name):
            row[name] = f"{round(float(value.removesuffix('pt')), 1 if name.startswith('layout') else 2):g}"
        else:
            row[name.lower()] = value.strip().upper()
    return numbers, pages


FONTS = {"lmroman10": "Latin Modern Roman", "texgyretermes": "TeX Gyre Termes", "texgyreheros": "TeX Gyre Heros", "firasans": "Fira Sans", "sourcesanspro": "Source Sans Pro"}


def font_name(raw):
    """Tên phông mà \\fontname trả về, bỏ đường dẫn, đuôi và các tính năng."""
    name = re.sub(r"^.*/", "", raw.strip().strip('"').split(":mode")[0].split(";")[0]).replace('"', "")
    name = re.sub(r"\.(otf|ttf)\b.*|\(\d+\).*|[\]:].*|-regular$", "", re.sub(r"^\[?((file|name):)?", "", name), flags=re.I)
    name = re.sub(r"-regular$", "", name, flags=re.I).strip()
    return FONTS.get(name.lower(), name)


def bare(image, canvas):
    """Bỏ lề trắng quanh hình có nền màu, để hình liền với ô cùng màu nền."""
    if canvas == "FFFFFF":
        return image
    ground, box = tuple(int(canvas[i:i + 2], 16) for i in (0, 2, 4)), [0, 0, *image.size]

    def white(*strip):   # quá nửa dải gần màu trắng hơn màu nền
        points = image.crop(strip).resize((64, 1) if strip[2] - strip[0] > 1 else (1, 64), 0).tobytes()
        rows = [points[i:i + 3] for i in range(0, len(points), 3)]
        return sum(math.dist(x, (255, 255, 255)) < math.dist(x, ground) for x in rows) * 2 > len(rows)

    for side in range(4):
        while box[2] - box[0] > 9 and box[3] - box[1] > 9:
            strip = list(box)
            strip[(side + 2) % 4] = box[side] + (1 if side < 2 else -1)
            if not white(min(strip[0], strip[2]), min(strip[1], strip[3]), max(strip[0], strip[2]), max(strip[1], strip[3])):
                break
            box[side] += 1 if side < 2 else -1
    return image.crop((box[0] + 1, box[1] + 1, box[2] - 1, box[3] - 1))


def cut(pdf, pages, folder, canvas):
    """Đổi các trang hình thành webp, kèm bản nửa cỡ "-nho" vì trình duyệt thu nhỏ quá nửa thì mất nét mảnh.

    Trả {bản: {hình: [tên, rộng, cao]}}; cỡ tính theo điểm ảnh ở DPI. canvas: {bản: mã màu nền}.
    """
    from PIL import Image
    folder.mkdir(parents=True, exist_ok=True)
    found = {}
    for key, name, number in pages:
        stem = folder / f"{key}-{name}"
        subprocess.run(["pdftoppm", "-r", str(DPI), "-f", str(number), "-l", str(number), "-singlefile", "-png", str(pdf), str(stem)], check=True, capture_output=True)
        with Image.open(f"{stem}.png") as image:
            image = bare(image.convert("RGB"), canvas[key])
            size = image.size
            image.save(f"{stem}.webp", quality=88, method=5)
            image.resize((round(size[0] / 2), round(size[1] / 2)), Image.LANCZOS).save(f"{stem}-nho.webp", quality=90, method=5)
        (folder / f"{stem.name}.png").unlink()
        found.setdefault(key, {})[name] = [f"{folder.name}/{stem.name}.webp", *size]
    return found


def same_look(one, two):
    return all(one[c] == two[c] for c in COLORS)


def compile_themes(data, chosen, compute, work, images, logs):
    """Dựng mọi theme. Trả {theme: {bản: {"measure": số đo, "images": hình}}}; bản là tên bảng màu, hoặc chuong-k nếu khác chương trước."""
    table, themes = data["table"], data["themes"]
    work.mkdir(parents=True)

    def book(theme, variant):
        style = theme["id"]
        root, manifest = chosen[style]
        stem = f"hinh-{variant}"
        folder = conform.prepare(root, manifest, work / f"{style}-{variant}", compute)
        text = conform.with_options(book_document(table, theme), style, "student", "" if variant == theme["variants"][0] else variant)
        (folder / f"{stem}.tex").write_text(text, encoding="utf-8")
        result, pdf = build.compile_doc(folder, manifest, {"doc": f"{stem}.tex", "theme": "", "stem": stem}, logs / style)
        if pdf is None or result["missing_chars"]:
            raise Problem(f"theme của {style} ({variant}): {result['error'] if pdf is None else result['missing_sample']}")
        numbers, pages = read_pages(pdf.with_suffix(".hinh").read_text(encoding="utf-8"))
        names, kept = {"default": variant}, [numbers["default"]]
        for key in list(numbers)[1:]:   # chương có màu chưa gặp mới giữ hình
            if not any(same_look(numbers[key], x) for x in kept):
                kept.append(numbers[key])
                names[key] = key
        pages = [(names[k], f, n) for k, f, n in pages if k in names]
        shown = cut(pdf, pages, images / style, {names[k]: numbers[k]["canvas"] for k in names})
        return style, {names[k]: {"measure": numbers[k], "images": shown[names[k]]} for k in names}

    def shared():
        rows = [t for t in themes if t["kind"] == "shared" and not t["still"]]
        here = work / "chung"
        here.mkdir()
        (here / "audit-themes.tex").write_text((ROOT / "docs" / "compute-audit" / "audit-themes.tex").read_text(encoding="utf-8"), encoding="utf-8")
        pdf = render.lualatex("theme dùng chung", shared_document(table, rows), compute, here, "hinh")
        numbers, pages = read_pages((here / "hinh.hinh").read_text(encoding="utf-8"))
        shown = cut(pdf, pages, images / "chung", {k: n["canvas"] for k, n in numbers.items()})
        return [(k, {"default": {"measure": numbers[k], "images": shown[k]}}) for k in numbers]

    found, problems = {}, []
    with ThreadPoolExecutor(render.JOBS) as pool:
        jobs = [pool.submit(lambda: shared()), *(pool.submit(lambda t=t, v=v: [book(t, v)]) for t in themes if t["kind"] == "book" for v in t["variants"])]
        for job in jobs:   # chạy hết rồi mới báo, để một lượt thấy mọi lỗi
            try:
                for name, shown in job.result():
                    found.setdefault(name, {}).update(shown)
            except Problem as error:
                problems.append(str(error))
    if problems:
        raise Problem("\n".join(problems))
    return found


def sheets(data, looks, images, folder):
    """Ghép hình cho tệp .md: mỗi theme một tấm tám hình, theme có nhiều bản thì thêm một tấm so các bản. Dải trên cùng là bảng màu."""
    from PIL import Image
    folder.mkdir(parents=True, exist_ok=True)
    figures, wide, high, gap, band = [f["id"] for f in data["table"]["figure"]], 440, 330, 24, 26

    def palette(sheet, x, y, width, measure):
        step = width // len(COLORS)
        for i, name in enumerate(COLORS):
            sheet.paste("#999999", (x + i * step, y, x + (i + 1) * step - 4, y + band))
            sheet.paste(f"#{measure[name]}", (x + i * step + 1, y + 1, x + (i + 1) * step - 5, y + band - 1))

    def put(sheet, x, y, row):
        with Image.open(images / row[0]) as image:
            scale = min(0.66, wide / image.width, high / image.height)   # cùng một tỉ lệ, chỉ thu thêm khi hình quá khổ
            small = image.resize((round(image.width * scale), round(image.height * scale)), Image.LANCZOS)
            sheet.paste(small, (x + (wide - small.width) // 2, y + (high - small.height) // 2))

    for theme in data["themes"]:
        if theme["id"] not in looks:
            continue
        mine = looks[theme["id"]]
        first = mine[next(iter(theme["variants"]))] if theme["kind"] == "book" else mine["default"]
        sheet = Image.new("RGB", (4 * wide + 5 * gap, 2 * high + 4 * gap + band), "white")
        palette(sheet, gap, gap, sheet.width - 2 * gap, first["measure"])
        for i, name in enumerate(figures):
            put(sheet, gap + i % 4 * (wide + gap), 2 * gap + band + i // 4 * (high + gap), first["images"][name])
        sheet.save(folder / f"{theme['id']}.webp", quality=86, method=6)
        order = variants(theme, mine)
        if len(order) > 1:
            lines = math.ceil(len(order) / 4)
            sheet = Image.new("RGB", (4 * wide + 5 * gap, lines * (high + band + 2 * gap) + gap), "white")
            for i, name in enumerate(order):
                x, y = gap + i % 4 * (wide + gap), gap + i // 4 * (high + band + 2 * gap)
                palette(sheet, x, y, wide, mine[name]["measure"])
                put(sheet, x, y + band, mine[name]["images"][figures[0]])
            sheet.save(folder / f"{theme['id']}--ban-mau.webp", quality=86, method=6)
    (folder / "so-do.json").write_text(numbers_text(looks), encoding="utf-8")


def numbers_text(looks):
    """Số đo của mọi bản, mỗi bản một dòng, để so bản CI vừa dựng với bản đã chép vào kho."""
    rows = [f"  {json.dumps(f'{t}@{v}')}: {json.dumps(x['measure'], ensure_ascii=False, sort_keys=True)}" for t in sorted(looks) for v, x in looks[t].items()]
    return "{\n" + ",\n".join(rows) + "\n}\n"


def variants(theme, looks):
    """Các bản theo thứ tự khai, rồi tới các chương."""
    own = [v for v in theme["variants"] if v in looks]
    return own + sorted((v for v in looks if v not in own), key=lambda v: int(v.rpartition("-")[2]))


def variant_name(theme, name):
    if name.startswith("chuong-"):
        return f"chương {name[7:]}"
    return "chương 1" if theme.get("source") == "chapter" else "một bảng màu" if name == "default" else name


# --- phân loại và soát chỗ lệch --------------------------------------------------------------------

def rgb(code):
    return [int(code[i:i + 2], 16) / 255 for i in (0, 2, 4)]


def hue(code):
    """Họ màu của một mã HTML, để phân loại."""
    h, light, s = colorsys.rgb_to_hls(*rgb(code))
    if s < 0.12 or light < 0.06:
        return "xám, đen"
    for limit, name in ((18, "đỏ"), (45, "cam"), (68, "vàng"), (165, "lục"), (195, "xanh ngọc"), (250, "xanh dương"), (295, "tím"), (335, "hồng tím"), (361, "đỏ")):
        if h * 360 < limit:
            return name


def lab(code):
    r, g, b = ((c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4) for c in rgb(code))
    x, y, z = (0.4124 * r + 0.3576 * g + 0.1805 * b) / 0.9505, 0.2126 * r + 0.7152 * g + 0.0722 * b, (0.0193 * r + 0.1192 * g + 0.9505 * b) / 1.089
    x, y, z = (t ** (1 / 3) if t > 0.008856 else 7.787 * t + 16 / 116 for t in (x, y, z))
    return 116 * y - 16, 500 * (x - y), 200 * (y - z)


def contrast(one, two):
    """Độ tương phản theo WCAG, từ 1 tới 21."""
    shine = [0.2126 * r + 0.7152 * g + 0.0722 * b for r, g, b in ([c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4 for c in rgb(x)] for x in (one, two))]
    return (max(shine) + 0.05) / (min(shine) + 0.05)


NAMES = {"primary": "màu chính", "secondary": "màu phụ", "accent": "màu thứ ba", "highlight": "màu tô", "ink": "màu chữ", "axis": "màu trục", "muted": "nét phụ", "grid": "lưới", "canvas": "nền"}


def gaps(data, looks):
    """Chỗ lệch của theme các kiểu sách. Trả [{id, title, why, rows: [[theme, chi tiết]]}]; nhóm trống thì bỏ."""
    books = [t for t in data["themes"] if t["kind"] == "book"]
    first = {t["id"]: looks[t["id"]][t["variants"][0]]["measure"] for t in books if t["variants"][0] in looks.get(t["id"], {})}
    found = {k: [] for k in ("trung", "nhat", "net", "chuong", "thieu", "bang", "hinh", "vien")}
    for t in books:
        if lost := [NAMES[c] for c in COLORS if c != "canvas" and f"color.{c}" not in t["tokens"]]:
            found["thieu"].append([t["id"], ", ".join(lost)])
        m = first.get(t["id"])
        if not m:
            continue
        close = [f"{NAMES[a]} và {NAMES[b]}" for i, a in enumerate(COLORS[:3]) for b in COLORS[i + 1:3] if math.dist(lab(m[a]), lab(m[b])) < 15]
        if close:
            found["trung"].append([t["id"], "; ".join(close)])
        pale = [f"{NAMES[c]} {math.floor(contrast(m[c], m['canvas']) * 10) / 10}" for c in COLORS[:3] if contrast(m[c], m["canvas"]) < 3]
        if pale:
            found["nhat"].append([t["id"], ", ".join(pale)])
        if float(m["line.normal"]) >= float(m["line.thick"]):
            found["net"].append([t["id"], f"cùng {m['line.thick']} pt" if m["line.normal"] == m["line.thick"] else f"thường {m['line.normal']} pt, đậm {m['line.thick']} pt"])
        if t["source"] == "chapter" and len(looks[t["id"]]) == 1:
            found["chuong"].append([t["id"], f"{CHAPTERS} chương đầu cùng một bảng màu hình"])
    for key, family in (("bang", "Bảng"), ("hinh", "Hình học")):
        found[key] = [[t["id"], ""] for t in books if not t["families"][family]]
    if not any("draw=" in r.get(k, "") for r in (t["roles"] for t in data["themes"] if t["id"] == "default") for k in ("area", "bar")):
        for t in data["themes"]:   # bar lấy màu chữ của tài liệu, nền tối thì viền chìm
            m = looks.get(t["id"], {}).get("default", {}).get("measure")
            if m and t["kind"] == "shared" and contrast("000000", m["canvas"]) < 3:
                found["vien"].append([t["id"], f"màu tô chỉ hơn nền {contrast(m['highlight'], m['canvas']):.1f} lần"])
    about = {
        "trung": ("Hai màu khó phân biệt", "Hai đường trên cùng một hình nhìn như một màu. Cách sửa: chọn màu khác trong bảng màu của sách, hoặc cho một đường nét đứt."),
        "nhat": ("Màu nhạt trên nền", "Độ tương phản dưới 3 lần: nét mảnh và chữ nhỏ cùng màu này khó đọc khi in. Số ghi là độ tương phản."),
        "net": ("Nét thường không mảnh hơn nét đậm", "Đường cong không nổi hơn trục và cạnh."),
        "chuong": ("Sách đổi màu theo chương, hình thì không", "Có thể là chủ ý của thiết kế gốc; cần thì nối màu chính với màu chương."),
        "thieu": ("Màu chưa nối với sách", "Phần này đang lấy màu cố định của theme gốc, không đổi theo sách."),
        "bang": ("Bảng biến thiên còn nét mặc định", "Chưa khai vai trò table.* nào: bảng chỉ đổi màu, khung và mũi tên giống nhau ở mọi sách."),
        "hinh": ("Hình học còn nét mặc định", "Chưa khai vai trò geo.* nào: đường tròn vẽ như đồ thị, dấu góc vẽ như cạnh."),
        "vien": ("Cột biểu đồ chìm trên nền tối", "Theme gốc không khai màu viền cho vai trò bar, nên viền lấy màu đen của chữ. Cách sửa: thêm draw=tcInk cho bar ở theme gốc, rồi chọn màu tô sáng hơn."),
    }
    return [{"id": k, "title": about[k][0], "why": about[k][1], "rows": rows} for k, rows in found.items() if rows]


def arrow(theme):
    spec = theme["roles"].get("axis", "")
    return "nhọn dài (Stealth)" if "Stealth" in spec else "nhọn (stealth)" if "stealth" in spec else "mặc định của TikZ"


def page_data(data, looks):
    """Dữ liệu cho trang web: mỗi theme kèm số đo, hình và phần tự khai."""
    rows = []
    for t in data["themes"]:
        mine = looks.get(t["id"], {})
        rows.append({**{k: t.get(k) for k in ("id", "kind", "number", "short", "group", "about", "source", "depth", "still", "mode", "parent", "url", "path", "tokens", "roles")},
                     "families": [len(v) for v in t["families"].values()], "arrow": arrow(t),
                     "looks": [{"id": v, "name": variant_name(t, v), "hue": hue(mine[v]["measure"]["primary"]), **mine[v]} for v in variants(t, mine)],
                     "variants": t["variants"]})
    users = [{"title": f["title"], "roles": sum(family_of(data["table"], r) == f["title"] for r in data["parents"]),
              "users": sorted({p for r, ps in data["users"].items() if family_of(data["table"], r) == f["title"] for p in ps})} for f in data["table"]["family"]]
    return {"figures": [{k: f[k] for k in ("id", "title", "about")} for f in data["table"]["figure"]], "tokens": data["table"]["tokens"], "families": users,
            "groups": data["table"]["group"], "themes": rows, "gaps": gaps(data, looks), "sources": SOURCES, "names": NAMES, "colors": COLORS}
