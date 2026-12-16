"""tools/survey/ocr.py: its pure parts on tables of inputs: the soundness of a text layer, the printed page read from
a running head and inferred from the pages around, the page markers and their reading back, the years in Arabic and
Chinese numerals, and the record written into a book-check file (the one change it makes to the repository)."""
import os
import sys

import pytest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "tools", "survey"))
import ocr as O  # noqa: E402


@pytest.mark.parametrize("pages,cjk,want", [
    (["The President met the Cabinet at ten. " * 5] * 10, False, True),
    (["\x0c"] * 10, False, False),                                              # a scan: no layer
    (["中共中央关于农村人民公社的指示，一九六一年五月。" * 6] * 10, True, True),
    (["�" * 3 + "abc " * 50] * 10, False, False),                         # replacement characters
    (["ÿþ¤¦§¨©ª«¬®¯°±²³´µ¶·¸¹º»¼½¾" * 6] * 10, False, False),                  # a broken font
    (["The President met the Cabinet at ten. " * 5] * 7 + [""] * 3, False, False),  # 70% of pages: not enough
])
def test_layer_sound(pages, cjk, want):
    assert O.layer_sound(pages, cjk=cjk) is want


@pytest.mark.parametrize("text,want", [
    ("第三十七册(一九六一年五月)                   35\n\n者把工程", 35),
    ("36                      中共中央文件选集\n正文", 36),
    ("376 中共中央文件选集(一九四九年十月一一九六六年五月)\n员", 376),           # one space, a long head
    ("\n\n  1\n\n编辑出版说明", 1),
    ("中共中央关于城市人民公社问题的指示\n(一九六一年五月)", None),
    ("第三十七册 35", None),                                                    # one space: not a folio
    ("", None),
])
def test_read_folio(text, want):
    assert O.read_folio(text) == want


def test_assign_folios():
    read = {p: p - 15 for p in range(20, 40)}
    read[25] = None          # not read
    read[30] = 3             # misread (OCR: 3 for 15)
    read[31] = 16            # right
    got = O.assign_folios(read)
    assert got[24] == (9, False)
    assert got[25] == (10, True)
    assert got[30] == (15, True)
    assert got[31] == (16, False)


def test_assign_folios_tie():
    # vol. 37, PDF 385-399: 390 misread 378, 391-392 not read, 394 misread 899
    read = {385: 370, 386: 371, 387: 372, 388: None, 389: 374, 390: 378, 391: None, 392: None, 393: 378, 394: 899,
            395: 380, 396: 381, 397: 382, 398: 383, 399: 384}
    got = O.assign_folios(read)
    assert got[390] == (375, True) and got[392] == (377, True) and got[394] == (379, True)


def test_assign_folios_ends():
    got = O.assign_folios({1: None, 2: None, 3: 1, 4: 2, 5: None})
    assert got[1] == (None, False) and got[3] == (1, False) and got[5] == (None, False)


def test_assign_folios_boundary():
    # vol. 37: contents pp. 1-8 on PDF 8-15 (only the even pages read), the text's p. 1 on PDF 16 (not read), 2 on 17
    read = {8: None, 9: 2, 10: None, 11: 4, 12: None, 13: 6, 14: None, 15: 8, 16: None, 17: 2, 18: 3, 19: 4, 20: 5}
    got = O.assign_folios(read)
    assert got[10] == (3, True) and got[14] == (7, True)
    assert got[16] == (None, False)          # the two sides disagree: not guessed
    assert got[17] == (2, False)             # read, and p. 3 on PDF 18 agrees: stands against the contents' side


def test_marker_round_trip():
    doc = "head\n\n" + O.marker(50, 35, False) + "\nA\n\n" + O.marker(51, 36, True) + "\nB\nC\n\n" \
        + O.marker(52, None, False) + "\n\n"
    assert O.split_pages(doc) == [(50, "35", "A"), (51, "36", "B\nC"), (52, "?", "")]


@pytest.mark.parametrize("text,want", [
    ("一九六〇年年底", {1960: 1}),
    ("一九六○年和一九六零年", {1960: 2}),
    ("一 九 六 一 年", {1961: 1}),                                              # spaces from OCR
    ("一九六O年 一九六0年", {1960: 2}),                                         # OCR's zeros
    ("一九六@〇年的粮食产量", {1960: 1}),                                       # a stray mark (vol. 37, p. 333)
    ("一九七〇年 一九七一年 一九五九年", {1970: 1}),
    ("1961年5月 1959 19601 1970", {1961: 1, 1970: 1}),
    ("一九六六年五月十六日", {1966: 1}),
    ("第三十七册", {}),
    # ranges and short years, as OCR gave them in vol. 37 (PDF 167, 180, 348)
    ("一九六O〇一 六一年度食油情况很不好", {1960: 1, 1961: 1}),
    ("改变一九六二一一六四年橡\n胶种植计划", {1962: 1, 1964: 1}),
    ("推迟到一九六五\n七年完成", {1965: 1}),                                  # 六 lost: the range end not counted
    ("五八年亩产为四斤 ,而六〇年又下降", {1960: 1}),
    ("六十一年 十六年 一九六〇——六一年度", {1960: 1, 1961: 1}),
])
def test_years(text, want):
    assert dict(O.years(text)) == want


def test_body_drops_running_head():
    assert O.body("第三十七册(一九六一年五月)          35\n一九六〇年") == "一九六〇年"
    assert O.body("标题(一九六一年五月)\n正文") == "标题(一九六一年五月)\n正文"


BC = "# Book-check: X\n\nThe set.\n\n## Vol. 37 (Dec. 16)\n\n**The copy.** 400 pages.\n\n## Vol. 38\n\nOther.\n"
LINE = "**The OCR text.** `x.ocr.txt`, Drive id `ABC`, beside the copy."


def test_record_under_heading():
    got = O.record_text(BC, "## Vol. 37 (Dec. 16)", LINE)
    assert got == BC.replace("400 pages.\n\n## Vol. 38", "400 pages.\n\n" + LINE + "\n\n## Vol. 38")
    assert O.record_text(got, "## Vol. 37 (Dec. 16)", LINE) == got          # twice is once


def test_record_new_heading_and_empty():
    got = O.record_text(BC, "## Vol. 39", LINE)
    assert got == BC + "\n## Vol. 39\n\n" + LINE + "\n"
    assert O.record_text("", "", LINE) == "\n\n" + LINE + "\n"


def test_record_last_section():
    md = "# T\n\n## Vol. 37\n\nText.\n"
    assert O.record_text(md, "## Vol. 37", LINE) == "# T\n\n## Vol. 37\n\nText.\n\n" + LINE + "\n"
