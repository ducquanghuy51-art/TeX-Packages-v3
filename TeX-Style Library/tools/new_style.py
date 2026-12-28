#!/usr/bin/env python3
"""Tạo gói style mới từ khung mẫu Book/_template-book-project; gói tạo ra đạt ngay tầng T0.

    python tools/new_style.py notebook so-tay-ly --prefix stl --meaning "Sổ tay Vật lý"

Hai đối số đầu là loại tài liệu và đặc điểm; công cụ thêm số thứ tự kế tiếp thành tên style, ví dụ
notebook-15-so-tay-ly, cũng là tên thư mục và giá trị của style=. Sau đó sửa màu, khối, adapter rồi làm theo README của thư viện.
Bộ kiểm lõi (conform.py) cũng tạo một gói từ khung và biên dịch thử, nên khung hỏng thì CI đỏ.
"""
import argparse
import re
import shutil
import sys
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import apimap  # noqa: E402
import check  # noqa: E402

TEMPLATE = Path("Book") / "_template-book-project"
WORD = re.compile(r"[a-z]{2,6}")   # tiền tố tên lệnh TeX nên chỉ gồm chữ cái
HOLE = re.compile(r"@(id|px|number|meaning|date|created)@")
TABLE_END = "<!-- hết bảng gói -->"


def problems(library, kind, slug, prefix, meaning, number):
    found = []
    if kind not in check.TYPES:
        found.append(f"loại tài liệu là một trong {', '.join(check.TYPES)}: {kind}")
    if not check.SLUG.fullmatch(slug):
        found.append(f"đặc điểm chỉ gồm chữ thường không dấu, số, gạch ngang: {slug}")
    if not WORD.fullmatch(prefix):
        found.append(f"tiền tố là 2-6 chữ thường a-z: {prefix}")
    if not meaning.strip() or re.search(r'["\\#%&{}$_^~@\n]', meaning):
        found.append("mô tả không được trống hay chứa ký tự đặc biệt của TeX")
    if not 0 < number < 100:
        found.append(f"số thứ tự ngoài khoảng 1-99: {number}")
    for root in check.discover(library):
        manifest = check.load_manifest(root) or {}
        found += [f"{field} đã dùng ở {root.name}: {value}"
                  for field, value in (("prefix", prefix), ("number", number)) if manifest.get(field) == value]
    return found


def create(library, kind, slug, prefix, meaning, number=0, day=None):
    """Tạo gói, trả về thư mục của nó."""
    day = day or date.today()
    number = number or 1 + max((m["number"] for r in check.discover(library) if (m := check.load_manifest(r))), default=0)
    if found := problems(library, kind, slug, prefix, meaning, number):
        raise ValueError("; ".join(found))
    ident = f"{kind}-{number:02}-{slug}"
    values = {"id": ident, "px": prefix, "number": str(number), "meaning": meaning, "date": f"{day:%Y/%m/%d}",
              "created": day.isoformat()}

    def fill(text):
        return HOLE.sub(lambda m: values[m[1]], text)

    root = library / "Book" / kind / ident
    for source in sorted((library / TEMPLATE).rglob("*")):
        target = root / fill(source.relative_to(library / TEMPLATE).as_posix())
        if source.is_file() and not set(source.relative_to(library / TEMPLATE).parts) & check.LOCAL_ONLY:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(fill(source.read_text(encoding="utf-8")), encoding="utf-8")
            shutil.copymode(source, target)
    demo = (library / "conformance" / "demo.tex").read_text(encoding="utf-8")
    demo = "\n".join(x for x in demo.splitlines() if not x.startswith("% modes:")) + "\n"
    (root / "examples" / "unified-demo.tex").write_text(
        demo.replace("style=none,mode=student", f"style={ident},mode=teacher"), encoding="utf-8")
    (root / "docs" / "api-map.json").write_text(apimap.render(root), encoding="utf-8")
    readme = library / "README.md"
    if readme.is_file():
        row = f"| [`{ident}`]({root.relative_to(library).as_posix()}/) | `{prefix}` | {meaning} | LuaLaTeX | `blue`, `green` |\n"
        readme.write_text(readme.read_text(encoding="utf-8").replace(TABLE_END, row + TABLE_END), encoding="utf-8")
    return root


def main(argv):
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("kind", metavar="loại", help="; ".join(f"{k}: {v}" for k, v in check.TYPES.items()))
    parser.add_argument("slug", metavar="đặc-điểm", help="chữ thường không dấu, ví dụ so-tay-ly")
    parser.add_argument("--meaning", required=True, help="một câu mô tả")
    parser.add_argument("--prefix", required=True, help="tiền tố của mọi lệnh, tệp, màu; 2-6 chữ thường")
    parser.add_argument("--number", type=int, default=0, help="số thứ tự; bỏ trống thì lấy số kế tiếp")
    args = parser.parse_args(argv)
    try:
        root = create(check.LIBRARY, args.kind, args.slug, args.prefix, args.meaning, args.number)
    except ValueError as error:
        print(f"Không tạo: {error}")
        return 1
    print(f"Đã tạo {root.relative_to(check.LIBRARY)}\nViệc tiếp theo: mục 'Tạo gói mới' trong README.md của thư viện.")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
