"""The names table (tools/bib/nameforms.py; tools/names/table.py, apply.py; the owner, Dec. 16, 2026): readings by
script, whether a Latin form reads a name's characters, true CJK names, the spelling skeleton, the register's rows
changed in place, a line fixed outside quotations, and check's rule. On readings and rows written for each test."""
import os
import sys

import pytest

from bib import lives, nameforms as N

sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))),
                                "tools", "names"))
import apply as A  # noqa: E402
import table as T  # noqa: E402

R = {  # char: mandarin, on, kun, hangul, viet
    "毛": ("máo", "MOU", "KE", "모", "mao"), "泽": ("zé", "TAKU", "SAWA", "택", "trạch"),
    "东": ("dōng", "TOU", "HIGASHI", "동", "đông"), "周": ("zhōu", "SHUU", "", "주", "chu"),
    "恩": ("ēn", "ON", "", "은", "ân"), "来": ("lái", "RAI", "", "래", "lai"),
    "金": ("jīn", "KIN", "KANE", "김 금", "kim"), "日": ("rì", "NICHI", "HI", "일", "nhật"),
    "成": ("chéng", "SEI", "NARU", "성", "thành"), "张": ("zhāng", "CHOU", "", "장", "trương"),
    "劲": ("jìn jìng", "KEI", "", "경", ""), "夫": ("fū", "FU", "", "부", "phu"),
    "黄": ("huáng", "KOU", "", "황", "hoàng"), "国": ("guó", "KOKU", "", "국", "quốc"),
    "越": ("yuè", "ETSU", "", "월", "việt"), "巴": ("bā", "HA", "", "파", "ba"),
    "德": ("dé", "TOKU", "", "덕", "đức"), "尔": ("ěr", "JI", "", "이", "nhĩ"),
    "孙": ("sūn", "SON", "", "손", "tôn"), "中": ("zhōng", "CHUU", "", "중", "trung"),
    "山": ("shān", "SAN", "", "산", "sơn"), "托": ("tuō", "TAKU", "", "탁", "thác"),
    "洛": ("luò", "RAKU", "", "락", "lạc"), "茨": ("cí", "SHI", "", "자", "từ"), "基": ("jī", "KI", "", "기", "cơ"),
}


@pytest.fixture(autouse=True)
def readings(monkeypatch):
    t = {c: {"mandarin": m.split(), "on": o.split(), "kun": k.split(), "hangul": h.split(), "viet": v.split(),
             "trad": ""} for c, (m, o, k, h, v) in R.items()}
    monkeypatch.setattr(N, "table_of_readings", lambda: t)
    monkeypatch.setattr(N, "learned_viet", lambda: {})
    monkeypatch.setattr(N, "transcribing", lambda: frozenset("巴德尔托洛茨基"))
    N.syllables.cache_clear() if hasattr(N.syllables, "cache_clear") else None
    monkeypatch.setattr(N, "syllables", lambda: frozenset(
        {N.plain(N.toneless(x)) for v in t.values() for x in v["mandarin"]}
        | {N.plain(N.wade_giles(N.toneless(x))) for v in t.values() for x in v["mandarin"]} | {"yat", "sen"}))
    yield


def test_readings_by_script():
    r = N.readings("毛泽东")
    assert r["pinyin"] == "Mao Zedong" and r["wade_giles"] == "Mao Tse-tung"
    assert N.readings("周恩来")["wade_giles"] == "Chou En-lai"
    assert N.mr("金日成") == "Kim Il-sŏng"
    assert N.vietnamese("黄国越") == "Hoàng Quốc Việt"
    assert N.pinyin("阿卜·杜勒") == ""                    # a dotted transcription has no reading


def test_wade_giles_syllables():
    assert [N.wade_giles(s) for s in ("zhou", "xiao", "qing", "zi", "shi", "ri", "guo", "jue", "ge")] == \
        ["chou", "hsiao", "ch'ing", "tzu", "shih", "jih", "kuo", "chüeh", "ko"]


def test_reads_as():
    assert N.reads_as("毛泽东", "Mao Zedong") == "Pinyin"
    assert N.reads_as("毛泽东", "Mao Tse-tung") == "Wade-Giles"
    assert N.reads_as("张劲夫", "Zhang Jingfu") == "Pinyin"      # any reading of each character
    assert N.reads_as("黄国越", "Hoàng Quốc Việt") == "Vietnamese"
    assert N.reads_as("金日成", "Kim Il Sung") == "Korean"
    assert N.reads_as("巴德尔", "Badr") == ""


def test_true_cjk():
    assert N.true_cjk("Mao Zedong", "毛泽东", "prc") == ("yes", "Pinyin")
    assert N.true_cjk("X", "阿卜·杜勒", "prc")[0] == "no"                 # the name dot
    assert N.true_cjk("Badr", "巴德尔", None)[0] == "no"                  # transcribing characters
    assert N.true_cjk("Trotsky", "托洛茨基", None)[0] == "no"
    assert N.true_cjk("Someone", "金日", "ussr")[0] == "no"               # a state not written in characters
    assert N.true_cjk('"Anzhai Kuzhi"', "安斋库治", "jp")[0] == "yes"     # Japanese (ruling 77)
    assert N.true_cjk("Sun Yat-sen", "孙中山", None)[0] == "?"           # for a reader


def test_skeleton_and_latin():
    assert {T.skeleton(w) for w in ("Qasim", "Qassim", "Kassem", "Kasim", "Kassim")} == {"kasim"}
    assert T.skeleton("Deng") != T.skeleton("Dong")
    assert T.latin_of("Qassim, Abdul Karim") == "Abdul Karim Qassim"
    assert T.latin_of("Badr 巴德尔") == "Badr"
    assert T.script_of("毛泽东") == "Han" and T.script_of("Хрущёв") == "Cyrillic"


def test_fix_line_outside_quotes_and_italics():
    fx = {"Qasim": "Qassim"}
    c = 'Qasim to Zaitsev: "Qasim will not yield." *Qasim and Iraq*; Qasim\'s army.'
    assert A.fix_line(c, fx) == 'Qassim to Zaitsev: "Qasim will not yield." *Qasim and Iraq*; Qassim\'s army.'
    assert A.fix_line("Qasimov came.", fx) == "Qasimov came."          # a whole word only


def test_line_problems(monkeypatch):
    e = {"id": "cal.x", "c": "Qasim speaks; \"Qasim\" quoted.", "tags": ["name:qassim-abdul-karim"]}
    out = list(N.line_problems(e, {"qassim-abdul-karim": {"Qasim": "Qassim"}}))
    assert len(out) == 1 and "Qassim" in out[0]
    e["tags"] = ["name:someone-else"]                                  # an untagged entry is not held
    assert not list(N.line_problems(e, {"qassim-abdul-karim": {"Qasim": "Qassim"}}))


def test_set_row_keeps_the_rest():
    text = ("# head\nbadr: {name: Badr, chars: 巴德尔}\nan-pingsheng: {name: An Pingsheng, polity: prc}\n"
            "fan-hong: {name: '\"Fan Hong\"', chars: 范鸿, polity: drv}\n")
    t = A.set_row(text, "badr", drop_chars=True)
    t = A.set_row(t, "an-pingsheng", chars="安平生")
    t = A.set_row(t, "fan-hong", drop_row=True)
    assert t == "# head\nbadr: {name: Badr}\nan-pingsheng: {name: An Pingsheng, chars: 安平生, polity: prc}\n"


def test_replace_name_in_line_and_names_sentence():
    e = {"c": 'Members: "Fan Hong" 范鸿 and others.', "n": "[[w.x]], 3. Names: Zhou Enlai, Fan Hong."}
    assert A.replace_name(e, '"Fan Hong"', "Phạm Hồng")
    assert e["c"] == "Members: Phạm Hồng 范鸿 and others."
    assert e["n"] == "[[w.x]], 3. Names: Zhou Enlai, Phạm Hồng."


def test_register_rule(monkeypatch):
    rows = {"badr": {"name": "Badr", "chars": "巴德尔"}, "mao-zedong": {"name": "Mao Zedong", "chars": "毛泽东"},
            "x": {"name": "X", "chars": "巴德尔"}, "x-2": {"name": "X", "chars": "托洛"}}
    monkeypatch.setattr(lives, "register", lambda: rows)
    monkeypatch.setattr(N, "fixes", lambda: {})
    out = list(N.problems(None))
    assert [m.split(":")[0] for _, m in out] == ["badr"]               # a second man's characters stay (x, x-2)


class _Cal:
    def __init__(self, *es):
        self.es = es

    def entries(self):
        return [(None, e) for e in self.es]


class _Series:
    def __init__(self, *es):
        self.lists = {"cal": _Cal(*es)}


def _register(monkeypatch, tmp_path, text):
    p = tmp_path / "people.yaml"
    p.write_text(text, encoding="utf-8")
    monkeypatch.setattr(lives, "register_path", lambda: str(p))


SAME = ("zhang-wei: {name: Zhang Wei, chars: 张葳, polity: prc}\n"
        "zhang-wei-2: {name: Zhang Wei, chars: 张维, polity: prc}\n"
        "zhang-wei-3: {name: Zhang Wei, chars: 张维, polity: prc, apart: [zhang-wei-2]}\n")


def test_two_men_of_the_same_characters_are_not_joined(monkeypatch, tmp_path):
    es = [{"id": f"cal.{k}", "c": "Zhang Wei 张维 attends.", "tags": [f"name:{k}"]} for k in ("zhang-wei-2", "zhang-wei-3")]
    for text in (SAME, SAME.replace("Zhang Wei, chars: 张维, polity: prc, apart", "Chang Wei, chars: 张维, polity: prc, apart")):
        _register(monkeypatch, tmp_path, text)
        _, _, joins, fill, strip, retags = A.plan(_Series(*es))
        assert (joins, fill, strip, retags) == ([], [], [], [])


def test_a_tag_goes_to_neither_of_two_men_of_the_characters(monkeypatch, tmp_path):
    e = {"id": "cal.x", "c": "Zhang Wei 张维 attends.", "tags": ["name:zhang-wei"]}
    _register(monkeypatch, tmp_path, SAME)
    assert A.plan(_Series(e))[-1] == []                                # 张维 is two men: the tag stays for a reader
    _register(monkeypatch, tmp_path, "".join(SAME.splitlines(True)[:2]))
    assert A.plan(_Series(e))[-1] == [("cal.x", "zhang-wei", "zhang-wei-2")]      # one man: as before


# ---- a transcription, for the note's "Names:" (nameforms STYLE 5)
def _table(monkeypatch, *rows):
    rows = [dict(key=k, form=f, true_cjk=v, fix="") for k, f, v in rows]
    monkeypatch.setattr(N, "table", lambda: rows)
    N._VERDICTS.clear()


def test_transcribed(monkeypatch):
    monkeypatch.setattr(lives, "register", lambda: {"zhou-enlai": {"name": "Zhou Enlai"}})
    _table(monkeypatch, ("badr", "巴德尔", "no"), ("sihanouk", "诺罗敦·西哈努克", "no"), ("sihanouk", "西哈努克", "?"),
           ("kim", "金日成", "yes"), ("x", "孙中山", "?"), ("", "托洛茨基", "no"))
    assert N.transcribed("巴德尔", "badr") and N.transcribed("巴德尔")
    assert N.transcribed("西哈努克", "sihanouk")                 # his other run settles it
    assert not N.transcribed("金日成", "kim") and not N.transcribed("孙中山", "x")
    assert N.transcribed("托洛茨基", "trotsky")                  # no row of his: the run's
    assert not N.transcribed("周恩来", "zhou-enlai", "Zhou Enlai")    # a line newer than the table
    N._VERDICTS.clear()


def test_names_sentence_of_a_transcribed_name(monkeypatch):
    from bib import cjk
    monkeypatch.setattr(lives, "register", dict)
    _table(monkeypatch, ("badr", "巴德尔", "no"), ("zhou-enlai", "周恩来", "yes"))

    class Lk:
        def names_resolved(self, toks, keys, chars=None):
            return [(t, {"Badr": "#badr", "Zhou Enlai": "#zhou-enlai"}[t]) for t in toks]

    class S:
        lists, _cjk_names, _cjk_linker = {}, {}, Lk()
    e = {"id": "t", "c": "Zhou Enlai 周恩来 receives Badr 巴德尔.", "n": "[[w.x]], 3. Names: Zhou Enlai, Badr."}
    assert cjk.plan(S(), e) == ([("Zhou Enlai", "周恩来")], [])  # his characters nowhere, not in "Characters:" either
    N._VERDICTS.clear()


# ---- the authority column, a table out of date (table.py STYLE 8, 9)
def test_changes_and_stale(monkeypatch, tmp_path):
    def row(k, f, **o):
        return {**dict.fromkeys(T.COLS, ""), "key": k, "form": f, **o}
    old = [row("a", "A", seen="1"), row("b", "B")]
    assert T.changes(old, [row("a", "A", seen="9", where="x"), row("b", "B")]) == ([], [], [])
    new = [row("a", "A", authority="wikidata:Q1"), row("c", "C")]
    assert T.changes(old, new) == ([("c", "C")], [("b", "B")], [("a", "A")])
    monkeypatch.setattr(T, "OUT", str(tmp_path / "t.tsv"))
    assert "not there" in T.stale(new)
    (tmp_path / "t.tsv").write_text("x")
    monkeypatch.setattr(N, "table", lambda: old)
    assert T.stale(old) == ""
    assert "1 rows to add, 1 to drop, 1 changed" in T.stale(new)


def test_a_readers_verdicts_are_yes_or_no_and_name_a_person():
    """The file as it stands, sources/cjk-verdicts.tsv (nameforms STYLE 6)."""
    import csv
    import os
    path = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "sources")
    with open(os.path.join(path, "cjk-verdicts.tsv"), encoding="utf-8") as f:
        rows = list(csv.DictReader((ln for ln in f if not ln.startswith("#")), delimiter="\t"))
    with open(os.path.join(path, "people.yaml"), encoding="utf-8") as f:
        keys = {ln.split(":")[0] for ln in f}
    assert rows and {r["true_cjk"] for r in rows} <= {"yes", "no"}
    assert {r["key"] for r in rows} <= keys and all(r["why"] for r in rows)
