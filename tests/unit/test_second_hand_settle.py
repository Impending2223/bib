import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools"))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools", "works"))

import second_hand_settle as S  # noqa: E402
from bib import works as W  # noqa: E402


def row(title, cite, why="faulty: x", card=""):
    return [why, "book", "1", "English", "", title, "", "", card, cite]


def catalogue(tmp_path):
    (tmp_path / "works").mkdir()
    (tmp_path / "works" / "a.yaml").write_text("cards:\n  - id: w.a-b\n    title: B\n    year: '1970'\n", encoding="utf-8")
    return W.Catalogue(str(tmp_path))


def test_a_year_in_a_title_is_not_the_year():
    assert "lacks:year" in S.card_of({"c": "A B, *The War of 1965*"})["tags"]
    assert "lacks:year" not in S.card_of({"c": "A B, *Title*, Look, June 2, 1966"})["tags"]


def test_marks_cards_and_keeps_the_reason(tmp_path):
    cat = catalogue(tmp_path)
    rows = [row("B", "A, B", "seems to have a card", "w.a-b?"), row("C", "Jan Doe, C (1971)"), row("D", "D")]
    decisions = [{"title": "B", "cite": "A, B", "card": "w.a-b"},
                 {"title": "C", "cite": "Jan Doe, C (1971)", "new": {"author": ["Jan Doe"], "title": "C", "year": "1971"}},
                 {"title": "D", "cite": "D", "missing": "the year"},
                 {"title": "E", "cite": "E", "missing": "all"}]
    made, unmatched = S.settle(cat, rows, decisions)
    assert made == ["w.doe-c"] and unmatched == ["E"]
    assert (rows[0][0], rows[0][8]) == ("has a card", "w.a-b")
    assert (rows[1][0], rows[1][8]) == ("carded", "w.doe-c")
    assert rows[2][0] == "faulty: x; missing: the year"
    assert S.settle(cat, rows, decisions)[0] == []
    assert rows[2][0] == "faulty: x; missing: the year"
