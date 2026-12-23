"""tools/names/historians_in_lines.py: which sentences give a writer as their source (C27), on sentences alone."""
import os
import re
import sys

import pytest

sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))),
                                "tools", "names"))

import historians_in_lines as H  # noqa: E402


def spec(sur, first="Arthur"):
    return re.compile(rf"(?<!\w){re.escape(first)} {re.escape(sur)}(?!\w)"), sur, first


def mark(unit, sur, hand=False, part=False, tagged=False, near=False, namesake=False):
    return H.judge(unit, H.places(unit, spec(sur)), hand, part, tagged, near, namesake)


@pytest.mark.parametrize("unit, sur", [
    ("By Dommen, cadres live six months in a village.", "Dommen"),
    ("Cadres live six months in a village, by Dommen.", "Dommen"),
    ("By Dommen's account, the King refuses.", "Dommen"),
    ("Dommen gives Souphanouvong's view of the vote.", "Dommen"),
    ("Herring: all day McNamara defends the restrictions.", "Herring"),
    ("By Teiwes and Sun, apparently, she complains.", "Sun"),
    ('"We lost control," by Kraslow and Loory.', "Kraslow"),
])
def test_a_sentence_that_cites_the_writer(unit, sur):
    assert mark(unit, sur) == "sure"


@pytest.mark.parametrize("unit, sur", [
    ("The minister tells Dommen that he is the only one with nothing to fear.", "Dommen"),
    ("In the battle Dommen sees soldiers change sides.", "Dommen"),
    ('He says: "By Dommen, nothing."', "Dommen"),
    ("Dommen's *Conflict in Laos* is published; Dommen argues for neutrality.", "Dommen"),
])
def test_a_writer_in_the_scene_or_a_book_as_event(unit, sur):
    assert mark(unit, sur) is None


def test_who_the_writer_is():
    assert mark("By Ball's account, Johnson agrees.", "Ball", hand=True) is None
    assert mark("Schlesinger drafts the message.", "Schlesinger", part=True) is None
    assert mark("By Schlesinger, the message is late.", "Schlesinger", part=True) == "unsure"
    assert mark("By White's account.", "White", near=True) == "unsure"
    assert mark("Smith takes fund-raising.", "Smith", namesake=True) is None
    assert mark("By Smith, the fund is spent.", "Smith", namesake=True) == "sure"


def test_digests_and_reference_books():
    assert [x[0] for x in H.reference("By Keesing's account the refusals let them down.")] == ["Keesing's"]
    assert [x[0] for x in H.reference("Against, by CQ: 62 Republicans and 24 Democrats.")] == ["CQ"]
    assert H.reference("He tells *Congressional Quarterly* he was never a member.") == []


def test_one_row_a_line():
    got = H.row("cal.x", "lists/cal/x.yaml", [("Rust", "w.a", "By Rust, a.", "unsure"),
                                              ("Toye", "w.b", "By Toye, b.", "sure")])
    assert got == ("cal.x", "lists/cal/x.yaml", "Rust; Toye", "w.a; w.b", "By Rust, a. | By Toye, b.", "sure")
