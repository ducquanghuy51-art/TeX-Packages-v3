"""Unit test của tầng T0. Mỗi lỗi gài sẵn phải bị bắt.

    python -m unittest discover -s tools -v
"""
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import apimap  # noqa: E402
import check  # noqa: E402

MANIFEST = '''id = "exam-01-demo"
number = 1
created = 2026-01-01
prefix = "demo"
kind = "class"
base = "book"
meaning = "Gói thử"
profiles = ["core"]
[theme]
color = "static"
names = []
[baseline]
docs = ["examples/showcase.tex"]
'''
SOURCE = r'''\ProvidesClass{exam-01-demo}[2026/01/01 v1]
\newcommand{\demosetup}[1]{}
% \newcommand{\hidden}{}
\NewDocumentCommand \demobox { m } {}
\newcommand\demo@internal{}
\newtcolorbox[auto counter]{demoexample}{}
\newenvironment{demonote}{}{}
\newcounter{demo}
\definecolor{demoBlue}{HTML}{0000FF}
\cs_new_protected:Npn \demo_inner:n #1 {}
\keys_define:nn { demo / box }
  {
    title .tl_set:N = \l_demo_tl ,
  }
'''
SHOWCASE = r'\documentclass{exam-01-demo}\demosetup{x}\demobox{x}\begin{demoexample}\end{demoexample}\begin{demonote}\end{demonote}'


class LibraryCase(unittest.TestCase):
    def setUp(self):
        self.library = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.library)
        self.root = self.make("exam-01-demo")

    def make(self, name, manifest=MANIFEST):
        root = self.library / "Book" / name.split("-")[0] / name
        for folder in ("src", "docs", "examples", "tests"):
            (root / folder).mkdir(parents=True)
        for file in (".gitattributes", ".gitignore", "CHANGELOG.md", "README.md"):
            (root / file).write_text("x\n", encoding="utf-8")
        (root / ".latexmkrc").write_text("$pdf_mode = 4;\n", encoding="utf-8")
        (root / "package.toml").write_text(manifest, encoding="utf-8")
        (root / "src" / f"{name}.cls").write_text(SOURCE.replace("exam-01-demo", name), encoding="utf-8")
        (root / "examples" / "showcase.tex").write_text(SHOWCASE.replace("exam-01-demo", name), encoding="utf-8")
        (root / "docs" / "api-reference.md").write_text("| `\\demosetup`, `\\demobox`, `demoexample`, `demonote` | x |\n| `\\ghost` | x |\n", encoding="utf-8")
        self.refresh(root)
        return root

    def refresh(self, root):
        (root / "docs" / "api-map.json").write_text(apimap.render(root), encoding="utf-8")

    def codes(self):
        return {code for code, _, _ in check.fast(self.library)[1]}

    def replace(self, file, old, new):
        path = self.root / file
        text = path.read_text(encoding="utf-8")
        self.assertIn(old, text)
        path.write_text(text.replace(old, new), encoding="utf-8")


class Seeded(LibraryCase):
    def test_clean_library_passes(self):
        self.assertEqual(check.fast(self.library), (1, [], [], []))

    def test_no_package_is_an_error(self):
        shutil.rmtree(self.root)
        self.assertEqual(self.codes(), {"S0"})

    def test_bad_folder_name(self):
        for name in ("exam-01-demo - claude", "sach-01-demo", "exam-1-demo", "exam-demo"):
            moved = self.root.rename(self.root.with_name(name))
            self.assertEqual(self.codes(), {"S1", "M1"}, name)
            moved.rename(self.root)

    def test_wrong_type_folder(self):
        (self.library / "Book" / "topic").mkdir()
        self.root.rename(self.library / "Book" / "topic" / self.root.name)
        self.assertEqual(self.codes(), {"S1"})

    def test_style_files_follow_the_id(self):
        (self.root / "src" / "def").mkdir()
        (self.root / "src" / "def" / "tsstyle-khac.def").write_text("x", encoding="utf-8")
        self.assertEqual(self.codes(), {"M1"})

    def test_root_entries(self):
        (self.root / "notes.txt").write_text("x")
        (self.root / "CHANGELOG.md").unlink()
        self.assertEqual(self.codes(), {"S2"})

    def test_missing_manifest(self):
        (self.root / "package.toml").unlink()
        self.assertEqual(self.codes(), {"S2"})

    def test_local_build_folder_is_ignored(self):
        (self.root / "build").mkdir()
        self.assertEqual(self.codes(), set())

    def test_template_readme(self):
        (self.root / "README.md").write_text("# @pkg@", encoding="utf-8")
        self.assertEqual(self.codes(), {"S3"})

    def test_stray_source_file(self):
        (self.root / "src" / "try.pdf").write_text("x")
        self.assertEqual(self.codes(), {"S4"})

    def test_generated_file(self):
        (self.root / "tests" / "a.aux").write_text("x")
        self.assertEqual(self.codes(), {"S5"})

    def test_manifest_field(self):
        self.replace("package.toml", 'meaning = "Gói thử"\n', "")
        self.assertEqual(self.codes(), {"M1"})

    def test_manifest_syntax(self):
        (self.root / "package.toml").write_text("id = ", encoding="utf-8")
        self.assertEqual(self.codes(), {"M1"})

    def test_wrong_entry(self):
        self.replace("src/exam-01-demo.cls", "\\ProvidesClass{exam-01-demo}", "\\ProvidesClass{other}")
        self.assertEqual(self.codes(), {"M2"})

    def test_showcase_does_not_load_package(self):
        self.replace("examples/showcase.tex", "\\documentclass{exam-01-demo}", "\\documentclass{book}")
        self.assertEqual(self.codes(), {"M2"})

    def test_prefix(self):
        source = self.root / "src" / "exam-01-demo.cls"
        for line, name in (("\\newcommand\\ghi{}", "\\ghi"), ("\\newcommand\\demoGhi{}", "\\demoGhi"),
                           ("\\newenvironment{khung}{}{}", "khung"), ("\\newcounter{bai}", "bộ đếm bai"),
                           ("\\definecolor{do}{HTML}{FF0000}", "màu do")):
            source.write_text(SOURCE + line + "\n", encoding="utf-8")
            self.refresh(self.root)
            found = [detail for code, _, detail in check.fast(self.library)[1] if code == "P1"]
            self.assertEqual(found, [f"tên không theo tiền tố demo: {name}"])
        source.write_text(SOURCE + "\\renewcommand\\thesection{}\\newcommand\\demo@TYPbody{}\n", encoding="utf-8")
        self.refresh(self.root)
        self.assertNotIn("P1", self.codes())

    def test_public_name_missing_from_the_reference(self):
        self.replace("docs/api-reference.md", "`\\demobox`, ", "")
        self.assertEqual(self.codes(), {"P2"})

    def test_prefix_of_files(self):
        (self.root / "src" / "modules").mkdir()
        (self.root / "src" / "modules" / "demo-a.sty").write_text("x", encoding="utf-8")
        self.assertNotIn("P1", self.codes())
        (self.root / "src" / "modules" / "khac.sty").write_text("x", encoding="utf-8")
        self.assertIn("P1", self.codes())

    def test_engine_mismatch(self):
        (self.root / ".latexmkrc").write_text("$pdf_mode = 1;\n")
        self.assertEqual(self.codes(), {"M3"})

    def test_engine_branch(self):
        for code, bad in (("\\ifPDFTeX x\\fi", True), ("\\sys_if_engine_xetex:T {x}", True), ("% \\ifXeTeX", False), ("\\directlua{x}", False)):
            (self.root / "src" / "exam-01-demo.cls").write_text(SOURCE + code + "\n", encoding="utf-8")
            self.assertEqual("M3" in self.codes(), bad, code)

    def test_theme_names(self):
        self.replace("package.toml", 'color = "static"', 'color = "theme"')
        self.assertEqual(self.codes(), {"M4"})

    def test_missing_baseline_document(self):
        self.replace("package.toml", 'docs = ["examples/showcase.tex"]', 'docs = ["examples/showcase.tex", "tests/x.tex"]')
        self.assertEqual(self.codes(), {"B1"})

    def test_uncovered_command(self):
        self.replace("examples/showcase.tex", "\\demosetup{x}", "")
        self.assertEqual(self.codes(), {"B2"})
        self.replace("package.toml", 'docs = ["examples/showcase.tex"]\n', 'docs = ["examples/showcase.tex"]\n[baseline.exempt]\ndemosetup = "chỉ đặt tùy chọn"\n')
        self.assertEqual(self.codes(), set())
        self.replace("package.toml", '"chỉ đặt tùy chọn"', '""')
        self.assertEqual(self.codes(), {"B1"})

    def test_duplicate_name(self):
        self.make("exam-02-demo", MANIFEST.replace("number = 1", "number = 2").replace("exam-01", "exam-02"))
        self.assertEqual(self.codes(), {"M1"})

    def test_stale_api_map(self):
        with (self.root / "src" / "exam-01-demo.cls").open("a") as file:
            file.write("\\newcommand\\demonew{}\n")
        self.assertEqual(self.codes(), {"A1", "P2"})


class FontOrder(unittest.TestCase):
    def test_text_fonts_after_unicode_math_are_reported(self):
        good = "\\setmainfont{A}\n\\RequirePackage{unicode-math}\n\\setmathfont{B}\n"
        bad = "\\RequirePackage[x=y]{unicode-math}\n% \\setmonofont{C}\n\\ts@setsansfont{A}\n"
        self.assertEqual(check.fonts_after_math(good), ([], True))
        self.assertEqual(check.fonts_after_math(bad), ([3], True))


class Debt(LibraryCase):
    def test_debt_hides_only_itself_and_must_be_removed_when_paid(self):
        (self.library / "tools").mkdir()
        (self.library / "tools" / "debt.toml").write_text('[book-01]\nS4 = ["thư mục lạ: tests/old/"]\n', encoding="utf-8")
        (self.root / "tests" / "old").mkdir()
        _, new, owed, paid = check.fast(self.library)
        self.assertEqual((len(new), len(owed), len(paid)), (0, 1, 0))
        (self.root / "tests" / "newer").mkdir()
        self.assertEqual(self.codes(), {"S4"})
        (self.root / "tests" / "newer").rmdir()
        (self.root / "tests" / "old").rmdir()
        _, new, owed, paid = check.fast(self.library)
        self.assertEqual((len(new), len(owed), len(paid)), (0, 0, 1))


class Output(unittest.TestCase):
    def test_same_cause_is_grouped(self):
        new = [("A1", f"book-{n:02d}", "cũ") for n in range(9)]
        self.assertEqual(len(check.summarize(9, new, [], [])), 2)

    def test_report_is_short(self):
        new = [("S4", "book-01", str(n)) for n in range(200)]
        self.assertLessEqual(len(check.summarize(1, new, [], [])), check.MAX_LINES)


class ApiMap(LibraryCase):
    def test_reads_public_names_only(self):
        found = apimap.build(self.root)
        self.assertEqual(found["commands"], {"demobox": "exam-01-demo.cls:4", "demosetup": "exam-01-demo.cls:2"})
        self.assertEqual(found["environments"], {"demoexample": "exam-01-demo.cls:6", "demonote": "exam-01-demo.cls:7"})
        self.assertEqual(found["counters"], {"demo": "exam-01-demo.cls:8"})
        self.assertEqual(found["colors"], {"demoBlue": "exam-01-demo.cls:9"})
        self.assertEqual(found["keys"], {"demo/box:title": "exam-01-demo.cls:13"})
        self.assertEqual(found["unresolved"], ["\\ghost"])


if __name__ == "__main__":
    unittest.main()
