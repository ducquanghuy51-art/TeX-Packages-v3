"""Lỗi gài sẵn cho phần khai \\BookPackageOptions của gói."""
import copy
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import check  # noqa: E402
import options  # noqa: E402

CONTRACT = options.load_contract(check.LIBRARY)


class Options(unittest.TestCase):
    def setUp(self):
        root = next(r for r in check.discover() if check.key_of(r) == "book-05")
        self.manifest = check.load_manifest(root)
        self.names = self.manifest["theme"]["names"]
        self.table = options.declared(root, self.manifest)

    def test_real_declarations_are_sound(self):
        for root in check.discover():
            self.assertEqual(options.check(root, check.load_manifest(root), CONTRACT), [], root.name)

    def test_each_bad_table_is_caught(self):
        for change in (
            lambda t: t.pop("fonts"),
            lambda t: t.update(draft=[]),
            lambda t: t.update(bleed=["3mm"]),
            lambda t: t["fonts"].append("original"),
            lambda t: t["locale"].append("vi"),
            lambda t: t["theme"].reverse(),
        ):
            table = copy.deepcopy(self.table)
            change(table)
            self.assertTrue(options.problems(table, CONTRACT, self.names))
        self.assertTrue(options.problems(None, CONTRACT))

    def test_parse(self):
        text = "%\\BookPackageOptions{mode={x}}\n\\BookPackageOptions{mode={a, b}, % c\n  paper = {19x27}}"
        self.assertEqual(options.parse(text), {"mode": ["a", "b"], "paper": ["19x27"]})
        self.assertIsNone(options.parse(""))
        self.assertIsNone(options.parse(text + "\\BookPackageOptions{mode={c}}"))

    def test_accepts(self):
        self.assertTrue(options.accepts(self.table, "theme=default"))
        self.assertTrue(options.accepts(self.table, "mode=teacher"))
        self.assertFalse(options.accepts(self.table, "mode=keyonly"))


if __name__ == "__main__":
    unittest.main()
