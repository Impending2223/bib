"""tools/dates/year_lists.py: the entries dated by a bare year, a list to a book."""
from tools.dates import year_lists as y


def e(i, n, when="1960", date="1960", c="A thing.", **k):
    return {"id": i, "when": when, "date": date, "c": c, "n": n, **k}


def test_only_a_bare_year():
    assert y.bare(e("a", "")) == "1960"
    assert y.bare(e("a", "", when="1960, by spring")) is None
    assert y.bare(e("a", "", when="1960–61")) is None
    assert y.bare(e("a", "", date="1960-03", when="Mar.")) is None
    assert y.bare(e("a", "", at="before 1960-03")) is None


def test_the_first_work_before_made_public():
    assert y.book("[[w.one]], 5; [[w.two]], 6.") == "one"
    assert y.book("The paper. Made public: [[w.one]], 5.") == "-"


def test_frus_goes_by_its_documents():
    n = "[FRUS 1961–63, XIV, doc. 18](https://x) (recalled). See [FRUS 1961–63, XIV, doc. 20](https://y)."
    assert y.book(n) == "FRUS"
    assert y.pages(n, "FRUS") == "1961–63, XIV, doc. 18; 1961–63, XIV, doc. 20"


def test_pages():
    assert y.pages("[[w.one]], 5–7, 9; x (cited by [[w.one]], 120).", "one") == "5–7, 9, 120"
    assert y.pages("[[w.one]], plates.", "one") == ""


def test_hints_are_the_line_s_and_the_note_s():
    assert y.hints(e("a", "*Times*, Nov. 18, 1962.", c="By July 7 he knew; in the spring he left.")) == "By July 7; spring; Nov. 18, 1962"


def test_order_and_parts_keep_a_page_whole():
    L = y.lists([e("c", "[[w.one]], 9."), e("a", "[[w.one]], 3."), e("b", "[[w.one]], 3."), e("d", "[[w.one]], 12.")])["one"]
    assert [r[0] for r in L] == ["a", "b", "c", "d"]
    assert [[r[0] for r in p] for p in y.parts(L, 2)] == [["a", "b"], ["c", "d"]]
    assert [[r[0] for r in p] for p in y.parts(L, 4)] == [["a", "b"], ["c"], ["d"]]
