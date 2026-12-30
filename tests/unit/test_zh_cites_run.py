"""tools/works/zh_cites.py of Dec. 22, 2026: the *Hongqi* and the *Guangming ribao*, the titles in the calendar's lines,
the Xinhua credit, the script's own pinyin made again; the whole run on a small tree, and a second run that changes
nothing (its STYLE 1a, 9-11; zhcite.py, STYLE 7, 8)."""
import os
import sys

import pytest
import yaml

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.join(ROOT, "tools", "works"))
pytest.importorskip("pypinyin")
pytest.importorskip("jieba")
import zh_cites as z  # noqa: E402
from bib import claims, zhcite  # noqa: E402

RMRB = "[[w.renmin-ribao]], [Sept. 10, 1963, 3](https://cn.govopendata.com/renminribao/1963/09/10/3/)"


# --- the two later papers (zhcite STYLE 7) ---

@pytest.mark.parametrize("old, new", [
    ("*Hongqi*, 1960, no. 24 (cited by X)", "[[w.hongqi]], no. 24 (1960) (cited by X)"),
    ("*Hongqi* 红旗 1967 no. 12.", "[[w.hongqi]], no. 12 (1967)."),
    ("Hongqi, no. 14, Nov. 1, 1966, 1–3.", "[[w.hongqi]], no. 14 (Nov. 1, 1966), 1–3."),
    ("*Hongqi*, nos. 20–21, Nov. 1, 1960.", "[[w.hongqi]], nos. 20–21 (Nov. 1, 1960)."),
    ("*Hongqi*, no. 11 of Aug. 21, 1966.", "[[w.hongqi]], no. 11 (Aug. 21, 1966)."),
    ("*Hongqi*, Aug. 1, 1967, 43–47.", "[[w.hongqi]], Aug. 1, 1967, 43–47."),
    ("*Guangming ribao* 《光明日报》, Jan. 1, 1963.", "[[w.guangming-ribao]], Jan. 1, 1963."),
    ("Guangming ribao, Feb. 11, 1961, p. 3 (x).", "[[w.guangming-ribao]], Feb. 11, 1961, 3 (x)."),
])
def test_later_papers(old, new):
    assert z.transform("To check: " + old)[0] == "To check: " + new
    assert z.transform("To check: " + new)[0] == "To check: " + new
    assert zhcite.text_problems("To check: " + old, True)[0][0] == "error"
    assert zhcite.text_problems("To check: " + old, False)[0][0] == "warn"          # before the run (STYLE 4)
    assert not [p for p in zhcite.text_problems("To check: " + new) if "by name" in p[1]]


@pytest.mark.parametrize("prose", ["the *Hongqi* editorial", "in *Hongqi* no. 11, Aug.", "*Hongqi* no. 3 on the 23rd"])
def test_a_mention_is_left(prose):
    assert z.transform(prose)[0] == prose


# --- titles in a line (STYLE 8, 10) ---

def test_title_forms():
    t = lambda v: z.titles(v)[0]
    assert t('writes "On Hai Rui" 《论海瑞》.') == 'writes "Lun Hai Rui" 论海瑞 ("On Hai Rui").'
    assert t('"Yao rushi fanying qingkuang" 《要如實反映情況》') == '"Yao rushi fanying qingkuang" 要如實反映情況'
    own = '"\'Wenhui bao\' de xueshu ban" 〈文汇报〉的学术版 ("The academic edition of *Wenhui bao*")'
    assert t(own) == own and not zhcite.GLOSSED.search(own)


@pytest.mark.parametrize("v", ['reports on the "five winds" 《關於五風情況》.',                    # a part of the title
                               'after it ("after the Yulu was issued," 《語錄》下發後)',            # a longer quotation
                               '"A reply to Thorez 多列士" 《答多列士同志》'])                      # characters in the English
def test_what_is_not_the_title_is_listed(v):
    new, wants, n = z.titles(v)
    assert new == v and n == 0 and "by hand" in wants[0][0]


# --- the credit (zhcite STYLE 8) ---

@pytest.mark.parametrize("after, left, place, day", [
    (" (Xinhua, Hanoi, the 6th). The words: x.", ". The words: x.", "Hanoi", 6),
    (" (Xinhua, 上海九日电). The words: x.", ". The words: x.", "Shanghai", 9),
    (" (Xinhua, Hanoi, the 6th, from the Liberation News Agency).", " (from the Liberation News Agency).", "Hanoi", 6),
    (" (the speech's text, Xinhua, the 14th).", " (the speech's text).", None, 14),
    (". The words: 今天 (Sept. 10, 1963, 3). Xinhua, Peking, the 9th. Names: X.",
     ". The words: 今天 (Sept. 10, 1963, 3). Names: X.", "Peking", 9),
    (". The words: 今天 (Sept. 10, 1963, 3). Xinhua, undated.", ". The words: 今天 (Sept. 10, 1963, 3).", None, "undated"),
])
def test_credit(after, left, place, day):
    new, found = z.uncredit(RMRB + after)
    assert new == RMRB + left
    assert [f[3:5] for f in found] == [(place, day)]
    assert z.uncredit(new) == (new, [])
    assert zhcite.text_problems(RMRB + after)[0][0] == "error"


def test_photograph():
    assert z.uncredit("Photograph (Xinhua), " + RMRB)[0] == "Photograph, " + RMRB
    assert z.uncredit("Photograph (Albanian Telegraphic Agency, released by Xinhua), " + RMRB)[0] == \
        "Photograph (Albanian Telegraphic Agency), " + RMRB


@pytest.mark.parametrize("v", [
    "Xinhua's *Cankao ziliao*, Sept. 10, 1963. " + RMRB + ".",
    RMRB + ". Made public: Sept. 10, 1963, by Xinhua.",
    RMRB + " (Tass, Moscow, the 9th).",
])
def test_not_a_credit(v):
    assert z.uncredit(v) == (v, []) and zhcite.mentions(v) == []


@pytest.mark.parametrize("v", [
    RMRB + " (Xinhua, Washington, the 18th, as the paper gives the report). The words: x.",
    RMRB + ". The words: x (Sept. 10, 1963, 3). Xinhua, the 14th, with no other dateline; the Peking place is presumed.",
])
def test_unsure_is_listed_not_changed(v):
    assert z.uncredit(v) == (v, []) and len(zhcite.mentions(v)) == 1


def test_dateline_of_the_month_before():
    assert z.dateline_day(30, "[[w.renmin-ribao]], [Nov. 1, 1964, 1](https://x)") == "Oct. 30"
    assert z.dateline_day(9, RMRB) == "Sept. 9"


# --- the whole run ---

LINE = 'The committee prints "Things look better" 《形势好转》.{1} A meeting follows.{2}'


def tree(tmp_path):
    for d in ("lists/cal", "works", "sources", "notes/cjk", "notes/nyt"):
        (tmp_path / d).mkdir(parents=True)
    (tmp_path / "works/h.yaml").write_text("entries:\n  - id: w.hongqi\n    kind: periodical\n    c: '*Hongqi* 红旗'\n", encoding="utf-8")
    (tmp_path / "works/g.yaml").write_text("entries:\n  - id: w.gu\n    c: A\n  - id: w.gulag\n    c: B\n", encoding="utf-8")
    (tmp_path / "sources/places.yaml").write_text("- {key: hanoi, name: Hanoi}\n", encoding="utf-8")
    plain = claims.chash("The committee prints \"Things look better\" 《形势好转》. A meeting follows.")

    def entry(eid, c, n, *more):
        q = lambda t: "'" + t.replace("'", "''") + "'"
        return "\n".join([f"  - id: {eid}", "    when: Sept. 9", "    date: '1963-09-09'", "    thread: laos",
                          f"    c: {q(c)}", f"    n: {q(n)}", *more]) + "\n"
    credit = RMRB + " (Xinhua, Hanoi, the 9th). The words: 今天 (Sept. 10, 1963, 3)."
    (tmp_path / "lists/cal/196309.yaml").write_text(
        "entries:\n"
        + entry("cal.1963-09-09.a", LINE, "[[w.gu]], 5.", "    src:", f"      c: {plain}", "      rows:",
                "        - 'w.gu 5: 1'", "    tags: [ok:x]")
        + entry("cal.1963-09-09.b", "The party issues a statement.", credit)
        + entry("cal.1963-09-09.c", "The party issues a statement.", credit, "    tags: [ok:fields-place]")
        + entry("cal.1963-09-09.d", "A meeting.",
                '"Kelubo he nihelu huitan" 克虏伯和尼赫鲁会谈 ("They meet"), ' + RMRB + '. "Nihelu huidaole" 尼赫鲁回到了 '
                '("Nehru is back"), ' + RMRB + "."),
        encoding="utf-8")
    z.write_made(tmp_path, {("克虏伯和尼赫鲁会谈", "Kelubo he nihelu huitan")})
    return tmp_path


def snapshot(root):
    return {p: p.read_bytes() for p in sorted(root.rglob("*")) if p.is_file()}


def test_the_run(tmp_path):
    root = tree(tmp_path)
    before = snapshot(root)
    z.run(root, False)
    assert snapshot(root) == before                       # a dry run writes nothing
    z.run(root, True)
    text = (root / "lists/cal/196309.yaml").read_text(encoding="utf-8")
    es = {e["id"][-1]: e for e in yaml.safe_load(text)["entries"]}
    assert es["a"]["c"] == 'The committee prints "Xingshi haozhuan" 形势好转 ("Things look better").{1} A meeting follows.{2}'
    assert str(es["a"]["src"]["c"]) == claims.chash(z.cuts.strip(es["a"]["c"])[0])
    assert es["b"]["place"] == "hanoi" and "Xinhua" not in es["b"]["n"]
    assert "place" not in es["c"] and "Xinhua" not in es["c"]["n"]
    assert '"Kelubo he Nihelu huitan"' in es["d"]["n"] and '"Nihelu huidaole"' in es["d"]["n"]      # a reader's is kept
    assert "cal.1963-09-09.b\tHanoi\tSept. 9\t今天\tyes" in (root / z.DATING).read_text(encoding="utf-8")
    assert "cal.1963-09-09.c\tthe place" in (root / z.UNSURE).read_text(encoding="utf-8")
    g = yaml.safe_load((root / "works/g.yaml").read_text(encoding="utf-8"))["entries"]
    assert [e["id"] for e in g] == ["w.gu", "w.guangming-ribao", "w.gulag"]
    assert yaml.safe_load((root / "works/h.yaml").read_text(encoding="utf-8"))["entries"][0]["short"] == "*Hongqi*"
    after = snapshot(root)
    z.run(root, True)
    assert snapshot(root) == after                        # a second run changes nothing


def test_peking_review_list(tmp_path):
    import peking_review_cites as p
    (tmp_path / "lists/cal").mkdir(parents=True)
    (tmp_path / "lists/cal/x.yaml").write_text(
        "entries:\n  - id: cal.x\n    n: 'Made public: *Peking Review*, Sept. 3, 1965. To check: \"Long Live It,\" "
        "[[w.peking-review]], no. 36 (Sept. 3, 1965), 9–30; [[w.renmin-ribao]], Sept. 3, 1965. The Peking Review staff.'\n",
        encoding="utf-8")
    (row,) = p.rows(str(tmp_path))
    assert row[:5] == ("cal.x", "Long Live It", "[[w.peking-review]], no. 36 (Sept. 3, 1965), 9–30", "2", "Peking Review")
    assert row[5] == "[[w.renmin-ribao]], Sept. 3, 1965"


MARKS = [  # a text, the same with the marks after italics gone (zh_cites.py, STYLE 12), how many are left for a reader
    ("sees *Tall Pines* 《高松图》, and *Hongqi* (《红旗》) too.", "sees *Tall Pines* 高松图, and *Hongqi* (红旗) too.", 0),
    ("Liu Bing 劉冰, *Fengyu suiyue: 1964–1976 de Qinghua* 《風雨歲月——1964-1976年的清華》 (2008), 3.",
     "Liu Bing 劉冰, *Fengyu suiyue: 1964–1976 de Qinghua* 風雨歲月——1964-1976年的清華 (2008), 3.", 0),
    ("the *ci* 《满江红》 is read.", None, 1),                       # a kind of poem, not the title
    ("*Hai Rui* 《海瑞罢官》 at Peking.", None, 1),                   # pinyin, and not the characters'
    ("*Selected Works* 《毛泽东选集》第四卷.", None, 1),
    ("*On the Preface* 《〈共产党人〉发刊词》.", None, 1),
    ("reads *Hongqi* and then 《红旗》; 'A title' 《红旗》.", None, 0),     # not after italics: another rule's
]


@pytest.mark.parametrize("was, now, left", MARKS)
def test_the_marks_after_italics(was, now, left):
    new, n, rows = z.unmark(was)
    assert new == (now or was) and len(rows) == left and bool(n) == bool(now)
    assert z.unmark(new)[0] == new


def test_the_run_of_italics(tmp_path):
    (tmp_path / "lists/cal").mkdir(parents=True)
    (tmp_path / "notes/cjk").mkdir(parents=True)
    line = "Mao sees *Tall Pines* 《高松图》."
    (tmp_path / "lists/cal/x.yaml").write_text(
        f"entries:\n  - id: cal.x\n    c: '{line}'\n    n: '*Hongqi* 《红旗》, 1961. \"Other\" 《别的》.'\n    src:\n"
        f"      c: {claims.chash(line)}\n      rows:\n        - 'w.a 1: all'\n", encoding="utf-8")
    before = snapshot(tmp_path)
    assert z.run_italics(str(tmp_path), False)[:3] == (2, 2, 1) and snapshot(tmp_path) == before
    z.run_italics(str(tmp_path), True)
    (e,) = yaml.safe_load((tmp_path / "lists/cal/x.yaml").read_text(encoding="utf-8"))["entries"]
    assert e["c"] == "Mao sees *Tall Pines* 高松图." and str(e["src"]["c"]) == claims.chash(e["c"])
    assert e["n"] == '*Hongqi* 红旗, 1961. "Other" 《别的》.'


UNCARDED = [  # a note, and each work it cites in words: its key, what the cite lacks (STYLE 13a, c)
    ("To check: Liu Bing 劉冰, *Fengyu suiyue* 風雨歲月 (\"Years of Wind and Rain\") (2008), 3.", [("fengyusuiyue", [])]),
    ("To check: Liu Bing, *Fengyu suiyue* 風雨歲月 (2008).", [("fengyusuiyue", ["English", "characters of the author Liu Bing"])]),
    ("[[w.x]], XXXV, 470 (《关于市场的指示》, Nov. 25, 1960).", [("guanyushichangdezhishi", ["pinyin", "English", "the marks taken off"])]),
    ("See *Tall Pines* 高松图; *Fengyu suiyue*, 9.", [("gaosongtu", ["pinyin"]), ("fengyusuiyue", ["characters", "English"])]),
    ('"Guanyu wufeng qingkuang" 關於五風情況 ("On the \'five winds\'"), Nov. 7, 1961.', [("guanyuwufengqingkuang", [])]),
    # not cites: the paper's own words, a name, the four papers and their items, a title of another language
    ("The words: 《红灯记》很好 (3). Names: Mao Zedong. Check: the Latin form of \"Lingmu Yixiong\" 铃木一雄.", []),
    ('"Kunming xinnian" 昆明新年 ("New Year at Kunming"), [[w.renmin-ribao]], Jan. 8, 1960, 1; the *Hongqi* of May.', []),
    ("*Chicago Defender*, *La Hora*, *One Canada*, *baochan daohu*.", []),
]


@pytest.mark.parametrize("note, found", UNCARDED)
def test_the_works_with_no_card(note, found):
    assert [(c.key, c.wants) for c in z.uncarded_cites(note)] == found


def test_the_uncarded_page_by_page(monkeypatch):
    class Works:
        cards = {"w.liu": {"title": "Fengyu suiyue: 1964", "script": "風雨歲月：1964"}, "w.gao": {"title": "Gaosong tu"}}

    class L:
        kind, key = "calendar", "cal"
    ents = [(1, {"id": "a", "date": "1960-01-02", "n": "*Huiyi qingkuang* 會議情況, 1; *Gaosong tu* 高松图, 2."}),
            (1, {"id": "b", "date": "1960-01-03", "n": "*Huiyi qingkuang* 會議情況 (\"The Meeting\"), 2."}),
            (2, {"id": "c", "date": "1960-02-03", "n": "*Huiyi qingkuang*, 3."})]

    class S:
        works, lists = Works, {"cal": L}
    monkeypatch.setattr(z.cjk, "page_rows", lambda series, lst: ents)
    rows, firsts, works = z.run_uncarded(S())
    assert (firsts, works) == (3, 2)
    assert [r[:6] for r in rows] == [
        ("Gaosong tu", "the link to its card, w.gao", "1960-01", "a", "1", "0"),
        ("Huiyi qingkuang", "English", "1960-01", "a", "2", "1"),
        ("Huiyi qingkuang", "characters; English", "1960-02", "c", "1", "0")]
    assert rows[2][7:9] == ("會議情況", "The Meeting")             # what another cite gives

