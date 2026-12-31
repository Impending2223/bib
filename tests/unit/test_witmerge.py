"""witmerge.merge: two branches' witness rows merged by id and by field; no field slides into the row beside it."""
import pytest

from bib import witmerge


def row(i, **f):
    d = {"what": "'%s'" % i, "kind": "telegram", **f}
    return "- id: x.%s\n" % i + "".join("  %s: %s\n" % kv for kv in d.items())


TAIL = {"made": "contemporaneous", "open": "not held"}
HEAD = "# the year\n"


def test_fields_put_in_on_two_neighbouring_rows_stay_in_their_own():
    base = HEAD + row("a") + row("b")
    ours = HEAD + row("a", agent="\n    - name:alphand") + row("b")
    theirs = HEAD + row("a", **TAIL) + row("b", where="AVPRF, f. 0100", **TAIL)
    text, left = witmerge.merge(base, ours, theirs)
    _, R = witmerge.rows(text)
    assert left == []
    assert witmerge.fields(R["x.a"]).keys() == {"id", "what", "kind", "agent", "made", "open"}
    assert R["x.b"] == row("b", where="AVPRF, f. 0100", **TAIL)


def test_new_rows_of_both_sides_are_kept_and_a_row_one_side_took_out_goes():
    base = HEAD + row("a") + row("b") + row("c")
    ours = HEAD + row("a") + row("b") + row("c") + row("ours")
    theirs = HEAD + row("a") + row("theirs") + row("c")
    text, left = witmerge.merge(base, ours, theirs)
    assert list(witmerge.rows(text)[1]) == ["x.a", "x.theirs", "x.c", "x.ours"] and left == []


def test_a_row_taken_out_on_one_side_and_changed_on_the_other_stays():
    base, gone = HEAD + row("a") + row("b"), HEAD + row("a")
    changed = HEAD + row("a") + row("b", read="true")
    for o, t in ((gone, changed), (changed, gone)):
        assert witmerge.rows(witmerge.merge(base, o, t)[0])[1]["x.b"] == row("b", read="true")


def test_a_field_both_sides_changed_leaves_the_row_between_marks():
    base = HEAD + row("a", where="one") + row("b")
    text, left = witmerge.merge(base, base.replace("one", "two"), base.replace("one", "three"))
    assert left == ["x.a"] and "<<<<<<< ours\n- id: x.a" in text and text.endswith(row("b"))


def test_a_row_whose_id_is_not_its_first_field():
    odd = "- where: published\n  id: x.odd\n  read: false\n"
    base = HEAD + row("a") + odd
    text, left = witmerge.merge(base, base, base.replace("read: false", "read: true"))
    assert witmerge.rows(text)[1]["x.odd"] == odd.replace("false", "true") and left == []


def test_an_id_or_a_field_twice_is_refused():
    with pytest.raises(witmerge.Unreadable):
        witmerge.rows(row("a") + row("a"))
    with pytest.raises(witmerge.Unreadable):
        witmerge.fields(row("a") + "  kind: letter\n")
