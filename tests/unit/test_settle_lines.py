"""tools/settle_lines.py: a line both sides of a join added to keeps one side whole, the other's new units after it."""
import os
import sys

import pytest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "tools"))
import settle_lines as L

BASE = "Rusk meets Home."


def entry(ours, theirs, ocuts, tcuts, orows, trows, **more):
    two = {"c": (BASE, ours, theirs), "cuts": (None, ocuts, tcuts),
           "src": (None, {"c": "a", "rows": orows}, {"c": "b", "rows": trows})}
    return {"id": "cal.1961-01-01.x", "c": ours, "conflict":
            [{"field": f, "base": b, "ours": o, "theirs": t} for f, (b, o, t) in two.items()], **more}


def cut(*parts):
    line, out = "", []
    for i, p in enumerate(parts, 1):
        line = f"{line} {p}".strip()
        out.append([len(line), str(i)])
    return line, out


def two_sides(*theirs):
    o, oc = cut(BASE, "Home wants a summit.")
    t, tc = cut(BASE, *theirs)
    return entry(o, t, oc, tc, ["w.a 1: 1", "w.b 2: 2"], ["w.a 1: 1", "w.c 3: 2"])


def test_the_other_sides_new_part_comes_after():
    line, cuts, src, _, _ = L.join(two_sides("Rusk doubts it."), {})
    assert line == "Rusk meets Home. Home wants a summit. Rusk doubts it."
    assert cuts == [[16, "1"], [37, "2"], [53, "3"]]
    assert src["rows"] == ["w.a 1: 1", "w.b 2: 2", "w.c 3: 3"]


def test_a_dropped_unit_gives_its_source_to_the_unit_that_tells_it():
    line, _, src, _, _ = L.join(two_sides("Home asks for a summit."), {"drop": [["Home asks", "Home wants"]]})
    assert line == "Rusk meets Home. Home wants a summit." and "w.c 3: 2" in src["rows"]


def test_a_part_moved_away_takes_its_row():
    _, _, src, _, msgs = L.join(two_sides("Home wants a summit."), {"gone": [2]})
    assert not any(r.startswith("w.c") for r in src["rows"]) and "ROW GONE: w.c 3" in msgs


def test_an_edit_or_drop_that_finds_nothing_stops():
    for ch in ({"edit": [["no such words", "x"]]}, {"drop": [["No such", "Home wants"]]}, {"stand": [["No such", "x"]]}):
        with pytest.raises(SystemExit):
            L.join(two_sides("Rusk doubts it."), ch)
