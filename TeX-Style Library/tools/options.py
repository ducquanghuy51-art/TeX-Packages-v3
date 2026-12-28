"""Bảy tùy chọn chung của các gói style (plan-016, N-3).

Mỗi gói khai giá trị mình có bằng \\BookPackageOptions{...} trong tệp điểm vào (core/modules/tsoptions.sty đọc);
giá trị đầu là mặc định. Đây là nơi duy nhất khai báo: bộ kiểm đọc thẳng dòng ấy.
"""
import re
import tomllib

CONTRACT_KEYS = ("mode", "output", "theme", "locale", "paper", "fonts", "draft")
FIRST = {"theme=default", "paper=auto"}      # luôn nhận, chỉ giá trị đầu
OWN = {"mode", "paper"}                      # gói được thêm giá trị riêng
PAPERS = ("auto", "a4", "a5", "b5", "letter")   # khổ thử ở mọi gói; hợp đồng để ngỏ cho khổ riêng của gói
LOAD = r"\\RequirePackage\s*\{\s*tsoptions\s*\}"


def common(contract):
    """Mọi cặp khóa=giá trị chung, theo contract.toml."""
    found = []
    for key in CONTRACT_KEYS:
        item = contract["options"][key]
        values = PAPERS if key == "paper" else item.get("values") or (["true", "false"] if item["type"] == "bool" else [item["default"]])
        found += [f"{key}={v}" for v in values]
    return found


def parse(text):
    """{khóa: [giá trị]} trong \\BookPackageOptions; None khi không khai đúng một lần."""
    text = re.sub(r"(?<!\\)%.*", "", text)
    found = re.findall(r"\\BookPackageOptions\s*\{((?:[^{}]|\{[^{}]*\})*)\}", text)
    if len(found) != 1:
        return None
    return {k: [v.strip() for v in values.split(",") if v.strip()]
            for k, values in re.findall(r"([\w-]+)\s*=\s*\{([^{}]*)\}", found[0])}


def declared(root, manifest):
    path = root / "src" / manifest["entry"]
    return parse(path.read_text(encoding="utf-8")) if path.is_file() else None


def probes(contract, table):
    """Cặp cần thử nạp ở một gói: mọi cặp chung và mọi giá trị gói tự khai thêm."""
    return list(dict.fromkeys(common(contract) + [f"{k}={v}" for k in sorted(OWN) for v in table[k]]))


def accepts(table, pair):
    key, value = pair.split("=")
    return pair in FIRST or value in table[key]


def problems(table, contract, themes=()):
    if table is None:
        return ["tệp điểm vào phải gọi \\BookPackageOptions đúng một lần"]
    found = [f"thiếu hoặc trống: {k}" for k in CONTRACT_KEYS if not table.get(k)]
    found += [f"không phải tùy chọn chung: {k}" for k in table if k not in CONTRACT_KEYS]
    if found:
        return found
    pairs = common(contract)
    for key, values in table.items():
        found += [f"lặp: {key}={v}" for v in sorted({v for v in values if values.count(v) > 1})]
        allowed = {p.split("=")[1] for p in pairs if p.startswith(key + "=")} | ({"auto"} if key == "output" else set())
        if key == "theme":
            allowed = set(themes) or {"default"}
            if values != (list(themes) or ["default"]):
                found.append("theme khác [theme] names trong package.toml")
        elif key not in OWN:
            found += [f"giá trị lạ: {key}={v}" for v in values if v not in allowed]
    return found


def check(root, manifest, contract):
    """[(mã, chi tiết)] cho một gói."""
    found = [("O1", x) for x in problems(declared(root, manifest), contract, manifest.get("theme", {}).get("names", ()))]
    if not found and not re.search(LOAD, (root / "src" / manifest["entry"]).read_text(encoding="utf-8")):
        found.append(("O1", f"src/{manifest['entry']} chưa nạp tsoptions"))
    return found


def load_contract(library):
    return tomllib.loads((library / "contract.toml").read_text(encoding="utf-8"))
