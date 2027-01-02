"""Unit test phần không cần TeX của build.py. So ảnh cần numpy và Pillow."""
import json
import re
import sys
import tempfile
import tomllib
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import build  # noqa: E402
import coverage  # noqa: E402

try:
    import numpy
    from PIL import Image
except ImportError:
    numpy = None


class Naming(unittest.TestCase):
    def test_stems_are_flat_and_unique(self):
        for root in build.check.discover():
            stems = [t["stem"] for t in build.tasks_of(build.check.load_manifest(root))]
            self.assertEqual(len(stems), len(set(stems)), root.name)
            self.assertFalse([s for s in stems if "/" in s])

    def test_baseline_documents_exist(self):
        for root in build.check.discover():
            for doc in build.check.load_manifest(root)["baseline"]["docs"]:
                self.assertTrue((root / doc).is_file(), f"{root.name}/{doc}")


class ComputeLibrary(unittest.TestCase):
    def test_only_packages_that_load_it_depend_on_it(self):
        with tempfile.TemporaryDirectory() as folder:
            manifest = {"baseline": {"docs": ["a.tex"]}}
            for line, used in (("\\usepackage[draw]{fastfunc}", True), ("% \\usepackage{fastfunc}", False), ("\\usepackage{tikz}", False)):
                (Path(folder) / "a.tex").write_text(line + "\n", encoding="utf-8")
                self.assertEqual(build.uses_compute(Path(folder), manifest), used, line)
        self.assertTrue(any(p.name == "fastfunc.dtx" for p in build.compute_sources()))


class LoadTimes(unittest.TestCase):
    def test_nested_files_are_not_counted_twice(self):
        text = "= 10 bat-dau\n< 11 a.sty\n< 12 b.sty\n> 15 b.sty\n> 16 a.sty\n< 18 c.sty\n> 19 c.sty\n"
        text = text.replace("< 12", "f 0.5 655360 [a.otf]:mode=node; x\n< 12")
        self.assertEqual(build.font_times(text), [["[a.otf]:mode=node; x", 655360, 0.5]])
        self.assertEqual(build.self_times(text), {"(phần đầu)": 3.0, "a.sty": 2.0, "b.sty": 3.0, "c.sty": 1.0})


class BookCommands(unittest.TestCase):
    def test_every_contract_command_is_compared(self):
        """Lệnh nào của hợp đồng cũng phải có mặt trong văn bản chung, vì chỉ văn bản này so ảnh ở mọi gói."""
        contract = tomllib.loads((build.check.LIBRARY / "contract.toml").read_text(encoding="utf-8"))
        text = "\n".join(coverage.strip(build.book_source(n)) for n in build.BOOK_DOCS)
        used = set(re.findall(r"\\(?:begin\{)?(Book[A-Za-z]+)", text))
        self.assertEqual({c["command"] for c in contract["component"].values()} - used, set())

    def test_documents_are_written_for_the_style(self):
        with tempfile.TemporaryDirectory() as folder:
            build.write_book_docs("demo", Path(folder) / "book")
            for name in build.BOOK_DOCS:
                self.assertIn("[style=demo,mode=teacher", (Path(folder) / "book" / f"{name}.tex").read_text(encoding="utf-8"))


class Theme(unittest.TestCase):
    manifest = {"name": "demo"}

    def test_replaces_theme_and_keeps_other_options(self):
        text = "% \\usepackage[theme=x]{demo}\n\\usepackage[a=1,theme=old,b]{demo}\n"
        self.assertIn("\\usepackage[a=1,b,theme=new]{demo}", build.with_theme(text, self.manifest, "new"))

    def test_adds_theme_when_there_are_no_options(self):
        self.assertIn("\\usepackage[theme=new]{demo}", build.with_theme("\\usepackage{demo}\n", self.manifest, "new"))

    def test_theme_of_a_tsbook_document(self):
        text = "\\documentclass[style=demo,theme=old,mode=teacher]{tsbook}\n"
        self.assertIn("\\documentclass[style=demo,mode=teacher,theme=new]{tsbook}", build.with_theme(text, self.manifest, "new"))

    def test_reports_when_package_is_not_loaded(self):
        with self.assertRaises(ValueError):
            build.with_theme("\\documentclass{book}\n", self.manifest, "new")


class Green(unittest.TestCase):
    good = {"stem": "s", "ok": True, "against": "baseline", "changed": [], "pages": 3}

    def test_only_a_full_match_with_the_baseline_is_green(self):
        self.assertTrue(build.is_green([self.good]))
        for change in ({"ok": False}, {"missing_chars": 2}, {"changed": [2]}, {"against": "none"}, {"against": "original"}):
            self.assertFalse(build.is_green([self.good, {**self.good, **change}]), change)


class Settle(unittest.TestCase):
    def test_real_change_never_settles_but_one_match_does(self):
        self.assertFalse(build.settles(lambda: False))
        answers = iter([False, True])
        self.assertTrue(build.settles(lambda: next(answers)))


class Loaded(unittest.TestCase):
    def test_lists_package_files_only(self):
        with tempfile.TemporaryDirectory() as tmp:
            work = Path(tmp).resolve()
            for name in ("src/a.sty", "build/x/a.aux"):
                (work / name).parent.mkdir(parents=True, exist_ok=True)
                (work / name).write_text("")
            fls = work / "a.fls"
            fls.write_text(f"PWD {work}\nINPUT ./src/a.sty\nINPUT {work}/src/a.sty\nINPUT /usr/share/b.sty\n"
                           "INPUT build/x/a.aux\nOUTPUT src/c.pdf\n", encoding="utf-8")
            self.assertEqual(build.loaded_files(fls, work), ["src/a.sty"])


class Report(unittest.TestCase):
    def test_unstable_page_is_shown(self):
        names = [build.check.key_of(r) for r in build.check.discover()]
        lines, bad = self.lines({n: [{**Green.good, "unstable": [3]}] for n in names})
        self.assertFalse(bad)
        self.assertTrue(any("DAO ĐỘNG book-01/s: trang 3" in x for x in lines))

    def lines(self, packages):
        with tempfile.TemporaryDirectory() as temp:
            for name, docs in packages.items():
                data = {"package": name, "docs": docs, "green": build.is_green(docs)}
                (Path(temp) / f"{name}.json").write_text(json.dumps(data), encoding="utf-8")
            return build.report_lines(Path(temp))

    def test_same_error_is_grouped_and_missing_package_is_an_error(self):
        broken = {"stem": "s", "ok": False, "error": "thiếu phông"}
        lines, bad = self.lines({"book-01": [broken], "book-02": [broken]})
        self.assertTrue(bad)
        self.assertEqual(len([x for x in lines if "thiếu phông" in x]), 1)
        self.assertTrue(any("không có kết quả" in x and "book-14" in x for x in lines))

    def test_all_green(self):
        names = [build.check.key_of(r) for r in build.check.discover()]
        lines, bad = self.lines({n: [Green.good] for n in names})
        self.assertFalse(bad)
        self.assertEqual(len(lines), 1)


@unittest.skipIf(numpy is None, "cần numpy và Pillow")
class Images(unittest.TestCase):
    def same(self, change):
        with tempfile.TemporaryDirectory() as temp:
            first = numpy.full((200, 150, 3), 255, dtype="uint8")
            first[20:60, 20:100] = (180, 30, 30)
            second = first.copy()
            change(second)
            paths = [Path(temp) / f"{i}.png" for i in range(2)]
            for path, data in zip(paths, (first, second)):
                Image.fromarray(data).save(path)
            return build.same_image(*paths)

    def test_identical(self):
        self.assertTrue(self.same(lambda a: None))

    def test_faint_antialiasing_is_ignored(self):
        def change(a):
            a[20, 20:100] += 20
        self.assertTrue(self.same(change))

    def test_colour_change_is_caught(self):
        def change(a):
            a[20:60, 20:100] = (30, 30, 180)
        self.assertFalse(self.same(change))

    def test_one_pixel_shift_is_caught(self):
        def change(a):
            a[:] = numpy.roll(a, 1, axis=0)
        self.assertFalse(self.same(change))


if __name__ == "__main__":
    unittest.main()
