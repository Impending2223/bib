"""tools/dates/ruled_at.py: a plain loose wording goes where the owner's ruling puts it."""
import pytest

from tools.dates import ruled_at as r


def e(i="cal.x", when="Jan., early", date="1960-01", at="before 1960-01-11", **k):
    return {"id": i, "when": when, "date": date, "at": at, "c": "A thing.", **k}


def test_the_same_third_said_another_way_is_set():
    for when, at, want in (("Jan., early", "before 1960-01-11", "before 1960-01-01"), ("Jan., late", "after 1960-01-20", "before 1960-01-21")):
        yes, no = r.sort([e(when=when, at=at)])
        assert [w for _, w in yes] == [want] and not no


def test_a_season_and_a_month_s_heading():
    yes, no = r.sort([e("a", "1964, spring", "1964", "before 1964-03"), e("b", "1961, early", "1961", "before 1961-04"),
                      e("c", "1964, summer", "1964", "after 1964-05-31")])
    assert [(x["id"], w) for x, w in yes] == [("a", "before 1964-03-20"), ("b", "before 1961-01"), ("c", "before 1964-06-21")] and not no


def test_a_reader_s_own_day_is_left():
    yes, no = r.sort([e(at="before 1960-01-05"), e("b", "1964, summer", "1964", "after 1964-07-09")])
    assert not yes and {w for *_, w in no} == {"its own day"}


def test_an_entry_is_not_put_before_what_it_follows():
    yes, no = r.sort([e(when="Jan., late", at="after 1960-01-31", follows="cal.y"), {"id": "cal.y", "when": "Jan. 25", "date": "1960-01-25"}])
    assert not yes and no[0][2] == "follows cal.y"


def test_answers():
    x = e(at="after 1960-01-05")
    assert r.answer(x, "K after the 5th") and x["when"] == "Jan., early, after the 5th" and not r.given(x)
    x = e(at="after 1960-01-05")
    assert r.answer(x, "R") and x["at"] == "before 1960-01-01"
    assert not r.answer(x, "=")
    with pytest.raises(ValueError):
        r.answer(e(), "maybe")


def test_a_part_with_a_closer_bound():                 # loose.py, STYLE 3c
    from tools.bib import loose
    at = lambda w, d: loose.at_for({"id": "x", "when": w, "date": d})
    assert at("Jan., early, after the 5th", "1960-01") == "after 1960-01-05"
    assert at("Nov., late, after Nov. 24", "1963-11") == "after 1963-11-24"
    assert at("1967, autumn, before Nov. 10", "1967") == "before 1967-11-10"
    assert at("Jan., early, at home", "1960-01") == "before 1960-01-01"
    x = {"id": "x", "when": "Dec., late, after the Shanghai meeting", "date": "1965-12", "at": "after 1965-12-15"}
    assert loose.finer(x) and not r.given(x)
