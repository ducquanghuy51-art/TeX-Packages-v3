"""Kiểm phần đọc nguồn và ghép dữ liệu; không cần TeX."""
import re
import sys
import tempfile
import unittest
import zipfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import ai_guide  # noqa: E402
import reference  # noqa: E402
import render  # noqa: E402
import sources  # noqa: E402
import theme_page  # noqa: E402
import themes  # noqa: E402


class Compare(unittest.TestCase):
    def setUp(self):
        name = lambda n, env=False: {"name": n, "sign": "\\" + n, "about": "việc", "environment": env, "keys": []}  # noqa: E731
        page = lambda number, *items: {"group": "Nhóm", "number": number, "meaning": "Kiểu", "themes": ["default"], "own": [{"id": x[0], "names": [name(n) for n in x]} for x in items]}  # noqa: E731
        self.pages = {"b": page(2, ["bx"]), "a": page(1, ["ax", "ay", "az"])}

    def make(self, *topics, short=()):
        table = {"short": dict.fromkeys(short, "tên"), "topic": [{"id": i, "area": "Phần", "title": i, "commands": c} for i, c in topics]}
        return sources.own_compare(self.pages, table, {"a": 1, "b": 2})

    def test_children_follow_the_name_before_them(self):
        found = self.make(("x", "ax bx"), ("y", "ay"))
        first, second = (t["cells"] for t in found["topics"])
        self.assertEqual([[x["name"], x["more"]] for x in first["a"]], [["ax", []]])
        self.assertEqual([m["name"] for m in second["a"][0]["more"]], ["az"])
        self.assertEqual([(s["id"], s["commands"], s["topics"], s["alone"]) for s in found["styles"]], [("a", 3, 2, 1), ("b", 1, 1, 0)])

    def test_gaps_repeats_and_lost_names_are_errors(self):
        for topics, word in (((("x", "ax"),), "bx"), ((("x", "ax bx ax"),), "hai lần"), ((("x", "ax bx cx"),), "cx"), ((("x", "ax"), ("x", "bx")), "trùng id")):
            with self.assertRaisesRegex(sources.Problem, word):
                self.make(*topics)
        with self.assertRaisesRegex(sources.Problem, "không có kiểu c"):
            self.make(("x", "ax bx"), short=["c"])


class Examples(unittest.TestCase):
    def test_reads_intro_title_note_and_code(self):
        intros, found = sources.parse_examples("%# A | giới thiệu\n%! A: tên\n%> ghi chú\n\\PSolveA{id=x}\nchữ\n")
        self.assertEqual(intros, {"A": "giới thiệu"})
        self.assertEqual(found, [{"object": "A", "title": "tên", "note": "ghi chú", "code": "\\PSolveA{id=x}\nchữ", "direct": ""}])

    def test_second_writing_is_kept_apart_and_compared(self):
        _, found = sources.parse_examples("%! A: tên\n\\PSolveA{id=x, points={M}}\n%=\n\\PSolveA{id=x, points={(1, 2)}}\n%! A: khác\nchữ\n")
        self.assertEqual([x["direct"] for x in found], ["\\PSolveA{id=x, points={(1, 2)}}", ""])
        data = {"name": "p", "objects": [{"examples": [{"key": "A-0", "title": "tên", "twins": {"x": ["r"]}}]}]}
        render.check_twins(data, {"A-0<x": {"r": "2", "points": "M"}, "A-0>x": {"r": "2", "points": "(1, 2)"}})
        for wrong in ({}, {"A-0<x": {"r": "2"}, "A-0>x": {"r": "3"}}):
            with self.assertRaises(sources.Problem):
                render.check_twins(data, wrong)

    def test_code_outside_example_is_refused(self):
        with self.assertRaises(sources.Problem):
            sources.parse_examples("chữ lạc\n")

    def test_calls_find_object_and_id(self):
        self.assertEqual(sources.calls("\\ProbSolveRV{ id = x1, dist={}}", "Prob", "Solve"), [("RV", "x1")])

    def test_options_keep_nested_braces_and_commas(self):
        code = "\\ASolveB{id=x, sets={A={1,2}, B={3}},\n  op=union} chữ, op=khác"
        self.assertEqual(sources.options(code, "ASolveB"), {"id": "x", "sets": "{A={1,2}, B={3}}", "op": "union"})
        self.assertEqual(sources.options(code, "ADrawB"), {})

    def test_idle_keys_and_fixed_fields(self):
        code = "\\clist_map_inline:nn { eq , t-range } \\tc_object_put:nn { inverse } { } \\tc_object_put:nn { status } { ok } \\tc_object_put:nn { status } { none } \\tc_object_put:nV { area } \\l_x_tl"
        self.assertEqual([k for k in ("eq", "t-range", "range", "op") if sources.key_is_idle(code, k)], ["range", "op"])
        self.assertEqual([f for f in ("inverse", "status", "area") if sources.field_is_fixed(code, f)], ["inverse"])

    def test_scenes_repeat_no_example(self):
        for thing in sources.compute_package("fastprob")["objects"]:
            for x in thing["scenes"]:
                self.assertNotIn(x["title"], [y["title"] for y in thing["examples"]])
                self.assertNotIn("%ID%", x["code"])

    def test_drafts_of_every_package_name_real_objects(self):
        """Ví dụ nháp của gói chưa đưa vào app vẫn phải phủ đủ đối tượng."""
        for name, (_, data) in sources.packages().items():
            path = sources.CONTENT / "compute" / f"{name}.tex"
            intros, found = sources.parse_examples(path.read_text(encoding="utf-8"), name)
            self.assertEqual(set(intros), set(data["objects"]), name)
            self.assertEqual({x["object"] for x in found}, set(data["objects"]), name)


class Catalogue(unittest.TestCase):
    def test_page_is_fresh(self):
        import importlib.util
        path = sources.CONTENT.parents[1] / "docs/design/design-001/tien_do.py"
        spec = importlib.util.spec_from_file_location("tien_do", path)
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        self.assertEqual(module.PAGE.read_text(encoding="utf-8"), module.trang(module.bang()), "chạy lại tien_do.py")


class Document(unittest.TestCase):
    def test_each_page_has_a_role(self):
        data = sources.compute_package("fastprob")
        text, pages = render.example_document(data, ["default"])
        self.assertEqual(len(pages), text.count("\\begin{GuidePage}") + text.count("\n}\\GuideShip"))
        self.assertEqual(len(pages), len(set(pages)))

    def test_values_keep_bars_inside_the_value(self):
        self.assertEqual(render.read_values("Tree-0|prob|1/2\nTree-0|q|A|B\n"), {"Tree-0": {"prob": "1/2", "q": "A|B"}})


class Book(unittest.TestCase):
    def test_every_command_is_marked_once_at_both_ends(self):
        commands = render.book_examples(sources.book_commands())
        text = render.book_document(commands)
        for x in commands:
            self.assertEqual([text.count(f"\\GuideMark{{{x['id']}|{n}}}") for n in (0, 1)], [1, 1], x["id"])
        self.assertLessEqual(render.WHOLE, {x["id"] for x in commands})

    def test_compute_packages_are_loaded_when_used(self):
        row = {"id": "x", "code": "\\CalcDrawFunction{expr=x}"}
        self.assertIn("\\usepackage[draw]{fastfunc}", render.book_document([row]))
        self.assertNotIn("{fast", render.book_document([{"id": "x", "code": "\\BookKey{a}"}]))

    def test_extra_examples_come_after_the_first_ones(self):
        """Ví dụ thêm không được đổi số của ví dụ đầu; ví dụ tự mở trang để sau cùng."""
        order = render.book_examples(sources.book_commands())
        first = len(sources.CONTRACT["component"])
        self.assertEqual([x["id"] for x in order[:first]], list(sources.CONTRACT["component"]))
        whole = [render.is_whole(x) for x in order[first:]]
        self.assertEqual(whole, sorted(whole))

    def test_every_key_and_value_has_a_picture(self):
        import tempfile
        from unittest import mock
        text = (sources.CONTENT / "book" / "commands.tex").read_text(encoding="utf-8")
        for old, new, said in (("kind=lemma", "kind=rule", "theorem: chưa có hình cho kind=lemma"), ("[resume]", "", "exercise: chưa có hình cho resume=true"),
                               ("publisher=", "nxb=", "cover: hợp đồng không có khóa nxb"), ("place=wide, ", "", "figure: chưa có hình cho place=wide")):
            self.assertIn(old, text)
            with tempfile.TemporaryDirectory() as folder, mock.patch.object(sources, "CONTENT", Path(folder)):
                (Path(folder) / "book").mkdir()
                (Path(folder) / "book" / "commands.tex").write_text(text.replace(old, new), encoding="utf-8")
                with self.assertRaisesRegex(sources.Problem, said):
                    sources.book_commands()

    def test_idle_keys_are_read_from_the_renderers(self):
        idle = reference.ignored()
        self.assertIn("school-11-ib-physics", idle["chapter", "image"])
        self.assertNotIn(("exercise", "resume"), idle)

    def test_marks_give_page_and_height(self):
        (page, top), end = render.read_marks("toc|0|3|4736286\ntoc|1|4|0\n")["toc"]
        self.assertEqual((page, round(top, 3), end), (3, 1.0, (4, 0.0)))

    def test_cut_keeps_margin_content_and_drops_page_numbers(self):
        """Trang giả: số trang đổi chỗ này, nội dung lề nằm thấp hơn mốc cuối của lệnh."""
        import tempfile
        from PIL import Image
        with tempfile.TemporaryDirectory() as folder:
            paths = []
            for n in range(1, 6):
                page = Image.new("RGB", (400, 600), "white")
                page.paste("blue", (300, 300, 300 + 3 * n, 310))   # số trang giữa trang
                if n == 5:
                    page.paste("black", (50, 100, 90, 200))
                paths.append(Path(folder) / f"t-{n}.png")
                page.save(paths[-1])
            high = lambda y: (600 - y) / render.DPI  # noqa: E731
            marks = {f"trong-{n}": [(n + 1, 0), None] for n in range(4)} | {"note": [(5, high(90)), (5, high(110))]}
            self.assertEqual(render.Cutter(paths, marks).cut("note").size, (40 + 28, 100 + 28))

    def test_fixed_marks_are_page_decoration_not_repeated_frames(self):
        """Hàng chấm dọc trang là trang trí; khung nội dung cùng chỗ ở nhiều trang thì không."""
        from PIL import Image, ImageChops
        page = Image.new("L", (100, 400), 0)
        page.paste(255, (90, 20, 92, 350))
        page.paste(255, (10, 30, 60, 80))
        cutter = object.__new__(render.Cutter)
        cutter.chops, cutter.blend, cutter.ink = ImageChops, Image.blend, lambda number: page
        self.assertEqual(cutter.fixed(range(6)).getbbox(), (90, 20, 92, 350))
        self.assertIsNone(cutter.fixed(range(3)))

    def test_plain_demo_switches_to_the_teacher_copy(self):
        demo = sources.demo("phieu-xac-suat")
        self.assertEqual((demo["plain"], demo["modes"]), (True, ["student", "teacher"]))
        self.assertIn("\\teachertrue\n", demo["source"].replace(*sources.PLAIN_MODE).replace("   % \\teachertrue: in kèm lời giải", "\n"))
        self.assertEqual(sources.demo("bao-cao-diem")["modes"], ["student"])
        self.assertFalse(sources.demo("de-thi")["plain"])

    def test_function_blocks_keep_names_lines_and_readable_text(self):
        """Mỗi hàm có dòng định nghĩa; mô tả không còn đánh dấu LaTeX."""
        rat = reference.functions()["tccore-rat"]
        add = next(f for f in rat["functions"] if f["names"][0][0] == r"\tc_rat_add:nn")
        self.assertEqual(len(add["names"]), 4)
        self.assertTrue(add["expandable"])
        source = (sources.COMPUTE / "core" / "src" / "tccore-rat.dtx").read_text(encoding="utf-8").splitlines()
        for name, line in add["names"]:
            self.assertIn(name, source[line - 1])
        for module in reference.functions().values():
            for f in module["functions"]:
                self.assertNotRegex(re.sub(r"<code>.*?</code>", "", f["about"]), r"\\(begin|cs|meta|Arg|pkg|emph)\b|\$")

    def test_prose_marks_commands_and_math(self):
        self.assertEqual(reference.prose(r"Reduces $p/q$ with |form| and \cs{tc_rat_norm:nn}, $q \neq 0$."),
                         r"Reduces <i>p/q</i> with <code>form</code> and <code>\tc_rat_norm:nn</code>, <i>q ≠ 0</i>.")

    def test_every_book_command_is_drawn_somewhere(self):
        contract = reference.contract()
        for adapter in contract["adapters"].values():
            self.assertGreater(len(adapter["lines"]), 20)
        self.assertEqual(len(contract["rows"]), len(sources.CONTRACT["component"]))

    def test_every_style_lists_its_options(self):
        for name, (root, manifest) in sources.styles().items():
            self.assertEqual([o["key"] for o in sources.option_rows(root, manifest)], list(sources.style_options.CONTRACT_KEYS), name)


class OwnCommands(unittest.TestCase):
    STYLE = "university-01-stewart"

    def setUp(self):
        self.path = sources.CONTENT / "book" / "styles" / f"{self.STYLE}.tex"
        self.text = self.path.read_text(encoding="utf-8")

    def load(self, text):
        import tempfile
        from unittest import mock
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "book" / "styles" / f"{self.STYLE}.tex"
            path.parent.mkdir(parents=True)
            path.write_text(text, encoding="utf-8")
            with mock.patch.object(sources, "CONTENT", Path(folder)):
                return sources.own_commands(self.STYLE, *sources.styles()[self.STYLE])

    def test_the_file_covers_the_source(self):
        items = self.load(self.text)
        steps = next(x for x in items if x["id"] == "ststrategy")
        self.assertEqual([n["name"] for n in steps["names"]], ["ststrategy", "ststep"])
        self.assertEqual(steps["names"][1]["sign"], "\\ststep{số}{tên bước}{nội dung}")
        document = render.book_document([{"id": "section", "code": ""}, *({"id": e["key"], "code": e["code"]} for x in items for e in x["examples"])])
        self.assertEqual(document.count("\\GuideMark{"), 2 * (1 + sum(len(x["examples"]) for x in items)) + render.BLANKS)

    def test_every_gap_is_named(self):
        for old, new, said in (("%# stresult |", "%# stxyz |", "stresult"), ("%- {kết luận} | chữ\n", "", "stconclusion: ghi"),
                               ("field=biology", "field=physics", "field=biology"), ("%- ticks=", "%- khe=", "stgraph: khóa không có"),
                               ("%- unit= | số dương (cm) | 0.6 | độ dài một đơn vị\n", "", "chưa ghi khóa unit")):
            self.assertIn(old, self.text)
            with self.assertRaisesRegex(sources.Problem, said):
                self.load(self.text.replace(old, new, 1))

    def test_every_way_of_declaring_is_read(self):
        for code, name, environment, wanted in (
                (r"\NewDocumentCommand\ab{O{x{y}} s m +m}{", "ab", False, (2, 1, True)), (r"\NewDocumentCommand{\ab}{}{", "ab", False, (0, 0, False)),
                (r"\newcommand\ab[2][0]{", "ab", False, (1, 1, False)), (r"\DeclareRobustCommand\ab{", "ab", False, (0, 0, False)),
                (r"\newcommand\abc[2]{", "ab", False, None), (r"\newenvironment{ab}[1][]", "ab", True, (0, 1, False)),
                (r"\NewTColorBox{ab}{O{\x{y}}}{", "ab", True, (0, 1, False)), (r"\NewDocumentEnvironment{ab}{!O{} m +b}{", "ab", True, (1, 1, False))):
            self.assertEqual(sources.signature(code, name, environment), wanted, code)

    def test_keys_are_read_from_both_systems(self):
        code = r"""\pgfkeys{/a/gp/.cd,width/.store in=\x,step/.code={\y{1}},
          ox/.store in=\z, width=1}
        \keys_define:nn { a / box } { wide .code:n = { \q } , wide .value_forbidden:n = true , eqat .dim_set:N = \d , }"""
        self.assertEqual(sorted(map(sorted, sources.key_families(code))), [["eqat", "wide"], ["ox", "step", "width"]])


class ShortGuides(unittest.TestCase):
    def test_every_form_of_geometry_has_a_line(self):
        objects, blocks = sources.packages()["fastgeo"][1]["objects"], ai_guide.recipes("fastgeo")
        ai_guide.check_recipes("fastgeo", objects, blocks)
        groups = next(groups for _, groups in blocks)
        lost = groups[0][2].pop(2)   # midpoint-of chỉ có một dòng
        with self.assertRaisesRegex(sources.Problem, "thiếu dòng mẫu"):
            ai_guide.check_recipes("fastgeo", objects, blocks)
        groups[0][2].append((lost[0] + ", radius=2", ""))
        with self.assertRaisesRegex(sources.Problem, "không khớp kiểu nhập"):
            ai_guide.check_recipes("fastgeo", objects, blocks)

    def test_every_style_file_names_each_command_and_key(self):
        book = sources.book_commands()
        for style, (root, manifest) in sources.styles().items():
            text = ai_guide.style_files()[f"{style}.md"] if style.startswith("school-13") else (ai_guide.OUT / f"{style}.md").read_text(encoding="utf-8")
            shared, own = text.split("## 5. Lệnh chung")[1].split("## 6. Lệnh riêng")
            for item in book:
                self.assertIn(item["command"], shared)
                for k in item["keys"]:
                    self.assertIn(f"`{k['key']}`", shared, f"{style} {item['command']}")
            for item in sources.own_commands(style, root, manifest):
                for row in item["names"]:
                    self.assertIn(row["sign"], own)
                    for k in row["keys"]:
                        self.assertRegex(own, rf"`{k['key']}=?`", f"{style} {row['name']}")

    def test_download_of_a_style_is_flat_and_complete(self):
        with tempfile.TemporaryDirectory() as folder:
            for style, (root, _) in sources.styles().items():
                path = Path(folder) / f"{style}.zip"
                render.pack_style(root, Path(folder) / "trong", path)
                names = zipfile.ZipFile(path).namelist()
                self.assertIn("tsbook.cls", names)
                self.assertIn(f"tsstyle-{style}.def", names)
                self.assertFalse([n for n in names if "/" in n and not n.startswith("assets/")])

    def test_files_in_the_repository_are_current(self):
        self.assertEqual(ai_guide.stale(), [])


class FigureThemes(unittest.TestCase):
    def setUp(self):
        self.data = themes.catalogue()
        self.book = next(t for t in self.data["themes"] if t["id"] == "school-10-alevel-pure")

    def measure(self, **other):
        plain = dict(zip(themes.COLORS, ("1F4E99", "B03A2E", "1E7B4F", "FFE8A3", "1A1A1A", "333333", "666666", "CCCCCC", "FFFFFF")))
        return {**plain, "line.thin": "0.3", "line.normal": "0.6", "line.thick": "1.1", "mark.radius": "2", "layout.figure": "227.6", "size": "9", "font": "x", **other}

    def test_wrapped_definitions_are_read_like_plain_ones(self):
        """Tệp dùng \\edef và \\unexpanded vẫn ra đủ token và vai trò, có dòng đúng."""
        self.assertEqual(self.book["tokens"]["color.primary"], "{named}{apmCOL01}")
        self.assertEqual(self.book["tokens"]["line.thick"], "\\the\\apm@STRtwelveline")
        self.assertEqual(sorted(self.book["roles"]), ["area", "axis", "line"])
        line = int(self.book["url"].rpartition("#L")[2])
        self.assertIn("\\TCDefineTheme", (sources.ROOT / self.book["path"]).read_text(encoding="utf-8").splitlines()[line - 1])

    def test_every_book_has_one_theme(self):
        self.assertEqual({t["id"] for t in self.data["themes"] if t["kind"] == "book"}, set(sources.styles()))

    def test_unlisted_and_lost_themes_are_errors(self):
        from unittest import mock
        text = (sources.CONTENT / "themes.toml").read_text(encoding="utf-8")
        compare = (sources.CONTENT / "book" / "compare.toml").read_text(encoding="utf-8")
        for old, new, said in (('id    = "probe"', 'id    = "prob"', "không có theme prob"), ('id    = "audit-child"', 'id    = "audit-academic"', "theme audit-child chưa khai"),
                               ('roles = "background"', 'roles = ""', "background chưa thuộc nhóm"), ("university-01-stewart     =", "university-99 =", "chưa có câu giới thiệu university-01")):
            self.assertIn(old, text)
            with tempfile.TemporaryDirectory() as folder, mock.patch.object(themes, "CONTENT", Path(folder)):
                (Path(folder) / "book").mkdir()
                (Path(folder) / "book" / "compare.toml").write_text(compare, encoding="utf-8")
                (Path(folder) / "themes.toml").write_text(text.replace(old, new, 1), encoding="utf-8")
                with self.assertRaisesRegex(sources.Problem, said):
                    themes.catalogue()

    def test_gaps_follow_the_numbers(self):
        def ids(**other):
            return {g["id"] for g in themes.gaps(self.data, {self.book["id"]: {"default": {"measure": self.measure(**other), "images": {}}}})}
        self.assertFalse(ids() & {"trung", "nhat", "net"})
        self.assertIn("trung", ids(secondary="1F5099"))
        self.assertIn("nhat", ids(accent="FFE000"))
        self.assertIn("net", ids(**{"line.normal": "1.1"}))

    def test_dark_canvas_shows_the_unthemed_bar_outline(self):
        looks = {"chalkboard-edu": {"default": {"measure": self.measure(canvas="1F3A33", highlight="3D5C52"), "images": {}}}}
        self.assertEqual([r[0] for g in themes.gaps(self.data, looks) if g["id"] == "vien" for r in g["rows"]], ["chalkboard-edu"])

    def test_measures_are_read_back(self):
        numbers, pages = themes.read_pages('do|a|Primary|a51c30\ndo|a|line.thin|0.30002pt\ndo|a|font|8.50 "file:texgyreheros-regular.otf:mode=node;+tlig" at 8.5pt\npage|a|ven|12\n')
        self.assertEqual((numbers["a"], pages), ({"primary": "A51C30", "line.thin": "0.3", "size": "8.5", "font": "TeX Gyre Heros"}, [("a", "ven", 12)]))
        self.assertEqual([themes.font_name(x) for x in ('"[lmroman10-regular]:+tlig;"', '"[/usr/share/FiraSans-Regular.otf]:mode=node;+tlig"', '"Fira Sans Medium:mode=node"')], ["Latin Modern Roman", "Fira Sans", "Fira Sans Medium"])
        self.assertEqual([themes.hue(x) for x in ("A51C30", "1F4E99", "1E7B4F", "808080")], ["đỏ", "xanh dương", "lục", "xám, đen"])
        self.assertAlmostEqual(themes.contrast("000000", "FFFFFF"), 21)

    def test_margin_goes_only_around_a_coloured_canvas(self):
        from PIL import Image
        page = Image.new("RGB", (60, 40), "white")
        page.paste((31, 58, 51), (8, 8, 52, 32))
        self.assertEqual(themes.bare(page, "1F3A33").size, (42, 22))
        self.assertEqual(themes.bare(page, "1F3A33").getpixel((0, 0)), (31, 58, 51))
        self.assertEqual(themes.bare(page, "FFFFFF").size, (60, 40))

    def test_the_page_in_the_repository_is_current(self):
        self.assertFalse(theme_page.stale())


class Links(unittest.TestCase):
    def test_line_numbers_point_at_the_definition(self):
        path = "TeX-Compute Library/core/src/tccore-object.dtx"
        line = sources.line_of(path, "\\cs_new_protected:Npn \\tc_object_commit:")
        self.assertIn("tc_object_commit:", (sources.ROOT / path).read_text(encoding="utf-8").splitlines()[line - 1])

    def test_missing_target_is_an_error(self):
        with self.assertRaises(sources.Problem):
            sources.source_url("khong/co.tex")

    def test_articles_have_no_leftover_tags(self):
        for name in sources.GUIDE["pages"]:
            self.assertIsNone(re.search(r"<(src|code-from)\b", sources.article(name)["body"]), name)

    def test_choices_in_notes_are_real_values(self):
        for package, things in sources.NOTES.items():
            for name, note in things.items():
                for key, values in note.get("choices", {}).items():
                    self.assertLessEqual(set(values), set(sources.KEYS[key]["choices"]), f"{package}.{name}.{key}")


if __name__ == "__main__":
    unittest.main()
