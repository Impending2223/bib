"""tools/sittings/group.py: the links a parent takes (C8)."""
import pytest

from tools.sittings import group

A, B, P = "cal.1961-03-07.a", "cal.1961-03-07.b", "cal.1961-03-07.p"


def parts():
    return [{"id": A, "follows": ["cal.x"], "n": "[[w.aapd-1961]], no. 74, 336. The order: after [[cal.x]], at 3 ([[w.aapd-1961]], no. 73, 1). Names: A."},
            {"id": B, "n": "[[w.aapd-1961]], no. 74, 337–338. Names: B."}]


def test_link_moves_outside_links_and_chains_the_parts():
    a, b = parts()
    outside, words = group.link([a, b], P)
    assert outside == ["cal.x"]
    assert words == ["The order: after [[cal.x]], at 3 ([[w.aapd-1961]], no. 73, 1)."]
    assert "follows" not in a and a["n"] == "[[w.aapd-1961]], no. 74, 336. Names: A."
    assert b["follows"] == [A] and a["part_of"] == b["part_of"] == P
    assert f"The order: after [[{A}]], the record's order ([[w.aapd-1961]], no. 74, 337–338). Names: B." in b["n"]
    assert group.cite_of([a, b], None) == "[[w.aapd-1961]], no. 74, 336–338."


def test_link_refuses_a_wrong_order():
    a, b = parts()
    a["follows"] = [B]
    with pytest.raises(ValueError):
        group.link([a, b], P)
