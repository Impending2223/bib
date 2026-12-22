"""The places' dated parents (tools/bib/parents.py; placepages.py, STYLE 13): the form of a row, the parents and the
name on a date, the line's bundles under them."""
import os

import pytest

from bib import parents, placepages as pp, places, vis

REG = {"uk": {"name": "United Kingdom"}, "ke": {"name": "Kenya"}, "fr": {"name": "France"}, "dz": {"name": "Algeria"},
       "tz": {"name": "Tanzania"}, "un": {"name": "United Nations", "org": True}}


SOURCES = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "sources")


@pytest.fixture
def real(monkeypatch):
    """The repository's own register and gazetteer, read only, in the fixture's stead."""
    monkeypatch.setattr(vis, "POL", os.path.join(SOURCES, "polities.yaml"))
    monkeypatch.setattr(places, "PATH", os.path.join(SOURCES, "places.yaml"))
    places.reset()
    pp.reset()
    yield
    monkeypatch.undo()
    places.reset()
    pp.reset()


def held(monkeypatch, rows):
    monkeypatch.setattr(vis, "polities", lambda: {"polities": REG, "names": {}, "threads": {}, "places": rows})
    monkeypatch.setattr(places, "get", lambda k: None)
    monkeypatch.setattr(vis, "canon", lambda k: {"kenya": "ke"}.get(k, k))
    return parents.problems()


GOOD = {"ke": [{"polity": "uk"}, {"polity": "ke", "from": "1963-12-12", "src": "the Act"}],
        "dz": [{"polity": "fr"}, {"polity": ["dz", "fr"], "from": "1954-11-01", "src": "x"},
               {"polity": "dz", "from": "1962-07-03", "src": "x"}],
        "fed": [{"polity": "uk", "until": "1964-01-01", "name": "The Federation", "src": "x"}],
        "place:x": ["ke"]}


def test_a_good_register_has_no_problem(monkeypatch):
    assert held(monkeypatch, GOOD) == []


@pytest.mark.parametrize("key, row, words", [
    ("ke", {"polity": "uk"}, "a list of spans"),
    ("ke", [], "a list of spans"),
    ("ke", [{"from": "1963-12-12", "src": "x"}], "no polity"),
    ("ke", [{"polity": "uk"}, {"polity": "ke"}], "only the first span has no `from`"),
    ("ke", [{"polity": "uk"}, {"polity": "ke", "from": "1963-12", "src": "x"}], "a day, YYYY-MM-DD"),
    ("ke", [{"polity": "uk"}, {"polity": "ke", "from": "1963-02-30", "src": "x"}], "a day, YYYY-MM-DD"),
    ("ke", [{"polity": "uk", "from": "1963-12-12", "src": "x"}, {"polity": "ke", "from": "1963-12-12", "src": "x"}],
     "not after the span before it"),
    ("ke", [{"polity": "uk", "until": "1963-12-12", "src": "x"}, {"polity": "ke", "from": "1963-12-12", "src": "x"}],
     "only the last span has an `until`"),
    ("ke", [{"polity": "uk"}, {"polity": "ke", "from": "1963-12-12"}], "a date has its source"),
    ("ke", [{"polity": "uk"}, {"polity": "ke", "from": "1963-12-12", "src": "x", "unsourced": "y"}],
     "a date has its source"),
    ("ke", [{"polity": "uk"}, {"polity": "ke", "since": "1963-12-12"}], "no such field: since"),
    ("ke", [{"polity": "un"}], "an organization"),
    ("ke", [{"polity": ["uk", "none"]}], "lists each contestant once"),
    ("ke", [{"polity": "narnia"}], "polity narnia"),
    ("dz", [{"polity": "kenya"}], "write ke"),
    ("kenya", [{"polity": "uk"}], "goes by its polity's id: ke"),
    ("fed", [{"polity": "uk"}], "its first span gives its name"),
])
def test_a_bad_span_is_an_error(monkeypatch, key, row, words):
    got = held(monkeypatch, {key: row})
    assert any(words in m and m.startswith(f"places: {key}:") for m in got), got


def test_a_ring_of_parents_is_an_error(monkeypatch):
    assert any("its own parent's parent" in m for m in held(monkeypatch, {"ke": [{"polity": "tz"}],
                                                                          "tz": [{"polity": "ke"}]}))


def test_the_register_itself_is_well_formed(real):
    assert parents.problems() == []


def test_no_row_is_one_visibility_reads(real):
    """vis.py looks up only tags of a place's namespace (`place:zanzibar`): a dated row's key has none."""
    assert len(parents.rows()) > 100
    for k in parents.rows():
        assert ":" not in k


# ---------------------------------------------------------------- a date's parents and name

@pytest.mark.parametrize("key, date, want", [
    ("ke", "1963-12-11", ["uk"]), ("ke", "1963-12-12", []),
    ("rh", "1963-12-31", ["rhodesia-and-nyasaland"]), ("rh", "1964-01-01", ["uk"]), ("rh", "1965-11-11", []),
    ("zanzibar", "1964-01-12", []), ("zanzibar", "1964-04-26", ["tz"]),
    ("sg", "1963-09-15", ["uk"]), ("sg", "1965-08-08", ["my"]), ("sg", "1965-08-09", []),
    ("dz", "1960-06-01", ["fr"]), ("dz", "1962-07-03", []),
    ("jammu-and-kashmir", "1965-08-20", ["in", "pk"]), ("jammu-and-kashmir", "1965-09-24", ["in"]),
    ("west-new-guinea", "1962-12-01", []), ("rhodesia-and-nyasaland", "1964-01-01", None), ("us", "1964-01-01", None),
])
def test_the_parents_of_a_date(real, key, date, want):
    assert parents.of(key, date) == want


def test_the_name_of_a_date(real):
    assert [parents.name("tz", d) for d in ("1961-01-01", "1964-04-25", "1964-04-26")] == \
        ["Tanganyika", "Tanganyika", "Tanzania"]
    assert parents.name("my", "1963-09-15") == "Malaya" and parents.name("my") == "Malaysia"
    assert [parents.name("rh", d) for d in ("1964-10-23", "1964-10-24")] == ["Southern Rhodesia", "Rhodesia"]
    assert parents.name("ke", "1961-01-01") is None                    # the register's name stands


# ---------------------------------------------------------------- the line

def line_of(date, *tags):
    e = {"id": "cal.x", "date": date, "c": "x", "tags": list(tags)}
    allp = {}
    w = pp.where(None, None, e)
    for kind, _ in pp.KINDS:
        for slug in w["there"][kind] | w["tagged"][kind]:
            allp[(kind, slug)] = {"kind": kind, "slug": slug, "page": None,
                                  "name": (places.get(slug) or {}).get("name") if kind in ("city", "province")
                                  else {**pp.nations(), **parents.federations()}.get(slug, slug)}
    return [[pp.line_name(pl, date) for pl in b] for b in pp._bundles(allp, {}, {}, set(), date)]


@pytest.mark.parametrize("date, tag, want", [
    ("1961-06-01", "place:salisbury", [["Salisbury", "Southern Rhodesia", "Rhodesia and Nyasaland", "United Kingdom"]]),
    ("1964-02-01", "place:salisbury", [["Salisbury", "Southern Rhodesia", "United Kingdom"]]),
    ("1966-02-01", "city:salisbury", [["Salisbury", "Rhodesia"]]),
    ("1961-06-01", "place:zanzibar", [["Zanzibar", "United Kingdom"]]),
    ("1964-01-12", "place:zanzibar", [["Zanzibar"]]),
    ("1965-01-12", "city:zanzibar", [["Zanzibar", "Tanzania"]]),
    ("1961-01-01", "city:damascus", [["Damascus", "Syria", "Egypt"]]),
    ("1962-01-01", "city:damascus", [["Damascus", "Syria"]]),
])
def test_a_place_stands_under_its_parents_of_the_date(real, date, tag, want):
    assert line_of(date, tag) == want


def test_contested_each_contestant_a_bundle(real):
    got = line_of("1965-08-20", "place:srinagar")
    assert sorted(b[-1] for b in got) == ["India", "Pakistan"]
    assert len(line_of("1965-10-20", "place:srinagar")) == 1
    assert line_of("1961-01-01", "city:elisabethville") == [["Elisabethville", "Katanga"], ["Congo"]]
    assert line_of("1961-01-01", "city:algiers") == [["Algiers", "Algeria"], ["France"]]   # the place, then the other


def test_the_place_of_the_act_before_a_contestant_s_own(real):
    """At Algiers, of Paris: Algiers first, though France holds Algeria too."""
    allp = {k: {"kind": k[0], "slug": k[1], "name": n, "page": None} for k, n in [
        (("nation", "fr"), "France"), (("nation", "dz"), "Algeria"), (("city", "paris"), "Paris"),
        (("city", "algiers"), "Algiers")]}
    pos = {("nation", "fr"): 0, ("nation", "dz"): 1}
    here = {("city", "algiers"), ("nation", "dz"), ("nation", "fr")}
    assert [b[0]["name"] for b in pp._bundles(allp, {}, pos, here, "1960-01-25")] == ["Algiers", "Paris"]


# ---------------------------------------------------------------- the owner's answers of Dec. 21, 2026

def bundles_of(date, names, here=()):
    allp = {k: {"kind": k[0], "slug": k[1], "name": n, "page": None} for k, n in names.items()}
    pos = {k: i for i, k in enumerate(k for k in allp if k[0] == "nation")}
    return [[pp.line_name(pl, date) for pl in b] for b in pp._bundles(allp, {}, pos, set(here), date)]


UK, KE, TZ = ("nation", "uk"), ("nation", "ke"), ("nation", "tz")


def test_a_dependent_nation_has_a_bundle_of_its_own(real):
    names = {UK: "United Kingdom", KE: "Kenya", ("city", "nairobi"): "Nairobi", ("city", "london"): "London"}
    here = {("city", "nairobi"), KE, UK}
    assert bundles_of("1960-01-10", names, here) == [["Nairobi", "Kenya", "United Kingdom"], ["London", "United Kingdom"]]
    assert bundles_of("1960-01-10", names, {("city", "london"), UK})[0] == ["London", "United Kingdom"]
    assert bundles_of("1964-01-10", names, here - {UK})[0] == ["Nairobi", "Kenya"]


def test_one_chain_of_parents_one_bundle(real):
    names = {UK: "United Kingdom", KE: "Kenya", TZ: "Tanzania", ("city", "nairobi"): "Nairobi",
             ("city", "dar-es-salaam"): "Dar es Salaam", ("city", "moshi"): "Moshi"}
    assert bundles_of("1960-01-10", names) == [["Nairobi", "Kenya", "United Kingdom"],
                                               ["Dar es Salaam", "Moshi", "Tanganyika", "United Kingdom"]]
    assert bundles_of("1960-01-10", {UK: "United Kingdom", KE: "Kenya"}) == [["Kenya", "United Kingdom"]]


@pytest.mark.parametrize("key, date, want", [
    ("kw", "1961-06-18", ["uk"]), ("kw", "1961-06-19", []), ("bahrain", "1971-08-14", ["uk"]), ("bahrain", "1971-08-15", []),
    ("qatar", "1971-09-03", []), ("trucial-states", "1971-12-01", ["uk"]), ("tonga", "1970-06-04", []),
    ("maldives", "1965-07-25", ["uk"]), ("maldives", "1965-07-26", []), ("brunei", "1974-12-31", ["uk"]),
    ("okinawa", "1972-05-14", ["us"]), ("okinawa", "1972-05-15", ["jp"]), ("canal-zone", "1964-01-09", ["us"]),
    ("guantanamo", "1962-10-22", ["us"]),
])
def test_protected_states_and_places_governed_alone(real, key, date, want):
    assert parents.of(key, date) == want


def test_east_pakistan_by_its_name_of_the_date(real):
    assert line_of("1960-01-22", "city:dacca") == [["Dacca", "East Pakistan", "Pakistan"]]
    assert line_of("1971-04-01", "city:dacca") == [["Dacca", "Bangladesh"], ["Pakistan"]]
    assert line_of("1972-04-01", "city:dacca") == [["Dacca", "Bangladesh"]]
