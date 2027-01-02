"""Biên dịch ví dụ, demo và đổi trang thành ảnh. Phần TeX chỉ chạy trên GitHub Actions."""
import os
import re
import shutil
import subprocess
import zipfile
from concurrent.futures import ThreadPoolExecutor

import sources
import build  # noqa: E402  tools/ của TeX-Style Library, sources.py đã thêm vào sys.path
import conform  # noqa: E402

JOBS = os.cpu_count() or 2
DPI, COVER_DPI, QUALITY = 110, 72, 82

HEAD = r"""\documentclass[11pt]{article}
\usepackage{amsmath,amssymb,fontspec}
\usepackage[draw]{%s}
\newsavebox\GuideBox
\newlength\GuideRim \setlength\GuideRim{3pt}
\newcommand\GuideShip{%%
  \global\pagewidth=\dimexpr\wd\GuideBox+2\GuideRim\relax
  \global\pageheight=\dimexpr\ht\GuideBox+\dp\GuideBox+2\GuideRim\relax
  \global\hoffset=\dimexpr\GuideRim-1in\relax \global\voffset=\hoffset
  \shipout\box\GuideBox}
\newenvironment{GuidePage}{\begin{lrbox}{\GuideBox}\begin{minipage}{11.5cm}\setlength\parskip{5pt}}{\end{minipage}\end{lrbox}\GuideShip}
\ExplSyntaxOn
\iow_new:N \g_guide_iow
\iow_open:Nn \g_guide_iow { \c_sys_jobname_str .val }
\cs_new_protected:Npn \GuideValues #1#2#3
  {
    \tc_store_fields:nN {#3} \l_tmpa_seq
    \seq_map_inline:Nn \l_tmpa_seq
      { \iow_now:Ne \g_guide_iow { #1 | ##1 | \use:c { #2 Val } { #3.##1 } } }
  }
\ExplSyntaxOff
\begin{document}
"""


def twin_lines(x, prefix, side):
    """Ghi giá trị của các đối tượng có hai cách viết: '<' là gọi theo tên, '>' là viết thẳng."""
    return [f"\\GuideValues{{{x['key']}{side}{name}}}{{{prefix}}}{{{name}}}" for name in x["twins"]]


def check_twins(data, values):
    """Hai cách viết của một ví dụ phải cho cùng giá trị ở mọi trường kết quả khai trong package.toml."""
    odd = []
    for x in (x for thing in data["objects"] for x in thing["examples"]):
        for name, fields in x["twins"].items():
            one, two = (values.get(f"{x['key']}{side}{name}", {}) for side in "<>")
            odd += [f"{x['key']} ({x['title']}), {name}.{f}: {one.get(f)} khác {two.get(f)}" for f in fields if one.get(f) != two.get(f)]
            odd += [] if one else [f"{x['key']}: không đọc được giá trị của {name}"]
    if odd:
        raise sources.Problem(f"{data['name']}: hai cách viết cho kết quả khác nhau\n" + "\n".join(odd[:40]))


def example_document(data, themes):
    """Một tài liệu cho mỗi gói. Trả (mã TeX, [vai trò từng trang])."""
    lines, pages = [HEAD % data["name"]], []
    for thing in data["objects"]:
        for x in thing["examples"]:
            lines += ["\\begin{GuidePage}", x["code"], "\\end{GuidePage}"]
            lines += [f"\\GuideValues{{{x['key']}}}{{{data['prefix']}}}{{{x['ids'][0]}}}"] if x["ids"] else []
            pages.append((x["key"], ""))
            lines += twin_lines(x, data["prefix"], "<")
            for theme in [*themes, "bw"] if x["draws"] else []:
                pick = "mode=bw" if theme == "bw" else f"name={theme}"
                figure = "\n".join(x["draws"])
                lines += [f"\\begingroup\\TCTheme{{{pick}}}", "\\setbox\\GuideBox\\hbox{%", figure + "%", "}\\GuideShip\\endgroup"]
                pages.append((x["key"], theme))
            if x["direct"]:
                lines += ["\\setbox\\GuideBox\\hbox{\\begin{minipage}{11.5cm}", x["direct"] + "\\end{minipage}}", *twin_lines(x, data["prefix"], ">")]
        for x in thing["scenes"]:
            lines += [*x["solve"], "\\setbox\\GuideBox\\hbox{%", x["draw"] + "%", "}\\GuideShip"]
            pages.append((x["key"], ""))
    return "\n".join([*lines, "\\end{document}", ""]), pages


def read_values(text):
    """Tệp .val: 'ví dụ|trường|giá trị' mỗi dòng."""
    found = {}
    for line in text.splitlines():
        key, _, rest = line.partition("|")
        field, _, value = rest.partition("|")
        found.setdefault(key.strip(), {})[field.strip()] = value.strip()
    return found


def lualatex(label, text, compute, work, stem):
    """Biên dịch một tài liệu chỉ dùng gói tính toán. Trả đường dẫn PDF; lỗi TeX hay mất ký tự thì dừng."""
    work.mkdir(parents=True, exist_ok=True)
    (work / f"{stem}.tex").write_text(text, encoding="utf-8")
    env = dict(os.environ, TEXINPUTS=f".:{compute}//:", LUAINPUTS=f".:{compute}//:", max_print_line="1000", SOURCE_DATE_EPOCH="1767225600")
    subprocess.run(["lualatex", "-interaction=nonstopmode", "-file-line-error", f"{stem}.tex"], cwd=work, env=env,
                   capture_output=True, timeout=900)
    log = (work / f"{stem}.log").read_text(encoding="utf-8", errors="replace")
    errors = re.findall(r"^(?:!|\S+\.\w+:\d+:) .+(?:\n.+){0,2}", log, re.M)
    if errors or not (work / f"{stem}.pdf").is_file():
        raise sources.Problem(f"{label} lỗi TeX:\n" + "\n".join(errors[:12] or [log[-1500:]]))
    if lost := re.findall(r"^Missing character: .+", log, re.M):
        raise sources.Problem(f"{label} mất ký tự: {lost[0]}")
    return work / f"{stem}.pdf"


def pack_library(compute, path):
    """Đóng gói mọi tệp người dùng cần để biên dịch, đặt phẳng trong một thư mục."""
    path.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(path, "w", zipfile.ZIP_DEFLATED) as pack:
        for file in sorted(p for p in compute.rglob("*") if p.suffix in (".sty", ".tex", ".lua")):
            pack.write(file, file.name)


def pack_style(root, compute, path):
    """Đóng gói một kiểu sách, lõi tsbook và các gói tính toán, đặt phẳng trong một thư mục; riêng ảnh trang trí giữ thư mục assets/ vì mã gọi theo đường dẫn. Hai tệp khác nhau trùng tên là lỗi."""
    path.parent.mkdir(parents=True, exist_ok=True)
    kept = {}
    for base, kinds in ((root / "src", None), (conform.build.CORE, (".cls", ".sty", ".def", ".fd", ".lua")), (compute, (".sty", ".tex", ".lua"))):
        for file in sorted(p for p in base.rglob("*") if p.is_file() and p.name != ".gitkeep" and p.suffix != ".py" and p.suffix != ".md"):
            if kinds and file.suffix not in kinds:
                continue
            name = file.relative_to(base).as_posix() if file.suffix == ".pdf" else file.name
            if name in kept and kept[name].read_bytes() != file.read_bytes():
                raise sources.Problem(f"{path.name}: hai tệp cùng tên {name}")
            kept[name] = file
    with zipfile.ZipFile(path, "w", zipfile.ZIP_DEFLATED) as pack:
        for name, file in kept.items():
            pack.write(file, name)


def compile_download(style, archive, trials, work, logs):
    """Giải nén tệp tải về rồi biên dịch hai tài liệu mẫu ngay cạnh, đúng như người dùng làm: chạy ba lần, không đặt đường dẫn nào."""
    folder = work / style
    with zipfile.ZipFile(archive) as pack:
        pack.extractall(folder)
    env = {k: v for k, v in os.environ.items() if k not in ("TEXINPUTS", "LUAINPUTS")} | {"max_print_line": "1000", "SOURCE_DATE_EPOCH": "1767225600"}
    for label, text, stem in trials:
        (folder / f"{stem}.tex").write_text(text, encoding="utf-8")
        for _ in range(3):
            subprocess.run(["lualatex", "-interaction=nonstopmode", "-file-line-error", f"{stem}.tex"], cwd=folder, env=env, capture_output=True, timeout=900)
        log = (folder / f"{stem}.log").read_text(encoding="utf-8", errors="replace")
        errors = re.findall(r"^(?:!|\S+\.\w+:\d+:) .+(?:\n.+){0,2}", log, re.M) + re.findall(r"^Missing character: .+|^LaTeX Warning: There were undefined references.*", log, re.M)
        if errors or not (folder / f"{stem}.pdf").is_file():
            raise sources.Problem(f"{label}:\n" + "\n".join(errors[:8] or [log[-1500:]]))
        if logs:
            logs.mkdir(parents=True, exist_ok=True)
            shutil.copy(folder / f"{stem}.pdf", logs / f"{style}-{stem}.pdf")


def compile_examples(data, compute, work, images):
    """Biên dịch ví dụ của một gói, ghi SVG vào images. Trả {ví dụ: {values, images}}."""
    text, pages = example_document(data, sources.compute_themes())
    lualatex(f"ví dụ {data['name']}", text, compute, work, "examples")
    images.mkdir(parents=True, exist_ok=True)
    values = read_values((work / "examples.val").read_text(encoding="utf-8"))
    check_twins(data, values)
    found = {key: {"values": values.get(key, {}), "images": {}} for key, _ in pages}

    def one(item):
        number, (key, theme) = item
        name = f"{key}{'-' + theme if theme else ''}.svg"
        subprocess.run(["pdftocairo", "-svg", "-f", str(number), "-l", str(number), str(work / "examples.pdf"), str(images / name)],
                       check=True, capture_output=True)
        width, height = re.search(r'<svg[^>]*? width="([\d.]+)(?:pt)?" height="([\d.]+)', (images / name).read_text(encoding="utf-8")).groups()
        found[key]["images"][theme or "page"] = [name, round(float(width)), round(float(height))]

    with ThreadPoolExecutor(JOBS) as pool:
        list(pool.map(one, enumerate(pages, 1)))
    return found


def pdf_pages(pdf, folder, stem, dpi=DPI, last=None):
    """Đổi các trang PDF thành webp; trả danh sách tên tệp."""
    from PIL import Image
    folder.mkdir(parents=True, exist_ok=True)
    limit = ["-l", str(last)] if last else []
    subprocess.run(["pdftoppm", "-r", str(dpi), "-png", *limit, str(pdf), str(folder / stem)], check=True, capture_output=True)
    names = []
    for path in sorted(folder.glob(f"{stem}-*.png"), key=lambda p: int(p.stem.rsplit("-", 1)[1])):
        name = f"{stem}-{int(path.stem.rsplit('-', 1)[1])}.webp"
        with Image.open(path) as image:
            image.convert("RGB").save(folder / name, quality=QUALITY, method=5)
        path.unlink()
        names.append(name)
    return names


MARKS = r"""\usepackage{tikz}
\makeatletter
\newwrite\GuideOut \immediate\openout\GuideOut=\jobname.pos
\ifdefined\pdfsavepos \let\GuideSave\pdfsavepos \def\GuideY{\the\pdflastypos}\else \let\GuideSave\savepos \def\GuideY{\the\lastypos}\fi
\newcommand\GuideFlush{\ifx\@deferlist\@empty\else\clearpage\fi}
\newcommand\GuideMark[1]{\GuideSave\write\GuideOut{#1|\the\ReadonlyShipoutCounter|\GuideY}}
\makeatother
"""
HEADLESS = {"notebook-07-cornell"}     # kiểu đặt đề thi, lời giải ở trang riêng không có dòng đầu trang: lấy trang đó từ mép trên
WHOLE = {"cover", "toc", "chapter"}   # lệnh tự mở trang: lấy cả trang


def is_whole(x):
    return x["id"] in WHOLE or bool(x.get("whole"))


BLANKS = 4                            # trang trống để so: hai trang cho mỗi phía trái, phải
FOOT = 0.9                            # dưới mức này của trang là chân trang
EDGE = 0.05                           # nhãn dán ở mép giấy không phải của lệnh


def book_examples(book):
    """Mọi ví dụ của lệnh Book* theo thứ tự dựng: ví dụ đầu của từng lệnh, các ví dụ thêm, rồi các ví dụ thêm tự mở trang để khỏi đổi số chương."""
    rows = [{**x, "id": x["key"], "command": f"{item['command']} ({x['title']})", "extra": i > 0} for item in book for i, x in enumerate(item["examples"])]
    return sorted(rows, key=lambda x: x["extra"] + (x["extra"] and is_whole(x)))


def compute_packages(commands):
    """Dòng nạp các gói tính toán mà ví dụ dùng, nhận theo tiền tố lệnh như \\CalcDraw..."""
    code = "\n".join(x["code"] for x in commands)
    return [f"\\usepackage[draw]{{{name}}}" for name, (_, info) in sources.packages().items()
            if re.search(rf"\\{info['prefix']}(Solve|Draw|Define)[A-Z]", code)]


def book_document(commands):
    """Mọi lệnh Book*, mỗi lệnh một trang, có mốc đầu và cuối để cắt ảnh; sau mục đầu tiên là các trang trống."""
    lines = ["\\documentclass[style=none,mode=student]{tsbook}", *compute_packages(commands), MARKS, "\\begin{document}"]
    for x in commands:
        lines += ["\\clearpage" if is_whole(x) else "\\clearpage\\null\\vskip2\\baselineskip",
                  f"\\GuideMark{{{x['id']}|0}}", x["code"], "\\par\\GuideFlush", f"\\GuideMark{{{x['id']}|1}}", "\\BookSetup{solutions=auto,answers=auto}"]
        if x["id"] == "section":
            lines += [f"\\clearpage\\null\\GuideMark{{trong-{n}|0}}" for n in range(BLANKS)]
    return "\n".join([*lines, "\\end{document}", ""])


def read_marks(text):
    """{lệnh: [(trang, y tính bằng inch từ đáy trang)] đầu rồi cuối}."""
    found = {}
    for line in text.splitlines():
        name, end, page, y = line.split("|")
        found.setdefault(name, [None, None])[int(end)] = (int(page), int(y) / 65536 / 72.27)
    return found


class Cutter:
    """Cắt phần do một lệnh vẽ ra: chỗ khác với trang trống cùng phía, trừ những chỗ tự đổi theo số trang."""

    def __init__(self, paths, marks, whole=WHOLE, headless=False):
        from PIL import Image, ImageChops, ImageFilter
        self.chops, self.new, self.blend = ImageChops, Image.new, Image.blend
        self.pages = [Image.open(p).convert("RGB") for p in paths]
        self.marks, self.headless = marks, headless
        blank = {}
        for n in range(BLANKS):
            blank.setdefault(marks[f"trong-{n}"][0][0] % 2, []).append(self.pages[marks[f"trong-{n}"][0][0] - 1])
        self.blank = {side: (one, self.differ(one, two).filter(ImageFilter.MaxFilter(31))) for side, (one, two) in blank.items()}
        for side, (one, moving) in self.blank.items():
            fixed = self.fixed([m[0][0] for name, m in marks.items() if name not in whole and not name.startswith("trong-") and m[0][0] % 2 == side])
            if fixed:
                self.blank[side] = (one, self.chops.lighter(moving, fixed.filter(ImageFilter.MaxFilter(9))))
        self.top = max(m[0][1] for name, m in marks.items() if name not in whole and not name.startswith("trong-"))

    def fixed(self, numbers, share=0.7):
        """Nét trang trí mà trang trống không có nhưng hầu hết các trang có chữ đều có."""
        if len(numbers) < 5:
            return None
        mean = None
        for count, number in enumerate(numbers, 1):
            ink = self.ink(number)
            mean = ink if mean is None else self.blend(mean, ink, 1 / count)
        same = mean.point(lambda v: 255 if v > share * 255 else 0)
        low = same.crop((0, round(0.6 * same.height), same.width, round(FOOT * same.height)))   # khung nội dung không kéo tới đây
        columns = low.point(lambda v: v and 255).reduce((1, low.height)).point(lambda v: 255 if v else 0)
        return self.chops.darker(same, columns.resize(same.size))

    def differ(self, one, two):
        return self.chops.difference(one, two).convert("L").point(lambda v: 255 if v > 16 else 0)

    def ink(self, number):
        blank, moving = self.blank[number % 2]
        page = self.pages[number - 1]
        ground = max(page.resize((60, 60), 0).getcolors(3600))[1]
        own = self.differ(page, self.new("RGB", page.size, ground))   # trang riêng có thể bỏ nền trang trí: chỗ trống không phải nội dung
        ink = self.chops.darker(self.chops.subtract(self.differ(page, blank), moving), own) if page.size == blank.size else own
        wide, rim = round(EDGE * page.width), max(1, round(0.03 * page.width))
        for edge, side in ((0, 0), (page.width - wide, page.width - rim)):
            if ink.crop((side, 0, side + rim, page.height)).getbbox():   # không chạm mép giấy thì là cột lề hẹp, phải giữ
                ink.paste(0, (edge, 0, edge + wide, page.height))
        return ink

    def whole(self, name, nth=1):
        """Trang có nội dung thứ `nth`, dành cho lệnh tự mở trang."""
        first = self.marks[name][0][0]
        for number in range(first, min(first + 2 + nth, len(self.pages)) + 1):
            ink = self.ink(number)
            if sum(ink.histogram()[1:]) > 0.0015 * ink.width * ink.height:
                nth -= 1
                if not nth:
                    return self.pages[number - 1]
        return None

    @staticmethod
    def climb(ink, row, gap=16):
        """Dời mép trên lên tới khi gặp dải trống cao `gap`, để không cắt ngang nội dung."""
        while row > gap and ink.crop((0, row - gap, ink.width, row)).getbbox():
            row -= 1
        return row

    def cut(self, name, pad=14, header=False):
        (first, start), (last, end) = self.marks[name]
        shared = any(m[0][0] == last for other, m in self.marks.items() if other != name)   # lệnh sau nằm cùng trang
        parts = []
        for number in range(first, last + 1):
            page, ink = self.pages[number - 1], self.ink(number)
            upper = 0 if number != first and (header or self.headless and number != last) else page.height - (start * DPI if number == first else self.top * DPI + 30) - 12
            lower = page.height - end * DPI + 4 if number == last and shared else page.height * FOOT
            if lower <= upper:
                continue
            upper = self.climb(ink, max(0, round(upper))) if number != first else max(0, round(upper))
            if box := ink.crop((0, upper, page.width, round(lower))).getbbox():
                parts.append(page.crop((max(0, box[0] - pad), max(0, upper + box[1] - pad), min(page.width, box[2] + pad), min(page.height, upper + box[3] + pad))))
        if not parts:   # có kiểu in cả lệnh lên chỗ đầu trang
            return None if header else self.cut(name, pad, header=True)
        gap = 18
        sheet = self.new("RGB", (max(p.width for p in parts), sum(p.height for p in parts) + gap * (len(parts) - 1)), "white")
        y = 0
        for part in parts:
            sheet.paste(part, (0, y))
            y += part.height + gap
        return sheet


def cut_book(commands, style, pdf, marks_file, shots, images):
    """Cắt ảnh mọi lệnh từ một tệp PDF đã dựng. Trả {lệnh: [ảnh, rộng, cao]}."""
    shots.mkdir(parents=True)
    subprocess.run(["pdftoppm", "-r", str(DPI), "-png", str(pdf), str(shots / "t")], check=True, capture_output=True)
    cutter = Cutter(sorted(shots.glob("*.png"), key=lambda p: int(p.stem.rsplit("-", 1)[1])), read_marks(marks_file.read_text(encoding="utf-8")), WHOLE | {x["id"] for x in commands if is_whole(x)}, style in HEADLESS)
    (images / style).mkdir(parents=True, exist_ok=True)
    found, silent = {}, []
    for x in commands:
        image = cutter.whole(x["id"], x.get("whole") or 1) if is_whole(x) else cutter.cut(x["id"])
        if image is None:
            silent.append(x["command"])
            continue
        image.save(images / style / f"{x['id']}.webp", quality=QUALITY, method=5)
        found[x["id"]] = [f"{style}/{x['id']}.webp", image.width, image.height]
    if silent:
        raise sources.Problem(f"{style}: không in ra gì: {', '.join(silent)}")
    return found


def compile_commands(style, label, text, mode, commands, chosen, compute, work, images, logs):
    """Dựng một tệp lệnh với một kiểu sách rồi cắt ảnh từng lệnh."""
    root, manifest = chosen[style]
    folder, kept = conform.prepare(root, manifest, work / style, compute), logs / style
    for picture in (sources.CONTENT / "book" / "hinh").iterdir():   # ảnh mà ví dụ gọi tên
        shutil.copy(picture, folder)
    (folder / f"{label}.tex").write_text(conform.with_options(text, style, mode), encoding="utf-8")
    result, pdf = build.compile_doc(folder, manifest, {"doc": f"{label}.tex", "theme": "", "stem": label}, kept)
    if pdf is None or result["missing_chars"]:
        raise sources.Problem(f"{label} với {style}: {result['error'] if pdf is None else result['missing_sample']}")
    kept.mkdir(parents=True, exist_ok=True)
    for path in (pdf, pdf.with_suffix(".pos")):   # giữ lại để chỉnh cách cắt mà không cần dựng lại
        shutil.copy(path, kept)
    return cut_book(commands, style, pdf, pdf.with_suffix(".pos"), work / f"{style}-trang", images)


def compile_own(pages, book, chosen, compute, work, images, logs):
    """Dựng lệnh riêng của các kiểu đã có tệp ví dụ, bản giáo viên; ghi ảnh thẳng vào từng ví dụ."""
    opening = [x for x in book_examples(book) if x["id"] in ("chapter", "section")]   # để có số chương và các trang trống

    def one(style):
        examples = [{**x, "id": x["key"], "command": f"{x['key']} ({x['title']})"} for item in pages[style]["own"] for x in item["examples"] if not x.get("still")]
        examples.sort(key=is_whole)   # lệnh tự mở trang để sau cùng, khỏi đổi số chương của các ví dụ khác
        found = compile_commands(style, "lenh-rieng", book_document(opening + examples), "teacher", examples, chosen, compute, work, images, logs)
        for item in pages[style]["own"]:
            for x in item["examples"]:
                if not x.get("still"):
                    x["image"] = found[x["key"]]

    problems = []
    with ThreadPoolExecutor(JOBS) as pool:
        for job in [pool.submit(one, s) for s, page in pages.items() if page["own"]]:   # chạy hết rồi mới báo, để một lượt thấy mọi lỗi
            try:
                job.result()
            except sources.Problem as error:
                problems.append(str(error))
    if problems:
        raise sources.Problem("\n".join(problems))


def compile_book(book, chosen, compute, work, images, logs):
    """Dựng mọi ví dụ của lệnh Book* với mọi kiểu sách. Trả {ví dụ: {kiểu: [ảnh, rộng, cao]}}."""
    commands = book_examples(book)
    text = book_document(commands)

    def one(style):
        return style, compile_commands(style, "lenh", text, "student", commands, chosen, compute, work, images, logs)

    table, problems = {x["id"]: {} for x in commands}, []
    with ThreadPoolExecutor(JOBS) as pool:
        jobs = [pool.submit(one, style) for style in chosen]
        for job in jobs:   # chạy hết rồi mới báo, để một lượt thấy mọi lỗi
            try:
                style, found = job.result()
            except sources.Problem as error:
                problems.append(str(error))
                continue
            for name, image in found.items():
                table[name][style] = image
    if problems:
        raise sources.Problem("\n".join(problems))
    return table


def compile_demo(demo, chosen, compute, work, images, logs):
    """Dựng một demo với mọi kiểu sách: bản học sinh, bản giáo viên, và mọi bảng màu. Trả {kiểu: {bản: [ảnh]}}."""
    jobs = []
    for style, (root, manifest) in chosen.items():
        folder = conform.prepare(root, manifest, work / style, compute)
        names = manifest.get("theme", {}).get("names", [])
        variants = [("student", ""), ("teacher", ""), *(("student", t) for t in names[1:])]
        for mode, theme in variants:
            stem = f"{demo['id']}-{theme or mode}"
            (folder / f"{stem}.tex").write_text(conform.with_options(demo["source"], style, mode, theme), encoding="utf-8")
            jobs.append((style, theme or mode, folder, manifest, stem))

    def one(job):
        style, variant, folder, manifest, stem = job
        task = {"doc": f"{stem}.tex", "theme": "", "stem": stem}
        result, pdf = build.compile_doc(folder, manifest, task, logs / style)
        if pdf is None:
            raise sources.Problem(f"demo {stem} với {style}: {result['error']}")
        if result["missing_chars"]:
            raise sources.Problem(f"demo {stem} với {style} mất ký tự: {'; '.join(result['missing_sample'])}")
        return style, variant, pdf_pages(pdf, images / style, variant)

    found = {}
    with ThreadPoolExecutor(JOBS) as pool:
        for style, variant, names in pool.map(one, jobs):
            found.setdefault(style, {})[variant] = names
    return found


def compile_plain(demo, chosen, compute, work, images, logs):
    """Dựng demo chỉ dùng gói tính toán, không có kiểu sách. Trả {"none": {bản: [ảnh]}}."""
    found = {}
    for mode in demo["modes"]:
        text = demo["source"].replace(*sources.PLAIN_MODE) if mode == "teacher" else demo["source"]
        pdf = lualatex(f"demo {demo['id']} ({mode})", text, compute, work, mode)
        found[mode] = pdf_pages(pdf, images / "none", mode)
    return {"none": found}


def compute_library(dest):
    shutil.rmtree(dest, ignore_errors=True)
    return conform.build.compute_library(dest)
