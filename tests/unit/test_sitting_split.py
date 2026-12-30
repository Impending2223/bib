"""tools/sittings/split.py: a sitting's line, claim map and cuts divided as a spec says."""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "tools", "sittings"))
import split  # noqa: E402

LINE = 'The Council.{1} Gates: it doubts the idea; much is needed;{2} McCone: the other view holds for now.{3}'
NOTE = '[[w.a]], 1; [[w.b]], 2. See [[cal.x]]. Names: Gates, McCone.'


def entry():
    from bib import claims, cuts
    plain, at = cuts.strip(LINE)
    return {"id": "cal.1960-01-12.testing", "c": plain, "cuts": at, "n": NOTE,
            "src": {"c": claims.chash(plain), "rows": ["w.a 1: 1", "w.b 2: 2, 3"]}}


def tokens(n):
    return ["Gates", "McCone"]


def test_words_maps_and_cites_go_with_their_parts():
    from bib import claims
    spec = {"line": ["1", "Gates and McCone speak (below)."], "parts": [{"u": ["2"], "t": ["testing"]}, {"u": ["3"], "t": ["testing"]}]}
    new, parts = split.plan(entry(), spec, tokens)
    assert new["c"] == "The Council.{1} Gates and McCone speak (below).{4}"
    assert [p["c"] for p in parts] == ["Gates: it doubts the idea; much is needed.{2}",
                                       "McCone: the other view holds for now.{3}"]
    assert new["src"]["rows"] == ["w.a 1: 1"]
    assert parts[0]["src"]["rows"] == ["w.b 2: 2"] and parts[1]["src"]["rows"] == ["w.b 2: 3"]
    assert "[[w.b]]" not in new["n"] and all("[[w.b]], 2" in p["n"] for p in parts)
    assert parts[0]["src"]["c"] == claims.chash("Gates: it doubts the idea; much is needed.")


def test_a_divided_unit_and_an_item_named_whole():
    assert split.drop_item("[[w.a]], III, 29–30 (x); [[w.a]], III, 29.", "[[w.a]], III, 29") == \
        "[[w.a]], III, 29–30 (x)."
    units = split.units_of(LINE, {"2": ["much is"]})
    assert [u[0] for u in units] == ["1", "2.1", "2.2", "3"]


def test_every_unit_once():
    spec = {"line": ["1"], "parts": [{"u": ["2"], "t": ["testing"]}]}
    try:
        split.plan(entry(), spec, tokens)
    except ValueError as err:
        assert "units not each once" in str(err)
    else:
        raise AssertionError("a unit dropped without a word")
