"""The sheets for tying one book's sources to their sentences (tools/claims/tie_book.py)."""
import os
import sys

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "tools", "claims")))
import tie_book as T  # noqa: E402

PAGE = "续上页的话。\n1月21日 上午，出席 会议。\n讨论 工作。\n1月23日 批 送。\n同日 谈话。\n2月 本月事。\n"


def test_paragraphs():
    assert T.paragraphs(PAGE) == [(None, "续上页的话。"), ((1, 21), "1月21日上午，出席会议。讨论工作。"), ((1, 23), "1月23日批送。"),
                                 ((1, 23), "同日谈话。"), ((2, 0), "2月本月事。")]


def test_given_is_the_day():
    assert T.given([PAGE], {"date": "1960-01-23", "when": "Jan. 23"}) == "1月23日批送。\n同日谈话。"
    assert T.given([PAGE], {"date": "1960-01-21", "when": "Jan. 21–23"}).startswith("1月21日")
    assert "同日谈话" in T.given([PAGE], {"date": "1960-01-21", "when": "Jan. 21–23"})
    assert T.given([PAGE], {"date": "1960-01-30", "when": "Jan. 30"}).startswith("续上页的话")        # no such day: the page whole


def test_span():
    assert T.span("IV, 118–19") == [118, 119] and T.span("IV, 3") == [3]


LINE = "Mao presides. Zhou speaks; Deng leaves."
E1 = {"id": "cal.x", "c": LINE, "n": "[[w.a]], 5 (Zhou's speech; Liu presiding)."}


def ask(spec, why="", e=E1):
    return T.ops_for(e, {"id": "cal.x", "row": "w.a 5", "c": T.claims.chash(LINE)}, spec, why)


def test_says():
    assert T.says("[[w.a]], 5 (Zhou's speech (in full); Liu presiding)") == "Zhou's speech (in full); Liu presiding"
    assert T.says("[[w.a]], 5") == ""


def test_ops():
    assert ask("B") == [{"src": {"id": "cal.x", "row": "w.a 5", "on": "Zhou speaks;"}}]
    assert [o["src"]["on"] for o in ask("A, C")] == ["Mao presides.", "Deng leaves."]
    assert ask("A-C") == ask("all") == [{"src": {"id": "cal.x", "rows": ["w.a 5: all"]}}]
    assert ask("date")[0]["src"]["on"] == "date"


def test_a_difference_is_a_variant_once():
    got = ask("B", "A: Liu presides")
    assert got[1]["variant"] == {"id": "cal.x", "on": "Mao presides.", "witness": "w.a", "reads": "Liu presides", "at": "5"}
    assert [o["variant"]["reads"] for o in ask("B", "A: Liu presides; C: Apr. 7")[1:]] == ["Liu presides", "Apr. 7"]
    assert len(ask("B", "A: Liu presides", dict(E1, variants=[{"witness": "w.a", "reads": "Liu presides"}]))) == 1


def test_faults():
    assert "names no unit" in ask("D") and "names no unit" in ask("B", "F: Liu presides")
    assert "changed" in ask("A", e=dict(E1, c="Mao presides."))


def test_a_number_alone_sets_no_limit():
    for x in ("Dok. 390", "doc. 261, Protocol 58, item 37, Malin's notes", "VIII, doc. 8; RGANI, f. 52, op. 1, d. 354, ll. 121–33"):
        assert T.NUMBER.fullmatch(x), x
    for x in ("Dok. 390; the June plan", "Kennedy's advice", "doc. 3, on Cuba"):
        assert not T.NUMBER.fullmatch(x), x
