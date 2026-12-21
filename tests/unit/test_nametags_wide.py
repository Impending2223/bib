"""nametags.py STYLE 6-9 (Dec. 21, 2026, the owner on Barjot, Ortoli and Schlesinger of Jan. 23, 1960: "our general
problem of under-naming"): a person a calendar entry names by a title and a surname, or by a surname alone that fits
one person its thread tags, without his tag. The pure parts on persons and entries given by hand; patch-check's STYLE
14 on the fixture."""
import pytest

from bib import nametags as N, patchcheck, store


PEOPLE = {   # key: (name, the folded words of his forms)
    "schlesinger-arthur-m-jr": "Schlesinger, Arthur M., Jr.",
    "ely-paul-h-r": "Ely, Paul H. R.",
    "norstad-lauris": "Norstad, Lauris",
    "debre-michel": "Debré, Michel",
    "pierre-barjot": "Pierre Barjot",
    "thomas-albert": "Thomas, Albert",
    "johnson-lyndon-b": "Johnson, Lyndon B.",
    "johnson-u-alexis": "Johnson, U. Alexis",
    "percy-charles-h": "Percy, Charles H.",
    "gallup-george-h": "Gallup, George H.",
    "le-quang-hoa": "Lê Quang Hòa",
    "day-william-s": "Day, William S.",
    "mao-zedong": "Mao Zedong",
    "jan-badenhorst": "Jan Badenhorst",
    "paul-vi": "Paul VI",
}
GIVENS = {"arthur", "paul", "lauris", "michel", "albert", "lyndon", "u", "alexis", "charles", "george", "william", "jan"}


def words(name):
    return set(store.fold(name).replace(",", " ").split())


def W(thread_tags, places=("bien hoa",)):
    """A Wide whose threads' entries tag the keys given ({thread: [key, ...]})."""
    ents = [{"id": f"cal.1960-01-01.{th}-{i}", "thread": th, "tags": [f"name:{k}"]}
            for th, ks in thread_tags.items() for i, k in enumerate(ks)]
    ents.append({"id": "cal.1960-01-01.words", "thread": "x",
                 "c": "the governor, the steel strike, a census day, the admiral, per diem, by day"})
    sur = {k: N.surname_forms(n, GIVENS) for k, n in PEOPLE.items()}
    return N.build_wide(ents, {}, N.Index(), {k: words(n) for k, n in PEOPLE.items()}, sur,
                        {"schlesinger", "ely", "norstad", "debre", "thomas", "johnson", "percy", "gallup", "day"},
                        {k: n for k, n in PEOPLE.items()}, set(places), {"bien", "hoa", "helen", "census"})


def found(c, tags=(), thread="t", n="", threads=None):
    e = {"id": "cal.1960-01-23.t", "thread": thread, "c": c, "n": n, "tags": list(tags)}
    return [h[:2] + h[3:] for h in N.wide_hits(e, W(threads or {}), {})]


# the owner's two entries of Jan. 23, 1960, as they stood
BARJOT = ("Ely, outside the conference room, to Norstad: the French expect Admiral Barjot, the Naval Deputy, not to "
          "live much longer and would replace him with Admiral Ortoli, which must not be mentioned. Ely: the problem "
          "lies not with Debré, whose proposals were more favorable to SACEUR, but with de Gaulle.")
SCHLESINGER = ("Washington, the Jefferson-Jackson Day dinner, by Schlesinger's journal. Humphrey \"stole the show,\" "
               "Kennedy \"a close second.\"")


def test_barjot_and_ortoli_by_their_titles():
    tags = ["name:ely-paul-h-r", "name:norstad-lauris", "name:debre-michel"]
    assert found(BARJOT, tags, "france", "Names: Ely, Norstad, Debré, de Gaulle.") == [
        ("title", "Admiral Barjot", None), ("title", "Admiral Ortoli", None)]
    # a person of the thread whose name holds the words is offered
    assert found(BARJOT, tags, "france", "Names: Ely.", {"france": ["pierre-barjot"]})[0] == (
        "title", "Admiral Barjot", "pierre-barjot")
    # covered by a tag, or by a 'Names:' token
    assert found(BARJOT, tags + ["name:pierre-barjot"], "france", "Names: Ely, Ortoli.") == []


def test_schlesinger_by_his_surname_alone():
    th = {"democratic-party": ["schlesinger-arthur-m-jr"]}
    assert found(SCHLESINGER, (), "democratic-party", threads=th) == [
        ("surname", "Schlesinger", "schlesinger-arthur-m-jr")]
    assert found(SCHLESINGER, ["name:schlesinger-arthur-m-jr"], "democratic-party", threads=th) == []
    assert found(SCHLESINGER, (), "elections", threads=th) == []          # another thread's person: not guessed
    assert found(SCHLESINGER, ["ok:name-untagged"], "democratic-party", threads=th) == []


@pytest.mark.parametrize("text,want", [
    ("Rusk with Senator Gore.", [("title", "Senator Gore", None)]),
    ("Foreign Minister General Ky arrives.", [("title", "General Ky", None)]),     # the last title opens the name
    ("Marshal Chen Yi to Hanoi.", [("title", "Marshal Chen Yi", None)]),
    ("Secretary of State Herter speaks.", [("title", "Secretary of State Herter", None)]),
    ("Mrs. Percy at the tea.", [("title", "Mrs. Percy", None)]),                 # never her husband
    ("Dr. James Cain's report.", [("title", "Dr. James Cain", None)]),
])
def test_titles(text, want):
    assert found(text, threads={"t": ["percy-charles-h"]}) == want


@pytest.mark.parametrize("text", [
    "The General Assembly votes.",           # a body after the title
    "General Motors raises prices.",
    "The Joint Chiefs Apr. 3 paper.",        # a month
    "the General HQ order",                  # a word in capitals
    "the governor of Prince Edward County",  # a place's noun after
    "the USS Admiral Nakhimov sails",        # a ship
    "*Admiral Barjot's Memoirs* reviewed",   # an italic title
    "Chief Justice the governor",            # a word the calendar writes in lower case
])
def test_not_a_person_by_a_title(text):
    assert found(text) == []


@pytest.mark.parametrize("text,threads", [
    ("Durbrow reads Diem a note in French.", {"t": ["thomas-albert"]}),            # no form
    ("newswomen (Helen Thomas, Frances Lewine)", {"t": ["thomas-albert"]}),       # a longer name, past a bracket
    ("Census Day. The count begins.", {"t": ["day-william-s"]}),                  # a sentence's head
    ("Biên Hòa. The people break out.", {"t": ["le-quang-hoa"]}),                 # a place's word
    ("Johnson to Reedy.", {"t": ["johnson-lyndon-b", "johnson-u-alexis"]}),       # two persons of the thread
    ("Gallup, late August: approve 57 percent.", {"t": ["gallup-george-h"]}),     # the poll (its card cited)
    ("the reception for Paul VI", {"t": ["paul-vi"]}),                            # a word in capitals
    ("Jan. 23, the papers report.", {"t": ["jan-badenhorst"]}),                   # a given name
])
def test_not_a_surname_alone(text, threads):
    assert found(text, n="[[w.gallup-poll]], III, 1828.", threads=threads) == []


def test_surname_alone_found():
    assert found("Zhou attends; Mao's for meetings.", threads={"t": ["mao-zedong"]}) == [
        ("surname", "Mao", "mao-zedong")]
    assert found("After Thomas's speech.", threads={"t": ["thomas-albert"]}) == [
        ("surname", "Thomas", "thomas-albert")]
    # a person the entry tags has the word: covered
    assert found("Johnson to Reedy.", ["name:johnson-u-alexis"], threads={"t": ["johnson-lyndon-b"]}) == []


@pytest.mark.parametrize("name,want", [
    ("Schlesinger, Arthur M., Jr.", ["Schlesinger"]),
    ("Ngô Đình Diệm", ["Ngo", "Diem"]),
    ("Jan Badenhorst", ["Badenhorst"]),     # a given name first
    ("Paul VI", []),                        # a given name, a numeral
    ("de Gaulle, Charles", []),             # opening lower-case
    ("U Thant", ["Thant"]),
])
def test_surname_forms(name, want):
    assert N.surname_forms(name, GIVENS) == want


def test_messages():
    names = {"pierre-barjot": "Pierre Barjot", "schlesinger-arthur-m-jr": "Schlesinger, Arthur M., Jr."}
    m = N.wide_message("title", "Admiral Ortoli", "Ortoli", None, names)
    assert "register row" in m and "sources/people.yaml" in m and "ok:name-untagged" in m
    m = N.wide_message("surname", "Schlesinger", "Schlesinger", "schlesinger-arthur-m-jr", names, "democratic-party")
    assert "name:schlesinger-arthur-m-jr" in m and "democratic-party" in m


def run(tmp_path, c, tags="polity:us"):
    series = store.Series()
    p = tmp_path / "2026-12-21-fx.yaml"
    p.write_text("patch: fx-untagged-wide\nby: tests\nops:\n  - add:\n      section: '196104'\n"
                 "      entry: {id: cal.1961-04-29.fx, when: Apr. 29, date: '1961-04-29', thread: cuba-bay-of-pigs, "
                 f"c: '{c}', n: A note., tags: [{tags}]}}\n", encoding="utf-8")
    errors, warnings = patchcheck.check(series, str(p))
    return [x for x in warnings if "[name-untagged]" in x]


def test_patch_check_warns_on_a_title(tmp_path):
    w = run(tmp_path, "Zhou Enlai meets Admiral Barjot.", "name:zhou-enlai")
    assert len(w) == 1 and "'Admiral Barjot' by a title" in w[0] and "register row" in w[0]
    assert run(tmp_path, "Zhou Enlai meets Admiral Barjot.", "name:zhou-enlai, ok:name-untagged") == []
