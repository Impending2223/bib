"""tools/daybook/frus_beside.py: each document of a copy with the lines a patch tells from it."""
from tools.daybook import frus_beside

URL = "https://history.state.gov/historicaldocuments/"
TEXT = ("=== FRUS 1961–63, I, doc. 1 (1961-11-03) " + URL + "frus1961-63v01/d1\nThe first.\n"
        "-- persons, by FRUS's editors --\nball-george-w\n\n"
        "=== FRUS 1961–63, I, doc. 12 (1961-11-03) " + URL + "frus1961-63v01/d12\nThe second.\n")


def test_documents():
    assert [(a, "ball" in t) for a, t in frus_beside.documents(TEXT)] == [
        ("frus1961-63v01/d1", False), ("frus1961-63v01/d12", False)]


def test_lines():
    op = {"add": {"entry": {"id": "cal.x", "when": "Nov. 3", "c": "A line.", "n": "[FRUS](%sfrus1961-63v01/d12)" % URL,
                            "tags": ["name:ball-george-w"]}}}
    assert frus_beside.cites(op, "frus1961-63v01/d12")
    assert not frus_beside.cites(op, "frus1961-63v01/d1")
    out = frus_beside.lines_of(op)
    assert "c: A line." in out and "name:" not in out
