"""The places a line names (placepages STYLE 11; ruling 88)."""
from tools.bib import placepages as pp


def keys(text):
    return [k for _, k in pp.named_places(text)]


def test_whole_words_longest_first():
    assert "durham" in keys("Durham: seventeen students at the Woolworth counter.")
    got = pp.named_places("West Berlin and the Wall.")
    assert all(n != "Berlin" for n, _ in got)


def test_people_and_titles_left_out():
    assert keys("Scranton speaks.") == []                    # the governor, not the city
    assert keys("He reads *Moscow Nights*.") == []           # a title's words are not read


def test_each_once_in_order():
    got = keys("Durham: a sit-in. Durham again, and Moscow.")
    assert got.count("durham") == 1 and got.index("durham") < got.index("moscow")
