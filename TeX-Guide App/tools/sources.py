"""Đọc mã nguồn hai thư viện và nội dung viết tay thành dữ liệu cho app. Không cần TeX."""
import html
import json
import os
import re
import subprocess
import sys
import tomllib
from pathlib import Path
from urllib.parse import quote

APP = Path(__file__).resolve().parent.parent
ROOT = APP.parent
COMPUTE, STYLE, CONTENT = ROOT / "TeX-Compute Library", ROOT / "TeX-Style Library", APP / "content"
sys.path[:0] = [str(STYLE / "tools"), str(ROOT / "scripts")]
import check as style_check  # noqa: E402
import options as style_options  # noqa: E402
import draw_atlas  # noqa: E402  đặc tả và cách ghép lệnh của bộ hình Atlas

TYPES = {"int": "số nguyên", "nonneg": "số không âm", "rat": "phân số", "real": "số thực", "bool": "true, false", "text": "chữ",
         "expr": "biểu thức", "choice": "chọn một", "id": "tên", "point": "điểm", "macro": "macro", "ref": "tên.trường",
         "obj": "đối tượng", "obj<Point>": "điểm", "obj<Line>": "đường thẳng", "obj<Circle>": "đường tròn", "obj<Triangle>": "tam giác"}
KIND = {"university": "Đại học", "school": "Phổ thông", "exam": "Đề thi", "solution": "Lời giải", "topic": "Chuyên đề", "notebook": "Ghi chép"}


class Problem(Exception):
    """Lỗi nội dung: thông báo đủ để sửa ngay."""


def load(path):
    return tomllib.loads(path.read_text(encoding="utf-8"))


GUIDE = load(CONTENT / "guide.toml")
KEYS = load(COMPUTE / "keys.toml")["keys"]
NOTES = load(CONTENT / "compute" / "notes.toml")


def type_name(kind):
    if m := re.fullmatch(r"(list|map|matrix)<(.+)>", kind):
        return {"list": "danh sách ", "map": "bảng ghép ", "matrix": "ma trận "}[m[1]] + type_name(m[2])
    return TYPES.get(kind, kind)


# --- liên kết về mã nguồn -------------------------------------------------------------------------

def commit():
    if sha := os.environ.get("GITHUB_SHA"):
        return sha
    return subprocess.run(["git", "rev-parse", "HEAD"], cwd=ROOT, capture_output=True, text=True, check=True).stdout.strip()


REPO = os.environ.get("GITHUB_REPOSITORY", "ducquanghuy51-art/TeX-Packages-v3")
SHA = commit()


def line_of(path, find):
    """Dòng duy nhất bắt đầu bằng `find` (bỏ khoảng trắng đầu dòng)."""
    full = ROOT / path
    if not full.is_file():
        raise Problem(f"không có tệp {path}")
    hits = [i for i, x in enumerate(full.read_text(encoding="utf-8").splitlines(), 1) if x.strip().startswith(find)]
    if not hits:
        raise Problem(f"{path}: không có dòng bắt đầu bằng '{find}'")
    return hits[0]


def source_url(path, find=""):
    full = ROOT / path
    if not full.exists():
        raise Problem(f"không có {path}")
    kind = "tree" if full.is_dir() else "blob"
    return f"https://github.com/{REPO}/{kind}/{SHA}/{quote(path)}" + (f"#L{line_of(path, find)}" if find else "")


def git_show(ref, path):
    done = subprocess.run(["git", "show", f"{ref}:{path}"], cwd=ROOT, capture_output=True, text=True)
    return done.stdout if done.returncode == 0 else ""


VERDICTS = json.loads(git_show("origin/ci-report", "previews/main/verdicts.json") or "{}")


# --- gói tính toán --------------------------------------------------------------------------------

def packages():
    """{tên gói: (thư mục, package.toml)}, trừ lõi."""
    found = {}
    for path in sorted(COMPUTE.glob("*/package.toml")):
        data = load(path)
        if "objects" in data:
            found[data["name"]] = (path.parent.name, data)
    return found


def parse_examples(text, name=""):
    """Tệp ví dụ: '%# Đối_tượng | giới thiệu', '%! Đối_tượng: tiêu đề', '%> ghi chú', rồi mã TeX.
    Dòng '%=' mở cách viết thứ hai: các lệnh thay cho lệnh tương ứng ở trên, đối tượng ghi thẳng bằng giá trị."""
    intros, examples, current = {}, [], None
    for number, line in enumerate(text.splitlines(), 1):
        if m := re.match(r"%# (\w+) \| (.+)", line):
            intros[m[1]], current = m[2], None
        elif m := re.match(r"%! (\w+): (.+)", line):
            current = {"object": m[1], "title": m[2], "note": "", "code": [], "direct": []}
            examples.append(current)
            part = "code"
        elif m := re.match(r"%> (.+)", line):
            current["note"] = m[1]
        elif (m := re.fullmatch(r"%\* cả trang(?: \| (\d+))?", line)) and current is not None:   # lệnh tự mở trang: ảnh là trang có nội dung thứ mấy
            current["whole"] = int(m[1] or 1)
        elif (m := re.match(r"%\* chỉ mã \| (.+)", line)) and current is not None:   # không dựng hình được, kèm lý do
            current["still"] = m[1]
        elif line == "%=" and current is not None:
            part = "direct"
        elif current is not None:
            current[part].append(line)
        elif line.strip():
            raise Problem(f"{name}:{number}: mã nằm ngoài ví dụ")
    for x in examples:
        x["code"], x["direct"] = ("\n".join(x[k]).strip() for k in ("code", "direct"))
    return intros, examples


def calls(code, prefix, verb):
    """[(đối tượng, id)] của mọi lệnh \\<prefix><verb><Đối tượng>{id=...} trong mã."""
    return re.findall(rf"\\{prefix}{verb}([A-Za-z]+)\{{\s*id\s*=\s*([\w-]+)", code)


def options(code, command):
    """{khóa: giá trị} của lần gọi đầu \\<command>{...}; giá trị giữ nguyên ngoặc."""
    start = code.find(f"\\{command}{{")
    if start < 0:
        return {}
    parts, depth = [""], 0
    for char in code[start + len(command) + 2:]:
        depth += (char == "{") - (char == "}")
        if depth < 0:
            break
        if char == "," and not depth:
            parts.append("")
        else:
            parts[-1] += char
    pairs = (x.partition("=") for x in parts)
    return {k.strip(): re.sub(r"\s+", " ", v.strip()) for k, eq, v in pairs if eq}


def module_code(folder, package, module, others):
    """Mã liên quan tới một đối tượng, bỏ chú thích: bộ giải, lệnh vẽ và các tệp dùng chung của gói. Tệp api chỉ khai báo khóa nên không tính."""
    text, skip = "", {f"{package}-api.dtx"} | {f"{package}-{lead}{x}.dtx" for x in others if x != module for lead in ("", "draw-")}
    for path in sorted((COMPUTE / folder).glob("*/*.dtx")):
        if path.parent.name in ("src", "drivers") and path.name not in skip:
            text += "\n".join(x for x in path.read_text(encoding="utf-8").splitlines() if not x.startswith("%"))
    return text


def key_is_idle(code, key):
    """Khóa được khai trong package.toml nhưng mã không đọc: không có '{ khóa }' và không nằm trong danh sách nào."""
    return not re.search(rf"[{{,]\s*{re.escape(key)}\s*[,}}]", code)


def field_is_fixed(code, field):
    """Trường chỉ được ghi một lần, bằng một chữ có sẵn: không phụ thuộc đề bài."""
    puts = re.findall(rf"\\tc_object_put:n(\w)\s*\{{\s*{re.escape(field)}\s*\}}\s*\{{([^{{}}#]*)\}}", code)
    return len(re.findall(rf"\{{\s*{re.escape(field)}\s*\}}", code)) == 1 and len(puts) == 1 and puts[0][0] == "n"


def scenes(package, prefix, name, codes):
    """Hình của bộ Atlas cho một đối tượng, bỏ hình trùng với ví dụ; 'passed' lấy từ lần chấm gần nhất trên main."""
    squeeze = lambda text: re.sub(r"[\s{}]+", "", text)  # noqa: E731
    shown, rows = [squeeze(c) for c in codes], []
    for pkg, pre, obj, sheet, _, listed in draw_atlas.commands():
        if (pkg, obj) != (package, name):
            continue
        for number, scene in enumerate(listed):
            if any(squeeze(scene[1]) in c for c in shown) and len(scene) < 4:
                continue
            lines, draw = draw_atlas.tex_code(pre, obj, "h", scene)
            mark = VERDICTS.get(f"{sheet}-{chr(65 + number)}", {}).get("status")
            rows.append({"key": f"{name}-hinh-{number}", "title": scene[0], "code": "\n".join([*lines, draw]), "solve": lines, "draw": draw,
                         "passed": mark == "DAT"})
    return rows


def key_rows(package, name, spec, codes, code, prefix, twins=()):
    notes = NOTES.get(package, {}).get(name, {})
    rows, given, plain = [], {}, {}
    for found, listed in ((given, codes), (plain, twins)):
        for source in reversed(listed):
            found |= options(source, f"{prefix}Solve{name}") | options(source, f"{prefix}Draw{name}")
    groups = (("Draw" if spec.get("only") == "draw" else "Solve", spec["input"] + spec["solve"]["keys"]), ("Draw", spec.get("draw", {}).get("keys", [])))
    for command, keys in groups:
        for key in keys:
            bare = key.rstrip("!?")
            info, own = KEYS[bare], spec.get("own", ())   # khóa trong own do gói tự đọc, không theo kiểu chung
            values = notes.get("choices", {}).get(bare) or spec.get("choices", {}).get(bare) or (list(spec["forms"]) if spec.get("by") == bare else None) or (None if bare in own else info.get("choices"))
            rows.append({"key": bare, "need": key.endswith("!"), "command": command, "type": type_name("text" if bare in own and not values and info["type"] in ("choice", "choice-list") else info["type"]),
                         "values": values, "default": notes.get("defaults", {}).get(bare) or (None if bare in own else info.get("default")), "example": notes.get("examples", {}).get(bare) or given.get(bare) or info.get("example"),
                         "direct": plain[bare] if plain.get(bare, given.get(bare)) != given.get(bare) else None,
                         "idle": key_is_idle(code, bare),
                         "about": notes.get("keys", {}).get(bare) or info["meaning"]})
    return rows


def compute_object(package, folder, data, name, intro, examples):
    spec, fields = data["objects"][name], NOTES.get(package, {}).get(name, {}).get("fields", {})
    module = f"TeX-Compute Library/{folder}/src/{package}-{spec['module']}.dtx"
    driver = f"TeX-Compute Library/{folder}/drivers/{package}-draw-{spec['module']}.dtx"
    if missing := [f for f in spec["solve"]["fields"] if f not in fields]:
        raise Problem(f"notes.toml thiếu nghĩa của trường {package}.{name}: {', '.join(missing)}")
    others = [x["module"] for x in data["objects"].values()]
    code, more = module_code(folder, package, spec["module"], others), scenes(package, data["prefix"], name, [x["code"] for x in examples])
    codes = [x["code"] for x in examples + more]
    return {"name": name, "meaning": spec["meaning"], "intro": intro, "draw": "draw" in spec, "solve": spec.get("only") != "draw", "keys": key_rows(package, name, spec, codes, code, data["prefix"], [x["direct"] for x in examples]),
            "fields": [{"name": f, "type": type_name(t), "about": fields[f], "fixed": field_is_fixed(code, f)} for f, t in spec["solve"]["fields"].items()],
            "examples": examples, "scenes": more,
            "sources": [{"label": Path(p).name, "url": source_url(p)} for p in (module, driver) if (ROOT / p).is_file()]}


def compute_package(package):
    """Dữ liệu đầy đủ của một gói đã đưa vào app; thiếu lời giới thiệu hay ví dụ thì báo lỗi."""
    folder, data = packages()[package]
    path = CONTENT / "compute" / f"{package}.tex"
    intros, examples = parse_examples(path.read_text(encoding="utf-8"), path.name)
    if odd := (set(intros) | {x["object"] for x in examples}) - set(data["objects"]):
        raise Problem(f"{path.name}: đối tượng lạ {', '.join(sorted(odd))}")
    objects = []
    for name in data["objects"]:
        own = [x for x in examples if x["object"] == name]
        if name not in intros or not own:
            raise Problem(f"{path.name}: {name} thiếu lời giới thiệu hoặc ví dụ")
        for i, x in enumerate(own):
            x["key"] = f"{name}-{i}"
            x["ids"] = [y for o, y in calls(x["code"], data["prefix"], "Solve") if o == name]
            x["twins"] = {y: list(data["objects"][o]["solve"]["fields"]) for o, y in calls(x["direct"], data["prefix"], "Solve")}
            if odd := set(x["twins"]) - {y for _, y in calls(x["code"], data["prefix"], "Solve")}:
                raise Problem(f"{path.name}: ví dụ '{x['title']}': cách viết thứ hai có id lạ {', '.join(sorted(odd))}")
            x["draws"] = re.findall(r"(?s)\\begin\{TCFigure\}.*?\\end\{TCFigure\}", x["code"]) or re.findall(
                rf"\\{data['prefix']}Draw\w+\{{(?:[^{{}}]|\{{(?:[^{{}}]|\{{[^{{}}]*\}})*\}})*\}}", x["code"])
            if not x["ids"] and data["objects"][name].get("only") != "draw":
                raise Problem(f"{path.name}: ví dụ '{x['title']}' không gọi \\{data['prefix']}Solve{name}")
        objects.append(compute_object(package, folder, data, name, intros[name], own))
    return {"name": package, "prefix": data["prefix"], "meaning": data["meaning"], "objects": objects}


def compute_index():
    found, order = packages(), GUIDE["compute"]
    listed = [n for n in order if n in found] + [n for n in found if n not in order]
    return [{"name": n, "prefix": d["prefix"], "meaning": d["meaning"], "short": GUIDE["short"].get(n, d["meaning"]), "ready": n in order,
             "objects": [{"name": o, "meaning": s["meaning"]} for o, s in d["objects"].items()]} for n in listed for d in [found[n][1]]]


def compute_themes():
    """Theme của hình; class-sync lấy màu từ lớp tài liệu nên không có hình riêng."""
    return [x for x in load(COMPUTE / "core" / "package.toml")["themes"] if x != "class-sync"]


# --- gói style ------------------------------------------------------------------------------------

def styles():
    return {root.name: (root, style_check.load_manifest(root)) for root in style_check.discover(STYLE)}


def style_card(style, root, manifest):
    kind = style.split("-")[0]
    return {"id": style, "number": manifest["number"], "group": KIND[kind], "meaning": manifest["meaning"],
            "themes": manifest.get("theme", {}).get("names") or ["default"]}


CONTRACT = load(STYLE / "contract.toml")
LEVELS = {"core": "Sách", "exam": "Đề thi", "notebook": "Sổ ghi chép"}


def value_type(spec):
    return {"kind": TYPES.get(spec["type"], {"label": "nhãn", "number": "số, auto hoặc none", "dim": "độ dài", "ratio": "số từ 0.1 đến dưới 1"}.get(spec["type"], spec["type"])),
            "values": spec.get("values"), "default": spec.get("default")}


def option_rows(root, manifest):
    """Tùy chọn chung và giá trị mà gói khai bằng \\BookPackageOptions."""
    table = style_options.declared(root, manifest) or {}
    return [{"key": k, "values": v, "about": CONTRACT["options"][k].get("about", "")} for k, v in table.items()]


def bracket_options(code, command):
    """Mọi cặp (khóa, giá trị) trong [...] của \\<command>[...] hay \\begin{<command>}[...]; khóa không có giá trị là true."""
    pairs = []
    for m in re.finditer(rf"\\(?:begin\{{{command}\}}|{command}(?![A-Za-z]))\[", code):
        parts, depth = [""], 0
        for char in code[m.end():]:
            depth += (char == "{") - (char == "}")
            if char == "]" and not depth:
                break
            if char == "," and not depth:
                parts.append("")
            else:
                parts[-1] += char
        pairs += [(k.strip(), v.strip() if eq else "true") for k, eq, v in (x.partition("=") for x in parts)]
    return pairs


def book_commands():
    """Các lệnh Book*: hợp đồng lấy từ contract.toml, ví dụ từ content/book/commands.tex. Khóa hay giá trị chưa có hình là lỗi."""
    path = CONTENT / "book" / "commands.tex"
    intros, examples = parse_examples(path.read_text(encoding="utf-8"), path.name)
    if odd := set(CONTRACT["component"]) ^ {x["object"] for x in examples} | set(CONTRACT["component"]) ^ set(intros):
        raise Problem(f"{path.name}: mỗi lệnh Book* cần một lời giới thiệu và ít nhất một ví dụ; xem lại {', '.join(sorted(odd))}")
    rows, problems = [], []
    for name, spec in CONTRACT["component"].items():
        own, keys = [x for x in examples if x["object"] == name], spec.get("keys", {})
        problems += [f"ví dụ “{x['title']}” của {name} không dùng {spec['command']}" for x in own if spec["command"] not in x["code"]]
        shown = [pair for x in own for pair in bracket_options(x["code"], spec["command"])]
        problems += [f"{name}: hợp đồng không có khóa {k}" for k in sorted({k for k, _ in shown} - set(keys))]
        for key, v in keys.items():
            wanted = [x for x in (v["values"] if v["type"] == "choice" else ["true"] if v["type"] == "bool" else [None]) if x is None or x != v.get("default")]
            problems += [f"{name}: chưa có hình cho {key}={x or '...'}" for x in wanted if not any(k == key and x in (None, got) for k, got in shown)]
        rows.append({"id": name, "command": spec["command"], "about": spec["about"], "intro": intros[name], "level": LEVELS[spec["level"]],
                     "environment": spec["form"] in ("environment", "body"),
                     "examples": [{"key": f"{name}-{i}" if i else name, **{k: x[k] for k in ("title", "note", "code", "whole") if k in x}} for i, x in enumerate(own)],
                     "keys": [{"key": k, "about": v.get("about", ""), **value_type(v)} for k, v in keys.items()]})
    if problems:
        raise Problem("\n".join(f"{path.name}: {p}" for p in problems))
    return rows


# --- lệnh riêng của từng kiểu sách ------------------------------------------------------------------

def own_rows(text, name):
    """Tệp lệnh riêng: '%@ nhóm', '%# tên | nghĩa', '%- đối số | nghĩa', '%- khóa= | giá trị | mặc định | nghĩa', '%- = tên | khóa=mặc định khác' (chép khóa), '%- ~ khóa | lý do' (khóa cố ý không ghi),
    rồi ví dụ như parse_examples. Tên không có ví dụ riêng là lệnh con của tên đứng trước. Trả [{group, name, about, args, keys}], [ví dụ]."""
    rows, rest, group = [], [], ""
    for number, line in enumerate(text.splitlines(), 1):
        if m := re.match(r"%@ (.+)", line):
            group = m[1]
        elif m := re.match(r"%# (\w+) \| (.+)", line):
            rows.append({"group": group, "name": m[1], "about": m[2], "args": [], "keys": [], "skip": set()})
            rest.append(line)
        elif m := re.match(r"%- = (\w+)(?: \| (.+))?", line):
            twin = next((r for r in rows if r["name"] == m[1]), None)
            if twin is None:
                raise Problem(f"{name}:{number}: chưa có {m[1]} để chép khóa")
            other = dict(x.split("=") for x in (m[2] or "").split(", ") if x)
            rows[-1]["keys"] += [{**k, "copied": True, "default": other.get(k["key"], k["default"])} for k in twin["keys"]]
        elif m := re.match(r"%- ~ ([\w, -]+) \| .+", line):
            rows[-1]["skip"] |= set(m[1].split(", "))
        elif line.startswith("%- "):
            what, *parts = [x.strip() for x in line[3:].split(" | ")]   # đối số không có mặc định thì ghi –
            if not rows or len(parts) not in (1, 3) or (what.endswith("=") and len(parts) != 3):
                raise Problem(f"{name}:{number}: dòng '%-' sai dạng")
            values = [v.strip() for v in parts[0].split(",")] if len(parts) == 3 and "," in parts[0] else []
            row = {"about": parts[-1], "values": values, "default": parts[1] if len(parts) == 3 else ""}
            if what.endswith("="):
                rows[-1]["keys"].append({"key": what[:-1], **row, "kind": "" if values else parts[0]})
            else:
                rows[-1]["args"].append({"arg": what, **row})
        else:
            rest.append(line)
    return rows, parse_examples("\n".join(rest), name)[1]


def balanced(text, start):
    """Phần nằm trong cặp ngoặc nhọn mở ngay trước vị trí start."""
    depth = 1
    for i in range(start, len(text)):
        depth += (text[i] == "{") - (text[i] == "}")
        if not depth:
            return text[start:i]
    return text[start:]


def signature(code, name, environment):
    """(số đối số bắt buộc, số đối số tùy chọn, có dấu * không) của một định nghĩa; không tìm thấy thì None."""
    head = rf"\\(?:NewDocumentEnvironment|NewTColorBox)\s*\{{\s*{name}\s*\}}" if environment else rf"\\NewDocumentCommand\s*\{{?\s*\\{name}\s*\}}?"
    if m := re.search(head + r"\s*\{", code):
        kinds, depth = "", 0
        for char in balanced(code, m.end()):   # bỏ giá trị mặc định trong ngoặc
            depth += (char == "{") - (char == "}")
            kinds += char if not depth and char != "}" else ""
        kinds = re.sub(r"[+!\s]", "", kinds)
        return len(re.findall("[mbg]", kinds)) - (kinds.endswith("b")), len(re.findall("[oO]", kinds)), "s" in kinds
    head = rf"\\(?:newenvironment\*?|newtcolorbox)\{{{name}\}}" if environment else rf"\\(?:newcommand|providecommand|DeclareRobustCommand)\*?\s*\{{?\\{name}(?![A-Za-z@])\}}?"
    if m := re.search(rf"\\newcommand\*?\{{?\\{name}\}}?\{{\\@ifstar\{{\\([\w@]+)((?:\{{\w*\}})*)\}}", code):   # dạng có sao gọi lệnh trong
        return signature(code, m[1], False)[0] - m[2].count("{"), 0, True
    if m := re.search(head + r"(?:\[(\d)\](\[)?)?", code):
        found = int(m[1] or 0) - bool(m[2]), int(bool(m[2]))
        if environment and (tail := re.search(r"\\([A-Za-z@]+)\}\s*\{", code[m.end():m.end() + 1500])):   # phần mở đầu gọi một lệnh đọc tiếp đối số
            more = re.search(rf"\\newcommand\*?\{{?\\{tail[1]}\}}?\[(\d)\]\{{", code)
            found = found[0] + int(more[1] if more else 0), found[1]
        return *found, False
    if m := re.search(rf"\\cs_\w+:Npn\s*\\{name}(?![A-Za-z@])((?:\s*#+\d)*)", code):
        return len(re.findall(r"#+\d", m[1])), 0, False
    if re.search(rf"\\DeclarePairedDelimiter\\{name}(?![A-Za-z@])", code):
        return 1, 1, True
    if re.search(rf"\\newtheorem\{{{name}\}}", code):
        return 0, 1, False
    return (0, 0, False) if re.search(rf"\\newlist\s*\{{\s*{name}\s*\}}|\\def\\{name}(?=\{{)", code) else None


def key_families(code):
    """[tập khóa] mỗi họ khóa của \\pgfkeys (viết đủ đường dẫn hoặc qua .cd) và của \\keys_define:nn."""
    found, kinds = {}, r"/\.(?:store in|code|is choice|is if)"

    def add(path, keys):
        found.setdefault(path.strip("/").rsplit("/", 1)[-1], set()).update(keys)

    for family, key in re.findall(r"/([\w-]+)/([\w-]+)" + kinds, code) + re.findall(r"\\define@key\{(\w+)\}\{(\w+)\}", code):
        add(family, [key])
    for m in re.finditer(r"\\pgf(?:keys\{/([\w/]+)(?:/\.cd|/\.is family,/[\w/]+|),|qkeys\{/([\w/]+)\}\{)", code):
        add(m[1] or m[2], re.findall(r"(?:^|[,\s])([\w-]+)" + kinds, balanced(code, m.end())))
    for m in re.finditer(r"\\keys_define:nn\s*\{\s*([\w/ -]+?)\s*\}\s*\{", code):
        found.setdefault(m[1], set()).update(re.findall(r"(?<![\w/-])(?<!/ )([\w-]+)\s*\.(?!value|initial|default|groups)\w+:", balanced(code, m.end())))
    return [keys - {"unknown"} for keys in found.values()]


def own_commands(style, root, manifest):
    """Lệnh riêng của một kiểu, theo content/book/styles/<kiểu>.tex; chưa có tệp thì None. Mọi điều ghi trong tệp đều đối chiếu với src/."""
    path = CONTENT / "book" / "styles" / f"{style}.tex"
    if not path.is_file():
        return None
    rows, examples = own_rows(path.read_text(encoding="utf-8"), path.name)
    code = "\n".join(p.read_text(encoding="utf-8") for p in sorted((root / "src").rglob("*")) if p.suffix in (".sty", ".tex", ".def"))
    table = json.loads((root / "docs" / "api-map.json").read_text(encoding="utf-8"))
    public = {n for kind in ("commands", "environments") for n in table[kind] if n.startswith(manifest["prefix"]) and n != "small"}   # \small của LaTeX trùng tiền tố sm
    names, problems, items = [r["name"] for r in rows], [], []
    if lost := public - set(names):
        problems.append(f"chưa giới thiệu {', '.join(sorted(lost))}")
    if twice := {n for n in names if names.count(n) > 1}:
        problems.append(f"ghi hai lần {', '.join(sorted(twice))}")
    families = key_families(code)
    for row in rows:
        name, keys = row["name"], {k["key"] for k in row["keys"]}
        row["environment"] = name in table["environments"]
        own = [x for x in examples if x["object"] == name]
        if own:
            items.append({"id": name, "group": row.pop("group"), "names": [row], "examples": own})
        elif items:
            row.pop("group")
            items[-1]["names"].append(row)
        shown = "\n".join(x["code"] for x in items[-1]["examples"]) if items else ""
        used = rf"\\begin\{{{name}\}}" if row["environment"] else rf"\\{name}(?![A-Za-z])"
        if not re.search(used, shown):
            problems.append(f"{name}: chưa có ví dụ")
        if name not in public and not re.search(rf"\\{name}(?![A-Za-z@])", code):
            problems.append(f"{name}: không có trong mã nguồn")
        args = [a["arg"] for a in row["args"]]
        found = (sum(a[0] == "{" for a in args), sum(a[0] == "[" for a in args), "*" in args)
        real = signature(code, name, row["environment"])
        if real is None and name in public:
            problems.append(f"{name}: không đọc được định nghĩa để đối chiếu đối số")
        elif real and real != found:
            problems.append(f"{name}: ghi {found} đối số (bắt buộc, tùy chọn, dấu sao), trong mã là {real}")
        if keys and not (family := min((f for f in families if keys <= f), key=len, default=None)):
            problems.append(f"{name}: khóa không có trong mã: {', '.join(sorted(keys))}")
        elif keys and (lost := family - {k["key"] for r in rows for k in r["keys"]} - set().union(*(r["skip"] for r in rows))):
            problems.append(f"{name}: chưa ghi khóa {', '.join(sorted(lost))}")
        for k in row["keys"]:
            if k.pop("copied", False):   # đã có hình ở lệnh được chép
                continue
            wanted = [v for v in k["values"] if v != k["default"]] or [None]
            for v in wanted:
                if not re.search(rf"[\[{{,\s]{k['key']}{'' if k['kind'] == 'không cần giá trị' else '='}{re.escape(v) if v else ''}", shown):
                    problems.append(f"{name}: chưa có hình cho {k['key']}={v or '...'}")
        for a in row["args"]:
            problems += [f"{name}: chưa có hình cho {v}" for v in a["values"] if not {f"{{{v}}}", f"[{v}]"} & set(re.findall(r"\{[^{}]*\}|\[[^\[\]]*\]", shown)) and v != a["default"]]
        row["sign"] = (f"\\begin{{{name}}}" if row["environment"] else f"\\{name}") + "".join(args)
    if problems:
        raise Problem("\n".join(f"{path.name}: {p}" for p in problems))
    for row in rows:
        del row["skip"]
    for item in items:
        for i, x in enumerate(item["examples"]):
            x["key"] = f"{item['id']}-{i}"
            del x["object"], x["direct"]
    return items


def own_compare(pages, table, native):
    """Bảng đối chiếu lệnh riêng theo nhu cầu (content/book/compare.toml). pages là {kiểu: trang đã có own}; native là {kiểu: số lệnh Book* gói tự vẽ}.
    Trả {styles, topics}: mỗi nhu cầu có cells {kiểu: [{name, item, sign, about, more}]}, more là các lệnh con đi theo."""
    places = {name: topic["id"] for topic in table["topic"] for name in topic["commands"].split()}
    listed = [name for topic in table["topic"] for name in topic["commands"].split()]
    problems = [f"{n} ghi hai lần" for n in sorted({n for n in listed if listed.count(n) > 1})]
    cells, known = {topic["id"]: {} for topic in table["topic"]}, set()
    if len(cells) < len(table["topic"]):
        problems.append("hai nhu cầu trùng id")
    for style, page in pages.items():
        for item in page["own"] or []:
            now = None
            for i, row in enumerate(item["names"]):
                known.add(row["name"])
                if row["name"] in places:
                    now = {"name": row["name"], "item": item["id"], "sign": row["sign"], "about": row["about"], "more": []}
                    cells[places[row["name"]]].setdefault(style, []).append(now)
                elif now:
                    now["more"].append({"name": row["name"], "about": row["about"]})
                elif not i:
                    problems.append(f"{row['name']} ({style}) chưa thuộc nhu cầu nào")
    problems += [f"không có lệnh {n}" for n in sorted(set(listed) - known)]
    problems += [f"{topic['id']}: hợp đồng không có lệnh chung {b}" for topic in table["topic"] for b in topic.get("book", []) if b not in CONTRACT["component"]]
    problems += [f"[short]: không có kiểu {s}" for s in sorted(set(table["short"]) - set(pages))]
    if problems:
        raise Problem("\n".join(f"compare.toml: {p}" for p in problems))
    groups = list(dict.fromkeys(page["group"] for page in pages.values()))
    rows = []
    for style, page in sorted(pages.items(), key=lambda x: (groups.index(x[1]["group"]), x[1]["number"])):
        names, mine = [n for x in page["own"] or [] for n in x["names"]], [t for t, c in cells.items() if style in c]
        rows.append({"id": style, "number": page["number"], "short": table["short"].get(style, page["meaning"]), "group": page["group"], "listed": page["own"] is not None,
                     "commands": sum(not n["environment"] for n in names), "environments": sum(n["environment"] for n in names), "keys": sum(len(n["keys"]) for n in names),
                     "topics": len(mine), "alone": sum(len(cells[t]) == 1 for t in mine), "themes": len(page["themes"]), "native": native[style]})
    return {"styles": rows, "topics": [{"id": t["id"], "area": t["area"], "title": t["title"], "book": t.get("book", []), "keep": t.get("keep", ""), "cells": cells[t["id"]]} for t in table["topic"]]}


def markdown_page(path):
    """Tệp Markdown của kho thành HTML; liên kết tương đối trỏ về GitHub."""
    import markdown
    text = re.sub(r"\A# .+\n", "", path.read_text(encoding="utf-8"))
    page = markdown.markdown(text, extensions=["tables", "fenced_code"])

    def link(m):
        target, _, anchor = html.unescape(m[1]).partition("#")
        if re.match(r"\w+:", target) or not target:
            return m[0]
        full = Path(os.path.normpath(path.parent / target))
        return f'href="{source_url(full.relative_to(ROOT).as_posix())}{"#" + anchor if anchor else ""}"'

    page = re.sub(r'href="([^"]+)"', link, page)
    return re.sub(r'<pre><code class="language-latex">(.*?)</code></pre>', r'<pre class="tex">\1</pre>', page, flags=re.S)


# --- bài viết và demo -----------------------------------------------------------------------------

def code_between(path, start, stop):
    lines, first = (ROOT / path).read_text(encoding="utf-8").splitlines(), line_of(path, start)
    for last in range(first, len(lines)):
        if lines[last].strip().startswith(stop.strip()):
            return first, last, "\n".join(lines[first - 1:last]).rstrip()
    raise Problem(f"{path}: không có '{stop}' sau '{start}'")


def attributes(text):
    return {k: html.unescape(v) for k, v in re.findall(r'(\w+)="([^"]*)"', text)}


def article(name):
    """Bài viết tay. <src> thành liên kết đúng dòng, <code-from> chép nguyên mã nguồn, <example> do app dựng."""
    text = (CONTENT / "pages" / f"{name}.html").read_text(encoding="utf-8")
    meta = dict(re.findall(r"<!-- (title|area|group): (.+?) -->", text))

    def link(m):
        a = attributes(m[1])
        return f'<a class="src" href="{source_url(a["path"], a.get("find", ""))}">{m[2]}</a>'

    def excerpt(m):
        a = attributes(m[1])
        first, last, code = code_between(a["path"], a["from"], a["to"])
        url = source_url(a["path"]) + f"#L{first}-L{last}"
        return (f'<figure class="excerpt"><figcaption><a class="src" href="{url}">{Path(a["path"]).name}, dòng {first} đến {last}</a>'
                f'</figcaption><pre class="tex">{html.escape(code, quote=False)}</pre></figure>')

    body = re.sub(r"<!--.*?-->\s*", "", text)
    body = re.sub(r"<src ([^>]*)>(.*?)</src>", link, body)
    body = re.sub(r"<code-from (.*?)></code-from>", excerpt, body)
    for ref in re.findall(r'<example ref="([^"]+)"', body):
        package, _, name_ = ref.partition("/")
        if package not in GUIDE["compute"] or name_ not in packages()[package][1]["objects"]:
            raise Problem(f"{name}.html: ví dụ {ref} chưa có trong app")
    return {"id": name, "title": meta["title"], "area": meta["area"], "group": meta.get("group", ""), "body": body}


PLAIN_MODE = (r"\newif\ifteacher \teacherfalse", r"\newif\ifteacher \teachertrue")   # công tắc bản giáo viên khi không dùng tsbook


def demo(name):
    text = (CONTENT / "demos" / f"{name}.tex").read_text(encoding="utf-8")
    meta = dict(re.findall(r"^% (title|about|uses): (.+)$", text, re.M))
    source = re.sub(r"\A(?:% (?:title|about|uses): .+\n)+", "", text)
    if not (plain := "{tsbook}" not in source) and "style=none,mode=student" not in source:
        raise Problem(f"{name}.tex phải có [style=none,mode=student]")
    modes = ["student", "teacher"] if not plain or PLAIN_MODE[0] in source else ["student"]
    return {"id": name, "plain": plain, "modes": modes, "title": meta["title"], "about": meta["about"], "uses": meta["uses"].split(", "), "source": source}


# --- tình trạng dự án -----------------------------------------------------------------------------

def ci_status(ref="origin/ci-report", branch="main"):
    """Báo cáo CI gần nhất của nhánh main; không có thì trả None và app nói rõ là chưa có."""
    listed = subprocess.run(["git", "ls-tree", "-r", "--name-only", ref, f"reports/{branch}/"], cwd=ROOT, capture_output=True, text=True)
    jobs = {}
    for path in listed.stdout.split():
        text = git_show(ref, path)
        head = dict(re.findall(r"^(status|sha): (\S+)", text, re.M))
        jobs[Path(path).stem] = {**head, "text": text}
    if not jobs:
        return None
    table = {}
    for name, job in jobs.items():
        if m := re.fullmatch(r"(\w+)-(pdftex|xetex|luatex|rest)-latest", name):
            table.setdefault(m[1], {})[m[2]] = job["status"] == "success"
    found = {"sha": jobs.get("style-build", next(iter(jobs.values())))["sha"], "compute": table}
    if verdicts := git_show(ref, f"previews/{branch}/verdicts.json"):
        marks = [x["status"] for x in json.loads(verdicts).values()]
        found["atlas"] = {"good": marks.count("DAT"), "all": len(marks)}
    if m := re.search(r"T1: (\d+)/(\d+) gói xanh.*?(\d+) tài liệu · (\d+) trang", jobs.get("style-build", {}).get("text", "")):
        found["style"] = dict(zip(("good", "all", "docs", "pages"), map(int, m.groups())))
    return found


def plans():
    rows = []
    for path in sorted((ROOT / "docs" / "plans").glob("*.md")):
        text = path.read_text(encoding="utf-8")
        title = re.search(r"^# (.+)", text, re.M)[1]
        state = re.search(r"^>? ?\*{0,2}Trạng thái:\*{0,2} (.+)", text, re.M) or re.search(r"\*\*Trạng thái:\*\* ([^\n]+)", text)
        state = re.split(r" · |(?<=[a-zà-ỹ`]{2})\. ", re.sub(r"[`*]", "", state[1]))[0].rstrip(".") if state else "xem trong tệp"
        rows.append({"title": title, "state": state, "url": source_url(path.relative_to(ROOT).as_posix())})
    return rows
