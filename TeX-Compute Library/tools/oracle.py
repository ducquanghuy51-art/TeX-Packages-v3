#!/usr/bin/env python3
"""Đối chiếu kết quả TeX với oracle Python độc lập (Phụ lục C4).

    python tools/oracle.py [--package P] [--count N]
"""
import argparse
import importlib.util
import math
import os
import random
import re
import subprocess
import sys
import tempfile
import time
from fractions import Fraction
from pathlib import Path

from texrun import LIBRARY, TEMPLATES, compile_tex, discover, load_package, tex_env

SEED = 20261222
COUNT = 200
BATCH_SIZE = 50
MAX_REPORT_PER_OBJECT = 20


class Fail(Exception):
    """Bài toán không có kết quả, kèm tên thông báo lỗi chuẩn."""


def rat_val(value):
    """Dạng Val của số hữu tỉ: '-3/4', '5'."""
    frac = Fraction(value)
    return str(frac.numerator) if frac.denominator == 1 else f"{frac.numerator}/{frac.denominator}"


def rat_text(value):
    """Chữ để viết vào khóa nhập: như rat_val."""
    return rat_val(value)


def point_val(*coords):
    """Dạng Val của điểm: '(1, -3/2)'."""
    return "(" + ", ".join(rat_val(c) for c in coords) + ")"


def list_val(items):
    """Dạng Val của danh sách: nối bằng ', '."""
    return ", ".join(str(item) for item in items)


def parse_kv(text):
    """Đọc chuỗi khóa 'k = v, ...' có hỗ trợ ngoặc nhọn {...}."""
    pairs = {}
    items = []
    buf = []
    depth = 0
    for ch in text:
        if ch == "{":
            depth += 1
            buf.append(ch)
        elif ch == "}":
            depth = max(0, depth - 1)
            buf.append(ch)
        elif ch == "," and depth == 0:
            items.append("".join(buf).strip())
            buf = []
        else:
            buf.append(ch)
    if buf:
        items.append("".join(buf).strip())
    for item in items:
        if not item:
            continue
        if "=" in item:
            k, v = item.split("=", 1)
            pairs[k.strip()] = v.strip()
        else:
            pairs[item.strip()] = "true"
    return pairs


def _coerce_value(raw):
    """Chuyển chuỗi đơn giản thành Fraction/int nếu có thể."""
    if raw.startswith("{") and raw.endswith("}"):
        return raw[1:-1].strip()
    if re.fullmatch(r"-?\d+/-?\d+", raw):
        return Fraction(raw)
    if re.fullmatch(r"-?\d+\.\d+", raw):
        return Fraction(raw)
    if re.fullmatch(r"-?\d+", raw):
        return Fraction(int(raw))
    return raw


def _self_test(module):
    """Chạy EXAMPLES và 1.000 ca từ cases() để kiểm không có ngoại lệ lạ."""
    for idx, (inp, expected) in enumerate(getattr(module, "EXAMPLES", [])):
        try:
            got = module.solve(**inp)
        except Fail as exc:
            if expected != exc.args[0]:
                raise AssertionError(f"EXAMPLE[{idx}]: mong đợi {expected!r}, gặp Fail({exc!r})")
            continue
        if isinstance(expected, dict):  # ví dụ tính tay chỉ cần nêu vài trường
            got = {k: got.get(k) for k in expected}
        if got != expected:
            raise AssertionError(f"EXAMPLE[{idx}]: mong đợi {expected!r}, nhận {got!r}")
    if callable(getattr(module, "cases", None)):
        for ca in module.cases(random.Random(SEED), 1000):
            try:
                module.solve(**ca)
            except Fail:
                pass
    print("OK")


def cli(module):
    """Giao diện dòng lệnh cho từng tệp oracle/<o>.py."""
    parser = argparse.ArgumentParser()
    parser.add_argument("--self-test", action="store_true")
    parser.add_argument("--show", help="chuỗi khóa đầu vào để tính và in kết quả")
    args = parser.parse_args()
    if args.self_test:
        _self_test(module)
        return
    if args.show is not None:
        raw_inputs = parse_kv(args.show)
        kwargs = {k: _coerce_value(v) for k, v in raw_inputs.items()}
        try:
            print(module.solve(**kwargs))
        except Fail as exc:
            print(f"FAIL: {exc}")
        return
    parser.print_help()


def _load_oracle(path):
    spec = importlib.util.spec_from_file_location(f"tc_oracle_{path.stem}", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def _split_groups(text):
    """Tách chuỗi {g1}{g2}... thành list [g1, g2, ...]."""
    out, i, n = [], 0, len(text)
    while i < n:
        while i < n and text[i].isspace():
            i += 1
        if i >= n:
            break
        if text[i] != "{":
            return None
        depth, start = 0, i
        while i < n:
            if text[i] == "{":
                depth += 1
            elif text[i] == "}":
                depth -= 1
                if depth == 0:
                    out.append(text[start + 1 : i].strip())
                    i += 1
                    break
            i += 1
        else:
            return None
    return out


def _fmt_rat_pair(pair_text):
    parts = _split_groups(pair_text)
    if parts and len(parts) == 2 and all(re.fullmatch(r"-?\d+", x) for x in parts):
        p, q = parts
        return p if q == "1" else f"{p}/{q}"
    return None


def _fmt_surd_triple(triple_text):
    parts = _split_groups(triple_text)
    if parts and len(parts) == 3 and all(re.fullmatch(r"-?\d+", x) for x in parts):
        p, q, r = parts
        if r == "1":
            return p if q == "1" else f"{p}/{q}"
        coeff = p if q == "1" else f"{p}/{q}"
        return f"{coeff}*sqrt({r})"
    return None


def _normalize_braced_val(got, field_type):
    groups = _split_groups(got)
    if not groups:
        return None
    if field_type in ("list<text>", "list<int>", "list<expr>"):
        return ", ".join(groups)
    if field_type == "list<rat>":
        items = [_fmt_rat_pair(g) for g in groups]
        if all(x is not None for x in items):
            return ", ".join(items)
    if field_type == "list<list<rat>>":
        rows = []
        for g in groups:
            inner = _split_groups(g)
            if inner is None:
                return None
            items = [_fmt_rat_pair(x) for x in inner]
            if not all(x is not None for x in items):
                return None
            rows.extend(items)
        return ", ".join(rows)
    if field_type == "list<surd>":
        items = [_fmt_surd_triple(g) for g in groups]
        if all(x is not None for x in items):
            return ", ".join(items)
    return None


_AT = {"a": 0.9, "b": 1.3, "n": 7, "k": 4, "t": 1.9, "S_k": 5.3, "S_m": 5.3, "u_k": 2.7, "L": 0.83, "q": 1.3, "r": 0.7, "d": 1.9, "u_1": 3.1}
_MATH = {n: getattr(math, n) for n in ("sin", "cos", "tan", "exp", "sqrt", "pi", "e")} | {"arcsin": math.asin, "arccos": math.acos, "arctan": math.atan, "cot": lambda v: 1 / math.tan(v), "ln": math.log, "abs": abs, "__builtins__": {}}


def _split_top(text, mark):
    """Tách ở `mark` nằm ngoài mọi ngoặc."""
    parts, depth, start, i = [], 0, 0, 0
    while i < len(text):
        depth += (text[i] in "([{") - (text[i] in ")]}")
        if depth == 0 and text.startswith(mark, i):
            parts.append(text[start:i])
            i = start = i + len(mark)
        else:
            i += 1
    return [*parts, text[start:]]


def _worth(text):
    """Giá trị của một biểu thức tại vài chỗ, hoặc None."""
    try:
        text = re.sub(r"(?<![\w.])(\d+(?:\.\d+)?)(?=[A-Za-z(])(?!e[-+]?\d)", r"\1*", text)   # 2n là 2*n
        code = compile(text.replace("^", "**"), "", "eval")
        found = [eval(code, dict(_MATH), _AT | {"x": x, "y": 1.7 - x, "m": x + 2.1}) for x in (0.37, 1.61)]
    except Exception:
        return None
    return found if all(isinstance(v, (int, float)) for v in found) else None


def _same_text(got, want, tolerance):
    """Hai văn bản cùng cấu trúc và mọi biểu thức bằng nhau: 1/2 với 0.5, sqrt(2) với 1.414214."""
    got, want = got.strip(), want.strip()
    if got == want:
        return True
    for mark in (";", " U ", " or ", "<", ">", ",", ":", "="):
        a, b = _split_top(got, mark), _split_top(want, mark)
        if len(a) != len(b):
            return False
        if len(a) > 1:
            return all(_same_text(x, y, tolerance) for x, y in zip(a, b))
    a, b = _worth(got), _worth(want)
    if a and b:
        return all(abs(x - y) <= 4 * tolerance * max(1.0, abs(y)) for x, y in zip(a, b))
    if got and want and got[0] + got[-1] == want[0] + want[-1] and got[0] in "([{" and got[-1] in ")]}":
        return _same_text(got[1:-1], want[1:-1], tolerance)
    return False


def _values_match(expected, got, field_type, tolerance):
    if got is None:
        return False
    if str(got).strip() == str(expected).strip():
        return True
    if field_type == "real":
        try:
            a, b = float(got), float(expected)
            return abs(a - b) <= tolerance * max(1.0, abs(b))
        except ValueError:
            pass
    if field_type == "list<real>":
        gs = [s.strip() for s in str(got).split(",") if s.strip()]
        es = [s.strip() for s in str(expected).split(",") if s.strip()]
        if len(gs) == len(es):
            try:
                return all(abs(float(a) - float(b)) <= tolerance * max(1.0, abs(float(b))) for a, b in zip(gs, es))
            except ValueError:
                pass
    if field_type in ("point", "text", "list<point>"):
        # Tọa độ và phương trình: phần chữ phải trùng, mỗi số sai trong ngưỡng.
        number = r"\d+(?:\.\d+)?"
        gs, es = str(got).replace(" ", ""), str(expected).replace(" ", "")
        if re.sub(number, "#", gs) == re.sub(number, "#", es):
            pairs = zip(re.findall(number, gs), re.findall(number, es))
            if all(abs(float(a) - float(b)) <= 2 * tolerance * max(1.0, abs(float(b))) for a, b in pairs):
                return True
    got_s, exp_s = str(got).strip(), str(expected).strip()
    if got_s == exp_s:
        return True
    norm = _normalize_braced_val(got_s, field_type)
    if norm is not None and norm == exp_s:
        return True
    return field_type in ("real", "list<real>", "point", "list<point>", "text", "list<text>") and any(_same_text(g, exp_s, tolerance) for g in (norm or got_s, got_s))


def compare_batch(batch_tex, env, engine="pdflatex", timeout=120):
    """Biên dịch một tệp TeX chứa các ca oracle, trả dict các dòng ORACLE."""
    source = (
        "\\documentclass{article}\n"
        + batch_tex["preamble"]
        + "\n\\begin{document}\n"
        + batch_tex["body"]
        + "x\n\\end{document}\n"
    )
    with tempfile.TemporaryDirectory() as tmp:
        log = compile_tex(Path(tmp), source, env, engine=engine, timeout=timeout)
    found = {}
    for key, val in re.findall(r"^ORACLE (c\d+(?:\.[a-z0-9-]+| exists)) = (.*)$", log, re.M):
        found[key] = val.strip()
    return found


def check_object(root, manifest, oracle_path, count=COUNT, seed=SEED):
    """Kiểm một tệp oracle/<o>.py trên gói `root`, trả danh sách lỗi."""
    name = manifest["name"]
    prefix = manifest["prefix"]
    tolerance = float(manifest.get("tolerance", 1e-9))
    mod = _load_oracle(oracle_path)
    obj = mod.OBJECT
    fields = list(mod.FIELDS)
    obj_fields = manifest.get("objects", {}).get(obj, {}).get("solve", {}).get("fields", {})

    unpacked = (root / "build" / "unpacked").as_posix()
    core = (LIBRARY / "core" / "build" / "unpacked").as_posix()
    paths = os.pathsep.join([".", unpacked, core, ""])
    env = tex_env(max_print_line="10000", TEXINPUTS=paths)
    preamble = f"\\usepackage{{{name}}}\n\\{prefix}Setup{{on-error = silent}}\n"

    all_cases = mod.cases(random.Random(seed), count)
    engines = ["pdflatex"]
    if (root / "src" / f"{name}-lua.dtx").is_file():
        engines.append("lualatex")

    errors = []
    for engine in engines:
        size = getattr(mod, "BATCH", BATCH_SIZE)
        for start in range(0, len(all_cases), size):
            chunk = all_cases[start : start + size]
            expectations = []
            lines = []
            for offset, ca in enumerate(chunk):
                idx = start + offset
                cid = f"c{idx}"
                key_str = mod.keys(ca)
                if hasattr(mod, "setup"):
                    lines.extend(mod.setup(cid, ca))
                lines.append(f"\\{prefix}Solve{obj}{{id = {cid}, {key_str}}}")
                try:
                    expected = mod.solve(**ca)
                    expectations.append((cid, False, expected))
                    lines.append(r"\ExplSyntaxOn")
                    for field in fields:
                        if obj_fields.get(field) == "list<int>":
                            val_expr = f"\\tc_store_item:nn {{{cid}}} {{{field}}}"
                        else:
                            val_expr = f"\\{prefix}Val{{{cid}.{field}}}"
                        lines.append(
                            f"\\iow_log:e {{ ORACLE~{cid}.{field}~=~{val_expr} }}"
                        )
                    lines.append(r"\ExplSyntaxOff")
                except Fail as exc:
                    expectations.append((cid, True, exc.args[0] if exc.args else "fail"))
                    lines.append(r"\ExplSyntaxOn")
                    lines.append(
                        f"\\iow_log:e {{ ORACLE~{cid}~exists~=~\\tc_store_if_exist:nTF {{{cid}}} {{yes}} {{no}} }}"
                    )
                    lines.append(r"\ExplSyntaxOff")
            try:
                began = time.monotonic()
                found = compare_batch({"preamble": preamble, "body": "\n".join(lines) + "\n"}, env, engine=engine)
                print(f"    {obj} ({engine}) ca {start}–{start + len(chunk) - 1}: {time.monotonic() - began:.0f} s", flush=True)
            except subprocess.TimeoutExpired:
                errors.append(f"[G1] {root.name}/{obj} ({engine}) batch@{start}: TIMEOUT after 120s")
                continue
            except RuntimeError:
                warn_preamble = f"\\usepackage{{{name}}}\n\\{prefix}Setup{{on-error = warning}}\n"
                try:
                    compare_batch({"preamble": warn_preamble, "body": "\n".join(lines) + "\n"}, env, engine=engine)
                except RuntimeError as warn_exc:
                    raise RuntimeError(f"{root.name}/{obj} ({engine}):\n{warn_exc}") from None
                raise
            for cid, is_fail, expected in expectations:
                if is_fail:
                    got = found.get(f"{cid} exists")
                    if got != "no":
                        errors.append(f"[G1] {root.name}/{obj} ({engine}) {cid}: mong đợi Fail({expected}), exists={got!r}")
                else:
                    for field in fields:
                        got = found.get(f"{cid}.{field}")
                        want = expected[field]
                        ftype = obj_fields.get(field, "rat")
                        if not _values_match(want, got, ftype, tolerance):
                            errors.append(f"[G1] {root.name}/{obj} ({engine}) {cid}.{field}: mong đợi {want!r}, nhận {got!r}")
                    # `shape(ca, found)`: điều kiện về dạng viết mà so giá trị không thấy.
                    if hasattr(mod, "shape"):
                        wrong = mod.shape(all_cases[int(cid[1:])], lambda field: found.get(f"{cid}.{field}", ""))
                        if wrong:
                            errors.append(f"[G1] {root.name}/{obj} ({engine}) {cid}: {wrong}")
    return errors


def check(packages, count=COUNT):
    """Kiểm mọi oracle/<o>.py của các gói trong `packages`."""
    errors = []
    for root in packages:
        manifest = load_package(root)
        oracle_dir = root / "oracle"
        if not oracle_dir.is_dir():
            continue
        for path in sorted(oracle_dir.glob("*.py")):
            if path.name == "legacy.py" or path.name.startswith("_"):
                continue
            mod = _load_oracle(path)
            if not hasattr(mod, "OBJECT"):
                continue
            if (root / "catalog.md").exists() and "not-implemented" in path.read_text(encoding="utf-8"):
                print(f"  {root.name}: bỏ qua stub oracle {path.stem}", flush=True)
                continue
            obj_errors = check_object(root, manifest, path, count=count)
            errors.extend(obj_errors[:MAX_REPORT_PER_OBJECT])
            if len(obj_errors) > MAX_REPORT_PER_OBJECT:
                errors.append(f"[G1] {root.name}/{path.stem}: còn {len(obj_errors) - MAX_REPORT_PER_OBJECT} sai khác nữa")
    return errors


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawTextHelpFormatter)
    parser.add_argument("--package", help="chỉ kiểm một gói theo tên thư mục")
    parser.add_argument("--count", type=int, default=COUNT, help="số ca mỗi đối tượng (mặc định 200)")
    args = parser.parse_args()

    pkgs = [p for p in discover(LIBRARY) if TEMPLATES not in p.parents]
    if args.package:
        pkgs = [p for p in pkgs if p.name == args.package]
        if not pkgs:
            sys.exit(f"không có gói `{args.package}`")
    problems = check(pkgs, count=args.count)
    if problems:
        for line in problems:
            print(line)
        print(f"Tổng sai khác: {len(problems)}")
        sys.exit(1)
    print("oracle đạt")


if __name__ == "__main__":
    main()
