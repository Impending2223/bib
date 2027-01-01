"""Sources tied to no sentence beside others that are (the owner, Dec. 30, 2026): claims.py, STYLE 12; cuts.py, STYLE 13;
footnotes.py, STYLE 14; patchcheck.py, STYLE 24."""
import types

import pytest

from bib import addops, claims, cuts, footnotes, merge, patchcheck, store


def entry(c, n, rows=None, **more):
    e = store.normalize_entry(dict({"id": "cal.1960-03-02.x", "date": "1960-03-02", "thread": "x", "c": c, "n": n}, **more))
    if rows:
        e["src"] = {"c": claims.chash(e["c"]), "rows": rows}
    return e


ONE = "Dulles briefs Nixon on Cuba; King's memorandum is used."
NOTE = "[[w.a]], III, 57 (the briefing). [[w.b]], 12."


def through(e, kind, body):
    """An op applied as the merge applies it (addops.make_op)."""
    sec = type("Sec", (), {})()
    sec.entries = [e]
    series = types.SimpleNamespace(get=lambda i: (None, sec, sec.entries[0]))
    rep = merge.Report()
    addops.make_op(kind)(series, dict(body, id=e["id"]), "t", rep, set())
    assert not rep.errors, rep.lines
    return sec.entries[0]


def test_a_sentence_added_ties_the_older_sources_to_the_older_sentence():
    assert claims.mechanical(entry(ONE, NOTE))["rows"] == ["w.a III, 57: ?", "w.b 12: all"]
    new = through(entry(ONE, NOTE), "add-words", {"words": "Nixon asks for more.", "item": "[[w.c]], 9"})
    assert store.stored_form(new)["c"] == ONE + "{1} Nixon asks for more.{2}"
    assert new["src"]["rows"] == ["w.a III, 57: 1", "w.b 12: 1", "w.c 9: 2"] and not claims.untied(new)


def test_a_line_of_two_sentences_is_not_guessed():
    two = "Dulles briefs Nixon on Cuba. King's memorandum is used."
    new = through(entry(two, NOTE), "add-words", {"words": "Nixon asks for more.", "item": "[[w.c]], 9"})
    assert claims.untied(new) == ["w.a III, 57: ?"]
    said = claims.untied_new(entry(two, NOTE), new)
    assert "'w.a III, 57'" in said and "on:" in said
    named = through(new, "src", {"row": "w.a III, 57", "on": "Dulles briefs Nixon on Cuba."})
    assert not claims.untied(named) and claims.untied_new(entry(two, NOTE), named) is None


def test_a_source_added_with_no_words_named_is_refused_and_the_old_ones_are_not():
    e = entry("One.{1} Two.{2}", "[[w.a]], 5. [[w.b]], 6 (the vote).", ["w.a 5: 1", "w.b 6: ?"])
    assert claims.untied_new(e, dict(e, tags=["todo"])) is None
    new = through(e, "cite", {"item": "[[w.c]], 9 (the count)"})
    assert claims.untied(new) == ["w.b 6: ?", "w.c 9: ?"]
    assert "'w.c 9' is tied to none" in claims.untied_new(e, new)
    assert claims.untied_new(None, e) is not None                 # an added entry too


@pytest.mark.parametrize("rows", [["w.a 5: 1, 2", "w.b 6: 2"], ["w.b 6: ?"], ["w.a 5: date", "w.b 6: ?"], ["via w.a 5 n.1: ?", "w.a 5: 1"],
                                  ["w.b 6: ?", "w.b 6: 1"]])
def test_what_is_not_counted(rows):
    assert claims.untied(entry("One.{1} Two.{2}", "[[w.a]], 5. [[w.b]], 6 (the vote).", rows)) == []


def test_a_map_in_letters_counts_and_a_patch_answers_only_for_its_own():
    e = entry("One. Two.", "[[w.a]], 5. [[w.b]], 6 (the vote).", ["w.a 5: B", "w.b 6: ?"])
    assert claims.untied(e) == ["w.b 6: ?"]
    new = through(e, "add-words", {"words": "Three.", "item": "[[w.c]], 9"})
    assert claims.untied(new) == ["w.b 6: ?"] and claims.untied_new(e, new) is None


def test_an_edit_that_adds_a_sentence_keeps_the_older_sources_with_the_older():
    old = entry(ONE, NOTE, ["w.a III, 57: ?", "w.b 12: all"])
    new = store.normalize_entry(dict(old, c=ONE + "{1} Nixon asks for more.{2}"))
    new["src"] = {"c": claims.chash(new["c"]), "rows": list(old["src"]["rows"])}
    assert cuts.settle(old, new, whole=True)["src"]["rows"] == ["w.a III, 57: 1", "w.b 12: 1"]
    assert cuts.settle(old, new)["src"]["rows"] == ["w.a III, 57: 1", "w.b 12: all"]      # its own map given: as written
    changed = store.normalize_entry(dict(new, c="Dulles tells Nixon of Cuba.{1} Nixon asks for more.{2}"))
    assert cuts.settle(old, changed, whole=True) is changed       # the older words no longer stand


def test_the_ceiling(monkeypatch):
    monkeypatch.setattr(claims, "ceiling", lambda: None)
    assert claims.over(9) is None                                 # a tree that keeps none
    monkeypatch.setattr(claims, "ceiling", lambda: {"untied": 3})
    assert claims.over(3) is None and "4 entries" in claims.over(4)
    import collections
    parts = [([], collections.Counter(untied=2), []), ([], collections.Counter(untied=2), [])]
    assert [m for _, m in claims.tally(parts)[0]] == [claims.over(4)]


def built(e, monkeypatch):
    monkeypatch.setattr(footnotes, "with_unread", lambda s, e, n: n)
    monkeypatch.setattr(footnotes, "_in_order", lambda s, cites: cites)
    monkeypatch.setattr(footnotes, "_load", lambda s: ({}, {}))
    monkeypatch.setattr(footnotes, "_register", lambda s: {})
    return footnotes.build(None, e)


def test_an_untied_source_prints_apart_and_not_as_the_last_sentences(monkeypatch):
    e = entry("One.{1} Two.{2}", "[[w.a]], 5. [[w.c]], 9. [[w.b]], 6 (the vote). The hour from Lang. Lang drafted it. Names: Lang.",
              ["w.a 5: 1", "w.c 9: 2", "w.b 6: ?"])
    groups, notes, rest = built(e, monkeypatch)
    assert groups == [(0, 1), (1, 2)]
    assert notes == ["[[w.a]], 5.", "[[w.c]], 9.", footnotes.UNTIED + "[[w.b]], 6 (the vote)."]
    assert rest == "The hour from Lang. Lang drafted it. Names: Lang."
    html = footnotes.notes_html(notes, "e", lambda t: t)
    assert html.count("<li id=") == 2 and '<li class="fu">Not yet matched' in html


def test_the_one_sentence_with_a_source_keeps_its_mark(monkeypatch):
    e = entry("One.{1} Two.{2}", "[[w.a]], 5. [[w.b]], 6 (the vote).", ["w.a 5: 1", "w.b 6: ?"])
    assert built(e, monkeypatch)[:2] == ([(0, 1)], ["[[w.a]], 5.", footnotes.UNTIED + "[[w.b]], 6 (the vote)."])
    e = entry("One.{1} Two.{2}", "[[w.a]], 5. [[w.b]], 6 (the vote).", ["w.a 5: 1, 2", "w.b 6: ?"])
    assert built(e, monkeypatch) is None                          # one source for the whole line: one block (STYLE 2)


def test_the_rest_of_a_cite_is_not_left_alone():
    note = "[[w.a]], 5 (the vote); 729 n.a. The hour: noon. [[w.b]], 6 (the count); he gives 82. To check: Lang."
    e = entry("One.{1} Two.{2}", note, ["w.a 5: 1", "w.b 6: ?"])
    d = lambda t: dict(kind="text", key=t, pin="", paren="", text=t)
    loose, rest = footnotes._tail(e, [d("[[w.b]], 6 (the count)"), d("he gives 82")])
    assert [x["text"] for x in loose] == ["[[w.b]], 6 (the count); he gives 82"]
    loose, rest = footnotes._tail(e, [d("729 n.a"), d("The hour: noon")])
    assert [x["text"] for x in loose] == ["[[w.a]], 5 (the vote); 729 n.a"]
    assert rest[0] == "The hour: noon."


def test_a_laws_cite_ends_the_nearest_footnote(monkeypatch):
    """footnotes.py, STYLE 15: one sentence a law, last in the footnote whose mark first follows the line's words."""
    from bib import publaw
    monkeypatch.setattr(publaw, "url", lambda pl: f"https://x/{pl}")
    monkeypatch.setattr(publaw, "stat", lambda pl, sec=None: f"[1 Stat. 1](https://x/{pl})")
    monkeypatch.setattr(publaw, "cite", lambda pl, sec=None: f"Pub. L. No. {pl}")
    laws = {"86-1": "P.L. 86-1", "83-480": "PL 480"}

    def notes(line, rows, note="[[w.a]], 5. [[w.b]], 6.", laws=laws):
        return built(entry(line, note, rows) | {"us_laws": laws}, monkeypatch)[:2]
    A, B, L1, L2 = "[[w.a]], 5.", "[[w.b]], 6.", '"P.L. 86-1": Pub. L. No. 86-1.', '"PL 480": Pub. L. No. 83-480.'
    assert notes("P.L. 86-1 passed.{1} More PL 480 wheat.{2}", ["w.a 5: 1", "w.b 6: 2"]) == ([(0, 1), (1, 2)], [f"{A} {L1}", f"{B} {L2}"])
    # a sentence with no source: the next mark's; and after the last mark, the last
    assert notes("P.L. 86-1 passed.{1} More PL 480 wheat.{2} So it goes.{3} Yes.{4}", ["w.a 5: 1", "w.b 6: 3"])[1] == [f"{A} {L1}", f"{B} {L2}"]
    assert notes("One.{1} P.L. 86-1 passed.{2} More PL 480 wheat.{3}", ["w.a 5: 1", "w.b 6: 2"])[1] == [A, f"{B} {L1} {L2}"]
    # the two sentences of one footnote stay one footnote; a law is a footnote of its own only where the map gives it alone
    assert notes("One.{1} P.L. 86-1 passed.{2} Three.{3}", ["w.a 5: 1, 2", "w.b 6: 3"], laws={"86-1": "P.L. 86-1"}) == \
        ([(1, 1), (2, 2)], [f"{A} {L1}", B])
    assert notes("One.{1} P.L. 86-1 passed.{2} Three.{3}", ["w.a 5: 1", "https://x/86-1: 2", "w.b 6: 3"], laws={"86-1": "P.L. 86-1"}) == \
        ([(0, 1), (1, 2), (2, 3)], [A, L1, B])


def _parts(e):
    """Per sentence, the sources the map ties to it."""
    order = cuts.every(e)
    rows = [r.rpartition(": ") for r in e["src"]["rows"]]
    return [[k.split()[0] for k, _, spec in rows if n in spec.split(", ")] for n in order]


def test_the_ties_go_in_the_patch():
    """The guide's own example (notes/guide/changing.md)."""
    e = entry("Dulles briefs Nixon on Cuba. King's memorandum is used.", "[[w.a]], III, 57 (the briefing). [[w.b]], 12 (the use).")
    new = through(e, "add-words", {"words": "Nixon asks for more.", "item": "[[w.c]], 9"})
    assert claims.untied(new) == ["w.a III, 57: ?", "w.b 12: ?"]
    for on in ("Dulles briefs Nixon on Cuba.", "Nixon asks for more."):
        new = through(new, "src", {"row": "w.a III, 57", "on": on})
    new = through(new, "src", {"rows": ["w.b 12: all"]})
    assert not any(r.endswith("?") for r in new["src"]["rows"]) and claims.untied_new(e, new) is None
    said = {r.rpartition(": ")[0]: [k in p for p in _parts(new)] for r in new["src"]["rows"]
            for k in [r.split()[0]]}
    assert said == {"w.a III, 57": [True, False, True], "w.b 12": [True, True, True], "w.c 9": [False, False, True]}
