"""claims.py, STYLE 10, and vis.py, STYLE 1: "Made public:" by part (C28; ruling 79 (2); the queue's "Made public by
part", Dec. 16, 2026). A row of the stored map that opens "Made public" ties the note's "Made public:" to parts of the
line, so the visibility gives each part its own date; it is no source. The fixture has no sources/polities.yaml or
provenance.yaml: the tests give their own, as test_vis_local.py does.
"""
import copy

import pytest

from bib import addops, claims, cuts, vis

POLS = {"polities": {"us": {"name": "United States", "tag": "US", "top": True},
                     "prc": {"name": "China (the People's Republic)", "tag": "PRC", "top": True}},
        "names": {}, "places": {}, "threads": {}}
PROV = {"series": [], "frus_volumes": {}, "frus_parties": {}, "publishers": {}, "works": {}}


@pytest.fixture(autouse=True)
def registry(monkeypatch):
    monkeypatch.setattr(vis, "polities", lambda: POLS)
    monkeypatch.setattr(vis, "registry", lambda: PROV)


LINE = "Mao receives the Red Guards at Tiananmen.{1} He tells Chen Yun to rest.{2}"
URL = "https://example.org/rmrb/1966-09-16"


def entry(n, rows=None, line=LINE):
    c, ks = cuts.strip(line)
    e = {"id": "cal.1966-09-15.china", "date": "1966-09-15", "thread": "china", "c": c, "n": n,
         "tags": ["polity:prc", "polity:us"]}
    if ks:
        e["cuts"] = ks
    if rows is not None:
        e["src"] = {"c": claims.chash(c), "rows": rows}
    return e


NOTE = (f"[Renmin ribao, Sept. 16, 1966]({URL}). "
        "Made public (the word to Chen Yun): [[w.b]] (1997).")


# ---------------------------------------------------------------- the note's items

ITEMS = [
    ("label in parentheses", "Made public (the word to Chen Yun): [[w.b]] (1997).",
     [(0, "the word to Chen Yun", "[[w.b]] (1997)")]),
    ("a colon and a semicolon inside the label",
     "Made public (the parts done in private: the planning; the rest): [[w.b]] (1997).",
     [(0, "the parts done in private: the planning; the rest", "[[w.b]] (1997)")]),
    ("a label after a comma", "Made public, the telegram: [[w.b]] (1997).", [(0, "the telegram", "[[w.b]] (1997)")]),
    ("items, a semicolon inside a parenthesis kept whole",
     "Made public: in China, *Xin Beida*, June 28, 1967 (a Red Guard tabloid; suppressed from 1968); "
     "elsewhere, [[w.y]] (2002).",
     [(0, None, "in China, *Xin Beida*, June 28, 1967 (a Red Guard tabloid; suppressed from 1968)"),
      (0, None, "elsewhere, [[w.y]] (2002)")]),
    ("two sentences", "[[w.a]], 4. Made public: [[w.b]] (1994). Made public (the talk): [[w.c]] (2001).",
     [(0, None, "[[w.b]] (1994)"), (1, "the talk", "[[w.c]] (2001)")]),
    ("none", "[[w.a]], 4. Check: the day.", []),
]


@pytest.mark.parametrize("name,n,want", ITEMS, ids=[x[0] for x in ITEMS])
def test_public_items(name, n, want):
    assert claims.public_items(n) == want


ROWS = [
    ("Made public (the word to Chen Yun): 2", ("public", "the word to Chen Yun", None, None, "2")),
    ("Made public (the parts done in private: the planning): 1, 2",
     ("public", "the parts done in private: the planning", None, None, "1, 2")),
    ("Made public: Mao's words on factions: 3", ("public", None, "Mao's words on factions", None, "3")),
    ("Made public: B", ("public", None, None, None, "B")),
    ("w.a 4: 1", ("card", "w.a", "4", None, "1")),
]


@pytest.mark.parametrize("row,want", ROWS)
def test_parse_row(row, want):
    assert claims.parse_row(row) == want


# ---------------------------------------------------------------- the ties

def test_untied_is_whole_line():
    e = entry(NOTE, [f"{URL}: 1, 2"])
    assert claims.public_units(e) == [None]
    assert claims.public_untied(e)


def test_tied_by_label():
    e = entry(NOTE, [f"{URL}: 1, 2", "Made public (the word to Chen Yun): 2"])
    assert claims.public_units(e) == [{"B"}]
    assert not claims.public_untied(e)
    assert claims.public_problems(e) == []


def test_resolve_leaves_the_row_out():
    e = entry(NOTE, [f"{URL}: 1, 2", "Made public (the word to Chen Yun): 2"])
    assert [r[0] for r in claims.resolve(e)] == [f"{URL}: 1, 2"]


MULTI = ("[[w.a]], 4. Made public: Mao's words on factions, 1994 ([[w.z]], 471); the new Politburo, 1997 "
         "([[w.m]], III, 462–64).")


def test_items_and_precedence():
    e = entry(MULTI, ["w.a 4: 1, 2", "Made public: Mao's words: 2", "Made public: 1"])
    assert claims.public_units(e) == [{"B"}, {"A"}]          # the item's own row, else the bare row


def test_several_years_untied():
    assert claims.public_untied(entry(MULTI, ["w.a 4: 1, 2"]))
    by_country = "[[w.a]], 4. Made public: in China, *Xin Beida*, June 28, 1967; elsewhere, [[w.y]] (2002)."
    assert not claims.public_untied(entry(by_country, ["w.a 4: 1, 2"]))
    assert not claims.public_untied(entry("[[w.a]], 4. Made public: [[w.b]] (1997).", ["w.a 4: 1, 2"]))


PROBLEMS = [
    ("no such label", ["Made public (the talk): 2"], "names no sentence labelled (the talk)"),
    ("no such item", ["Made public: the vote: 2"], "names no item opening 'the vote'"),
    ("no such part", ["Made public (the word): 7"], "names a part the line does not have"),
    ("a field", ["Made public (the word): time"], "to `?` or a field"),
    ("unmapped", ["Made public (the word): ?"], "to `?` or a field"),
]


@pytest.mark.parametrize("name,rows,want", PROBLEMS, ids=[x[0] for x in PROBLEMS])
def test_public_problems(name, rows, want):
    e = entry(NOTE, [f"{URL}: 1, 2"] + rows)
    e["time"] = "15:00"
    got = claims.public_problems(e)
    assert len(got) == 1 and want in got[0], got


def test_two_items_open_alike():
    n = "Made public: Mao's words on factions, 1994 ([[w.z]], 4); Mao's words on practice, 2011 ([[w.q]], 5)."
    got = claims.public_problems(entry(n, ["Made public: Mao's words: 2"]))
    assert len(got) == 1 and "more than one" in got[0]


# ---------------------------------------------------------------- the visibility, unit by unit

def by_unit(e):
    return {cl["unit"]: cl for cl in vis.compute(None, None, e)}


def test_vis_by_part():
    cls = by_unit(entry(NOTE, [f"{URL}: 1, 2", "Made public (the word to Chen Yun): 2"]))
    assert [w["label"] for w in cls["A"]["witnesses"] if w["basis"] == "made public"] == []
    assert [w["label"] for w in cls["B"]["witnesses"] if w["basis"] == "made public"] == ["Made public: [[w.b]] (1997)"]


def test_vis_untied_every_unit():
    cls = by_unit(entry(NOTE, [f"{URL}: 1, 2"]))
    for u in ("A", "B"):
        assert [w["label"] for w in cls[u]["witnesses"] if w["basis"] == "made public"] == ["Made public: [[w.b]] (1997)"]


def test_vis_unmapped_takes_all():
    cls = vis.compute(None, None, entry(NOTE, ["Made public (the word to Chen Yun): 2"]))
    assert [c["unit"] for c in cls] == ["all"]
    assert [w["label"] for w in cls[0]["witnesses"] if w["basis"] == "made public"] == ["Made public: [[w.b]] (1997)"]


# ---------------------------------------------------------------- the patch op and the cuts

def test_src_op_with_on():
    e = entry(NOTE, line="Mao receives the Red Guards at Tiananmen. He tells Chen Yun to rest.")
    new, err = addops.src(e, {"id": e["id"], "row": "Made public (the word to Chen Yun)", "on": "He tells Chen Yun to rest."})
    assert err is None
    assert new["src"]["rows"] == [f"{URL}: 2, 3", "Made public (the word to Chen Yun): 3"]   # the line cut in two
    assert claims.public_units(new) == [{"B"}]


def test_a_part_cut_in_two_keeps_the_tie():
    e = entry(NOTE, [f"{URL}: 1, 2", "Made public (the word to Chen Yun): 1"],
              line="Mao receives the Red Guards; he tells Chen Yun to rest.{1}")
    new, nums = cuts.name(copy.deepcopy(e), 1, 1)
    assert nums == ["3"]
    assert "Made public (the word to Chen Yun): 2, 3" in new["src"]["rows"]
    assert claims.public_units(new) == [{"A", "B"}]
