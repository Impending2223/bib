"""tools/sequence/page_order.py: the order on the page, by script (owner-rulings 93). Each test pins a rule of its
STYLE on pages and entries made up for the test; a failure is a change of behaviour.
"""
import importlib.util
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, ROOT)
_spec = importlib.util.spec_from_file_location("page_order", os.path.join(ROOT, "tools", "sequence", "page_order.py"))
pg = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(pg)
po = pg.po

YANG = "w.yang-shangkun-riji"
CHEN = "w.chen-yi-nianpu"
LBJ = "w.johnson-white-house-diary"

pg._GLOSS[:] = [{"Ke Qingshi": {"柯庆施"}, "Li Bozhao": {"李伯钊"}, "Reiz Malile": {"雷兹·马利列"}}]

DIARY_PAGE = """468         杨尚昆日记(上)

1月6日

昨夜三次泻肚，今天又泻了五次，大概是肠炎，吃东西不
小心。

上午老柯[1]、彭真、胡绳等同志来谈杭州读《政治经济
学》的问题。

中午到 2 时，主席在俱乐部召开常委会议，谈会议的日程问
题，决定从明天起开会。

夜 9 时到 10 时同伯钊一起去游泳，看了一些电报后睡觉。

1月7日 上海政治局扩大会议开始

上午 9 时半才起床，老赖、子龙等同志来谈话。

[1] 老柯，指柯庆施。
"""

CHRON_PAGE = """1961年11月    901

11月28日 致电阿尔巴尼亚外交部长什图拉，祝贺阿尔巴尼亚解放17周年。

11月29日 复照越南外交部长雍文谦，通知他中国政府同意他10月30日的照会中的观点。
会 晚上，应邀出席阿尔巴尼亚驻中国大使雷兹·马利列庆祝阿尔巴尼亚解放17周年的招待会，并讲话。

12月6日 晚上，应邀出席芬兰驻中国大使的招待会。
"""


class FakeTexts:
    def __init__(self, pages):
        self.pages = pages

    def page(self, key, p):
        return self.pages.get((key, p))


def ent(i, c, n, date="1960-01-06", **kw):
    e = {"id": f"cal.{date}.china-leadership{'-' + str(i) if i > 1 else ''}", "when": "x", "date": date,
         "thread": "china-leadership", "c": c, "n": n}
    e["when"] = {"01": "Jan.", "11": "Nov."}[date[5:7]] + " " + str(int(date[8:]))
    e.update(kw)
    return e


def run(entries, texts):
    r = pg.Reader(FakeTexts(texts))
    ex = {e["id"]: set() for e in entries}
    links, hand, counts = po.day(entries, ex, (), {}, text_order=r.text_order, dated=r.dated)
    return links, [pg.label(h, r) for h in hand], r


def pairs(links):
    return {(ls[0].later.rsplit(".", 1)[1][6:], ls[0].earlier.rsplit(".", 1)[1][6:]) for ls in links}


# STYLE 2: the page

def test_read_folio_first_or_last_lines():
    assert pg.read_folio("468   杨尚昆日记(上)\n正文\n", 468) == 468
    assert pg.read_folio("正文\n正文\n\n287\n", 287) == 287
    assert pg.read_folio("1961年11月    901\n正文", 905) == 901
    assert pg.read_folio("正文\n正文", 12) is None


def test_strip_page_drops_head_and_notes():
    lines = pg.strip_page(DIARY_PAGE, 468)
    assert not any("杨尚昆日记" in x for x in lines)
    assert not any("指柯庆施" in x for x in lines)
    assert any("上午老柯" in x for x in lines)


def test_texts_takes_unread_folio_only_with_a_neighbour_of_its_offset(tmp_path):
    d = tmp_path / "yang1"
    d.mkdir()
    (d / "index.json").write_text('{"10": {"pdf": 16, "folio": "ok"}, "11": {"pdf": 17, "folio": "unread"},'
                                  ' "12": {"pdf": 30, "folio": "unread"}}')
    for n in (16, 17, 30):
        (d / f"pdf-{n}.txt").write_text(f"page {n}")
    t = pg.Texts(str(tmp_path))
    assert t.page("yang1", 10) == "page 16"
    assert t.page("yang1", 11) == "page 17"
    assert t.page("yang1", 12) is None


# STYLE 3: the day on the page

def test_headings_and_the_days_part():
    p = pg.build([(468, DIARY_PAGE)], "zh")
    assert [(m, d) for _, m, d in p.heads] == [(1, 6), (1, 7)]
    lo, hi = pg.section(p, 1, 6)
    assert p.s[lo:hi].startswith("1月6日") and "1月7日" not in p.s[lo:hi]
    assert pg.section(p, 1, 9) is None


def test_ocr_slips_in_a_heading_mended_by_the_days_around_it():
    heads = [(0, 1, 56), (10, 1, 7), (20, 1, 8)]
    assert [h[2] for h in pg.fix_heads(heads)] == [6, 7, 8]
    heads = [(0, 4, 10), (10, 4, 1), (20, 4, 12)]
    assert [h[2] for h in pg.fix_heads(heads)] == [10, 11, 12]
    p = pg.build([(300, "1月5日 甲。\n2月1S日 乙。\n")], "zh")
    assert [d for _, _, d in p.heads] == [5, 15]


def test_a_day_carried_over_from_the_page_before():
    p = pg.build([(300, "接上页的内容。\n1月8日 乙。\n")], "zh")
    assert pg.section(p, 1, 7) == (0, p.heads[0][0])
    assert pg.section(p, 1, 7, need_head=True) is None
    assert pg.section(p, 1, 9) is None


def test_a_heading_must_follow_a_closed_sentence():
    p = pg.build([(300, "1月5日 他说\n6日的会要开。\n1月7日 乙。\n")], "zh")
    assert [d for _, _, d in p.heads] == [5, 7]


def test_english_headings():
    p = pg.build([(59, "the end of it.\nThursday, January 23\nToday was one of those days.\n")], "en")
    assert [(m, d) for _, m, d in p.heads] == [(1, 23)]


# STYLE 4: terms

def test_terms_from_line_glossary_clock_dates():
    e = ent(1, "Ke Qingshi and Li Bozhao, 5 to 7 p.m.; the note of Oct. 30.", f"[[{YANG}]], I, 468 (Jan. 6, 1960; 肠炎)")
    t = pg.terms_zh(e, po.cites(e["n"])[YANG], "1960-01-06")
    for x in ("柯庆施", "李伯钊", "伯钊", "5时", "7时", "10月30日", "十月三十日"):
        assert t.get(x) == 1, x
    assert t["肠炎"] == 2           # the parenthetical's word, the second tier
    assert "468" not in t           # the cite's own page is no term


def test_distinct_drops_shared_terms_and_yields_a_parenthetical_to_a_line():
    got = pg.distinct({"a": {"上海": 1, "肠炎": 1, "政治局": 2}, "b": {"上海": 1, "游泳": 1, "政治局": 1}})
    assert got == {"a": {"肠炎": 1}, "b": {"游泳": 1, "政治局": 1}}
    assert pg.distinct({"a": {"伯钊": 1}, "b": {"李伯钊": 1}}) == {"a": {}, "b": {}}


# STYLE 5: finding the item

def test_find_all_keeps_numbers_whole():
    assert pg.find_all("11时到12时", "1时", 0, 7) == []
    assert pg.find_all("十七周年二十七", "十七", 0, 7) == [0]


def test_locate_and_order_in_a_diary():
    p = pg.build([(468, DIARY_PAGE)], "zh")
    lo, hi = pg.section(p, 1, 6)
    terms = {"ill": {"肠炎": 1, "泻肚": 1}, "talk": {"胡绳": 1, "政治经济": 1}, "swim": {"游泳": 1, "10时": 1},
             "lost": {"北戴河": 1, "电影": 1}}
    found = pg.locate(p, lo, hi, terms, diary=True)
    assert set(found) == {"ill", "talk", "swim"}
    assert pg.order_of(found, "ill", "talk") is True
    assert pg.order_of(found, "swim", "talk") is False
    assert pg.order_of(found, "ill", "lost") is None


def test_one_term_found_twice_does_not_count():
    p = pg.build([(300, "1月6日 上午开会。下午开会。\n")], "zh")
    assert pg.locate(p, 0, len(p.s), {"x": {"开会": 1, "上午": 1}}, True) == {}


def test_two_entries_in_one_item_of_a_chronology_are_left():
    p = pg.build([(901, CHRON_PAGE)], "zh")
    lo, hi = pg.section(p, 11, 29)
    terms = {"note": {"雍文谦": 1, "10月30日": 1}, "rec": {"马利列": 1, "招待会": 1}, "same": {"照会": 1, "观点": 1}}
    found = pg.locate(p, lo, hi, terms, diary=False)
    assert pg.order_of(found, "note", "rec") is True
    assert pg.order_of(found, "note", "same") is None


# STYLE 6-7: the sweep's links and the hand list

def test_links_from_the_page_and_the_basis():
    es = [ent(1, "Yang Shangkun ill: enteritis 肠炎, diarrhea 泻肚.", f"[[{YANG}]], I, 468 (Jan. 6, 1960)"),
          ent(2, "Hu Sheng 胡绳 and others on the *Political Economy* 《政治经济学》.", f"[[{YANG}]], I, 468 (Jan. 6, 1960)"),
          ent(3, "Yang swims, 9 to 10 p.m.", f"[[{YANG}]], I, 468 (Jan. 6, 1960). The words: 夜9时到10时同伯钊一起去游泳 (I, 468)."),
          ent(4, "Zhou Enlai back in Peking.", f"[[{YANG}]], I, 468 (Jan. 6, 1960; Mao's meeting, its own entry)")]
    links, hand, _ = run(es, {("yang1", 468): DIARY_PAGE})
    assert pairs(links) == {("leadership-2", "leadership"), ("leadership-3", "leadership-2")}
    assert po.basis(links[0]).endswith("its order on the page)")
    assert po.basis(links[0]).startswith("the diary's order alone ([[w.yang-shangkun-riji]], I, 468,")
    left = {h.reason for h in hand}
    assert left == {"one page: an item not found"}


def test_a_time_against_the_text_sends_the_day_to_the_hand_list():
    es = [ent(1, "Yang Shangkun ill: enteritis 肠炎, diarrhea 泻肚.", f"[[{YANG}]], I, 468 (Jan. 6, 1960)",
              time="1960-01-06T14:00Z"),
          ent(2, "Hu Sheng 胡绳 and others on the *Political Economy* 《政治经济学》.", f"[[{YANG}]], I, 468 (Jan. 6, 1960)",
              time="1960-01-06T01:00Z")]
    links, hand, _ = run(es, {("yang1", 468): DIARY_PAGE})
    assert not links
    assert hand[0].reason == "a time bears on it"


def test_no_text_and_one_item_are_named():
    es = [ent(1, "A 肠炎 泻肚.", f"[[{YANG}]], I, 468 (Jan. 6, 1960)"),
          ent(2, "B 胡绳 政治经济学.", f"[[{YANG}]], I, 468 (Jan. 6, 1960)")]
    _, hand, _ = run(es, {})
    assert hand[0].reason == "one page: no text"


def test_the_texts_date_shown_by_its_heading():
    page = ("the day before.\nThursday, January 23\nAt 2 o'clock a meeting with Cliff Carter and Bess Abell on the "
            "schedules. We had dinner at round tables in the State Dining Room with Senator Dodd and Gale McGee.\n")
    es = [ent(1, "Mrs. Johnson with Cliff Carter and Bess Abell on her schedule.", f"[[{LBJ}]], 59", date="1964-01-23"),
          ent(2, "Dinner in the State Dining Room: Dodd and McGee.", f"[[{LBJ}]], 59", date="1964-01-23")]
    for e in es:
        e["when"] = "Jan. 23"
    links, hand, r = run(es, {("lbj", 59): page})
    assert pairs(links) == {("leadership-2", "leadership")}
    assert pg.basis(links[0], r.promoted) == ("the diary's order alone ([[w.johnson-white-house-diary]], 59, its order "
                                              "on the page, under the day's heading)")
    links, hand, r = run(es, {("lbj", 59): page.replace("Thursday, January 23\n", "")})
    assert not links and hand[0].reason == "the text's date not given"


def test_a_heading_of_two_dates_closes_the_day():
    p = pg.build([(300, "9月29日 甲国建交。\n9月29日至10月4日 乙国代表团访华。\n")], "zh")
    lo, hi = pg.section(p, 9, 29)
    assert "甲国" in p.s[lo:hi] and "乙国" not in p.s[lo:hi]


def test_a_date_opening_a_sentence_ends_the_day():
    p = pg.build([(300, "8月5日 下午，接见代表团。晚上，观看京剧。8月6绅上午，出席大会。\n")], "zh")
    lo, hi = pg.section(p, 8, 5)
    assert "出席大会" not in p.s[lo:hi]


def test_pinyin_names():
    assert pg.split_pinyin("Xuefeng") == ["xue", "feng"]
    assert pg.split_pinyin("Malile") is None or len(pg.split_pinyin("Malile")) >= 2
    assert "py:zhou ke" in pg.pinyin_terms("Zhou Enlai with Zhou Ke, Zhao Qing and others.")
    p = pg.build([(300, "9月22日 与周克、赵青等人谈话。\n")], "zh")
    assert pg.find_py(p, "py:zhou ke", 0, len(p.s)) == [p.s.index("周克")]
