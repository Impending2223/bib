"""The source in parentheses of a *Cankao xiaoxi* or FBIS cite (C25; claims.py, STYLE 11), and patch-check's two
warnings, [cankao-source] and [names-source] (C25, C27; patchcheck.py, STYLE 20 and 21). The patch tests are on the
fixture (April 1961), its cards joined by a few of the test's own."""
import pytest

from bib import addops, claims, notemerge, patchcheck, store

U = "https://cn.govopendata.com/cankaoxiaoxi/1960/01/06/2/"
C = "Rusk meets Macmillan. They speak of Laos."
CX = "[[w.cankao-xiaoxi]], Jan. 6, 1960, 2"                     # no link
CL = f"[[w.cankao-xiaoxi]], [Jan. 6, 1960, 2]({U})"             # the page linked
CT = f'"Ying shouxiang" 英首相 ("The Premier; a talk"), {CL}'     # the item's title first


def rows(n, c=C):
    return (claims.mechanical({"c": c, "n": n}) or {}).get("rows")


SOURCES = ["AFP", "UPI, Washington, Jan. 18", "Kyodo, Tokyo, Jan. 20", "UPI and AP", "Hanoi VNA", "Radio Hanoi",
           "Vientiane radio", "Vientiane, Laotian Home Service, in Laotian, Jan. 11", "Middle East News Agency",
           "the *National Guardian* of Jan. 11", "London *Times*", "*Dagong bao* 大公报 (*Ta Kung Pao*)",
           "*Dawn, and Dusk*, Jan. 4, 1960", "Voice of America", "source not given", "Source not given"]
LIMITS = ["the meeting", "the plan", "Dodd's statement", "UPI: the meeting", "AFP's report of the talks",
          "UPI, Washington, Jan. 18: the official speaks \"today\"", "Washington", "the service, with Nixon",
          "Radio Address", "Press Conference", "Kyodo; the page has the 14th", "cited by [[w.x]], 3", "the *Times* gives six"]


@pytest.mark.parametrize("text", SOURCES)
def test_a_source(text):
    assert claims.is_source(text)


@pytest.mark.parametrize("text", LIMITS)
def test_no_source(text):
    assert not claims.is_source(text)


MAPS = [
    # the page not linked
    (f"{CX} (AFP).", ["w.cankao-xiaoxi Jan. 6, 1960, 2 (AFP): all"]),
    (f"{CX} (AFP) (the meeting).", ["w.cankao-xiaoxi Jan. 6, 1960, 2 (AFP): ?"]),
    (f"{CX} (the meeting).", ["w.cankao-xiaoxi Jan. 6, 1960, 2: ?"]),
    (f"{CX} (source not given).", ["w.cankao-xiaoxi Jan. 6, 1960, 2 (source not given): all"]),
    (f"{CX}.", ["w.cankao-xiaoxi Jan. 6, 1960, 2: all"]),
    (f"{CX} (AFP); {CX} (UPI).", ["w.cankao-xiaoxi Jan. 6, 1960, 2 (AFP): all", "w.cankao-xiaoxi Jan. 6, 1960, 2 (UPI): all"]),
    ("[[w.fbis-daily-report]], Jan. 12, 1960, EEE1 (Radio Hanoi).", ["w.fbis-daily-report Jan. 12, 1960, EEE1 (Radio Hanoi): all"]),
    # an unknown name, first of two: the source by its place
    (f"{CX} (Ta Kung Pao) (the meeting).", ["w.cankao-xiaoxi Jan. 6, 1960, 2 (Ta Kung Pao): ?"]),
    # the page linked
    (f"{CL} (AFP).", [f"{U} (AFP): all"]),
    (f"{CT} (AFP).", [f"{U} (AFP): all"]),
    (f"{CT} (AFP) (the meeting).", [f"{U} (AFP): ?"]),
    (f"{CT} (AFP); {CT} (UPI).", [f"{U} (AFP): all", f"{U} (UPI): all"]),
    (f'"Ying shouxiang" 英首相 ("The Premier") (AFP), {CL} (the meeting).', [f"{U} (AFP): ?"]),
    (f"FBIS, Far East, Jan. 12, 1960, [EEE1]({U}) (Radio Hanoi) (the meeting).", [f"{U} (Radio Hanoi): ?"]),
    # as before: no source known, a linked cite is the whole line's
    (f"{CT} (the meeting).", [f"{U}: all"]),
    (f"{CT} (UPI, Jan. 5: the meeting).", [f"{U}: all"]),
    (f"[FRUS, doc. 5]({U}) (AFP) (the meeting).", [f"{U}: all"]),
    # another work: a source limits as any words do; two parentheticals are read
    ("[[w.x]], 123 (AFP).", ["w.x 123: ?"]),
    ("[[w.x]], 123 (AFP) (the meeting).", ["w.x 123: ?"]),
    ("[[w.x]], 106 (Mahoney's words) (cited by [[w.y]], 3 n.2).", ["w.x 106: ?"]),
    ("[[w.x]] ([site](https://a.b/c)) (the day).", ["https://a.b/c: all"]),
]


@pytest.mark.parametrize("n,want", MAPS)
def test_the_map(n, want):
    assert rows(n) == want


def test_item_key_two_parentheticals():
    assert claims.item_key(f"{CX} (AFP) (the meeting)") == \
        ("card", "w.cankao-xiaoxi", "Jan. 6, 1960, 2", "(AFP) (the meeting)")


def test_rows_parse_and_find_their_items():
    assert claims.parse_row(f"{U} (AFP): 1") == ("url", U, None, "AFP", "1")
    assert claims.parse_row("w.cankao-xiaoxi Jan. 6, 1960, 2 (AFP): A") == \
        ("card", "w.cankao-xiaoxi", "Jan. 6, 1960, 2", "AFP", "A")
    assert claims.parse_row("w.x 536 (in the room): A") == ("card", "w.x", "536 (in the room)", None, "A")
    for cite in (CX, CT):
        e = {"c": C, "n": f"{cite} (AFP); {cite} (UPI)."}
        assert [r[6] for r in claims.resolve(e)] == [f"{cite} (AFP)", f"{cite} (UPI)"]
    # an older map's bare row still names the item; a source the note lacks names nothing
    old = {"c": C, "n": f"{CT} (UPI).", "src": {"c": claims.chash(C), "rows": [f"{U}: A", f"{U} (AFP): B"]}}
    assert [r[6] for r in claims.resolve(old)] == [f"{CT} (UPI)", None]


def test_verbose_prints_each_source_once():
    class Series:
        works = store.Series().works
    e = {"c": C, "n": f"{CX} (AFP); {CL} (UPI) (the meeting)."}
    (note,) = claims.verbose(Series, e)[1]
    assert note.count("(AFP)") == 1 and note.count("(UPI) (the meeting)") == 1


def test_cite_and_primary_keep_two_sources():
    e = {"c": C, "n": "[[w.a]], 3.", "src": {"c": claims.chash(C), "rows": ["w.a 3: all"]}}
    for cite in (f"{CX} (AFP) (the meeting)", f"{CL} (AFP)", f"{CL} (UPI) (the talk)"):
        e, err = addops.cite(e, {"item": cite})
        assert err is None
    assert e["src"]["rows"] == ["w.a 3: all", "w.cankao-xiaoxi Jan. 6, 1960, 2 (AFP): ?", f"{U} (AFP): all", f"{U} (UPI): ?"]
    p = {"c": C, "n": ""}
    for a, u in (("AFP", "A"), ("UPI", "B"), ("UPI", "B")):
        p, err = addops.primary(p, {"text": f"{CT} ({a}).", "units": u})
        assert err is None
    assert p["n"] == f"{CT} (UPI). {CT} (AFP)."
    assert f"{U} (AFP): A" in p["src"]["rows"] and f"{U} (UPI): B" in p["src"]["rows"]


def test_a_run_of_works_holds_two_parentheticals():
    n = "[[w.a]], 3; [[w.x]], 106 (Mahoney's words) (cited by [[w.y]], 3)."
    assert notemerge.parse(n) == [("works", ["[[w.a]], 3", "[[w.x]], 106 (Mahoney's words) (cited by [[w.y]], 3)"])]


# ---- the warnings

EID = "cal.1961-04-30.cuba-bay-of-pigs"
CARDS = {"w.cankao-xiaoxi": {"kind": "periodical", "c": "*Cankao xiaoxi* 参考消息 (*Reference News*)"},
         "w.fx-dommen": {"author": ["Arthur J. Dommen"], "title": "Conflict in Laos: The Politics", "year": "1971"},
         "w.fx-white": {"author": ["Theodore H. White"], "title": "The Making of the President", "year": "1961"},
         "w.fx-corps": {"author": ["Military Assistance Command"], "title": "Command History", "year": "1964"}}


def series():
    s = store.Series()
    for i, c in CARDS.items():
        s.works.cards.setdefault(i, dict(c, id=i))
    return s


def warned(tmp_path, ops, rule):
    s = series()
    p = tmp_path / "2026-12-23-fx.yaml"
    p.write_text("patch: fx-sources\nby: tests\nops:\n" + ops.replace("BASE", store.rev(s.get(EID)[2])), encoding="utf-8")
    return [x for x in patchcheck.check(s, str(p))[1] if f"[{rule}]" in x]


def add(c, n, more=""):
    return (f"  - add:\n      section: '196104'\n      entry: {{id: cal.1961-04-29.fx, when: Apr. 29, date: '1961-04-29', "
            f"thread: cuba-bay-of-pigs, c: '{c}', n: '{n}'{more}}}\n")


@pytest.mark.parametrize("n,k", [
    (f"{CT}.", 1), (f"{CT} (the meeting).", 1), (f"{CX}.", 1), (f"{CT}; {CT} (AFP).", 1),
    (f"{CT} (AFP).", 0), (f"{CX} (source not given).", 0), (f"{CT} (UPI, Jan. 5: the meeting).", 1),
    (f'"Ying shouxiang" 英首相 ("The Premier") (AFP), {CL}.', 0),
    ("[[w.fx-dommen]], 3. To check: [[w.cankao-xiaoxi]].", 0),
])
def test_cankao_source(tmp_path, n, k):
    assert len(warned(tmp_path, add(C, n), "cankao-source")) == k


def test_cankao_source_only_what_the_patch_brings(tmp_path):
    e = {"n": f"{CT}. [[w.fx-dommen]], 3."}
    assert patchcheck.cankao_sources(e, f"{CT}.") == [] and len(patchcheck.cankao_sources(e, "")) == 1
    assert patchcheck.cankao_sources(dict(e, tags=["ok:cankao-source"])) == []
    assert len(warned(tmp_path, f"  - cite: {{id: {EID}, item: '{CX}'}}\n", "cankao-source")) == 1
    assert warned(tmp_path, f"  - cite: {{id: {EID}, item: '{CX} (AFP)'}}\n", "cankao-source") == []


@pytest.mark.parametrize("c,n,k", [
    ("The army moves, Dommen writes.", "[[w.fx-dommen]], 3.", 1),
    ("By Arthur J. Dommen, the army moves.", "[[w.fx-dommen]], 3.", 1),
    ("The army moves, as *Conflict in Laos* has it.", "[[w.fx-dommen]], 3.", 1),
    ("The army moves in the conflict in Laos.", "[[w.fx-dommen]], 3.", 0),
    ("The army moves, Dommen writes.", "[[w.fx-white]], 3.", 0),                  # not the work cited
    ("The army moves, Dommen writes.", "[[w.fx-white]], 3. To check: [[w.fx-dommen]].", 0),
    ("The White House speaks; Justice White hears.", "[[w.fx-white]], 3.", 0),
    ("By White''s account, he stays.", "[[w.fx-white]], 3.", 1),
    ("The High Command moves.", "[[w.fx-corps]], 3.", 0),
])
def test_names_source(tmp_path, c, n, k):
    assert len(warned(tmp_path, add(c, n), "names-source")) == k


def test_names_source_tagged(tmp_path):
    e = {"c": "By White's account, he stays.", "n": "[[w.fx-white]], 3."}
    s = series()
    assert len(patchcheck.names_source(s, e)) == 1
    assert patchcheck.names_source(s, dict(e, tags=["name:white-theodore-h"])) == []
    assert len(patchcheck.names_source(s, dict(e, tags=["name:whitehead-don"]))) == 1
    assert patchcheck.names_source(s, dict(e, tags=["ok:names-source"])) == []


def test_names_source_only_the_new_words(tmp_path):
    s = series()
    old = "The army moves, Dommen writes."
    e = {"c": old + " It stops.", "n": "[[w.fx-dommen]], 3."}
    assert patchcheck.names_source(s, e, old) == []
    assert len(patchcheck.names_source(s, dict(e, c=old + " It stops, by Dommen's count."), old)) == 1
    op = f"  - add-words: {{id: {EID}, after: end, words: 'The army moves, Dommen writes.', item: '[[w.fx-dommen]], 3'}}\n"
    assert len(warned(tmp_path, op, "names-source")) == 1


def test_names_source_a_paper_is_no_book(tmp_path, monkeypatch):
    s = series()
    e = {"c": "*Fx Paper* says the army moves.", "n": "[[w.fx-white]], 3."}
    monkeypatch.setattr(s.works, "fields", lambda cid: {"kind": "periodical", "title": "Fx Paper"})
    assert patchcheck.names_source(s, e) == []
    monkeypatch.setattr(patchcheck, "_DIGESTS", {"w.fx-white"})
    assert len(patchcheck.names_source(s, e)) == 1
