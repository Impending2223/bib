import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "tools", "works"))

import second_hand_fill as F  # noqa: E402

TAGS = ["source:second-hand", "lacks:given-name", "lacks:year"]


def test_verbatim_book_becomes_structured():
    c = {"id": "w.a", "c": "Watters, *Down to Now*", "tags": list(TAGS)}
    out = F.filled(c, {"who": ["Pat Watters"], "year": 1971})
    assert out == {"id": "w.a", "author": ["Pat Watters"], "title": "Down to Now", "year": "1971",
                   "tags": ["source:second-hand"]}
    assert F.filled(out, {"who": ["Pat Watters"], "year": 1971}) == out


def test_editors_in_paren_take_the_year():
    c = {"id": "w.b", "title": "Black Protest", "paren": "Joanne Grant ed.", "tags": ["lacks:year"]}
    out = F.filled(c, {"year": 1968})
    assert out["editor"] == ["Joanne Grant"] and out["year"] == "1968" and "paren" not in out


def test_verbatim_article_keeps_its_form():
    c = {"id": "w.c", "kind": "article", "c": 'Mahout 王, *A View* , 1 J. 2 (1966)', "tags": ["lacks:given-name"]}
    out = F.filled(c, {"who": ["Al Mahout"]})
    assert out["c"] == 'Al Mahout, *A View* , 1 J. 2 (1966)' and out["tags"] == []


def test_nothing_given_nothing_guessed():
    c = {"id": "w.d", "c": "Abram, *The Day Is Short*", "tags": list(TAGS)}
    assert F.filled(c, {}) == c
