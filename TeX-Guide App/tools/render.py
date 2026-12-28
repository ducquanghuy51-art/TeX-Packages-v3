"""Biên dịch ví dụ, demo và đổi trang thành ảnh. Phần TeX chỉ chạy trên GitHub Actions."""
import os
import re
import shutil
import subprocess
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


def example_document(data, themes):
    """Một tài liệu cho mỗi gói. Trả (mã TeX, [vai trò từng trang])."""
    lines, pages = [HEAD % data["name"]], []
    for thing in data["objects"]:
        for x in thing["examples"]:
            lines += ["\\begin{GuidePage}", x["code"], "\\end{GuidePage}"]
            lines += [f"\\GuideValues{{{x['key']}}}{{{data['prefix']}}}{{{x['ids'][0]}}}"]
            pages.append((x["key"], ""))
            for theme in [*themes, "bw"] if x["draws"] else []:
                pick = "mode=bw" if theme == "bw" else f"name={theme}"
                figure = "\n".join(x["draws"])
                lines += [f"\\begingroup\\TCTheme{{{pick}}}", "\\setbox\\GuideBox\\hbox{%", figure + "%", "}\\GuideShip\\endgroup"]
                pages.append((x["key"], theme))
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


def compile_examples(data, compute, work, images):
    """Biên dịch ví dụ của một gói, ghi SVG vào images. Trả {ví dụ: {values, images}}."""
    work.mkdir(parents=True)
    text, pages = example_document(data, sources.compute_themes())
    (work / "examples.tex").write_text(text, encoding="utf-8")
    env = dict(os.environ, TEXINPUTS=f".:{compute}//:", LUAINPUTS=f".:{compute}//:", max_print_line="1000", SOURCE_DATE_EPOCH="1767225600")
    subprocess.run(["lualatex", "-interaction=nonstopmode", "-file-line-error", "examples.tex"], cwd=work, env=env,
                   capture_output=True, timeout=900)
    log = (work / "examples.log").read_text(encoding="utf-8", errors="replace")
    errors = re.findall(r"^(?:!|\S+\.\w+:\d+:) .+(?:\n.+){0,2}", log, re.M)
    if errors or not (work / "examples.pdf").is_file():
        raise sources.Problem(f"ví dụ {data['name']} lỗi TeX:\n" + "\n".join(errors[:12] or [log[-1500:]]))
    if lost := re.findall(r"^Missing character: .+", log, re.M):
        raise sources.Problem(f"ví dụ {data['name']} mất ký tự: {lost[0]}")
    images.mkdir(parents=True, exist_ok=True)
    values = read_values((work / "examples.val").read_text(encoding="utf-8"))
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
\newcommand\GuideMark[1]{\GuideSave\write\GuideOut{#1|\the\ReadonlyShipoutCounter|\GuideY}}
\makeatother
"""
WHOLE = {"cover", "toc", "chapter"}   # lệnh tự mở trang: lấy cả trang


def book_document(commands):
    """Mọi lệnh Book*, mỗi lệnh một trang, có mốc đầu và cuối để cắt ảnh."""
    lines = ["\\documentclass[style=none,mode=student]{tsbook}", MARKS, "\\begin{document}"]
    for x in commands:
        lines += ["\\clearpage" if x["id"] in WHOLE else "\\clearpage\\null\\vskip2\\baselineskip",
                  f"\\GuideMark{{{x['id']}|0}}", x["code"], "\\par", f"\\GuideMark{{{x['id']}|1}}", "\\BookSetup{solutions=auto,answers=auto}"]
    return "\n".join([*lines, "\\end{document}", ""])


def read_marks(text):
    """{lệnh: [(trang, y tính bằng inch từ đáy trang)] đầu rồi cuối}."""
    found = {}
    for line in text.splitlines():
        name, end, page, y = line.split("|")
        found.setdefault(name, [None, None])[int(end)] = (int(page), int(y) / 65536 / 72.27)
    return found


def trim(image, pad=14):
    """Cắt phần trống quanh nội dung; nền là màu hay gặp nhất."""
    from PIL import Image, ImageChops
    small = image.convert("RGB")
    ground = max(small.resize((60, 60), Image.NEAREST).getcolors(3600))[1]
    box = ImageChops.difference(small, Image.new("RGB", small.size, ground)).convert("L").point(lambda v: 255 if v > 24 else 0).getbbox()
    if not box:
        return None
    return small.crop((max(0, box[0] - pad), max(0, box[1] - pad), min(small.width, box[2] + pad), min(small.height, box[3] + pad)))


def cut_command(pages, marks, whole):
    """Ảnh của một lệnh từ các trang PDF đã đổi thành ảnh."""
    from PIL import Image
    (first, top), (last, bottom) = marks
    if whole or first != last:
        for number in range(first if whole else last, len(pages) + 1):
            with Image.open(pages[number - 1]) as image:
                if trim(image):
                    return image.convert("RGB")
        return None
    with Image.open(pages[first - 1]) as image:
        high = image.height
        return trim(image.crop((0, max(0, round(high - top * DPI) - 10), image.width, min(high, round(high - bottom * DPI) + 14))))


def compile_book(commands, chosen, compute, work, images, logs):
    """Dựng mọi lệnh Book* với mọi kiểu sách. Trả {lệnh: {kiểu: [ảnh, rộng, cao]}}."""
    text = book_document(commands)

    def one(style):
        root, manifest = chosen[style]
        folder = conform.prepare(root, manifest, work / style, compute)
        (folder / "lenh.tex").write_text(conform.with_options(text, style, "student"), encoding="utf-8")
        result, pdf = build.compile_doc(folder, manifest, {"doc": "lenh.tex", "theme": "", "engine": manifest["engine"]["default"], "stem": "lenh"}, logs / style)
        if pdf is None or result["missing_chars"]:
            raise sources.Problem(f"lệnh Book* với {style}: {result['error'] if pdf is None else result['missing_sample']}")
        shots = work / f"{style}-trang"
        shots.mkdir()
        subprocess.run(["pdftoppm", "-r", str(DPI), "-png", str(pdf), str(shots / "t")], check=True, capture_output=True)
        pages = sorted(shots.glob("*.png"), key=lambda p: int(p.stem.rsplit("-", 1)[1]))
        marks, found = read_marks(pdf.with_suffix(".pos").read_text(encoding="utf-8")), {}
        (images / style).mkdir(parents=True, exist_ok=True)
        for x in commands:
            image = cut_command(pages, marks[x["id"]], x["id"] in WHOLE)
            if image is None:
                raise sources.Problem(f"lệnh {x['command']} với {style} không in ra gì")
            image.save(images / style / f"{x['id']}.webp", quality=QUALITY, method=5)
            found[x["id"]] = [f"{style}/{x['id']}.webp", image.width, image.height]
        return style, found

    table = {x["id"]: {} for x in commands}
    with ThreadPoolExecutor(JOBS) as pool:
        for style, found in pool.map(one, chosen):
            for name, image in found.items():
                table[name][style] = image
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
        task = {"doc": f"{stem}.tex", "theme": "", "engine": manifest["engine"]["default"], "stem": stem}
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


def compute_library(dest):
    shutil.rmtree(dest, ignore_errors=True)
    return conform.compute_library(dest)
