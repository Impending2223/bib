"""The places a line names (placepages STYLE 11; ruling 88), on a gazetteer of the test's own."""
import re

import pytest

from tools.bib import placepages as pp

NAMES = {"Durham": "durham", "Moscow": "moscow", "Berlin": "berlin", "West Berlin": "west-berlin"}


@pytest.fixture(autouse=True)
def small_gazetteer(monkeypatch):
    alts = "|".join(re.escape(a) for a in sorted(NAMES, key=len, reverse=True))
    rx = re.compile(rf"(?<![\w-])(?:{alts})(?![\w-])")
    monkeypatch.setattr(pp, "_named_index", lambda: (rx, NAMES))


def keys(text):
    return [k for _, k in pp.named_places(text)]


def test_whole_words_longest_first():
    assert keys("Durham: seventeen students at the Woolworth counter.") == ["durham"]
    assert keys("West Berlin and the Wall.") == ["west-berlin"]
    assert keys("Durhamville") == []


def test_titles_not_read():
    assert keys("He reads *Moscow Nights*.") == []


def test_each_once_in_order():
    assert keys("Durham: a sit-in. Durham again, and Moscow.") == ["durham", "moscow"]


def test_people_left_out():
    assert "Scranton" in pp.NAMED_PEOPLE and "Washington" in pp.NAMED_PEOPLE
