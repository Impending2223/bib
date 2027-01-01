"""tools/dates/place_sheets.py: entries of a bare year placed from their words, neighbours and sources."""
import pytest

from tools.dates import place_sheets as p


def e(i="cal.1960.a", n="", when="1960", date="1960", c="A thing.", **k):
    return {"id": i, "when": when, "date": date, "c": c, "n": n, **k}


def test_keys_are_pages_documents_and_records():
    k = p.keys("[[w.one]], II, 12–13, 20; [FRUS 1961–63, XIV, doc. 18](https://x). To check: Thompson to Herter, 1960, Dwight D. Eisenhower Library (cited by [[w.one]], 98).")
    assert {("one II", 12), ("one II", 13), ("one II", 20), ("FRUS 1961–63, XIV, doc. 18", 0)} <= k
    assert any(s.startswith("record thompson to herter 1960") for s, _ in k)
    assert not p.keys("[[w.cq-weekly-report]], Sept. 8, 1961, 1540.")


def test_near_same_page_before_the_next():
    es = [e("cal.1960-05-01.b", "[[w.one]], 12.", "May 1", "1960-05-01"), e("cal.1960-06-01.c", "[[w.one]], 13.", "June 1", "1960-06-01"),
          e("cal.1961-06-01.d", "[[w.one]], 12.", "June 1", "1961-06-01")]
    of = p.near(es)
    assert [x.split(" ")[0] for x in of(e(n="[[w.one]], 12."))] == ["cal.1960-05-01.b"]
    assert [x[:21] for x in of(e(n="[[w.one]], 14."))] == ["next cal.1960-06-01.c"]


def test_source_is_the_year_s_latest():
    assert p.source(e(n="*Times*, Apr. 3, 1960; *Post*, Sept. 8, 1960; *Post*, Jan. 2, 1961.")).endswith("Sept. 8, 1960")
    assert p.source(e(n="*Times*, Apr. 3, 1961.")) == ""


def test_place():
    assert p.place(e(), "1960, early", "") == ("1960, early", "1960", "before 1960-01")
    assert p.place(e(), "1960, after May 6", "") == ("1960, after May 6", "1960", "after 1960-05-06")
    assert p.place(e(), "1960, by Sept. 8", "before 1960-09-09") == ("1960, by Sept. 8", "1960", "before 1960-09-09")
    assert p.place(e(), "May 17", "")[:2] == ("May 17", "1960-05-17")
    assert p.place(e(), "1960, Nov.", "")[:2] == ("Nov.", "1960-11")
    for bad in (("sometime", ""), ("1960, by Sept. 8", ""), ("1961, early", "")):
        with pytest.raises(ValueError):
            p.place(e(), *bad)


def test_apply():
    by = {"cal.1960.a": e(), "cal.1960.b": e("cal.1960.b"), "cal.1960-05-06.c": e("cal.1960-05-06.c")}
    rows = [p.parse("cal.1960.a\t1960, after May 6\t\tfollows cal.1960-05-06.c; split the last sentence\tthe law passed"),
            p.parse("cal.1960.b\tMay 17\t\t\tthe note"), p.parse("cal.1960.z\t=\t\t\t")]
    sets, left, bad = p.apply(by, rows)
    assert sets == {"cal.1960.a": {"when": "1960, after May 6", "at": "after 1960-05-06", "follows": "cal.1960-05-06.c"},
                    "cal.1960.b": {"when": "May 17", "at": "", "date": "1960-05-17"}}
    assert [x[1] for x in left] == ["split the last sentence"] and len(bad) == 1
    _, left, _ = p.apply(by, [p.parse("cal.1960.b\tMay 17\t\tdouble cal.1960-05-06.c\tthe note")])
    assert [x[1] for x in left] == ["move May 17 1960-05-17", "double cal.1960-05-06.c"]


def test_a_remembered_month_is_checked():
    sets, left, bad = p.apply({"cal.1960.a": e()}, [p.parse("cal.1960.a\tSept.\t\tcheck the month\trecalled")])
    assert sets["cal.1960.a"]["check"] == "the month" and not left and not bad


def test_months():
    m = e("cal.1960-05.a", "[[w.one]], 12.", "May", "1960-05", "After the summit Kennedy speaks.")
    assert p.month(m) == "1960" and not p.month({**m, "c": "Kennedy speaks."}) and not p.month({**m, "when": "May, late"})
    assert p.place(m, "May, late", "") == ("May, late", "1960-05", "before 1960-05-21")
    assert p.place(m, "May, by the 19th", "before 1960-05-20") == ("May, by the 19th", "1960-05", "before 1960-05-20")
    assert p.place(m, "May 17", "") == ("May 17", "1960-05-17", "")
    es = [e("cal.1960-05-01.b", "[[w.one]], 12.", "May 1", "1960-05-01"), e("cal.1960-09-01.c", "[[w.one]], 12.", "Sept. 1", "1960-09-01"), m]
    assert [x.split(" ")[0] for x in p.near(es)(m)] == ["cal.1960-05-01.b"]
    assert "(May 1960)" in p.sheet(m, p.near(es))


def test_parts_go_with_their_whole():
    by = {"w": e("w", date="1960-04", when="Apr."), "x": e("x", date="1960-04", when="Apr.", part_of="w"), "y": e("y", date="1960", part_of="z"), "z": e("z")}
    sets = {"w": {"when": "Apr. 9", "at": "", "date": "1960-04-09"}, "y": {"when": "May", "at": "", "date": "1960-05", "follows": "w"}}
    p.with_parts(by, sets)
    assert sets["x"]["date"] == "1960-04-09" and sets["x"]["when"] == "Apr. 9"
    assert sets["y"] == {"follows": "w"}
