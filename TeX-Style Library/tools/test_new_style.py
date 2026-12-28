"""Gói tạo từ khung mẫu phải đạt tầng T0; đầu vào sai phải bị từ chối mà không để lại tệp."""
import shutil
import sys
import tempfile
import unittest
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import check  # noqa: E402
import coverage  # noqa: E402
import new_style  # noqa: E402

GOOD = {"kind": "notebook", "slug": "so-tay-ly", "meaning": "Sổ tay Vật lý", "prefix": "stl",
        "day": date(2026, 12, 27)}


class NewStyle(unittest.TestCase):
    def setUp(self):
        self.library = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.library)
        for name in ("core", "conformance", str(new_style.TEMPLATE)):
            shutil.copytree(check.LIBRARY / name, self.library / name)
        for name in ("contract.toml", "README.md"):
            shutil.copy(check.LIBRARY / name, self.library)

    def test_new_package_passes_t0(self):
        root = new_style.create(self.library, **GOOD)
        self.assertEqual(root.name, "notebook-01-so-tay-ly")
        self.assertEqual(check.fast(self.library), (1, [], [], []))
        self.assertEqual(coverage.coverage(root, check.load_manifest(root))[:2], ([], []))
        for path in root.rglob("*"):
            self.assertNotRegex(path.name, new_style.HOLE)
            if path.is_file():
                self.assertNotRegex(path.read_text(encoding="utf-8"), new_style.HOLE, path.name)
        self.assertIn("| [`notebook-01-so-tay-ly`](", (self.library / "README.md").read_text(encoding="utf-8"))

    def test_two_packages_get_different_numbers(self):
        new_style.create(self.library, **GOOD)
        second = new_style.create(self.library, **{**GOOD, "kind": "exam", "slug": "hai", "prefix": "haihai"})
        self.assertEqual(second.relative_to(self.library).as_posix(), "Book/exam/exam-02-hai")
        self.assertEqual(check.fast(self.library), (2, [], [], []))

    def test_bad_input_is_refused(self):
        new_style.create(self.library, **GOOD)
        before = sorted(self.library.rglob("*"))
        other = {**GOOD, "slug": "khac", "prefix": "khac"}
        for change in ({"slug": "Khac"}, {"slug": ""}, {"kind": "sach"}, {"prefix": "k"}, {"prefix": "khacqua"}, {"prefix": "k-c"},
                       {"meaning": ""}, {"meaning": "100%"}, {"number": 100}, {"number": 1},
                       {"prefix": "stl"}):
            with self.assertRaises(ValueError, msg=str(change)):
                new_style.create(self.library, **{**other, **change})
        self.assertEqual(sorted(self.library.rglob("*")), before)

    def test_library_readme_lists_every_package(self):
        text = (check.LIBRARY / "README.md").read_text(encoding="utf-8")
        self.assertIn(new_style.TABLE_END, text)
        for root in check.discover():
            self.assertIn(f"| [`{root.name}`](", text)
            self.assertIn(f"({root.relative_to(check.LIBRARY).as_posix()}/)", text)


if __name__ == "__main__":
    unittest.main()
