"""documents.py: a document cited from its row, by the template of notes/guide/documents.md (first form, later form), and
what is found in a note; the parts of the register's records read by tools/witnesses/parts.py."""
import importlib.util
import os
import sys

import pytest

from bib import documents as D

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def r(**k):
    return {**dict.fromkeys(("key", "kind", "no", "by", "to", "parties", "body", "title", "date", "undated", "post", "sure"), ""), **k}


JFK, RUSK, GREWE = "John F. Kennedy|Kennedy|kennedy-john-f", "Dean Rusk|Rusk|rusk-dean", "Wilhelm Grewe|Grewe|grewe-wilhelm"
STATE, SAIGON = "the Department of State|State|@", "the Embassy in Saigon|Saigon|@"
FORMS = [
    (r(kind="Letter", by=JFK, to=RUSK, date="1962-10-22"), "Letter from John F. Kennedy to Dean Rusk (Oct. 22, 1962)", "Kennedy to Rusk, Oct. 22, 1962"),
    (r(kind="Telegram", no="1115", by=STATE, to=SAIGON, date="1961-05-06"), "Telegram no. 1115 from the Department of State to the Embassy in Saigon (May 6, 1961)",
     "State to Saigon, tel. 1115, May 6, 1961"),
    (r(kind="Telegram", no="1108", by=GREWE, post="Washington", date="1962-04-09"), "Telegram no. 1108 from Wilhelm Grewe, Washington (Apr. 9, 1962)", "Grewe telegram, Apr. 9, 1962"),
    (r(kind="Telegram", no="nos. 315–319", to=RUSK, date="1960-06-25"), "Telegrams nos. 315–319 to Dean Rusk (June 25, 1960)", "Telegrams nos. 315–319 to Rusk, June 25, 1960"),
    (r(kind="Memorandum", by="Henry Owen, Jr.|Owen|owen", to=JFK, date="1961-08"), "Memorandum from Henry Owen, Jr., to John F. Kennedy (Aug. 1961)", "Owen to Kennedy, Aug. 1961"),
    (r(kind="Memorandum", by=RUSK, undated="1", date="1961-08"), "Memorandum by Dean Rusk (undated; Aug. 1961 by the editors)", "Rusk memorandum, undated; Aug. 1961 by the editors"),
    (r(kind="Record of conversation", parties=f"{JFK}; {GREWE}; others||+", date="1962-01-02"), "Record of conversation, John F. Kennedy, Wilhelm Grewe, and others (Jan. 2, 1962)",
     "Kennedy–Grewe conversation, Jan. 2, 1962"),
    (r(kind="Record of telephone conversation", parties=f"{JFK}; {RUSK}", date="1962-01-02"), "Record of telephone conversation, John F. Kennedy and Dean Rusk (Jan. 2, 1962)",
     "Kennedy–Rusk telephone conversation, Jan. 2, 1962"),
    (r(kind="Memorandum of discussion", body="444th meeting of the National Security Council", date="1960-05-09"),
     "Memorandum of discussion, 444th meeting of the National Security Council (May 9, 1960)", "NSC memorandum of discussion, May 9, 1960"),
    (r(kind="Memorandum of discussion", body="Department of State–Joint Chiefs of Staff meeting", date="1960-01-15"),
     "Memorandum of discussion, Department of State–Joint Chiefs of Staff meeting (Jan. 15, 1960)", "State–Joint Chiefs of Staff memorandum of discussion, Jan. 15, 1960"),
    (r(kind="National Security Action Memorandum", no="No. 150", date="1962-04-20"), "National Security Action Memorandum No. 150 (Apr. 20, 1962)", "NSAM 150"),
    (r(title="President's Daily Brief", date="1964-08-01"), "President's Daily Brief (Aug. 1, 1964)", "President's Daily Brief, Aug. 1, 1964"),
]


@pytest.mark.parametrize("row,first,later", FORMS)
def test_forms(row, first, later):
    assert (D.head(row), D.tail(row)) == (first, later)


@pytest.mark.parametrize("row,want", [
    (r(kind="Telegram", by=STATE, date="1961-01-01"), []),
    (r(kind="Record of conversation", date="1961-01-01"), ["a writer or body"]),
    (r(kind="National Security Action Memorandum", no="No. 9"), ["a date"]),
    (r(kind="Memorandum", undated="1"), ["a writer or body"]),
])
def test_lacks(row, want):
    assert D.lacks(row) == want


F = "https://history.state.gov/historicaldocuments/frus1961-63v06/"


class Works:
    alias = {}


class S:
    works = Works()


def keys(t):
    return [k for _, k, _, _ in D.found(S, t)]


def test_found():
    a = f"[FRUS 1961–63, VI, doc. 60]({F}d60)"
    assert keys(a + " (the reply)") == ["frus1961-63v06/d60"]
    assert keys(f"{a} n.2") == []                                     # the editors' note is no document (STYLE 4)
    assert keys(f"The day is by {a}.") == []                           # inside a sentence (STYLE 3)
    assert keys(f"{a}; [doc. 61]({F}d61)") == ["frus1961-63v06/d60", "frus1961-63v06/d61"]      # STYLE 5
    m = D.found(S, f"Kennedy to Khrushchev, Oct. 22, {a}")
    assert m and m[0][2] == "Kennedy to Khrushchev, Oct. 22, "        # the typed head gives way
    m = D.found(S, f"Memorandum from A to B (Apr. 24, 1967), attached to {a}")
    assert m and m[0][2] == ""                                        # a paper that hangs on it stays, and the document follows


def test_prior(monkeypatch):
    from bib import printed
    bulletin = {"work": "dsb", "date": "1973-11-19", "pages": "635–636", "note": "source", "self": True}
    annual = {"work": "cd", "year": 1962, "pages": "1310–1212", "note": "source", "self": True}
    monkeypatch.setattr(printed, "load", lambda: {"frus:frus1961-63v06/d60": [bulletin], "frus:frus1961-63v06/d87": [annual]})
    assert D.prior("frus1961-63v06/d60") == "*Department of State Bulletin*, Nov. 19, 1973, 635–36"
    assert D.prior("frus1961-63v06/d87") == ""                         # "1310–1212": FRUS's slip


def test_one_stop():
    assert D.one_stop('See <a href="#x">Aug.</a>.') == 'See <a href="#x">Aug.</a>'
    assert D.one_stop("Walter P. McConaughy, Jr.. Check: x ... y.") == "Walter P. McConaughy, Jr. Check: x ... y."


def test_pages():
    m = D.CITE.search("[[w.aapd-1961]], no. 261, 1119–20. Made public")
    assert m.group("pin") == ", 1119–20"


def test_filed():
    assert D.plain(D.filed("Kennedy Library, National Security Files, Box 3")) == "JFKL, NSF, Box 3"


def test_a_second_footnote_opens_a_citation():
    """footnotes.SEP parts the notes, and the nearest head is the citation's (the owner's page of Dec. 30, 2026)."""
    from bib import footnotes
    assert D.SEP == footnotes.SEP
    a = "[FRUS 1961–63, XXI, doc. 39](https://history.state.gov/historicaldocuments/frus1961-63v21/d39)"
    b = "[FRUS 1961–63, XXV, doc. 164](https://history.state.gov/historicaldocuments/frus1961-63v25/d164)"
    one = f"Telegram from the Department of State to the Embassy in Tunisia, {a} (Confidential; n.1: memorandum in Lot 66 D 149)."
    for text in (f"{one}{D.SEP}Memorandum from Cleveland to Rusk, {b}.", f"{one} Memorandum from Cleveland to Rusk, {b}."):
        assert [h for _, _, h, _ in D.found(None, text)][1] == "Memorandum from Cleveland to Rusk, "
    assert [k for _, k, _, _ in D.found(None, f"{one}{D.SEP}{b}.")] == ["frus1961-63v21/d39", "frus1961-63v25/d164"]


sys.path.insert(0, os.path.join(ROOT, "tools", "witnesses"))


class Names:
    cities = {"Saigon", "Kabul", "Warsaw", "Moscow", "Washington"}

    def token(self, n, w):
        return f"{n}|{n.split()[-1]}|"


@pytest.mark.parametrize("what,kind,date,want", [
    ("Forrestal to Kennedy, February 1, 1963", "memorandum", "1963-02-01", "Memorandum from Forrestal to Kennedy (Feb. 1, 1963)"),
    ("Warsaw telegram 1375, Dec. 6, 1966", "telegram", "1966-12-06", "Telegram no. 1375 from Warsaw (Dec. 6, 1966)"),
    ("Telegram 739 to Kabul, June 2, 1961, on the talks", "telegram", "1961-06-02", "Telegram no. 739 to Kabul (June 2, 1961)"),
    ("Grewe, Drahtbericht Nr. 2114, Aug. 31, 1961", "telegram", "1961-08-31", "Telegram no. 2114 from Grewe (Aug. 31, 1961)"),
    ("Humphrey to Johnson, July 28, 1965 (\"I have a roomful of senators\")", "memorandum", "1965-07-28", None),
    ("Kennedy to King, June 12, 1963; Abernathy to Kennedy, June 13", "letter", "1963-06-12", None),
    ("Forrestal to Kennedy, February 1, 1963", "memorandum", "1963-02-02", None),
])
def test_parts(what, kind, date, want):
    spec = importlib.util.spec_from_file_location("witness_parts", os.path.join(ROOT, "tools", "witnesses", "parts.py"))
    parts = importlib.util.module_from_spec(spec)      # by its path: tools/sittings/ has a parts.py too
    spec.loader.exec_module(parts)
    x = parts.row(Names(), {"id": "x.1963.a", "what": what, "kind": kind, "date": date})
    assert (D.head(x) if x else None) == want


def test_a_span_of_days():
    assert D.day("1960-03-23/1960-04-02") == "Mar. 23–Apr. 2, 1960" and D.day("1962-07-03/1962-07-05") == "July 3–5, 1962"
    assert D.day("1961-12-30/1962-01-02") == "Dec. 30, 1961–Jan. 2, 1962"


def test_no_document_from_a_man_to_himself():
    import csv
    seen = {}
    for f in ("rows", "rows-fixed"):
        with open(os.path.join(ROOT, "sources", "printed-docs", f + ".tsv"), encoding="utf-8") as h:
            seen.update({r["key"]: r for r in csv.DictReader(h, delimiter="\t", quoting=csv.QUOTE_NONE)})
    assert not [k for k, r in seen.items() if r["by"] and r["by"] == r["to"] and not r["by"].endswith("|@")]


def test_two_of_one_surname_by_their_full_names():
    r = D.row("frus1961-63v10/d157")
    assert D.tail(r) == "Robert F. Kennedy to John F. Kennedy, Apr. 19, 1961"
