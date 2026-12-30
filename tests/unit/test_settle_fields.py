"""tools/settle_fields.py: a note or claim map both sides only added to is joined; a true disagreement is left."""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "tools"))
import settle_fields as S

BASE = "FRUS, doc. 5. Jones, *Book*, 10. See [[x]]. Names: Rusk."


def test_additions_at_two_places():
    got, both = S.merge_text(BASE, BASE.replace(" See", " AAPD, no. 2. See"), "FRUS, doc. 9. " + BASE)
    assert got == "FRUS, doc. 9. FRUS, doc. 5. Jones, *Book*, 10. AAPD, no. 2. See [[x]]. Names: Rusk." and not both


def test_additions_at_one_place_and_the_same_twice():
    a, b = BASE.replace(" See", " AAPD, no. 2. See"), BASE.replace(" See", " Smith, 4. See")
    got, both = S.merge_text(BASE, a, b)
    assert "10. AAPD, no. 2. Smith, 4. See" in got and both == [("AAPD, no. 2.", "Smith, 4.")]
    assert S.merge_text(BASE, a, a) == (a, [])


def test_the_same_words_changed_two_ways_are_left():
    assert S.merge_text(BASE, BASE.replace("10.", "11."), BASE.replace("10.", "12."))[0] is None
    got, _ = S.merge_text(BASE, BASE.replace("10.", "11."), "A, 1. " + BASE)
    assert got == "A, 1. " + BASE.replace("10.", "11.")


def test_a_clause_added_after_a_semicolon():
    got, both = S.merge_text(BASE, BASE.replace("10.", "10; A, 1."), BASE.replace("10.", "10; B, 2."))
    assert got == BASE.replace("10.", "10; A, 1; B, 2.") and len(both) == 1


def test_an_abbreviation_keeps_its_stop():
    base = "[[w.cq]], July 1, 1960, ii (Apr. 25); [[w.cq]], Sept. 2, 1960, ii."
    got, _ = S.merge_text(base, base[:-1] + "; [[w.cq]], June 3, 1960, 9.", base + " [[w.cq]], Sept. 16, 1960, ii.")
    assert got == base[:-1] + "; [[w.cq]], June 3, 1960, 9. [[w.cq]], Sept. 16, 1960, ii."
    assert S.words("(Apr. 25), no. 4. End") == ["(Apr.", " 25)", ",", " no.", " 4", ".", " End"]


def test_src():
    b = {"c": "aa", "rows": ["w.a 1: 1", "w.b 2: 1"]}
    got = S.merge_src(b, {"c": "aa", "rows": ["w.a 1: 1", "w.b 2: 1", "w.c 3: ?"]}, {"c": "bb", "rows": ["w.b 2: 1", "w.d 4: 2"]})
    assert got == {"c": "bb", "rows": ["w.b 2: 1", "w.c 3: ?", "w.d 4: 2"]}
    assert S.merge_src(b, {"c": "cc", "rows": []}, {"c": "bb", "rows": []}) is None
    assert S.merge_src(b, {"c": "aa", "rows": b["rows"] + ["w.e 1: 1"]}, {"c": "aa", "rows": b["rows"] + ["w.e 1: 2"]}) is None


# STYLE 4: numbered parts given on both sides of a join
LINE = "One. Two. Three."


def test_new_words_after_a_line_the_other_side_numbered():
    ours = ([[4, "2"], [9, "3"]], {"c": "a", "rows": ["w.x 1: ?", "w.f 2: 3"]})
    theirs = ([[9, "1"], [16, "2"]], {"c": "b", "rows": ["w.x 1: ?", "w.g 5: 2"]})
    want = ([[4, "2"], [9, "3"], [16, "4"]], {"c": "b", "rows": ["w.x 1: ?", "w.f 2: 3", "w.g 5: 4"]})
    assert S.join_cuts(LINE, {"rows": ["w.x 1: ?"]}, ours, theirs) == want
    assert S.join_cuts(LINE, {"rows": ["w.x 1: ?"]}, theirs, ours) == want


def test_both_sides_numbered_the_old_line_is_left():
    a = ([[4, "1"], [9, "2"]], {"c": "a", "rows": []})
    b = ([[4, "1"], [9, "2"], [16, "3"]], {"c": "b", "rows": []})
    assert S.join_cuts(LINE, None, a, b) is None


def test_the_numbers_that_stand_keep_their_own_cut_from(monkeypatch, capsys):
    """A number one side cut in two and the other kept (cuts.py, STYLE 4): `cut_from` is that of the side that stands."""
    import types
    from bib import merge, store
    ours = {"cuts": [[4, "3"], [9, "4"]], "cut_from": {"3": "1", "4": "1"}, "src": {"c": "a", "rows": ["w.f 2: 3"]}}
    theirs = {"cuts": [[9, "1"], [16, "2"]], "cut_from": None, "src": {"c": "b", "rows": ["w.g 5: 2"]}}
    for a, b in ((ours, theirs), (theirs, ours)):
        e = {"id": "cal.1961-01-01.x", "date": "1961-01-01", "c": LINE, "cuts": a["cuts"], "src": a["src"], "conflict":
             [{"field": f, "ours": a[f], "theirs": b[f], "base": None} for f in ("cuts", "cut_from", "src")]}
        sec = types.SimpleNamespace(entries=[e], file="x", lst=types.SimpleNamespace(key="cal"))
        lst = types.SimpleNamespace(entries=lambda: [(sec, x) for x in sec.entries])
        monkeypatch.setattr(store, "Series", lambda *_: types.SimpleNamespace(lists={"cal": lst}, save_section=lambda s: None))
        S.main(False)
        got = sec.entries[0]
        assert "conflict" not in got and [n for _, n in got["cuts"]] == ["3", "4", "5"]
        assert got["cut_from"] == {"3": "1", "4": "1"} and set(got["src"]["rows"]) == {"w.f 2: 3", "w.g 5: 5"}
