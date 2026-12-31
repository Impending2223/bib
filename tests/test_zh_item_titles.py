"""tools/works/zh_item_titles.py: a title before a cite that names a page alone; a repeat goes; its parts are kept."""
import os
import sys

import pytest

pytest.importorskip("pypinyin")
pytest.importorskip("jieba")
sys.path[:0] = [os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "tools", "works")]
import zh_item_titles as T                                                              # noqa: E402

URL = "https://cn.govopendata.com/renminribao/1964/05/11/1/"
CITE = f"[[w.renmin-ribao]], [May 11, 1964, 1]({URL})"
P = "1964-05-11-1"
TI = {(P, "3"): [P, "3", "", "", "周总理宴请布隆迪贵宾", "Zhou zongli yanqing Bulongdi guibin", "Premier Zhou fetes the Burundi guests"],
      (P, "1"): [P, "1", "Yi Xin", "亦辛", "政治上的远见", "Zhengzhi shang de yuanjian", "Political foresight"]}
A = '"Zhou zongli yanqing Bulongdi guibin" 周总理宴请布隆迪贵宾 ("Premier Zhou fetes the Burundi guests"), ' + CITE
B = 'Yi Xin 亦辛, "Zhengzhi shang de yuanjian" 政治上的远见 ("Political foresight"), ' + CITE


def test_fill_once_and_again():
    v = f"{CITE} (the lunch). The words: 今天中午 (May 11, 1964, 1). {CITE}. Names: Zhou Enlai."
    new = T.fill(v, "cal.x", {(P, "cal.x"): [["3"], ["3"]]}, TI, [])
    new = T.once(new)
    assert new == f"{A} (the lunch). The words: 今天中午 (May 11, 1964, 1). Names: Zhou Enlai."
    assert T.fill(new, "cal.x", {(P, "cal.x"): [["3"], ["3"]]}, TI, []) == new


def test_two_items_and_none():
    assert T.fill(CITE + ".", "e", {(P, "e"): [["3", "1"]]}, TI, []) == f"{A}; {B}."
    assert T.fill(CITE + ".", "e", {(P, "e"): [[]]}, TI, []) == CITE + "."


def test_rows_joined():
    card = "w.renmin-ribao [May 11, 1964, 1]: 2"
    assert T.joined([f"{URL}: ?", card], CITE) == [f"{URL}: 2"]
    assert T.joined([f"{URL}: 1", card], CITE) == [f"{URL}: 1, 2"]
    assert T.joined([card], CITE) == [f"{URL}: 2"]
    assert T.joined([f"{URL}: A", card], CITE) is None
