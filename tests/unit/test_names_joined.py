"""A Names page draws no namesake's entries (tools/bib/lives.py, mine; the owner, Dec. 9, 2026, on Bob Moses)."""
from bib import lives as L

BY = {"Moses, Robert": {"Moses, Robert"}, "Moses, Robert P.": {"Moses, Robert P."},
      "Butler, Richard A.": {"Butler, Richard A."}}


def test_namesake_subject_line_is_his():
    assert not L.mine(BY, "Moses, Robert P.", "Moses, Robert")
    assert not L.mine(BY, "Moses, Robert", "Moses, Robert P.")


def test_own_subject_line_kept():
    assert L.mine(BY, "Moses, Robert", "Moses, Robert")
    assert L.mine(BY, "Moses, Robert P.", "Moses, Robert P.")


def test_nickname_ignored():
    assert L.mine(BY, "Butler, Richard A. (Rab)", "Butler, Richard A.")
    assert not L.mine(BY, "Butler, Richard A. (Rab)", "Butler, Richard William")


def test_unknown_subject_line_kept():
    assert L.mine(BY, "Moses, Bob", "Moses, Robert P.")
