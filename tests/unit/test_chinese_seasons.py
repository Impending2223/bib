"""tools/dates/chinese_seasons.py (C6 [69ba]; the owner's answer of Dec. 15, 2026, old-rulings short list item 13): a
Chinese source's season word placed by the Chinese reckoning."""
import importlib.util
import os

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
spec = importlib.util.spec_from_file_location("chinese_seasons", os.path.join(ROOT, "tools", "dates", "chinese_seasons.py"))
C = importlib.util.module_from_spec(spec)
spec.loader.exec_module(C)

LANGS = {"w.zh": "zh", "w.pinyin": "foreign", "w.en": False}
CHECK = " Check: the season's days."


def test_which_source():
    assert C.source_kind("[[w.en]], 4. The words: 一九六一年秋天.", LANGS) == "zh"      # a season's character
    assert C.source_kind("[[w.en]], 4 (春节).", LANGS) is None                          # a festival, not a season
    assert C.source_kind("[[w.zh]], 4. Made public: [[w.en]] (1994).", LANGS) == "zh"   # after Made public: not a source
    assert C.source_kind("[[w.pinyin]], 4.", LANGS, "china-famine") == "zh"
    assert C.source_kind("[[w.pinyin]], 4.", LANGS, "vietnam-hanoi") is None
    assert C.source_kind("[[w.zh]], 4; [[w.en]], 9.", LANGS) == "mixed"
    assert C.source_kind("[[w.en]], 9.", LANGS) is None


def test_the_wordings():
    assert C.parse_q("spring") == ("spring", None, "")
    assert C.parse_q("in spring") == ("spring", None, "")
    assert C.parse_q("early winter") == ("winter", "early", "")
    assert C.parse_q("summer, early") == ("summer", "early", "")
    assert C.parse_q("autumn's end") == ("autumn", "late", "")
    assert C.parse_q("by spring") == ("spring", None, "by")
    assert C.parse_q("winter–spring") is None and C.parse_q("spring or early summer") is None


def test_a_year_dated_entry():
    e = {"when": "1961, early winter", "date": "1961", "at": "before 1961-12-21", "n": "[[w.zh]], 710."}
    ch, why = C.plan(e, LANGS)
    assert why == "changed"
    assert ch == {"when": "1961, early winter (Chinese seasons)", "at": "before 1961-11", "n": "[[w.zh]], 710." + CHECK}
    e = {"when": "1960, spring", "date": "1960", "at": "before 1960-03-20", "n": "[[w.zh]], 5." + CHECK}
    assert C.plan(e, LANGS)[0] == {"when": "1960, spring (Chinese seasons)", "at": "before 1960-02",
                                   "n": "[[w.zh]], 5." + CHECK}                        # the Check once
    e = {"when": "1963–64, winter", "date": "1963", "at": "before 1963-12-22", "n": "[[w.zh]], 5."}
    assert C.plan(e, LANGS)[0]["at"] == "before 1963-11"
    e = {"when": "1966, late winter", "date": "1966", "n": "[[w.zh]], 5."}
    assert C.plan(e, LANGS) == (None, "a late winter: January of the next year")


def test_a_month_dated_entry():
    e = {"when": "Mar., in spring", "date": "1961-03", "at": "before 1961-03-21", "n": "[[w.zh]], 5."}
    ch, why = C.plan(e, LANGS)
    assert why == "changed" and ch["at"] is None and ch["when"] == "Mar., in spring (Chinese seasons)"
    e = {"when": "Dec., early winter", "date": "1961-12", "at": "before 1961-12-21",
         "n": "[[w.zh]], 710. Check: the month: the book has early winter 1961 (初冬)."}
    ch, why = C.plan(e, LANGS)
    assert ch["date"] == "1961-11" and ch["when"] == "Nov., early winter (Chinese seasons)" and ch["at"] is None
    e = {"when": "Dec., early winter", "date": "1961-12", "n": "[[w.zh]], 710."}
    assert C.plan(e, LANGS) == (None, "the month is outside the Chinese season")


def test_left_alone():
    assert C.plan({"when": "1961, spring", "date": "1961", "n": "[[w.en]], 5."}, LANGS) == (None, None)
    assert C.plan({"when": "Feb., Spring Festival", "date": "1962-02", "n": "[[w.zh]], 5."}, LANGS) == (None, None)
    assert C.plan({"when": "1961, autumn (Chinese seasons)", "date": "1961", "n": "[[w.zh]]"}, LANGS) == (None, None)


def test_the_file_text():
    text = ("entries:\n  - id: cal.1961.x\n    when: 1961, spring\n    date: '1961'\n    thread: china\n"
            "    c: A.\n    n: '[[w.zh]], 5.'\n  - id: cal.1961.y\n    when: '1961'\n    date: '1961'\n    c: B.\n")
    new, log = C.change_file(text, LANGS)
    assert log == [("cal.1961.x", "1961, spring", "changed")]
    assert new == ("entries:\n  - id: cal.1961.x\n    when: 1961, spring (Chinese seasons)\n    date: '1961'\n"
                   "    at: before 1961-02\n    thread: china\n    c: A.\n    n: '[[w.zh]], 5. Check: the season''s days.'\n"
                   "  - id: cal.1961.y\n    when: '1961'\n    date: '1961'\n    c: B.\n")
