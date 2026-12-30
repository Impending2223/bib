"""citeform.py (the owner, Dec. 29, 2026): what is stored (words), and the claim map kept with it. A row that fails is a
change of behaviour."""
import copy

import pytest

from bib import citeform, claims

NOTES = [
    ("[[w.x]], 2014–2015.", "[[w.x]], 2014–15."),
    ("[[w.x]], 190–192, 191 n.10.", "[[w.x]], 190–92, 191 n.10."),
    ("[[w.x]], 24-25 n.105.", "[[w.x]], 24–25 n.105."),
    ("[[w.x]], 100–104.", "[[w.x]], 100–04."),
    ("[[w.x]], 98–101.", "[[w.x]], 98–101."),
    ("H.J. Res. 1; HQ 44-38861; JCSM-204-65.", None),
    # a file's, a law's or a paper's own number is no range (Dec. 30, 2026)
    ("To check: B 53-401, Bd. 358; Central Files, POL 23-8 US and DEF 12-5 PERU; WHCF, LE/FI 11-4; FCO 21-483.", None),
    ("JCS 1337-67; NIE 11-61; Special Memorandum 5-67; Public Law 86-613; S. Rept. 90-797; Job 63-289.", None),
    ("*kỷ niệm Quốc khánh 2-9*, signed.", None),
    ("USSD 1960-1963; FY 1965-70; CF 1650-61; Republicans 19-129; telegrams 963-974.",
     "USSD 1960–63; FY 1965–70; CF 1650–61; Republicans 19–129; telegrams 963–974."),
    ("[p](https://e.org/a/1234-1239.pdf), 12–13.", None),
]
LINES = [
    ("The House passes HR 4700.", "The House passes H.R. 4700."),
    ("The Senate takes up S 1046.", "The Senate takes up S. 1046."),
]


@pytest.mark.parametrize("old,new", NOTES)
def test_notes(old, new):
    got = citeform.words(old, note=True)
    assert got == (new or old)
    assert citeform.words(got, note=True) == got


@pytest.mark.parametrize("old,new", LINES)
def test_lines(old, new):
    assert citeform.words(old) == new
    assert citeform.words(new) == new


def test_entry_keeps_the_claim_map():
    line = "The House passes HR 4700. It goes to the Senate."
    e = {"id": "cal.1960-03-01.congress", "when": "Mar. 1", "date": "1960-03-01", "thread": "congress", "c": line,
         "n": "[[w.x]], 418–419.", "src": {"c": claims.chash(line), "rows": ["w.x 418–419: 1, 2"]}}
    citeform.entry(e)
    assert e["c"] == "The House passes H.R. 4700. It goes to the Senate."
    assert e["src"] == {"c": claims.chash(e["c"]), "rows": ["w.x 418–19: 1, 2"]}
    f = copy.deepcopy(e)
    assert citeform.entry(f) == e
    assert not citeform.problems(e)


def test_opening_particle():
    assert citeform.opening("de Gaulle, <i>Lettres</i>").startswith("De Gaulle")
