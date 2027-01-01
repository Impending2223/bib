"""The words of `where` that an edge, `copies`, `open` or `read` already says go (tools/witnesses/where_words.py)."""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "tools", "witnesses"))
import where_words as W  # noqa: E402


class Works:
    alias = {}
    cards = {"w.ddf-1962": {"title": "Documents diplomatiques français"}, "w.jian-zhou-enlai": {"author": ["Chen Jian"],
             "title": "Zhou Enlai: A Life"}, "w.cq-weekly-report": {"title": "CQ Weekly Report"}}

    def fields(self, c):
        return self.cards.get(c)

    get = fields


class Series:
    works = Works()


def one(where, reach=(), **k):
    return W.one({"id": "x.1962-01-01.a-record", "where": where, "read": False, "open": "not held", **k}, list(reach), Series())


def test_the_edge_says_it():
    rest, new, stay, gone = one("RGANI, f. 3; cited by w.ddf-1962, II, 166 n.1; not held; not read", [("ddf-1962", "II, 166 n.1b")])
    assert (rest, new, stay, len(gone)) == ("RGANI, f. 3", [], [], 3)


def test_a_work_by_its_author_and_title():
    assert one("Central Archive; cited by Chen Jian, *Zhou Enlai: A Life* (2024), 494 n.14", [("jian-zhou-enlai", "494 n.14")])[0] \
        == "Central Archive"


def test_another_page_stays():
    rest, new, stay, _ = one("cited by w.ddf-1962, II, 518", [("ddf-1962", "II, 517 n.1")])
    assert rest and stay and not new


def test_an_edge_is_made_where_there_is_none():
    assert one("cited by w.ddf-1962, II, 166 n.1")[1] == [("ddf-1962", "II, 166 n.1", "citation")]
    assert one("cited by w.cq-weekly-report, Feb. 12, 1960, 242")[1] == [("cq-weekly-report", "1960:242 n.a-record", "citation")]


def test_quoted_makes_the_edge_a_quotation():
    assert one("quoted by w.ddf-1962, II, 166 n.1", [("ddf-1962", "II, 166 n.1")])[1] == [("ddf-1962", "II, 166 n.1", "quotes")]


def test_the_files_own_page_stays():
    assert one("cited by w.ddf-1962, II, 166 n.1 (p. 315)", [("ddf-1962", "II, 166 n.1")])[0] == "p. 315"


def test_one_word_more_stays():
    w = "cited by w.ddf-1962, II, 166 n.1 (from Lei Yi)"
    assert one(w, [("ddf-1962", "II, 166 n.1")])[0] == w


def test_the_print_goes_where_copies_has_it():
    w = "Kennedy Library; printed in FRUS 1961–63, XII, doc. 88"
    assert one(w, copies=["FRUS 1961–63, XII, doc. 88"])[0] == "Kennedy Library"
    assert one(w, copies=["FRUS 1961–63, XII, doc. 89"])[0] == w


def test_a_record_read_is_not_called_unread():
    assert one("Kennedy Library; not read", read=True)[2]
