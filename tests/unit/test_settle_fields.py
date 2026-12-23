"""tools/settle_fields.py, STYLE 4: numbered parts given on both sides of a join."""
from tools.settle_fields import join_cuts

LINE = "One. Two. Three."


def test_new_words_after_a_line_the_other_side_numbered():
    ours = ([[4, "2"], [9, "3"]], {"c": "a", "rows": ["w.x 1: ?", "w.f 2: 3"]})
    theirs = ([[9, "1"], [16, "2"]], {"c": "b", "rows": ["w.x 1: ?", "w.g 5: 2"]})
    want = ([[4, "2"], [9, "3"], [16, "4"]], {"c": "b", "rows": ["w.x 1: ?", "w.f 2: 3", "w.g 5: 4"]})
    assert join_cuts(LINE, {"rows": ["w.x 1: ?"]}, ours, theirs) == want
    assert join_cuts(LINE, {"rows": ["w.x 1: ?"]}, theirs, ours) == want


def test_both_sides_numbered_the_old_line_is_left():
    a = ([[4, "1"], [9, "2"]], {"c": "a", "rows": []})
    b = ([[4, "1"], [9, "2"], [16, "3"]], {"c": "b", "rows": []})
    assert join_cuts(LINE, None, a, b) is None
