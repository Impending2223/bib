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


def test_src():
    b = {"c": "aa", "rows": ["w.a 1: 1", "w.b 2: 1"]}
    got = S.merge_src(b, {"c": "aa", "rows": ["w.a 1: 1", "w.b 2: 1", "w.c 3: ?"]}, {"c": "bb", "rows": ["w.b 2: 1", "w.d 4: 2"]})
    assert got == {"c": "bb", "rows": ["w.b 2: 1", "w.c 3: ?", "w.d 4: 2"]}
    assert S.merge_src(b, {"c": "cc", "rows": []}, {"c": "bb", "rows": []}) is None
    assert S.merge_src(b, {"c": "aa", "rows": b["rows"] + ["w.e 1: 1"]}, {"c": "aa", "rows": b["rows"] + ["w.e 1: 2"]}) is None
