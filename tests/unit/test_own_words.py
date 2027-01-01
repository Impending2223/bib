"""The register's own words out of a witness's `where` and `what` (tools/witnesses/own_words.py)."""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "tools", "witnesses"))
import own_words as O  # noqa: E402


class Works:
    alias = {}

    def __init__(self, *ids):
        self.ids = {i: {"id": i} for i in ids}

    def get(self, i):
        return self.ids.get(i)

    def fields(self, i):
        return {"author": "David J. Garrow" if "garrow" in i else "Victor S. Navasky", "title": i[2:]}


class Series:
    works = Works("w.garrow-bearing-the-cross", "w.asselin-hanois-road-to-the", "w.navasky-kennedy-justice")


def one(near=(), **w):
    return O.one({"kind": "memorandum", "what": "A to B", **w}, list(near), Series())


GARROW = ("garrow-bearing-the-cross", "258 n.31e")


def test_form_said_by_the_form():
    assert one(kind="study", where="published") == {"where": None, "form": "study"}
    assert one(kind="press", form="print", where="newspaper; as cited") == {"where": "as cited"}


def test_no_place_named():
    assert one(where="repository not given in the note") == {"where": "not given"}
    assert one(kind="press", where="not stated") == {"where": None}
    assert one(what="A to B, Box 4, LBJ Library", where="not stated") == {"where": None}
    assert one(where="not given") == {}


def test_not_deposited_is_why_the_trail_ends():
    assert one(where="the author's interview; not deposited") == {"where": "the author's interview", "open": "not deposited"}


def test_who_cites_goes_where_the_edge_says_it():
    assert one([GARROW], where="as the note cites it") == {"where": None}
    assert one([GARROW], where="RFK Papers, as Garrow cites them") == {"where": "RFK Papers"}
    assert one([GARROW], where="RFK Papers, as Branch cites them") == {}
    assert one(where="as the note cites it") == {}


def test_imprint_and_print_stay():
    near = [("asselin-hanois-road-to-the", "198 n.167")]
    assert one(near, what="Lich su quan su, Tap 11 (Hanoi, 2005)") == {}
    assert one(near, where="printed in Prezidium TsK KPSS, III, 374") == {}


def test_a_page_of_the_citing_work_goes():
    assert one([("navasky-kennedy-justice", "42 n.17")], where="Department of Justice (Navasky, 460 n.17)") == \
        {"where": "Department of Justice"}
