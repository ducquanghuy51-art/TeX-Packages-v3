"""Đọc contract.toml, sinh bảng khóa cho TeX và tài liệu, kiểm lõi theo mục 7 của plan-015."""
import re
import tomllib
from pathlib import Path

LIBRARY = Path(__file__).resolve().parent.parent
TYPES = {"text", "label", "bool", "choice", "number", "dim", "ratio"}
FORMS = {"environment", "content", "command", "body", "inline", "pair", "field", "mark"}
LEVELS = {"core": "Lõi", "exam": "Đề thi", "notebook": "Ghi chép"}
SCOPES = {"book", "chapter", "section", "set"}
KEY = re.compile(r"[a-z]+(?:-[a-z]+)*")
SPECIAL = re.compile(r"[#%{}\\]")
# Mục 7.1: mã mới dùng expl3 và ltcmd. Tên trái là mẫu cấm, phải là cách thay.
BANNED = {
    r"\\newcommand|\\renewcommand|\\newenvironment|\\DeclareRobustCommand": r"\NewDocumentCommand, \NewDocumentEnvironment",
    r"\\(?:long|global|protected)?\\?[egx]?def(?![A-Za-z:_@])": r"\cs_new:Npn, \tl_set:Nn",
    r"\\expandafter": r"\exp_args:N...",
    r"\\RequirePackage(?:\[[^\]]*\])?\{(?:xstring|kvoptions|keyval|environ|ifthen|etoolbox)\}": "hàm của expl3",
    r"\\DeclareOption|\\ProcessOptions": "contract.toml",
    r"\[most\]": "chỉ nạp thư viện tcolorbox cần dùng",
}


def load(library=LIBRARY):
    return tomllib.loads((library / "contract.toml").read_text(encoding="utf-8"))


def problems(contract):
    """Lỗi trong chính contract.toml."""
    found, commands = [], {}

    def check_key(where, name, key):
        if not KEY.fullmatch(name):
            found.append(f"{where}.{name}: tên khóa phải là chữ thường, nối bằng gạch ngang")
        kind, default = key.get("type"), key.get("default", "")
        if kind not in TYPES:
            found.append(f"{where}.{name}: kiểu lạ {kind}")
        if (kind == "choice") != ("values" in key):
            found.append(f"{where}.{name}: values chỉ đi với choice")
        elif kind == "choice" and default not in key["values"]:
            found.append(f"{where}.{name}: mặc định không nằm trong values")
        if kind == "bool" and default not in ("true", "false"):
            found.append(f"{where}.{name}: mặc định phải là \"true\" hoặc \"false\"")
        if not isinstance(default, str) or SPECIAL.search(default):
            found.append(f"{where}.{name}: mặc định phải là chuỗi không có ký tự đặc biệt của TeX")

    for name, option in contract["options"].items():
        check_key("options", name, option)
        if option.get("when") not in ("load", "any"):
            found.append(f"options.{name}: when phải là load hoặc any")
    for name, item in contract["component"].items():
        for name_key, key in item.get("keys", {}).items():
            check_key(name, name_key, key)
        if item.get("form") not in FORMS or item.get("level") not in LEVELS:
            found.append(f"{name}: form hoặc level lạ")
        if item.get("form") == "inline" and (item.get("keys") or "counter" in item):
            found.append(f"{name}: dạng inline không có khóa và bộ đếm")
        if item.get("form") in ("pair", "field", "mark") and ("counter" in item or {"title", "label"} & set(item.get("keys", {}))):
            found.append(f"{name}: dạng {item['form']} không có bộ đếm, title, label")
        if not re.fullmatch(r"Book[A-Z][A-Za-z]*", item.get("command", "")):
            found.append(f"{name}: tên lệnh phải có dạng BookXxx")
        if item.get("command") in commands:
            found.append(f"{name}: trùng lệnh với {commands[item['command']]}")
        commands[item.get("command")] = name
        if ("counter" in item) != ("scope" in item) or item.get("scope", "book") not in SCOPES:
            found.append(f"{name}: counter và scope phải đi cùng nhau, scope thuộc {sorted(SCOPES)}")
        if ("counter" in item) != ("number" in item.get("keys", {})):
            found.append(f"{name}: có counter thì phải có khóa number, và ngược lại")
    return found


def render_tex(contract):
    lines = ["%% tsbook-contract.def -- SINH TỰ ĐỘNG từ contract.toml bằng tools/check.py contract; không sửa tay.",
             "%% option: tên, kiểu, mặc định, giá trị, lúc đặt; component: loại, lệnh, dạng, mức, bộ đếm, phạm vi;",
             "%% key: loại, khóa, kiểu, mặc định, giá trị"]
    for name, o in contract["options"].items():
        lines.append(r"\__tsbook_contract_option:nnnnn" + braces(name, o["type"], o.get("default", ""), values(o), o["when"]))
    for name, c in contract["component"].items():
        lines.append(r"\__tsbook_contract_component:nnnnnn"
                     + braces(name, c["command"], c["form"], c["level"], c.get("counter", ""), c.get("scope", "")))
        for key, k in c.get("keys", {}).items():
            lines.append(r"\__tsbook_contract_key:nnnnn" + braces(name, key, k["type"], k.get("default", ""), values(k)))
    return "\n".join(lines) + "\n\\endinput\n"


def values(key):
    return ",".join(["true", "false"] if key["type"] == "bool" else key.get("values", []))


def braces(*parts):
    return "".join("{" + p.replace(" ", "~") + "}" for p in parts)


def render_doc(contract):
    out = ["<!-- Sinh tự động từ contract.toml bằng tools/check.py contract; không sửa tay. -->",
           f"# Hợp đồng lệnh `Book*` {contract['version']}", "",
           "Giá trị có dấu phẩy, dấu bằng hoặc `]` thì bọc trong `{ }`. Viết trơn `khóa` nghĩa là `khóa=true`.", "",
           "## Tùy chọn chung", "",
           "Đặt ở `\\documentclass[...]{tsbook}`; loại \"mọi lúc\" đặt được cả bằng `\\BookSetup{...}`.", "",
           "| Khóa | Giá trị | Mặc định | Đặt khi | Ý nghĩa |", "| :--- | :--- | :--- | :--- | :--- |"]
    for name, o in contract["options"].items():
        when = "nạp lớp" if o["when"] == "load" else "mọi lúc"
        out.append(f"| `{name}` | {describe(o)} | {code(o.get('default', ''))} | {when} | {o.get('about', '')} |")
    for level, title in LEVELS.items():
        out += ["", f"## Mức {title}", "", "| Lệnh | Khóa | Ghi chú |", "| :--- | :--- | :--- |"]
        for item in contract["component"].values():
            if item["level"] == level:
                keys = "<br>".join(key_line(n, k) for n, k in item.get("keys", {}).items())
                out.append(f"| `{usage(item)}` | {keys or '-'} | {item['about']} |")
    return "\n".join(out) + "\n"


def usage(item):
    name, keys = item["command"], "[...]" if item.get("keys") else ""
    if item["form"] in ("environment", "body"):
        return f"\\begin{{{name}}}{keys}"
    return f"\\{name}{keys}" + {"content": "{...}", "inline": "{...}", "pair": "{...}{...}", "field": "{...}", "mark": "{...}"}.get(item["form"], "")


def key_line(name, key):
    default = f", mặc định {code(key['default'])}" if key.get("default") else ""
    about = f" ({key['about']})" if key.get("about") else ""
    return f"`{name}`: {describe(key)}{default}{about}"


def describe(key):
    names = {"text": "chữ", "label": "nhãn", "bool": "`true`, `false`", "number": "`auto`, `none` hoặc số nguyên", "dim": "độ dài",
             "ratio": "số từ 0.1 đến dưới 1"}
    return ", ".join(f"`{v}`" for v in key["values"]) if key["type"] == "choice" else names[key["type"]]


def code(text):
    return f"`{text}`" if text else "trống"


def locale_keys(path):
    return re.findall(r"^\\BookLocaleString\{([a-z.-]+)\}", path.read_text(encoding="utf-8"), re.M)


def expected_strings(contract):
    """Mọi thành phần có tiêu đề phải có tên trong từng ngôn ngữ; loại con (kind) cũng vậy."""
    names = set()
    for name, item in contract["component"].items():
        if item["form"] in ("inline", "pair", "field", "mark"):
            continue
        names.add(name)
        names |= {f"{name}.{v}" for v in item.get("keys", {}).get("kind", {}).get("values", [])}
    return names - {"ref", "cover", "choice"}


def outputs(library, contract):
    return {library / "core" / "def" / "tsbook-contract.def": render_tex(contract),
            library / "core" / "docs" / "contract.md": render_doc(contract)}


def check(library=LIBRARY):
    """[(mã, chi tiết)] cho hợp đồng, tệp sinh, ngôn ngữ và quy tắc mã của lõi."""
    if not (library / "contract.toml").is_file():
        return []
    contract = load(library)
    found = [("C1", text) for text in problems(contract)]
    if found:
        return found
    for path, text in outputs(library, contract).items():
        if not path.is_file() or path.read_text(encoding="utf-8") != text:
            found.append(("C2", f"{path.relative_to(library)} cũ; chạy tools/check.py contract"))
    needed = expected_strings(contract)
    for value in contract["options"]["locale"]["values"]:
        path = library / "core" / "def" / f"tslocale-{value}.def"
        have = locale_keys(path) if path.is_file() else []
        missing = sorted(needed - set(have))
        if missing:
            found.append(("C3", f"{path.name} thiếu: {', '.join(missing)}"))
        found += [("C3", f"{path.name} lặp: {k}") for k in sorted({k for k in have if have.count(k) > 1})]
    keys = {v: set(locale_keys(library / "core" / "def" / f"tslocale-{v}.def"))
            for v in contract["options"]["locale"]["values"] if (library / "core" / "def" / f"tslocale-{v}.def").is_file()}
    if len({frozenset(k) for k in keys.values()}) > 1:
        odd = set.union(*keys.values()) - set.intersection(*keys.values())
        found.append(("C3", f"các ngôn ngữ lệch chuỗi: {', '.join(sorted(odd))}"))
    for path in sorted((library / "core").rglob("*")):
        if path.suffix in (".cls", ".sty", ".def") and path.name != "tsbook-contract.def":
            for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
                body = re.sub(r"(?<!\\)%.*", "", line)
                for pattern, instead in BANNED.items():
                    if m := re.search(pattern, body):
                        found.append(("C4", f"{path.relative_to(library)}:{number}: {m.group()} trong mã mới, dùng {instead}"))
    return found


def write(library=LIBRARY):
    for path, text in outputs(library, load(library)).items():
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")
        print(path.relative_to(library))
