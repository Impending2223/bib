"""./bib check: an id is held by one entry."""
import types

from bib import check


def world(*entries):
    sec = types.SimpleNamespace(file="196001.yaml")
    lst = types.SimpleNamespace(key="cal", entries=lambda: [(sec, e) for e in entries])
    return types.SimpleNamespace(series=types.SimpleNamespace(lists={"cal": lst}))


def test_one_id_on_two_entries_is_an_error():
    a, b = {"id": "cal.1960-01-01.cuba", "c": "One."}, {"id": "cal.1960-01-01.cuba", "c": "Two."}
    assert [m for _, i, _, m in check.ids(world(a, b)) if "two entries" in m]
    assert not check.ids(world(a, {"id": "cal.1960-01-01.cuba-2", "c": "Two."}))


def test_an_alias_of_another_entry_is_still_an_error():
    a, b = {"id": "cal.1960-01-01.cuba"}, {"id": "cal.1960-01-01.cuba-2", "aliases": ["cal.1960-01-01.cuba"]}
    assert len(check.ids(world(a, b))) == 1
