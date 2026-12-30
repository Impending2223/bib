"""The scripts of the owner's notes of Dec. 29, 2026 (rules/owner-words/2026-12.md): a book's notes joined to entries, an
office's holder, the place a line opens with, "told apart", volumes in a page cite, aliases in words, a decree's number."""
import importlib.util
import os

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))


def load(path):
    spec = importlib.util.spec_from_file_location("t_" + os.path.basename(path)[:-3], os.path.join(ROOT, path))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


J = load("tools/witnesses/join_notes.py")
O = load("tools/names/offices.py")
F = load("tools/places/from_openings.py")
A = load("tools/told_apart.py")
D = load("tools/works/endash.py")


def test_a_unit_goes_to_the_stretch_that_shares_its_telling_words():
    ss = [("Kennedy met Dillon at the Treasury over the gold reserve and the dollar", 88, 14),
          ("Hoover wrote Nixon through Woods that the Birch Society were wild-eyed people of the right", 88, 15)]
    hit = J.place("Hoover to Nixon, through Woods: the Birch Society are \"wild-eyed people of the right.\"", ss)
    assert ss[hit[0]][1:] == (88, 15)
    assert not J.place("Macmillan speaks at Cape Town of a wind of change over Africa", ss)


def test_pages_of_a_pinpoint_leave_out_the_note_and_the_volume():
    assert list(J.pages_of("60–61")) == [60, 61]
    assert list(J.pages_of("535 n.3")) == [535]
    assert list(J.pages_of("vol. 2, 186")) == [186]


def test_a_place_the_line_opens_with():
    by = {"Buffalo": "buffalo", "Detroit": "detroit", "Paris": "paris", "The White House": "washington"}
    assert F.opening("Buffalo, the Erie County picnic: Pat Nixon speaks.", by) == "buffalo"
    assert F.opening("The White House, lunch.", by) == "washington"
    assert F.opening("Paris: no answer to the note.", by) is None            # a government, not a place
    assert F.opening("Detroit, Buffalo, and Paris vote.", by) is None        # a list
    assert F.opening("Buffalo Bill rides.", by) is None


def test_a_ruling_or_decree_keeps_its_hyphen_and_a_range_does_not():
    assert D.fix_text("Algerian decree 62-561 sets up a bureau.")[0] == "Algerian decree 62-561 sets up a bureau."
    assert D.fix_text("(Ruling 60-370)")[0] == "(Ruling 60-370)"
    assert D.fix_text("Ambrose, 317-318.")[0] == "Ambrose, 317–318."


def test_told_apart_goes_out_of_the_line():
    e = {"id": "cal.1960-01-01.x", "c": "The Council meets on the Congo. The votes are told apart."}
    s, _ = A.line(e)
    assert s is None or "told apart" not in s


def test_a_volume_in_a_page_cite_is_the_registrys_volume():
    from tools.bib import notescov
    assert notescov._pages("vol. 2, 186") == [("II", 186)]
    assert notescov._pages("II, 186 n.4")[:1] == [("II", 186)]
    assert notescov._pages("186–87") == [(None, 186), (None, 187)]


def test_an_alias_given_in_words_is_read_as_written():
    from tools.bib import fields
    assert fields._alias_words("the Canal Zone") == "the Canal Zone"
    assert fields._alias_words("canal-zone") == "Canal Zone"


def test_the_holder_of_an_office_on_the_day():
    o = {"holders": [{"key": "herter-christian-a", "to": "1961-01-20"}, {"key": "rusk-dean", "from": "1961-01-21"}]}
    assert O.holder(o, "1960-06-01") == "herter-christian-a"
    assert O.holder(o, "1961-06") == "rusk-dean"
    assert O.holder(o, "1961-01") is None                   # two held it in the month: nobody named
    assert O.holder(o, "1960") is None


def test_a_running_name_and_its_characters_part():
    from tools.bib import nametip
    assert nametip.running("Kennedy, John F.") == "John F. Kennedy"
