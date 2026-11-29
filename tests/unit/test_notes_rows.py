"""tools/notes/rows.py: a month's rows for the comprehensive notes pass, and the name tags its cites call for (its STYLE)."""
import importlib.util
import os

import pytest

_PATH = os.path.join(os.path.dirname(__file__), "..", "..", "tools", "notes", "rows.py")
_spec = importlib.util.spec_from_file_location("notes_rows", _PATH)
rows = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(rows)


def _e(id_, date, thread, c, n="", tags=(), **kw):
    return dict(id=id_, date=date, thread=thread, c=c, n=n, tags=list(tags), **kw)


# --- the parentheticals (STYLE 2, 3) ---

def test_a_cites_parenthetical_with_its_head():
    n = ("[[w.deng-xiaoping-nianpu-1904]], III, 1528 (Feb. 11, 1960; morning; Deng leaves Conghua for Guangzhou); "
         "[FRUS 1958–60, VI, doc. 425](https://history.state.gov/x/d425) (Dulles to the NSC, Jan. 21: the exhibition). "
         "To check: [[w.z]] (cited by [[w.y]], 44 n.3: four words or more here).")
    got = rows.parentheticals(n)
    assert [(h, p) for h, p, _ in got] == [
        ("w.deng-xiaoping-nianpu-1904, III, 1528", "Feb. 11, 1960; morning; Deng leaves Conghua for Guangzhou"),
        ("FRUS 1958–60, VI, doc. 425", "Dulles to the NSC, Jan. 21: the exhibition")]
    assert got[0][2] == "w.deng-xiaoping-nianpu-1904" and got[1][2] is None


def test_a_link_address_is_no_parenthetical():
    assert rows.parentheticals("[*New York Times*, July 3, 1960](https://example.com/a), at 15.") == []


def test_a_witness_part_is_no_substance():
    assert rows.substance("the same missile figures; cited by [[w.x]], 351 n.142") == "the same missile figures"
    assert rows.substance("cited by [[w.meier-core]], 104 n.7") == ""


@pytest.mark.parametrize("p, ok", [
    ("Deng leaves Conghua for Guangzhou", True),
    ("the roll-call vote", False),                   # three words
    ("Sorensen gives Oct. 20, the day", False),       # a variant
    ("the Times dates it the 21st", False),
])
def test_four_words_and_no_variant(p, ok):
    assert rows.qualifies(p) is ok


# --- the words the line lacks (STYLE 4) ---

def test_the_runs_the_line_lacks_are_bracketed():
    line = "Yang Shangkun by car from Conghua back to Guangzhou, 7 a.m."
    assert rows.mark("Feb. 11, 1960; morning; Deng leaves Conghua for Guangzhou; Yang Shangkun not named", line) == \
        "Feb. 11, 1960; [morning]; [Deng leaves] Conghua for Guangzhou; Yang Shangkun not [named]"


def test_a_small_word_joins_a_run_but_never_ends_one():
    assert rows.mark("Zhu De and Chen Yi on the rostrum", "The parade; Yang attends.") == "[Zhu De and Chen Yi on the rostrum]"
    assert rows.mark("the rostrum of the parade", "The parade.") == "the [rostrum] of the parade"


def test_plurals_numbers_and_characters():
    line = "The teams march, 1,200 men; 杨尚昆 attends."
    assert rows.mark("1200 men in three teams; 杨尚昆 and 朱德", line) == "1200 men in [three] teams; 杨尚昆 and [朱德]"


def test_the_sources_own_brackets_are_shown_apart():
    assert rows.mark('Mikoyan: "[Fidel] is a revolutionary"', "Mikoyan reports.") == 'Mikoyan: "⟨[Fidel]⟩ is a [revolutionary]"'


def test_a_row_and_none():
    e = _e("cal.1960-02-11.x", "1960-02-11", "china-leadership", "Yang{1} by car to Guangzhou.",
           "[[w.a]], 12 (Deng leaves Conghua for Guangzhou); [[w.b]], 3 (the vote).")
    r = rows.row(e, {"cal.1960-02-11.x"})
    assert r == ["cal.1960-02-11.x", "1960-02-11", "china-leadership", "read", "Yang by car to Guangzhou.",
                 "w.a, 12: ([Deng leaves Conghua] for Guangzhou)"]
    assert rows.row(dict(e, n="[[w.b]], 3 (the vote). [[w.c]], 4 (gives Feb. 12, not the 11th)."), set()) is None
    assert rows.row(dict(e, date="1960-02", at="after the plenum"), set())[1] == "1960-02 (after the plenum)"


# --- persons (STYLE 5, 6) ---

def _index():
    cal = [
        _e("cal.1960-02-01.a", "1960-02-01", "china-leadership", "x", tags=["name:deng-xiaoping", "name:chen-yi"]),
        _e("cal.1960-03-01.a", "1960-03-01", "china-leadership", "x", tags=["name:deng-xiaoping", "name:zhu-de"]),
        _e("cal.1960-02-15.b", "1960-02-15", "china-leadership", "x", tags=["name:chen-yun"]),
        _e("cal.1965-01-01.c", "1965-01-01", "china-leadership", "x", tags=["name:deng-tuo"]),
        _e("cal.1960-02-02.d", "1960-02-02", "china-famine", "x", tags=["name:wang-congwu"]),
        _e("cal.1960-09-01.e", "1960-09-01", "china-famine", "x", tags=["name:peng-zhen"]),
        _e("cal.1960-02-01.f", "1960-02-01", "cuba", "x", tags=["name:dulles-allen-w", "name:herter-christian-a"]),
        _e("cal.1960-07-01.g", "1960-07-01", "soviet-union", "x", tags=["name:lumumba-patrice"]),
    ]
    return rows.Index(cal)


def test_full_names_surnames_and_chinese_surnames():
    ix = _index()
    got = ix.persons("Deng leaves Conghua; Chen Yi with Zhu De; Herter at the airport")
    assert [(f, sorted(k), w) for f, k, w in got] == [
        ("Deng", ["deng-tuo", "deng-xiaoping"], None), ("Chen Yi", ["chen-yi"], None), ("Zhu De", ["zhu-de"], None),
        ("Herter", ["herter-christian-a"], None)]


@pytest.mark.parametrize("p, why", [
    ("the university, later named for Lumumba, opens", "a thing named for him"),
    ("Feb. 11; Deng leaves; Chen Yi not named", "the source does not name him"),
    ("Wang Bingxiang's report, quoted", "part of another name"),
    ("Deng Xiaoping's speech of July 8, 1963, in the record", "in an account of another year"),
])
def test_what_is_left(p, why):
    got = [w for f, k, w in _index().persons(p, "1960") if w]
    assert got == [why]


def test_a_documents_heading_names_no_one():
    assert _index().persons("Dulles to Herter, Jan. 21: the exhibition to move, Mikoyan to open it") == []


def test_one_person_on_the_day_and_thread_is_tagged():
    ix = _index()
    e = _e("cal.1960-02-11.x", "1960-02-11", "china-leadership", "Yang by car.",
           "[[w.a]], 12 (Deng leaves Conghua for Guangzhou with Chen); [[w.b]], 3 (Chen Yi and Zhu De are there).")
    add, left = rows.names_for(ix, e)
    assert add == ["name:deng-xiaoping", "name:chen-yi", "name:zhu-de"]     # Deng Tuo's thread span is 1965
    assert left == [("Chen", ["chen-yi", "chen-yun"], "several on the day and thread")]


def test_already_tagged_and_the_window():
    ix = _index()
    e = _e("cal.1960-02-11.y", "1960-02-11", "china-famine", "The famine.",
           "[[w.a]], 12 (Peng Zhen and Deng Xiaoping hear the reports).", tags=["name:deng-xiaoping"])
    add, left = rows.names_for(ix, e)
    assert add == ["name:peng-zhen"] and left == []       # Peng Zhen's famine entries begin in September: within a year
    e = dict(e, thread="cuba", tags=[])
    assert rows.names_for(ix, e) == ([], [("Peng Zhen", ["peng-zhen"], "none on the day and thread"),
                                          ("Deng Xiaoping", ["deng-xiaoping"], "none on the day and thread")])


# --- the month, on the fixture ---

def test_the_month_on_the_fixture(tmp_path):
    from bib import store
    for d in ("notes/notes-pass", "inbox"):
        (tmp_path / d).mkdir(parents=True)
    counts, (rows_path, patch_path, un_path) = rows.run(store.Series(), "1961-04", str(tmp_path), "2026-11-29")
    assert counts["entries"] > 0 and 0 < counts["rows"] <= counts["entries"]
    lines = open(rows_path, encoding="utf-8").read().splitlines()
    assert lines[0].startswith("id\tday\tthread\told\tline") and len(lines) == counts["rows"] + 1
    assert all(r.split("\t")[1].startswith("1961-04") for r in lines[1:])
    patch = store.load_yaml(patch_path)
    assert patch["patch"] == "2026-11-29-notes-names-1961-04"
    assert sum(len(o["names"]["tags"]) for o in patch["ops"] or []) == counts["tags added"]
    assert len(open(un_path, encoding="utf-8").read().splitlines()) == counts["names unmatched"] + 1
