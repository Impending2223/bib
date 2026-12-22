"""The long form's link takes in the whole title, and "Made public:" says a year once (works.py STYLE 12 and 13)."""
import os
import sys

import pytest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "tools"))
from bib import works as W  # noqa: E402


@pytest.mark.parametrize("full,rest", [
    ("Michael R. Beschloss, *The Crisis Years* (1991)", " (1991)"),
    ("Yu Guangyuan 于光远, *Wo yi Deng Xiaoping* 我忆邓小平 [My recollections of Deng Xiaoping] (2018)", " (2018)"),
    ("*Zhongguo dashiji (1919.5–1990.12)* 中國大事記(1919.5–1990.12) [A chronology] (Hu Sheng ed., 1991)", " (Hu Sheng ed., 1991)"),
    ("*Zhongguo Zhejiang dashiji* 中國浙江大事記 (1996)", " (1996)"),
    ("V. Kirpichenko, *Razvedka: litsa* Разведка: лица [Intelligence: faces] (1998)", " (1998)"),
    ("Viện Sử Học [Institute of History], *Lịch sử* [History] (1985)", " (1985)"),
    ("Chen Hong, *Youlai* [The origin of [Mao's cult]] (1998)", " (1998)"),
    ("Chen Jian, *A Crucial Step*, 8 Cold War Hist. 1 (1996)", ", 8 Cold War Hist. 1 (1996)"),
    ("Zhang, *Coexistence*, [7 Cold War Hist. 515](https://doi.org/1) (2007)", ", [7 Cold War Hist. 515](https://doi.org/1) (2007)"),
    ("*The Bulletin* [text](https://x.org/a)", " [text](https://x.org/a)")])
def test_linked_head(full, rest):
    assert W.linked_head(full) + rest == full


def test_no_italic_title_no_link():
    assert W.linked_head("Eliades, United States Decision-making in Laos (dissertation, Harvard University)") is None


@pytest.mark.parametrize("before,par,year,want", [
    ("Made public: ", "(1991; marking not seen)", "1991", "(marking not seen)"),
    ("[[w.a]], 3. Made public: 1989; ", "(1991)", "1991", ""),
    ("Made public: ", "(1986; marking not seen; cited by [[w.b]], III, 16)", "1986", "(marking not seen; cited by [[w.b]], III, 16)"),
    ("Made public: ", "(1992; marking not seen)", "1991", "(1992; marking not seen)"),
    ("Made public: ", "(marking not seen)", "1991", "(marking not seen)"),
    ("Made public: 1989. To check: ", "(1991; marking not seen)", "1991", "(1991; marking not seen)"),
    ("", "(1991; marking not seen)", "1991", "(1991; marking not seen)")])
def test_once(before, par, year, want):
    assert W.once(before, par, {"year": year}) == want


def test_a_dissertation_with_no_year():
    f = W.thesis("Eliades, United States Decision-making in Laos, 1942–1962 (dissertation, Harvard University)")
    assert f["title"] == "United States Decision-making in Laos, 1942–1962" and "year" not in f
    assert W.thesis("A. Bee, Title (1997) (Ph.D. dissertation, Univ. of X)")["year"] == "1997"
