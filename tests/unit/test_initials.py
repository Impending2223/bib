"""Initials spelled out at their first on a page (tools/bib/initials.py)."""
import types

import pytest

from bib import firsts, initials as I


@pytest.fixture(autouse=True)
def register(monkeypatch):
    monkeypatch.setitem(I._KEPT, "rows", {"SWP": "Socialist Workers Party", "UNP": "United National Party", "AEC": "Atomic Energy Commission"})


def page(monkeypatch, *lines):
    """The lines as one page prints them, each an entry's."""
    es = [{"id": f"e{i}", "when": "x", "c": t} for i, t in enumerate(lines)]
    from bib import cjk
    monkeypatch.setattr(cjk, "page_rows", lambda s, lst: [("p", e) for e in es])
    monkeypatch.setattr(firsts, "keys", lambda s, e: tuple(I.held_line(s, e) if k == "_first_ini_c" else () for k in firsts.KINDS))
    s = types.SimpleNamespace(lists={"cal": types.SimpleNamespace(kind="calendar")})
    return [I.spell(s, e, e["c"], "_first_ini_c", set()) for e in es]


@pytest.mark.parametrize("lines, want", [
    (["An SWP leader; the SWP", "an SWP member"], ["A Socialist Workers Party (SWP) leader; the SWP", "an SWP member"]),
    (["the SWP's candidate", "the SWP's aim", "an SWP leader", "the SWP's offices"],                  # no possessive takes the parenthesis
     ["the Socialist Workers Party's candidate", "the Socialist Workers Party's aim", "a Socialist Workers Party (SWP) leader", "the SWP's offices"]),
    (["the SWP's candidate asks the SWP"], ["the Socialist Workers Party's candidate asks the Socialist Workers Party (SWP)"]),
    (["of the Socialist Workers Party: an SWP leader"], ["of the Socialist Workers Party (SWP): an SWP leader"]),
    (["the Socialist Workers Party (SWP), an SWP leader", "the SWP"], ["the Socialist Workers Party (SWP), an SWP leader", "the SWP"]),
    (["the Socialist Workers Party's offices", "the SWP"], ["the Socialist Workers Party's offices", "the Socialist Workers Party (SWP)"]),
    (["“the CP and SWP in it”", "the SWP"], ["“the CP and SWP [Socialist Workers Party] in it”", "the SWP"]),
    (["“the SWP's aim”", "the SWP"], ["“the SWP's [Socialist Workers Party's] aim”", "the SWP"]),
    (["an AEC man, a UNP man"], ["an Atomic Energy Commission (AEC) man, a United National Party (UNP) man"]),
    (["<i>SWP News</i>, the SWP-led march, NATO"], ["<i>SWP News</i>, the SWP-led march, NATO"]),
    (['<span title="SWP">an</span> SWP <b>man</b>'], ['<span title="SWP">an</span> Socialist Workers Party (SWP) <b>man</b>']),
])
def test_page(monkeypatch, lines, want):
    assert page(monkeypatch, *lines) == want


def test_parts_of_one_line(monkeypatch):
    s = types.SimpleNamespace(_first_ini_c={("a", "SWP")})
    done = set()
    assert I.spell(s, {"id": "a"}, "the SWP", "_first_ini_c", done) == "the Socialist Workers Party (SWP)"
    assert I.spell(s, {"id": "a"}, "the SWP", "_first_ini_c", done) == "the SWP"
