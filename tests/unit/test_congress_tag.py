"""congress.tagged_twice: a Congress's roster is printed at one calendar entry."""
import os
import sys
from types import SimpleNamespace as N

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "tools"))
from bib import congress


def series(*tags, kind="calendar"):
    es = [(None, {"id": f"cal.{i}", "tags": t}) for i, t in enumerate(tags)]
    return N(lists={"cal": N(kind=kind, entries=lambda: es)})


def test_a_second_entry_with_the_tag_is_found():
    got = congress.tagged_twice(series(["congress:87"], None, ["congress:88", "name:x"], ["congress:87"]))
    assert got == [("cal.3", "congress:87", "cal.0")]


def test_one_entry_a_congress_is_right():
    assert congress.tagged_twice(series(["congress:87", "committees:87"], ["congress:88"], ["committees:87"])) == []
