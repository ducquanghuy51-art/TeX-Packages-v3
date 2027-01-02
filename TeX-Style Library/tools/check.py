#!/usr/bin/env python3
"""Tầng T0 của TeX-Style Library: kiểm tĩnh, không cần TeX (plan-015, mục 9).

    python tools/check.py fast          # kiểm mọi gói; mã thoát 1 nếu có lỗi
    python tools/check.py api-map       # sinh lại docs/api-map.json của mọi gói
    python tools/check.py contract      # sinh lại tệp suy ra từ contract.toml
    python tools/check.py list          # bảng gói

Nợ cũ ghi trong tools/debt.toml: nợ đã ghi thì không đỏ, lỗi mới thì đỏ, nợ đã trả mà chưa xóa cũng đỏ.
"""
import json
import re
import subprocess
import sys
import tomllib
from collections import defaultdict
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import apimap  # noqa: E402
import contract  # noqa: E402
import coverage  # noqa: E402
import options  # noqa: E402

LIBRARY = Path(__file__).resolve().parent.parent
# Loại tài liệu: phần đầu của tên style và là thư mục chứa gói.
TYPES = {"university": "giáo trình đại học", "school": "giáo khoa phổ thông", "exam": "đề thi, luyện thi",
         "solution": "lời giải", "topic": "chuyên đề", "notebook": "sổ ghi chép"}
SLUG = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*")
ID = re.compile(rf"({'|'.join(TYPES)})-(\d{{2}})-{SLUG.pattern}")   # <loại>-<số thứ tự>-<đặc điểm>
ROOT_REQUIRED = {".gitattributes", ".gitignore", ".latexmkrc", "CHANGELOG.md", "README.md", "package.toml"}
ROOT_OPTIONAL = {"LICENSE"}
DIR_REQUIRED = {"src", "docs", "examples", "tests"}
DIR_OPTIONAL = {"design"}
LOCAL_ONLY = {"build", "raw", ".git", "__pycache__"}  # không đưa vào Git
SRC_DIRS = {"modules", "def", "lua", "assets"}
TEST_DIRS = {"cases", "fixtures", "expected"}
AUX = {".aux", ".log", ".out", ".fls", ".fdb_latexmk", ".xdv", ".toc", ".idx", ".ind", ".ilg",
       ".stdout", ".pubanchors", ".vndata", ".vnsol", ".sig"}
PDF_MODE = "4"   # latexmk: LuaLaTeX, máy biên dịch duy nhất của gói style
PROFILES = {"core", "exam", "notebook"}
COLORS = {"static", "theme", "chapter"}
FIELDS = {"id": str, "number": int, "created": date, "prefix": str, "name": str, "kind": str, "entry": str, "base": str,
          "meaning": str, "profiles": list, "theme": dict, "baseline": dict}
OPTIONAL_FIELDS = {"fonts"}  # phông thay thế dùng khi kiểm
MAX_LINES = 40
PREFIX = re.compile(r"[a-z]{2,6}")
# Tên của LaTeX và gói ngoài mà các style định nghĩa lại hoặc khai dự phòng; không mang tiền tố.
FOREIGN = set("""
addcontentsline arraystretch backmatter baselinestretch bibname blacksquare bm chapter chaptermark chaptername cleardoublepage columnseprulecolor
contentsline contentsname crefpairconjunction crefpairgroupconjunction crefrangeconjunction csname dfrac do equation familydefault
figurename footnotesize footrule footrulewidth frac frontmatter headrule headrulewidth id ifconvertcolorsD ifconvertcolorsU item
label DefaultLoversize LettrineFontHook LettrineTextFont leftmark lozenge mainmatter makelabel markboth markright Needspace normalsize numberline part partmark partname
phantomsection proofname qedsymbol refname rightmark rmdefault scriptsize section sectionmark sfdefault small square string subsection
subsubsection tablename tableofcontents tcthemenext texorpdfstring textsuperscript tfrac thechapter theequation thefigure thetable
theHchapter theHequation theHsection thepart thesection thesubsection tiny ttdefault vec write
""".split())


class Report:
    """Lỗi dạng (mã, gói, chi tiết). Chi tiết phải ổn định để so với nợ đã ghi."""

    def __init__(self):
        self.items = []

    def add(self, code, package, detail):
        self.items.append((code, package, detail))


def discover(library=LIBRARY):
    """Mọi thư mục Book/<loại>/<gói>, theo số thứ tự; trừ khung mẫu và công cụ. Tên sai mẫu xếp cuối."""
    found = [p for p in (library / "Book").glob("*/*")
             if p.is_dir() and p.parent.name != "tools" and p.parent.name[0] != "_" and p.name not in LOCAL_ONLY]
    return sorted(found, key=lambda p: (m[2] if (m := ID.fullmatch(p.name)) else "~", p.name))


def load_manifest(root):
    path = root / "package.toml"
    if not path.is_file():
        return None
    manifest = tomllib.loads(path.read_text(encoding="utf-8"))
    if "id" in manifest:   # tên gói LaTeX và tệp điểm vào suy từ id
        manifest.setdefault("name", manifest["id"])
        manifest.setdefault("entry", manifest["id"] + (".cls" if manifest.get("kind") == "class" else ".sty"))
    return manifest


def key_of(root):
    """Mã ngắn `book-07` theo số thứ tự, dùng trong báo cáo, thư mục kết quả CI và debt.toml."""
    m = ID.fullmatch(root.name)
    return f"book-{m[2]}" if m else root.name


def check_layout(report, root):
    who = key_of(root)
    m = ID.fullmatch(root.name)
    if not m:
        report.add("S1", who, f"tên thư mục sai mẫu <loại>-<số>-<đặc điểm>: {root.name}; loại: {', '.join(TYPES)}")
    elif m[1] != root.parent.name:
        report.add("S1", who, f"gói loại {m[1]} phải nằm trong Book/{m[1]}/, không phải Book/{root.parent.name}/")
    files = {p.name for p in root.iterdir() if p.is_file()}
    dirs = {p.name for p in root.iterdir() if p.is_dir()} - LOCAL_ONLY
    for name in sorted(ROOT_REQUIRED - files):
        report.add("S2", who, f"thiếu {name}")
    for name in sorted(files - ROOT_REQUIRED - ROOT_OPTIONAL):
        report.add("S2", who, f"thừa tệp ở gốc: {name}")
    for name in sorted(DIR_REQUIRED - dirs):
        report.add("S2", who, f"thiếu {name}/")
    for name in sorted(dirs - DIR_REQUIRED - DIR_OPTIONAL):
        report.add("S2", who, f"thừa thư mục ở gốc: {name}/")
    readme = root / "README.md"
    if readme.is_file() and "@pkg@" in readme.read_text(encoding="utf-8"):
        report.add("S3", who, "README.md còn là khung mẫu")
    if not (root / "docs" / "api-reference.md").is_file():
        report.add("S3", who, "thiếu docs/api-reference.md")
    if not (root / "examples" / "showcase.tex").is_file():
        report.add("S3", who, "thiếu examples/showcase.tex")


def check_folders(report, root):
    who = key_of(root)
    src = root / "src"
    if src.is_dir():
        for path in sorted(src.iterdir()):
            if path.is_dir() and path.name not in SRC_DIRS | LOCAL_ONLY:
                report.add("S4", who, f"thư mục lạ: src/{path.name}/")
            elif path.is_file() and path.suffix not in (".cls", ".sty") and path.name != ".gitkeep":
                report.add("S4", who, f"tệp không phải điểm vào: src/{path.name}")
    tests = root / "tests"
    if tests.is_dir():
        for path in sorted(tests.iterdir()):
            if path.is_dir() and path.name not in TEST_DIRS | LOCAL_ONLY:
                report.add("S4", who, f"thư mục lạ: tests/{path.name}/")


def tracked_files(root):
    """Tệp Git theo dõi hoặc sắp theo dõi; ngoài kho Git thì duyệt thư mục."""
    done = subprocess.run(["git", "ls-files", "-z", "--cached", "--others", "--exclude-standard", "."],
                          cwd=root, capture_output=True, text=True)
    if done.returncode == 0:
        return [n for n in done.stdout.split("\0") if n]
    return [p.relative_to(root).as_posix() for p in root.rglob("*") if p.is_file()]


def check_generated(report, root):
    count = defaultdict(int)
    for name in tracked_files(root):
        suffix = Path(name).suffix.lower()
        if suffix in AUX and (root / name).is_file():
            count[suffix] += 1
    for suffix in sorted(count):
        report.add("S5", key_of(root), f"tệp sinh khi biên dịch nằm trong Git: *{suffix}")


def check_manifest(report, root, manifest):
    who = key_of(root)
    bad = [name for name, kind in FIELDS.items() if type(manifest.get(name)) is not kind]
    bad += sorted(set(manifest) - set(FIELDS) - OPTIONAL_FIELDS)
    if bad:
        report.add("M1", who, f"package.toml thiếu, sai kiểu hoặc thừa: {', '.join(bad)}")
        return
    if manifest["id"] != root.name:
        report.add("M1", who, f"id phải trùng tên thư mục: {manifest['id']}")
    if (m := ID.fullmatch(root.name)) and int(m[2]) != manifest["number"]:
        report.add("M1", who, "number khác số trong tên thư mục")
    for kind in ("tsstyle-{}.def", "tctheme-{}.code.tex"):   # tsbook tìm hai tệp này theo tên style
        if [p.name for p in (root / "src" / "def").glob(kind.format("*"))] not in ([], [kind.format(root.name)]):
            report.add("M1", who, f"src/def/{kind.format('<id>')} phải đúng một tệp, theo id")
    if "core" not in manifest["profiles"] or set(manifest["profiles"]) - PROFILES:
        report.add("M1", who, "profiles phải có core và chỉ gồm core, exam, notebook")
    check_entry(report, root, manifest)
    check_prefix(report, root, manifest["prefix"])
    check_engine(report, root)
    check_font_order(report, root, manifest)
    check_baseline(report, root, manifest)
    theme = manifest["theme"]
    if set(theme) != {"color", "names"} or theme["color"] not in COLORS:
        report.add("M4", who, "[theme] cần color (static, theme, chapter) và names")
    elif (theme["color"] == "theme") != bool(theme["names"]):
        report.add("M4", who, "names chỉ dùng, và phải có, khi color = \"theme\"")


def check_entry(report, root, manifest):
    who = key_of(root)
    suffix = {"class": ".cls", "package": ".sty"}.get(manifest["kind"])
    entry = root / "src" / manifest["entry"]
    if suffix is None or entry.suffix != suffix or not manifest["id"] == manifest["name"] == entry.stem:
        report.add("M2", who, "điểm vào là src/<id>.cls (kind = class) hoặc src/<id>.sty (kind = package)")
    elif not entry.is_file():
        report.add("M2", who, f"không có src/{manifest['entry']}")
    else:
        text = "\n".join(map(apimap.strip_comment, entry.read_text(encoding="utf-8").splitlines()))
        word = "Class" if suffix == ".cls" else "Package"
        if not re.search(rf"\\Provides(?:Expl)?{word}\s*\{{{re.escape(manifest['name'])}\}}", text):
            report.add("M2", who, f"src/{manifest['entry']} không khai \\Provides{word}{{{manifest['name']}}}")
        showcase = root / "examples" / "showcase.tex"
        if showcase.is_file() and not re.search(
                rf"\{{[^}}\s]*\b{re.escape(manifest['name'])}\b[^}}\s]*\}}|style\s*=\s*{re.escape(manifest['name'])}\b", showcase.read_text(encoding="utf-8")):
            report.add("M2", who, "examples/showcase.tex không nạp gói")


def check_prefix(report, root, prefix):
    """Luật P1: mọi tệp mô-đun, lệnh, môi trường, bộ đếm, màu công khai bắt đầu bằng tiền tố của gói, sau đó là chữ thường.

    Luật P2: lệnh, môi trường công khai nào cũng có trong docs/api-reference.md; tên chỉ dùng bên trong thì viết \\<tiền tố>@tên.
    """
    who = key_of(root)
    if not PREFIX.fullmatch(prefix):
        report.add("P1", who, f"prefix là 2-6 chữ thường: {prefix}")
        return
    for path in sorted((root / "src").rglob("*")):
        part = path.relative_to(root / "src").parts
        if path.is_file() and path.name != ".gitkeep" and part[0] in ("modules", "lua", "def") \
                and not path.name.startswith((f"{prefix}-", "tsstyle-", "tctheme-")):
            report.add("P1", who, f"tệp không mang tiền tố {prefix}-: src/{'/'.join(part)}")
    found = apimap.build(root)
    counters = [re.sub(r"^g_+", "", c) for c in found["counters"]]
    derived = {f"the{h}{c}" for c in [*counters, *found["environments"]] for h in ("", "H")}   # \\newtheorem tạo bộ đếm trùng tên
    command = re.compile(rf"(?:if)?{prefix}[a-z]*\*?")
    bad = [f"\\{c}" for c in found["commands"] if c not in FOREIGN and c not in derived and not command.fullmatch(c)]
    bad += [e for e in found["environments"] if e != "proof" and not command.fullmatch(e)]
    bad += [f"bộ đếm {c}" for c in counters if not c.startswith(prefix)]
    bad += [f"màu {c}" for c in found["colors"] if not c.startswith((prefix, "tsbook-"))]
    for name in bad:
        report.add("P1", who, f"tên không theo tiền tố {prefix}: {name}")
    reference = root / "docs" / "api-reference.md"
    written = set(re.findall(r"[A-Za-z]+", reference.read_text(encoding="utf-8"))) if reference.is_file() else set()
    for name in [*found["commands"], *found["environments"]]:
        if name.startswith(prefix) and name not in FOREIGN and name.rstrip("*") not in written:
            report.add("P2", who, f"tên công khai không có trong docs/api-reference.md: {name}")


OTHER_ENGINE = re.compile(r"\\(?:if(?:pdf|xe|lua|tu)(?:la)?tex|sys_if_engine\w*|Require(?:pdf|xe|lua|tu)tex|XeTeX\w+)|\{(?:iftex|ifxetex|ifluatex|ifpdf|inputenc)\}", re.I)


def check_engine(report, root):
    """Chỉ LuaLaTeX: .latexmkrc chọn đúng máy và src/ không rẽ nhánh theo máy; chốt chặn nằm ở core/modules/tsengine.sty."""
    who, rc = key_of(root), root / ".latexmkrc"
    mode = re.search(r"^\s*\$pdf_mode\s*=\s*(\d)", rc.read_text(encoding="utf-8"), re.M) if rc.is_file() else None
    if not mode or mode.group(1) != PDF_MODE:
        report.add("M3", who, ".latexmkrc phải có $pdf_mode = 4 (LuaLaTeX)")
    for path in sorted(p for p in (root / "src").rglob("*") if p.suffix in (".sty", ".cls", ".tex", ".def")):
        for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
            if found := OTHER_ENGINE.search(re.sub(r"(?<!\\)%.*", "", line)):
                report.add("M3", who, f"rẽ nhánh theo máy biên dịch: {path.name}:{number} {found[0]}")


def fonts_after_math(text):
    """Dòng khai phông chữ nằm sau lệnh nạp unicode-math trong cùng một tệp."""
    seen, late = False, []
    for number, line in enumerate(text.splitlines(), 1):
        line = re.sub(r"(?<!\\)%.*", "", line)
        if re.search(r"\\(?:ts@)?set(?:main|sans|mono)font", line) and seen:
            late.append(number)
        seen = seen or bool(re.search(r"\\RequirePackage\s*(?:\[[^]]*\])?\s*\{\s*unicode-math\s*\}", line))
    return late, seen


def check_font_order(report, root, manifest):
    """Khai phông chữ trước unicode-math: khai sau thì fontspec nạp thêm một bộ phông cho toán, chậm vô ích."""
    who = key_of(root)
    for path in sorted(p for p in (root / "src").rglob("*") if p.suffix in (".sty", ".cls", ".tex", ".def")):
        late, loads = fonts_after_math(path.read_text(encoding="utf-8"))
        for number in late:
            report.add("M4", who, f"khai phông chữ sau unicode-math: {path.name}:{number}")
        if loads and path.name == manifest["entry"]:
            report.add("M4", who, f"{path.name} nạp unicode-math; để mô-đun phông nạp, sau khi khai phông chữ")


def check_baseline(report, root, manifest):
    who, baseline = key_of(root), manifest["baseline"]
    docs, themes = baseline.get("docs", []), baseline.get("themes", [])
    if "examples/showcase.tex" not in docs or set(baseline) - {"docs", "themes", "exempt"}:
        report.add("B1", who, "[baseline] cần docs có examples/showcase.tex; ngoài ra chỉ nhận themes, exempt")
    for doc in docs:
        if not (root / doc).is_file():
            report.add("B1", who, f"[baseline] không có {doc}")
    if not isinstance(baseline.get("exempt", {}), dict) or not all(baseline.get("exempt", {}).values()):
        report.add("B1", who, "[baseline.exempt] phải ghi tên = \"lý do\"")
    elif (root / "docs" / "api-map.json").is_file():
        missing, idle, _ = coverage.coverage(root, manifest)
        if missing:
            report.add("B2", who, "lệnh có tài liệu nhưng không có trong tài liệu chuẩn: " + ", ".join(missing))
        if idle:
            report.add("B2", who, "[baseline.exempt] thừa: " + ", ".join(idle))
    if set(themes) - set(manifest["theme"].get("names", [])):
        report.add("B1", who, "[baseline] themes có tên lạ")


def check_api_map(report, root):
    path = root / "docs" / "api-map.json"
    if not path.is_file() or path.read_text(encoding="utf-8") != apimap.render(root):
        report.add("A1", key_of(root), "docs/api-map.json cũ hoặc thiếu; chạy: python tools/check.py api-map")


def check_unique(report, manifests):
    for field in ("id", "number", "prefix"):
        seen = {}
        for who, manifest in manifests:
            value = manifest.get(field)
            if value in seen:
                report.add("M1", who, f"{field} trùng với {seen[value]}: {value}")
            seen.setdefault(value, who)


def load_debt(library):
    path = library / "tools" / "debt.toml"
    data = tomllib.loads(path.read_text(encoding="utf-8")) if path.is_file() else {}
    return {(code, who, detail) for who, codes in data.items() for code, details in codes.items() for detail in details}


def fast(library=LIBRARY):
    """Trả (số gói, lỗi mới, nợ còn, nợ đã trả nhưng chưa xóa)."""
    report, roots, manifests = Report(), discover(library), []
    if not roots:
        report.add("S0", "thư viện", "không tìm thấy gói nào trong Book/")
    for root in roots:
        check_layout(report, root)
        check_folders(report, root)
        check_generated(report, root)
        try:
            manifest = load_manifest(root)
        except tomllib.TOMLDecodeError as error:
            report.add("M1", key_of(root), f"package.toml sai cú pháp: {error}")
            manifest = None
        if manifest is not None:
            check_manifest(report, root, manifest)
            manifests.append((key_of(root), manifest))
            if (library / "contract.toml").is_file() and "entry" in manifest:
                for code, detail in options.check(root, manifest, options.load_contract(library)):
                    report.add(code, key_of(root), detail)
        check_api_map(report, root)
    check_unique(report, manifests)
    for code, detail in contract.check(library):
        report.add(code, "lõi", detail)
    found, debt = set(report.items), load_debt(library)
    return len(roots), sorted(found - debt), sorted(found & debt), sorted(debt - found)


def summarize(count, new, owed, paid):
    """Báo cáo gọn: gộp theo cùng mã và chi tiết, tối đa MAX_LINES dòng."""
    groups = defaultdict(list)
    for code, who, detail in new:
        groups[code, detail].append(who)
    lines = [f"LỖI {code} · {detail} · {len(w)} gói: {', '.join(w)}" for (code, detail), w in sorted(groups.items())]
    lines += [f"NỢ ĐÃ TRẢ {code} · {who}: {detail} (xóa khỏi tools/debt.toml)" for code, who, detail in paid]
    if len(lines) > MAX_LINES - 1:
        hidden = len(lines) - (MAX_LINES - 2)
        lines = lines[:MAX_LINES - 2] + [f"... còn {hidden} dòng"]
    lines.append(f"T0: {count} gói · {len(new)} lỗi mới · {len(owed)} nợ cũ · {len(paid)} nợ đã trả chưa xóa")
    return lines


def main(argv):
    command = argv[0] if argv else "fast"
    if command == "fast":
        result = fast()
        print("\n".join(summarize(*result)))
        return 1 if result[1] or result[3] else 0
    if command == "api-map":
        for root in discover():
            (root / "docs" / "api-map.json").write_text(apimap.render(root), encoding="utf-8")
            size = {k: len(v) for k, v in json.loads(apimap.render(root)).items()}
            print(key_of(root), " ".join(f"{k}={n}" for k, n in size.items()))
        return 0
    if command == "contract":
        contract.write()
        return 0
    if command == "list":
        for root in discover():
            m = load_manifest(root) or {}
            print(f"{key_of(root)}  {m.get('id', '?'):20} {m.get('entry', '?'):36}")
        return 0
    print(__doc__)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
