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
