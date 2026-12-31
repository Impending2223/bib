"""A work's first citation ends with its line: the footnotes reach works.with_first_cites joined by newlines."""
from types import SimpleNamespace

from tools.bib import works


def test_a_pinpoint_ending_in_n_leaves_the_next_footnote_alone(monkeypatch):
    card = {"id": "w.a", "c": "x"}
    cat = SimpleNamespace(alias={}, get=lambda c: card if c == "w.a" else None)
    monkeypatch.setattr(works, "first_cites", lambda s: {("e", "w.a")})
    monkeypatch.setattr(works, "render", lambda c, cat=None: "A. Author, *Title* (2007)")
    monkeypatch.setattr(works, "once", lambda before, par, card: par)
    out = works.with_first_cites(SimpleNamespace(works=cat), {"id": "e"}, "[[w.b]], 126.\n[[w.a]], 534 n.\n[[w.b]], 126.")
    lines = out.split("\n")
    assert len(lines) == 3 and lines[0] == lines[2] == "[[w.b]], 126."
    assert lines[1] == f"[[w.a|{works.HEAD}]] 534 n. (2007)."


def test_nor_does_it_run_into_the_next_sentence():
    import re
    pin = re.compile(r",\s*(" + works.PIN + ")")
    assert pin.match(", 357 n. To check: a letter")[1] == "357 n"
    assert pin.match(", vol. II, ch. 3 at nn. 37–40.")[1] == "vol. II, ch. 3 at nn. 37–40"
