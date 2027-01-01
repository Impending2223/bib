"""The FRUS note that cites a record is an edge, not words in its `where` (tools/witnesses/frus_edges.py)."""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "tools", "witnesses"))
import frus_edges as F  # noqa: E402


def note(i, n, text):
    return f'<aside id="fd5n{i}"><p><a class="nb" href="#">{n}</a> {text}</p></aside>'


def mark(i):
    return f'<a id="fd5r{i}">x</a>'


H = (f"<h3>5. Telegram From Athens{mark(1)}</h3><p>850. Ref: Embtel 1337.{mark(2)} We spoke with Karamanlis of his letter.{mark(3)}"
     " See also Deptel 4471.</p>" + note(1, 0, "Source: Department of State, Central Files, 611.81/3-2761. Secret.")
     + note(2, 1, "Dated March 2. (Ibid.)") + note(3, 2, "In a March 1 letter Karamanlis asked Kennedy for tanks."))
ED = "<h3>6. Editorial Note</h3><p>In telegram 977 from Athens, March 4, Briggs reported on tanks.</p>"
DOCS = {"1961-63v16/d5": H, "1961-63v16/d6": ED}


def one(what, where, **k):
    return F.one({"what": what, "where": where, **k}, DOCS)


def test_a_numbered_note():
    at, rest = one("Karamanlis to Kennedy, letter on tanks", "Central Files, 781.5/3-161 (cited by FRUS 1961–63, XVI, doc. 5 n.2); not held")
    assert at == [("frus1961-63v16", "d5 n.2", "citation")]
    assert rest == "Central Files, 781.5/3-161; not held"


def test_the_words_before_the_mark_answer():
    assert one("Athens telegram 1337", "as cited by FRUS 1961–63, XVI, doc. 5 n.1")[0][0][1] == "d5 n.1"


def test_a_note_that_does_not_answer_is_left():
    assert one("Macmillan to Menderes", "cited by FRUS 1961–63, XVI, doc. 5 n.1")[0] is None


def test_no_note_given():
    assert one("Athens telegram 1337", "cited by FRUS 1961–63, XVI, doc. 5")[0][0][1] == "d5 n.1"


def test_an_editorial_note_is_the_document():
    assert one("Telegram 977 from Athens", "cited by FRUS 1961–63, XVI, doc. 6") == ([("frus1961-63v16", "d6", "citation")], "")


def test_the_print_itself_is_no_citation():
    at, rest = one("Athens telegram 850", "Central Files; cited by FRUS 1961–63, XVI, doc. 5 (source note)",
                   copies=["FRUS 1961–63, XVI, doc. 5"])
    assert (at, rest) == ([], "Central Files")


def test_a_print_named_is_left():
    assert one("Athens telegram 850", "FRUS 1961–63, XVI, doc. 5 and doc. 6")[0] is None


def test_check_takes_a_volume_and_stops_the_words():
    from tools.bib import witnesses as W
    assert W.VOLUME.match("frus1961-63v13") and W.VOLUME.match("frus1961-63v10-12mSupp") and not W.VOLUME.match("frus-vietnam")
    assert W.BY_FRUS.search("Central Files (cited by FRUS 1961–63, XIII, doc. 326 n.4)")
    assert not W.BY_FRUS.search("printed, FRUS 1961–63, XIII, doc. 326")


def test_the_words_in_what():
    w = {"what": "Athens telegram 1337 (cited by FRUS XVI, doc. 5 n.1)", "where": "Central Files", "date": "1961-03-02"}
    assert F.one(w, DOCS, field="what") == ([("frus1961-63v16", "d5 n.1", "citation")], "Athens telegram 1337")


def test_the_other_ways_of_saying_it():
    assert F.set_out("telegram 2 (FRUS 1964–68, XVI, doc. 268 n.3)") == "telegram 2 (cited by FRUS 1964–68, XVI, doc. 268 n.3)"
    assert F.set_out("telegram 2 (FRUS 1964–68, XVI, doc. 268)") == "telegram 2 (FRUS 1964–68, XVI, doc. 268)"
    assert F.set_out("as FRUS 1964–68, XVI, doc. 221 n.2 cites it") == "cited by FRUS 1964–68, XVI, doc. 221 n.2"
    assert F.set_out("cited by FRUS XVI, doc. 2", "1967-02") == "cited by FRUS 1964–68, XVI, doc. 2"
