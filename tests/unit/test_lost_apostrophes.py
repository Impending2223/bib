"""tools/lost_apostrophes.py: only apostrophes are put in, and a place in the line moves with them."""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "tools"))
import lost_apostrophes as L


def test_only_apostrophes():
    assert L.only_apostrophes("Eisenhowers plan", "Eisenhower's plan")
    assert not L.only_apostrophes("Eisenhowers plan", "Eisenhowers plan")
    assert not L.only_apostrophes("Eisenhowers plan", "Eisenhower's plans")
    assert not L.only_apostrophes("Eisenhower's plan", "Eisenhowers' plan")


def test_a_place_moves():
    old, new = "Diems men. Two.", "Diem's men. Two."
    assert L.moved(old, new, 10) == 11 and L.moved(old, new, len(old)) == len(new)


def test_candidates_leave_plurals_out():
    texts = {("a", "c"): "Kennedy's and Kennedy's and Kennedy's", ("b", "c"): "Kennedys plan", ("d", "c"): "Laos falls"}
    assert [k for k, _ in L.candidates(texts)] == [("b", "c")]
