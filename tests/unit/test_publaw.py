"""The Statutes and Code cites of public laws (tools/bib/publaw.py, tools/statutes/)."""
import importlib.util
import os

import pytest

from bib import executive, publaw, store

REPO = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))


@pytest.fixture(autouse=True)
def the_data(monkeypatch):
    """The series' own files, which the fixture's root has not."""
    monkeypatch.setattr(store, "ROOT", REPO)
    monkeypatch.setattr(publaw, "_D", {})
    monkeypatch.setattr(publaw, "_BY", {})
    monkeypatch.setattr(executive, "_USC", None)


def script(name):
    s = importlib.util.spec_from_file_location(name, os.path.join(REPO, "tools", "statutes", name + ".py"))
    m = importlib.util.module_from_spec(s)
    s.loader.exec_module(m)
    return m


def plain(x):
    import re
    return re.sub(r"\]\([^)]*\)", "]", x).replace("\u00a0", " ")


@pytest.mark.parametrize("day, want", [("1958-08-23", "(1958)"), ("1960-07-06", "(1958 Supp. II)"), ("1963-12-31", "(1958 Supp. V)"),
                                       ("1964-07-02", "(1964)"), ("1965-08-06", "(1964 Supp. I)"), ("1970-01-01", "(1964 Supp. V)"),
                                       ("1970-12-31", "(1970)"), ("1972-02-07", "(1970 Supp. II)")])
def test_the_printing_of_the_day(day, want):
    assert publaw.label(*publaw.edition(day)) == want


def test_sections_in_the_codes_order():
    ss = ["2000a-4", "2000h-6", "2000a", "2349z", "2349aa", "1999", "2000a-10"]
    assert sorted(ss, key=publaw.key) == ["1999", "2000a", "2000a-4", "2000a-10", "2000h-6", "2349z", "2349aa"]
    assert publaw.sections("1101 nt, 1651-1656, 2000a-1, 2292f to 2292q") == [
        ("1101", True, "1101"), ("1651", False, "1656"), ("2000a-1", False, "2000a-1"), ("2292f", False, "2292q")]


def test_a_new_chapter_is_a_run_and_moved_sections_go_back():
    assert plain(publaw.code("89-110")) == "[42 U.S.C. §§ 1971, 1973–1973p] (1964 Supp. I)"          # today's Title 52
    assert plain(publaw.code("88-352")).startswith("[42 U.S.C. §§ 2000a–2000h-6]")
    assert plain(publaw.code("88-365")) == "[49 U.S.C. §§ 1601–1611] (1964)"
    assert "uscode1964-009042021" in publaw.code("88-352")


def test_the_acts_own_chapter_leads():
    assert plain(publaw.code("89-670")).startswith("[49 U.S.C. §§ 1651–1659]")     # the Transportation Act
    assert plain(publaw.code("88-272")) == "scattered sections of 26 and 42 U.S.C. (1964)"      # a tax act amends


def test_a_section_is_pinned():
    assert plain(publaw.stat("88-352", "703")) == "[78 Stat. 241, 255]"
    assert publaw.stat("88-352", "703").endswith("STATUTE-78-Pg241.pdf#page=15)")
    assert plain(publaw.code("88-352", "703")) == "[42 U.S.C. § 2000e-2] (1964)"


def test_what_is_not_told():
    assert publaw.code("88-408") is None and not publaw.rewritten("88-408")      # the Gulf of Tonkin resolution: uncodified
    assert publaw.code("88-210") is None and publaw.rewritten("88-210")          # rewritten whole, not looked up
    assert plain(publaw.code("89-329")) == "[20 U.S.C. §§ 1001–1144] (1964 Supp. I)"      # in part: its new chapter


def test_the_law_a_link_names():
    assert publaw.at(74, 330, "https://x/STATUTE-74-Pg330-2.pdf") == "86-592"
    assert publaw.at(74, 330) is None                                             # two laws begin on the page


def test_the_script_writes_once():
    m, said = script("cite_laws"), []
    say = lambda why, what: said.append(why)
    line = "Eisenhower signs P.L. 86-502: S. 2611, a bill."
    es = m.edits(line, "c", False, say)
    new = m.put(line, es)
    assert plain(new) == "Eisenhower signs P.L. 86-502, [74 Stat. 196]: S. 2611, a bill."
    assert m.edits(new, "c", False, say) == []
    note = "CQ (Public Law 88-365). To check: Public Law 86-592 (cited)."
    once = m.put(note, m.edits(note, "n", False, say))
    assert plain(once) == "CQ (Public Law 88-365, [78 Stat. 302], [49 U.S.C. §§ 1601–1611] (1964)). To check: Public Law 86-592 (cited)."
    assert m.edits(once, "n", False, say) == []
    assert plain(m.put(note, m.edits(note, "n", False, say, {"88-365"}))).startswith("CQ (Public Law 88-365, [78 Stat. 302]).")
    assert m.edits("Kennedy signs P.L. 88-138 to 88-147.", "c", False, say) == [] and "in a run of laws" in said
    assert m.edits('He said "Public Law 88-365 is dead" today.', "c", False, say) == [] and "in a quotation" in said


def test_a_cite_already_there_is_linked_and_checked():
    m, said = script("cite_laws"), []
    say = lambda why, what: said.append(why)
    t = "The Act, P.L. 88-258, 77 Stat. 857, is approved."
    assert plain(m.put(t, m.edits(t, "c", False, say))) == "The Act, P.L. 88-258, [77 Stat. 857], is approved."
    assert m.edits("P.L. 88-258, 77 Stat. 9.", "c", False, say) == [] and "the text gives another page" in said


def test_a_reference_list_takes_the_code_once():
    m = script("cite_laws")
    t = "Act, " + publaw.stat("92-603").replace("[86", "[Pub. L. No. 92-603, 86") + " (1972)"
    once = m.put(t, m.edits(t, "c", True, lambda *a: None))
    assert " (1972) (codified in scattered sections of " in once
    assert m.edits(once, "c", True, lambda *a: None) == []


def test_a_block_note_opens_with_the_code():
    link = lambda pl: publaw.stat(pl)
    one = {"c": f"Voting Rights Act signed, {link('89-110')}."}
    assert plain(publaw.with_code(one, "A note.")) == "Codified at [42 U.S.C. §§ 1971, 1973–1973p] (1964 Supp. I). A note."
    two = {"c": f"Signed: {link('88-365')} and {link('88-352')}."}
    assert plain(publaw.with_code(two, "")).startswith("78 Stat. 302 codified at [49 U.S.C. §§ 1601–1611] (1964); 78 Stat. 241 at [42 ")
    assert publaw.with_code({"c": f"Tonkin, {link('88-408')}."}, "A note.") == "A note."


def test_a_signing_by_the_bills_number_gets_its_laws_page():
    cite_laws = script("cite_laws")
    byb, said = cite_laws.bills(), []
    say = lambda why, what: said.append(why)
    e = {'date': '1960-06-27', 'when': 'June 27'}
    c = "Eisenhower signs: S. 1358, a headquarters site; S. 1185 (agreed June 10)."
    assert plain(cite_laws.put(c, cite_laws.signings(e, c, byb, set(), say))) == \
        "Eisenhower signs: S. 1358, [74 Stat. 219], a headquarters site; S. 1185, [74 Stat. 220] (agreed June 10)."
    assert cite_laws.signings(e, c, byb, {'86-521', '86-523'}, say) == []      # cited already
    assert cite_laws.signings(e, c.replace('signs', 'studies'), byb, set(), say) == []
    e = {'date': '1968-10-08', 'when': 'Oct. 8'}
    assert cite_laws.signings(e, "The agreement signed, 672 U.N.T.S. 119.", byb, set(), say) == []     # a treaty series
    assert not said
    e = {'date': '1968-08-12', 'when': 'Aug. 12'}
    assert len(cite_laws.signings(e, "Johnson signs H.R. 10864.", byb, set(), say)) == 1
    assert said == ['the Statutes give another day']


def test_a_cite_looked_up_by_hand_stands_in_place_of_the_scripts():
    assert plain(publaw.code("89-10")).startswith("[20 U.S.C. §§ 241a–241l]")
    assert not publaw.rewritten("89-10")
    assert plain(publaw.code("87-69")) == "31 U.S.C. § 757b note (1958 Supp. III)"
    assert publaw.code("87-148") is None                                  # looked for and not found
    for pl, v in store.load_yaml(os.path.join(REPO, "sources", "public-laws-hand.yaml")).items():
        assert pl in publaw.data()["laws"] and v["saw"]
