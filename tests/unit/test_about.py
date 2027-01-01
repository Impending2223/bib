"""The places a line names, as `a:` tags (tools/bib/about.py), and the "Places:" line in bundles with its regions and
unions (placepages STYLE 7, 12), on a small register and gazetteer of the test's own."""
import re

import pytest

from bib import about, cnmap, places, placepages as pp, vis, vnmap

ROWS = {
    "vienna": {"key": "vienna", "name": "Vienna", "in": "at"},
    "albany": {"key": "albany", "name": "Albany", "st": "NY"},
    "buffalo": {"key": "buffalo", "name": "Buffalo", "st": "NY"},
    "nyc": {"key": "nyc", "name": "New York", "st": "NY"},
    "new-york-state": {"key": "new-york-state", "name": "New York", "st": "NY", "kind": "state"},
    "new-mexico": {"key": "new-mexico", "name": "New Mexico", "st": "NM", "kind": "state"},
    "west-berlin": {"key": "west-berlin", "name": "West Berlin", "in": "de"},
    "berlin": {"key": "berlin", "name": "Berlin"},
    "jackson": {"key": "jackson", "name": "Jackson", "st": "MS"},
    "munich": {"key": "munich", "name": "Munich", "in": "de", "region": "bavaria"},
    "bavaria": {"key": "bavaria", "name": "Bavaria", "in": "de", "kind": "region"},
    "bombay": {"key": "bombay", "name": "Bombay", "in": "in",
               "region": [{"key": "bombay-state", "until": "1960-04-30"}, {"key": "maharashtra", "from": "1960-05-01"}]},
    "damascus": {"key": "damascus", "name": "Damascus", "in": ["uar", "sy"]},
    "cairo": {"key": "cairo", "name": "Cairo", "in": "uar"},
    "split": {"key": "split", "name": "Split", "in": "yu"},
    "columbia": {"key": "columbia", "name": "Columbia", "st": "SC"},
    "madison": {"key": "madison", "name": "Madison", "st": "WI"},
    "dallas": {"key": "dallas", "name": "Dallas", "st": "TX"},
}
POLITIES = {"polities": {"zr": {"name": "Congo"}, "gn": {"name": "Guinea"},
    "us": {"name": "United States"}, "at": {"name": "Austria"}, "mx": {"name": "Mexico"},
    "prc": {"name": "China (the People's Republic)"}, "roc": {"name": "Republic of China"},
    "de": {"name": "Germany (the Federal Republic)"}, "uar": {"name": "United Arab Republic (Egypt)"},
    "sy": {"name": "Syria"}, "un": {"name": "United Nations", "org": True}},
    "names": {}, "threads": {},
    "places": {"sy": [{"polity": "sy"}, {"polity": "uar", "from": "1958-02-22", "src": "x"},
                      {"polity": "sy", "from": "1961-09-28", "src": "x"}]}}


@pytest.fixture
def small(monkeypatch):
    monkeypatch.setattr(places, "_load", lambda: (list(ROWS.values()), dict(ROWS)))
    monkeypatch.setattr(places, "get", lambda k: ROWS.get(str(k)))
    monkeypatch.setattr(vis, "polities", lambda: POLITIES)
    monkeypatch.setattr(cnmap, "gazetteer", lambda: {})
    monkeypatch.setattr(cnmap, "units", lambda: {})
    monkeypatch.setattr(vnmap, "gazetteer", lambda: {})
    monkeypatch.setattr(pp, "_vn_units", lambda: {})
    monkeypatch.setattr(pp, "states", lambda: {"NY": ROWS["new-york-state"], "NM": ROWS["new-mexico"]})
    pp.reset()
    yield about.Index(None, people={"Jackson"}, common={"split"})
    pp.reset()


def tags(idx, c, **kw):
    return about.about(dict(id="cal.x", c=c, **kw), idx)


# ---------------------------------------------------------------- the a: tags (about.py)

def test_places_and_nations_named(small):
    t, ex = tags(small, "Albany and Buffalo; then Vienna, Austria, and New Mexico.")
    assert t == ["a:place:albany", "a:place:buffalo", "a:place:vienna", "a:polity:at", "a:place:new-mexico"]
    assert ex == []


def test_longest_first_and_the_city_before_the_state(small):
    assert tags(small, "West Berlin, not Berlin.")[0] == ["a:place:west-berlin", "a:place:berlin"]
    assert tags(small, "In New Mexico.")[0] == ["a:place:new-mexico"]                 # not Mexico
    assert tags(small, "New York")[0] == ["a:place:nyc"]                              # the city, not the State
    assert tags(small, "the Republic of China and China")[0] == ["a:polity:roc", "a:polity:prc"]
    assert tags(small, "Egypt and Syria")[0] == ["a:polity:uar", "a:polity:sy"]


def test_titles_and_adjectives_not_read(small):
    assert tags(small, "He reads *Vienna Days*; the Austrian envoy.")[0] == []
    assert tags(small, "Germany alone")[0] == []                                      # "Germany" names two: exempt


def test_exempt_listed_unless_the_entry_holds_it(small):
    assert tags(small, "Jackson speaks in Germany.")[0] == ["a:polity:de"]             # the Federal Republic
    t, ex = tags(small, "Jackson speaks of the Soviet forces in Germany.")
    assert t == [] and [x[:3] for x in ex] == [("Jackson", "a:place:jackson", "a tagged person's surname"),
                                               ("Germany", "a:polity:de", "names two places, or a man")]
    t, ex = tags(small, "Jackson: the sit-ins.", place="jackson")                      # its place settles it
    assert t == ["a:place:jackson"] and ex == []
    t, ex = tags(small, "Jackson in Germany.", tags=["polity:de"])
    assert t == ["a:polity:de"] and len(ex) == 1


def test_the_lines_words_settle_a_name(small):
    assert tags(small, "The Congo: Lumumba.")[0] == ["a:polity:zr"]
    t, ex = tags(small, "The Congo and Brazzaville.")
    assert t == [] and ex[0][:2] == ("Congo", "a:polity:zr")
    assert tags(small, "The Congo and Brazzaville.", thread="congo")[0] == ["a:polity:zr"]
    assert tags(small, "Guinea and New Guinea")[0] == ["a:polity:gn"]
    assert tags(small, "New Guinea")[0] == [] and tags(small, "New Guinea")[1] == []


def test_the_two_congos(small):
    of = lambda c, **kw: [t[9:] for t in tags(small, c, **kw)[0]]
    assert of("Zhou receives the envoy of the Congo (Brazzaville).") == ["cg"]
    assert of("Youlou's Congo; de Gaulle talks with President Fulbert Youlou of the Congo.") == ["cg"]
    assert of("Envoys of the Congo (Brazzaville) and of the Congo (Léopoldville).") == ["cg", "zr"]
    assert of("Lukens presents his credentials to the Republic of Congo.", thread="congo-brazzaville") == ["cg"]
    assert of("Congo (Brazzaville) speaks for Kasavubu on the Congo.", thread="congo") == ["cg", "zr"]
    assert of("The heads of Chad, Congo and Gabon meet at Brazzaville.", tags=["polity:cg"]) == ["cg"]
    imp = lambda c, n=None, **kw: [t[9:] for t in about.implied(dict(kw), c, n)]
    assert imp("The Congo (Brazzaville) embassy; the Congolese revolution.") == ["cg"]
    assert imp("The Brazzaville conference; the Congolese parties.") == ["zr"]
    assert imp("The Congolese Government.", "cg", thread="congo-brazzaville") == ["cg"]


def test_three_groups_take_no_nation_from_their_thread():
    imp = lambda th, c, n: [t[9:] for t in about.implied({"thread": th}, c, n)]
    for c in ("Drumright talks with President Chiang.", "Lei Chen prosecuted.", "The Joint Chiefs comment on NSC 6007.",
              "Wei: the Republic aims to recover the mainland.", "The Republic of China signs.", "Refugees reach Hong Kong 香港."):
        assert imp("china", c, "prc") == []
    assert imp("china", "The People's Republic of China protests.", "prc") == ["prc"]
    assert imp("china", "Beam sends his comments on the 96th meeting.", "prc") == ["prc"]
    assert imp("china-foreign", "Chiang's planes.", "prc") == ["prc"]          # a thread under it lends as before
    assert imp("hong-kong", "A fire.", "prc") == [] and imp("west-new-guinea", "Bot calls on Hare.", "id") == []
    assert imp("west-new-guinea", "The Indonesian claim.", "id") == ["id"]     # the line's own word stays


def test_a_word_of_the_language(small):
    assert tags(small, "Tito at Split, then Belgrade.")[0] == ["a:place:split"]
    t, ex = tags(small, 'The Times: "Negro Leaders Split."')
    assert t == [] and ex[0][1] == "a:place:split"
    assert tags(small, "Split. The party divides.")[0] == []


def test_a_word_of_a_longer_name(small):
    """A place's name inside the name of another thing is exempt, to the list (the review of Dec. 17, 2026)."""
    for c, tag in [("Home rule for the District of Columbia.", "a:place:columbia"),
                   ("A rally at Madison Square Garden.", "a:place:madison"),
                   ("Marchers in Dallas County, Ala.", "a:place:dallas")]:
        t, ex = tags(small, c)
        assert t == [] and [x[1:3] for x in ex] == [(tag, "a word of a longer name that names another thing")]
    t, ex = tags(small, "Kennedy at Columbia and Madison; then Dallas.")
    assert t == ["a:place:madison", "a:place:dallas"] and ex[0][2] == about.BARE_WHY      # the university, or a town: to the eye
    assert tags(small, "Kennedy at Columbia, S.C.")[0] == ["a:place:columbia"]


def test_apply_is_idempotent_and_keeps_other_tags(small):
    e = {"id": "cal.x", "c": "Vienna.", "tags": ["name:x", "a:place:berlin"]}
    t, _ = about.about(e, small)
    assert about.apply(e, t) and e["tags"] == ["name:x", "a:place:vienna"]
    assert not about.apply(e, about.about(e, small)[0])
    e = {"id": "cal.y", "c": "Nothing.", "tags": ["a:polity:at"]}
    assert about.apply(e, []) and "tags" not in e


# ---------------------------------------------------------------- the line's bundles (placepages STYLE 7, 12)

def P(kind, slug, name):
    return {"kind": kind, "slug": slug, "name": name, "page": None}


def bundle_names(allp, date="1962-01-01", here=()):
    pos = {k: i for i, k in enumerate(k for k in allp if k[0] == "nation")}
    return [[pl["name"] for pl in b] for b in pp._bundles(allp, {}, pos, set(here), date)]


def test_bundles_smallest_first_a_semicolon_between(small):
    allp = {k: P(*k, n) for k, n in [(("nation", "us"), "United States"), (("nation", "at"), "Austria"),
                                     (("state", "NY"), "New York"), (("city", "albany"), "Albany"),
                                     (("city", "buffalo"), "Buffalo"), (("city", "nyc"), "New York"),
                                     (("city", "vienna"), "Vienna")]}
    assert bundle_names(allp, here=[("nation", "us")]) == [
        ["Albany", "Buffalo", "New York", "New York", "United States"], ["Vienna", "Austria"]]
    assert bundle_names(allp, here=[("nation", "at")])[0] == ["Vienna", "Austria"]   # where it took place first


def test_regions_pair_their_cities_and_dated_regions(small):
    allp = {k: P(*k, n) for k, n in [(("nation", "de"), "West Germany"), (("province", "bavaria"), "Bavaria"),
                                     (("city", "munich"), "Munich"), (("city", "west-berlin"), "West Berlin")]}
    assert bundle_names(allp) == [["Munich", "Bavaria", "West Berlin", "West Germany"]]
    assert pp.regions_of(ROWS["bombay"], "1960-03-01") == {"bombay-state"}
    assert pp.regions_of(ROWS["bombay"], "1961-03-01") == {"maharashtra"}


def test_syria_under_egypt_for_the_union(small):
    allp = {k: P(*k, n) for k, n in [(("nation", "uar"), "Egypt"), (("nation", "sy"), "Syria"),
                                     (("city", "damascus"), "Damascus"), (("city", "cairo"), "Cairo")]}
    assert bundle_names(allp, "1961-01-01") == [["Cairo", "Egypt"], ["Damascus", "Syria", "Egypt"]]
    assert sorted(bundle_names(allp, "1962-01-01")) == [["Cairo", "Egypt"], ["Damascus", "Syria"]]
    assert pp._row_polities(ROWS["damascus"], "1961-01-01") == ["uar", "sy"]
    assert pp._row_polities(ROWS["damascus"], "1962-01-01") == ["sy"]


def test_line_names():
    assert pp.LINE_NAME[("nation", "prc")] == "Mainland China" and pp.LINE_NAME[("nation", "roc")] == "Taiwan"
    assert pp.LINE_NAME[("nation", "uar")] == "Egypt"


def test_the_script_adds_regions_once(monkeypatch):
    """tools/places/about.py, STYLE 1, 2: the regions added and the places given theirs, once; a row's own kept."""
    import importlib.util
    import os
    spec = importlib.util.spec_from_file_location(
        "places_about", os.path.join(os.path.dirname(__file__), "..", "..", "tools", "places", "about.py"))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    rows = [{"key": "bonn", "name": "Bonn", "in": "de"}, {"key": "kiel", "name": "Kiel", "in": "de", "region": "x"},
            {"key": "bavaria", "name": "Bavaria (ours)", "in": "de", "kind": "region"}]
    idx = {r["key"]: r for r in rows}
    wrote = []
    monkeypatch.setattr(mod.places, "_load", lambda: (rows, idx))
    monkeypatch.setattr(mod.places, "write", lambda: wrote.append(1))
    monkeypatch.setattr(mod.places, "reset", lambda: None)
    added, given = mod.gazetteer(dry=False)
    assert "bavaria" not in added and "hesse" in added and "viet-bac" in added and given == ["bonn"]
    assert idx["bonn"]["region"] == "north-rhine-westphalia" and idx["kiel"]["region"] == "x"
    assert idx["bavaria"]["name"] == "Bavaria (ours)" and idx["viet-bac"]["in"] == "drv" and wrote
    assert mod.gazetteer(dry=False) == ([], [])


def test_the_script_tags_entries_of_a_day_only(small, monkeypatch):
    """tools/places/about.py, STYLE 3: an entry with a `when` takes its tags; a thread's statement none, its old dropped."""
    import importlib.util
    import os
    spec = importlib.util.spec_from_file_location(
        "places_about", os.path.join(os.path.dirname(__file__), "..", "..", "tools", "places", "about.py"))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    day = {"id": "cal.1961-06-03.vienna", "when": "June 3", "c": "Kennedy in Vienna."}
    th = {"id": "cal.thread.x", "c": "Vienna and Albany.", "tags": ["a:place:vienna"]}

    class Cal:
        def entries(self):
            return [("sec", day), ("sec", th)]

    class Series:
        lists = {"cal": Cal()}
    monkeypatch.setattr(mod.about, "Index", lambda series: small)
    changed, nsec, rows, counts = mod.tag_entries(Series(), dry=True)
    assert day["tags"] == ["a:place:vienna"] and "tags" not in th and changed == 2 and counts["entries tagged"] == 1


def test_a_tagged_persons_surname_is_the_person(small):
    """STYLE 3: whichever end of the key the surname stands at; the place where the words say so."""
    t, ex = tags(small, "Mike Buffalo of Maryland.", tags=["name:buffalo-michael-j"])
    assert t == [] and ex[0][:2] == ("Buffalo", "a:place:buffalo")
    assert tags(small, "Mike Buffalo of Maryland.", tags=["name:michael-buffalo"])[0] == []
    assert tags(small, "He meets Buffalo in Buffalo.", tags=["name:michael-buffalo"])[0] == ["a:place:buffalo"]
    assert tags(small, "Buffalo votes.")[0] == ["a:place:buffalo"]


def test_a_nickname_is_no_nation(small):
    assert about.implied({"id": "cal.x"}, 'George "Dutch" Moore of Maryland.', None) == []
    assert about.implied({"id": "cal.x"}, "The Dutch envoy.", None) == ["a:polity:nl"]


def test_a_threads_code_name_is_no_place(small, monkeypatch):
    monkeypatch.setattr(about, "CODE_NAMES", {("Buffalo", "vietnam-buffalo")})
    line = {"id": "cal.x", "c": "Buffalo. A message to Hanoi."}
    assert about.about({**line, "thread": "vietnam-buffalo"}, small) == ([], [])
    assert about.about({**line, "thread": "vietnam", "also": ["vietnam-buffalo"]}, small) == ([], [])
    assert about.about({**line, "thread": "vietnam"}, small)[0] == ["a:place:buffalo"]
