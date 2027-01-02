#!/usr/bin/env python3
"""Dựng tài liệu chuẩn của từng gói rồi so ảnh từng trang (plan-015, mục 6 và 9). Chỉ chạy trên CI.

    python tools/build.py run --out DIR [--cache DIR] [--shard 1/4] [--only book-01,book-09]
    python tools/build.py report DIR          # gộp kết quả các phần, in bản gọn
    python tools/build.py bless DIR           # chốt bản chuẩn từ kết quả CI đã xem (previews/ trên ci-report)
    python tools/build.py bench --out DIR     # đo thời gian nạp và biên dịch

Tài liệu chuẩn khai ở `[baseline]` trong package.toml; bản chuẩn nằm ở tests/expected/baseline/<tên>.pdf.
Ngoài ra mọi gói đều dựng các văn bản ở BOOK_DOCS, gộp lại đủ mọi lệnh Book* của hợp đồng: tệp book--<tên>.pdf.
"""
import argparse
import hashlib
import json
import os
import re
import shutil
import statistics
import subprocess
import sys
import tempfile
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import apimap  # noqa: E402
import check  # noqa: E402

DPI = 80
LEVEL = 48      # chênh lệch kênh màu tối thiểu để tính là khác (bỏ qua khử răng cưa)
PIXELS = 12     # số điểm khác tối đa còn coi là giống
TIMEOUT = 420
JOBS = 4
CORE = check.LIBRARY / "core"
COMPUTE = check.LIBRARY.parent / "TeX-Compute Library"
SHARED = [CORE / "modules" / name for name in ("tsengine.sty", "tsoptions.sty", "tsfonts.sty")] + sorted((CORE / "def").glob("*.fd"))   # phần lõi mà mọi gói đều nạp
ENV_FILE = check.LIBRARY / "tools" / "texlive.txt"
WORKFLOW = check.LIBRARY.parent / ".github" / "workflows" / "ts-style.yml"  # nơi ghim bản TeX Live
BASELINE = Path("tests/expected/baseline")
COPY = ("src", "examples", "tests")
BOOK_DOCS = ("textbook", "exam", "notebook", "enrich")   # conformance/<tên>.tex, dựng ở bản giáo viên để hiện cả đáp án
SKIP = {"tests": ("expected", "scripts", "golden", "out", "ui-after", "ui-baseline")}  # nặng, không dùng khi dựng
# Nhiều tiến trình cùng ghi cache phông luaotfload; latexmk không được coi đó là nguồn đã đổi.
IGNORE_FONT_CACHE = "$hash_calc_ignore_pattern{'luc'} = '^';"


# --- danh sách việc -------------------------------------------------------------------------------

def stem_of(doc, theme=""):
    """Tên phẳng, duy nhất trong gói: examples/showcase.tex -> showcase."""
    name = re.sub(r"\.tex$", "", doc)
    name = re.sub(r"^(examples|tests/cases|tests)/", "", name).replace("/", "--")
    return f"{name}@{theme}" if theme else name


def tasks_of(manifest):
    base = manifest["baseline"]
    tasks = [{"doc": d, "theme": "", "stem": stem_of(d)} for d in base["docs"]]
    tasks += [{"doc": f"tests/cases/book/{name}.tex", "theme": "", "stem": f"book--{name}"} for name in BOOK_DOCS]
    native = "tests/cases/native.tex"
    themed = native if native in base["docs"] else "examples/showcase.tex"
    tasks += [{"doc": themed, "theme": t, "stem": stem_of(themed, t)} for t in base.get("themes", [])]
    return tasks


def book_source(name):
    return check.LIBRARY / "conformance" / f"{name}.tex"


def write_book_docs(style, folder):
    folder.mkdir(parents=True)
    for name in BOOK_DOCS:
        text = book_source(name).read_text(encoding="utf-8")
        if text.count("style=none,mode=student") != 1:
            raise ValueError(f"{name}.tex phải có [style=none,mode=student")
        (folder / f"{name}.tex").write_text(text.replace("style=none,mode=student", f"style={style},mode=teacher"), encoding="utf-8")


def uses_core(root, manifest):
    """Có tài liệu chuẩn viết bằng tsbook: khi đó cần cả lõi, và lõi đổi thì phải dựng lại."""
    return any("{tsbook}" in (root / d).read_text(encoding="utf-8") for d in manifest["baseline"]["docs"] if (root / d).is_file())


def uses_compute(root, manifest):
    """Có tài liệu chuẩn nạp gói của TeX-Compute: khi đó thư viện tính toán đổi thì phải dựng lại."""
    return any(re.search(r"^\\usepackage(\[[^]]*\])?\{fast\w+\}", (root / d).read_text(encoding="utf-8"), re.M)
               for d in manifest["baseline"]["docs"] if (root / d).is_file())


def compute_sources():
    return [p for name in ("src", "drivers") for p in sorted(COMPUTE.glob(f"*/{name}/*.dtx"))]


def compute_library(dest):
    """Bung mã nguồn .dtx của TeX-Compute bằng docstrip, cùng quy tắc đặt tên với build-common.lua."""
    dest.mkdir(parents=True)
    sources = compute_sources()
    lines = ["\\input docstrip.tex", "\\keepsilent", "\\askforoverwritefalse"]
    for path in sources:
        shutil.copy(path, dest)
        text = path.read_text(encoding="utf-8")
        for guard, name in (("package", f"{path.stem}.sty"), ("code", f"{path.stem}.code.tex"), ("lua", f"{path.stem}.lua")):
            if f"%<*{guard}>" in text:
                plain = "\\nopreamble\\nopostamble" if guard == "lua" else ""
                lines.append(f"\\generate{{\\file{{{name}}}{{{plain}\\from{{{path.name}}}{{{guard}}}}}}}")
    (dest / "unpack.ins").write_text("\n".join(lines + ["\\endbatchfile", ""]), encoding="utf-8")
    subprocess.run(["pdftex", "-interaction=batchmode", "unpack.ins"], cwd=dest, capture_output=True, check=True, timeout=300)
    version, date = (COMPUTE / "VERSION").read_text(encoding="utf-8").split()[:2]
    for path in [*dest.glob("*.sty"), *dest.glob("*.code.tex")]:
        text = path.read_text(encoding="utf-8")
        path.write_text(text.replace("@VERSION@", version).replace("@DATE@", date), encoding="utf-8")
    for path in dest.glob("*.dtx"):
        path.unlink()
    return dest


def cache_key(root):
    """Mã băm của mọi thứ ảnh hưởng tới kết quả của một gói."""
    digest = hashlib.sha256()
    own = sorted(n for n in check.tracked_files(root)
                 if n.startswith(("src/", "examples/", "tests/")) or n in ("package.toml", ".latexmkrc"))
    files = [root / n for n in own] + [check.LIBRARY / "tools" / n for n in ("apimap.py", "build.py", "check.py")] + [ENV_FILE, WORKFLOW]
    files += map(book_source, BOOK_DOCS)
    files += [*compute_sources(), COMPUTE / "VERSION"] if uses_compute(root, check.load_manifest(root)) else []
    files += sorted(p for p in CORE.rglob("*") if p.suffix in (".cls", ".sty", ".def", ".fd", ".lua")) if uses_core(root, check.load_manifest(root)) else SHARED
    for path in files:
        if path.is_file():
            digest.update(path.name.encode() + b"\0" + hashlib.sha256(path.read_bytes()).digest())
    return digest.hexdigest()[:24]


# --- biên dịch ------------------------------------------------------------------------------------

def with_theme(text, manifest, theme):
    """Đặt theme= trên dòng nạp gói, giữ mọi tùy chọn khác."""
    name = re.escape(manifest["name"])
    load = re.compile(rf"(\\usepackage\s*)(?:\[([^\]]*)\])?(\s*\{{{name}\}})"
                      rf"|(\\documentclass\s*)\[([^\]]*\bstyle={name}\b[^\]]*)\](\s*\{{tsbook\}})")

    def swap(m):
        head, given, tail = m.groups()[:3] if m.group(1) else m.groups()[3:]
        options = [o for o in (given or "").split(",") if o.strip() and not o.strip().startswith("theme")]
        return f"{head}[{','.join(options + [f'theme={theme}'])}]{tail}"

    lines, count = [], 0
    for line in text.splitlines():
        if not line.lstrip().startswith("%"):
            line, n = load.subn(swap, line)
            count += n
        lines.append(line)
    if count != 1:
        raise ValueError(f"không đặt được theme={theme}: thấy {count} dòng nạp gói")
    return "\n".join(lines) + "\n"


def prepare(root, manifest, work, compute=None):
    """Bản sao sạch ở đường dẫn không có khoảng trắng; tạo phông thay thế nếu gói cần. `compute`: thư viện tính toán đã bung."""
    if work.exists():
        shutil.rmtree(work)
    work.mkdir(parents=True)
    for name in COPY:
        if (root / name).is_dir():
            shutil.copytree(root / name, work / name, ignore=shutil.ignore_patterns(*SKIP.get(name, ())))
    shutil.copy(root / ".latexmkrc", work)
    write_book_docs(manifest["name"], work / "tests" / "cases" / "book")
    if uses_core(root, manifest):
        shutil.copytree(CORE, work / "src" / "tsbook-core", ignore=shutil.ignore_patterns("docs"))
    else:
        for path in SHARED:
            shutil.copy(path, work / "src")
    if compute:
        shutil.copytree(compute, work / "src" / "tc-compute")
    fonts = manifest.get("fonts", {})
    if fonts:
        (work / "fonts").mkdir()
        for name, substitute in fonts.items():
            found = subprocess.run(["kpsewhich", substitute], capture_output=True, text=True).stdout.strip()
            if not found:
                raise FileNotFoundError(f"thiếu phông thay thế {substitute}")
            shutil.copy(found, work / "fonts" / f"{name}.otf")
    return work


def tex_env(work, doc):
    folder = Path(doc).parent.as_posix()
    env = dict(os.environ, SOURCE_DATE_EPOCH="1767225600", FORCE_SOURCE_DATE="1", TZ="UTC", max_print_line="1000")
    env["TEXINPUTS"] = f".:./{folder}:./src//:./{folder}//:./examples//:./tests/cases//:./tests/fixtures//:./tests/common//:"
    env["LUAINPUTS"] = "./src/lua//:./src//:"
    return env


def first_error(log, said=""):
    if not log.is_file():
        return "không có log"
    lines = log.read_text(encoding="utf-8", errors="replace").splitlines()
    for i, line in enumerate(lines):
        if m := re.match(r"(\S.*?\.(?:tex|sty|cls|def|lua|aux|toc)):(\d+): (.+)", line):
            return f"{Path(m.group(1)).name}:{m.group(2)}: {m.group(3)[:200]}"
        if line.startswith("! "):
            return (line[2:] + " " + " ".join(lines[i + 1:i + 3]))[:220]
    notes = [x.strip() for x in said.splitlines() if re.search(r"too many passes|return code|not found|[Ee]rror:", x)]
    return ("latexmk: " + " | ".join(notes[-3:] or ["dừng không rõ lý do, xem logs"]))[:300]


def loaded_files(fls, work):
    """Tệp của gói mà lần dựng đã nạp (theo -recorder), không tính tệp TeX sinh ra."""
    if not fls.is_file():
        return []
    found = set()
    for line in fls.read_text(encoding="utf-8", errors="replace").splitlines():
        if line.startswith("INPUT "):
            path = Path(os.path.normpath(work / line[6:]))
            if path.is_relative_to(work) and path.is_file():
                found.add(path.relative_to(work).as_posix())
    return sorted(n for n in found if not n.startswith(("build/", "fonts/")))


def compile_doc(work, manifest, task, out):
    """Biên dịch tới khi ổn định. Trả kết quả gồm trạng thái, lỗi đầu tiên, số trang, cảnh báo."""
    doc = task["doc"]
    if task["theme"]:
        source = work / doc
        variant = source.with_name(f"{source.stem}-{task['theme']}.tex")
        variant.write_text(with_theme(source.read_text(encoding="utf-8"), manifest, task["theme"]), encoding="utf-8")
        doc = variant.relative_to(work).as_posix()
    build = work / "build" / task["stem"]
    build.mkdir(parents=True)
    started = time.monotonic()
    command = ["latexmk", "-norc", "-r", ".latexmkrc", "-e", IGNORE_FONT_CACHE, "-pdflua", "-interaction=nonstopmode", "-halt-on-error",
               "-file-line-error", "-recorder", f"-outdir={build.relative_to(work).as_posix()}", f"-auxdir={build.relative_to(work).as_posix()}", doc]
    try:
        done = subprocess.run(command, cwd=work, env=tex_env(work, doc), capture_output=True, text=True,
                              errors="replace", timeout=TIMEOUT)
        code, said = done.returncode, done.stdout + done.stderr
    except subprocess.TimeoutExpired:
        code, said = "timeout", ""
    log = build / (Path(doc).stem + ".log")
    pdf = build / (Path(doc).stem + ".pdf")
    result = {**task, "seconds": round(time.monotonic() - started, 1), "ok": code == 0 and pdf.is_file()}
    text = log.read_text(encoding="utf-8", errors="replace") if log.is_file() else ""
    missing = re.findall(r"^Missing character: There is no (\S+)(?: \([^)]*\))? in font ([^!\n]{0,60})", text, re.M)
    result["missing_chars"] = len(missing)
    result["missing_sample"] = [" ".join(m) for m in sorted(set(missing))[:6]]
    result["loaded"] = loaded_files(build / (Path(doc).stem + ".fls"), work)
    if not result["ok"]:
        result["error"] = f"quá {TIMEOUT} giây" if code == "timeout" else first_error(log, said)
        (out / "logs").mkdir(parents=True, exist_ok=True)
        (out / "logs" / f"{task['stem']}.latexmk.txt").write_text(said[-6000:], encoding="utf-8")
        if log.is_file():
            shutil.copy(log, out / "logs" / f"{task['stem']}.log")
        return result, None
    return result, pdf


# --- so ảnh ---------------------------------------------------------------------------------------

def render(pdf, folder):
    folder.mkdir(parents=True, exist_ok=True)
    subprocess.run(["pdftoppm", "-r", str(DPI), "-png", str(pdf), str(folder / "p")], check=True, capture_output=True)
    return sorted(folder.glob("p-*.png"))


def same_image(first, second):
    if first.read_bytes() == second.read_bytes():
        return True
    import numpy
    from PIL import Image
    a, b = (numpy.asarray(Image.open(p).convert("RGB"), dtype="int16") for p in (first, second))
    if a.shape != b.shape:
        return False
    return int((abs(a - b).max(axis=2) > LEVEL).sum()) <= PIXELS


def compare(old, new, sheet=None):
    """Danh sách trang khác nhau (số thứ tự từ 1), kể cả trang thừa hoặc thiếu."""
    with tempfile.TemporaryDirectory() as temp:
        a, b = render(old, Path(temp) / "a"), render(new, Path(temp) / "b")
        changed = [i + 1 for i in range(max(len(a), len(b)))
                   if i >= len(a) or i >= len(b) or not same_image(a[i], b[i])]
        if changed and sheet:
            side_by_side(a, b, changed, sheet)
        return {"old_pages": len(a), "pages": len(b), "changed": changed}


def side_by_side(old, new, pages, target, limit=8):
    """Mỗi hàng một trang khác: bên trái bản chuẩn, bên phải bản mới."""
    from PIL import Image
    rows = [[Image.open(side[i - 1]).convert("RGB") if i <= len(side) else None for side in (old, new)]
            for i in pages[:limit]]
    width = max(im.width for row in rows for im in row if im)
    height = max(im.height for row in rows for im in row if im)
    board = Image.new("RGB", (2 * width + 10, len(rows) * (height + 10)), "gray")
    for y, row in enumerate(rows):
        for x, image in enumerate(row):
            if image:
                board.paste(image, (x * (width + 10), y * (height + 10)))
    target.parent.mkdir(parents=True, exist_ok=True)
    board.save(target, quality=80)


# --- lỗi gài sẵn ----------------------------------------------------------------------------------

def self_test(library_root, work, out):
    """Gài lỗi vào bản sao của gói thật: mỗi lỗi phải làm ảnh khác, bản không sửa phải trùng."""
    root = next(r for r in check.discover(library_root) if check.key_of(r) == "book-09")
    manifest, native = check.load_manifest(root), "tests/cases/native.tex"
    task = next(t for t in tasks_of(manifest) if t["doc"] == native)
    hierarchy, tokens = "src/modules/calcet-hierarchy.sty", "src/modules/calcet-tokens.sty"
    cases = {
        "gốc": None,
        "không sửa": None,
        "sai số chương": (hierarchy, r"\setcounter{chapter}{-1}", r"\setcounter{chapter}{0}"),
        "đổi màu": (tokens, "{COL-01}{red}{B1221F}", "{COL-01}{red}{1F22B1}"),
        "lệch khung": (native, r"\begin{document}", r"\begin{document}\hoffset=3pt "),
        "mất lời giải": (native, "\n  \\calcet@solution Ta có", "\n  Ta có"),
    }

    def one(item):
        index, (name, change) = item
        copy = prepare(root, manifest, work / f"selftest-{index}")
        if change:
            path = copy / change[0]
            text = path.read_text(encoding="utf-8")
            if text.count(change[1]) != 1:
                return name, None, "không gài được lỗi"
            path.write_text(text.replace(change[1], change[2]), encoding="utf-8")
        result, pdf = compile_doc(copy, manifest, task, out)
        return name, pdf, result.get("error", "")

    with ThreadPoolExecutor(JOBS) as pool:
        built = {name: (pdf, error) for name, pdf, error in pool.map(one, enumerate(cases.items()))}
    problems = []
    for name in cases:
        pdf, error = built[name]
        if pdf is None:
            problems.append(f"{name}: {error}")
        elif name != "gốc" and built["gốc"][0]:
            different = bool(compare(built["gốc"][0], pdf)["changed"])
            if different != (name != "không sửa"):
                problems.append(f"{name}: {'ảnh khác dù không sửa' if different else 'KHÔNG bị bắt'}")
    return problems


# --- chạy -----------------------------------------------------------------------------------------

def library_for(root, manifest, work):
    """Thư viện tính toán đã bung, chung cho mọi gói của một lượt chạy; None nếu gói không dùng."""
    if not uses_compute(root, manifest):
        return None
    dest = work / "tc-compute"
    return dest if dest.is_dir() else compute_library(dest)


def run_package(root, manifest, work, out):
    who = check.key_of(root)
    dest = out / who
    dest.mkdir(parents=True, exist_ok=True)
    copy = prepare(root, manifest, work / who, library_for(root, manifest, work))
    tasks = tasks_of(manifest)

    def one(task):
        result, pdf = compile_doc(copy, manifest, task, dest)
        if pdf is None:
            return result
        shutil.copy(pdf, dest / f"{task['stem']}.pdf")
        baseline = root / BASELINE / f"{task['stem']}.pdf"
        if baseline.is_file():
            sheet = dest / "changed" / f"{task['stem']}.jpg"
            result.update(compare(baseline, pdf, sheet), against="baseline")
            if result["changed"] and settles(lambda: rebuild(copy, manifest, task, dest, baseline)):
                result.update(unstable=result["changed"], changed=[])
        elif not task["theme"] and (root / task["doc"]).with_suffix(".pdf").is_file():
            result.update(compare((root / task["doc"]).with_suffix(".pdf"), pdf,
                                  dest / "changed" / f"{task['stem']}.jpg"), against="original")
        else:
            result.update(compare(pdf, pdf), against="none")
        return result

    with ThreadPoolExecutor(JOBS) as pool:
        return list(pool.map(one, tasks))


RETRIES = 2


def settles(attempt):
    """Ảnh khác bản chuẩn: dựng lại từ đầu vài lần. Lỗi thật thì lần nào cũng khác; chỉ dao động của LuaTeX
    (thứ tự bảng băm Lua ngẫu nhiên, thấy ở chỉ số dưới của Garamond-Math) mới có lần trùng."""
    return any(attempt() for _ in range(RETRIES))


def rebuild(work, manifest, task, out, baseline):
    shutil.rmtree(work / "build" / task["stem"])
    _, pdf = compile_doc(work, manifest, task, out)
    return pdf is not None and not compare(baseline, pdf)["changed"]


def is_green(results):
    return all(r["ok"] and not r.get("missing_chars") and r["against"] == "baseline" and not r["changed"] for r in results)


def command_run(args):
    out, work = Path(args.out).resolve(), Path(tempfile.mkdtemp(prefix="ts-"))
    out.mkdir(parents=True, exist_ok=True)
    cache = Path(args.cache).resolve() if args.cache else None
    roots = check.discover()
    if args.only:
        roots = [r for r in roots if check.key_of(r) in args.only.split(",")]
    index, total = map(int, args.shard.split("/"))
    green = True
    for root in roots[index - 1::total]:
        who, manifest, key = check.key_of(root), check.load_manifest(root), cache_key(root)
        stored = cache / f"{key}.json" if cache else None
        if stored and stored.is_file() and not args.fresh:
            data = {**json.loads(stored.read_text(encoding="utf-8")), "reused": True}
        else:
            try:
                data = {"package": who, "docs": run_package(root, manifest, work, out)}
            except (OSError, ValueError, subprocess.SubprocessError) as error:
                data = {"package": who, "docs": [{"doc": "-", "stem": "-", "ok": False, "error": str(error)}]}
            data["green"] = is_green(data["docs"])
            if stored and data["green"]:
                cache.mkdir(parents=True, exist_ok=True)
                stored.write_text(json.dumps(data, ensure_ascii=False), encoding="utf-8")
        green = green and data["green"]
        (out / f"{who}.json").write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding="utf-8")
        if who == "book-09" and not data.get("reused"):
            problems = self_test(check.LIBRARY, work, out / who)
            green = green and not problems
            (out / "selftest.json").write_text(json.dumps(problems, ensure_ascii=False), encoding="utf-8")
    shutil.rmtree(work, ignore_errors=True)
    return 0 if green else 1


def report_lines(folder):
    """Bản gọn: mỗi gói xanh góp chung một dòng, mỗi lỗi một dòng, lỗi giống nhau gộp lại."""
    data = [json.loads(p.read_text(encoding="utf-8")) for p in sorted(folder.rglob("book-*.json"))]
    lines, errors, pages, docs = [], {}, 0, 0
    for item in data:
        for doc in item["docs"]:
            docs += 1
            pages += doc.get("pages", 0)
            where = f"{item['package']}/{doc['stem']}"
            if not doc["ok"]:
                errors.setdefault(doc["error"], []).append(where)
            elif doc.get("missing_chars"):
                errors.setdefault(f"mất ký tự vì phông không có: {'; '.join(doc.get('missing_sample', []))}", []).append(where)
            elif doc["against"] == "baseline" and doc["changed"]:
                errors.setdefault(f"ảnh khác bản chuẩn, trang {short(doc['changed'])}", []).append(where)
            elif doc.get("unstable"):
                lines.append(f"DAO ĐỘNG {where}: trang {short(doc['unstable'])} khác ở lần đầu, dựng lại thì trùng")
            elif doc["against"] == "original":
                state = "trùng PDF gốc" if not doc["changed"] else \
                    f"khác PDF gốc {len(doc['changed'])}/{doc['old_pages']} trang (nay {doc['pages']} trang)"
                lines.append(f"CHƯA CÓ BẢN CHUẨN {where}: {state}")
            elif doc["against"] == "none":
                lines.append(f"CHƯA CÓ BẢN CHUẨN {where}: {doc['pages']} trang")
    top = [f"LỖI {what} · {len(w)}: {', '.join(w)}" for what, w in errors.items()]
    for path in folder.rglob("selftest.json"):
        problems = json.loads(path.read_text(encoding="utf-8"))
        top += [f"BỘ KIỂM HỎNG {p}" for p in problems]
        if not problems:
            lines.append("Lỗi gài sẵn: bắt đủ, bản không sửa trùng ảnh")
    found, missing = {i["package"] for i in data}, []
    missing = [check.key_of(r) for r in check.discover() if check.key_of(r) not in found]
    if missing:
        top.append(f"LỖI không có kết quả: {', '.join(missing)}")
    lines = top + lines
    if len(lines) > check.MAX_LINES - 1:
        lines = lines[:check.MAX_LINES - 2] + [f"... còn {len(lines) - check.MAX_LINES + 2} dòng, xem summary.json"]
    reused = sum(1 for i in data if i.get("reused"))
    lines.append(f"T1: {sum(1 for i in data if i['green'])}/{len(data)} gói xanh · {reused} dùng lại kết quả · {docs} tài liệu · {pages} trang")
    return lines, bool(top) or any(not i["green"] for i in data)


def bench_lines(folder):
    rows = [r for p in sorted(folder.rglob("bench-*.json")) for r in json.loads(p.read_text(encoding="utf-8"))]
    if not rows:
        return []
    lines = ["Tốc độ, giây (trung vị): lớp gốc / nạp gói / một lượt showcase; dòng dưới: thời gian riêng của tệp tốn nhất"]
    for r in sorted(rows, key=lambda r: r["package"]):
        lines.append(f"  {r['package']}: {r['plain']} / {r['load']} / {r['showcase']}")
        parts = sorted(r.get("parts", {}).items(), key=lambda kv: -kv[1])[:12]
        if parts:
            lines.append("      " + " · ".join(f"{k} {v:.2f}" for k, v in parts))
            fonts = r.get("fonts", [])
            lines.append(f"      phông: {len(fonts)} lần nạp, {sum(f[2] for f in fonts):.2f} giây")
    return lines


def command_bless(args):
    """Chép PDF từ kết quả CI thành bản chuẩn, chỉ cho tài liệu dựng được."""
    count = 0
    for path in sorted(Path(args.folder).rglob("book-*.json")):
        data = json.loads(path.read_text(encoding="utf-8"))
        if args.only and data["package"] not in args.only.split(","):
            continue
        root = next(r for r in check.discover() if check.key_of(r) == data["package"])
        good = [d["stem"] for d in data["docs"] if d["ok"]]
        target = root / BASELINE
        target.mkdir(parents=True, exist_ok=True)
        for old in target.glob("*.pdf"):
            if old.stem not in {d["stem"] for d in data["docs"]}:
                old.unlink()
        for stem in good:
            source = path.with_suffix("") / f"{stem}.pdf"
            old = target / source.name
            if not old.is_file() or compare(old, source)["changed"]:
                shutil.copy(source, old)
                count += 1
    print(f"đã chốt {count} bản chuẩn mới")
    return 0


def short(pages):
    return ", ".join(map(str, pages[:8])) + (f"... ({len(pages)} trang)" if len(pages) > 8 else "")


def command_report(args):
    folder = Path(args.folder)
    folder.mkdir(parents=True, exist_ok=True)
    lines, bad = report_lines(folder)
    data = [json.loads(p.read_text(encoding="utf-8")) for p in sorted(folder.rglob("book-*.json"))]
    (folder / "summary.json").write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding="utf-8")
    print("\n".join(bench_lines(folder) + lines))
    return 1 if bad else 0


# --- đo tốc độ ------------------------------------------------------------------------------------

# Ghi giờ mỗi khi mở và đóng một tệp trong lúc nạp, để biết thời gian nằm ở tệp nào.
TRACE = r"""\directlua{
  tstrace = io.open("trace.txt", "w")
  function tsmark(kind, name) tstrace:write(kind, " ", os.gettimeofday(), " ", name, "\string\n") end
  tsmark("=", "bat-dau")
  local name = luatexbase.callback_descriptions("define_font")[1]
  local load = luatexbase.remove_from_callback("define_font", name)
  luatexbase.add_to_callback("define_font", function(font, size, ...)
    local from = os.gettimeofday()
    local result = load(font, size, ...)
    tstrace:write("f ", os.gettimeofday() - from, " ", size, " ", font, "\string\n")
    return result
  end, name)}
\AddToHook{file/before}{\directlua{tsmark("<", "\luaescapestring{\CurrentFile}")}}
\AddToHook{file/after}{\directlua{tsmark(">", "\luaescapestring{\CurrentFile}")}}
\AddToHook{begindocument/before}{\directlua{tsmark("<", "(mở văn bản)")}}
\AddToHook{begindocument/end}{\directlua{tsmark(">", "(mở văn bản)") tstrace:flush()}}
\input{load.tex}
"""


def self_times(text):
    """Thời gian riêng của từng tệp, đã trừ các tệp nó gọi tới."""
    total, stack, last = {}, ["(phần đầu)"], None
    for line in text.splitlines():
        kind, now, name = line.split(" ", 2)
        if kind == "f":
            continue
        now = float(now)
        if last is not None:
            total[stack[-1]] = total.get(stack[-1], 0) + now - last
        last = now
        if kind == "<":
            stack.append(name)
        elif kind == ">" and len(stack) > 1:
            stack.pop()
    return total


def font_times(text):
    """Từng lần nạp phông theo thứ tự: tên kèm đặc tính, cỡ (sp), giây."""
    rows = [line.split(" ", 3)[1:] for line in text.splitlines() if line.startswith("f ")]
    return [[name, int(size), round(float(spent), 4)] for spent, size, name in rows]


def command_bench(args):
    """Trung vị của 5 lần nạp phần mở đầu và 3 lần dựng lại một lượt showcase, chạy lần lượt."""
    out, work = Path(args.out).resolve(), Path(tempfile.mkdtemp(prefix="ts-"))
    out.mkdir(parents=True, exist_ok=True)
    index, total = map(int, args.shard.split("/"))
    rows = []

    def timed(command, copy, doc, repeat):
        values = []
        for _ in range(repeat):
            started = time.monotonic()
            done = subprocess.run(command, cwd=copy, env=tex_env(copy, doc), capture_output=True, timeout=TIMEOUT)
            if done.returncode:
                return None
            values.append(time.monotonic() - started)
        return round(statistics.median(values), 2)

    for root in check.discover()[index - 1::total]:
        manifest = check.load_manifest(root)
        copy = prepare(root, manifest, work / check.key_of(root), library_for(root, manifest, work))
        doc = "examples/showcase.tex"
        head = (copy / doc).read_text(encoding="utf-8").split(r"\begin{document}")[0]
        (copy / "load.tex").write_text(head + "\\begin{document}x\\end{document}\n", encoding="utf-8")
        plain = "\\documentclass{%s}\\begin{document}x\\end{document}\n" % manifest["base"]
        (copy / "plain.tex").write_text(plain, encoding="utf-8")
        flags = ["lualatex", "-interaction=nonstopmode", "-halt-on-error"]
        timed(flags + ["load.tex"], copy, doc, 1)  # làm nóng bộ nhớ phông
        row = {"package": check.key_of(root),
               "plain": timed(flags + ["plain.tex"], copy, doc, 5), "load": timed(flags + ["load.tex"], copy, doc, 5)}
        (copy / "trace.tex").write_text(TRACE, encoding="utf-8")
        runs = []
        for _ in range(3):
            started = time.time()
            if timed(flags + ["trace.tex"], copy, doc, 1) is None:
                break
            ended = time.time()
            text = (copy / "trace.txt").read_text(encoding="utf-8")
            marks = [line for line in text.splitlines() if not line.startswith("f ")]
            first, last = (float(line.split(" ", 2)[1]) for line in (marks[0], marks[-1]))
            runs.append(self_times(text) | {"(khởi động LuaLaTeX)": first - started, "(xuất trang, nhúng phông)": ended - last})
        if runs:
            row["parts"] = {k: round(statistics.median(r.get(k, 0) for r in runs), 3) for k in runs[0]}
            row["fonts"] = font_times(text)
        timed(flags + [doc], copy, doc, 2)
        row["showcase"] = timed(flags + [doc], copy, doc, 3)
        rows.append(row)
    (out / f"bench-{index}.json").write_text(json.dumps(rows, indent=1), encoding="utf-8")
    for row in rows:
        print(row)
    shutil.rmtree(work, ignore_errors=True)
    return 0


def main(argv):
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(dest="command", required=True)
    run = sub.add_parser("run")
    run.add_argument("--out", required=True)
    run.add_argument("--cache")
    run.add_argument("--shard", default="1/1")
    run.add_argument("--only")
    run.add_argument("--fresh", action="store_true", help="bỏ qua kết quả nhớ")
    sub.add_parser("report").add_argument("folder")
    bless = sub.add_parser("bless")
    bless.add_argument("folder")
    bless.add_argument("--only")
    bench = sub.add_parser("bench")
    bench.add_argument("--out", required=True)
    bench.add_argument("--shard", default="1/1")
    args = parser.parse_args(argv)
    return {"run": command_run, "report": command_report, "bench": command_bench, "bless": command_bless}[args.command](args)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
