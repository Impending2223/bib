"""tools/claims/live_cuts.py and check's test of `cut_from`: a number said to be cut in two no longer stands in the line."""
import os
import sys
import types

import pytest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", ".."))
from tools.bib import check, cuts, store
from tools.claims import live_cuts as L

E = {"id": "cal.1961-01-01.x", "date": "1961-01-01", "c": "One. Two.{1} Three.{2} Four.{3} Five.{4}",
     "cut_from": {"3": "1", "4": "1"}, "tags": ["vis:secret@1"],
     "src": {"c": "0", "rows": ["w.a 1: 1", "w.b 2: 1, 3", "w.c 3: 1, 2, 3, 4", "w.d 4: date", "w.e 5: 1, date"]}}


def entry(**more):
    return store.normalize_entry(dict(E, **more))


def test_a_live_number_names_its_own_part_alone():
    e = entry()
    assert dict(L.named(e))["w.a 1"] == [0, 1, 3, 4]
    new = L.settle(e)
    assert "cut_from" not in new and new["src"]["rows"] == E["src"]["rows"] and new["cuts"] == e["cuts"]
    assert dict(L.named(new)) == {"w.a 1": [0, 1], "w.b 2": [0, 1, 3], "w.c 3": [0, 1, 2, 3, 4], "w.e 5": [0, 1], "vis:secret": [0, 1]}


def test_a_row_the_merge_widened_goes_back_to_its_words():
    new = L.settle(entry(), {"w.b 2": {"words": ["One.", "Four."]}})
    assert cuts.insert(new["c"], new["cuts"]) == "One.{5} Two.{6} Three.{2} Four.{3} Five.{4}"
    assert new["cut_from"] == {"5": "1", "6": "1"} and new["tags"] == ["vis:secret@5.6"]
    assert new["src"]["rows"] == ["w.a 1: 5, 6", "w.b 2: 5, 3", "w.c 3: 5, 6, 2, 3, 4", "w.d 4: date", "w.e 5: 5, 6, date"]


def test_words_or_a_row_not_found_are_refused():
    for m in ({"w.b 2": {"words": ["Six."]}}, {"w.z 9": {"words": ["One."]}}):
        with pytest.raises(ValueError):
            L.settle(entry(), m)


def _check(e):
    sec = types.SimpleNamespace(entries=[e])
    lst = types.SimpleNamespace(kind="calendar", key="cal", walk=lambda: [sec])
    return check.cuts_step(types.SimpleNamespace(series=types.SimpleNamespace(lists={"cal": lst})))


def test_check_refuses_a_cut_from_whose_old_number_is_live():
    got = _check(entry())
    assert len(got) == 2 and all(lv == check.ERROR and "still in the line" in m for lv, _, _, m in got)
    assert _check(L.settle(entry())) == []
    assert _check(entry(cut_from={"3": "9", "4": "9"})) == []           # 9 is no longer in the line: right
