"""dayorder.py STYLE 8 (C7; the owner, Dec. 15, 2026): wherever `follows:` links two calendar entries, on one day or
across days, the build prints "See" in each one's note, with the other's `see_as:` words in parentheses where it has
them; an entry the note already links is not given again. On the fixture (August 1961), in memory."""
import pytest

from bib import build, dayorder, store

A, B = "cal.1961-08-04.china-leadership-4", "cal.1961-08-04.china-leadership-5"   # the fixture's: B follows A


@pytest.fixture
def cal():
    dayorder._SEE.clear()
    series = store.Series()
    yield series, series.lists["cal"]
    dayorder._SEE.clear()


def entry(series, eid):
    return series.get(eid)[2]


def test_links_both_ways(cal):
    series, lst = cal
    links = dayorder.see_links(lst)
    assert A in links[B] and B in links[A]


def test_sentence_both_ways(cal):
    series, lst = cal
    a, b = entry(series, A), entry(series, B)
    assert dayorder.see_sentence(lst, a) == f"See [[{B}]]."
    assert dayorder.see_sentence(lst, b) == f"See [[{A}]]."


def test_see_as_words(cal):
    series, lst = cal
    a, b = entry(series, A), entry(series, B)
    b["see_as"] = "delivered"
    a["see_as"] = "dated"
    assert dayorder.see_sentence(lst, a) == f"See [[{B}]] (delivered)."
    assert dayorder.see_sentence(lst, b) == f"See [[{A}]] (dated)."


def test_already_linked_not_again(cal):
    series, lst = cal
    a = entry(series, A)
    assert dayorder.see_sentence(lst, a, f"A note. See [[{B}]].") == ""
    assert dayorder.see_sentence(lst, a, f"The order: after [[{B}|Aug. 4]], the diary.") == ""


def test_place_in_the_note(cal):
    series, lst = cal
    a = entry(series, A)
    note = "[[w.x]], 5. To check: [[w.y]]. See [[cal.1961-08-03.soviet-union]]. Names: Zhou Enlai. Check: the day."
    assert dayorder.with_see(lst, a, note) == (
        "[[w.x]], 5. To check: [[w.y]]. See [[cal.1961-08-03.soviet-union]]. "
        f"See [[{B}]]. Names: Zhou Enlai. Check: the day.")
    assert dayorder.with_see(lst, a, "") == f"See [[{B}]]."


def test_across_days_and_order(cal):
    series, lst = cal
    a, b = entry(series, A), entry(series, B)
    a["follows"] = ["cal.1961-08-03.soviet-union"]           # an earlier day's entry: A follows it
    dayorder._SEE.clear()
    assert dayorder.see_links(lst)[A] == ["cal.1961-08-03.soviet-union", B]   # by date, the leader first
    assert dayorder.see_sentence(lst, entry(series, "cal.1961-08-03.soviet-union")) == f"See [[{A}]]."


def test_an_entry_without_links(cal):
    series, lst = cal
    e = entry(series, "cal.1961-08-03.soviet-union")
    assert dayorder.with_see(lst, e, "A note.") == "A note."


def test_see_as_ok():
    assert dayorder.see_as_ok("delivered")
    assert dayorder.see_as_ok("the letter signed")
    for bad in ("", " delivered", "delivered.", "(delivered)", "[[cal.x]]", "one two three four five six seven", 3):
        assert not dayorder.see_as_ok(bad)


def test_span_and_later():
    assert dayorder.span("1963-02") == (dayorder.datetime.date(1963, 2, 1), dayorder.datetime.date(1963, 2, 28))
    assert dayorder.span("1963") == (dayorder.datetime.date(1963, 1, 1), dayorder.datetime.date(1963, 12, 31))
    assert dayorder.span("undated") is None
    assert dayorder._later("1963-03-04", "1963-02-21")
    assert not dayorder._later("1963-02-21", "1963-03-04")
    assert not dayorder._later("1963-02", "1963-02-21") and not dayorder._later("1963-02-21", "1963-02")
    assert dayorder._later("1963-03", "1963-02-28")


def test_the_page_shows_it(cal):
    series, lst = cal
    b = entry(series, B)
    b["see_as"] = "at Beidaihe"
    _, sec, a = series.get(A)
    li = build.entry_html(series, lst, sec, a, build.list_text_html(series, "cal"), rubric="")
    assert f'href="#{B}">Aug. 4</a> (at Beidaihe)' in li
    _, sec, b = series.get(B)
    li = build.entry_html(series, lst, sec, b, build.list_text_html(series, "cal"), rubric="")
    assert f'href="#{A}">Aug. 4</a>' in li


def test_many_followers_are_folded(cal):
    series, lst = cal
    a = entry(series, A)
    a["follows"] = ["cal.1961-08-03.soviet-union"]
    others = [e for _, e in lst.entries() if e["id"] not in (A, B) and str(e.get("date")) > "1961-08-04"
              and len(str(e.get("date"))) == 10 and not e.get("follows")][:dayorder.MANY]
    for e in others[:-1]:
        e["follows"] = [A]
    dayorder._SEE.clear()
    assert "entries that follow" not in dayorder.see_sentence(lst, a)      # MANY of them, with B: all shown
    others[-1]["follows"] = [A]
    dayorder._SEE.clear()
    html = dayorder.folded_runs(dayorder.see_sentence(lst, a))
    assert html.startswith("See [[cal.1961-08-03.soviet-union]]; <details class=\"seel\"><summary>"
                           f"{dayorder.MANY + 1} entries that follow</summary> [[")
    assert html.endswith("]]</details>.") and html.count("[[") == dayorder.MANY + 2
    assert dayorder.see_sentence(lst, others[-1]).startswith(f"See [[{A}]]")      # and back, in full
