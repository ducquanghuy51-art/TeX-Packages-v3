"""Lệnh và môi trường công khai nào đã có trong tài liệu chuẩn (không cần TeX).

Một tên được tính là phủ khi tài liệu gọi nó trực tiếp, hoặc gọi một lệnh khác mà thân lệnh đó dùng tới nó.
Phần còn lại phải nằm trong [baseline.exempt] của package.toml: tên = "lý do".
Giới hạn: đọc mã tĩnh nên không phân biệt nhánh \\if nào đã chạy, và không thấy tên ghép lúc chạy.
"""
import json
import re

import apimap

CS = r"\\([A-Za-z@_:]+)"
DEFINE = re.compile(
    r"\\(?:(?:re)?new(?:robust)?cmd|(?:re)?newcommand|providecommand|DeclareRobustCommand|"
    r"(?:New|Renew|Provide|Declare)(?:Expandable)?DocumentCommand|[gex]?def|(?:global)?let|newif|"
    r"cs_g?(?:new|set)\w*(?::[A-Za-z]+)?|newtcbox|(?:New|Declare)(?:Total)?TCBox|newlength|newdimen)"
    r"\s*\*?\s*(?:\[[^\]]*\])?\s*\{?\s*" + CS
    + r"|\\(?:(?:re)?newenvironment|(?:New|Renew|Provide|Declare)DocumentEnvironment|newtcolorbox|"
    r"(?:New|Declare)TColorBox|newtcbtheorem|newtheorem|newlist|NewEnviron)"
    r"\s*\*?\s*(?:\[[^\]]*\])?\s*\{\s*([A-Za-z@*]+)\s*\}"
    + r"|\\cs(?:g|e|x)?def\s*\{([A-Za-z@]+)\}|\\csname\s+([A-Za-z@]+)\\endcsname(?=[\s#0-9]*\{)")
BODILESS = re.compile(r"\\(?:(?:global)?let|newif|newlength|newdimen|cs_g?(?:new|set)_eq)")


def strip(path):
    return "\n".join(map(apimap.strip_comment, path.read_text(encoding="utf-8", errors="replace").splitlines()))


def tokens(text):
    found = set(re.findall(CS, text)) | set(re.findall(r"\\([A-Za-z@]+)", text)) | set(re.findall(r"\\begin\s*\{([^}]+)\}", text))
    found |= set(re.findall(r"csname\s+([A-Za-z@]+)\\endcsname", text))
    return found | set(re.findall(r"\\(?:use:c|csuse|@nameuse)\s*\{\s*([A-Za-z@_:]+)\s*\}", text))


def body_end(text, start, after, bodiless):
    """Chỗ hết định nghĩa: ngoặc đã đóng hết và mã kế tiếp là việc khác."""
    if bodiless:
        end = text.find("\n", after)
        return len(text) if end < 0 else end
    depth = opened = 0
    for m in re.finditer(r"\\.|[{}\n]", text[start:], re.S):
        at = start + m.start()
        if m[0] == "{":
            depth, opened = depth + 1, 1
        elif m[0] == "}":
            depth -= 1
        elif depth <= 0 and opened and at > after:
            if m[0] == "\n":
                if not re.match(r"\s*[{\[]", text[at:at + 200]):
                    return at
            elif DEFINE.match(text, at):
                return at
    return len(text)


def graph(root):
    """tên → các tên mà thân định nghĩa của nó dùng, kể cả định nghĩa lồng bên trong."""
    calls = {}
    for path in apimap.source_files(root):
        if path.name.endswith("tsbook.sty") or path.name.startswith(("tsstyle", "tctheme")):
            continue
        text = strip(path)
        for m in DEFINE.finditer(text):
            name = next(g for g in m.groups() if g)
            end = body_end(text, m.start(), m.end(), BODILESS.match(m[0]))
            calls.setdefault(name, set()).update(tokens(text[m.end():end]) - {name})
    return calls


def reach(calls, start):
    seen, queue = set(), list(start)
    while queue:
        name = queue.pop()
        if name not in seen:
            seen.add(name)
            queue += calls.get(name, ())
    return seen


def document_text(path, root, seen=None):
    seen = set() if seen is None else seen
    if path in seen or not path.is_file():
        return ""
    seen.add(path)
    text = strip(path)
    for name in re.findall(r"\\(?:input|include)\s*\{?([^}\s]+)\}?", text):
        for folder in (path.parent, root / "examples", root):
            for suffix in ("", ".tex"):
                text += document_text(folder / (name + suffix), root, seen)
    for data in sorted((root / "src").rglob("*.tex")):  # tệp dữ liệu của gói mà tài liệu gọi tên
        if data.name in text and ".code." not in data.name:
            text += document_text(data, root, seen)
    return text


def coverage(root, manifest):
    """(tên chưa phủ và chưa có lý do, tên miễn thừa, tổng số tên)."""
    found = json.loads((root / "docs" / "api-map.json").read_text(encoding="utf-8"))
    documented, _ = apimap.documented_names(root)
    names = [e for e in found["environments"] if not e.startswith("Book")]
    names += [c for c in found["commands"] if c in documented and not c.startswith("Book")]
    text = "\n".join(document_text(root / d, root) for d in manifest["baseline"]["docs"])
    seen = reach(graph(root), tokens(text))
    exempt = manifest["baseline"].get("exempt", {})
    left = [n for n in names if n not in seen]
    return [n for n in left if n not in exempt], sorted(n for n in exempt if n not in left), len(names)
