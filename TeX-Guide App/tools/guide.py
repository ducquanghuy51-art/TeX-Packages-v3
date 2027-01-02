#!/usr/bin/env python3
"""Dựng app TeX Guide (plan-018).

    python tools/guide.py check                 # kiểm nội dung, không cần TeX
    python tools/guide.py build --out DIR       # dựng đủ app; cần TeX Live và poppler, chạy trên GitHub Actions
    python tools/guide.py build --out DIR --draft   # chỉ dựng khung: không biên dịch, chỗ có kết quả sẽ để trống
"""
import argparse
import json
import shutil
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import ai_guide  # noqa: E402
import reference  # noqa: E402
import render  # noqa: E402
import sources  # noqa: E402
import theme_page  # noqa: E402
import themes  # noqa: E402


def collect():
    """Mọi dữ liệu đọc được mà không cần TeX. Lỗi nội dung dừng ở đây."""
    guide = sources.GUIDE
    data = {"compute": {n: sources.compute_package(n) for n in guide["compute"]},
            "pages": {n: sources.article(n) for n in guide["pages"]}, "demos": {n: sources.demo(n) for n in guide["demos"]}, "styles": {}}
    found = sources.styles()
    for style, (root, manifest) in found.items():
        page = sources.style_card(style, root, manifest)
        for key, name in (("usage", "user-guide.md"), ("api", "api-reference.md")):
            path = root / "docs" / name
            page[key] = sources.markdown_page(path) if path.is_file() else ""
        page["options"], page["own"] = sources.option_rows(root, manifest), sources.own_commands(style, root, manifest)
        data["styles"][style] = page
    data["book"], data["reference"] = sources.book_commands(), reference.collect()
    data["compare"] = sources.own_compare(data["styles"], sources.load(sources.CONTENT / "book" / "compare.toml"), {s: len(a["lines"]) for s, a in data["reference"]["contract"]["adapters"].items()})
    idle = reference.ignored()
    for x in data["book"]:
        for k in x["keys"]:
            k["idle"] = idle.get((x["id"], k["key"]), [])
    data["themes"] = themes.catalogue()
    data["index"] = {
        "compute": sources.compute_index(), "styles": [sources.style_card(s, *x) for s, x in found.items()],
        "commands": [{k: x[k] for k in ("id", "command", "about", "level")} for x in data["book"]],
        "own": {"count": sum(x["commands"] + x["environments"] for x in data["compare"]["styles"]), "topics": [{k: t[k] for k in ("id", "area", "title")} for t in data["compare"]["topics"]]},
        "demos": [{k: d[k] for k in ("id", "title", "about", "uses", "plain", "modes")} for d in data["demos"].values()],
        "pages": [{k: p[k] for k in ("id", "title", "area", "group")} for p in data["pages"].values()],
        "modules": [{**{k: m[k] for k in ("id", "package", "title")}, "count": sum(len(f["names"]) for f in m["functions"])} for m in data["reference"]["functions"].values()],
        "themes": sources.compute_themes(), "figureThemes": [{k: t.get(k) for k in ("id", "kind", "number", "short", "group")} for t in data["themes"]["themes"]], "themeGroups": [{k: g[k] for k in ("id", "title")} for g in data["themes"]["table"]["group"]],
        "status": sources.ci_status(), "plans": sources.plans(),
        "build": {"sha": sources.SHA, "repo": sources.REPO, "date": datetime.now(timezone.utc).strftime("%Y-%m-%d")}}
    data["index"]["search"] = search_index(data)
    return data


def search_index(data):
    """[loại, tên, mô tả, đường dẫn] cho ô tìm kiếm."""
    rows = []
    for name, package in data["compute"].items():
        rows.append(["Gói", name, package["meaning"], f"/tinh-toan/{name}"])
        for thing in package["objects"]:
            route = f"/tinh-toan/{name}/{thing['name']}"
            verbs = ["Solve"] + (["Draw"] if thing["draw"] else [])
            rows += [["Lệnh", f"\\{package['prefix']}{v}{thing['name']}", thing["meaning"], route] for v in verbs]
            rows += [["Khóa", k["key"], f"{k['about']} ({thing['name']})", route] for k in thing["keys"]]
            rows += [["Ví dụ", x["title"], thing["meaning"], route] for x in thing["examples"]]
    for x in data["book"]:
        route = f"/kieu-sach/lenh-chung/{x['id']}"
        rows += [["Lệnh", f"\\{x['command']}", x["about"], route], *(["Khóa", k["key"], f"{k['about'] or 'khóa của lệnh sách'} ({x['command']})", route] for k in x["keys"])]
    for s in data["styles"].values():
        for x in s["own"] or []:
            rows += [["Lệnh", n["sign"].split("{")[0].split("[")[0] if not n["environment"] else n["name"], f"{n['about']} ({s['id']})", f"/kieu-sach/{s['id']}/lenh-rieng/{x['id']}"] for n in x["names"]]
    rows += [["So lệnh", t["title"], f"{len(t['cells'])} kiểu sách có lệnh riêng", f"/kieu-sach/lenh-rieng/{t['id']}"] for t in data["compare"]["topics"]]
    rows += [["Kiểu sách", s["id"], s["meaning"], f"/kieu-sach/{s['id']}"] for s in data["styles"].values()]
    rows += [["Theme", t["id"], f"màu và nét của hình: {t['about']}", f"/tinh-toan/theme-hinh/{t['id']}"] for t in data["themes"]["themes"]]
    rows += [["Demo", d["title"], f"{d['about']} ({', '.join(d['uses'])})", f"/demo/{d['id']}"] for d in data["demos"].values()]
    rows += [["Bài", p["title"], "", f"/{p['area']}/{p['id']}"] for p in data["pages"].values()]
    for module in data["reference"]["functions"].values():
        rows += [["Hàm", name, f"{module['title']} ({module['file']})", f"/dev/ham/{module['id']}"] for f in module["functions"] for name, _ in f["names"]]
    rows += [["Tra mã", title, about, f"/dev/{id}"] for id, title, about in (("ham", "Danh sách hàm", "hàm nội bộ của TeX-Compute"), ("khoa", "Bảng khóa", "mọi khóa của TeX-Compute"),
             ("hop-dong", "Hợp đồng Book*", "chỗ khai và chỗ vẽ từng lệnh"), ("ma-nguon", "Mã nguồn kiểu sách", "lệnh, màu, bộ đếm của từng gói"))]
    return rows


def write(out, name, value):
    """Dữ liệu là tệp .js gọi GUIDE.put, để app chạy được cả khi mở thẳng từ ổ đĩa."""
    path = out / "data" / f"{name}.js"
    path.parent.mkdir(parents=True, exist_ok=True)
    text = json.dumps(value, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    path.write_text(f"GUIDE.put({json.dumps(name)},{text});\n", encoding="utf-8")


def command_check(_):
    data = collect()
    if old := ai_guide.stale():
        raise sources.Problem(f"HUONG-DAN-AI chưa khớp với khai báo: {', '.join(old)}; chạy python tools/ai_guide.py")
    if theme_page.stale():
        raise sources.Problem(f"{themes.rel(theme_page.PAGE)} chưa khớp với mã; chạy python tools/theme_page.py")
    own = [x for s in data["styles"].values() for x in s["own"] or []]
    things = [t for p in data["compute"].values() for t in p["objects"]]
    print(f"ĐẠT: {len(data['compute'])} gói, {len(things)} đối tượng, {sum(len(t['examples']) for t in things)} ví dụ, {sum(len(t['scenes']) for t in things)} hình Atlas, {len(data['styles'])} kiểu sách, "
          f"{sum(len(x['names']) for x in own)} lệnh riêng của {sum(1 for s in data['styles'].values() if s['own'])} kiểu với {sum(len(x['examples']) for x in own)} hình, {len(data['compare']['topics'])} nhu cầu đối chiếu, {len(data['book'])} lệnh Book* với {sum(len(x['examples']) for x in data['book'])} ví dụ, {len(data['themes']['themes'])} theme hình, {len(data['demos'])} demo, "
          f"{len(data['pages'])} bài, {len(data['index']['search'])} mục tìm kiếm")


def command_build(args):
    data, out = collect(), Path(args.out).resolve()
    shutil.rmtree(out, ignore_errors=True)
    shutil.copytree(sources.APP / "site", out)
    work = Path(tempfile.mkdtemp(prefix="guide-"))
    images, found = out / "img", sources.styles()
    compute = None if args.draft else render.compute_library(work / "tc")
    shutil.copytree(ai_guide.OUT, out / "huong-dan-ai")
    if compute:
        render.pack_library(compute, out / "tai-ve" / "tex-compute.zip")
        for style, (root, _) in found.items():
            render.pack_style(root, compute, out / "tai-ve" / f"{style}.zip")
    for style, (root, _) in found.items():
        render.pdf_pages(root / "examples" / "unified-demo.pdf", images / "cover", style, render.COVER_DPI, last=1)
    with ThreadPoolExecutor(render.JOBS) as pool:
        jobs = {} if args.draft else {n: pool.submit(render.compile_examples, p, compute, work / n, images / n) for n, p in data["compute"].items()}
        trials = [pool.submit(render.lualatex, label, text, compute, work / "ai", stem) for label, text, stem in ai_guide.trials()] if compute else []
        books = [pool.submit(render.compile_download, s, out / "tai-ve" / f"{s}.zip", ai_guide.style_trials(s), work / "tai-ve", Path(args.logs) / "huong-dan-ai" if args.logs else None)
                 for s in found] if compute else []
        results_of = {n: job.result() for n, job in jobs.items()}
    if wrong := [str(e) for job in [*trials, *books] if (e := job.exception())]:
        raise sources.Problem("\n".join(wrong))
    if args.logs and trials:   # PDF các tài liệu thử, để người xem lại từng dòng mẫu
        Path(args.logs).mkdir(parents=True, exist_ok=True)
        for job in trials:
            shutil.copy(job.result(), args.logs)
    for name, package in data["compute"].items():
        results = results_of.get(name, {})
        for thing in package["objects"]:
            for x in thing["examples"]:
                x.update(results.get(x["key"], {"values": {}, "images": {}}))
            for x in thing["scenes"]:
                x["images"] = results.get(x["key"], {"images": {}})["images"]
                del x["solve"], x["draw"]
        write(out, f"compute-{name}", package)
    logs, looks = Path(args.logs or work / "logs"), {}
    if not args.draft:   # theme của hình, kèm các tấm ghép cho tệp .md
        looks = themes.compile_themes(data["themes"], found, compute, work / "theme", images / "theme", logs)
        themes.sheets(data["themes"], looks, images / "theme", logs.parent / "theme-hinh")
    write(out, "themes", themes.page_data(data["themes"], looks))
    if not args.draft:
        render.compile_own(data["styles"], data["book"], found, compute, work / "own", images / "own", logs)
    for style, page in data["styles"].items():
        page["showcase"] = render.pdf_pages(found[style][0] / "examples" / "showcase.pdf", images / style, "mau")
        write(out, f"style-{style}", page)
    shown = {} if args.draft else render.compile_book(data["book"], found, compute, work / "book", images / "book", logs)
    for x in (x for item in data["book"] for x in item["examples"]):
        x["images"] = shown.get(x["key"], {})
    write(out, "book", data["book"])
    write(out, "compare", data["compare"])
    problems = []
    for name, demo in sorted(data["demos"].items(), key=lambda d: not d[1]["plain"]):   # demo nhẹ trước; gom lỗi để một lượt thấy hết
        make = render.compile_plain if demo["plain"] else render.compile_demo
        try:
            demo["pages"] = {} if args.draft else make(demo, found, compute, work / f"demo-{name}", images / f"demo-{name}", logs)
        except sources.Problem as error:
            problems.append(str(error))
            continue
        write(out, f"demo-{name}", demo)
    if problems:
        raise sources.Problem("\n".join(problems))
    for name, page in data["pages"].items():
        write(out, f"page-{name}", page)
    write(out, "dev-keys", data["reference"]["keys"])
    write(out, "dev-contract", data["reference"]["contract"])
    for name, module in data["reference"]["functions"].items():
        write(out, f"ham-{name}", module)
    for style, table in data["reference"]["maps"].items():
        write(out, f"map-{style}", table)
    write(out, "index", data["index"])
    if looks and themes.numbers_text(looks) != themes.numbers_text(theme_page.stored()):   # app đã dựng đủ để xem, chỉ tệp .md là cũ
        raise sources.Problem(f"màu hay nét của theme đã khác {themes.rel(theme_page.STORE)}; xem hình mới ở ci-report rồi chạy python tools/theme_page.py --take <nhánh>")
    shutil.rmtree(work, ignore_errors=True)
    size = sum(p.stat().st_size for p in out.rglob("*") if p.is_file())
    print(f"ĐẠT: dựng {sum(1 for p in out.rglob('*') if p.is_file())} tệp, {size / 1e6:.1f} MB")


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("check").set_defaults(run=command_check)
    make = commands.add_parser("build")
    make.add_argument("--out", required=True)
    make.add_argument("--logs", help="nơi giữ log của demo hỏng")
    make.add_argument("--draft", action="store_true")
    make.set_defaults(run=command_build)
    args = parser.parse_args()
    try:
        args.run(args)
    except sources.Problem as error:
        print(f"LỖI {error}")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
