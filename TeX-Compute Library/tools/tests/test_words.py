"""Bảng từ tiếng Việt của `Print` (words.py)."""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from texrun import discover, load_package
from words import entries, faults, tex_regex, tex_text, word_lines


class WordsTest(unittest.TestCase):
    def test_text(self):
        self.assertEqual(tex_text("∅"), r"\tc_words_empty:")
        self.assertEqual(tex_text("$s^2$"), "s^2")
        self.assertEqual(tex_text("có đạo hàm"), r"\mbox { có~đạo~hàm }")

    def test_regex(self):
        self.assertEqual(tex_regex("half-open"), r"\b half\-open\b ")
        self.assertEqual(tex_regex("->"), r"\-\>")

    def test_faults(self):
        fields = {"objects": {"A": {"solve": {"fields": {"kind": "text"}}}}}
        self.assertEqual(faults({**fields, "words": {"A": {"kind": {"x": "y"}}}}), [])
        self.assertEqual(len(faults({**fields, "words": {"A": {"kin": {"x": "y"}}}})), 1)
        twice = {"words": {"A": {"kind": {"x": "y"}}}, "words-inside": {"A": {"kind": {"x": "z"}}}}
        self.assertEqual(len(faults({**fields, **twice})), 1)

    def test_longest_first(self):
        lines = word_lines({"words-inside": {"A": {"b": {"!": "¬", "!=": "≠"}}}})
        self.assertLess(lines.index(r"    \!\= |"), lines.index(r"    \!"))

    def test_packages_agree(self):
        """Hai gói có đối tượng trùng tên được nạp chung: một từ chỉ có một chữ in ra."""
        seen = {}
        for root in discover():
            manifest = load_package(root)
            for name in ("words", "words-inside"):
                for obj, field, words in entries(manifest.get(name, {})):
                    for word, text in words.items():
                        self.assertEqual(seen.setdefault((obj, field, word), text), text, (root, obj, field, word))


if __name__ == "__main__":
    unittest.main()
