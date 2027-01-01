"""The records behind a cited note, by its number (footnotes.by_note, STYLE 7; the owner, Dec. 29, 2026: "I am troubled
by how frequently the records underlying the AAPD, DDF, and CPSU series don't make it into our citation block")."""
import collections
import types

import pytest

from tools.bib import footnotes


ROWS = {
    "x.cable": {"id": "x.cable", "what": "Kroll, Moscow, telegram 486, June 19, 1962", "where": "B 80, Bd. 842",
                "date": "1962-06-19", "read": False},
    "x.early": {"id": "x.early", "what": "Warsaw telegram 3, Jan. 2, 1960 (not printed)", "date": "1960-01-02"},
    "x.a": {"id": "x.a", "what": "Brown to Herter on the Cattani proposal", "date": "1962-07-01"},
    "x.b": {"id": "x.b", "what": "Schirmer, note on oil prices in Kuwait", "date": "1962-07-01"},
    "x.p": {"id": "x.p", "what": "Pravda on the party with Khrushchev in France", "date": "1962-08-24"},
}
EDGES = {"w.aapd": [("1377 n.5", "x.cable"), ("182 n.1", "x.early"), ("20 n.2a", "x.a"), ("20 n.2b", "x.b")],
         "w.prezidium-tsk-kpss-1954": [("I, 1073 n.2", "x.p")]}


@pytest.fixture
def series(monkeypatch):
    s = types.SimpleNamespace(works=types.SimpleNamespace(alias={}, fields=lambda c: {}, get=lambda c: None))
    reg = {}
    for card, es in EDGES.items():
        for at, x in es:
            page, n = at.rsplit(" n.", 1)
            reg[(card, page, n)] = ROWS[x]
    load = (ROWS, {c: [{"at": a, "of": x, "kind": "citation"} for a, x in es] for c, es in EDGES.items()}, None)
    monkeypatch.setattr(footnotes, "_REG", {"series": s, "reg": reg, "load": load})
    monkeypatch.setattr(footnotes, "_ANCHORS", {})
    monkeypatch.setattr(footnotes, "_UNREAD", {})
    monkeypatch.setattr(footnotes, "_REV", {})
    return s


def added(series, **e):
    return [t for _, t in footnotes.unread(series, dict({"id": "cal.x", "date": "1962-06-18"}, **e))[0]]


@pytest.mark.parametrize("pin, want", [
    ("no. 98, 489 n.1", [("489", 1)]),
    ("II, no. 214, 595 and n.2", [("II, 595", 2)]),
    ("I, 521–22 (stenogram), 1092 n.8", [("I, 1092", 8)]),
    ("12 nn.3–5, 7 and 9", [("12", 3), ("12", 4), ("12", 5), ("12", 7), ("12", 9)]),
    ("II, no. 186, 489 n.2 and 490 n.1", [("II, 489", 2), ("II, 490", 1)]),      # the next page is no note
    ("10 nn.3, 5, 11 & n.2", [("10", 3), ("10", 5), ("11", 2)]),
    ("489 (n.1)", [("489", 1)]), ("137–41", [])])
def test_the_notes_a_pinpoint_names(pin, want):
    assert footnotes.anchors(pin) == want


def test_a_bare_cite_of_a_note_brings_its_record(series):
    got = added(series, c="The talks open.", n="[[w.aapd]], no. 310, 1377 n.5.")
    assert got == ["Kroll, Moscow, telegram 486, June 19, 1962, B 80, Bd. 842 (cited by [[w.aapd]], 1377 n.5)"]


def test_a_cite_whose_words_name_the_record_is_enough(series):
    assert added(series, c="The talks open.", n="[[w.aapd]], no. 310, 1377 n.5 (Kroll's telegram 486 of June 19).") == []


def test_a_record_behind_to_check_is_not_given_twice(series):
    n = "[[w.aapd]], 1377 n.5. To check: Kroll's cable of June 19 (cited by [[w.aapd]], 1377 n.5)."
    assert added(series, c="The talks open.", n=n) == []


def test_a_record_older_than_the_event_is_no_source_of_it(series):
    assert added(series, date="1960-02-17", c="The accord is signed.", n="[[w.aapd]], no. 74, 182 n.1.") == []


def test_of_several_records_the_ones_that_fit(series):
    got = added(series, date="1962-06-30", c="Brown reports Cattani's proposal.", n="[[w.aapd]], 20 n.2.")
    assert len(got) == 1 and got[0].startswith("Brown to Herter")


def test_where_notes_restart_within_a_page_the_record_must_fit(series):
    n = "[[w.prezidium-tsk-kpss-1954]], I, 1073 n.2."
    assert added(series, c="The Presidium on the income tax.", n=n) == []
    assert added(series, date="1962-08-24", c="The Presidium on the income tax.", n=n) != []


def test_the_owners_tag_puts_one_off(series):
    assert added(series, c="The talks open.", n="[[w.aapd]], 1377 n.5.", tags=["x:via:x.cable"]) == []


URL = "https://history.state.gov/historicaldocuments/frus1961-63v13/d326"
FRUS = f"[FRUS 1961–63, XIII, doc. 326]({URL})"


@pytest.fixture
def frus(series):
    ROWS2 = {"x.lisbon": {"id": "x.lisbon", "what": "Embassy Lisbon, telegram 677, Mar. 27, 1961 (the demonstration)",
                          "where": "Central Files", "date": "1961-03-27", "read": False},
             "x.later": {"id": "x.later", "what": "Elbrick to Rusk, letter on the crowd, Apr. 9, 1961", "date": "1961-04-09"},
             "x.lost": {"id": "x.lost", "what": "Elbrick's notes of the crowd at the embassy, not found", "date": "1961-03-27"}}
    rows, edges, _ = footnotes._REG["load"]
    footnotes._REG["load"] = (dict(rows, **ROWS2), dict(edges, **{"w.frus1961-63v13": [
        {"at": "d326 n.4", "of": "x.lisbon", "kind": "citation"}, {"at": "d326 n.5", "of": "x.later", "kind": "citation"},
        {"at": "d326 n.6", "of": "x.lost", "kind": "citation"}]}), None)
    return series


def told(series, n, c="A crowd stones the embassy.", date="1961-03-27", **e):
    return added(series, c=c, n=n, date=date, **e)


def test_a_frus_note_cited_by_number_brings_its_record(frus):
    assert told(frus, FRUS + " n.4.") == [
        f"Embassy Lisbon, telegram 677, Mar. 27, 1961 (the demonstration), Central Files (cited by {FRUS} n.4)"]
    assert told(frus, FRUS + " (n.4, telegram 677).") != []
    assert told(frus, FRUS + ".") == []


def test_not_where_to_check_has_the_document_or_the_telegram(frus):
    assert told(frus, FRUS + " n.4. To check: the cable, Vol. II (cited by FRUS 1961–63, XIII, doc. 326 n.4).") == []
    assert told(frus, FRUS + " n.4. To check: telegram 677 from Lisbon (cited there).") == []
    assert told(frus, FRUS + " n.4. To check: a letter (cited by FRUS 1961–63, XIV, doc. 326 n.4).") != []


def test_a_frus_record_of_another_day_needs_three_words(frus):
    assert told(frus, FRUS + " n.5.") == []
    assert told(frus, FRUS + " n.5.", c="A crowd; Elbrick writes Rusk a letter.") != []


def test_a_record_the_editors_did_not_find_is_left(frus):
    assert told(frus, FRUS + " n.6.", c="Elbrick and the crowd at the embassy.") == []


def test_the_tag_puts_a_frus_record_off(frus):
    assert told(frus, FRUS + " n.4.", tags=["x:via:x.lisbon"]) == []
