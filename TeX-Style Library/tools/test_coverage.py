"""Unit test đồ thị gọi lệnh của coverage.py."""
import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import coverage  # noqa: E402

SOURCE = r"""
\newcommand\outer[1]{%
  \def\inner{\deep}%
  \inner{#1}}
\newcommand\deep{x}\newcommand\lonely{y}
\cs_new_protected:Npn \expl #1
  { \lonely }
\NewDocumentCommand \viaexpl { m }
  { \expl {#1} }
\newenvironment{frame}{\begin{innerbox}}{\end{innerbox}}
\newtcolorbox{innerbox}{colback=white}
% \unused in a comment: \outer
\newcommand\unused{z}
"""


class Coverage(unittest.TestCase):
    def left(self, document, exempt=None):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            for name in ("src", "docs", "examples"):
                (root / name).mkdir()
            (root / "src" / "demo.sty").write_text(SOURCE, encoding="utf-8")
            (root / "examples" / "showcase.tex").write_text(document, encoding="utf-8")
            names = ["outer", "deep", "lonely", "viaexpl", "unused"]
            (root / "docs" / "api-map.json").write_text(json.dumps(
                {"commands": dict.fromkeys(names, ""), "environments": {"frame": "", "innerbox": ""}}), encoding="utf-8")
            (root / "docs" / "api-reference.md").write_text(
                "| Lệnh | Nghĩa |\n" + "".join(f"| `\\{n}` | x |\n" for n in names), encoding="utf-8")
            manifest = {"baseline": {"docs": ["examples/showcase.tex"], "exempt": exempt or {}}}
            return coverage.coverage(root, manifest)[:2]

    def test_indirect_calls_count(self):
        self.assertEqual(self.left(r"\outer{a}")[0], ["frame", "innerbox", "lonely", "viaexpl", "unused"])
        self.assertEqual(self.left(r"\viaexpl_1 \begin{frame}\end{frame}")[0], ["outer", "deep", "unused"])

    def test_comments_do_not_count(self):
        self.assertIn("outer", self.left("% \\outer{a}\n")[0])

    def test_exemptions_must_be_needed(self):
        left, idle = self.left(r"\outer{a}\viaexpl{b}\begin{frame}\end{frame}", {"unused": "lý do", "deep": "lý do"})
        self.assertEqual((left, idle), ([], ["deep"]))


if __name__ == "__main__":
    unittest.main()
