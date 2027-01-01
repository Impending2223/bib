"""What the owner's notes of Dec. 31, 2026 on the 1960 year pages asked of the code: a listed name linked though the line
writes it otherwise than the name entry (build.loose_fit); a printed table set at an entry (plaintable.py); a place
written with its State in full (about.SPELLED); a thread's whole name in place of its parent's and its own."""
import pytest

from bib import about, build, plaintable


@pytest.mark.parametrize("token,key,names", [
    ("Teague of Texas", "teague-olin-e", ["Teague, Olin E."]),
    ("Clarence Jones", "jones-clarence-b", ["Jones, Clarence B."]),
    ("Herbst", "herbst-william-jr", ["William Herbst Jr."]),
    ("Alexis Johnson", "johnson-u-alexis", ["Johnson, U. Alexis"]),
    ("the Shah", "pahlavi-mohammed-reza", ["Pahlavi, Mohammed Reza"]),
    ("Farah", "pahlavi-farah", ["Farah Pahlavi"]),
])
def test_loose_fit(token, key, names):
    assert build.loose_fit(token, key, names)


@pytest.mark.parametrize("token,key,names", [
    ("Clarence Jones", "jones-howard-p", ["Jones, Howard P."]),
    ("Robert Kennedy", "kennedy-john-f", ["Kennedy, John F."]),
    ("the Shah", "zahedi-ardeshir", ["Zahedi, Ardeshir"]),
    ("J. Smith", "smith-stephen-e", ["Smith, Stephen E."]),
])
def test_loose_fit_refuses_another(token, key, names):
    assert not build.loose_fit(token, key, names)


@pytest.mark.parametrize("token,names,fits", [
    ("Strauß", ["Strauss, Franz Josef"], True), ("Churayev", ["Churaev"], True), ("Semyonov", ["Semenov, Vladimir S."], True),
    ("D'Aguiar", ["D'Aguiar, Peter S."], True), ("Michałowski", ["Michalowski, Jerzy"], True),
    ("Novikov", ["A. E. Biryukov"], False), ("Hill", ["Hall, Leonard W."], False), ("V. Semyonov", ["Semenov, Nikolai"], False),
])
def test_spelled_fit(token, names, fits):
    assert build.spelled_fit(token, names) is fits


def test_plain_table(tmp_path, monkeypatch):
    (tmp_path / "cities.yaml").write_text(
        "title: Cities\ngroups: [['', 1], [Change, 2]]\ncolumns: [City, White, Nonwhite]\n"
        "rows:\n- [New York, '-6.7', 1141322]\nsource: '*CQ*, 1486.'\n", encoding="utf-8")
    monkeypatch.setattr(plaintable, "DIR", str(tmp_path))
    got = plaintable.block("cities")
    assert "<td>−6.7</td>" in got and "<td>1,141,322</td>" in got and "<i>CQ</i>, 1486." in got
    assert '<th colspan="2">Change</th>' in got and plaintable.title("cities") == "Cities"


def test_a_state_in_full():
    names = about._gazetteer_names()
    assert names["Portland, Maine"] == "portland-me" and names["Oxford, Mississippi"] == "oxford-ms"


def test_whole_name():
    class L:
        def threads(self):
            return {"k": {"s": "Kennedy"}, "h": {"s": "Health", "parent": "k", "whole": "Kennedy: health"},
                    "c": {"s": "Court", "parent": "k"}}
    assert build.thread_name(L(), "h") == "Kennedy: health" and build.thread_name(L(), "c") == "Kennedy: Court"


@pytest.mark.parametrize("line,places", [
    ("Moore's house at Cleveland, Miss., in the Delta.", ["mississippi"]),
    ("A Lima, Ohio, insurance executive.", ["ohio"]),
    ("The cemetery at Fort Reno, Okla.", ["oklahoma"]),
    ("Minnesota, Chicago, Ohio, Pennsylvania.", ["minnesota", "chicago", "ohio", "pennsylvania"]),
    ("In London, Washington and Paris.", ["london", "washington", "paris"]),
    ("Chicago, Ill.", ["chicago"]),
])
def test_a_town_of_another_state_is_not_the_famous_one(line, places):
    from tools.bib import about
    idx = about.Index(people=set(), common=set())
    got, _ = about.about({"id": "x", "c": line, "thread": "congress"}, idx, True)
    assert [t[len("a:place:"):] for t in got] == places


@pytest.mark.parametrize("line,thread,place,places", [
    ("Meredith will register at Oxford.", "mississippi-ole-miss", None, ["oxford-ms"]),
    ("Macmillan speaks at Oxford.", "britain", None, ["oxford"]),
    ("The Birmingham jail.", "alabama-birmingham", None, ["birmingham"]),
    ("New York's primary.", "elections-1968-ny", "new-york-state", ["new-york-state"]),
    ("Talks on the Columbia River.", "canada", "washington", []),
    ("Ceremonies at Columbia, S.C.", "states-and-cities", None, ["columbia"]),
])
def test_the_entry_chooses_among_towns_of_one_name(line, thread, place, places):
    from tools.bib import about
    idx = about.Index(people=set(), common=set())
    e = {"id": "x", "c": line, "thread": thread, **({"place": place} if place else {})}
    got, _ = about.about(e, idx, None, {"britain": "uk", "canada": "ca"}.get(thread))
    assert [t[len("a:place:"):] for t in got if t.startswith("a:place:")] == places
