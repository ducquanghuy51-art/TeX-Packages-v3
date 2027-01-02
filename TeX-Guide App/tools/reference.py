"""Phần tra mã cho nhà phát triển: đọc thẳng từ .dtx, keys.toml, contract.toml và api-map.json, không có gì gõ tay."""
import html
import json
import re

import sources
from sources import COMPUTE, KEYS, ROOT, STYLE, Problem

DEFINES = re.compile(r"\\(?:cs_new\w*:\w+|cs_set\w*:\w+|cs_gset\w*:\w+|cs_generate_from_arg_count:\w+|prg_\w+:\w+|New\w+)\s*(\\[A-Za-z_@:]+)")
KINDS = {"commands": "Lệnh", "environments": "Môi trường", "counters": "Bộ đếm", "colors": "Màu", "options": "Tùy chọn", "keys": "Khóa"}


def rel(path):
    return path.relative_to(ROOT).as_posix()


def at(path, line):
    return f"{sources.source_url(path)}#L{line}"


# --- hàm có tài liệu trong .dtx -------------------------------------------------------------------

def plain_code(text):
    """Đánh dấu của l3doc trong đoạn cú pháp thành chữ: \\cs{x} -> \\x, \\Arg{a} -> {a}, \\meta{a} -> ‹a›."""
    text = re.sub(r"\\cs\{([^{}]*)\}", r"\\\1", text)
    text = re.sub(r"\\Arg\{([^{}]*)\}", r"{‹\1›}", text)
    text = re.sub(r"\\(?:meta|oarg|marg)\{([^{}]*)\}", r"‹\1›", text)
    text = re.sub(r"\\(?:texttt|emph)\{([^{}]*)\}", r"\1", text)
    return text.replace("\\{", "{").replace("\\}", "}").replace("~~", "  ").replace("~", " ")


def prose(text):
    """Đoạn mô tả thành HTML; lệnh và mã nằm trong <code>."""
    kept = []

    def keep(code):
        kept.append(f"<code>{html.escape(code)}</code>")
        return f"\0{len(kept) - 1}\0"

    text = re.sub(r"\\cs\{([^{}]*)\}", lambda m: keep("\\" + m[1]), text)
    text = re.sub(r"\\Arg\{([^{}]*)\}", lambda m: keep("{" + m[1] + "}"), text)
    text = re.sub(r"\\meta\{([^{}]*)\}", lambda m: keep(m[1]), text)
    text = re.sub(r"\|([^|]+)\|", lambda m: keep(m[1]), text)
    text = re.sub(r"\\(?:emph|texttt|pkg)\{([^{}]*)\}", r"\1", text)
    text = re.sub(r"\$([^$]*)\$", lambda m: f"<i>{math(m[1])}</i>", html.escape(text, quote=False))
    text = text.replace("Ti\0", "Ti\0").replace("Ti<i>k</i>Z", "TikZ").replace("\\TeX{}", "TeX").replace("\\TeX\\", "TeX").replace("\\TeX", "TeX").replace("\\ ", " ").replace("~", " ")
    text = text.replace("``", "“").replace("''", "”").replace("\\&amp;", "&amp;").replace("\\_", "_").replace("\\%", "%").replace("\\#", "#")
    return re.sub("\0(\\d+)\0", lambda m: kept[int(m[1])], " ".join(text.split()))


def math(text):
    for code, sign in (("\\neq", "≠"), ("\\leq", "≤"), ("\\le", "≤"), ("\\geq", "≥"), ("\\ge", "≥"), ("\\times", "×"), ("\\cdot", "·"), ("\\ldots", "…"),
                       ("\\dots", "…"), ("\\pm", "±"), ("\\infty", "∞"), ("\\pi", "π"), ("\\to", "→"), ("\\in", "∈")):
        text = re.sub(re.escape(code) + r"(?![A-Za-z])", sign, text)
    text = re.sub(r"\\sqrt\{([^{}]*)\}", r"√(\1)", text)
    return re.sub(r"\\(?:mathrm|mathbb|text)\{([^{}]*)\}", r"\1", text)


def functions_in(path):
    """Các khối \\begin{function} của một tệp .dtx."""
    lines = path.read_text(encoding="utf-8").splitlines()
    text = [re.sub(r"^%\s?", "", x) for x in lines]
    defined = {}
    for number, line in enumerate(lines, 1):
        if not line.startswith("%") and (m := DEFINES.search(line)):
            defined.setdefault(m[1], number)
        elif m := re.match(r"\\tc_command_new:nnn \{ (\w+) \}", line):
            defined.setdefault("\\" + m[1], number)
        elif m := re.match(r"\\New(?:Expandable)?Document(Command|Environment) (?:\{ )?(\\?\w+)", line):
            defined.setdefault(m[2], number)
    title = next((m[1] for x in text if (m := re.match(r"\\(?:sub)?section\{(.+)\}\s*$", x.strip()))), path.stem)
    rows, start = [], None
    for number, line in enumerate(text):
        if line.strip().startswith("\\begin{function}"):
            start = number
        elif line.strip().startswith("\\end{function}") and start is not None:
            block = "\n".join(text[start:number])
            head = re.match(r"\s*\\begin\{function\}(?:\[([^\]]*)\])?\s*\{(.*?)\}", block, re.S)
            syntax = re.search(r"\\begin\{syntax\}(.*?)\\end\{syntax\}", block, re.S)
            if not head:
                raise Problem(f"{rel(path)}:{start + 1}: không đọc được khối function")
            names = [x.strip() for x in " ".join(head[2].split()).split(",") if x.strip()]
            body = block[(syntax or head).end():]
            rows.append({"line": start + 1, "syntax": "\n".join(x.strip() for x in plain_code(syntax[1]).strip().splitlines()) if syntax else "",
                         "expandable": "EXP" in (head[1] or "") or "pTF" in (head[1] or ""), "branches": "TF" in (head[1] or ""), "about": prose(body),
                         "names": [[n, definition(n, defined)] for n in names]})
            start = None
    return prose(title), rows


def definition(name, defined):
    base = re.sub(r"(?:TF|T|F)$", "", name)
    line = defined.get(name) or defined.get(base) or next((line for n, line in defined.items() if n.split(":")[0] == name.split(":")[0]), 0)
    if not line:
        raise Problem(f"hàm {name} có tài liệu mà không thấy định nghĩa trong cùng tệp")
    return line


def functions():
    """{mô-đun: {gói, tiêu đề, đường dẫn, hàm}} cho lõi và mọi gói."""
    found = {}
    for path in sorted(COMPUTE.glob("*/src/*.dtx")) + sorted(COMPUTE.glob("*/drivers/*.dtx")):
        title, rows = functions_in(path)
        if rows:
            url = sources.source_url(rel(path))
            found[path.stem] = {"id": path.stem, "package": "tccore" if path.parts[-3] == "core" else path.stem.split("-")[0],
                                "title": title, "file": path.name, "url": url, "functions": rows}
    return dict(sorted(found.items(), key=lambda x: (x[1]["package"] != "tccore", x[1]["package"])))


# --- khóa -----------------------------------------------------------------------------------------

def keys():
    """Mọi khóa của TeX-Compute, kèm các đối tượng dùng khóa đó."""
    users = {}
    for name, (_, manifest) in sources.packages().items():
        for thing, spec in manifest["objects"].items():
            for key in [*spec["input"], *spec["solve"]["keys"], *spec.get("draw", {}).get("keys", [])]:
                users.setdefault(key.rstrip("!"), []).append([f"{manifest['prefix']}…{thing}", f"/tinh-toan/{name}/{thing}"])
    path = rel(COMPUTE / "keys.toml")
    return [{"key": k, "type": sources.type_name(v["type"]), "about": v["meaning"], "owner": v["owner"], "default": v.get("default", ""), "values": v.get("choices", []),
             "url": sources.source_url(path, f"[keys.{k}]"), "users": users.get(k, [])} for k, v in KEYS.items()]


# --- hợp đồng Book* và bản đồ lệnh của gói style --------------------------------------------------

def renderers(path):
    """{thành phần: dòng khai cách vẽ} trong một adapter hoặc bản dự phòng."""
    found, looped = {}, []
    for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        if m := re.match(r"\\clist_map_inline:nn \{([^}]*)\}", line):
            looped = [x.strip() for x in m[1].split(",")]
        elif re.match(r"\s*\{?\s*\\BookDeclareRenderer\s*\{#1\}", line):
            found.update({x: found.get(x, number) for x in looped})
        elif m := re.match(r"\s*\\BookDeclareRenderer\s*(?:\[[^\]]*\])?\s*\{(\w+)\}", line):
            found.setdefault(m[1], number)
    return found


def contract():
    """Mỗi lệnh Book*: dòng trong hợp đồng, cách vẽ dự phòng, cách vẽ của từng gói."""
    toml, fallback = rel(STYLE / "contract.toml"), STYLE / "core" / "modules" / "tsbook-fallback.sty"
    spare, adapters = renderers(fallback), {}
    for style, (root, _) in sources.styles().items():
        declared = (root / "src" / "def" / f"tsstyle-{style}.def").read_text(encoding="utf-8")
        path = root / "src" / "modules" / (re.search(r"adapter=([\w-]+)", declared)[1] + ".sty")
        adapters[style] = {"file": path.name, "url": sources.source_url(rel(path)), "lines": renderers(path)}
    rows = [{"id": name, "command": spec["command"], "about": spec["about"], "url": sources.source_url(toml, f"[component.{name}]"),
             "fallback": at(rel(fallback), spare[name]) if name in spare else ""} for name, spec in sources.CONTRACT["component"].items()]
    silent = {k for k, v in sources.CONTRACT["component"].items() if v["form"] == "mark"}   # chỉ ghi lại, không có cách vẽ
    if lost := [x["id"] for x in rows if not x["fallback"] and x["id"] not in silent]:
        raise Problem(f"tsbook-fallback.sty: không thấy cách vẽ dự phòng của {', '.join(lost)}")
    return {"rows": rows, "adapters": adapters}


def ignored():
    """{(thành phần, khóa): [kiểu sách khai là không dùng khóa đó]}. Khóa mà mọi kiểu đều khai là do lõi lo, như resume, nên không tính."""
    said = lambda text: {m[2]: re.split(r"\s*,\s*", m[1].strip()) for m in re.finditer(r"\\BookDeclareRenderer\s*\[ignores=\{([^}]*)\}\]\s*\{(\w+)\}", text)}  # noqa: E731
    fallback, table = STYLE / "core" / "modules" / "tsbook-fallback.sty", {}
    spare, adapters = said(fallback.read_text(encoding="utf-8")), contract()["adapters"]
    for style, (root, _) in sources.styles().items():
        text = (root / "src" / "modules" / adapters[style]["file"]).read_text(encoding="utf-8")
        for name, keys in {**{k: v for k, v in spare.items() if k not in adapters[style]["lines"]}, **said(text)}.items():
            for key in keys:
                table.setdefault((name, key), []).append(style)
    return {k: v for k, v in table.items() if len(v) < len(adapters)}


def source_map(style, root):
    """Mọi tên công khai của một gói style, mỗi tên một dòng mã."""
    api, groups = json.loads((root / "docs" / "api-map.json").read_text(encoding="utf-8")), []
    for kind, title in KINDS.items():
        rows = []
        for name, where in api[kind].items():
            file, _, line = where.rpartition(":")
            rows.append([("\\" if kind == "commands" else "") + name, f"{file}:{line}", at(rel(root / "src" / file), line)])
        if rows:
            groups.append({"title": title, "rows": rows})
    return {"id": style, "groups": groups}


def collect():
    return {"functions": functions(), "keys": keys(), "contract": contract(),
            "maps": {style: source_map(style, root) for style, (root, _) in sources.styles().items()}}
