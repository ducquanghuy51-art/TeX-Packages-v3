"""Bảng từ tiếng Việt cho lệnh `Print`: đọc `[words]` và `[words-inside]` của package.toml, sinh mã TeX.

`[words.<Đối tượng>]`: từ là cả giá trị. `[words-inside.<Đối tượng>]`: từ nằm giữa một văn bản dài hơn.
Mỗi dòng là `<trường> = { từ = "chữ in ra" }`; nhiều trường chung bảng thì viết `"a, b" = {...}`.
Chữ in ra là một ký hiệu trong SIGNS, công thức `$...$`, hoặc chữ thường.
"""

SIGNS = {
    "∅": r"\tc_words_empty:", "ℕ": r"\tc_words_blackboard:n {N}", "ℤ": r"\tc_words_blackboard:n {Z}",
    "ℚ": r"\tc_words_blackboard:n {Q}", "ℝ": r"\tc_words_blackboard:n {R}",
    "∈ℕ": r"\in \tc_words_blackboard:n {N}", "∈ℤ": r"\in \tc_words_blackboard:n {Z}",
    "∈ℚ": r"\in \tc_words_blackboard:n {Q}", "∈ℝ": r"\in \tc_words_blackboard:n {R}",
    "∈": r"\in", "∧": r"\land", "∨": r"\lor", "¬": r"\neg", "⊕": r"\oplus", "⇒": r"\Rightarrow",
    "⇔": r"\Leftrightarrow", "∃": r"\exists", "∀": r"\forall", "≠": r"\ne", "∩": r"\cap", "∪": r"\cup",
}


def entries(table):
    """[(đối tượng, trường, {từ: chữ in ra})] của một bảng."""
    return [
        (obj, field.strip(), words)
        for obj, fields in table.items()
        for names, words in fields.items()
        for field in names.split(",")
    ]


def tex_text(text):
    if text in SIGNS:
        return SIGNS[text]
    if text.startswith("$") and text.endswith("$"):
        return text[1:-1]
    return r"\mbox { " + text.replace(" ", "~") + " }"


def tex_regex(word):
    """Từ dài đứng trước, để `not differentiable` không bị đọc thành `differentiable`."""
    body = "".join(c if c.isalnum() else "\\" + c for c in word)
    return (r"\b " if word[0].isalnum() else "") + body + (r"\b " if word[-1].isalnum() else "")


def faults(manifest):
    """Đối tượng, trường không có thật, hoặc từ có hai chữ in ra."""
    out, seen = [], {}
    for name in ("words", "words-inside"):
        for obj, field, words in entries(manifest.get(name, {})):
            fields = (manifest.get("objects", {}).get(obj, {}).get("solve") or {}).get("fields", {})
            if field not in fields:
                out.append(f"[{name}] `{obj}.{field}` không có trong `objects`")
            for word, text in words.items():
                if seen.setdefault((obj, field, word), text) != text:
                    out.append(f"[{name}] `{obj}.{field}`: từ `{word}` có hai chữ in ra")
    return out


def word_lines(manifest):
    lines = []
    inside = entries(manifest.get("words-inside", {}))
    for obj, field, words in entries(manifest.get("words", {})) + inside:
        for word, text in words.items():
            lines += [
                rf"\tc_words_new:nnnn {{ {obj} }} {{ {field} }}",
                rf"  {{ {word.replace(' ', '~')} }} {{ {tex_text(text)} }}",
            ]
    for obj, field, words in inside:
        rows = [tex_regex(w) for w in sorted(words, key=len, reverse=True)]
        lines += [
            rf"\tc_words_inside:nnn {{ {obj} }} {{ {field} }}",
            "  {",
            *(f"    {row}{' |' if row != rows[-1] else ''}" for row in rows),
            "  }",
        ]
    return lines
