#!/usr/bin/env python3
"""Dựng phông phụ: các chữ Việt mà một phông còn thiếu, ghép từ chính nét của phông đó.

    python tools/viet_font.py ComicNeueViet  ComicNeue-Regular.otf  Mali-Regular.ttf  ĐÍCH.otf
    python tools/viet_font.py QTVagaRoundViet QTVagaRound-Bold.otf  Mali-Bold.ttf     ĐÍCH.otf

Chữ cái, dấu sắc, huyền, ngã, mũ, trăng lấy của phông gốc; dấu nặng là dấu chấm thu nhỏ của phông gốc.
Dấu hỏi và móc (ơ, ư) lấy của Mali (SIL OFL 1.1), vì các phông này không có.
Chỉ cần chạy lại khi muốn đổi hình chữ; cần fonttools.
"""
import sys
import unicodedata

from fontTools.fontBuilder import FontBuilder
from fontTools.misc.transform import Transform
from fontTools.pens.boundsPen import BoundsPen
from fontTools.pens.qu2cuPen import Qu2CuPen
from fontTools.pens.recordingPen import DecomposingRecordingPen
from fontTools.pens.reverseContourPen import ReverseContourPen
from fontTools.pens.t2CharStringPen import T2CharStringPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont

GRAVE, ACUTE, CIRC, TILDE, BREVE, HOOK, HORN, DOT = map(chr, (0x300, 0x301, 0x302, 0x303, 0x306, 0x309, 0x31B, 0x323))
TONES = "", GRAVE, ACUTE, HOOK, TILDE, DOT
LETTERS = ["a", "a" + BREVE, "a" + CIRC, "e", "e" + CIRC, "i", "o", "o" + CIRC, "o" + HORN, "u", "u" + HORN, "y"]
ALPHABET = sorted({unicodedata.normalize("NFC", x + t) for low in LETTERS for x in (low, low.upper()) for t in TONES}
                  | {"đ", "Đ"})


MALI = "Mali, Copyright 2018 The Mali Project Authors (https://github.com/cadsondemak/Mali)"
OFL = "This Font Software is licensed under the SIL Open Font License, Version 1.1. https://openfontlicense.org"
# Số đo theo 1/1000 cỡ chữ. inset: móc lùi vào vai chữ (u, o, O); drop: móc hạ xuống (u, o); gap: hở giữa chữ và dấu.
FONTS = {
    "ComicNeueViet": {
        "family": "Comic Neue Viet", "style": "Regular", "licence": OFL,
        "origin": "Comic Neue, Copyright 2014 The Comic Neue Project Authors (https://github.com/crozynski/comicneue)",
        "inset": (62, 92, 118), "drop": (95, 125), "gap": 35, "tone": 0.78, "dot": 0.88, "low": 70,
        "hook": 1, "horn": 1},
    "QTVagaRoundViet": {
        "family": "QT Vaga Round Viet", "style": "Bold",
        "licence": "Same terms as the QualiType fonts (GPL 2 or later with font exception, or SIL OFL); hook and horn: SIL OFL 1.1",
        "origin": "QTVagaRound, Copyright (c) 1992 QualiType",
        "inset": (100, 120, 150), "drop": (120, 130), "gap": 36, "tone": 0.8, "dot": 0.85, "low": 50,
        "hook": 1.1, "horn": 1.15},
}
SPACING = {GRAVE: "`", ACUTE: "´", CIRC: "ˆ", TILDE: "˜", BREVE: "˘"}


class Source:
    def __init__(self, path, target_upm=1000):
        self.font = TTFont(path)
        self.glyphs, self.cmap = self.font.getGlyphSet(), self.font.getBestCmap()
        self.scale = target_upm / self.font["head"].unitsPerEm

    def draw(self, name):
        pen = DecomposingRecordingPen(self.glyphs)
        # TrueType vẽ ngược chiều với CFF; để nguyên thì chỗ hai nét giao nhau bị khoét trắng
        target = ReverseContourPen(pen) if "glyf" in self.font else pen
        self.glyphs[name].draw(TransformPen(target, Transform().scale(self.scale)))
        return pen.value

    def char(self, char):
        return self.draw(self.cmap[ord(char)])

    def mark(self, mark):
        return self.char(mark if ord(mark) in self.cmap else SPACING[mark])

    def width(self, char):
        return self.glyphs[self.cmap[ord(char)]].width * self.scale


def bounds(value):
    pen = BoundsPen(None)
    replay(value, pen)
    return pen.bounds


def replay(value, pen):
    for name, arguments in value:
        getattr(pen, name)(*arguments)


def moved(value, dx=0, dy=0, scale=1):
    pen = DecomposingRecordingPen(None)
    replay(value, TransformPen(pen, Transform().translate(dx, dy).scale(scale)))
    return pen.value


def place(mark, centre, bottom, scale=1):
    """Đặt dấu theo tâm ngang và mép dưới."""
    x0, y0, x1, _ = bounds(mark)
    return moved(mark, centre - scale * (x0 + x1) / 2, bottom - scale * y0, scale)


def compose(char, own, mali, style):
    """(nét, độ rộng) của một chữ còn thiếu."""
    parts = unicodedata.normalize("NFD", char)
    letter, marks = parts[0], parts[1:]
    upper = letter.isupper()
    if letter in "đĐ":
        return crossed_d(letter, own)
    tone = next((m for m in marks if m in TONES[1:]), "")
    shape = next((m for m in marks if m in (CIRC, BREVE)), "")
    plain = "ı" if letter == "i" else letter
    x0, y0, x1, top = bounds(own.char(plain))
    centre = (x0 + x1) / 2 + (15 if letter == "y" else 0)
    base = unicodedata.normalize("NFC", letter + shape)
    if shape and ord(base) not in own.cmap:
        glyph = own.char(letter) + place(own.mark(shape), centre, top + style["gap"])
    else:
        glyph = list(own.char(plain if tone and tone != DOT and not shape else base))
    width = own.width(letter)
    peak = bounds(glyph)[3]
    if HORN in marks:
        horn = moved(mali.char(HORN), scale=style["horn"])
        hx0, hy0, hx1, _ = bounds(horn)
        inset = style["inset"][0 if letter in "uU" else 2 if upper else 1]
        glyph += moved(horn, x1 - inset - hx0, top - style["drop"][letter in "oO"] - hy0)
        width += max(0, x1 - inset + hx1 - hx0 + 15 - width)
    if tone == DOT:
        dot, size = own.char("."), style["dot"]
        height = size * (bounds(dot)[3] - bounds(dot)[1])
        glyph += place(dot, x1 - 60 if letter == "y" else centre, -style["low"] - height, size)
    elif tone:
        scale = style["hook"] if tone == HOOK else 1
        mark = moved(mali.char(HOOK) if tone == HOOK else own.mark(tone), scale=scale)
        if not shape:
            glyph += place(mark, centre, top + style["gap"] + (10 if tone == TILDE else 0))
        else:
            size = style["tone"]
            height, half = size * (bounds(mark)[3] - bounds(mark)[1]), size * (bounds(mark)[2] - bounds(mark)[0]) / 2
            if tone == TILDE or shape == BREVE:
                glyph += place(mark, centre, peak + (18 if shape == CIRC else -20), size)
            else:  # sắc, huyền, hỏi đứng bên phải dấu mũ để không đội dòng
                right = bounds(place(own.mark(shape), centre, 0))[2]
                glyph += place(mark, right + half * 0.55, peak - height * 0.42, size)
    return glyph, round(width)


def crossed_d(letter, own):
    """đ, Đ: thêm vạch ngang bo tròn hai đầu. Số đo dành cho chữ đậm như QTVagaRound."""
    glyph = own.char("d" if letter == "đ" else "D")
    x0, y0, x1, y1 = bounds(glyph)
    if letter == "đ":
        left, right, middle, half = x1 - 325, x1 + 78, 612, 46
    else:
        left, right, middle, half = x0 - 78, x0 + 290, (y0 + y1) / 2, 50
    return glyph + capsule(left, right, middle, half), round(own.width("d" if letter == "đ" else "D"))


def capsule(left, right, middle, r):
    k, a, b, low, high = 0.5523 * r, left + r, right - r, middle - r, middle + r
    return [("moveTo", ((a, low),)), ("lineTo", ((b, low),)),
            ("curveTo", ((b + k, low), (right, middle - k), (right, middle))),
            ("curveTo", ((right, middle + k), (b + k, high), (b, high))), ("lineTo", ((a, high),)),
            ("curveTo", ((a - k, high), (left, middle + k), (left, middle))),
            ("curveTo", ((left, middle - k), (a - k, low), (a, low))), ("closePath", ())]


def main(name, own_path, mali_path, target):
    style = FONTS[name]
    own, mali = Source(own_path), Source(mali_path)
    missing = [c for c in ALPHABET if ord(c) not in own.cmap]
    names = [".notdef", "space"] + [f"uni{ord(c):04X}" for c in missing]
    charstrings, metrics = {}, {}
    for name in names[:2]:
        charstrings[name], metrics[name] = T2CharStringPen(300, None).getCharString(), (300, 0)
    for char, name in zip(missing, names[2:]):
        value, width = compose(char, own, mali, style)
        pen = T2CharStringPen(width, None)
        replay(value, Qu2CuPen(pen, 0.5, all_cubic=True))
        charstrings[name], metrics[name] = pen.getCharString(), (width, round(bounds(value)[0]))
    builder = FontBuilder(1000, isTTF=False)
    builder.setupGlyphOrder(names)
    builder.setupCharacterMap({32: "space", **{ord(c): n for c, n in zip(missing, names[2:])}})
    copyright_, ps_name = f"Derived from {style['origin']}, and {MALI}", f"{name}-{style['style']}"
    builder.setupCFF(ps_name, {"FullName": style["family"]}, charstrings, {})
    builder.setupHorizontalMetrics(metrics)
    source = own.font
    unit = own.scale
    builder.setupHorizontalHeader(ascent=round(source["hhea"].ascent * unit), descent=round(source["hhea"].descent * unit))
    builder.setupNameTable({"copyright": copyright_, "familyName": style["family"], "styleName": style["style"],
                            "psName": ps_name, "licenseDescription": style["licence"]})
    cap, low = (round(bounds(own.char(c))[3]) for c in "Hx")
    builder.setupOS2(sTypoAscender=round(source["hhea"].ascent * unit), sTypoDescender=round(source["hhea"].descent * unit),
                     sxHeight=low, sCapHeight=cap)
    builder.setupPost()
    builder.font["head"].created = builder.font["head"].modified = 3850000000
    builder.font.recalcTimestamp = False
    builder.save(target)
    print(f"{len(missing)} chữ -> {target}")


if __name__ == "__main__":
    main(*sys.argv[1:])
