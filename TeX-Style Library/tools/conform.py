#!/usr/bin/env python3
"""Kiểm lõi tsbook và chữ ký ngữ nghĩa (plan-015, mục 6). `run` chỉ chạy trên CI.

    python tools/conform.py run --out DIR     # dựng conformance/*.tex với mọi style, so chữ ký, thử thông báo
    python tools/conform.py list              # các style và văn bản sẽ chạy
Chỉ dẫn nằm ngay trong chú thích đầu mỗi văn bản: modes, text[<phạm vi>] has|lacks, log has.
Phạm vi là all, một mode, một style, hoặc ghép bằng dấu hai chấm: text[none:teacher]. Cách viết nhãn chỉ đòi ở
style none; nội dung và việc không lộ đáp án thì đòi ở mọi style. So chữ không phân biệt hoa thường.
log[<phạm vi>] has: dòng phải có trong log. themes: all dựng thêm bản giáo viên với từng theme mà gói khai;
tên theme khi đó cũng là phạm vi. Gói của TeX-Compute được bung sẵn vào đường dẫn tìm tệp.
Mỗi gói còn được nạp riêng với từng tùy chọn chung (khai bằng \\BookPackageOptions, xem options.py).
"""
import argparse
import re
import shutil
import statistics
import subprocess
import sys
import tempfile
import time
import unicodedata
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import build  # noqa: E402
import check  # noqa: E402
import new_style  # noqa: E402
import options  # noqa: E402

FOLDER = check.LIBRARY / "conformance"
COMPUTE = check.LIBRARY.parent / "TeX-Compute Library"
SAMPLE = "notebook-99-khung-mau"   # gói thử tạo từ khung mẫu, xem from_template


def styles(library=check.LIBRARY):
    """{định danh: thư mục gói}; `none` là bản dự phòng của lõi. Gói có tsstyle-<id>.def thì được kiểm."""
    found = {"none": None}
    for root in check.discover(library):
        for path in sorted((root / "src" / "def").glob("tsstyle-*.def")):
            found[path.stem.removeprefix("tsstyle-")] = root
    return found


def directives(text):
    """Đọc chỉ dẫn trong chú thích đầu văn bản."""
    found = {"modes": ["student"], "themes": False, "has": [], "lacks": [], "log": [], "logs": []}
    for line in text.splitlines():
        if not line.startswith("%"):
            break
        if m := re.match(r"% modes: (.+)", line):
            found["modes"] = m[1].split()
        elif m := re.match(r"% text\[([\w:-]+)\] (has|lacks): (.+)", line):
            found[m[2]].append((m[1], [x.strip() for x in m[3].split(" | ")]))
        elif line == "% themes: all":
            found["themes"] = True
        elif m := re.match(r"% log\[([\w:-]+)\] has: (.+)", line):
            found["logs"].append((m[1], m[2]))
        elif m := re.match(r"% log has: (.+)", line):
            found["log"].append(m[1])
    return found


def squash(text):
    """Bỏ khác biệt về khoảng trắng, ngắt dòng và chữ hoa thường."""
    return re.sub(r"\s+", "", unicodedata.normalize("NFC", text)).casefold()


def unwrap(log):
    """Nối các dòng mà LaTeX ngắt trong một thông báo: '(tên gói)   chữ tiếp theo'."""
    return re.sub(r"\n\([\w-]+\)\s+", " ", log)


def in_scope(scope, *names):
    return set(scope.split(":")) <= {"all", *names}


def text_problems(rules, style, mode, text):
    text, found = squash(text), []
    for kind, wanted in (("has", True), ("lacks", False)):
        for scope, items in rules[kind]:
            if in_scope(scope, style, mode):
                found += [f"{'thiếu' if wanted else 'lộ'} chữ '{x}'" for x in items if (squash(x) in text) != wanted]
    return found


def first_difference(old, new):
    a, b = old.splitlines(), new.splitlines()
    for i in range(max(len(a), len(b))):
        x, y = a[i] if i < len(a) else "(hết)", b[i] if i < len(b) else "(hết)"
        if x != y:
            return f"chữ ký dòng {i + 1}: cần '{x}', được '{y}'"
    return ""


def with_options(text, style, mode, theme=""):
    options = f"style={style},mode={mode}" + (f",theme={theme}" if theme else "")
    text, n = re.subn(r"style=none,mode=student", options, text, count=1)
    if n != 1:
        raise ValueError("văn bản phải có [style=none,mode=student")
    return text


def compute_library(dest):
    """Bung mã nguồn .dtx của TeX-Compute bằng docstrip, cùng quy tắc đặt tên với build-common.lua."""
    dest.mkdir(parents=True)
    sources = [p for name in ("src", "drivers") for p in sorted(COMPUTE.glob(f"*/{name}/*.dtx"))]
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


def prepare(root, manifest, work, compute):
    if root is None:
        work.mkdir(parents=True)
        (work / ".latexmkrc").write_text("$pdf_mode = 4;\n", encoding="utf-8")
    else:
        build.prepare(root, manifest, work)
    shutil.copytree(build.CORE, work / "src" / "tsbook-core", ignore=shutil.ignore_patterns("docs"), dirs_exist_ok=True)
    shutil.copytree(compute, work / "src" / "tc-compute")
    return work


def run_one(work, manifest, style, name, mode, theme, out):
    """Một lần dựng: trả (nhãn, danh sách lỗi, chữ ký)."""
    source = (FOLDER / f"{name}.tex").read_text(encoding="utf-8")
    stem = f"{name}-{mode}" + (f"-{theme}" if theme else "")
    (work / f"{stem}.tex").write_text(with_options(source, style, mode, theme), encoding="utf-8")
    dest = out / style
    dest.mkdir(parents=True, exist_ok=True)
    result, pdf = build.compile_doc(work, manifest, {"doc": f"{stem}.tex", "theme": "", "stem": stem}, dest)
    label = f"{style}/{stem}"
    if pdf is None:
        return label, [result["error"]], None
    shutil.copy(pdf, dest / f"{stem}.pdf")
    signature = pdf.with_suffix(".sig").read_text(encoding="utf-8")
    (dest / f"{stem}.sig").write_text(signature, encoding="utf-8")
    text = subprocess.run(["pdftotext", "-layout", str(pdf), "-"], capture_output=True, text=True, check=True).stdout
    rules = directives(source)
    problems = text_problems(rules, style, mode, text)
    if result["missing_chars"]:
        problems.append(f"mất ký tự: {'; '.join(result['missing_sample'])}")
    log = pdf.with_suffix(".log").read_text(encoding="utf-8", errors="replace")
    said = squash(log)
    problems += [f"log không có: {x}" for scope, x in rules["logs"] if in_scope(scope, style, mode, theme or "default") and squash(x) not in said]
    if "undefined references" in log or "multiply defined" in log:
        problems.append("nhãn thiếu hoặc trùng")
    golden = FOLDER / "expected" / f"{name}.sig"
    if not golden.is_file():
        problems.append("chưa có chữ ký chuẩn")
    elif text := first_difference(golden.read_text(encoding="utf-8"), signature):
        problems.append(text)
    if problems:
        (dest / "logs").mkdir(exist_ok=True)
        shutil.copy(pdf.with_suffix(".log"), dest / "logs" / f"{stem}.log")
    return label, problems, signature


def run_message(work, path):
    """Văn bản ngắn phải ghi đúng các dòng đã nêu vào log: thông báo lỗi, giá trị adapter nhận được."""
    rules = directives(path.read_text(encoding="utf-8"))
    folder = work / f"msg-{path.stem}"
    folder.mkdir()
    shutil.copy(path, folder)
    env = build.tex_env(work, "x.tex")
    env["TEXINPUTS"] = f".:{work}/src//:"
    subprocess.run(["lualatex", "-interaction=nonstopmode", path.name], cwd=folder, env=env, capture_output=True, timeout=120)
    log = folder / f"{path.stem}.log"
    text = squash(unwrap(log.read_text(encoding="utf-8", errors="replace"))) if log.is_file() else ""
    missing = [x for x in rules["log"] if squash(x) not in text]
    return f"thông báo {path.stem}", [f"log không có: {x}" for x in missing] + ([] if rules["log"] else ["thiếu dòng 'log has'"])


PAPER = {"a4": (595, 842), "a5": (420, 595), "b5": (499, 709), "letter": (612, 792)}   # pt, làm tròn


def paper_size(value):
    """Khổ giấy theo pt; khổ riêng viết rộng x cao, dưới 100 là cm (19x27), còn lại là mm (210x275)."""
    if m := re.fullmatch(r"(\d+)x(\d+)", value):
        unit = 72 / 25.4 * (10 if int(m[1]) < 100 else 1)
        return int(m[1]) * unit, int(m[2]) * unit
    return PAPER.get(value)


def run_option(work, manifest, table, option):
    """Nạp gói gốc với một tùy chọn chung: phải nhận đúng như gói khai, và khổ giấy phải đúng số đo."""
    name = manifest["name"]
    stem = "opt-" + option.replace("=", "-")
    head = (f"\\documentclass[{option}]{{{name}}}" if manifest["kind"] == "class"
            else f"\\documentclass{{{manifest['base']}}}\\usepackage[{option}]{{{name}}}")
    (work / f"{stem}.tex").write_text(head + "\n\\begin{document}x\\end{document}\n", encoding="utf-8")
    done = subprocess.run(["lualatex", "-interaction=nonstopmode", "-halt-on-error", f"{stem}.tex"], cwd=work,
                          env=build.tex_env(work, f"{stem}.tex"), capture_output=True, timeout=120)
    path = work / f"{stem}.log"
    log = unwrap(path.read_text(encoding="utf-8", errors="replace")) if path.is_file() else ""
    label, found = f"{manifest['id']}/{option}", []
    # Phông bản quyền không có trên CI: gói nhận tùy chọn rồi báo thiếu phông là đúng.
    if done.returncode and not (option == "fonts=licensed" and re.search(r"^! .*font", log, re.M | re.I)):
        error = next((x for x in log.splitlines() if x.startswith("!")), "không rõ")
        found.append(f"tùy chọn chung làm hỏng biên dịch: {error}")
    refused = squash(f"'{option}' khong co trong goi nay") in squash(log)
    if refused == options.accepts(table, option):
        found.append("tùy chọn chung: cảnh báo không khớp phần gói khai")
    if m := re.search(r"Unused global option|[Uu]nknown (?:class |package )?option", log):
        found.append(f"tùy chọn chung bị coi là lạ: {m.group()}")
    key, value = option.split("=")
    paper = paper_size(value) if key == "paper" else None
    if paper and not refused and not done.returncode:
        info = subprocess.run(["pdfinfo", f"{stem}.pdf"], cwd=work, capture_output=True, text=True).stdout
        size = [float(x) for x in re.search(r"Page size:\s+([\d.]+) x ([\d.]+)", info).groups()]
        if any(abs(a - b) > 1 for a, b in zip(size, paper)):
            found.append(f"paper={value} ra khổ {size[0]:.0f} x {size[1]:.0f} pt")
    return label, found


def run_refusal(work, manifest, engine):
    """Dùng nhầm máy biên dịch thì phải dừng bằng đúng một thông báo của tsengine, không phải bằng lỗi khác."""
    folder = work / f"refuse-{engine}"
    folder.mkdir()
    head = (f"\\documentclass{{{manifest['name']}}}" if manifest.get("kind") == "class"
            else f"\\documentclass{{{manifest['base']}}}\\usepackage{{{manifest['name']}}}" if manifest else "\\documentclass{tsbook}")
    (folder / "x.tex").write_text(head + "\n\\begin{document}x\\end{document}\n", encoding="utf-8")
    env = build.tex_env(work, "x.tex")
    env["TEXINPUTS"] = f".:{work}/src//:"
    subprocess.run([engine, "-interaction=nonstopmode", "x.tex"], cwd=folder, env=env, capture_output=True, timeout=120)
    path = folder / "x.log"
    log = unwrap(path.read_text(encoding="utf-8", errors="replace")) if path.is_file() else ""
    errors = [x for x in log.splitlines() if x.startswith("!")]
    fine = "hay bien dich bang lenh lualatex".replace(" ", "") in squash(log) and "tsengine" in "".join(errors[:1])
    return f"{manifest.get('id', 'none')}/{engine}", [] if fine else [f"máy khác không bị từ chối rõ ràng: {errors[:1] or 'không có lỗi'}"]


def from_template(library):
    """Gói tạo từ khung mẫu, đi qua cùng các phép thử như gói thật để khung không hỏng mà không ai biết."""
    for name in ("conformance", str(new_style.TEMPLATE)):
        shutil.copytree(check.LIBRARY / name, library / name)
    return new_style.create(library, "notebook", "khung-mau", "kmx", "Gói thử từ khung mẫu", 99)


def run_showcase(work, manifest, task, out):
    """Tài liệu chuẩn của gói tạo từ khung mẫu, chưa có ảnh để so nên chỉ cần dựng sạch."""
    out.mkdir(parents=True, exist_ok=True)
    result, pdf = build.compile_doc(work, manifest, task, out)
    if pdf is None:
        return [result["error"]]
    shutil.copy(pdf, out / f"{task['stem']}.pdf")
    return [f"mất ký tự: {'; '.join(result['missing_sample'])}"] if result["missing_chars"] else []


def load_time(work):
    """Trung vị 5 lần: lớp book so với tsbook style=none."""
    rows = {}
    for name, line in (("book", r"\documentclass{book}\usepackage{xcolor}"), ("tsbook", r"\documentclass{tsbook}")):
        (work / f"t-{name}.tex").write_text(line + "\\begin{document}x\\end{document}\n", encoding="utf-8")
        values = []
        for _ in range(6):
            started = time.monotonic()
            subprocess.run(["lualatex", "-interaction=batchmode", f"t-{name}.tex"], cwd=work,
                           env=build.tex_env(work, "x.tex"), capture_output=True, timeout=120)
            values.append(time.monotonic() - started)
        rows[name] = statistics.median(values[1:])
    return f"Thời gian nạp: book {rows['book']:.2f} s, tsbook {rows['tsbook']:.2f} s (+{rows['tsbook'] - rows['book']:.2f} s)"


def command_run(args):
    out, temp = Path(args.out).resolve(), Path(tempfile.mkdtemp(prefix="tsc-"))
    out.mkdir(parents=True, exist_ok=True)
    part, parts = map(int, args.shard.split("/"))
    first = part == 1   # việc của riêng lõi (văn bản thông báo, thời gian nạp) chỉ làm một lần
    chosen = dict(list(styles().items())[part - 1::parts])
    if first:
        chosen[SAMPLE] = from_template(temp / "library")
    refusals, probes, contract = [], [], options.load_contract(check.LIBRARY)
    jobs, natives, core, compute = [], [], None, compute_library(temp / "tc-compute")
    for style, root in chosen.items():
        manifest = check.load_manifest(root) if root else {}
        work = prepare(root, manifest, temp / style, compute)
        core = core or work
        refusals += [(work, manifest, engine) for engine in ("pdflatex", "xelatex")]
        if root:
            table = options.declared(root, manifest)
            probes += [(work, manifest, table, x) for x in options.probes(contract, table)]
        natives += [(work, manifest, x, out / style) for x in build.tasks_of(manifest)] if style == SAMPLE else []
        for path in sorted(FOLDER.glob("*.tex")):
            rules = directives(path.read_text(encoding="utf-8"))
            jobs += [(work, manifest, style, path.stem, mode, "", out) for mode in rules["modes"]]
            if rules["themes"]:
                jobs += [(work, manifest, style, path.stem, "teacher", theme, out)
                         for theme in manifest.get("theme", {}).get("names", [])[1:]]
    bad, count = {}, 0
    with ThreadPoolExecutor(build.JOBS) as pool:
        for label, problems, _ in pool.map(lambda job: run_one(*job), jobs):
            count += 1
            for text in problems:
                bad.setdefault(text, []).append(label)
        for test, cases in ((run_option, probes), (run_refusal, refusals)):
            for label, problems in pool.map(lambda job: test(*job), cases):
                for text in problems:
                    bad.setdefault(text, []).append(label)
        for job, problems in zip(natives, pool.map(lambda job: run_showcase(*job), natives)):
            for text in problems:
                bad.setdefault(text, []).append(f"{SAMPLE}/{job[2]['stem']}")
        messages = sorted((FOLDER / "messages").glob("*.tex")) if first else []
        for label, problems in pool.map(lambda p: run_message(core, p), messages):
            for text in problems:
                bad.setdefault(text, []).append(label)
    lines = [f"LỖI {what} · {len(w)}: {', '.join(w)}" for what, w in bad.items()][:check.MAX_LINES]
    if first:
        lines.append(load_time(core))
    lines.append(f"Lõi {args.shard}: {', '.join(chosen)} · {count} lượt dựng · {len(probes)} lần thử tùy chọn · {len(refusals)} lần thử máy khác"
                 + (f" · {len(messages)} văn bản thử thông báo" if first else "") + f" · {len(bad)} loại lỗi")
    print("\n".join(lines))
    (out / "conform.txt").write_text("\n".join(lines) + "\n", encoding="utf-8")
    shutil.rmtree(temp, ignore_errors=True)
    return 1 if bad else 0


def main(argv):
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(dest="command", required=True)
    run = sub.add_parser("run")
    run.add_argument("--out", required=True)
    run.add_argument("--shard", default="1/1", help="phần i/n của danh sách style")
    sub.add_parser("list")
    args = parser.parse_args(argv)
    if args.command == "run":
        return command_run(args)
    for style, root in styles().items():
        print(style, root.name if root else "(lõi)")
    print(" ".join(p.stem for p in sorted(FOLDER.glob("*.tex"))))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
