"""Kiểm chính bộ chấm Atlas: hình đúng phải đạt, hình sai/cứng/trống phải bị bắt."""
import contextlib
import io
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parent))
import draw_atlas as da  # noqa: E402

CIRC = da.SC["fastgeo", "Geo", "Circle"]


def circle(x, y, r):
    return ["draw begin window -9,9,-9,9", "ATLAS-AXIS x", f"draw circle curve ({x},{y}) r={r}", f"draw point point ({x},{y}) $I$"]


class Atlas(unittest.TestCase):
    def test_covers_every_draw_command(self):
        self.assertEqual({(p, o) for p, _, o in da.SC}, da.expected_commands())
        self.assertEqual(len(da.SC), 47)
        self.assertTrue(all(len(s) >= 4 for s in da.SC.values()))

    def test_circle(self):
        self.assertEqual(da.judge(CIRC[0][2], circle(-1, 2, 3))["status"], "DAT")
        self.assertEqual(da.judge(CIRC[0][2], circle(0, 0, 1))["status"], "SAI")
        self.assertEqual(da.judge(CIRC[0][2], [])["status"], "TRONG")
        self.assertEqual(da.judge(CIRC[0][2], ["! Undefined"] + circle(-1, 2, 3))["status"], "LOI")

    def test_fake_axes_trace_is_caught(self):
        ln = [x for x in circle(-1, 2, 3) if "AXIS" not in x] + ["draw axes axis xy"]
        v = da.judge(CIRC[0][2], ln)
        self.assertEqual(v["status"], "TRUC")
        self.assertIn("trace vẫn báo", v["why"][0])

    def test_axis_hook_name_matches_library(self):
        src = (da.ROOT / "TeX-Compute Library/core/src/tccore-draw-axes.dtx").read_text(encoding="utf-8")
        prefix = src.split("%<@@=", 1)[1].split(">", 1)[0]
        self.assertIn(r"\cs_new_protected:Npn \@@_draw_axis:nNN", src)
        self.assertIn(f"\\__{prefix}_draw_axis:nNN", da.AXISPATCH)

    def test_stub_across_scenarios(self):
        v, miss = da.grade({f"GEO-03-{c}": circle(0, 0, 4) for c in "ABCD"}, {})
        self.assertEqual({x["status"] for x in v.values()}, {"STUB"})
        self.assertIn("CALC-01-A", miss)

    def test_curve(self):
        spec = da.SC["fasttrig", "Trig", "Wave"][2][2]
        ln = lambda e: ["draw begin window 0,6.3,-2,2", "ATLAS-AXIS x", f"draw curve curve {e} x [0,6.2832] n=101"]
        self.assertEqual(da.judge(spec, ln("0.5*sin(3*x)"))["status"], "DAT")
        self.assertEqual(da.judge(spec, ln("sin(x)"))["status"], "SAI")

    def test_graph_bars_numbers(self):
        t = da.Trace(["draw node n u (0,0) $A$", "draw node n v (1,0) $B$", "draw edge graph.edge.highlight u--v 4",
                      "draw bar bar x=0 w=1 h=2", "draw bar bar x=1 w=1 h=-4", "draw label label (0,0) above $\\frac {3}{20}$"])
        self.assertEqual(da.check(("graph", ["A-B:4"], False), t), "")
        self.assertTrue(da.check(("graph", ["A-B:5"], False), t))
        self.assertEqual(da.check(("hl", ["B-A"]), t), "")
        self.assertEqual(da.check(("bars", [1, -2]), t), "")
        self.assertTrue(da.check(("bars", [1, 2]), t))
        self.assertEqual(da.check(("nums", [.15]), t), "")

    def test_every_criterion_runs_and_rejects_foreign_figure(self):
        ln = ["draw begin window -9,9,-9,9", "draw axes axis xy", "draw point point (7.77,-7.77) $zz$"]
        for scs in da.SC.values():
            for s in scs: self.assertNotEqual(da.judge(s[2], ln)["status"], "DAT")

    def test_reference_exists_for_all(self):
        for scs in da.SC.values():
            for s in scs: self.assertGreater(da.reference(s[2]).count("\n"), 1)

    def exit_code(self, *statuses, strict=True, missing=(), head=""):
        verd = {f"X-{i}": {"cmd": "x", "status": s, "why": [], "notes": []} for i, s in enumerate(statuses)}
        with tempfile.TemporaryDirectory() as d:
            (Path(d) / "01-x.log").write_text(head + "\nATLAS-BEGIN X-0\n", encoding="utf-8")
            argv = ["draw_atlas.py", "analyze", "--out", d] + ["--strict"] * strict
            with mock.patch.object(sys, "argv", argv), mock.patch.object(da, "grade", return_value=(verd, list(missing))), \
                    contextlib.redirect_stdout(io.StringIO()):
                return da.main()

    def test_strict_gate(self):
        self.assertEqual(self.exit_code("DAT", "DAT"), 0)
        for bad in set(da.LABELS) - {"DAT"}:
            self.assertEqual(self.exit_code("DAT", bad), 1, bad)
            self.assertEqual(self.exit_code("DAT", bad, strict=False), 0, bad)
        self.assertEqual(self.exit_code("DAT", head="! Undefined control sequence."), 1)
        self.assertEqual(self.exit_code("DAT", missing=["X-9"]), 2)

    def test_ci_uses_strict(self):
        text = (da.ROOT / ".github/workflows/tc-audit.yml").read_text(encoding="utf-8")
        self.assertIn("draw_atlas.py analyze --strict", text)


if __name__ == "__main__":
    unittest.main()
