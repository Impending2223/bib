"""The Chinese in the calendar's lines (L4 [5232]): cjk.py, STYLE 8 to 13, on a table of the test's own; and
tools/works/zh_line.py, which writes the table (its STYLE 3, 4): a reader's row kept, a second run the same."""
import os
import sys

import pytest

from bib import cjk

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))

TABLE = {
    "分田单干": ("fentian dangan", ""), "散曲": ("sanqu", ""), "双十条": ("Shuangshi tiao", ""), "哨兵": ("shaobing", ""),
    "脱销": ("tuoxiao", ""), "国务院": ("Guowuyuan", ""), "六十条": ("Liushi tiao", ""), "不夜城": ("Bu ye cheng", ""),
    "必须有破有立": ("Bixu you po you li", ""), "三面红旗": ("Sanmian hongqi", ""), "红革会": ("Hongge hui", ""),
    "中央决定进行反击战役": ("Zhongyang jueding jinxing fanji zhanyi", ""), "当前形势怀感": ("Dangqian xingshi huaigan", ""),
    "关于紧急调运粮食的几项措施的报告": ("Guanyu jinji diaoyun liangshi de ji xiang cuoshi de baogao", ""),
    "安特威": ("Anteway", "name"), "上邪": ("Shang ye", "term"), "人民日报": ("Renmin ribao", ""), "某公三哭": ("Mougong sanku", "term"),
    "下午": ("xiawu", ""), "上午 下午": ("shangwu xiawu", ""), "上午9时到12时": ("shangwu 9 shi dao 12 shi", ""), "长" * 41: ("chang", ""),
    "念奴娇·鸟儿问答": ("Niannujiao: niao'er wenda", "cite"), "七律·洪都": ("Qilü: Hongdu", "cite"),
}


@pytest.fixture(autouse=True)
def small_table(monkeypatch):
    monkeypatch.setattr(cjk, "table", lambda: TABLE)
    cjk.walk.cache_clear()
    yield
    cjk.walk.cache_clear()


LINES = [  # (the line in the data, as shown, "The words:" of the citation block)
    # a term the line keeps as Chinese: its characters stay
    ("Officials defend fentian dangan 分田单干.", "Officials defend fentian dangan 分田单干.", ""),
    ("writes a *sanqu* 散曲.", "writes a *sanqu* 散曲.", ""),
    ('his "Dangqian xingshi huaigan" 当前形势怀感 is read.', 'his "Dangqian xingshi huaigan" 当前形势怀感 is read.', ""),
    # a translation: the English alone, the rest to the citation
    ('studies the "Double Ten Points" 双十条.', 'studies the "Double Ten Points".', "Shuangshi tiao 双十条"),
    ("the sentry 哨兵 calls.", "the sentry calls.", "shaobing 哨兵"),
    ("goods off sale 脱销 there.", "goods off sale there.", "tuoxiao 脱销"),
    ("sees *City Without Night* 《不夜城》.", "sees *City Without Night*.", "Bu ye cheng 不夜城"),
    ("revises the Sixty Articles 六十条.", "revises the Sixty Articles.", "Liushi tiao 六十条"),
    ('a song, "Yinshua gongren zhi ge" 印刷工人之歌 ("Printing Workers\' Songs").', 'a song, "Printing Workers\' Songs".',
     "Yinshua gongren zhi ge 印刷工人之歌"),
    ('Mao: "中央决定进行反击战役" (the Center has decided on a counterattack).',
     'Mao: "the Center has decided on a counterattack".', "Zhongyang jueding jinxing fanji zhanyi 中央决定进行反击战役"),
    # a name: as before
    ("the State Council 国务院 and *Renmin ribao* 人民日报 in Hangzhou 杭州.", "the State Council and *Renmin ribao* in Hangzhou.", ""),
    ('receives "Anteway" 安特威.', 'receives "Anteway" 安特威.', ""),
    ('the "Hongge hui" 红革会 meets.', 'the "Hongge hui" meets.', ""),
    # characters alone: their pinyin before them; not a name's
    ('to the team: "必须有破有立"; and', 'to the team: "Bixu you po you li 必须有破有立"; and', ""),
    ("The slogan 三面红旗 rang out.", "The slogan Sanmian hongqi 三面红旗 rang out.", ""),
    ("led by 莫纳·孟杜 and 帕里夫蒂.", "led by 莫纳·孟杜 and 帕里夫蒂.", ""),
    # the dot is a name's, but for a run whose kind a reader has set: a poem's title (STYLE 8e)
    ('the poem "Birds, to the tune Niannujiao" 念奴娇·鸟儿问答: the roc.', 'the poem "Birds, to the tune Niannujiao": the roc.',
     "Niannujiao: niao'er wenda 念奴娇·鸟儿问答"),
    ('the poem "Hongdu in Verse" 七律·洪都.', 'the poem "Hongdu in Verse".', "Qilü: Hongdu 七律·洪都"),
    ('the poem "Birds, to the tune Dielianhua" 蝶恋花·鸟.', 'the poem "Birds, to the tune Dielianhua".', ""),
    ('receives "Mengna Mengdu" 莫纳·孟杜.', 'receives "Mengna Mengdu" 莫纳·孟杜.', ""),
    # the pinyin with more than its English after it
    ('"Mougong sanku" 某公三哭 ("A gentleman weeps": Khrushchev), read out.',
     '"Mougong sanku" 某公三哭 ("A gentleman weeps": Khrushchev), read out.', ""),
]


@pytest.mark.parametrize("line, shown, words", LINES)
def test_line_and_citation(line, shown, words):
    w = cjk.walk(line)
    assert w.line == shown and cjk.words_sentence(w.cites) == words
    assert cjk.drop(shown) == shown                                 # STYLE 6: a second pass changes nothing


def test_several_translations_name_their_english():
    w = cjk.walk('the "Double Ten Points" 双十条, the sentry 哨兵 and *City Without Night* 《不夜城》.')
    assert cjk.words_sentence(w.cites) == ('Shuangshi tiao 双十条 ("Double Ten Points"); shaobing 哨兵 ("sentry"); '
                                           'Bu ye cheng 不夜城 (*City Without Night*)')


def test_a_long_title_after_the_words_of_the_line():
    w = cjk.walk("the sentry 哨兵; a report on shipping grain 《关于紧急调运粮食的几项措施的报告》.")
    assert w.line == "the sentry; a report on shipping grain."
    assert '("report on shipping grain")' in cjk.words_sentence(w.cites)


def test_unsure():
    assert cjk.walk('the "Hongge hui" 红革会 meets.').unsure == (('"Hongge hui"', "红革会"),)


class _S:
    works = None

    def __init__(self, ents):
        class L:
            kind, key = "calendar", "cal"
        self.lists, self._cjk_names, self._first_cjk = {"cal": L}, {}, set()
        self._page_rows = {"cal": [(h, e) for h, e in ents]}


def test_first_on_the_page():
    """A term's characters at its first appearance on each page; the pinyin alone after."""
    es = [{"id": i, "c": "defend fentian dangan 分田单干."} for i in "abc"]
    s = _S([(1, es[0]), (1, es[1]), (2, es[2])])
    shown = [cjk.drop(e["c"], cjk.later(s, e)) for e in es]
    assert shown == ["defend fentian dangan 分田单干.", "defend fentian dangan.", "defend fentian dangan 分田单干."]


def test_the_words_in_the_block():
    e = {"id": "q", "c": 'the "Double Ten Points" 双十条.', "n": "[[w.x]], 3."}
    x = cjk.Entry(_S([(1, e)]), e).claim(set())
    assert x.tail("[[w.x]], 3. Names: Mao Zedong.") == "[[w.x]], 3. The words: Shuangshi tiao 双十条. Names: Mao Zedong."
    # joined to the note's own; not where the note, or a card's full cite, gives them
    assert x.tail("[[w.x]], 3. The words: 下午 (IV, 94).") == "[[w.x]], 3. The words: Shuangshi tiao 双十条; xiawu 下午 (IV, 94)."
    assert x.tail("[[w.x]], 3 (Shuangshi tiao 双十条).") == "[[w.x]], 3 (Shuangshi tiao 双十条)."
    assert x.tail("[[w.x]], 3. The words: 晚讲双十条 (3).") == \
        "[[w.x]], 3. The words: Shuangshi tiao 双十条; 晚讲双十条 (3)."          # the characters alone: no pinyin
    assert x.tail("[[w.x]], 3.", frozenset({"双十条"})) == "[[w.x]], 3."


WORDS = [  # a note, and the note as the page has it (STYLE 12)
    ("[[w.x]], 3. The words: 下午 (IV, 94).", "[[w.x]], 3. The words: xiawu 下午 (IV, 94)."),
    ("The words: 上午9时到12时 (1); 下午. Names: Mao Zedong 毛泽东.",
     "The words: shangwu 9 shi dao 12 shi 上午9时到12时 (1); xiawu 下午. Names: Mao Zedong 毛泽东."),
    ("The words: xiawu 下午 (3).", "The words: xiawu 下午 (3)."),                     # a reader's pinyin is there
    ("The words: 夜间 (3).", "The words: 夜间 (3)."),                                 # no row: never made up
    (f"The words: {'长' * 41} (3).", f"The words: chang {'长' * 41} (3)."),           # a long quotation too
    ("The words: (下午) 双十条.", "The words: (下午) Shuangshi tiao 双十条."),
    ("He notes 下午 there. The words: 下午.", "He notes 下午 there. The words: xiawu 下午."),
    ("The words: 午後 (3).", "The words: 午後 (3)."),
    ("The words: 上午　下午 (3).", "The words: shangwu xiawu 上午　下午 (3)."),       # a wide space: the row has a plain one
]


@pytest.mark.parametrize("note, shown", WORDS)
def test_the_notes_own_words(note, shown):
    assert cjk.words_pinyin(note) == shown
    assert cjk.words_pinyin(shown) == shown                         # a second pass changes nothing


def test_the_table_is_made_once(tmp_path, monkeypatch):
    """A reader's row is never changed; an entry's own pinyin is taken before the script's; a second run is the same."""
    sys.path.insert(0, os.path.join(ROOT, "tools", "works"))
    import zh_line as z

    class L:
        kind, key = "calendar", "cal"

        def entries(self):
            return [(None, e) for e in ents]
    ents = [{"id": "a", "c": 'the "Double Ten Points" 双十条 and *City Without Night* 《不夜城》; "上邪" 上邪; the sentry 哨兵.',
             "n": '"Bu ye cheng" 不夜城.'}]
    s = _S([(1, ents[0])])
    s.lists = {"cal": L()}
    make = {"双十条": "Shuangshi tiao", "不夜城": "Buyecheng", "哨兵": "Shaobing"}.get
    (tmp_path / "sources").mkdir()
    path = tmp_path / cjk.TABLE
    z.write_tsv(path, z.HEAD, [("哨兵", "Shao bing", "", "a reader")], z.NOTE)
    monkeypatch.setattr(cjk, "table", cjk.table)                    # put back after z.use
    rows = z.build_table(s, str(tmp_path), lambda k, title=True: make(k) or "X")
    assert rows["哨兵"] == ("Shao bing", "", "a reader")
    assert rows["不夜城"] == ("Bu ye cheng", "", "entry") and rows["双十条"] == ("Shuangshi tiao", "", "script")
    z.write_tsv(path, z.HEAD, [(k, *r) for k, r in sorted(rows.items())], z.NOTE)
    assert z.build_table(s, str(tmp_path), lambda k, title=True: make(k) or "X") == rows == z.read_table(path)
    # the reader's pinyin out of the entry (its English in the line now): the row stays while a line needs it
    ents[0]["n"] = ""
    assert z.build_table(s, str(tmp_path), lambda k, title=True: make(k) or "X") == rows
    ents[0]["c"] = "the sentry 哨兵."
    assert set(z.build_table(s, str(tmp_path), lambda k, title=True: make(k) or "X")) == {"哨兵"}
