"""tools/cjk/italic_names.py: the italic phrases with characters and no name dot, sorted by the tree's evidence into
titles and names (queue item 4; owner-rulings 92, 93), on lines of the test's own and a Tree built by hand."""
import importlib.util
import os

import yaml

from bib import cuts, store

HERE = os.path.dirname(os.path.abspath(__file__))
SPEC = importlib.util.spec_from_file_location(
    "italic_names", os.path.join(os.path.dirname(os.path.dirname(HERE)), "tools", "cjk", "italic_names.py"))
inames = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(inames)


def one(line, eid="cal.1961-07-31.x"):
    ps = inames.phrases(eid, line)
    assert len(ps) == 1, ps
    return ps[0]


def tree(**kw):
    t = inames.Tree()
    for k, v in kw.items():
        cur = getattr(t, k)
        if isinstance(cur, set):
            cur.update(v)
        else:
            cur.update(v)
    return t


def verdict(line, t=None, tags=()):
    return inames.judge(one(line), list(tags), t or inames.Tree())


# ---------------------------------------------------------------- STYLE 1: the phrase

def test_phrase_words_and_run():
    p = one("Chen Yi 陈毅 receives *Aijian* 艾坚, the Soviet chargé.")
    assert (p.words, p.run) == ("Aijian", "艾坚")
    assert p.line[p.start:p.end] == "*Aijian*"


def test_phrase_possessive_and_parenthesis():
    p = one("The *Renmin ribao*'s 人民日报 editorial.")
    assert (p.words, p.poss, p.run) == ("Renmin ribao", "'s", "人民日报")
    p = one("the ship *Yuejin* (跃进号; Mao's name for it).")
    assert p.run == "跃进号"


def test_not_a_phrase():
    assert inames.phrases("x", "*Abudule Aini Yibulaxin* 阿卜杜勒·埃尼·易卜拉欣 arrives.") == []   # the dot: 2b's
    assert inames.phrases("x", 'the piece in *Qianxian*" 《批判彭真》.') == []       # a quoted article's characters
    assert inames.phrases("x", "*Selected Works of Mao Zedong 毛泽东* 毛选.") == []   # characters inside
    assert inames.phrases("x", "*Hongqi* prints it.") == []                           # no characters


# ---------------------------------------------------------------- STYLE 2: kept by form

def test_marks_term_paper():
    assert verdict("He reads *Hongqi* 《红旗》.").kind == "title"
    assert verdict("He plays *weiqi* 围棋 with Chen Yi.").kind == "term"
    v = verdict("The *Yunnan ribao* 云南日报 reports.")
    assert (v.kind, v.why) == ("title", "paper")
    assert verdict("Chairman of the *Denpa Shimbun* 日本电波新闻社.").kind == "title"     # the paper's word
    assert verdict("*Tiyu bao* 体育报.").kind == "title"                                 # the run's 报


def test_periodical_by_its_kind():
    # Dec. 8, 2026: the run's word for a periodical's kind, a newspaper's word in Korean, the work nouns for one
    assert verdict("*Progress* 进步周刊 says.").why == "paper"
    assert verdict("the *Yangzijiang pinglun* 揚子江評論 of the rebels.").why == "paper"
    assert verdict("The *Pyongyang Sinmun* 平壤新闻 says.").why == "paper"
    assert verdict("The Bengali weekly *Yugantar* 划时代 says.").why == "work noun"
    assert verdict("the Japanese left review *Kakumei senshi* 革命战士.").why == "work noun"


def test_name_by_title_or_office_before():
    # Dec. 8, 2026: a person's title just before the phrase; an office set off by a comma just before it
    v = verdict("the director of the Moscow Planetarium, Dr. *Baqijin* 巴齐金, says.")
    assert (v.kind, v.why) == ("name", "met")
    v = verdict("the chargé, and commercial counselor, *Weihaxi* 韦哈西.")
    assert (v.kind, v.why) == ("name", "met")
    assert verdict("with the delegation, *Weihaxi* 韦哈西.").kind == "unsettled"     # not an office


def test_ship():
    assert verdict("on the steamer *Youyi* 友谊号.").kind == "ship"
    assert verdict("boards the *Jiangping* 江平 with the Northeast men.").kind == "ship"
    assert verdict("straight aboard the new steamer *Kunlun* 昆仑.").kind == "ship"
    # an editorial board is no ship
    assert verdict("a new editorial board of the *Xin jianshe* 新建设.").kind == "unsettled"


# ---------------------------------------------------------------- STYLE 3, 4: the evidence

def test_work_noun_before_after_issue():
    assert verdict("the film *Eryue* 二月 is shown.").why == "work noun"
    assert verdict("the *Hongqi* 红旗 editorial.").why == "work noun"
    assert verdict("in *Qunzhong fanying* 群众反映 no. 51.").why == "work noun"
    assert verdict("on *Qunzhong fanying* 群众反映 of July 28.").why == "work noun"
    assert verdict("in *Qingkuang jianbao* 情况简报 no. 173.").why == "paper"        # a bulletin by its 报


def test_wide_title_evidence():
    t = tree(card_script={"红旗": "w.hongqi"})
    assert verdict("Mao on *Hongqi* 红旗.", t).why == "card"
    t = tree(book={"史记"})
    v = verdict("Mao on *Shiji* 史记.", t)
    assert (v.kind, v.why) == ("title", "book")
    t = tree(cited={"xin jianshe": "*Xin jianshe*, no. 3"})
    assert verdict("Mao on *Xin jianshe* 新建设.", t).why == "cited"
    # the same title again in its marks: its first word looked up
    t = tree(book={"蒋介石言论集"})
    assert verdict("Mao on *Chiang Kai-shek's Speeches* 蒋介石言论集 《蒋介石言论集》.", t).kind == "title"


def test_name_by_tag():
    t = tree(person={"aijian": {"name": "Aijian", "chars": "艾坚", "polity": None}})
    v = verdict("Chen Yi 陈毅 receives *Aijian* 艾坚.", t, ["name:aijian"])
    assert (v.kind, v.why, v.form) == ("name", "name tag", "quoted")
    t = tree(person={"li-weibin": {"name": "Li Weibin", "chars": "李维斌", "polity": "prc"}})
    v = verdict("the tank commander *Li Weibin* 李维斌.", t, ["name:li-weibin"])
    assert (v.kind, v.form) == ("name", "plain")


def test_name_by_person_place_roman():
    t = tree(person_chars={"艾坚": {"aijian"}}, person={"aijian": {"name": "Aijian", "chars": "艾坚"}})
    v = verdict("Chen Yi 陈毅 with *Aijian* 艾坚.", t)
    assert (v.kind, v.why, v.form) == ("name", "person", "quoted")
    t = tree(place_chars={"昔阳": "xiyang"})
    v = verdict("Chen Yi 陈毅 at *Xiyang* 昔阳县.", t)
    assert (v.kind, v.why, v.form) == ("name", "place", "plain")
    t = inames.Tree()
    t.add_line('Chen Yi 陈毅 receives "Aijian" 艾坚.')
    v = verdict("Zhou Enlai 周恩来 sees *Aijian* 艾坚 off.", t)
    assert (v.kind, v.why, v.form) == ("name", "roman elsewhere", "quoted")


def test_roman_elsewhere_as_a_work_is_title_evidence():
    t = inames.Tree()
    t.add_line("Mao on the General Office's Qunzhong fanying 群众反映 no. 51 of July 28.")
    assert ("群众反映", "qunzhong fanying") in t.roman_title and not t.roman
    v = verdict("Mao on *Qunzhong fanying* 群众反映.", t)
    assert (v.kind, v.why) == ("title", "roman")


def test_quoted_label_needs_a_reading_form():
    t = inames.Tree()
    t.add_line('the masthead "Zhongguo funü" 中国妇女 for its magazine.')
    assert not t.roman                       # a quoted title, not a quoted reading of a name


def test_both_or_none_unsettled():
    t = inames.Tree()
    t.add_line("communes Xinhe 新河 and Hongqi 紅旗.")
    t.cited["hongqi"] = "*Hongqi*, 1960"
    v = verdict("Mao on *Hongqi* 紅旗.", t)
    assert (v.kind, v.why) == ("unsettled", "both")
    assert "title: cited" in v.evidence() and "name: roman elsewhere 'Hongqi 紅旗'" in v.evidence()
    v = verdict("Mao reads *Huainanzi* 淮南子.")
    assert (v.kind, v.why, v.evidence()) == ("unsettled", "none", "none")


def test_local_work_noun_outweighs_a_wide_name():
    t = tree(person_chars={"雷锋": {"lei-feng"}}, person={"lei-feng": {"name": "Lei Feng", "polity": "prc"}})
    assert verdict("the film *Lei Feng* 雷锋 is shown.", t).kind == "title"


def test_name_tag_with_a_card_title_is_unsettled():
    t = tree(card_title={"lei feng": "w.lei-feng"},
             person={"lei-feng": {"name": "Lei Feng", "chars": "雷锋", "polity": "prc"}})
    assert verdict("Mao on *Lei Feng* 雷锋.", t, ["name:lei-feng"]).kind == "unsettled"


# ---------------------------------------------------------------- STYLE 5: the same words

def test_same_words():
    t = inames.Tree()
    rows = []
    for i, line in enumerate(["straight aboard the new steamer *Kunlun* 昆仑.", "The *Kunlun* 昆仑 leaves Jiujiang.",
                              "Mao reads *Huainanzi* 淮南子."]):
        e = {"id": f"cal.1961-09-1{i}.x", "c": line}
        p = inames.phrases(e["id"], line)[0]
        rows.append((e, p, inames.judge(p, [], t)))
    out = inames.same_words(rows)
    assert [v.kind for _, _, v in out] == ["ship", "ship", "unsettled"]
    assert out[1][2].why == "same words" and "cal.1961-09-10.x" in out[1][2].title[0]


def test_same_words_not_where_they_disagree():
    t = tree(person={"kunlun": {"name": "Kunlun", "chars": "昆仑"}})
    rows = []
    for i, (line, tags) in enumerate([("aboard the steamer *Kunlun* 昆仑.", []),
                                      ("Chen Yi 陈毅 receives *Kunlun* 昆仑.", ["name:kunlun"]),
                                      ("*Kunlun* 昆仑 leaves.", [])]):
        e = {"id": f"cal.1961-09-1{i}.x", "c": line}
        p = inames.phrases(e["id"], line)[0]
        rows.append((e, p, inames.judge(p, tags, t)))
    assert [v.kind for _, _, v in inames.same_words(rows)] == ["ship", "name", "unsettled"]


# ---------------------------------------------------------------- STYLE 6, 7: the change and the op

def test_changes_quoted_and_bare_mention():
    line = "Mao on the Polish professor *Mingzi* 明兹 and *Hongqi* 红旗. *Mingzi*, six weeks in China."
    p = inames.phrases("x", line)[0]
    new, _ = inames.apply(line, [], inames.changes(line, [(p, "quoted")]))
    assert new == 'Mao on the Polish professor "Mingzi" 明兹 and *Hongqi* 红旗. Mingzi, six weeks in China.'


def test_changes_plain():
    line = "the tank commander *Li Weibin* 李维斌 is killed."
    p = inames.phrases("x", line)[0]
    assert inames.apply(line, [], inames.changes(line, [(p, "plain")]))[0] == \
        "the tank commander Li Weibin 李维斌 is killed."


def test_cut_marks_stay_after_their_words():
    stored = "Peking 北京.{1} The commander *Li Weibin* 李维斌 is killed.{2} Mao is told.{3}"
    plain, marks = cuts.strip(stored)
    p = inames.phrases("x", plain)[0]
    line, moved = inames.apply(plain, marks, inames.changes(plain, [(p, "plain")]))
    assert cuts.insert(line, moved) == "Peking 北京.{1} The commander Li Weibin 李维斌 is killed.{2} Mao is told.{3}"
    line, moved = inames.apply(plain, marks, inames.changes(plain, [(p, "quoted")]))
    assert cuts.insert(line, moved) == 'Peking 北京.{1} The commander "Li Weibin" 李维斌 is killed.{2} Mao is told.{3}'


def test_edits_op():
    e = store.normalize_entry({"id": "cal.1961-07-31.china-leadership-7", "when": "July 31", "date": "1961-07-31",
                               "thread": "china-leadership", "c": "Chen Yi 陈毅 receives *Aijian* 艾坚.{1}"})
    base = store.rev(e)
    p = inames.phrases(e["id"], e["c"])[0]
    v = inames.Verdict("name", "name tag", [], [("name tag", "name tag name:aijian", "aijian")], "quoted")
    ops = inames.edits([(e, p, v)])
    assert ops == [{"edit": {"id": e["id"], "base": base, "kind": "reword",
                             "set": {"c": 'Chen Yi 陈毅 receives "Aijian" 艾坚.{1}'}}}]
    d = yaml.safe_load(inames.render_patch(ops))
    assert d["patch"] == "2026-12-08-cjk-names-script" and d["ops"] == ops


def test_empty_patch_and_hand_list():
    assert yaml.safe_load(inames.render_patch([]))["ops"] == []
    e = {"id": "cal.1960-01-01.x", "c": "Mao reads *Huainanzi* 淮南子."}
    p = inames.phrases(e["id"], e["c"])[0]
    rows = [(e, p, inames.judge(p, [], inames.Tree()))]
    assert inames.render_hand(rows) == "id\tphrase\tcharacters\tevidence\ncal.1960-01-01.x\t*Huainanzi*\t淮南子\tnone\n"


def test_misfires_of_the_calibration():
    # the 182 names of Nov. 28 put back in italics: these two came out titles before the rules were mended
    assert verdict("a Japanese journal's article by *Shanxia Longsan* 山下龙三 on the communes.").kind == "unsettled"
    assert verdict("Chen Yi 陈毅 with *Zhanbao* 占保.").kind == "unsettled"
    assert verdict("Chen Yi 陈毅 receives *Zhanbao* 占保, the governor.").kind == "name"


def test_role_and_meeting_in_the_line():
    v = verdict("Chen Yi 陈毅 at the banquet of *Huhong* 胡洪, the province's governor.")
    assert (v.kind, v.why, v.form) == ("name", "role", "quoted")
    v = verdict("Chen Yi 陈毅 receives *Deliben* 德里本 and his wife.")
    assert (v.kind, v.why) == ("name", "met")
    # a work noun set off after the run: a title; a role after "of" is not the phrase's
    assert verdict("He sees *Eryue* 二月, the film of the year.").kind == "title"
    assert verdict("on *Wenshu chuli* 文书处理, the confidential office's internal bulletin.").kind == "title"
    assert verdict("Mao reads *Xin jianshe* 新建设, the organ of the ambassador.").kind == "unsettled"
    # a met name with a title's evidence in the tree: both ways, the hand list
    assert verdict("Chen Yi 陈毅 receives *Shiji* 史记.", tree(book={"史记"})).kind == "unsettled"


def test_role_with_an_accent():
    assert verdict("Zhou Enlai 周恩来 and *Aijian* 艾坚, the Soviet chargé.").why == "role"


def test_office_before_and_led_by():
    assert verdict("its leader and its deputy leader *Kudexi* 库德西 and its chief members.").why == "met"
    assert verdict("the art troupe led by *Suma'eryue* 苏玛尔约.").why == "met"
    assert verdict("the troupe and its member *Wu Lun Ang* 吴伦昂.").kind == "name"
    assert verdict("an article by *Shanxia Longsan* 山下龙三 on the communes.").kind == "unsettled"   # "by" alone
