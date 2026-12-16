import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "tools", "workflow"))
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "tools"))
import matchtest  # noqa: E402


def e(i):
    return {"id": i, "thread": "t", "when": "Feb. 7", "c": i, "n": ""}


def test_build_labels_and_once():
    a, b = "cal.1960-10-27.italy-2", "cal.1960-10-27.italy"
    ents = {a: e(a), b: e(b), "x": e("x"), "y": e("y")}
    pairs = matchtest.build(ents, [(e("j1"), e("j2")), (e(a), e(b))], [(a, b), ("x", "y")])
    got = {frozenset((p[0]["id"], p[1]["id"])): (p[2], p[3]) for p in pairs}
    assert len(pairs) == 3
    assert got[frozenset((a, b))] == ("same", "trial")
    assert got[frozenset(("j1", "j2"))] == ("same", "joined")
    assert got[frozenset(("x", "y"))] == ("distinct", "flag")


def test_score():
    key = {"1": {"pair": "1", "label": "same", "origin": "joined", "a_id": "a", "b_id": "b"},
           "2": {"pair": "2", "label": "distinct", "origin": "flag", "a_id": "c", "b_id": "d"},
           "3": {"pair": "3", "label": "part", "origin": "trial", "a_id": "e", "b_id": "f"}}
    table, missed, blank = matchtest.score(key, {"1": "distinct", "2": "told"})
    assert table["same"]["distinct"] == 1 and table["distinct"]["told"] == 1
    assert [r["pair"] for r in missed] == ["1"] and [r["pair"] for r in blank] == ["3"]
