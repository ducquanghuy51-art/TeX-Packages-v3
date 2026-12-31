"""Lỗi gài sẵn cho contract.py và phần không cần TeX của conform.py."""
import copy
import shutil
import re
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import conform  # noqa: E402
import contract  # noqa: E402


class Contract(unittest.TestCase):
    def test_real_contract_is_sound(self):
        self.assertEqual(contract.problems(contract.load()), [])

    def test_each_bad_contract_is_caught(self):
        def bad(change):
            data = copy.deepcopy(contract.load())
            change(data["component"])
            return contract.problems(data)
        for change in (
            lambda c: c["note"]["keys"]["kind"].update(default="khac"),
            lambda c: c["note"]["keys"].update(TieuDe={"type": "text"}),
            lambda c: c["note"]["keys"]["title"].update(type="chuoi"),
            lambda c: c["note"].update(command="BookExample"),
            lambda c: c["note"].update(command="Note"),
            lambda c: c["example"].pop("scope"),
            lambda c: c["example"]["keys"].pop("number"),
            lambda c: c["exercise"]["keys"]["resume"].update(default="co"),
            lambda c: c["term"].update(keys={"title": {"type": "text"}}),
            lambda c: c["sidefigure"]["keys"].update(label={"type": "label"}),
        ):
            self.assertTrue(bad(change))


class Core(unittest.TestCase):
    def setUp(self):
        self.library = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.library)
        shutil.copy(contract.LIBRARY / "contract.toml", self.library)
        shutil.copytree(contract.LIBRARY / "core", self.library / "core")

    def codes(self, file, old, new):
        path = self.library / file
        text = path.read_text(encoding="utf-8")
        self.assertIn(old, text)
        path.write_text(text.replace(old, new, 1), encoding="utf-8")
        return {code for code, _ in contract.check(self.library)}

    def test_clean(self):
        self.assertEqual(contract.check(self.library), [])

    def test_generated_file_edited_by_hand(self):
        self.assertEqual(self.codes("core/def/tsbook-contract.def", "{student}", "{teacher}"), {"C2"})

    def test_key_added_without_regenerating(self):
        self.assertEqual(self.codes("contract.toml", 'default = "vi"', 'default = "en"'), {"C2"})

    def test_missing_translation(self):
        self.assertEqual(self.codes("core/def/tslocale-en.def", "\\BookLocaleString{example}", "\\relax{example}"), {"C3"})

    def test_old_style_code(self):
        for line in ("\\def\\x{}", "\\newcommand{\\x}{}", "\\RequirePackage{xstring}", "\\expandafter\\x", "\\gdef\\x{}"):
            with self.subTest(line):
                self.setUp()
                self.assertEqual(self.codes("core/modules/tsbook-none.sty", "\\BookSync", line + "\n\\BookSync"), {"C4"})


class Conform(unittest.TestCase):
    def test_every_document_has_an_expected_signature(self):
        names = {p.stem for p in conform.FOLDER.glob("*.tex")}
        self.assertEqual(names, {p.stem for p in (conform.FOLDER / "expected").glob("*.sig")})
        for name in names:
            conform.with_options((conform.FOLDER / f"{name}.tex").read_text(encoding="utf-8"), "a", "teacher")

    def test_demo_is_the_same_text_in_every_style(self):
        source = (conform.FOLDER / "demo.tex").read_text(encoding="utf-8")
        for style, root in conform.styles().items():
            if root:
                demo = (root / "examples" / "unified-demo.tex").read_text(encoding="utf-8")
                self.assertEqual(demo, conform.with_options(source, style, "teacher"), style)

    def test_text_rules(self):
        rules = conform.directives("% text[all] has: một hai\n% text[student] lacks: ba\n")
        self.assertEqual(conform.text_problems(rules, "none", "teacher", "Một\nhai ba"), [])
        self.assertEqual(len(conform.text_problems(rules, "none", "student", "một ba")), 2)
        rules = conform.directives("% text[none:teacher] has: Câu 1.\n")
        self.assertEqual(len(conform.text_problems(rules, "none", "teacher", "1")), 1)
        self.assertEqual(conform.text_problems(rules, "none", "student", "1"), [])
        self.assertEqual(conform.text_problems(rules, "university-01-stewart", "teacher", "1"), [])

    def test_signature_difference_names_the_line(self):
        self.assertIn("dòng 2", conform.first_difference("a\nb\n", "a\nc\n"))
        self.assertIn("(hết)", conform.first_difference("a\nb\n", "a\n"))
        self.assertEqual(conform.first_difference("a\n", "a\n"), "")

    def test_none_style_is_always_checked(self):
        self.assertIn("none", conform.styles())


class StyleNames(unittest.TestCase):
    """Tên viết sai trong chỉ dẫn không gây lỗi khi biên dịch, chỉ làm phép kiểm lặng lẽ mất tác dụng."""

    def test_directives_name_real_styles(self):
        styles = conform.styles()
        known = {"all", "default", "bw", "student", "teacher", "keyonly", *styles}
        for root in filter(None, styles.values()):
            known |= set(conform.check.load_manifest(root)["theme"]["names"])
        for path in conform.FOLDER.glob("*.tex"):
            rules = conform.directives(path.read_text(encoding="utf-8"))
            for scope, _ in rules["has"] + rules["lacks"] + rules["logs"]:
                self.assertLessEqual(set(scope.split(":")), known, f"{path.name}: {scope}")


if __name__ == "__main__":
    unittest.main()
