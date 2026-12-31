"""tools/citeblocks.py (the owner, Dec. 29, 2026): "as in" cites, references to other lists, the Church Committee."""
import os
import sys

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "tools")))
import citeblocks as B  # noqa: E402

BK = "[[w.sen-church-final-report-book-iii]]"


def test_as_in_goes_behind_to_check():
    cite, docs = B.as_in(f"Rosen to Belmont, memorandum, Nov. 26, 1962 (the report calls O'Dell \"Adviser B\"), as in {BK}, 91 and n.5.")
    assert cite == f"{BK}, 91 & n.5 (the report calls O'Dell \"Adviser B\")."
    assert docs == [f"Rosen to Belmont, memorandum, Nov. 26, 1962 (cited by {BK}, 91 & n.5)"]
    assert B.as_in(f"To check: the statement as printed in {BK}, 91.") is None
    assert B.as_in("A law, as in Switzerland.") is None


def test_add_unread_joins_the_sentence_there_is():
    n = f"{BK}, 91. To check: *Time*, June 1, 1962. Names: Belmont."
    got = B.add_unread(n, ["Rosen to Belmont, Nov. 26, 1962 (cited by [[w.x]], 91)"])
    assert got == (f"{BK}, 91. To check: *Time*, June 1, 1962; Rosen to Belmont, Nov. 26, 1962 (cited by [[w.x]], 91). "
                   "Names: Belmont.")
    assert B.add_unread(got, ["Rosen to Belmont, Nov. 26, 1962 (cited by [[w.x]], 91)"]) == got


def test_references_to_other_lists():
    assert B.refs_out("[[w.x]], 4 (K–J Adm. II.H.3). Statute (K–J Cong. II.J.2). See [[cal.1960-01-01.a]].") \
        == "[[w.x]], 4. See [[cal.1960-01-01.a]]."


def test_church_links_become_cards():
    assert B.church("[S. Rep. No. 94-755, Book III, 132–33 (1976)](https://e.gov/94755-iii.pdf#page=147) (Sullivan).") \
        == f"{BK}, 132–33 (Sullivan)."
    assert B.church_rows(["https://e.gov/94755-iii.pdf#page=147: 1, 2"]) == ["w.sen-church-final-report-book-iii: 1, 2"]


def test_a_document_at_a_frus_note_goes_behind_to_check():
    d = "[FRUS 1964–68, XV, doc. 91](https://history.state.gov/historicaldocuments/frus1964-68v15/d91)"
    f = lambda t, note="", date="1965-01-22": B.as_in_frus(t, note or t, date)
    assert f(f"JCSM-512-61, Jan. 22, as summarized in {d} (n.4).") == (f"{d} n.4.", ["JCSM-512-61, Jan. 22, 1965 (cited by FRUS 1964–68, XV, doc. 91 n.4)"])
    assert f(f"Jorden to Rostow, as given in {d} (para. 4; n.3).") == (f"{d} n.3 (para. 4).", ["Jorden to Rostow, Jan. 22, 1965 (cited by FRUS 1964–68, XV, doc. 91 n.3)"])
    t = f"Telegram 2750 from Bonn, Jan. 22, as told in {d} n.2."
    assert f(t, t + " To check: telegram 2750 from Bonn (cited by FRUS 1964–68, XV, doc. 91 n.2).") == (f"{d} n.2.", [])
    t = f"Fields's memorandum to Helms, Jan. 25, as told in {d} n.3 (part not declassified)."
    assert f(t, t + " To check: Fields to Helms, Jan. 25, 1965, CIA Files (cited by x).") == (f"{d} n.3 (part not declassified).", [])
    assert f('"A Story," *Star*, May 27, 1968, as printed in [114 Cong. Rec. 16,021](https://x.gov/a) (1968).') is None
