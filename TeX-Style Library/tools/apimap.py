"""Bản đồ lệnh của một gói style: tên công khai và vị trí `tệp:dòng`, đọc tĩnh từ `src/`.

Chỉ thấy định nghĩa viết trực tiếp. Tên dựng lúc chạy (\\csname, vòng lặp) không đọc được;
những tên có trong tài liệu mà không thấy trong mã nằm ở mục `unresolved`.
"""
import json
import re

NAME = r"[A-Za-z]+\*?"
CMD_DEF = re.compile(
    r"\\(?:(?:re|provide)?newcommand|renewcommand|providecommand|DeclareRobustCommand"
    r"|(?:New|Renew|Provide|Declare)(?:Expandable)?DocumentCommand"
    r"|DeclareMathOperator|DeclarePairedDelimiter\w*|newcommandx"
    r"|(?:New|Declare|Renew)TotalTCBox|(?:New|Declare)TCBox|newtcbox)\*?\s*(?:\[[^\]]*\]\s*)?\{?\s*\\([A-Za-z]+)(?![A-Za-z@_:])")
# \def thường dùng cho biến tạm: chỉ nhận khi đứng đầu dòng.
RAW_DEF = re.compile(r"^\s{0,2}(?:\\(?:protected|long|global)\s*)*\\[gex]?def\s*\\([A-Za-z]+)(?![A-Za-z@_:])")
LET = re.compile(r"^\s{0,2}(?:\\global\s*)?\\let\s*\\([A-Za-z]+)(?![A-Za-z@_:])|\\cs_(?:g?set|new)_eq:NN\s*\\([A-Za-z]+)(?![A-Za-z@_:])")
CS_NEW = re.compile(r"\\cs_g?(?:new|set)(?:_protected)?(?:_nopar)?:Np[nex]\s*\\([A-Za-z]+)(?![A-Za-z@_:])")
ENV_DEF = re.compile(
    r"\\(?:(?:re)?newenvironment|(?:New|Renew|Provide|Declare)DocumentEnvironment|NewEnviron|RenewEnviron"
    r"|(?:re)?newtcolorbox|(?:New|Declare|Renew)TColorBox|newtcbtheorem|newtheorem|newlist)\*?\s*(?:\[[^\]]*\]\s*)?\{\s*([A-Za-z]+\*?)\s*\}")
COUNTER = re.compile(r"\\(?:newcounter|definecounter|@definecounter)\s*\{\s*([^}\s]+)\s*\}|\\int_new:N\s*\\(g_\w+_int)")
COLOR = re.compile(r"\\(?:definecolor|colorlet|providecolor)\s*\{\s*([^}#\\]+?)\s*\}")
OPTION = re.compile(r"\\Declare(?:Option|StringOption|BoolOption|VoidOption|ComplementaryOption)(?:\[[^\]]*\])?\s*\{([^}]+)\}")
COMMON = re.compile(r"\b(mode|output|theme|locale|paper|fonts|draft)\s*=\s*\{")   # trong \BookPackageOptions{...}
SUFFIXES = (".sty", ".cls", ".def", ".tex")
KEYS_FAMILY = re.compile(r"\\keys_define:nn\s*\{\s*([^}]+?)\s*\}|\\pgfkeys\s*\{\s*(/[^,/]+(?:/[^,/.]+)*)/\.cd")
L3_KEY = re.compile(r"^\s*([A-Za-z][A-Za-z0-9 -]*?)\s*\.(?:code|tl_g?set|str_g?set|bool_g?set|int_g?set|dim_g?set|fp_g?set|clist_g?set|skip_g?set|choices?|meta|multichoices?)\w*:")
PGF_KEY = re.compile(r"^\s*([A-Za-z][A-Za-z0-9 -]*?)/\.(?:code|store in|is if|is choice|estore in)")
KINDS = ("commands", "environments", "counters", "colors", "options", "keys")


def strip_comment(line):
    return re.sub(r"(?<!\\)((?:\\\\)*)%.*", r"\1", line)


def source_files(root):
    return sorted(p for p in (root / "src").rglob("*") if p.is_file() and p.suffix in SUFFIXES)


def documented_names(root):
    """Tên trong dấu `...` của bảng ánh xạ chuẩn và cột đầu các bảng ở docs/api-reference.md."""
    path = root / "docs" / "api-reference.md"
    commands, environments = set(), set()
    if not path.is_file():
        return commands, environments
    in_map = False
    for line in path.read_text(encoding="utf-8").splitlines():
        in_map = (in_map or "API-CANONICAL-MAP:START" in line) and "API-CANONICAL-MAP:END" not in line
        if not line.startswith("|"):
            continue
        cells = re.split(r"(?<!\\)\|", line)
        if len(cells) < 3:
            continue
        text = cells[2] if in_map else cells[1]
        for item in re.findall(r"`([^`]+)`", text):
            if m := re.match(r"\\begin\{([A-Za-z]+\*?)\}", item):
                environments.add(m.group(1))
            elif m := re.match(r"\\([A-Za-z]+)(?![A-Za-z@_:*])", item):
                commands.add(m.group(1))
            elif in_map and re.fullmatch(NAME, item):
                environments.add(item)
    return commands, environments


def build(root):
    found = {kind: {} for kind in KINDS}

    def add(kind, name, where):
        found[kind].setdefault(name, where)

    for path in source_files(root):
        rel = path.relative_to(root / "src").as_posix()
        family, declaring = "", False
        for number, raw in enumerate(path.read_text(encoding="utf-8", errors="replace").splitlines(), 1):
            line, where = strip_comment(raw), f"{rel}:{number}"
            for pattern in (CMD_DEF, RAW_DEF, LET, CS_NEW):
                for m in pattern.finditer(line):
                    add("commands", next(g for g in m.groups() if g), where)
            for kind, pattern in (("environments", ENV_DEF), ("counters", COUNTER), ("colors", COLOR), ("options", OPTION)):
                for m in pattern.finditer(line):
                    add(kind, next(g for g in m.groups() if g).strip(), where)
            declaring = declaring or "\\BookPackageOptions{" in line
            if declaring:
                for name in COMMON.findall(line):
                    add("options", name, where)
                declaring = not line.rstrip().endswith("}}")
            if m := KEYS_FAMILY.search(line):
                family = (m.group(1) or m.group(2)).replace(" ", "")
            if m := L3_KEY.match(line) or PGF_KEY.match(line):
                add("keys", f"{family}:{m.group(1).replace('~', ' ')}", where)
    commands, environments = documented_names(root)
    unresolved = [f"\\{n}" for n in commands if n not in found["commands"]]
    unresolved += [n for n in environments if n not in found["environments"]]
    result = {kind: dict(sorted(found[kind].items())) for kind in KINDS}
    result["unresolved"] = sorted(unresolved)
    return result


def render(root):
    return json.dumps(build(root), ensure_ascii=False, indent=1) + "\n"
