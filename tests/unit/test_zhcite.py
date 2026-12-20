"""tools/bib/zhcite.py and tools/works/zh_cites.py: the Chinese periodicals' items in the long form of C23 [748a], the
short form after the first on a page, and the check (queue item "Chinese-language citations")."""
import importlib.util
import os
import sys

import pytest

from bib import zhcite

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))

LONG = ('"Wujiang zuida de xiantan datong" 乌江最大的险滩打通 ("The biggest rapids of the Wu River are cleared"), '
        '[[w.renmin-ribao]], [Jan. 8, 1960, 1](https://cn.govopendata.com/renminribao/1960/01/08/1/)')


def converter():
    pytest.importorskip("pypinyin")
    pytest.importorskip("jieba")
    sys.path.insert(0, os.path.join(ROOT, "tools", "works"))
    spec = importlib.util.spec_from_file_location("zh_cites", os.path.join(ROOT, "tools", "works", "zh_cites.py"))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


# --- the short form (zhcite STYLE 2) -------------------------------------------------------------------------------

def test_keys_read_the_long_form():
    assert zhcite.keys(LONG) == [("item", "w.renmin-ribao", "Jan. 8, 1960", "Wujiang zuida de xiantan datong")]


def test_first_stays_long_and_a_repeat_is_short():
    text = LONG + ". Also " + LONG + "."
    out = zhcite.short(text, set())
    assert out.count("乌江最大的险滩打通") == 1
    assert '"Wujiang zuida de xiantan datong," [[w.renmin-ribao]], [Jan. 8, 1960, 1]' in out


def test_seen_on_the_page_is_short_and_the_author_loses_characters_and_translation():
    text = ('Guanchajia 观察家 [Observer], "Ruci \'heping yitu\'" 如此“和平意图” ("Such \'Peaceful Intentions\'"), '
            '[[w.renmin-ribao]], [Jan. 7, 1960, 1](u).')
    key = zhcite.keys(text)[0]
    out = zhcite.short(text, {key})
    assert out == 'Guanchajia, "Ruci \'heping yitu\'," [[w.renmin-ribao]], [Jan. 7, 1960, 1](u).'


def test_another_item_of_the_same_paper_stays_long():
    other = LONG.replace("Jan. 8", "Jan. 9")
    out = zhcite.short(LONG + "; " + other, set())
    assert out.count("乌江最大的险滩打通") == 2


# --- the check (zhcite STYLE 4) ------------------------------------------------------------------------------------

def test_the_long_form_passes():
    assert zhcite.text_problems(LONG) == []


@pytest.mark.parametrize("old", [
    '"Joint Contests" 《联合技术表演赛》, [*Renmin ribao* 人民日报, Jan. 10, 1960](u), at 1.',
    'To check: *Renmin ribao*, Oct. 19, 1969, the communique.',
    '"Pinyin" 〈字〉 ("English"), [[w.renmin-ribao]], [Oct. 8, 1963, 1](u).',
    'Xinhua, [[w.renmin-ribao]], [Jan. 8, 1960, 1](u).',
])
def test_old_forms_are_errors(old):
    assert any(level == "error" for level, _ in zhcite.text_problems(old))


def test_marks_inside_a_headline_are_kept():
    t = '"Pinyin" 座谈史诗《东方红》 ("English"), [[w.renmin-ribao]], Nov. 6, 1964.'
    assert zhcite.text_problems(t) == []


def test_an_item_without_english_is_a_warning():
    t = '"Wujiang zuida de xiantan datong" 乌江最大的险滩打通, [[w.renmin-ribao]], [Jan. 8, 1960, 1](u).'
    assert [lv for lv, _ in zhcite.text_problems(t)] == ["warn"]


def test_the_paper_named_in_prose_is_no_citation():
    assert zhcite.text_problems("to *Renmin ribao* 人民日报, Xinhua 新华社 and the Broadcasting Bureau") == []


# --- the converter (zh_cites STYLE 1-4) ----------------------------------------------------------------------------

def test_pinyin_by_script():
    z = converter()
    assert z.pinyin("乌江最大的险滩打通") == "Wujiang zuida de xiantan datong"
    assert z.pinyin("光华四射的毛泽东思想") == "Guanghua sishe de Mao Zedong sixiang"
    assert z.pinyin("台湾公用事业普遍涨价３０％").endswith("30%")


@pytest.mark.parametrize("old", [
    '"The biggest rapids of the Wu River are cleared" 《乌江最大的险滩打通》, '
    '[*Renmin ribao* 人民日报, Jan. 8, 1960](https://cn.govopendata.com/renminribao/1960/01/08/1/), at 1.',
    'Xinhua, "乌江最大的险滩打通" ("The biggest rapids of the Wu River are cleared"), '
    '[*Renmin ribao* 人民日报, Jan. 8, 1960](https://cn.govopendata.com/renminribao/1960/01/08/1/), at 1.',
    '"Wujiang zuida de xiantan datong" 〈乌江最大的险滩打通〉 ("The biggest rapids of the Wu River are cleared"), '
    '[[w.renmin-ribao]], [Jan. 8, 1960, 1](https://cn.govopendata.com/renminribao/1960/01/08/1/).',
])
def test_old_forms_become_the_long_form(old):
    z = converter()
    new, log, wants = z.transform(old)
    assert new == LONG + "."
    assert wants == []
    assert z.transform(new)[0] == new                     # rerunnable


def test_no_english_is_listed_not_made_up():
    z = converter()
    new, log, wants = z.transform('"台北美国人士鼓吹蒋介石“出国访问”," [*Cankao xiaoxi* 参考消息, Jan. 12, 1960](u), at 4.')
    assert new.startswith('"Taibei Meiguo renshi guchui Jiang Jieshi \'chuguo fangwen\'" 台北美国人士鼓吹蒋介石“出国访问”, '
                          '[[w.cankao-xiaoxi]], [Jan. 12, 1960, 4](u)')
    assert [w for w, _ in wants] == ["the English of the title"]


def test_a_byline():
    z = converter()
    new, _, wants = z.transform('*Renmin ribao* observer 观察家, "Such "Peaceful Intentions"" 《如此“和平意图”》, '
                                '[*Renmin ribao* 人民日报, Jan. 7, 1960](u), at 1.')
    assert new == ('Guanchajia 观察家 [Observer], "Ruci \'heping yitu\'" 如此“和平意图” ("Such \'Peaceful Intentions\'"), '
                   '[[w.renmin-ribao]], [Jan. 7, 1960, 1](u).')
    assert wants == []


def test_a_person_in_characters_alone():
    z = converter()
    new, _, _ = z.transform('吴一匡, "介绍定向爆破取土," [*Renmin ribao* 人民日报, Jan. 12, 1960](u), at 3.')
    assert new.startswith("Wu Yikuang 吴一匡, ")


def test_the_paper_alone():
    z = converter()
    new, _, wants = z.transform("(printed from *Renmin ribao*, Sept. 7, 1969; the note)")
    assert new == "(printed from [[w.renmin-ribao]], Sept. 7, 1969; the note)"


def test_another_title_glossed_in_book_marks():
    z = converter()
    new, wants, n = z.titles('(the "Directive on socialist education in the villages" 《关于在农村进行社会主义教育的指示》, printed)')
    assert new == ('(the "Guanyu zai nongcun jinxing shehui zhuyi jiaoyu de zhishi" 关于在农村进行社会主义教育的指示 '
                   '("Directive on socialist education in the villages"), printed)')
    assert (wants, n) == ([], 1)


def test_a_third_level_of_brackets_is_left_for_a_hand():
    z = converter()
    v = '(the "Regulations (Revised Draft)" 《工作条例（修正草案）》, XIV, 385)'
    new, wants, n = z.titles(v)
    assert (new, n) == (v, 0) and len(wants) == 1


def test_a_corporate_authors_translation_is_not_in_the_short_form():
    from bib import works

    class Cat:
        alias = {}
        card = {"id": "w.x", "author": ["Viện Lịch sử Quân sự Việt Nam [Military History Institute of Vietnam]"],
                "title": "Lịch sử", "year": "1995"}

        def get(self, cid):
            return self.card

        def fields(self, cid):
            return self.card
    assert works.short_form("w.x", Cat()) == "Viện Lịch sử Quân sự Việt Nam, *Lịch sử*"
    assert works.heading(Cat.card["author"][0])[0] == "Viện Lịch sử Quân sự Việt Nam"


def test_corporate_authors_are_found():
    assert zhcite.CORP.search("Zhonggong Zhongyang Wenxian Yanjiushi 中共中央文献研究室")
    assert zhcite.CORP.search("Viện Sử Học")
    assert not zhcite.CORP.search("Michael R. Beschloss")
