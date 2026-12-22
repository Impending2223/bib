"""tools/works/zh_pinyin.py: the machine pinyin of Chinese titles; names known, never guessed (its STYLE)."""
import os
import sys

import pytest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(HERE)), "tools", "works"))
pytest.importorskip("pypinyin")
pytest.importorskip("jieba")
import zh_pinyin as zp  # noqa: E402


@pytest.mark.parametrize("zh, py", [
    ("克虏伯和尼赫鲁会谈", "Kelubo he Nihelu huitan"),                                  # a foreign name, one word (1b)
    ("美国务院声明", "Mei Guowuyuan shengming"),                                      # a body known (1a)
    ("印驻苏大使回到新德里", "Yin zhu Su dashi huidao Xindeli"),                         # nations by one character (2, 3)
    ("说中印边界问题可能会慢慢得到解决", "Shuo Zhong-Yin bianjie wenti keneng hui manman dedao jiejue"),
    ("美苏共同声明", "Mei-Su gongtong shengming"),
    ("戴高乐4月将访美加", "Daigaole 4 yue jiang fang Mei-Jia"),
    ("毛泽东同志论农业", "Mao Zedong tongzhi lun nongye"),                              # surname apart (1c)
])
def test_names(zh, py):
    assert zp.pinyin(zh) == py


@pytest.mark.parametrize("zh, py", [
    ("评《海瑞罢官》", "Ping 'Hai Rui baguan'"),                                       # a title in the title (4)
    ("英「新闻纪事报」说", "Ying 'Xinwen jishibao' shuo"),                               # a newspaper in quotation marks
    ("从海瑞谈到\"清官\"戏", "Cong Hai Rui tandao 'qingguan' xi"),                       # half-width marks
    ("关于一九六一年对外贸易的报告", "Guanyu yijiuliuyi nian duiwai maoyi de baogao"),       # a year, one word
    ("水调歌头·重上井冈山", "Shuidiaogetou: chongshang Jinggangshan"),                   # a tune's name
    ("6月2日以来", "6 yue 2 ri yilai"),
])
def test_marks_and_figures(zh, py):
    assert zp.pinyin(zh) == py


def test_the_hand_list_is_whole():
    rows = [ln.rstrip("\n").split("\t") for ln in open(zp.WORDS, encoding="utf-8") if not ln.startswith("#")][1:]
    assert all(len(r) == 3 and r[1] in ("name", "common") and bool(r[2]) == (r[1] == "name") for r in rows)
    assert len({r[0] for r in rows}) == len(rows)
    assert all(zp.simplified(r[0]) == r[0] for r in rows)


@pytest.mark.parametrize("zh, title, py", [
    ("马帮", "term", "mabang"), ("死角粮", "term", "sijiaoliang"), ("过头粮", "term", "guotouliang"),
    ("省委", "term", "shengwei"), ("农业六十条", True, "Nongye liushitiao"), ("红卫兵战斗组", "term", "hongweibing zhandouzu"),
    ("中共中央关于农村人民公社当前政策问题的紧急指示信", True,
     "Zhonggong zhongyang guanyu nongcun renmin gongshe dangqian zhengce wenti de jinji zhishixin"),
    ("下午8时半去北京医院", False, "xiawu 8 shi ban qu Beijing yiyuan"), ("去游泳", False, "qu youyong"),
    ("第五次全国检察工作会议", "term", "diwu ci quanguo jiancha gongzuo huiyi"),
    ("由少奇同志主持", False, "you Shaoqi tongzhi zhuchi")])
def test_a_term_has_no_capital_but_a_names(zh, title, py):
    """The coordinator, Dec. 22, 2026: a term lower case and joined, a title in sentence case (L7)."""
    assert zp.pinyin(zh, title) == py
