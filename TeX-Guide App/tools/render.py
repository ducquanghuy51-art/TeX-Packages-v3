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
