"""tools/threads/domestic_sheets.py: which entries go on a sheet, and what an answer does to an entry's threads."""
import pytest

from tools.threads import domestic_sheets as d

T = "domestic-intelligence"


@pytest.mark.parametrize("was,codes,now", [
    (["king", "intelligence"], ["W"], ["king", T + "-wiretaps"]),                         # the target's thread stays first
    (["intelligence", "students"], ["C"], [T + "-counterintelligence", "students"]),       # and the new one first where none is
    (["intelligence"], ["W", "B"], [T + "-wiretaps", T + "-break-ins"]),
    (["antisubversion", "intelligence"], ["D"], [T]),
    (["antisubversion", "congress"], ["A", "F"], ["antisubversion", "congress", T + "-informants"]),
    (["antisubversion", "congress"], ["F", "A"], [T + "-informants", "congress", "antisubversion"]),
    (["intelligence", "cuba"], ["I"], ["intelligence", "cuba"]),
    (["crime-and-hijacking-maheu", "intelligence"], [], ["crime-and-hijacking-maheu"]),
    (["black-nationalism"], ["F"], ["black-nationalism", T + "-informants"]),
    (["intelligence"], [], None),                                                         # nothing would be left: it stands
])
def test_rethread(was, codes, now):
    assert d.rethread(was, codes) == now


@pytest.mark.parametrize("threads,line,note,out", [
    (["intelligence"], "Hoover approves the letter.", "", True),
    (["intelligence", "congo"], "The station pays Mobutu.", "", False),
    (["intelligence", "students"], "A leaflet.", "", True),
    (["king"], "The FBI's tap on Levison.", "", True),
    (["king"], "King preaches at Ebenezer.", "", False),
    (["steel"], "A tap on a reporter by the FBI.", "", False),
])
def test_picked(threads, line, note, out):
    assert d.picked(threads, line, note) is out


def test_chapter():
    assert d.chapter("[[w.sen-church-final-report-book-iii]], 312.") == "W"
    assert d.chapter("[[w.sen-church-final-report-book-iii]], 571 n.") == "M"
    assert d.chapter("[[w.branch-parting-the-waters]], 312.") == ""
