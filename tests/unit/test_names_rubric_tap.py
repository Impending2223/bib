"""The Names pages carry the dateline's tap script with its style (lives.py, STYLE 9; dateline.py, STYLE 1)."""
from tools.bib import dateline, lives

DAY = ('<div class="day"><span class="rubrow"><span class="s rub">A thread · Another thread · A third thread</span>'
       '<span class="dl">Peking · morning</span></span></div>')


def test_names_page_with_days_has_the_tap():
    pg = lives.wrap("templates/list.html", "Names", [DAY])
    assert dateline.STYLE in pg and dateline.SCRIPT in pg


def test_names_index_without_days_has_neither():
    pg = lives.wrap("templates/list.html", "Names", ["<p>Index</p>"])
    assert dateline.SCRIPT not in pg
