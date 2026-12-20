"""Cards in pinyin short of the three parts of C24 (zhcite.py STYLE 6; the owner, Dec. 20, 2026)."""
import os
import sys
from types import SimpleNamespace

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "tools"))
from bib import zhcite  # noqa: E402


def series(**cards):
    return SimpleNamespace(works=SimpleNamespace(cards=cards))


def test_is_pinyin():
    assert zhcite.is_pinyin("Kucheng weiju: Zhou Enlai zai 1967")
    assert zhcite.is_pinyin("Zai lishi de dang'anli: Wenge fengyunlu")
    assert not zhcite.is_pinyin("Krovavyi sneg Damanskogo: Sobytiya 1966–1969 gg.")
    assert not zhcite.is_pinyin("The Chinese Food Purchases")
    assert not zhcite.is_pinyin("Vietnam Triangle: Moscow, Peking, Hanoi")


def test_card_problems():
    good = {"title": "Zai lishi juren shenbian", "script": "在历史巨人身边", "trans": "At the side of history's giants",
            "author": ["Shi Zhe 师哲"]}
    bare = {"title": "Kucheng weiju: Zhou Enlai zai 1967", "author": ["Chen Yangyong"]}
    old = {"title": "Zhong Yin Bianjiezhi Zhan Lishi Zhenxiang (The true history)", "script": "中印边界之战历史真相"}
    english = {"title": "The Chinese Food Purchases", "author": ["Barry"]}
    out = zhcite.pinyin_card_problems(series(**{"w.good": good, "w.bare": bare, "w.old": old, "w.en": english}))
    got = {(c, m.split(" (")[0].split(" '")[0]) for c, m in out}
    assert got == {("w.bare", "a title in pinyin without its characters"),
                   ("w.bare", "a title in pinyin without its English"),
                   ("w.bare", "author")}
