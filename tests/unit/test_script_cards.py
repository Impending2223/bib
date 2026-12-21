"""Cards in a non-Latin script or in Vietnamese short of transliteration, script or English (zhcite.py STYLE 6; the
owner, Dec. 20, 2026)."""
import os
import sys
from types import SimpleNamespace

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "tools"))
from bib import zhcite  # noqa: E402


def series(**cards):
    return SimpleNamespace(works=SimpleNamespace(cards=cards))


def kinds(out):
    return {(c, "English" if "English" in m else "author" if m.startswith(("author", "editor")) else "script")
            for c, m in out}


def test_is_pinyin():
    assert zhcite.is_pinyin("Kucheng weiju: Zhou Enlai zai 1967")
    assert zhcite.is_pinyin("Zai lishi de dang'anli: Wenge fengyunlu")
    assert zhcite.is_pinyin("Canyue wenjian, 12 vols.")
    assert not zhcite.is_pinyin("Krovavyi sneg Damanskogo: Sobytiya 1966–1969 gg.")
    assert not zhcite.is_pinyin("The Chinese Food Purchases")


def test_languages():
    L = zhcite.language
    assert L({"title": "Pensioner soyuznogo znacheniya"}) == "Russian"
    assert L({"c": "*Pamyatnoe* Памятное (1988)"}) == "Russian"
    assert L({"title": "Medium Cool"}) is None
    assert L({"title": "Khrushchev Remembers"}) is None
    assert L({"c": "Lê Duẩn, *Thư vào Nam* [Letters to the South] (1985)"}) == "Vietnamese"
    assert L({"title": "Vietnam's Lost Revolution: Ngô Đình Diệm's Failure to Build an Independent Nation"}) is None
    assert L({"title": "România şi războiul americano-vietnamez"}) is None
    assert L({"title": "Kucheng weiju: Zhou Enlai zai 1967"}) == "Chinese"


def test_card_problems():
    cards = {
        "w.good": {"title": "Zai lishi juren shenbian", "script": "在历史巨人身边", "trans": "At the side",
                   "author": ["Shi Zhe 师哲"]},
        "w.bare": {"title": "Kucheng weiju: Zhou Enlai zai 1967", "author": ["Chen Yangyong"]},
        "w.ru": {"title": "Koreiskii poluostrov i interesy Rossii", "author": ["V. P. Tkachenko"]},
        "w.ruold": {"c": "*Pamyatnoe* Памятное (1988)"},
        "w.vi": {"c": "Hoàng Cầm, *Chặng đường mười nghìn ngày* (2001)"},
        "w.viok": {"c": "Lê Duẩn, *Thư vào Nam* [Letters to the South] (1985)"},
        "w.en": {"title": "The Chinese Food Purchases", "author": ["Barry"]},
    }
    assert kinds(zhcite.script_card_problems(series(**cards))) == {
        ("w.bare", "script"), ("w.bare", "English"), ("w.bare", "author"),
        ("w.ru", "script"), ("w.ru", "English"), ("w.ru", "author"),
        ("w.ruold", "English"), ("w.vi", "English")}
